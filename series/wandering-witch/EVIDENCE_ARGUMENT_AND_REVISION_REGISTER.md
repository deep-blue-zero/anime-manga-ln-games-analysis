---
title: "Wandering Witch — Evidence, Argument and Revision Register"
artifact_id: WW_ARGUMENT_REGISTER
artifact_type: evidence_argument_revision_register
version: "1.10"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: WW-INITIAL
authority_scope: "Cumulative claims resting on more than one unit, the index of annex claims, frozen forecasts and revisions; the full arguments live in the readings"
source_boundary: "WW-MAIN-V01 (WW-WV-0001), WW-MAIN-V02 (WW-WV-0002), WW-MAIN-V03 (WW-WV-0003), WW-MAIN-V04 (WW-WV-0004), WW-MAIN-V05 (WW-WV-0005), WW-MAIN-V06 (WW-WV-0006) and WW-MAIN-V07 (WW-WV-0007) only, with the checkpoint WW-CP-01 at the end of WW-MAIN-V05; main volumes 08–25 and the 2014 Upper and Lower editions unadmitted"
created: 2026-11-07
last_updated: 2026-12-23
---

# Evidence, argument and revision register

## Responsibility

This register connects retrievable evidence to complete local arguments and carefully bounded cross-series propositions. It contains no literary claims, primary quotations or predictions at INITIAL. Metadata discrepancies remain in the source register; they cannot become narrative findings.

## Schemas and vocabulary

| Register / key | Required fields |
|---|---|
| Evidence `WW-E-nnnn` | Witness/version/digest route; human volume/section/local unit; deterministic spine/member/block/anchor; extraction normalization; TEXT/STILL_IMAGE lane; source channel; short observation/quote/paraphrase and status; admitted frontier; source/derived/synthetic class; retrieval test/result; full analytical home; limits |
| Argument `WW-C-nnnn.vN` | Proposition; LOCAL_UNIT / CROSS_UNIT / SUBJECT / RELATIONSHIP / FORM / EDITION_COMPARISON or scoped other; exact corpus/knowledge boundary; warrant class; confidence/reason; support; counterevidence; strongest rival; discriminator; full argument route; current authority; dependencies |
| Revision `WW-R-nnnn` | Former version/formulation/boundary; transition; revised formulation; decisive evidence; competing interpretation disposition; affected atlas/persona/study/model routes; propagation status; reviewer/date |
| Dispute `WW-D-nnnn` | Incompatible claims/routes; possible causes; source/lane and epistemic boundary; live alternatives; evidence needed; resolution authority; retained history |
| Forecast `WW-F-nnnn` | Prospective question/prediction and rival; source boundary known to author; frozen exact input/output identity; target unexposed evidence; exposure declaration; later result/evidence; independent evaluator and diagnostic limitations |

Warrant classes are OBSERVATION, SELF_REPORT, NARRATOR_PRESENTATION, INFERENCE, HYPOTHESIS, CONTRADICTION, EXTERNAL_REFERENCE, EVALUATION and UNRESOLVED. Confidence is high/moderate/low/unresolved with a reason. Quotation states are EXACT_VERIFIED, WORKING_TRANSCRIPTION and PARAPHRASE.

Revision uses PRESERVE, STRENGTHEN, REVISE, DOWNGRADE, REJECT and OPEN. A cross-series argument requires explicit selection and counterinstances, not merely several citations. A local argument can remain valid while a global generalization from it is rejected.

Dispute causes include WITNESS_IDENTITY, AUDIT_METADATA, EDITION_REVISION, CHRONOLOGY_DISCLOSURE, REPORT_RELIABILITY, KNOWLEDGE_ASYMMETRY, PERSONA_AUDIENCE, LOCAL_RULE_SCOPE, INTERPRETIVE_DIFFERENCE, MISSING_EVIDENCE, POSSIBLE_TEXTUAL_INCONSISTENCY and UNRESOLVED. Keep multiple causes live where needed.

## Update and analytical preservation

*Amendment of 2026-12-11.* Under [architecture section 5.2](WW_SYNTHESIS_ARCHITECTURE.md#52-standing-reading-configuration-and-physical-layout), `WW-E` rows and every claim that rests on one unit are written in full in the volume register annex and frozen with the reading. This register keeps in full every claim that rests on more than one unit, the full row of every revised claim version, and all `WW-R`, `WW-D` and `WW-F` rows, with one index line for each annex claim and a route by volume to each annex's evidence table. Where the paragraphs below say to store evidence or claims here, that now means: store unit-local rows in the annex and their routes here.

Develop the full argument in the reading or study before reducing its retrieval route to a row. Store exact evidence and retrieve central anchors in the locked witness. A broken locator remains a debt. A corrected extraction has a documented mapping; it does not silently redefine the source.

New evidence creates or revises claim versions. Preserve old formulations, reasons and full arguments, including rejected and low-confidence readings. Current pointers can change after acceptance; frozen source-facing prose cannot be overwritten. Notify every linked recurrence edge, subject state and specialist/model dependency.

A seemingly consistent pattern must retain alternative groupings and contrary local outcomes. Do not compress an ethically ambiguous unit to a moral proposition or a subject's self-description to a definitive trait. The register's evidence/support cells point to substantive prose rather than replacing it.

Freeze forecasts before opening the test material. If exposure has occurred, mark the exercise RETROSPECTIVE_CONSISTENCY_TEST. Synthetic outputs remain derived test artifacts and never constitute independent support, primary quotations or source facts.

## Initialized administrative obligations

| ID | Boundary fact/gap | State | Required next work |
|---|---|---|---|
| WW-EA-001 | No primary narrative admitted or deterministic literary locators constructed | OPEN, administrative | Actual authorized inspection and verified retrieval before literary claim rows |
| WW-EA-002 | Local-unit versus global-pattern support cannot yet be assessed | NOT_ASSESSED | Preserve full local arguments and explicit selection/counterinstance review |
| WW-EA-003 | Earlier/main edition equivalence unverified | OPEN, linked WW-SG-003 | Separate exact alignment and limited comparative claims |
| WW-EA-004 | No prospective predictions or independent tests exist | NOT_STARTED | Genuine freeze/exposure control or explicit retrospective classification |

*State after 2026-12-13 (WW-TX-0001).* The table above is the initialized state and is kept as written. WW-EA-001: WW-MAIN-V01 is admitted and read; its literary locators are constructed on WW-LOC-1. WW-EA-002: local and cross-unit support are kept apart for V01, with selection rules and counterinstances; series-wide support cannot be assessed from one volume. WW-EA-003: unchanged. WW-EA-004: twenty forecasts are frozen, none is genuinely held out, and no independent test exists.

*State after 2026-12-21 (WW-TX-0002).* The initialized table is still kept as written. WW-EA-001: WW-MAIN-V02 is admitted and read; its literary locators are constructed on the same scheme. WW-EA-002: local and cross-unit support are kept apart for V02; claims that depend on an unnamed narrator being Elaina name the unit and the identity row. WW-EA-003: unchanged. WW-EA-004: thirteen more forecasts are frozen with falsifying conditions; none is genuinely held out; the V01 forecasts have V02 results in their Result cells, and no forecast is closed.

*State after 2026-12-21 (WW-TX-0003).* The initialized table is still kept as written. WW-EA-001: WW-MAIN-V03 is admitted and read; its literary locators are constructed on the same scheme. WW-EA-002: local and cross-unit support are kept apart for V03; claims that depend on a narrator being イレイナ name the unit and the identity row, and under WW-R-0901 such a dependency is on the name tier only. WW-EA-003: unchanged. WW-EA-004: ten more forecasts are frozen with falsifying conditions; none is genuinely held out; the V01 and V02 forecasts have V03 results in their Result cells, and 4 of them are closed on the proposal of the V03 reading (WW-F-0601 was withdrawn after the reviewer's second closure addendum).

*State after 2026-12-21 (WW-TX-0004).* The initialized table is still kept as written. WW-EA-001: WW-MAIN-V04 is admitted and read; its literary locators are constructed on the same scheme. WW-EA-002: local and cross-unit support are kept apart for V04; each V04 narrator has its own subject identifier, and a claim that depends on a narrator being イレイナ, or on narrators of different chapters being one traveller, names the edge it depends on (name tier or journey tier). WW-EA-003: unchanged. WW-EA-004: fourteen more forecasts are frozen with falsifying conditions; none is genuinely held out; the open forecasts of V01 to V03 have V04 results, and none is closed by V04.

*State after 2026-12-23 (WW-TX-0005).* The initialized table is still kept as written. WW-EA-001: WW-MAIN-V05 is admitted and read; its literary locators are constructed on the same scheme. WW-EA-002: local and cross-unit support are kept apart for V05; a claim that depends on a narrator being イレイナ, or on narrators of two chapters being one traveller, names the edge it depends on, and no claim about her is rested on the three narrators whom the text never names. WW-EA-003: unchanged. WW-EA-004: sixteen more forecasts are frozen with falsifying conditions; none is genuinely held out; the open forecasts of V01 to V04 have V05 results, and 30 of them are closed.

*State after 2026-12-23 (WW-TX-0006).* The initialized table is still kept as written. WW-EA-001: WW-MAIN-V06 is admitted and read; its literary locators are constructed on the same scheme. WW-EA-002: local and cross-unit support are kept apart for V06; a claim that depends on a narrator being イレイナ names the edge it depends on, and five of the eight name-tier edges are possible only. WW-EA-003: unchanged. WW-EA-004: twelve more forecasts are frozen with falsifying conditions; none is genuinely held out; the open forecasts of V01 to V05 have V06 results, and 7 of them are closed.

*State after 2026-12-23 (WW-TX-0007).* The initialized table is still kept as written. WW-EA-001: WW-MAIN-V07 is admitted and read; its literary locators are constructed on the same scheme. WW-EA-002: local and cross-unit support are kept apart for V07; a claim that depends on a narrator being イレイナ names the edge it depends on, and the narrators of chapters 1 and 6 are joined to that name only as possible, medium. WW-EA-003: unchanged. WW-EA-004: fifteen more forecasts are frozen with falsifying conditions; none is genuinely held out, and one (WW-F-2101) leans on the afterword.

## Arguments resting on more than one unit (WW-C)

WW-C-0389.v1 to WW-C-0408.v1 rest on units of WW-MAIN-V01. Chapter numbers are chapters of that volume; the section letters after the reading link are sections of that reading. Claims that hold only while a chapter's unnamed narrator is taken to be Elaina are listed in section I 2 of the reading, with what changes if the condition fails.

### WW-C-0389.v1

- **Proposition:** 章の並びは出来事の順ではない。前後が決まるのは、経歴の線（第十三、九、一、十四章）、〈旅の途中〉の鎖（第三、五、八章）、第七章と第八章の組だけである。残る章は、どこにも固定されない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、WW-U-0301〜0314。
- **Corpus and knowledge boundary:** V01 の本文だけ。
- **Warrant class:** OBSERVATION（年数と参照の言葉）、INFERENCE（半順序の組み立て）。
- **Confidence and reason:** 高。年数の言葉と、章をまたぐ参照が、互いに食い違わない。
- **Support:** WW-T-0301〜0314。〔V01 s009.b0233〕〔V01 s019.b0026〕〔V01 s019.b0267〕〔V01 s027.b0043〕〔V01 s027.b0116〕〔V01 s029.b0284〕〔V01 s015.b0131〕〔V01 s018.b0007〕〔V01 s018.b0185〕。
- **Counterevidence:** 第十四章の冒頭は、旅の末尾のように書かれる〔V01 s029.b0004–0014〕。しかし、残りの章がその前だとは言わない。
- **Strongest rival:** 章は、特に断りがなければ旅の順に並ぶ。書かれない慣例だと見る。
- **Discriminator:** 残りの章の土地や人物に、年数の付いた言葉が与えられること。
- **Selection rule:** 時を示す言葉と、別の章を指す言葉をすべて集め、どちらもない章を浮いた章とした。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 2。別冊 L の WW-T。

### WW-C-0390.v1

- **Proposition:** 十四章の〈私〉は、一人の人物として読むのが最もよい。ただし本文が名か魔女名で確かめるのは七つの章で、三つの章は別の章への参照でつながり、四つの章（第二、四、十、十一章）は、同じと見る根拠はあっても確かめられない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、WW-U-0301〜0314。
- **Corpus and knowledge boundary:** V01 の本文。欧文の題、目次、口絵は刊行の側の標示として別に数える。
- **Warrant class:** OBSERVATION（名の分布）、INFERENCE（同じ人と見ること）。
- **Confidence and reason:** 高。ただし四つの章については、可能（高）にとどまる。
- **Support:** WW-X-0301〜0303、0308、0309、0323。〔V01 s009.b0172〕〔V01 s016.b0031〕〔V01 s017.b0008〕〔V01 s019.b0319〕〔V01 s026.b0063〕〔V01 s029.b0018〕〔V01 s031.b0341〕。
- **Counterevidence:** 四つの章には、名も魔女名も、ほかの章の出来事への参照もない。一人称の話し方の近さは、証明にならない。
- **Strongest rival:** 章ごとに語り手が違いうる短編の集まりである。
- **Discriminator:** 四つの章の出来事が、名のある語り手によって自分の経験として言われること。
- **Selection rule:** すべての章について、名、魔女名、参照、刊行の側の標示を別々の列に置いた。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。四つの章を証拠に使う主張に、条件として付ける。
- **Current authority:** 第一巻の巻末で立てた版（v1）。 後の版は WW-C-0390.v2（WW-R-9001、2026-12-23）。

### WW-C-0390.v2

- **Proposition:** 十四章の〈私〉は、一人の人物として読むのが最もよい。ただし本文が名か魔女名で確かめるのは七つの章で、三つの章は別の章への参照でつながり、四つの章（第二、四、十、十一章）は、同じと見る根拠はあっても確かめられない。 ここで言う一人は、名の段の一人である。旅路の段では、別の〈私〉だという読みを退ける理由が、第一巻の中に複数の〈私〉の兆しがないことだけである。WW-GR-0005 の後は、共有される過去の中で続く一人と読み、第三巻第十四章の〈私〉たちのうちの誰かは決めない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、WW-U-0301〜0314。
- **Corpus and knowledge boundary:** V01 の本文。欧文の題、目次、口絵は刊行の側の標示として別に数える。
- **Warrant class:** OBSERVATION（名の分布）、INFERENCE（同じ人と見ること）。
- **Confidence and reason:** 高。ただし四つの章については可能にとどまり、強さは各縁に従う（WW-X-0301、0303、0308、0309）。旅路の段については、第三巻の後では、第一巻の中の理由しか残らない。
- **Support:** WW-X-0301〜0303、0308、0309、0323。〔V01 s009.b0172〕〔V01 s016.b0031〕〔V01 s017.b0008〕〔V01 s019.b0319〕〔V01 s026.b0063〕〔V01 s029.b0018〕〔V01 s031.b0341〕。
- **Counterevidence:** 四つの章には、名も魔女名も、ほかの章の出来事への参照もない。一人称の話し方の近さは、証明にならない。 第三巻第十四章の〈私〉たちは、第一巻の国と人を共にすると言う〔V03 s032.b0531〕。
- **Strongest rival:** 章ごとに語り手が違いうる短編の集まりである。
- **Discriminator:** 四つの章の出来事が、名のある語り手によって自分の経験として言われること。
- **Selection rule:** すべての章について、名、魔女名、参照、刊行の側の標示を別々の列に置いた。 五巻の一人の証拠には使わない。
- **Dependencies:** WW-R-0901〜0912。WW-C-9001。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。四つの章を証拠に使う主張に、条件として付ける。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-0390.v1。改訂は WW-R-9001。

### WW-C-0391.v1

- **Proposition:** 自分を三人称で描いて一人称へ折り返す名乗りの型は、四つの章の冒頭と、第四章の山場と、巻の最後にある。折り返しの一文は、第一、八、十一章で字まで同じだが、その前に置かれる描き方は毎回違う。賛辞を伴うのは三つだけで、折り返しの働きは章ごとに変わる。型は自慢の固定した言い方ではなく、外から見た像を差し出して、次の場面に試させる枠である。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、WW-U-0301、0304、0306、0308、0311、0314。
- **Corpus and knowledge boundary:** V01 の本文。口絵の同じ型は別に扱う。
- **Warrant class:** OBSERVATION（六箇所の文言）、INFERENCE（働き）。
- **Confidence and reason:** 高（分布）。中（働き）。
- **Support:** WW-X-0316。〔V01 s009.b0007–0009〕〔V01 s014.b0329〕〔V01 s016.b0006〕〔V01 s018.b0006〕〔V01 s025.b0006–0009〕〔V01 s031.b0334–0341〕。
- **Counterevidence:** 第一章と第十一章では、賛辞が確かに自分の容姿の自慢として働く。
- **Strongest rival:** 同じ決まり文句の反復で、違いは飽きさせないための変化にすぎない。
- **Discriminator:** 後の巻の章の冒頭で、賛辞と章の話題との関係が続くかどうか。
- **Selection rule:** 〈そう、私です〉に当たる折り返しを持つ箇所をすべて集めた。八つの章には、ない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.1。WW-U-0301、0311、0314 の D。
- **Current authority:** 第一巻の巻末で立てた版（v1）。 後の版は WW-C-0391.v2（WW-R-9002、2026-12-23）。

### WW-C-0391.v2

- **Proposition:** 自分を三人称で描いて一人称へ折り返す名乗りの型は、四つの章の冒頭と、第四章の山場と、巻の最後にある。折り返しの一文は、第一、八、十一章で字まで同じだが、その前に置かれる描き方は毎回違う。賛辞を伴うのは三つだけで、折り返しの働きは章ごとに変わる。型は自慢の固定した言い方ではなく、外から見た像を差し出して、次の場面に試させる枠である。 語りの手の記述であり、語り手が誰かの証拠ではない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、WW-U-0301、0304、0306、0308、0311、0314。
- **Corpus and knowledge boundary:** V01 の本文。口絵の同じ型は別に扱う。
- **Warrant class:** OBSERVATION（六箇所の文言）、INFERENCE（働き）。
- **Confidence and reason:** 高（分布）。中（働き）。
- **Support:** WW-X-0316。〔V01 s009.b0007–0009〕〔V01 s014.b0329〕〔V01 s016.b0006〕〔V01 s018.b0006〕〔V01 s025.b0006–0009〕〔V01 s031.b0334–0341〕。
- **Counterevidence:** 第一章と第十一章では、賛辞が確かに自分の容姿の自慢として働く。 型はイレイナだけのものではない。サヤが第三巻と第五巻で使い〔V03 s028.b0138–0140〕〔V05 s027.b0011–0012〕、第三巻第十二章ではフランの区間と師匠の台詞も同じ問い方をする〔V03 s028.b0075–0081〕〔V03 s028.b0091〕。
- **Strongest rival:** 同じ決まり文句の反復で、違いは飽きさせないための変化にすぎない。
- **Discriminator:** 後の巻の章の冒頭で、賛辞と章の話題との関係が続くかどうか。 語り手を見分ける力は、第三巻で否定された。 追記 — WW-TX-0006（2026-12-23）：第六巻で、自分を外から描いて〈私〉と明かす独立した一文は、五つの章にある〔V06 s017.b0020〕〔V06 s023.b0011〕〔V06 s026.b0181〕〔V06 s031.b0035〕〔V06 s034.b0009〕。同じ問いと答えの形で、別の人を指すのが一つ〔V06 s014.b0057〕、病名を明かすのが一つある〔V06 s020.b0024〕。外から見た像は、第三章では写真に撮られる美少女、第五章では忠告を退けた魔女、第六章では哀れなマッチ売り、第八章では学生で、四つとも章の話題につながる。重い話の章の始めに置かれるのは第五章だけである。型は、語り手を見分ける証拠に数えない。 Added — WW-TX-0007 (2026-12-23): In V07 the pattern of describing oneself from outside and then taking the description up in the first person stands in five places 〔V07 s012.b0010–0011〕〔V07 s020.b0021–0022〕〔V07 s020.b0144–0145〕〔V07 s025.b0137–0139〕〔V07 s035.b0091–0095〕. The third belongs to フラン, and the fifth is cut off by アルテ before it has been said to the end. This agrees with the sentence of the proposition that the pattern is no evidence of who the narrator is.
- **Selection rule:** 〈そう、私です〉に当たる折り返しを持つ箇所をすべて集めた。八つの章には、ない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.1。WW-U-0301、0311、0314 の D。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-0391.v1。改訂は WW-R-9002。

### WW-C-0392.v1

- **Proposition:** 〈関係のない物語〉という結びは、〈旅の途中〉の三章に限られ、どれも、人と別れた後のその人たちの行く末に付けられる。関わったこと全体を関係ないと言うのではない。
- **Scope class and boundary:** CROSS_UNIT（続きものの三単位）、WW-U-0303、0305、0308。
- **Corpus and knowledge boundary:** V01 の本文。
- **Warrant class:** OBSERVATION。
- **Confidence and reason:** 高。三箇所の文言がほとんど同じで、付けられる対象も同じである。
- **Support:** WW-X-0317。〔V01 s013.b0078〕〔V01 s015.b0165〕〔V01 s018.b0278〕。
- **Counterevidence:** 第十二章では、関係のないことという言い方が、関わらない理由として一度使われる〔V01 s026.b0304〕。
- **Strongest rival:** この語り手の、世界全体に対する態度の言明である。
- **Discriminator:** 同じ結びが、別れの後でない事柄に使われること。
- **Selection rule:** 〈関係〉の語をすべて検索し、章の結びの形を取るものだけを型に数えた。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.2。0396 と分けて読む。

### WW-C-0393.v1

- **Proposition:** 土地や他人の事情は、ほとんど、誰か一人の言い分として渡される。その言い分の行く末は三つに分かれる。後で覆るもの、後で裏づけられるもの、確かめられないままのもの。だから、伝聞は誤りである、とも、当事者の話は正しい、とも、巻の規則として言えない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、WW-U-0302〜0308、0310〜0312、0314。
- **Corpus and knowledge boundary:** V01 の本文。
- **Warrant class:** OBSERVATION（誰が言ったか）、INFERENCE（三つに分けること）。
- **Confidence and reason:** 高。
- **Support:** WW-X-0332、0337、0306。〔V01 s013.b0054〕〔V01 s018.b0225〕〔V01 s022.b0105〕〔V01 s024.b0077〕〔V01 s016.b0117〕〔V01 s016.b0195〕〔V01 s014.b0259〕〔V01 s014.b0369〕〔V01 s025.b0228–0283〕〔V01 s026.b0355–0356〕。
- **Counterevidence:** 第九章の師の説明は、当事者の説明として、疑われないまま章を閉じる〔V01 s019.b0229–0256〕。
- **Strongest rival:** 短い話では、事情は誰かに説明させるしかない。形の都合で、意味はない。
- **Discriminator:** 覆す言葉も裏づける言葉もない章に、後の巻で別の言い分が置かれること。
- **Selection rule:** 章の中心の事情を誰が言ったかを、章ごとに一つずつ記録した。語り手自身が見て組み立てた章（第九、十三章）は入らない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.3。F 6。
- **Current authority:** 第一巻の巻末で立てた版（v1）。 後の版は WW-C-0393.v2（WW-R-9004、2026-12-23）。

### WW-C-0393.v2

- **Proposition:** 土地や他人の事情は、ほとんど、誰か一人の言い分として渡される。その言い分の行く末は三つに分かれる。後で覆るもの、後で裏づけられるもの、確かめられないままのもの。だから、伝聞は誤りである、とも、当事者の話は正しい、とも、巻の規則として言えない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、WW-U-0302〜0312、0314。ほかの巻には及ぼさない。
- **Corpus and knowledge boundary:** V01 の本文。
- **Warrant class:** OBSERVATION（誰が言ったか）、INFERENCE（三つに分けること）。
- **Confidence and reason:** 高。
- **Support:** WW-X-0332、0337、0306。〔V01 s013.b0054〕〔V01 s018.b0225〕〔V01 s022.b0105〕〔V01 s024.b0077〕〔V01 s016.b0117〕〔V01 s016.b0195〕〔V01 s014.b0259〕〔V01 s014.b0369〕〔V01 s025.b0228–0283〕〔V01 s026.b0355–0356〕。
- **Counterevidence:** 第九章の師の説明は、当事者の説明として、疑われないまま章を閉じる〔V01 s019.b0229–0256〕。 この章は選び方に入れる。章の中では別の言い分が出ないので、三つ目の行く末に近い。
- **Strongest rival:** 短い話では、事情は誰かに説明させるしかない。形の都合で、意味はない。
- **Discriminator:** 覆す言葉も裏づける言葉もない章に、後の巻で別の言い分が置かれること。 五巻の規則と言うには、第二巻から第五巻の全部の単位を、同じ問いで数える必要がある。まだ数えていない。
- **Selection rule:** 章の中心の事情を誰が言ったかを、章ごとに一つずつ記録した。第九章は師の打ち明けとして入る〔V01 s019.b0229–0256〕。第十三章は語り手自身が見た章、第一章は語り手の推し当てと本人の言葉が交ざる章なので入れない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.3。F 6。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-0393.v1。改訂は WW-R-9004。

### WW-C-0394.v1

- **Proposition:** 語り手は、出来事を偽って聞き手に伝えることはないと見えるが、知っていることや決めたことを後に回すことは、五つの章でする。第一、四、八、十二章では、開いた後に疑問が閉じる。第十章だけが、開いても閉じない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、WW-U-0301、0304、0308、0310、0312。 追記 — WW-CP-01（2026-12-23、WW-R-9017）：範囲は V01。五巻の言い方は WW-C-9002。
- **Corpus and knowledge boundary:** V01 の本文。第四、十章は同定の条件付き。
- **Warrant class:** OBSERVATION（位置）、INFERENCE（働き）。
- **Confidence and reason:** 高（五つの例）。中から高（偽りがないという否定）。
- **Support:** WW-X-0336。〔V01 s009.b0403–0405〕〔V01 s009.b0461〕〔V01 s014.b0293〕〔V01 s014.b0376〕〔V01 s018.b0153–0154〕〔V01 s024.b0136〕〔V01 s024.b0172–0176〕〔V01 s026.b0297〕〔V01 s026.b0301〕。
- **Counterevidence:** 第八章は、伏せたのか忘れていたのかが、笑いの中で曖昧である。
- **Strongest rival:** 謎を作るための普通の手順で、語り手の性質とは関係がない。
- **Discriminator:** 伏せることを、語りの手順として説明する言葉。どの章にもない。近い言葉は二つある。第十二章は隠れた動機を言い〔V01 s026.b0301–0307〕、第八章は忘れていたと言う〔V01 s018.b0152–0155〕。
- **Selection rule:** 語られた場面の中で知っていた、または決めていたと、後の行が示すものだけを数えた。単なる省略は入れない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.8。0395 と合わせて読む。

### WW-C-0395.v1

- **Proposition:** 語り手の言葉は、人に言う台詞、声に出さない返事、聞き手に向けた地の文の、三つの道を通る。三つの食い違いが、この語りの笑いと距離の主な出どころであり、どの道に属するかが決まらない行が残る。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、全単位。
- **Corpus and knowledge boundary:** V01 の本文。
- **Warrant class:** OBSERVATION（例）、INFERENCE（三つに分けること）。
- **Confidence and reason:** 高（区別）。中から高（笑いの主な出どころという評）。
- **Support:** 〔V01 s012.b0072–0092〕〔V01 s014.b0022–0029〕〔V01 s016.b0200〕〔V01 s025.b0198〕〔V01 s031.b0207–0210〕。WW-LW の各単位の記録。
- **Counterevidence:** 重い場面では、三つが近づくか、地の文が黙る〔V01 s024.b0191〕〔V01 s031.b0057〕。
- **Strongest rival:** 丁寧な話し方と、砕けた地の文の、二つの調子の差だけで足りる。
- **Discriminator:** 声に出した後で相手が応じることによって、属し方が決まる行〔V01 s016.b0176–0180〕。
- **Selection rule:** 各章の会話の場面から、地の文が相手の言葉に応じる行を集めた。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) F 7。E 4.8。演技のある版では、声に出したかどうかを決めなければならなくなる。

### WW-C-0396.v1

- **Proposition:** 語り手が手を出すか出さないかは、一つの方針では説明できない。その場で片づくこと、元に戻せることには手を出す例が多いが、危険のない場面での沈黙と、危険な場面での加勢が、それを崩す。最も重い不作為には、理由が書かれない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、手を貸すかどうかが問題になる三十四の場面。
- **Corpus and knowledge boundary:** V01 の本文。第二、四、十、十一章は同定の条件付き。
- **Warrant class:** OBSERVATION（場面）、INFERENCE（基準がないこと）。
- **Confidence and reason:** 中から高。分類は S-CHAR のもので、独立に二度分けてはいない。主任は位置を確かめた。
- **Support:** WW-X-0318。WW-OP の各行。〔V01 s009.b0096–0105〕〔V01 s012.b0168–0184〕〔V01 s012.b0217–0244〕〔V01 s016.b0223–0235〕〔V01 s016.b0302–0308〕〔V01 s017.b0203–0209〕〔V01 s024.b0140–0166〕〔V01 s024.b0181–0183〕〔V01 s026.b0143–0145〕〔V01 s026.b0301–0326〕。
- **Counterevidence:** 本人は第十二章で、関係がない、命をかける意味が分からない、と、はっきりした基準を言う〔V01 s026.b0304〕。
- **Strongest rival:** 危険を避けるという母の約束に従っている。または、短い話の主人公に求められる行いをしている。
- **Discriminator:** 理由を言わない場面に、後から理由が与えられること。
- **Selection rule:** 頼まれたか、能力があったか、費用は何か、を場面ごとに分けて書いた。できなかったのか、しなかったのかが決まらない場面は、未決とした。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.2、E 5、F 1。〈見捨てた〉と書かない。

### WW-C-0397.v1

- **Proposition:** 留まってほしい、一緒にいてほしいという誘いは五例あり、すべて断られるが、理由は揃わない。再会や再訪の言葉は六つあり、旅先で一日会っただけの相手への二つは取り下げられ、師、母、サヤに関わる四つは取り下げられない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、WW-U-0301、0306、0309、0310、0312、0313、0314。
- **Corpus and knowledge boundary:** V01 の本文。第十章は同定の条件付き。
- **Warrant class:** OBSERVATION。
- **Confidence and reason:** 高（数と分布）。違いの原因については主張しない。
- **Support:** WW-X-0329〜0331。〔V01 s009.b0481–0492〕〔V01 s016.b0277–0281〕〔V01 s024.b0152–0154〕〔V01 s026.b0402–0408〕〔V01 s031.b0055–0057〕〔V01 s011.b0033〕〔V01 s016.b0307〕〔V01 s021.b0017〕〔V01 s024.b0163〕〔V01 s027.b0095–0098〕〔V01 s031.b0323〕。
- **Counterevidence:** 第十四章では、泊まりの誘いは断るが、もう一日の招きは受ける。第六章でも、食事の誘いは受ける。 追記 — WW-CP-01（2026-12-23、WW-R-9016）：V01 の外の反例：〔V04 s021.b0379〕では、語り手の方から同行を申し出る。相手は記憶を失い、日記の取り違えの後である。数は V01 の五例のまま。
- **Strongest rival:** 旅人を主人公にする形の上の必要で、留まれば話が終わる。
- **Discriminator:** 留まる章が後の巻に現れること。 Added — WW-TX-0007 (2026-12-23): In the serial of V07, イレイナ seven years later teaches at the academy for half a year 〔V07 s030.b0006〕. This counts as a story of staying, but she did not stay because she was invited; she entered of her own accord to settle an affair 〔V07 s036.b0098–0104〕. The proposition that invitations are declined is not touched. That the person of V07 is the same person on the same journey as the narrator of V01 is undecided at the journey tier (WW-X-2122).
- **Selection rule:** その場を去ることを止める言葉だけを、誘いに数えた。仕事の依頼と食事の誘いは別にした。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.5。F 1。

### WW-C-0398.v1

- **Proposition:** 師が弟子にした瓶の稽古を、弟子はサヤに、ほぼ同じ形で使う。説明の言葉、失敗の繰り返し、教える側の態度が対応し、生徒たちへの授業では、弟子が師の教え方を意識して真似る。しかしサヤとの場面では、由来を言わない。
- **Scope class and boundary:** CROSS_UNIT、WW-U-0301、0309、0314。
- **Corpus and knowledge boundary:** V01 の本文。
- **Warrant class:** OBSERVATION（形の一致と、第十四章の本人の言葉）、INFERENCE（第一章が師の形を引き継ぐこと）。
- **Confidence and reason:** 中。形の一致は強いが、第一章に由来の言葉がない。
- **Support:** WW-X-0319。〔V01 s009.b0343–0358〕〔V01 s019.b0287–0307〕〔V01 s031.b0125〕〔V01 s031.b0158–0160〕。 追記 — WW-CP-01（2026-12-23、WW-R-9016）：同じ師の下の修行は、〈私〉たちが共にする〔V03 s032.b0533〕。瓶の稽古は後の巻に見つからない。
- **Counterevidence:** 魔法の初歩の稽古として、世に広く行われているものかもしれない。
- **Strongest rival:** 世の普通の稽古で、受け渡しではない。
- **Discriminator:** 別の教え手が、同じ稽古を使うか使わないか。
- **Selection rule:** 瓶の幸せ（第六章）は、別の物なので入れない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.4。教えの受け渡しを、人格の受け継ぎと言い換えない。

### WW-C-0399.v1

- **Proposition:** この巻の世界の規則は、一つの章で一般論として言われ、別の章の場面で支えられるか、狭められる。どれも、見えた範囲のものであり、世界の全体の規則とは書けない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、WW-U-0301、0304、0307、0310、0311、0312、0314。
- **Corpus and knowledge boundary:** V01 の本文。
- **Warrant class:** OBSERVATION。
- **Confidence and reason:** 高。
- **Support:** E 4.6 の表。〔V01 s009.b0206〕〔V01 s024.b0066–0067〕〔V01 s029.b0060–0065〕〔V01 s014.b0008〕〔V01 s014.b0078〕〔V01 s029.b0087〕〔V01 s017.b0005〕〔V01 s029.b0134〕〔V01 s026.b0380〕。
- **Counterevidence:** 貨幣の規則は、二つの章で同じ値として現れ、比較的よく支えられている。
- **Strongest rival:** 規則は固定した設定で、例外は話の都合である。
- **Discriminator:** 規則に反する場面が、説明なしに後の巻に現れること。
- **Selection rule:** 二つ以上の章に材料のある規則だけを表に入れた。一例だけのもの（高く飛ぶと疲れる、代償）は、一例と書いた。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.6。

### WW-C-0400.v1

- **Proposition:** 国の落ち着きが、それを保つ働きか決まりと一緒に説明されるのは、第十一章と第十四章の国である。一方は区域が互いを見下すことで鬱憤を逃がし、他方は魔法を使える側が譲る。第七章の国は平和だと言われるが、そういう説明を持たない。語り手はどの国にも、公平かどうかの判定を下さない。
- **Scope class and boundary:** CROSS_UNIT、WW-U-0311、0314。対照として WW-U-0307。
- **Corpus and knowledge boundary:** V01 の本文。第十一章は同定の条件付き。
- **Warrant class:** OBSERVATION（誰がどう説明するか）、INFERENCE（並べること）。説明の中身は、住人の女性の申告である。
- **Confidence and reason:** 中。例が二つで、どちらの説明も一人の口による。
- **Support:** WW-X-0334、0351。〔V01 s025.b0276–0282〕〔V01 s029.b0141〕〔V01 s025.b0299〕〔V01 s031.b0193〕。
- **Counterevidence:** 第十四章の国には、ゆがみの証拠がほとんどない。第七章の国では、決まらないまま時が過ぎ、住民は看板に従わない〔V01 s017.b0069–0072〕〔V01 s017.b0214〕。決まらないことを平穏の一因と推すことはできるが、誰かの狙いとしては書かれず、二人が決めないのは互いの得手を拒むからである〔V01 s017.b0153–0155〕〔V01 s017.b0199〕。
- **Strongest rival:** 国ごとの思いつきで、平和という共通の問いはない。
- **Discriminator:** 平和という語が、それを保つ決まりの説明と一緒に、後の巻でも使われるかどうか。
- **Selection rule:** 住む人の穏やかな暮らしが描かれるか言われ、しかも、それを保つ働きか決まりの説明がある国だけを入れた。第七章は説明がないので、対照に置いた。第一章の入国の条件は、平穏の説明ではないので入れず、WW-X-0352 で扱う。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.6。理想の国に近づく並びと読まない。

### WW-C-0401.v1

- **Proposition:** 侮られるか腹を立てるかして杖を取る場面は四つある。人に当てたのは第十一章だけで、第四章では人の座るベンチを壊し、第二章と第八章では、声がかかって止まる。侮りに必ず魔法で返す人だとも、決して返さない人だとも言えない。
- **Scope class and boundary:** CROSS_UNIT、WW-U-0302、0304、0308、0311。
- **Corpus and knowledge boundary:** V01 の本文。第二、四、十一章は同定の条件付き。
- **Warrant class:** OBSERVATION。
- **Confidence and reason:** 高（四例と結果）。
- **Support:** WW-X-0335。〔V01 s012.b0090–0092〕〔V01 s014.b0037–0041〕〔V01 s018.b0166–0174〕〔V01 s025.b0147–0148〕。
- **Counterevidence:** 〔V01 s022.b0052–0053〕と〔V01 s025.b0142〕と〔V01 s029.b0261〕では、杖を出さない。
- **Strongest rival:** 誇張した笑いの型で、人物の性質の証拠にはならない。
- **Discriminator:** 止める声のない場面で、自分で杖を下ろす例。この巻にはない。
- **Selection rule:** 身を守るための魔法〔V01 s014.b0340–0345〕と、稽古と試験は入れない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.7。

### WW-C-0402.v1

- **Proposition:** 語り手は、自分の動機を、行いよりも小さく、または冷たく言うことが多い。ただし、自分の得のための偽りを平らに言う箇所と、言葉も行いも冷たい箇所があるので、言葉をいつも割り引けば温かい内面に着く、とは言えない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、主に WW-U-0301、0310、0312、0314。
- **Corpus and knowledge boundary:** V01 の本文。第十章は同定の条件付き。
- **Warrant class:** OBSERVATION（言葉と行い）、INFERENCE（傾き）。
- **Confidence and reason:** 中から高。第十二章では、作中の人と本人が、同じことを言う。
- **Support:** 〔V01 s009.b0084〕〔V01 s009.b0298〕〔V01 s022.b0132〕〔V01 s026.b0285–0286〕〔V01 s026.b0304–0307〕〔V01 s031.b0057〕。
- **Counterevidence:** 〔V01 s014.b0104–0105〕〔V01 s024.b0035〕〔V01 s026.b0399–0413〕。
- **Strongest rival:** 動機の言葉は、そのまま本音で、行いのほうが状況に押されたものである。
- **Discriminator:** 動機を大きく、または温かく言いすぎる例の数。この巻では、ほとんど見つからない。 追記 — WW-TX-0006（2026-12-23）：第六巻では、自分の親切を小さく言うか言わない例が三つの形で出る。良い行いを自分からは言わない（第六章〔V06 s028.b0326–0342〕と〔V06 s028.b0348–0360〕）、軽い訳を先に言う（第八章〔V06 s036.b0662–0664〕）、別の訳を後で足す（第一章。断る言葉は〔V06 s011.b0554–0556〕、訳は〔V06 s011.b0560–0561〕と〔V06 s011.b0586〕）である。温かく言いすぎる例は、見つけた限りない。得の側も、いつも大きく言うのではない。騙し取った金のことは小さく言う〔V06 s028.b0349〕。命題の範囲は第一巻のままとし、第六巻の言い方は WW-C-1825 が受ける。 Added — WW-TX-0007 (2026-12-23): In V07 too there is, as far as found, no instance of saying it too warmly. The form of saying it small is taken up by WW-C-1825.v2.
- **Selection rule:** 動機の言葉と、同じ場面の行いが両方ある所だけを比べた。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) F 1。E 4.8。

### WW-C-0403.v1

- **Proposition:** 第九章と第十四章を通して、師弟の関係は向きを変える。認めてほしいと、叫ばなければ言えなかった弟子が、褒めてほしいと平らに言えるようになり、待つ側だった弟子が、去る側になる。しかし、別れが辛いという気持ちは、どちらの章でも相手には言われない。
- **Scope class and boundary:** CROSS_UNIT、WW-U-0309、0314。
- **Corpus and knowledge boundary:** V01 の本文。
- **Warrant class:** OBSERVATION（二つの章の言葉）、INFERENCE（向きの変化）。
- **Confidence and reason:** 高（言葉の違い）。中から高（関係の変化）。
- **Support:** WW-X-0322、0330。〔V01 s019.b0217〕〔V01 s031.b0077–0078〕〔V01 s021.b0014–0018〕〔V01 s031.b0323–0327〕〔V01 s029.b0337–0342〕〔V01 s031.b0056–0057〕。
- **Counterevidence:** 第九章の終わりには、すでに軽口が出ている〔V01 s019.b0267–0277〕。変化の大半は、その一年の中で起きたとも読める。
- **Strongest rival:** 三年の時間で大人になっただけで、関係の変化ではない。
- **Discriminator:** 離れている間の二人のやり取りが示されること。
- **Selection rule:** 二人が同じ場にいる二つの章だけを比べた。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) F 2。WW-REL の該当行。

### WW-C-0404.v1

- **Proposition:** イレイナの母は、ニケの冒険譚の作者の旅の魔女であり、フランはその弟子である、という像が、四つの章に分けて置かれ、読者はそれを組み立てるように導かれる。しかし、本文はそれを言わず、確かめない。
- **Scope class and boundary:** CROSS_UNIT、WW-U-0301、0309、0313、0314。第十一章の旅の魔女は入れない。
- **Corpus and knowledge boundary:** V01 の本文。〔外部知識の混入の疑い〕
- **Warrant class:** HYPOTHESIS（像）、OBSERVATION（材料の配置）。
- **Confidence and reason:** 中（像が正しいこと）。高（読者を導く配置であること）。像は、外部の知識がなくても材料から組み立てられるが、主任は無関係だと保証できない。
- **Support:** WW-X-0311〜0313。〔V01 s021.b0012〕〔V01 s027.b0010〕〔V01 s027.b0036〕〔V01 s029.b0395〕〔V01 s031.b0002–0018〕。
- **Counterevidence:** 娘は母を魔道士と呼ぶ〔V01 s027.b0036〕〔V01 s009.b0119〕。本の作者に家族がいるとは、どこにも書かれない。母の腕と用意は、よく備えた親のものとしても説明がつく。
- **Strongest rival:** フーラはフランが自分になぞらえた人物にすぎず、母は、本を買い与えただけの読者である。
- **Discriminator:** 母か師が、本の作者を名指すこと。作者が別の人として現れること。
- **Selection rule:** 母、本、師の三つのうち、二つ以上が同じ箇所に出る行だけを材料にした。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。F 3。J。この像を前提に、母の行いを説明しない。
- **Current authority:** 第一巻の巻末で立てた版（v1）。 後の版は WW-C-0404.v2（WW-R-9005、2026-12-23）。

### WW-C-0404.v2

- **Proposition:** 第一巻は、イレイナの母、ニケの冒険譚の作者、フランの師を、一人の旅の魔女とみる像を四つの章に分けて置き、読者を組み立てに導く。本文はそれを言わない。第五巻の終わりでは、〈フランの師〉に当たる番号が二つある。第三巻第七章の手紙の受け手（WW-SUB-172）と、第五巻第四章の師匠（WW-SUB-308）である。像は、四つの辺に分けて扱う。一、手紙の受け手とイレイナの母。手紙は受け手がイレイナの親であることまで言い、母であることは高い、可能（WW-X-0944）。二、手紙の受け手と第四章の師匠。高い、可能（WW-X-1518）。三、第四章の師匠と作者。高い、可能（WW-X-1560）。四、第四章の師匠と母。中から高、可能（WW-X-1559）。どれも確認ではないので、この人々を一人と書かない。
- **Scope class and boundary:** CROSS_UNIT。V01 の WW-U-0301、0309、0313、0314。第十一章の旅の魔女は入れない。四つの辺は V05 の終わりまで。
- **Corpus and knowledge boundary:** V01 の本文と、挙げた V03、V05 の行。〔外部知識の混入の疑い〕
- **Warrant class:** HYPOTHESIS（像）、OBSERVATION（材料の配置）。
- **Confidence and reason:** 中（像が正しいこと）。高（読者を導く配置であること）。像は、外部の知識がなくても材料から組み立てられるが、主任は無関係だと保証できない。 四つの辺は、それぞれの縁の強さに従う。辺を並べて、像の強さを上げない。
- **Support:** WW-X-0311〜0313、0944、1518、1559、1560。〔V01 s021.b0012〕〔V01 s027.b0010〕〔V01 s027.b0036〕〔V01 s029.b0395〕〔V01 s031.b0002–0018〕〔V03 s019.b0008〕〔V05 s029.b0484–0504〕。
- **Counterevidence:** 娘は母を魔道士と呼ぶ〔V01 s027.b0036〕〔V01 s009.b0119〕。本の作者に家族がいるとは、どこにも書かれない。母の腕と用意は、よく備えた親のものとしても説明がつく。 魔道士の語は、魔法の使える人全体を指すこともある〔V01 s009.b0119〕ので、この反証は弱い。壁の年の計算は、発案が娘の誕生より前なら、一人とする読みに不利である（WW-R-9023）。フランは師匠と作者を並べて言う〔V05 s029.b0504〕ので、二人とも読める。
- **Strongest rival:** フーラはフランが自分になぞらえた人物にすぎず、母は、本を買い与えただけの読者である。
- **Discriminator:** 母か師が、本の作者を名指すこと。作者が別の人として現れること。
- **Selection rule:** 母、本、師のどれかについて、経歴か同定に関わることを言う行を集めた。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。F 3。J。この像を前提に、母の行いを説明しない。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-0404.v1。改訂は WW-R-9005。 後の版は WW-C-0404.v3（WW-R-9062、2026-12-23）。

### WW-C-0404.v3

- **Proposition:** 第一巻は、イレイナの母、ニケの冒険譚の作者、フランの師を、一人の旅の魔女とみる像を四つの章に分けて置き、読者を組み立てに導く。本文はそれを言わない。第五巻の終わりでは、〈フランの師〉に当たる番号が三つある。第三巻第七章の手紙の受け手（WW-SUB-172）、第三巻第十二章の師匠（WW-SUB-213）、第五巻第四章の師匠（WW-SUB-308）である。213 との縁（WW-X-0986、1517、どちらも中）は、像の辺に数えない。像は、四つの辺に分けて扱う。一、手紙の受け手とイレイナの母。手紙は受け手がイレイナの親であることまで言い、母であることは高い、可能（WW-X-0944）。二、手紙の受け手と第四章の師匠。中から高、可能（WW-X-1518）。三、第四章の師匠と作者。中から高、可能（WW-X-1560）。四、第四章の師匠と母。中から高、可能（WW-X-1559）。どれも確認ではないので、この人々を一人と書かない。
- **Scope class and boundary:** CROSS_UNIT。V01 の WW-U-0301、0309、0313、0314。第十一章の旅の魔女は入れない。四つの辺は V05 の終わりまで。
- **Corpus and knowledge boundary:** V01 の本文と、挙げた V03、V05 の行。〔外部知識の混入の疑い〕
- **Warrant class:** HYPOTHESIS（像）、OBSERVATION（材料の配置）。
- **Confidence and reason:** 中（像が正しいこと）。高（読者を導く配置であること）。像は、外部の知識がなくても材料から組み立てられるが、主任は無関係だと保証できない。 四つの辺は、それぞれの縁の強さに従う。辺を並べて、像の強さを上げない。第二と第四の辺は同じ文に立ち、第三の辺は別の、もう一段の推論である（WW-R-9063）。
- **Support:** WW-X-0311〜0313、0944、1518、1559、1560。〔V01 s021.b0012〕〔V01 s027.b0010〕〔V01 s027.b0036〕〔V01 s029.b0395〕〔V01 s031.b0002–0018〕〔V03 s019.b0008〕〔V05 s029.b0484–0504〕。
- **Counterevidence:** 娘は母を魔道士と呼ぶ〔V01 s027.b0036〕〔V01 s009.b0119〕。本の作者に家族がいるとは、どこにも書かれない。母の腕と用意は、よく備えた親のものとしても説明がつく。 魔道士の語は、魔法の使える人全体を指すこともある〔V01 s009.b0119〕ので、この反証は弱い。壁の年の計算は、発案が娘の誕生より前なら、一人とする読みに不利である（WW-R-9023）。フランは師匠と作者を並べて言う〔V05 s029.b0504〕ので、二人とも読める。
- **Strongest rival:** フーラはフランが自分になぞらえた人物にすぎず、母は、本を買い与えただけの読者である。
- **Discriminator:** 母か師が、本の作者を名指すこと。作者が別の人として現れること。
- **Selection rule:** 母、本、師のどれかについて、経歴か同定に関わることを言う行を集めた。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 3。F 3。J。この像を前提に、母の行いを説明しない。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。強さは、その二つの節ではなく WW-R-9063 による。
- **Current authority:** WW-CP-01 の版（v3、2026-12-23）。前の版は WW-C-0404.v2。改訂は WW-R-9062。

### WW-C-0405.v1

- **Proposition:** 多くの章は、最後の帰結の手前で止まり、去った土地のその後は語られない。止まることに重さを持たせるのは、止まった所に読み手の注意を向ける言葉を置く第六章と第十章で、第三、五、七章では、話の軽い切り上げとして働く。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）。
- **Corpus and knowledge boundary:** V01 の本文。第十章は同定の条件付き。
- **Warrant class:** OBSERVATION（章の終わり）、INFERENCE（重さの違い）。
- **Confidence and reason:** 高（分布）。中から高（重さ）。
- **Support:** 〔V01 s016.b0302–0308〕〔V01 s024.b0035〕〔V01 s024.b0168〕〔V01 s017.b0221–0224〕〔V01 s013.b0078〕〔V01 s015.b0165〕。反対側に〔V01 s011.b0027〕〔V01 s018.b0277〕〔V01 s029.b0388〕。 追記 — WW-CP-01（2026-12-23、WW-R-9016）：後の巻で、去った土地の行く末が語り手に知られないまま止まる例：V03 第三章と第十章。行く末が場面として見える例外は、見つけた限りで三つ：V03 第六章の一年後〔V03 s018.b0333–0345〕、V04 第二章の一年後〔V04 s014.b0174–0178〕、V05 第六章に出る V02 第三章の二人〔V05 s021.b0157〕。
- **Counterevidence:** 第四章、第九章、第十二章の城の話では、主な疑問が章の中で閉じる。
- **Strongest rival:** 短編の普通の終わり方である。
- **Discriminator:** 去った土地の消息が、後の巻で語られること。 Added — WW-TX-0007 (2026-12-23): An instance in which news of a land that was left is told in a later volume appears in V07. The academy and the bakery of V06 chapter 8 become scenes again seven years later (WW-X-2119, 2120, both confirmed). Since these are not lands of V01, the proposition is not changed.
- **Selection rule:** 章の中心の出来事の結果が、語り手に知られたかどうかで分けた。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.9。

### WW-C-0406.v1

- **Proposition:** 口絵と挿絵は、本文の順より先に、語り手の名、師の姿、別れの花びらを読者に渡す。画像は、本文にない表情を足し、二箇所で本文と食い違う。したがって、筋の事実の根拠にはしない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、s000〜s035 の画像。
- **Corpus and knowledge boundary:** V01 の画像と本文。
- **Warrant class:** OBSERVATION（画像と配置）、INFERENCE（読む順への働き）。
- **Confidence and reason:** 高（食い違い）。中から高（働き）。
- **Support:** 〔V01 画像 images/00002.jpeg、配置 s002.b0001〕〔V01 画像 images/00003.jpeg、配置 s003.b0001〕〔V01 画像 images/00004.jpeg、配置 s004.b0001〕〔V01 画像 images/00016.jpeg、配置 s020.b0001〕〔V01 画像 images/00022.jpeg、配置 s028.b0001〕〔V01 s031.b0302–0318〕〔V01 s019.b0026〕〔V01 s027.b0116–0120〕〔V01 s027.b0140–0142〕。 追記 — WW-CP-01（2026-12-23、WW-R-9016）：V05 の口絵は、本文と魔女名が食い違う〔V05 画像 images/00003.jpeg、配置 s003.b0001〕〔V05 s019.b0042–0043〕。画像を事実の根拠にしない理由が増える。
- **Counterevidence:** 口絵の文字だけからは、どの場面のものか分からないので、先回りの働きには限りがある。
- **Strongest rival:** 口絵は商品の案内で、読書の順には入らない。
- **Discriminator:** 口絵を見ずに読んだ読み手の反応。この巻の作業では試していない。
- **Selection rule:** 二十六点の画像をすべて開き、本文と比べられるものは全部比べた。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) G 2、G 3。

### WW-C-0407.v1

- **Proposition:** 語り手は、目の前の出来事を、読んだ物語に重ねて考えることがある。第二章と第六章では推論の道具として、第八章と第十一章では語りの飾りとして働く。道具として使われる時、本は半分しか役に立たない。
- **Scope class and boundary:** CROSS_UNIT、WW-U-0302、0306、0308、0311、0313。
- **Corpus and knowledge boundary:** V01 の本文。第二、十一章は同定の条件付き。
- **Warrant class:** OBSERVATION（四例）、INFERENCE（働き）。
- **Confidence and reason:** 中。例が四つで、働きが揃わない。
- **Support:** WW-X-0340、0326、0328。〔V01 s012.b0145–0152〕〔V01 s016.b0052–0053〕〔V01 s016.b0297–0300〕〔V01 s018.b0135〕〔V01 s025.b0044–0045〕〔V01 s025.b0119〕〔V01 s027.b0008–0012〕。
- **Counterevidence:** 第十四章では、本は推論でも飾りでもなく、師との話題である〔V01 s031.b0003–0018〕。
- **Strongest rival:** よく知られた話を引いて、読者に分かりやすくしているだけである。
- **Discriminator:** 本の筋に従って行動を選ぶ場面。この巻にはない。
- **Selection rule:** 作中の物語が、題か筋で名指される箇所をすべて集めた。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.10。

### WW-C-0408.v1

- **Proposition:** 何かを成し遂げるとき人は孤独だ、というサヤへの教えは、語り手自身の来歴とは合わない。彼女は、一人で学ぶ年月と、母と師に支えられた年月を、両方持っている。本文はこの食い違いに触れない。
- **Scope class and boundary:** CROSS_UNIT、WW-U-0301、0309、0313。
- **Corpus and knowledge boundary:** V01 の本文。
- **Warrant class:** CONTRADICTION（教えと来歴）、INFERENCE（その場のための言葉という説明）。
- **Confidence and reason:** 高（食い違い）。中（説明）。
- **Support:** 〔V01 s009.b0461〕〔V01 s009.b0492〕〔V01 s009.b0506〕〔V01 s027.b0034–0039〕〔V01 s019.b0229–0236〕。
- **Counterevidence:** 教えは同じ場面の中で、独りではないという言葉によって和らげられる〔V01 s009.b0506〕。試験に臨む時には、確かに一人である。
- **Strongest rival:** 助けがあっても、最後にするのは自分だという意味で、矛盾ではない。
- **Discriminator:** 語り手が自分の修行を、助けられた経験として、人に話すこと。
- **Selection rule:** 教えの文と、来歴の二つの章だけを比べた。旅の章の一人でいることは入れない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) F 1。E 5。

The next five claims are also recorded in annex section K. They draw on units other than the one under which the annex lists them, so they are repeated here unchanged, with two lines added to each: the units drawn on, and the corpus boundary. Their selection rule is the comparison named in the proposition; none of them is a pattern claim over the whole volume.

### WW-C-0346.v1

- **Proposition:** 兄妹の認知は、第三章で伝聞として語られた連れ去りを、当人の言葉で覆す。巨漢が救出を先へ延ばしていたことに実害がなかったのは、妹が被害者でなかったからであり、彼の判断が正しかったからではない。
- **Scope class and boundary:** LOCAL_UNIT、WW-U-0308（第三章の伝聞の位置は照合の事実として添える）。
- **Units drawn on:** WW-U-0303、WW-U-0308。
- **Corpus and knowledge boundary:** V01 の本文だけ。
- **Warrant class:** OBSERVATION（妹の言葉、兄の受け入れ）、INFERENCE（先送りの評価）。
- **Confidence and reason:** 高。ただし妹の説明は自己申告である。
- **Support:** WW-E-0466、0467。〔V01 s018.b0224–0227〕〔V01 s018.b0258〕〔V01 s013.b0054–0055〕。
- **Counterevidence:** 妹の説明を確かめる場面はない。
- **Strongest rival:** 妹は体裁のために言い繕っている。本文に支えはない。
- **Discriminator:** 当時の交際相手の登場や、第三者の証言。本文にはない。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D 因果、D 結末。同じ出来事の語り直しとしての記録は WW-X-0306。

### WW-C-0378.v1

- **Proposition:** 旅の章でのイレイナの不関与は、母の一つ目の約束と両立するが、それに由来するとは言えない。本人は、言われなくても守ると考え、旅の章は約束に触れない。約束には限定があり、第十二章の加勢を違反とも断じられない。
- **Scope class and boundary:** SUBJECT、WW-SUB-001。第十二章までの範囲。
- **Units drawn on:** WW-U-0313。比べた範囲は WW-U-0301〜0312 の旅の章。
- **Corpus and knowledge boundary:** V01 の本文だけ。
- **Warrant class:** OBSERVATION（文言と不言及）、INFERENCE（両立）。
- **Confidence and reason:** 高（原因と言えないこと）。中（両立の範囲）。
- **Support:** WW-E-0557、0558。〔V01 s026.b0304–0306〕。
- **Counterevidence:** 巻の配列は、最も大きく首を突っ込んだ章の直後に、この約束を置く。
- **Strongest rival:** 構えは約束の履行で、第十二章は初めての違反である。
- **Discriminator:** イレイナが約束を自分の行動の理由として挙げること。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D 行為。照合は、後からのものだと必ず書く。

### WW-C-0380.v1

- **Proposition:** 同じ年月が、第九章では認められない苦しさとして、この章では旅のための努力として語られる。修行の効き目についても、第九章は師の見立て（我慢のしすぎ）を、この章は両親の見立て（調子に乗ること）を自分の言葉にする。また、母と師に教わった来歴は、人は一人でなければ成し遂げられないという第一章の教説と合わない。
- **Scope class and boundary:** SUBJECT、WW-SUB-001。WW-U-0301、0309、0313。
- **Units drawn on:** WW-U-0301、WW-U-0309、WW-U-0313。
- **Corpus and knowledge boundary:** V01 の本文だけ。
- **Warrant class:** OBSERVATION（語の一致と来歴）、INFERENCE（まとめ方の違い）、CONTRADICTION（教説と来歴の間）。
- **Confidence and reason:** 中。語の一致は確かで、両親の見立てを受け入れたという解釈は低い。
- **Support:** WW-E-0554、0555、0560。〔V01 s009.b0492〕〔V01 s019.b0236〕〔V01 s019.b0246〕〔V01 s019.b0258–0262〕。
- **Counterevidence:** 教説は、サヤを離すための言葉として場面の中で働いていた。経験の報告とは限らない。
- **Strongest rival:** 二つの章の違いは、話題の違いにすぎず、自己像の揺れを示さない。
- **Discriminator:** 語り手が修行と家族をまとめて振り返る箇所。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D 語り、D 行為。第一章の言葉を噓と呼ばない。

### WW-C-0387.v1

- **Proposition:** 母、ニケ、フーラ、師について、この章は材料を最も濃く並べ、誰にも結ばせない。読む側は、母がニケで師の師だという仮説に導かれる（中）。確かなのは、母を最もよく知るはずの語り手が、最も少なくしか推し量らないという形である。
- **Scope class and boundary:** LOCAL_UNIT と、参照する第九章と第十三章の箇所。
- **Units drawn on:** WW-U-0309、WW-U-0313、WW-U-0314。
- **Corpus and knowledge boundary:** V01 の本文だけ。
- **Warrant class:** OBSERVATION（材料と反応）、HYPOTHESIS（同定）。
- **Confidence and reason:** 高（形）。中（母とニケ）、低から中（師とフーラ）。要の一言が、本人の手ではぐらかされる。〔外部知識の混入の疑い〕
- **Support:** WW-E-0576。〔V01 s029.b0395〕〔V01 s031.b0002–0018〕〔V01 s027.b0010〕〔V01 s027.b0036〕〔V01 s027.b0120–0133〕。 追記 — WW-CP-01（2026-12-23、WW-R-9016）：V05 の材料。前半（師と作者を結ばせない）：〔V05 s029.b0495–0496〕〔V05 s029.b0515–0520〕。後半（母について推し量らない）：〔V05 s029.b0531–0532〕の短い返事だけで、弱い。前半の行を母の話として使えるのは、WW-X-1559 が立つ場合に限る。〔外部知識の混入の疑い〕。
- **Counterevidence:** 師は再訪の時に母と話している〔V01 s029.b0388〕ので、母の影響という見込みはそれだけで説明がつく。語り手は母を魔道士と呼ぶ。
- **Strongest rival:** 師の冗談と、用意のよい親の話で、同定は読み込みである。
- **Discriminator:** 母か師の経歴、または作者の本名の明示。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D 語り。巻としての判断は WW-X-0311、0312、0313 とともに E 3 で一度だけ行う。

### WW-C-0388.v1

- **Proposition:** 結びは、五度使われた名乗りの型を、第六章の平原と第十一章の言い回しを使って組み直し、賛辞を置かず、内側の考えを入れ、語り終える形で閉じる。次の国として想像される三つは、読者がすでに見た国の形をしており、〈まだ見ぬ世界〉という直前の文と隣り合う。時間の順の証拠にはならない。
- **Scope class and boundary:** FORM、WW-U-0314 と、前の五つの名乗り。
- **Units drawn on:** WW-U-0314。比べた章は WW-U-0301、0304、0306、0308、0311。
- **Corpus and knowledge boundary:** V01 の本文だけ。
- **Warrant class:** OBSERVATION（型の違い、列挙）、INFERENCE（働き）。
- **Confidence and reason:** 高（違い）。中（働き）。
- **Support:** WW-E-0584。〔V01 s031.b0331–0341〕〔V01 s009.b0007–0010〕〔V01 s014.b0328–0329〕〔V01 s016.b0004–0006〕〔V01 s018.b0004–0006〕〔V01 s025.b0005–0009〕。
- **Counterevidence:** 賛辞がないのは初めてではない。第四章と第六章の名乗りにもない。巻の結びに合わせた調子の違いにすぎないかもしれない。
- **Strongest rival:** 次の国の想像は、巻の初めへ戻る輪である。第一章の衝突がすでに起きている〔V01 s029.b0157〕ので、文字どおりには成り立たない。
- **Discriminator:** 該当しない。成長の証拠かどうかは、後の名乗りの型で試せる。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING_LOCAL_UNITS.md) D 語り。型の表は E 4.1。

WW-C-0638.v1 to WW-C-0653.v1 rest on units of WW-MAIN-V02 (WW-TX-0002). Chapter numbers are V02 chapters unless 第一巻 is written; the full argument of each is in section I of the [V02 reading](readings/WW_MAIN_V02_READING.md) and the sections it names. Claims that hold only while an unnamed narrator is taken to be Elaina name the unit and the reviewer's identity row. WW-C-0645 and WW-C-0651 were revised before the volume closed, in answer to the review (record in section 6 of the [transaction record](transactions/WW-TX-0002/WW_TX_0002_TRANSACTION_RECORD.md)); the versions below are the frozen ones.

### WW-C-0638.v1

- **Proposition:** 土地の規則と見えるものの支えは、作用が確かめられるもの（第八章）、振る舞いだけが見えて理由が別にあるもの（第十四章）、見る人の世界として書かれ後で覆るもの（第六章）、話者の言葉と光景によるもの（第一章、第十一章）に分かれ、差が結末を動かすのは第六章、第十一章、第十四章である。
- **Scope class and boundary:** CROSS_UNIT。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中から高。各章の支えは本文で確かめたが、分け方は読みの整理である。
- **Support:** 〔V02 s022.b0083–0089〕〔V02 s031.b0234–0236〕〔V02 s019.b0524–0539〕〔V02 s012.b0103〕〔V02 s026.b0102–0104〕。
- **Counterevidence:** 第一章と第十二章では差が結末を動かさない。
- **Strongest rival:** 規則の形（掲示か口頭か）で分けるほうがよいとする読み。
- **Discriminator:** 後の巻で、同じ形の規則が違う支えを持つ例が出るか。
- **Selection rule:** 土地の規則が話の中心にある章（第一章、第六章、第八章、第十一章、第十二章、第十四章）。第十二章は話者の言葉と観察と日記が交ざり、一つの種類に割り当てない〔V02 s029.b0067–0069〕。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（規則の支えは章ごとに種類が違う）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。

### WW-C-0639.v1

- **Proposition:** 来訪者が土地に残した影響は、第一章、第三章、第五章、第十一章、第十二章では他人の証言、噂、予言、伝聞か語り手の推量で伝わり、場面の中で直接に結果を生むのは第六章、第八章、第十四章である。〈来訪者は無力〉と〈来訪者が土地を変える〉のどちらも一般化として立たない。
- **Scope class and boundary:** CROSS_UNIT。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** OBSERVATION と INFERENCE。
- **Confidence and reason:** 高い。
- **Support:** 〔V02 s012.b0155–0167〕〔V02 s016.b0059–0068〕〔V02 s018.b0216–0217〕〔V02 s026.b0242–0245〕〔V02 s029.b0067–0069〕。
- **Counterevidence:** 第一章では発明家の言葉が決定への効き目を示す。
- **Strongest rival:** 作品は来訪者の無責任を描くという読み。
- **Discriminator:** 後の巻で去った土地の結果が場面として描かれるか。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（来訪者の影響は多くが証言か推量で伝わる）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。 後の版は WW-C-0639.v2（WW-R-9006、2026-12-23）。

### WW-C-0639.v2

- **Proposition:** 来訪者が土地に残した影響は、第一章、第三章、第五章、第十一章、第十二章では他人の証言、噂、予言、伝聞か語り手の推量で伝わり、場面の中で直接に結果を生むのは第二章、第六章、第八章、第九章、第十四章である。第二章と第九章では、その後の長い成り行きは語られない。〈来訪者は無力〉と〈来訪者が土地を変える〉のどちらも一般化として立たない。
- **Scope class and boundary:** CROSS_UNIT。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** OBSERVATION と INFERENCE。
- **Confidence and reason:** 高い。
- **Support:** 〔V02 s012.b0155–0167〕〔V02 s016.b0059–0068〕〔V02 s018.b0216–0217〕〔V02 s026.b0242–0245〕〔V02 s029.b0067–0069〕。 直接の列：〔V02 s013.b0148–0155〕〔V02 s024.b0189–0190〕〔V02 s024.b0217–0225〕〔V02 s024.b0250–0258〕。
- **Counterevidence:** 第一章では発明家の言葉が決定への効き目を示す。
- **Strongest rival:** 作品は来訪者の無責任を描くという読み。
- **Discriminator:** 後の巻で去った土地の結果が場面として描かれるか。 Added — WW-TX-0007 (2026-12-23): In V07 the land that was left in V06 chapter 8 is depicted as a scene. The bakery is still in business 〔V07 s030.b0003–0006〕, and the courses have become one 〔V07 s027.b0067〕. It is not written that the latter is due to the visitor's influence. Both depend on WW-X-2119 and WW-X-2120.
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（来訪者の影響は多くが証言か推量で伝わる）。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-0639.v1。改訂は WW-R-9006。

### WW-C-0640.v1

- **Proposition:** 第六章、第八章、第十四章、第二章では、来訪者の筋書きでなく土地の人物の決定が終わりを決める。度合いは、案が食い違う（第六章、第十四章）、評価だけが食い違う（第八章）、案が土地から来る（第二章）に分かれる。
- **Scope class and boundary:** CROSS_UNIT。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中から高。
- **Support:** 〔V02 s019.b0627–0635〕〔V02 s022.b0433–0441〕〔V02 s033.b0100–0101〕〔V02 s013.b0150〕。
- **Counterevidence:** 第八章で剣を折るのはイレイナである。
- **Strongest rival:** イレイナが解決し土地の人物が後を引き取るという読み。
- **Discriminator:** 決定の言葉と行いが誰に帰されるかを章ごとに数えること。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（土地の人物が自分で決着をつける）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。

### WW-C-0641.v1

- **Proposition:** 口絵と紹介文は、章の前半の設定を明かし（角と獣人、猫の人語）、終わり近くの転回を伏せ（恋仲、妹の死、グールが本物）、各話の途中の見え方を事実の形で述べる。紹介文は語りとは別の声で、話の結論や人物の同定の証拠にならない。読みは本文だけの読み手と口絵から見た読み手を分けて書く。
- **Scope class and boundary:** FORM。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** OBSERVATION と INFERENCE。
- **Confidence and reason:** 高い（明かすものと伏せるもの）、中（傾きとしての一般化、五者だけ）。
- **Support:** 〔V02 画像 images/00002.jpeg〕〔V02 画像 images/00003.jpeg〕〔V02 画像 images/00004.jpeg〕〔V02 画像 images/00005.jpeg〕〔V02 画像 images/00006.jpeg〕〔V02 s019.b0524–0539〕〔V02 s031.b0018〕。 追記 — WW-CP-01（2026-12-23、WW-R-9016）：V05 の口絵は、本文と魔女名が食い違う〔V05 画像 images/00003.jpeg、配置 s003.b0001〕〔V05 s019.b0042–0043〕。画像を事実の根拠にしない理由が増える。
- **Counterevidence:** 見開きの絵は誤導を強め、00004 は明かす。口絵の全体では誤導と明かしが同時にある。
- **Strongest rival:** 口絵は驚きの中心を避けて作られているという主任の第一読。
- **Discriminator:** 後の巻の口絵が何を明かすか。 追記 — WW-TX-0006（2026-12-23）：第六巻の口絵は、第八章の筋の要である偽りの状態を、本文より先に事実の形で渡す。人物紹介が、アリアドネを学園の生徒だとする〔V06 画像 images/00004.jpeg、配置 s004.b0001〕。偽りの状態とは、学生の身分のことである。二人の名は名簿になく〔V06 s034.b0043〕、アリアドネはパン屋のエリザベスである〔V06 s036.b0611〕。第二巻の見方（途中の見え方を事実の形で述べる）に合う。物語の事実の根拠にはしない。 Added — WW-TX-0007 (2026-12-23): A colour plate of V07 attaches to the introduction of イレイナ a sentence close to a line spoken by the narrator of chapter 6, whose name does not appear 〔V07 s025.b0054〕: 〔V07 画像 images/00002.jpeg、配置 s002.b0001〕. The introduction of the teacher whose name is withheld shows grey hair and blue-violet eyes with the name still withheld 〔V07 画像 images/00006.jpeg、配置 s006.b0001〕. This is used neither as a basis for facts of the story nor for the strength of the name tier.
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（口絵と紹介文は話の結論の証拠ではない）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。

### WW-C-0642.v1

- **Proposition:** 批判、種明かし、評価、好意、謝罪という違う中身の言葉が、相手に言われず地の文に置かれる。第八章と第十三章では本人がそれを認め、人物の行為として扱えるが、第一章、第二章、第五章では語りの技法とする読みを退けられない。一つの心理で束ねない。
- **Scope class and boundary:** SUBJECT（語り手）。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中。
- **Support:** 〔V02 s012.b0178–0179〕〔V02 s022.b0458〕〔V02 s013.b0148–0151〕〔V02 s018.b0206–0208〕〔V02 s030.b0151–0152〕。第二章、第五章、第十三章は名のない章で、それぞれ査読の第三、五、十九行に頼る。
- **Counterevidence:** 第六章は全てを告げ、第九章は推測を面と向かって言い、第一章の一度目の〈不愉快です〉は本人に言われる。
- **Strongest rival:** 一人称の語りの形の一般の性質にすぎないという読み。
- **Discriminator:** 後の巻で同じ形が、本人の認めのある場面に偏るか。
- **Selection rule:** 語り手が相手のいる場で評価か事情を持つ場面のある十四章。当てはまるのは五章で、反例は三つ（第六章、第九章、第一章の中の一度目の発言）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（肝心の言葉は相手でなく読み手に届く）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。 後の版は WW-C-0642.v2（WW-R-9007、2026-12-23）。

### WW-C-0642.v2

- **Proposition:** 批判、種明かし、評価、好意、謝罪という違う中身の言葉が、相手に言われず地の文に置かれる。第七、八、十、十三、十四章では本人がそれを断り、人物の行為として扱えるが、第一章、第二章、第五章では語りの技法とする読みを退けられない。一つの心理で束ねない。
- **Scope class and boundary:** SUBJECT（語り手）。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中。
- **Support:** 〔V02 s012.b0178–0179〕〔V02 s022.b0458〕〔V02 s013.b0148–0151〕〔V02 s018.b0206–0208〕〔V02 s030.b0151–0152〕。第二章、第五章、第十三章は名のない章で、それぞれ査読の第三、五、十九行に頼る。 第七章と第十章も名のない章で、語り手の縁は WW-X-0646（中）と 0676（とても高い）による。軽い例：〔V02 s021.b0047〕〔V02 s025.b0011〕〔V02 s025.b0103–0104〕〔V02 s031.b0072〕〔V02 s033.b0264〕。
- **Counterevidence:** 第六章は全てを告げ、第九章は推測を面と向かって言い、第一章の一度目の〈不愉快です〉は本人に言われる。
- **Strongest rival:** 一人称の語りの形の一般の性質にすぎないという読み。
- **Discriminator:** 後の巻で同じ形が、本人の認めのある場面に偏るか。
- **Selection rule:** 相手にとって重い中身が言われずに置かれる五章（第一、二、五、八、十三章）を詳しく比べた。軽い例はほかの章にもあり、本人の断りがあるのは第七、八、十、十三、十四章である。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（肝心の言葉は相手でなく読み手に届く）。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-0642.v1。改訂は WW-R-9007。

### WW-C-0643.v1

- **Proposition:** 手を貸す章（第六章、第八章、第十四章）、貸さない章（第七章、第十一章）、黙って去る章（第十三章）が並び、旅人の原則、金、好意、好奇心、費用の低さのどれも例外を持つ。押し上げる条件は複数見える。
- **Scope class and boundary:** SUBJECT。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 高い。
- **Support:** 〔V02 s019.b0571〕〔V02 s022.b0388–0399〕〔V02 s033.b0094–0118〕〔V02 s021.b0074〕〔V02 s026.b0071〕〔V02 s030.b0145–0148〕。第七章と第十三章は名のない章で、査読の第九、十九行に頼る。
- **Counterevidence:** 一つの規則で全部を説明する読みは見つからなかった。
- **Strongest rival:** 関係の深さだけで説明する読み（第十一章の非介入と第六章の介入はこれに合う）。
- **Discriminator:** 後の巻で、関係の浅い相手に危険を引き受ける場面が出るか。第一巻の WW-F-0315 と同じ方向である。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（介入と非介入は一つの規則に従わない）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。 後の版は WW-C-0643.v2（WW-R-9008、2026-12-23）。

### WW-C-0643.v2

- **Proposition:** 手を貸す章（第六章、第八章、第九章、第十二章、第十四章）、貸さない章（第七章、第十一章）、黙って去る章（第十三章）が並び、旅人の原則、金、好意、好奇心、費用の低さのどれも例外を持つ。押し上げる条件は複数見える。
- **Scope class and boundary:** SUBJECT。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 高い。
- **Support:** 〔V02 s019.b0571〕〔V02 s022.b0388–0399〕〔V02 s033.b0094–0118〕〔V02 s021.b0074〕〔V02 s026.b0071〕〔V02 s030.b0145–0148〕。第七章と第十三章は名のない章で、査読の第九、十九行に頼る。 〔V02 s024.b0026–0027〕〔V02 s027.b0263–0290〕。
- **Counterevidence:** 一つの規則で全部を説明する読みは見つからなかった。
- **Strongest rival:** 関係の深さだけで説明する読み（第十一章の非介入と第六章の介入はこれに合う）。
- **Discriminator:** 後の巻で、報酬も自分の脱出も絡まずに、関係の浅い相手のために危険を引き受ける例が出るか。前の判別（関係の浅い相手に危険を引き受ける場面）は、この巻の第十四章〔V02 s033.b0098–0109〕で既に満ちていた。 Added — WW-TX-0007 (2026-12-23): This condition was fulfilled in V07 chapter 9. イレイナ seven years earlier shields a student whose name she does not even know from the monster's fist by pushing her aside 〔V07 s035.b0117–0119〕. Neither a reward nor her own escape is involved. But immediately before this she has herself been shielded by the same person 〔V07 s035.b0096–0104〕. The proposition (that it cannot be explained by one rule) does not break down. From V03 to V06, as far as the rows on the narrator's choices and the four nearest scenes were opened, there is no instance that fulfils it (V03 chapter 6 〔V03 s018.b0083–0107〕, V04 chapter 7 〔V04 s021.b0262–0266〕, V05 chapter 3 〔V05 s013.b0041–0044〕 and chapter 8 〔V05 s025.b0299–0311〕). The text was not read through. The condition to look at next: whether an instance appears in which, without having received anything from the other person immediately before, she takes on danger unasked for the sake of someone with whom she has only a slight relationship.
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（介入と非介入は一つの規則に従わない）。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-0643.v1。改訂は WW-R-9008。

### WW-C-0644.v1

- **Proposition:** 自分の言葉や仕事が害に加わった時、語りは第一章、第三章、第十一章で触れずに過ぎ、第六章で認め、第十二章で顔のない人々に〈責任〉を当てる。顔のある相手ほど自認が深いという仮説は、第三章と第十二章に崩され、低いまま残る。
- **Scope class and boundary:** SUBJECT。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** HYPOTHESIS。
- **Confidence and reason:** 低い。
- **Support:** 〔V02 s012.b0160–0167〕〔V02 s014.b0218〕〔V02 s026.b0247〕〔V02 s019.b0432〕〔V02 s029.b0098〕。第十三章の自責〔V02 s030.b0145–0146〕は名のない章で、査読の第十九行に頼る。
- **Counterevidence:** 上の二章。
- **Strongest rival:** 自認の有無は章の調子（喜劇か否か）で決まるという読み。
- **Discriminator:** 後の巻の重い章と軽い章で、同じ型の害への言及を比べること。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（自分の害を認める深さは相手の顔で決まるとは言えない）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。 後の版は WW-C-0644.v2（WW-R-9009、2026-12-23）。

### WW-C-0644.v2

- **Proposition:** 自分の言葉や仕事が害に加わった時、語りは第一章、第三章、第十一章で触れずに過ぎ、第六章で認め、第十二章で、見知った人々を含む国の死者たちに〈責任〉を当てる。顔のある相手ほど自認が深いという仮説は、第三章に崩され、低いまま残る。
- **Scope class and boundary:** SUBJECT。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** HYPOTHESIS。
- **Confidence and reason:** 低い。
- **Support:** 〔V02 s012.b0160–0167〕〔V02 s014.b0218〕〔V02 s026.b0247〕〔V02 s019.b0432〕〔V02 s029.b0098〕。第十三章の自責〔V02 s030.b0145–0146〕は名のない章で、査読の第十九行に頼る。
- **Counterevidence:** 第三章（顔のある王女に触れない）。第十二章は見知った人々を含む〔V02 s029.b0036〕〔V02 s029.b0095–0098〕ので、弱い反例にとどまる。
- **Strongest rival:** 自認の有無は章の調子（喜劇か否か）で決まるという読み。
- **Discriminator:** 後の巻の重い章と軽い章で、同じ型の害への言及を比べること。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（自分の害を認める深さは相手の顔で決まるとは言えない）。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-0644.v1。改訂は WW-R-9009。

### WW-C-0645.v1

- **Proposition:** この巻の中で、イレイナについて性向の変化と言えるものはない。受け取りの例外は関係が原因で、〈たまには〉という内心の推量にとどまり、体質は明かされたことである。エピローグとプロローグの差は性向の変化ではない（ただし両方とも名のない章で、査読の第一行と第二十四行の縁に頼る）。章の順が決まらないので、発達の物語は書けない。
- **Scope class and boundary:** SUBJECT。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中程度（第二段の査読 R-08 を受けて高いから下げた。b0481 は支えでなく、変化の兆しとも読める反証の側に移した）。
- **Support:** 〔V02 s022.b0474–0476〕〔V02 s022.b0485〕〔V02 s033.b0084〕〔V02 s034.b0022–0023〕。
- **Counterevidence:** 受け取った後の〈たまには肩の力を抜いて、自分の生き方を変えてみるのも〉という推量〔V02 s022.b0481〕。第六章の〈逃げては駄目〉と第十三章の沈黙の差（ただし先後が決まらず、第十三章は名のない章）。
- **Strongest rival:** 枠を成長の物語とする読み。
- **Discriminator:** 後の巻で先後の決まる章どうしに、同じ型の選択の違いが出るか。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（この巻にイレイナの性向の変化はない）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。

### WW-C-0646.v1

- **Proposition:** 語り手と読み手の情報の関係は、同じ、伏せて後で開く、秘密を分け合う、一緒に誤る、と章ごとに違う。隠し方は、言い残す、他人の現実を事実の形で書く、噓を読み手に先に告げる、の三種類に分かれる。地の文が読み手を誤らせる明確な例は第二章だけである。
- **Scope class and boundary:** FORM。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 高い。
- **Support:** 〔V02 s013.b0011〕〔V02 s013.b0142〕〔V02 s019.b0013〕〔V02 s024.b0217〕〔V02 s030.b0019〕〔V02 s031.b0018〕。第二章は名のない章で、査読の第三行に頼る。
- **Counterevidence:** 第二章の〈運悪く〉は第一と第二の型の境にある。
- **Strongest rival:** 〈信頼できない語り手〉として全体を扱う読み。
- **Discriminator:** 後の巻で、地の文の誤導が名のある章に出るか。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（語りと読み手の関係は章ごとに違い、隠し方は三種類ある）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。 後の版は WW-C-0646.v2（WW-R-9010、2026-12-23）。

### WW-C-0646.v2

- **Proposition:** 語り手と読み手の情報の関係は、同じ、伏せて後で開く、秘密を分け合う、一緒に誤る、と章ごとに違う。隠し方は、言い残す、他人の現実を事実の形で書く、噓を読み手に先に告げる、の三種類に分かれる。一人称の地の文で読み手を誤らせる明確な例は、第二章だけである。第六章の冒頭も読み手を誤らせるが、語り手が決まらない（WW-OE-0630）。
- **Scope class and boundary:** FORM。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 高い。
- **Support:** 〔V02 s013.b0011〕〔V02 s013.b0142〕〔V02 s019.b0013〕〔V02 s024.b0217〕〔V02 s030.b0019〕〔V02 s031.b0018〕。第二章は名のない章で、査読の第三行に頼る。
- **Counterevidence:** 第二章の〈運悪く〉は第一と第二の型の境にある。 第六章の冒頭〔V02 s019.b0013〕〔V02 s019.b0534–0535〕と、生きた妹との食事〔V02 s019.b0064–0082〕〔V02 s019.b0463–0467〕。
- **Strongest rival:** 〈信頼できない語り手〉として全体を扱う読み。
- **Discriminator:** 前の判別（後の巻で、地の文の誤導が名のある章に出るか）は、第三巻第六章で満ち〔V03 s018.b0114–0116〕、WW-F-0608 が支持で閉じた。後の巻の例は WW-C-9002 が扱う。残る判別：第六章の冒頭の語り手が決まるか。第二巻の一人称の地の文に、読み手を誤らせて後で言い直される例が、ほかに見つかるか。
- **Selection rule:** 誤らせる例は、後で本文が言い直す地の文を探した。第二章と第六章のほかに見つからなかった。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（語りと読み手の関係は章ごとに違い、隠し方は三種類ある）。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-0646.v1。改訂は WW-R-9010。

### WW-C-0647.v1

- **Proposition:** 結末は、噂（第三章）、予言（第五章）、知らないと断った推測（第九章）、伝聞（第十一章）、目撃（第十二章）、断定された絶望（第十三章）、関係者の証言（第十四章）と等級が違う。等級を無視して事実として要約すると本文以上のことを言う。
- **Scope class and boundary:** FORM。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** OBSERVATION。
- **Confidence and reason:** 高い。
- **Support:** 〔V02 s016.b0059〕〔V02 s018.b0217〕〔V02 s024.b0263–0264〕〔V02 s026.b0242〕〔V02 s029.b0034–0037〕〔V02 s030.b0149〕〔V02 s033.b0265–0269〕。 追記 — WW-CP-01（2026-12-23、WW-R-9016）：後の巻で、去った土地の行く末が語り手に知られないまま止まる例：V03 第三章と第十章。行く末が場面として見える例外は、見つけた限りで三つ：V03 第六章の一年後〔V03 s018.b0333–0345〕、V04 第二章の一年後〔V04 s014.b0174–0178〕、V05 第六章に出る V02 第三章の二人〔V05 s021.b0157〕。
- **Counterevidence:** なし。
- **Strongest rival:** 等級は文体の変化にすぎないという読み。
- **Discriminator:** 後の巻で、伝聞の結末が後に訂正される例が出るか。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（結末の確からしさは章ごとに等級が違う）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。

### WW-C-0648.v1

- **Proposition:** 第一章の対象のない〈不愉快です〉、第三章の〈あなたの恋人から〉、第六章の〈大体同じようなこと〉、第十三章の〈生きている姿は見たことがない〉、第十四章の〈私たちはこれで〉の五例は、本文が後でその空白に戻るので筋の上で働く。作者の意図は言わない。
- **Scope class and boundary:** FORM。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中から高。
- **Support:** 〔V02 s012.b0131〕〔V02 s012.b0160〕〔V02 s014.b0218〕〔V02 s019.b0145〕〔V02 s030.b0069〕〔V02 s033.b0199〕。
- **Counterevidence:** 省略が筋に戻らない例は数えていない。
- **Strongest rival:** 会話の自然な省略にすぎないという読み。
- **Discriminator:** 空白に本文が戻るかどうかを、同じ基準で巻全体について数えること。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（省略が筋を動かす）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。

### WW-C-0649.v1

- **Proposition:** 三人称で自分を描いて〈私〉と明かす定型は、六か所で置き場所と後続が違い、自慢の決め台詞としては一つしか説明できない。反復するのは、外から見た人物を語り手が自分だと引き受ける動作である。
- **Scope class and boundary:** FORM。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE を含む EVALUATION。
- **Confidence and reason:** 中。
- **Support:** 〔V02 s011.b0022〕〔V02 s014.b0012〕〔V02 s018.b0009〕〔V02 s026.b0041〕〔V02 s030.b0010〕〔V02 s034.b0035〕。
- **Counterevidence:** 第三章の名乗りは自賛と取り消しを含む。
- **Strongest rival:** 自賛の冗談の型という第一巻からの読み。
- **Discriminator:** 後の巻で、定型が重い場面の前に置かれる例が増えるか。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（名乗りの定型は外から見た人物を引き受ける動作である）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。 後の版は WW-C-0649.v2（WW-R-9003、2026-12-23）。

### WW-C-0649.v2

- **Proposition:** 三人称で自分を描いて〈私〉と明かす定型は、六つの単位の七か所で置き場所と後続が違い（第十一章では二度）、自慢の決め台詞としては一つしか説明できない。反復するのは、外から見た人物を語り手が自分だと引き受ける動作である。語り手が誰かの証拠ではない。
- **Scope class and boundary:** FORM。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE を含む EVALUATION。
- **Confidence and reason:** 中。
- **Support:** 〔V02 s011.b0022〕〔V02 s014.b0012〕〔V02 s018.b0009〕〔V02 s026.b0041〕〔V02 s030.b0010〕〔V02 s034.b0035〕。〔V02 s026.b0227–0228〕。
- **Counterevidence:** 第三章の名乗りは自賛と取り消しを含む。 サヤも同じ型を使う〔V03 s028.b0138–0140〕〔V05 s027.b0011–0012〕。
- **Strongest rival:** 自賛の冗談の型という第一巻からの読み。
- **Discriminator:** 後の巻で、定型が重い場面の前に置かれる例が増えるか。 追記 — WW-TX-0006（2026-12-23）：第六巻で、自分を外から描いて〈私〉と明かす独立した一文は、五つの章にある〔V06 s017.b0020〕〔V06 s023.b0011〕〔V06 s026.b0181〕〔V06 s031.b0035〕〔V06 s034.b0009〕。同じ問いと答えの形で、別の人を指すのが一つ〔V06 s014.b0057〕、病名を明かすのが一つある〔V06 s020.b0024〕。外から見た像は、第三章では写真に撮られる美少女、第五章では忠告を退けた魔女、第六章では哀れなマッチ売り、第八章では学生で、四つとも章の話題につながる。重い話の章の始めに置かれるのは第五章だけである。型は、語り手を見分ける証拠に数えない。 Added — WW-TX-0007 (2026-12-23): Of the five places in V07 (the addition of the same day to WW-C-0391.v2), only the one in chapter 9 is placed immediately before a weighty scene 〔V07 s035.b0091–0099〕.
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（名乗りの定型は外から見た人物を引き受ける動作である）。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-0649.v1。改訂は WW-R-9003。

### WW-C-0650.v1

- **Proposition:** この巻で第一巻第十四章の後と本文で決まるのは、第八章、第十章、第十一章だけで、第九章は第一巻第一章の後とだけ決まる。残りの章は決まらず、この巻を丸ごと第一巻の続きとする読みには支えがない。
- **Scope class and boundary:** CROSS_UNIT。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 高い。
- **Support:** 〔V01 s029.b0157〕〔V02 s022.b0147–0153〕〔V02 s025.b0004〕〔V01 s029.b0284–0287〕〔V02 s025.b0081〕〔V02 s026.b0178〕〔V02 s024.b0050–0053〕。
- **Counterevidence:** なし。ただし第十章の位置は、名のない第十章の語り手をイレイナとする縁（WW-X-0676、査読の第十四行）に頼り、第十一章の位置はさらに三冊の本の同一（WW-X-0687）に頼る。
- **Strongest rival:** 枠と並びから全体を続きと読むもの。
- **Discriminator:** 後の巻が、この巻の章のどれかに時の手がかりを足すか。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（第一巻第十四章の後と決まるのは三章だけである）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。

### WW-C-0651.v1

- **Proposition:** 第十二章、第十四章、エピローグで、語り手は去った土地か場所に戻る。ただし三つは独立の例ではない。第一巻第六章の〈もう二度と訪れることはないでしょう〉〔V01 s016.b0307〕は、直後に理由（行っても悲しくなる）を添えた一つの国への予想で〔V01 s016.b0308〕、旅の規則として立てられていないので、この三度で崩れる規則はない（第二段の査読 R-18 を受けて、題と命題を弱め、規則の崩れを言わないことにした）。
- **Scope class and boundary:** CROSS_UNIT。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** OBSERVATION と INFERENCE。
- **Confidence and reason:** 高い（戻ることの事実）。
- **Support:** 〔V02 s029.b0028〕〔V02 s033.b0247–0248〕〔V02 s034.b0013–0015〕〔V01 s016.b0307〕。エピローグは名のない章で、査読の第二十四行に頼る。
- **Counterevidence:** 第十二章と第十四章は同じ機会かもしれず、エピローグは偶然である。
- **Strongest rival:** 三つの戻りをまとめて旅の型と見る読み（戻ることを避けない旅人）。
- **Discriminator:** 後の巻で、去った国に意図して戻る章が出るか、戻らない理由を言う章が重なるか。 Added — WW-TX-0007 (2026-12-23): A story of intentionally returning to a country that was left appears in the serial of V07 〔V07 s036.b0098–0104〕 (dependent on WW-X-2119, 2123, both confirmed). The proposition about the three returns of V02 is not changed.
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（去った土地や場所に三度戻る）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。

### WW-C-0652.v1

- **Proposition:** 二重かぎ括弧は第八章では書かれた言葉、第十二章では主にグールの声に使われ、第六章は妹の台詞を印刷するかどうかで、第四章と第六章は括弧を外すことで意味を担う。傍点は九か所のうち八か所が語の指す相手や範囲のずれに付く。一つの章の中で働きは安定し、章をまたぐと変わる。
- **Scope class and boundary:** FORM。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** OBSERVATION と INFERENCE。
- **Confidence and reason:** 高い（数と分布）、中（働き）。
- **Support:** 〔V02 s022.b0433〕〔V02 s027.b0051〕〔V02 s019.b0064〕〔V02 s019.b0408〕〔V02 s017.b0004–0027〕〔V02 s019.b0429〕〔V02 s031.b0018〕。二重かぎ括弧百三十九、傍点九は主任が数え直した。
- **Counterevidence:** 第八章の中の例外二つ〔V02 s022.b0006〕〔V02 s022.b0338〕、傍点の〈今週は〉〔V02 s026.b0126〕。
- **Strongest rival:** 組版の慣行にすぎないという読み。
- **Discriminator:** 後の巻で同じ働きが続くか。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（かぎ括弧と傍点は章ごとに違う規則で働く）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。

### WW-C-0653.v1

- **Proposition:** 第八章の噓をつけなくする剣と第十四章の愛させる力は、どちらも力が解けた後で初めて、言葉や愛が本物かを問えるようにする。この巻で最も強い主題の対と見る。
- **Scope class and boundary:** CROSS_UNIT。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** EVALUATION を含む INFERENCE。
- **Confidence and reason:** 中。
- **Support:** 〔V02 s022.b0440〕〔V02 s033.b0061〕〔V02 s033.b0265–0269〕。
- **Counterevidence:** 専門の読み手は誰もこの対を挙げず、S_LOCAL は二つの章を別の軸（規則の作用が確かな章と、服従の理由が掟でない章）に置く。
- **Strongest rival:** 二つの国は〈一つの規則の国〉の型の例にすぎず、愛と真実を結ぶのは読み手だとする読み。
- **Discriminator:** 本文どうしの参照はないので、この巻の中では決まらない。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（操られた愛と噓のない言葉は一つの問いの二つの材料である）。
- **Current authority:** WW-TX-0002 の巻末で凍結した版（v1）。 後の版は WW-C-0653.v2（WW-R-9011、2026-12-23）。

The next two V02 claims are recorded in annex section K under one unit, but their support draws on a second unit of V02, so they are repeated here unchanged, with the units drawn on and the corpus boundary added.

### WW-C-0653.v2

- **Proposition:** 第八章の噓をつけなくする剣と第十四章の愛させる力は、どちらも、力が解けた後に、本人たちの側から、言葉や愛が本物かを問えるようにする。語り手の疑いは、どちらの章でも、力が働いている間に出ている。この巻で最も強い主題の対と見る。
- **Scope class and boundary:** CROSS_UNIT。
- **Corpus and knowledge boundary:** V02 の本文。第一巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** EVALUATION を含む INFERENCE。
- **Confidence and reason:** 中。
- **Support:** 〔V02 s022.b0440〕〔V02 s033.b0061〕〔V02 s033.b0265–0269〕。
- **Counterevidence:** 専門の読み手は誰もこの対を挙げず、S_LOCAL は二つの章を別の軸（規則の作用が確かな章と、服従の理由が掟でない章）に置く。 力が働いている間の疑い〔V02 s022.b0392–0398〕〔V02 s031.b0323–0325〕。
- **Strongest rival:** 二つの国は〈一つの規則の国〉の型の例にすぎず、愛と真実を結ぶのは読み手だとする読み。
- **Discriminator:** 決まらない。本文どうしの参照がなく、どの巻が来ても、二つの章を対にする意図は確かめられない。
- **Selection rule:** 命題に名を挙げた単位の比べ。巻の全体の型の主張ではない。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING.md) I（操られた愛と噓のない言葉は一つの問いの二つの材料である）。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-0653.v1。改訂は WW-R-9011。

### WW-C-0628.v1

- **Proposition:** 語り手が〈責任〉を自分に当てるのは、この巻でここだけで、何への責任かは言わない。
- **Scope class and boundary:** LOCAL_UNIT。巻の中の比較を含むので、巻の段で確かめる。
- **Units drawn on:** WW-U-0612、WW-U-0613。
- **Corpus and knowledge boundary:** V02 の本文。
- **Warrant class:** OBSERVATION。
- **Confidence and reason:** 中から高。
- **Support:** 〔V02 s029.b0098〕〔V02 s026.b0064〕。
- **Counterevidence:** なし。
- **Strongest rival:** 恩恵の敬語と合わせた冗談。
- **Discriminator:** 巻のほかの章の〈責任〉。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0613。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K。

### WW-C-0636.v1

- **Proposition:** 止まらない理由は条件と信条の二つが並ぶ。語り手は前の停止の理由を雨と思い出すが、それが景色を落とした要約か、おおむね正しい言い方かは、プロローグの休む理由が決まらないので開く。どちらの読みでも、巻を経た成長は支えられない。
- **Scope class and boundary:** LOCAL_UNIT。WW-U-0616。プロローグとの比べを含む。
- **Units drawn on:** WW-U-0601、WW-U-0616。
- **Corpus and knowledge boundary:** V02 の本文。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中程度（前提の WW-C-0601 を超えない）。〈立ち止まる理由がない〉と〈旅するほうが幸福〉が並び、間の章は思い出されない。雨の言い方の評価は二つに分かれる。
- **Support:** 〔V02 s034.b0014〕〔V02 s034.b0022–0023〕〔V02 s011.b0014–0021〕。
- **Counterevidence:** 進む気が失せたのは光の描写より前である〔V02 s011.b0016〕。語り手自身が雨を前の停止の理由に挙げる〔V02 s034.b0022〕。ただしこれは同じ出来事の後からの要約で、プロローグで止まった理由の独立の証拠にはならない（査読の補遺）。
- **Strongest rival:** 巻を経た成長を示す（前は見とれて止まり、今は見とれても止まらない）。第二の対抗は、エピローグの雨の言い方が前の停止の理由を正しく言い、枠の差は天候の差に尽きるとする読みで、本文の順で成り立つ。
- **Discriminator:** 成長を言う文（ない）。景色と気の失せた順を決める文（ない）。
- **Route:** [V02 精読](readings/WW_MAIN_V02_READING_LOCAL_UNITS.md) D の WW-U-0616。[V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K。

WW-C-0915.v1 to WW-C-0922.v1 rest on units of WW-MAIN-V03 (WW-TX-0003). Chapter numbers are V03 chapters unless 第一巻 or 第二巻 is written; the full argument of each is in section I of the [V03 reading](readings/WW_MAIN_V03_READING.md) and the sections it names. A claim that depends on a narrator being イレイナ names the unit and the reviewer's identity row; under WW-R-0901 such a dependency is on the name tier only. The scope classes below were assigned when the rows were copied here at closeout. The reading gives no separate discriminator for these claims; where the field says so, the gap is an evidence debt of the reading (V03 精読 K).

### WW-C-0915.v1

- **Proposition:** 第三巻の〈私〉は、名の段ではイレイナだが、一本の旅路の上の一人とは前提できない。
- **Scope class and boundary:** SUBJECT。第三巻。
- **Units drawn on:** WW-U-0911、WW-U-0913、WW-U-0914。
- **Corpus and knowledge boundary:** V03 の本文と画像。第一巻と第二巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** OBSERVATION、INFERENCE。
- **Confidence and reason:** INFERENCE、高い。食い違いそのものは OBSERVATION。
- **Support:** 第十一章の語り手はロストルフで十年を遡る〔V03 s025.b0266–0268〕。第十四章の語り手はロストルフで観光しただけで、観た劇も違う〔V03 s032.b0398〕〔V03 s032.b0519〕。遡りの記憶は短髪の私が語る〔V03 s032.b0402〕。第十三章の語り手は髪を戻し〔V03 s031.b0346〕、第十四章の語り手の記憶と合う〔V03 s032.b0385〕。
- **Counterevidence:** 第十四章は悪魔の夢の中で、ほかの〈私〉の地位は決まらない（WW-OE-1002）。ただし偶像と読んでも、第十一章と第十四章の語り手の記憶の食い違いは残る。
- **Strongest rival:** 第十四章の語り手の記憶違い、作者の不整合。本文はどちらも支えない。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V03 精読 K の債務）。
- **Dependencies:** WW-X-0998、WW-X-0999（査読の処分はどちらも POSSIBLE、高い。第 5 行、第 6 行）、WW-SUB-001 を名の段の指示対象とする規則（第 1 行、CONFIRM、WW-R-0901）。第十一章と第十三章を一人の経験とする読みは、第十四章の証言が支えない（WW-X-1000、低い）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING.md) I（WW-C-0915）。
- **Current authority:** WW-TX-0003 の巻末で凍結した版（v1）。 後の版は WW-C-0915.v2（WW-R-9012、2026-12-23）。

### WW-C-0915.v2

- **Proposition:** 第三巻で、イレイナと名の結ばれた語り手の〈私〉は、名の段では一人だが、一本の旅路の上の一人とは前提できない。
- **Scope class and boundary:** SUBJECT。第三巻。
- **Units drawn on:** WW-U-0911、WW-U-0913、WW-U-0914。
- **Corpus and knowledge boundary:** V03 の本文と画像。第一巻と第二巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** OBSERVATION、INFERENCE。
- **Confidence and reason:** INFERENCE、高い。食い違いそのものは OBSERVATION。
- **Support:** 第十一章の語り手はロストルフで十年を遡る〔V03 s025.b0266–0268〕。第十四章の語り手はロストルフで観光しただけで、観た劇も違う〔V03 s032.b0398〕〔V03 s032.b0519〕。遡りの記憶は短髪の私が語る〔V03 s032.b0402〕。第十三章の語り手は髪を戻し〔V03 s031.b0346〕、第十四章の語り手の記憶と合う〔V03 s032.b0385〕。
- **Counterevidence:** 第十四章は悪魔の夢の中で、ほかの〈私〉の地位は決まらない（WW-OE-1002）。ただし偶像と読んでも、第十一章と第十四章の語り手の記憶の食い違いは残る。 第十二章には、イレイナでない〈私〉が二人いる〔V03 s028.b0007〕〔V03 s028.b0118〕。命題には入らない。
- **Strongest rival:** 第十四章の語り手の記憶違い、作者の不整合。本文はどちらも支えない。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V03 精読 K の債務）。
- **Dependencies:** WW-X-0998、WW-X-0999（査読の処分はどちらも POSSIBLE、高い。第 5 行、第 6 行）、WW-SUB-001 を名の段の指示対象とする規則（第 1 行、CONFIRM、WW-R-0901）。第十一章と第十三章を一人の経験とする読みは、第十四章の証言が支えない（WW-X-1000、低い）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING.md) I（WW-C-0915）。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-0915.v1。改訂は WW-R-9012。

### WW-C-0916.v1

- **Proposition:** 黒丸は十三例すべてイレイナの一人称でない区間の前、白丸は五十四例すべてイレイナの一人称の区間の前に置かれる。
- **Scope class and boundary:** FORM。第三巻。 追記 — WW-CP-01（2026-12-23、WW-R-9017）：丸の記号の約束は巻ごと。五巻の規則ではない（V05 の約束は、V05 別冊の WW-C-1512）。数は V01 白 55、V02 白 62、V03 白 54 と黒 13、V04 白 38 と黒 11、V05 白 48 と黒 5 と二つ並びの白 1。
- **Units drawn on:** WW-U-0904、WW-U-0907、WW-U-0909、WW-U-0912、WW-U-0913。
- **Corpus and knowledge boundary:** V03 の本文と画像。第一巻と第二巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** OBSERVATION。
- **Confidence and reason:** OBSERVATION、高い。範囲はこの巻。
- **Support:** 〔V03 s016.b0127〕〔V03 s019.b0170〕〔V03 s021.b0134〕〔V03 s028.b0004〕〔V03 s031.b0376〕ほか、G 節の数え。
- **Counterevidence:** 黒丸は章の冒頭の非イレイナの区間（第四章の枠の始まり、第七章の手紙、第九章の手紙とほうき）には付かない。第十四章の短髪の私の話にも付かない。規則は〈章の途中で切り替わる時〉に限る。
- **Strongest rival:** 黒丸は〈別の線〉ではなく〈枠や手紙への戻り〉を記す（第四章、第七章）。二つの言い方が両方当てはまる。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V03 精読 K の債務）。
- **Dependencies:** 名のない章：第十二章の白丸の区間（第四の区間、第 20 行）を〈イレイナの一人称〉に数えるのは、その語り手を名の段のイレイナと見る場合である。見ない場合も、黒丸の側の規則は変わらない。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING.md) I（WW-C-0916）。
- **Current authority:** WW-TX-0003 の巻末で凍結した版（v1）。

### WW-C-0917.v1

- **Proposition:** 〈物々語〉の三章は、一つの発明の系と題の鎖でつながり、第五章、第七章、第九章の順が本文で固定される。
- **Scope class and boundary:** CROSS_UNIT。第三巻。
- **Units drawn on:** WW-U-0905、WW-U-0907、WW-U-0909。
- **Corpus and knowledge boundary:** V03 の本文と画像。第一巻と第二巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** INFERENCE、高い。
- **Support:** 話す薬〔V03 s017.b0032〕、物を人に変える魔法〔V03 s019.b0115〕、修行の頃の魔法の再使用〔V03 s021.b0332〕。目次の冠と題〔V03 s010.b0007〕〔V03 s010.b0009〕〔V03 s010.b0011〕。
- **Counterevidence:** 第七章のフランの〈それっきり〉と第九章の〈久々〉は、第七章の内側の順序で両立する。
- **Strongest rival:** 三章の語り手は別の主体番号である。発明の種類の同一は確認された（WW-X-0962、WW-R-0921）が、三章の使い手が同じ〈私〉であることは POSSIBLE、とても高い（WW-X-0942、WW-X-0961、第 13 行、第 14 行）。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V03 精読 K の債務）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING.md) I（WW-C-0917）。
- **Current authority:** WW-TX-0003 の巻末で凍結した版（v1）。

### WW-C-0918.v1

- **Proposition:** 前に置かれた画像は、本文が後まで伏せる仕掛けを先に見せる。
- **Scope class and boundary:** FORM。第三巻。
- **Units drawn on:** 支えの所在のとおり。
- **Corpus and knowledge boundary:** V03 の本文と画像。第一巻と第二巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** INFERENCE、高い。
- **Support:** 〔V03 画像 images/00003.jpeg、配置 s003.b0001〕（セレナの刃物）、〔V03 画像 images/00004.jpeg、配置 s004.b0001〕（人の姿の道具、シーラ）、〔V03 画像 images/00006.jpeg、配置 s006.b0001〕（二人の〈私〉の戦い）、表紙と 00002 の短い髪。 追記 — WW-CP-01（2026-12-23、WW-R-9016）：V05 の口絵は、本文と魔女名が食い違う〔V05 画像 images/00003.jpeg、配置 s003.b0001〕〔V05 s019.b0042–0043〕。画像を事実の根拠にしない理由が増える。
- **Counterevidence:** 本文挿絵五点には先取りがない。
- **Strongest rival:** 口絵の開示は版の側の宣伝で、読みの順序の効果として数えない。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V03 精読 K の債務）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING.md) I（WW-C-0918）。
- **Current authority:** WW-TX-0003 の巻末で凍結した版（v1）。

### WW-C-0919.v1

- **Proposition:** 同じ外見の別の存在が、巻を通じて繰り返し現れる。
- **Scope class and boundary:** CROSS_UNIT。第三巻。
- **Units drawn on:** WW-U-0902、WW-U-0909、WW-U-0912、WW-U-0914。
- **Corpus and knowledge boundary:** V03 の本文と画像。第一巻と第二巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** THEMATIC_ANALOGY。
- **Confidence and reason:** THEMATIC_ANALOGY、高い。同定の根拠にしない。
- **Support:** 夢の主の姿の悪魔〔V03 s012.b0079〕、持ち主に似たほうき〔V03 s021.b0038〕、昔の旅の魔女と取り違えられる語り手〔V03 s028.b0232–0234〕（第十二章の第四の区間、名なし、第 20 行）、多くの〈私〉〔V03 s032.b0192〕。
- **Counterevidence:** この行の記録には反証の欄を立てていない。
- **Strongest rival:** 章ごとの別の仕掛けを、後から一つの主題に読み込んでいる。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Selection rule:** 当てはまらない単位：第一、第三、第四、第六、第八、第十、第十一、第十三章。 追記 — WW-CP-01（2026-12-23、WW-R-9017）：第五章と第七章は評価していない。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING.md) I（WW-C-0919）。
- **Current authority:** WW-TX-0003 の巻末で凍結した版（v1）。

### WW-C-0920.v1

- **Proposition:** 対立する二つの集団の間に立つ章は、結末が一つの型に収まらない。
- **Scope class and boundary:** CROSS_UNIT。第三巻。
- **Units drawn on:** WW-U-0904、WW-U-0908、WW-U-0912。
- **Corpus and knowledge boundary:** V03 の本文と画像。第一巻と第二巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** INFERENCE、高い。
- **Support:** 第四章の年に一度の投げ合い〔V03 s016.b0129–0156〕、第八章の和解の予定〔V03 s020.b0236〕（第八章、語り手の名は本文に書かれない〔V03 s020.b0064〕、第 18 行）、第十二章の統合〔V03 s028.b0265–0267〕。
- **Counterevidence:** 第十四章の〈私〉どうしの戦いは二人の争いで、和解で閉じる。数えるかは定義による。
- **Strongest rival:** 三つの章の結末は、どれも語り手の介入の後に住民が選ぶ形で、その点では一つの型である。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V03 精読 K の債務）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING.md) I（WW-C-0920）。
- **Current authority:** WW-TX-0003 の巻末で凍結した版（v1）。

### WW-C-0921.v1

- **Proposition:** 第三巻はフランの師がイレイナの親であることを示し、灰色の髪の昔の旅の魔女の手がかりを重ねるが、どれも名や明言で結ばない。
- **Scope class and boundary:** RELATIONSHIP。第三巻。
- **Units drawn on:** WW-U-0907、WW-U-0912。
- **Corpus and knowledge boundary:** V03 の本文と画像。第一巻と第二巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE、HYPOTHESIS。
- **Confidence and reason:** 手がかりが結ばれないことは INFERENCE、高い。連鎖そのものは HYPOTHESIS、中（WW-OE-0988）。
- **Support:** 〔V03 s019.b0008〕〔V03 s028.b0091〕〔V03 s028.b0159〕〔V03 s028.b0207〕〔V03 s028.b0232–0234〕。 追記 — WW-CP-01（2026-12-23、WW-R-9016）：V05 の問い〔V05 s029.b0495–0523〕。母か父かは言わない。 追記 — WW-CP-01（2026-12-23、WW-R-9092）：V05 の師匠が手紙の受け手（WW-SUB-172）と同じ人なら、師匠は女性なので〔V05 s017.b0015〕〔V05 s019.b0023〕、親は母である（推論、WW-R-9092）〔外部知識の混入の疑い〕。
- **Counterevidence:** 第十二章の第四の区間の語り手（名なし、第 20 行）の落胆を、母の足跡が壊れていたことへの落胆と読む読みは、連鎖が正しい場合にだけ成り立つ。
- **Strongest rival:** 四つの状況証拠が重なって強まる（S_RECUR、S_FORM、第 24 行）。〔外部知識の混入の疑い〕
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V03 精読 K の債務）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING.md) I（WW-C-0921）。
- **Current authority:** WW-TX-0003 の巻末で凍結した版（v1）。

### WW-C-0922.v1

- **Proposition:** 第十四章は、巻を書物の枠で読み直すよう促す。
- **Scope class and boundary:** FORM。第三巻。
- **Units drawn on:** WW-U-0914。
- **Corpus and knowledge boundary:** V03 の本文と画像。第一巻と第二巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE、HYPOTHESIS。
- **Confidence and reason:** 読み直しの促しは INFERENCE、高い。巻の章がその本の章であることは HYPOTHESIS、中（WW-OE-1003、第 33 行）。
- **Support:** 日記帳の回し読みと本の制作〔V03 s032.b0522–0542〕、本を開く結び〔V03 s032.b0646–0657〕、挿絵 00026 の置き場所。
- **Counterevidence:** 日記帳と巻の各章の対応は本文にない。語る場所と時と目的も明かされない。
- **Strongest rival:** 本の制作は第十四章の中の出来事で、巻の成り立ちを語らない。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V03 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V03 精読 K の債務）。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING.md) I（WW-C-0922）。
- **Current authority:** WW-TX-0003 の巻末で凍結した版（v1）。

### WW-C-1202.v1

- **Proposition:** 第一章の語りは、エストの刑の仕組みを知った後の位置からなされている。
- **Scope class and boundary:** CROSS_UNIT。第四巻（読みの分類は CROSS_UNIT、INFERENCE）。
- **Units drawn on:** WW-U-1201、WW-U-1207、WW-U-1208、WW-U-1210。
- **Corpus and knowledge boundary:** V04 の本文と画像。第一巻から第三巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中（〈呪い〉の語の分布で中から高に上げる案は、査読 R-12 を受けて取り下げた）。
- **Support:** アムネシアの状態を〈呪い〉と呼ぶのは第一章〔V04 s011.b0050〕と第十章の刑の説明〔V04 s028.b0201〕〔V04 s028.b0206–0207〕だけで、第七章と第八章は〈病〉と言う〔V04 s021.b0239〕〔V04 s021.b0275〕〔V04 s022.b0042〕。第九章は、アムネシアの状態にはどちらの語も使わない（第九章の〈病〉は、疫病〔V04 s025.b0351〕と、ルーデラの顔〔V04 s025.b0211〕や病〔V04 s025.b0400〕について言う）
- **Counterevidence:** 〈不可思議な〉の形容と冗談の呪いの語。第一章は〈一日で〉と言い、刑の資料は〈一日おきに〉と言う〔V04 s028.b0201〕ので、第一章の語りが資料の文言に依るとは言えない。上げる根拠は語の分布の一点だけである。第一章の時の位置（WW-T-1201）。第 22 行
- **Strongest rival:** この行の記録には対抗の欄を別に立てていない。対抗の読みは Counterevidence の欄に含めて書いた（V04 精読 K の債務）。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V04 精読 K の債務）。
- **Dependencies:** WW-T-1201、第 22 行。〈第 n 行〉は WW-TX-0004 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING.md) I（WW-C-1202）。
- **Current authority:** WW-TX-0004 の巻末で凍結した版（v1）。

### WW-C-1218.v1

- **Proposition:** 第九章の疫病の原因はエストの魔法研究の副産物の汚染だという主張。
- **Scope class and boundary:** CROSS_UNIT。第四巻（読みの分類は CROSS_UNIT、ルーデラの SELF_REPORT）。
- **Units drawn on:** WW-U-1209。
- **Corpus and knowledge boundary:** V04 の本文と画像。第一巻から第三巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** SELF_REPORT（ルーデラの手紙）。
- **Confidence and reason:** 主張としては確か。真偽は第十章の材料で支えられる。
- **Support:** 手紙〔V04 s025.b0383–0385〕、第十章の試験紙と新聞（WW-OE-1250 の追記）
- **Counterevidence:** 第九章の中では検証されない
- **Strongest rival:** ルーデラは原因を推し量っただけで、汚染は疫病と別の害である。まだ試していない。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V04 精読 K の債務）。
- **Dependencies:** WW-OE-1250。〈第 n 行〉は WW-TX-0004 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING.md) I（WW-C-1218）。
- **Current authority:** WW-TX-0004 の巻末で凍結した版（v1）。

### WW-C-1219.v1

- **Proposition:** エリミアの殺害と研究、地下水路からの汚染、近隣の国の被害、〈大魔女ルーデラだか何だか〉と記憶される差出人の直訴状、アムネシアの調査、冤罪と刑の因果の連鎖。
- **Scope class and boundary:** CROSS_UNIT。第四巻（読みの分類は CROSS_UNIT）。
- **Units drawn on:** WW-U-1210。
- **Corpus and knowledge boundary:** V04 の本文と画像。第一巻から第三巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** SELF_REPORT（アムネシアの思い出話とエリミアの自供）、INFERENCE。
- **Confidence and reason:** 高い（アムネシアの思い出話とエリミアの自供に依る）。
- **Support:** 〔V04 s030.b0214–0278〕〔V04 s030.b0500–0503〕
- **Counterevidence:** 新聞は同じ場所を指しながら行為者を入れ替える。自供は汚染に触れない。直訴状の差出人とルーデラの同一は第 19 行
- **Strongest rival:** この行の記録には対抗の欄を別に立てていない。対抗の読みは Counterevidence の欄に含めて書いた（V04 精読 K の債務）。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V04 精読 K の債務）。
- **Dependencies:** 第 19 行。〈第 n 行〉は WW-TX-0004 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING.md) I（WW-C-1219）。
- **Current authority:** WW-TX-0004 の巻末で凍結した版（v1）。

### WW-C-1221.v1

- **Proposition:** 三人が記憶を保って出国するという願いに、第十章のエストの部分の語りが依存する。
- **Scope class and boundary:** CROSS_UNIT。第四巻（読みの分類は CROSS_UNIT、INFERENCE）。
- **Units drawn on:** WW-U-1207、WW-U-1210。
- **Corpus and knowledge boundary:** V04 の本文と画像。第一巻から第三巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中から高。第七章から第九章まで広げる読みは低いから中。
- **Support:** 願い〔V04 s030.b0576〕、第七章の規則の文言〔V04 s021.b0409〕〔V04 s021.b0411〕
- **Counterevidence:** 国民は消されない。規則は陳述による。述べるのは黒丸の区間の兵士と地の文〔V04 s021.b0409–0411〕、第十章のエリミア〔V04 s028.b0106〕と語り手〔V04 s028.b0124〕〔V04 s030.b0152〕で、作中で規則が働く場面はなく、示されるのは願いによる例外〔V04 s030.b0576〕だけである。第 21 行 追記 — WW-CP-01（2026-12-23、WW-R-9017）：ほかに、規則が働いた結果を、商人の伝聞が最も早く伝える〔V04 s021.b0065〕〔V04 s021.b0070〕〔V04 s021.b0072〕。
- **Strongest rival:** 語りは手元の日記に依り、記憶が消えても残る。記憶を保つ願いを前提にしなくてよい。まだ試していない。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V04 精読 K の債務）。
- **Dependencies:** 第 21 行。〈第 n 行〉は WW-TX-0004 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING.md) I（WW-C-1221）。局所の部分は [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K の WW-C-1221.v1。
- **Current authority:** WW-TX-0004 の巻末で凍結した版（v1）。

### WW-C-1222.v1

- **Proposition:** 巻は〈アムネシアの線の断片〉（第一章）、〈独立した五話〉（第二章〜第六章）、〈アムネシアの線の本体〉（第七章〜第十章）の三つの部分からなり、第一章が予告、後半が回収にあたる。
- **Scope class and boundary:** FORM。第四巻（読みの分類は VOLUME、OBSERVATION と INFERENCE）。
- **Units drawn on:** WW-U-1201 から 1210 と、目次。
- **Corpus and knowledge boundary:** V04 の本文と画像。第一巻から第三巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** OBSERVATION、INFERENCE。
- **Confidence and reason:** 高い（第一章の位置は推定）。
- **Support:** 目次の題の型〔V04 s010.b0003〕〔V04 s010.b0009〕〔V04 s010.b0012〕、章をまたぐ日数の連続、第一章の同行者と呪い
- **Counterevidence:** 対抗のまとまり（〈欺き〉と〈忘却〉、E 節）。WW-T-1201
- **Strongest rival:** この行の記録には対抗の欄を別に立てていない。対抗の読みは Counterevidence の欄に含めて書いた（V04 精読 K の債務）。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V04 精読 K の債務）。
- **Dependencies:** WW-T-1201。〈第 n 行〉は WW-TX-0004 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING.md) I（WW-C-1222）。
- **Current authority:** WW-TX-0004 の巻末で凍結した版（v1）。

### WW-C-1223.v1

- **Proposition:** 白丸は各章の主な語り手の区間、黒丸は語り手以外の声の区間を示し、黒丸の数は章の中で声が現れた順に付く。
- **Scope class and boundary:** FORM。第四巻（読みの分類は VOLUME、OBSERVATION）。 追記 — WW-CP-01（2026-12-23、WW-R-9017）：丸の記号の約束は巻ごと。五巻の規則ではない（V05 の約束は、V05 別冊の WW-C-1512）。数は V01 白 55、V02 白 62、V03 白 54 と黒 13、V04 白 38 と黒 11、V05 白 48 と黒 5 と二つ並びの白 1。
- **Units drawn on:** WW-U-1202。
- **Corpus and knowledge boundary:** V04 の本文と画像。第一巻から第三巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** OBSERVATION。
- **Confidence and reason:** 高い（白丸 38、黒丸 11、例外なし）。
- **Support:** G 節の表
- **Counterevidence:** 第二章だけが黒丸で始まる〔V04 s012.b0003〕。他の章は章頭に記号を置かず、第七章の記号のない三人称の章頭は語り手が決まらないので、規則はそこに及ばない（査読 R-11 と閉じの確かめ）。第 25 行
- **Strongest rival:** 黒丸は声の違いではなく、枠か時の移りを記す。まだ試していない。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V04 精読 K の債務）。
- **Dependencies:** 第 25 行。〈第 n 行〉は WW-TX-0004 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING.md) I（WW-C-1223）。
- **Current authority:** WW-TX-0004 の巻末で凍結した版（v1）。

### WW-C-1224.v1

- **Proposition:** 巻は、名と姿を借りた他人（第七章の誤った名指し、第二章の人形、第九章の人の姿のほうき）を置き、名や姿だけでは人を同定できないことを作中の出来事として示す。
- **Scope class and boundary:** CROSS_UNIT。第四巻（読みの分類は VOLUME、INFERENCE）。
- **Units drawn on:** WW-U-1202、WW-U-1207、WW-U-1209。
- **Corpus and knowledge boundary:** V04 の本文と画像。第一巻から第三巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中から高。
- **Support:** WW-X-1218、〔V04 s021.b0171〕〔V04 s012.b0185〕〔V04 s025.b0264〕
- **Counterevidence:** これを作者の意図とは言わない。第 1 行、第 17 行
- **Strongest rival:** 名と姿の取り違えは、逃走や救出の筋の手順で、同定の難しさを主題にしない。まだ試していない。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V04 精読 K の債務）。
- **Dependencies:** 第 1 行、第 17 行、WW-X-1218。〈第 n 行〉は WW-TX-0004 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING.md) I（WW-C-1224）。
- **Current authority:** WW-TX-0004 の巻末で凍結した版（v1）。

### WW-C-1225.v1

- **Proposition:** 本文を語り手一人の日記だけでできているとみる読みは、語り手でない声の区間と合わない。第十章の思い出話も、語り手の日記の一部としては置きにくい。
- **Scope class and boundary:** FORM。第四巻（読みの分類は VOLUME、INFERENCE）。
- **Units drawn on:** WW-U-1207、WW-U-1210。
- **Corpus and knowledge boundary:** V04 の本文と画像。第一巻から第三巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 高い。
- **Support:** 第二章のユーリィ、第七章の門番、第九章のほうきの区間（これだけで結論は保たれる）。第十章の思い出話〔V04 s030.b0191〕は補助の材料
- **Counterevidence:** 編者の枠や再構成の読みは排除されない。思い出話を記憶の戻った後のアムネシアの記録が組み込まれたものと読むこともできる（査読 R-04）。日記の題の一致〔V04 s021.b0311〕。第 23 行
- **Strongest rival:** この行の記録には対抗の欄を別に立てていない。対抗の読みは Counterevidence の欄に含めて書いた（V04 精読 K の債務）。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V04 精読 K の債務）。
- **Dependencies:** 第 23 行。〈第 n 行〉は WW-TX-0004 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING.md) I（WW-C-1225）。
- **Current authority:** WW-TX-0004 の巻末で凍結した版（v1）。

### WW-C-1226.v1

- **Proposition:** 第十章の結びは、冒頭の景色の〈私たち〉を消した同じ景色の後に〈私達〉が別々の旅路を進む一文を置き、第一巻の巻末の章の結びと型が合う。
- **Scope class and boundary:** FORM。第四巻（読みの分類は CROSS_UNIT と既刊との比較、FORMAL_RHYME）。
- **Units drawn on:** WW-U-1210。比較の相手は第一巻の巻末の章 WW-U-0314。
- **Corpus and knowledge boundary:** V04 の本文と画像。第一巻から第三巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** OBSERVATION、INFERENCE。
- **Confidence and reason:** 巻の中の反復は高い。第一巻との一致は中から高（査読 R-05 を受けて中から上げた）。
- **Support:** 〔V04 s028.b0004〕〔V04 s032.b0010–0013〕〔V01 s031.b0318〕〔V01 s031.b0331–0341〕。ダッシュの一語の行の一対〔V01 s031.b0304–0305〕〔V04 s030.b0570–0571〕
- **Counterevidence:** あとがきの言明は比較の後のパラテクストで、根拠にしない。第一章と第十章の語り手の旅路の段は第 12 行
- **Strongest rival:** 未試験。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V04 精読 K の債務）。
- **Dependencies:** 第 12 行。〈第 n 行〉は WW-TX-0004 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING.md) I（WW-C-1226）。
- **Current authority:** WW-TX-0004 の巻末で凍結した版（v1）。

### WW-C-1227.v1

- **Proposition:** 各章の語り手の地の文は、行為の完全な記録として扱えない。行為の要所は後の区間で明かされるか、明かされず、事実と異なる報告が二つある。
- **Scope class and boundary:** SUBJECT。第四巻（読みの分類は VOLUME、OBSERVATION と INFERENCE）。
- **Units drawn on:** WW-U-1202、WW-U-1204、WW-U-1207、WW-U-1210。
- **Corpus and knowledge boundary:** V04 の本文と画像。第一巻から第三巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** OBSERVATION、INFERENCE。
- **Confidence and reason:** 高い。
- **Support:** 第二章〔V04 s014.b0120–0154〕、第四章〔V04 s016.b0306〕、第七章〔V04 s021.b0341〕〔V04 s021.b0430〕、第十章の〈すべて〉と〈一つだけ〉〔V04 s030.b0319〕 追記 — WW-CP-01（2026-12-23、WW-R-9017）：第十章で、すべてを聞いたと言う行は〔V04 s030.b0078〕。
- **Counterevidence:** 語りを一律に信頼できないとは言わない（第三章）。四章の語り手を一人として束ねない。第 3、5、8、11 行
- **Strongest rival:** 伏せるのは種明かしの喜劇の手順で、記録の不完全さを示すものではない。まだ試していない。
- **Discriminator:** この行の記録には決め手の欄を立てていない。論証は Route の節にある（V04 精読 K の債務）。
- **Selection rule:** この行の記録には選び方の欄を立てていない。支えに挙げた単位と、反証に挙げた単位が範囲である（V04 精読 K の債務）。
- **Dependencies:** なし。〈第 n 行〉は WW-TX-0004 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING.md) I（WW-C-1227）。
- **Current authority:** WW-TX-0004 の巻末で凍結した版（v1）。
### WW-C-1506.v1

- **Proposition:** 籠と小鳥の語が、鳥籠の郵便局の局員と塔の上の王女を対にする。
- **Scope class and boundary:** CROSS_UNIT。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-1502、WW-U-1503。
- **Corpus and knowledge boundary:** V05 の本文と画像。第一巻から第四巻の本文は、籠と小鳥の語の検索に限る。
- **Warrant class:** FORMAL_RHYME。
- **Confidence and reason:** 二つの章で、囲われた人に籠の語が当たることは高い。二つの章を対にする意図があったかは決まらない。
- **Support:** 〔V05 s012.b0003〕〔V05 s012.b0139〕〔V05 s012.b0171〕〔V05 s013.b0319〕〔V05 s013.b0492〕
- **Counterevidence:** 局員の束縛は帽子の魔法、王女の束縛は父の保護で、原因は違う。第二章の語は建物の形から、第三章の語は章題から、別々に来たとも読める。
- **Strongest rival:** 第二章の語は鳩のいる建物の形から、第三章の語は章題から、別々に来ただけである。ただし第二章には、局員その人に鳥籠の語を当てる文が二つあり〔V05 s012.b0139〕〔V05 s012.b0171〕、建物の形にすぎないという部分だけでは説明できない。
- **Discriminator:** 初めに立てた条件（局員に籠か小鳥の比喩を当てる文が第二章にもう一つあること）は、上の二つの文で満たされている。対抗をなお分けるのは、どちらかの章の語りが、郵便局か局員と王女とを籠の語で結び付けて言う文である。第一巻から第五巻の本文にその文はないので、二つの章を対にする意図があったかは決まらない。
- **Selection rule:** 第一巻から第五巻の本文で籠と小鳥の語を探し、第二章と第三章の使用を全部読んだ。鳩を入れた実物の鳥籠〔V05 s012.b0005〕と、建物の形だけを言う文〔V05 s012.b0134〕〔V05 s012.b0443〕は、人に当てた例に数えない。原因の違い（帽子の魔法と父の保護）を反対の材料に数えた。
- **Dependencies:** なし。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1506）。
- **Current authority:** WW-TX-0005 の巻末で凍結した版（v1）。 後の版は WW-C-1506.v2（WW-R-9013、2026-12-23）。

### WW-C-1506.v2

- **Proposition:** 二つの章で、囲われた人に籠の語が当たる。小鳥の語は第三章だけにある。二つの章を対にする意図があったかは決まらない。
- **Scope class and boundary:** CROSS_UNIT。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-1502、WW-U-1503。
- **Corpus and knowledge boundary:** V05 の本文と画像。第一巻から第四巻の本文は、籠と小鳥の語の検索に限る。
- **Warrant class:** FORMAL_RHYME。
- **Confidence and reason:** 二つの章で、囲われた人に籠の語が当たることは高い。二つの章を対にする意図があったかは決まらない。
- **Support:** 〔V05 s012.b0139〕〔V05 s012.b0171〕〔V05 s013.b0319〕〔V05 s013.b0492〕
- **Counterevidence:** 局員の束縛は帽子の魔法、王女の束縛は父の保護で、原因は違う。第二章の語は建物の形から、第三章の語は章題から、別々に来たとも読める。
- **Strongest rival:** 第二章の語は鳩のいる建物の形から、第三章の語は章題から、別々に来ただけである。ただし第二章には、局員その人に鳥籠の語を当てる文が二つあり〔V05 s012.b0139〕〔V05 s012.b0171〕、建物の形にすぎないという部分だけでは説明できない。
- **Discriminator:** 初めに立てた条件（局員に籠か小鳥の比喩を当てる文が第二章にもう一つあること）は、上の二つの文で満たされている。対抗をなお分けるのは、どちらかの章の語りが、郵便局か局員と王女とを籠の語で結び付けて言う文である。第一巻から第五巻の本文にその文はないので、二つの章を対にする意図があったかは決まらない。
- **Selection rule:** 第一巻から第五巻の本文で籠と小鳥の語を探し、第二章と第三章の使用を全部読んだ。小鳥の語は〔V05 s013.b0319〕の一度だけである。鳩を入れた実物の鳥籠〔V05 s012.b0005〕と、建物の形だけを言う文〔V05 s012.b0003〕〔V05 s012.b0134〕〔V05 s012.b0443〕は、人に当てた例に数えない。原因の違い（帽子の魔法と父の保護）を反対の材料に数えた。
- **Dependencies:** なし。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1506）。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-1506.v1。改訂は WW-R-9013。

### WW-C-1523.v1

- **Proposition:** 第一章のアネモネの紹介は、第八章を読んだ後で意味が変わる。何の紹介だったかは決まらない。
- **Scope class and boundary:** CROSS_UNIT。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-1501、WW-U-1508。
- **Corpus and knowledge boundary:** V05 の本文と画像。
- **Warrant class:** UNRESOLVED。
- **Confidence and reason:** 意味が変わることは高い。三つの読みは決めない。
- **Support:** 〔V05 s011.b0052〕〔V05 s011.b0056〕〔V05 s025.b0465–0466〕〔V05 s025.b0567〕
- **Counterevidence:** 時点の認識、省略と評価の先取り、保留。第一章の聞き手がアネモネであること（第 16 行）と夜の位置（第 17 行）に依る。第 40 行。
- **Strongest rival:** 語り手は第一章の時点で真相を知らなかっただけで、後の章が意味を変えるというより、単に情報が増える。
- **Discriminator:** 第一章の夜が、第八章の告白の前か後かが決まれば、三つの読みのうち残るものが減る（WW-T-1502）。
- **Selection rule:** 第一章でアネモネを描く文を全部取り、第八章の告白と結びに照らした。一つの読みに決めるために選んだ文はない。
- **Dependencies:** 第 16 行、第 17 行、第 40 行。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1523）。
- **Current authority:** WW-TX-0005 の巻末で凍結した版（v1）。

### WW-C-1528.v1

- **Proposition:** 語り手の噓が、同じ場面か直後に作中で名指されて正される。それを第八章の自己規定の実行とする読みは弱い。
- **Scope class and boundary:** CROSS_UNIT。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-1508、WW-U-1509。
- **Corpus and knowledge boundary:** V05 の本文と画像。第一巻から第四巻の本文は、噓と冗談の語の検索と、挙げた所在に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 正されることは高い。自己規定の実行と読むことは低い。
- **Support:** 〔V05 s025.b0502〕〔V05 s029.b0146–0147〕〔V05 s029.b0166–0167〕〔V05 s029.b0179〕
- **Counterevidence:** 読者に言ったことをすぐ取り消す手順は、自己規定より前の巻にもある〔V01 s009.b0009–0010〕〔V02 s014.b0012–0014〕〔V03 s017.b0006–0009〕〔V01 s013.b0014〕。二つの章の語り手が旅路の段で一人であることは決まらないので、名の段で言う（第 4、5 行）。正す例は、第八章に一つ〔V05 s025.b0107〕〔V05 s025.b0115〕あり、残りは第九章に集まる。
- **Strongest rival:** 噓が正されるのは笑いの手順で、第八章の自己規定とは関わらない。前の巻の四つの例がこの対抗を支える。
- **Discriminator:** 初めに立てた条件（自己規定のない章で、読者に言った噓が同じように正される例）は、主張の支えがある第九章そのもので満たされていた。条件を自己規定より前の巻に移しても、〔V01 s009.b0009–0010〕〔V02 s014.b0012–0014〕〔V03 s017.b0006–0009〕〔V01 s013.b0014〕で満たされる。対抗が強まったので、自己規定の実行という部分を低いに下げた。二つをなお分けるのは、語り手が、正された噓を、たまに噓をつくという自分の言に結び付ける文である。第五巻までの本文にその文はない。
- **Selection rule:** 名のある語り手の五つの章で、語り手の陳述が本文の中で打ち消される所を探した。正される例は、第八章に一つあり、残りは第九章に集まる。第一巻から第四巻は、噓と冗談の語で探し、読者に言ったことをすぐ取り消す四つの所を開いた。相手への噓を読者にだけ明かす所〔V01 s012.b0112〕〔V04 s012.b0095〕は別の型とし、数えない。前の巻の四つでは語り手が自分で取り消し、第九章では別の人も噓と名指す。
- **Dependencies:** 第 4、5 行。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1528）。
- **Current authority:** WW-TX-0005 の巻末で凍結した版（v1）。

### WW-C-1530.v1

- **Proposition:** 語り手の強制が、骨董堂の反魔法主義に一定の理由があることを示す。
- **Scope class and boundary:** CROSS_UNIT。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-1504、WW-U-1509。
- **Corpus and knowledge boundary:** V05 の本文と画像。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中。
- **Support:** 〔V05 s029.b0196〕〔V05 s029.b0250〕〔V05 s017.b0204–0205〕
- **Counterevidence:** 骨董堂の側の言い分は、仕事である盗みを魔法使いに邪魔されてきたこと〔V05 s017.b0175〕〔V05 s029.b0240〕で、それを越える被害は書かれない。本文はその言い分を喜劇として扱う。第 42 行。
- **Strongest rival:** 語り手の行為は喜劇の誇張で、骨董堂の主義の当否について何も示さない。
- **Discriminator:** 骨董堂の側に、仕事である盗みを邪魔されたという言い分〔V05 s017.b0175〕を越える被害が、本文で語られれば強まる。今あるのはその言い分だけである。
- **Selection rule:** 骨董堂の主張が出る二つの章に限った。骨董堂の盗みと街への害、言い分が盗みの邪魔にとどまること〔V05 s017.b0175〕〔V05 s029.b0240〕は、反対の側の材料として残した。
- **Dependencies:** 第 42 行。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1530）。
- **Current authority:** WW-TX-0005 の巻末で凍結した版（v1）。 後の版は WW-C-1530.v2（WW-R-9014、2026-12-23）。

### WW-C-1530.v2

- **Proposition:** 語り手の強制が、骨董堂の反魔法主義に一定の理由があることを示す。
- **Scope class and boundary:** CROSS_UNIT。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-1504、WW-U-1509。
- **Corpus and knowledge boundary:** V05 の本文と画像。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 低から中。強制の行いは本文にあるが、それを反魔法主義の理由と結ぶのは、語り手の推量の一文〔V05 s029.b0196〕だけである。骨董堂の側の理由として伝えられるのは、魔法を使えないこと〔V05 s017.b0053〕と、盗みの邪魔〔V05 s017.b0175〕〔V05 s029.b0240〕で、強制を受けた経験ではない。
- **Support:** 語り手の推量〔V05 s029.b0196〕。強制の行いそのもの〔V05 s029.b0186–0195〕。痛覚を弄ったことを、話し相手に言わずにおくこと〔V05 s029.b0190〕。〔V05 s029.b0250〕は実行しない脅し〔V05 s029.b0251〕なので、弱い補い。
- **Counterevidence:** 骨董堂の側の言い分は、仕事である盗みを魔法使いに邪魔されてきたこと〔V05 s017.b0175〕〔V05 s029.b0240〕で、それを越える被害は書かれない。本文はその言い分を喜劇として扱う。第 42 行。 協会の役員は、骨董堂には魔法を使える者がおらず、だから力のある魔法使いを嫌うのだと伝える〔V05 s017.b0053〕。首領は、力のせいで仕事が失敗すると責める〔V05 s017.b0175〕。ミナは、嫌ってはいても目的は普通の賊と変わらないと言う〔V05 s027.b0152〕。どれも、語り手の強制とは別の説明である。
- **Strongest rival:** 語り手の行為は喜劇の誇張で、骨董堂の主義の当否について何も示さない。 もう一つの対抗は、嫌悪が似ていることから来るという説明である〔V05 s017.b0204–0205〕。前の版はこの行を支えに数えていた。
- **Discriminator:** 骨董堂の側に、仕事である盗みを邪魔されたという言い分〔V05 s017.b0175〕を越える被害が、本文で語られれば強まる。今あるのはその言い分だけである。
- **Selection rule:** 骨董堂の主張が出る二つの章に限った。骨董堂の盗みと街への害、言い分が盗みの邪魔にとどまること〔V05 s017.b0175〕〔V05 s029.b0240〕は、反対の側の材料として残した。
- **Dependencies:** 第 42 行。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1530）。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-1530.v1。改訂は WW-R-9014。

### WW-C-1532.v1

- **Proposition:** あてもない旅人という規定と、作者の道を追ってきた旅という言は、自己申告どうしの緊張で、どちらも噓とはしない。
- **Scope class and boundary:** CROSS_UNIT。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-1501、WW-U-1509。
- **Corpus and knowledge boundary:** V05 の本文と画像。
- **Warrant class:** CONTRADICTION（弱い）。
- **Confidence and reason:** 中。
- **Support:** 〔V05 s011.b0003〕〔V05 s029.b0516–0517〕
- **Counterevidence:** 行き先のないことと動機のあることは両立しうる。第 1、5、43 行。
- **Strongest rival:** 片方は軽口で、本当の自己理解はもう片方にある。
- **Discriminator:** 同じ旅路の語り手が、行き先のないことと作者の道を追うことを一つの場面で並べて言えば、緊張か両立かが決まる。
- **Selection rule:** 第五巻で、名のある語り手が自分の旅の目的を言う所を取った。二つの章の語り手が旅路の段で一人であることは仮定しない。
- **Dependencies:** 第 1、5、43 行。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1532）。
- **Current authority:** WW-TX-0005 の巻末で凍結した版（v1）。

### WW-C-1533.v1

- **Proposition:** フランとイレイナの部分的な描写を合わせて、首領と頭領の像を結べるのは読者だけである。
- **Scope class and boundary:** CROSS_UNIT。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-1504、WW-U-1509。
- **Corpus and knowledge boundary:** V05 の本文と画像。
- **Warrant class:** NARR。
- **Confidence and reason:** 中から高。
- **Support:** 〔V05 s017.b0133〕〔V05 s027.b0046〕〔V05 s027.b0090〕〔V05 s029.b0259〕
- **Counterevidence:** 首領と頭領が同じ人であること（第 30 行）に依る。別人でも、同じ呼び名を二人が別々に付けたという観察は残る。
- **Strongest rival:** 二つの像を結ぶのは読者だけではない。フランが第九章の場で頭領を見知っていて、語らないだけである。
- **Discriminator:** フランが頭領個人を前に戦った相手だと言えば外れる。第九章の問い〔V05 s029.b0268〕は組織に向けたとも読める。
- **Selection rule:** 首領と頭領の外見と呼び名を描く文を二つの章から取った。同じ人であること（第 30 行）は前提にせず、確度の上限にした。
- **Dependencies:** 第 30 行。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1533）。
- **Current authority:** WW-TX-0005 の巻末で凍結した版（v1）。

### WW-C-1535.v1

- **Proposition:** 第四章と第九章は、事件では反復、人の関係では連続である。
- **Scope class and boundary:** CROSS_UNIT。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-1504、WW-U-1509。
- **Corpus and knowledge boundary:** V05 の本文と画像。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中から高。
- **Support:** 〔V05 s029.b0213〕〔V05 s029.b0422〕
- **Counterevidence:** 頭領の過去の敗北の含みは、事件の側の連続も少し支える。第 29、30 行。
- **Strongest rival:** 頭領の再度の企ては前の敗北の結果で、事件の水準も連続である。
- **Discriminator:** 第九章の計画の理由に第四章の敗北が挙がれば、事件の側も連続になる。今は過去の敗北の含み〔V05 s029.b0213〕だけがある。
- **Selection rule:** 二つの章に共通する人、街、組織、物を全部並べ、因果で結ばれるものと、繰り返されるだけのものに分けた。
- **Dependencies:** 第 29、30 行。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1535）。
- **Current authority:** WW-TX-0005 の巻末で凍結した版（v1）。

### WW-C-1536.v1

- **Proposition:** 語り手は、自分の旅を本になぞらえて語る（自己言及）。本五冊という数と本巻の巻数との符合は、これと分けて扱う。
- **Scope class and boundary:** CROSS_VOLUME。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-0914、WW-U-1509。
- **Corpus and knowledge boundary:** V05 の本文と画像。第一巻から第四巻の本文と台帳は、挙げた所在と行に限る。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** なぞらえることは中。巻数との符合は低い。
- **Support:** 〔V05 s029.b0423〕〔V05 s029.b0513〕〔V05 s029.b0522〕〔V03 s032.b0534–0536〕
- **Counterevidence:** 五冊は作中の本の数で、第一巻で既に全五巻と書かれた〔V01 s027.b0009〕ので、符合は偶然で足りる。作者の言は支えに数えない。第 44 行。
- **Strongest rival:** 五冊は書物の事実を言うだけで、語り手は自分を書物の人になぞらえていない。
- **Discriminator:** 語り手が自分の旅の記録を本にすると言えば強まる。巻数との符合は、作中の本の数が巻に合わせて変わらない限り偶然で足りる。 Added — WW-TX-0007 (2026-12-23): The narrator of V07 chapter 6 makes the circumstances of one affair into a novel and goes round publishers with it 〔V07 s025.b0441〕. This is near the condition (saying that the record of the journey will be made into a book), but it is not a record of the whole journey, and the narrator has no name (WW-X-2117, possible, medium). It is not strengthened.
- **Selection rule:** 書物の冊数と、旅を本に喩える文を、第一巻、第三巻、第五巻から取った。作者の言は支えに数えない。
- **Dependencies:** 第 44 行。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1536）。
- **Current authority:** WW-TX-0005 の巻末で凍結した版（v1）。

### WW-C-1537.v1

- **Proposition:** 巻は、一つの枠物語ではなく、四組の対と一つの小話の集まりとして読むのがよい。
- **Scope class and boundary:** VOLUME。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-1501、WW-U-1502、WW-U-1503、WW-U-1504、WW-U-1505、WW-U-1506、WW-U-1507、WW-U-1508、WW-U-1509。
- **Corpus and knowledge boundary:** V05 の本文と画像。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 高い（枠が巻を覆わないこと）、中から高（対がまとまりの原理であること）。
- **Support:** 目次の題〔V05 s010.b0003–0011〕、E 節の表。
- **Counterevidence:** 対の結びつきの種類が組ごとに違う。二つの対抗のまとまり（E 節）。第 8、13、16、38 行。
- **Strongest rival:** 巻は、第一章が始める枠物語か、章の順に独立した短編の集まりで、対は題の遊びにすぎない。
- **Discriminator:** 第二章以降の章が第一章の聞き手に語られていることを示す標識があれば、枠の読みが戻る。
- **Selection rule:** 九つの章の全部を数えた。第五章は対をもたない反例として残した。
- **Dependencies:** 第 8、13、16、38 行。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1537）。
- **Current authority:** WW-TX-0005 の巻末で凍結した版（v1）。

### WW-C-1538.v1

- **Proposition:** 局所の規則三十のうち七つでは、言われた規則が、言い換え、確かめられない伝聞、装われた態度、立場の食い違いのどれかで、その根拠から離れている。三十の全部を分ける分類は立たない。
- **Scope class and boundary:** VOLUME。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-1502、WW-U-1504、WW-U-1506、WW-U-1507、WW-U-1508、WW-U-1509。
- **Corpus and knowledge boundary:** V05 の本文と画像。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 七つを四つの仕方で見分けることは中。全体の分類は、自分の条件で外れたので取り下げた。
- **Support:** WW-LW-1502、1509、1510、1517、1519、1524、1528。
- **Counterevidence:** 四つの定義を広げると、さらに五つ（WW-LW-1504、1508、1518、1521、1523）が入り、境は定義で動く。残る十八は入らない。どの規則も作り事だとは言わない。
- **Strongest rival:** 四つの仕方は読み手の分け方で、本文は規則を種類に分けていない。
- **Discriminator:** 初めに立てた条件（四つに入らない規則が多ければ分類が外れる）は満たされ、三十の全部の分類は外れた。残した主張は、七つの行のどれかで、言われた規則と根拠が離れていないことを本文が示せば、その分だけ減る。過半で示されれば立たない。
- **Selection rule:** 別冊の局所規則三十行（WW-LW-1501〜1530）を一つずつ分けた。言い換えは WW-LW-1502、1509、確かめられない伝聞は 1517、1519、装われた態度は 1524、立場の食い違いは 1510、1528 で、七つである。定義を広げて入るのは 1504、1508、1518、1521、1523 の五つ。入らないのは 1501、1503、1505、1506、1507、1511、1512、1513、1514、1515、1516、1520、1522、1525、1526、1527、1529、1530 の十八である。
- **Dependencies:** なし。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1538）。
- **Current authority:** WW-TX-0005 の巻末で凍結した版（v1）。 後の版は WW-C-1538.v2（WW-R-9015、2026-12-23）。

### WW-C-1538.v2

- **Proposition:** 局所の規則三十のうち八つでは、言われた規則が、言い換え、確かめられない伝聞、装われた態度、立場の食い違いのどれかで、その根拠から離れている。三十の全部を分ける分類は立たない。
- **Scope class and boundary:** VOLUME。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-1502、WW-U-1504、WW-U-1506、WW-U-1507、WW-U-1508、WW-U-1509。
- **Corpus and knowledge boundary:** V05 の本文と画像。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 八つを四つの仕方で見分けることは中。全体の分類は、自分の条件で外れたので取り下げた。
- **Support:** WW-LW-1502、1509、1510、1517、1519、1524、1527、1528。1527 は、効果の中身が三人の口を経る〔V05 s029.b0392–0394〕。
- **Counterevidence:** 四つの定義の広げ方で入りうる境の例がある（WW-LW-1503、1504、1508、1518、1521、1523）。境は定義で動くので、広げた数は言わない。どの規則も作り事だとは言わない。
- **Strongest rival:** 四つの仕方は読み手の分け方で、本文は規則を種類に分けていない。
- **Discriminator:** 初めに立てた条件（四つに入らない規則が多ければ分類が外れる）は満たされ、三十の全部の分類は外れた。残した主張は、八つの行のどれかで、言われた規則と根拠が離れていないことを本文が示せば、その分だけ減る。過半で示されれば立たない。
- **Selection rule:** 別冊の局所規則三十行（WW-LW-1501〜1530）を一つずつ分けた。確かめられない伝聞の規則とは、二人以上の口を経て語り手か読者に届き、その中身が、作中の場面で直接には確かめられない規則である。言い換えは 1502、1509。伝聞は 1517、1519、1527。装いは 1524。食い違いは 1510、1528。一部だけが条件に当たる規則は、中心の中身（何が起こるか）が伝聞だけによる時に入れる。場面が中身と両立するだけでは支えに数えないが、語り手が自分の経験として言う部分があれば入れない。1527 は、効果の中身で入る。効き目の長さは手下一人の言葉〔V05 s029.b0128〕、開け直せば戻ることは場面なので、数えない。1521 は、語り手が自分の修業として言う部分がある〔V05 s024.b0230〕ので入れない。境の例は、反証の欄の六つ。入らないのは 1501、1505、1506、1507、1511、1512、1513、1514、1515、1516、1520、1522、1525、1526、1529、1530 の十六。
- **Dependencies:** なし。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1538）。 [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 8 節と 13.3 節。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-1538.v1。改訂は WW-R-9015。

### WW-C-1539.v1

- **Proposition:** 名のある章の語り手が読者に対して操作するのは、主に順序と省略である。正されないまま他の箇所と衝突する事実の報告は、恋文の住所と文面のほかには見つからない。
- **Scope class and boundary:** VOLUME。第五巻の巻末（s034）まで。
- **Units drawn on:** WW-U-1501、WW-U-1502、WW-U-1503、WW-U-1508、WW-U-1509。
- **Corpus and knowledge boundary:** V05 の本文と画像。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中。
- **Support:** 〔V05 s025.b0530–0551〕〔V05 s029.b0188–0194〕
- **Counterevidence:** 反例の候補は、恋文の住所〔V05 s012.b0291〕〔V05 s013.b0456〕と二つの版（WW-OE-1509、WW-OE-1513）。語り手の見ていない所の偽りは、本文から知りえない。名の出ない三つの語り手には及ぼさない。第 1〜5 行。
- **Strongest rival:** 語り手は事実についても偽り、本文がそれを示す材料を置かないだけである。
- **Discriminator:** 名のある章で、ほかの箇所と衝突し、正されない報告がさらに見つかれば弱まる。
- **Selection rule:** 名のある語り手の五つの章に限った。名の出ない三つの語り手（第五章、第六章の結び、第七章）には及ぼさない。
- **Dependencies:** WW-OE-1509、WW-OE-1513、第 1〜5 行。〈第 n 行〉は WW-TX-0005 の〈査読に問うこと〉の行で、[取引記録](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md) の第 6 節にある。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING.md) I（WW-C-1539）。
- **Current authority:** WW-TX-0005 の巻末で凍結した版（v1）。

*Added 2026-12-23 (WW-CP-01).* WW-C-9001.v1 to WW-C-9005.v1 are new claims of the checkpoint after WW-MAIN-V05. Fifteen earlier claims received a second version, which stands after its first; the first version is kept and names the second. The section numbers in these rows are those of the [checkpoint document](checkpoints/WW_CP_01_CHECKPOINT.md).

### WW-C-9001.v1

- **Proposition:** 五巻の語り手イレイナの同一は、名の段で及ぶ。旅路の段では、第三巻から後の単位の語り手を、ほかの巻の単位の語り手と結ぶ縁に、確認がない。第一巻と第二巻の語り手の確認は旅路の段を含む。ただし、別の〈私〉だという読みを退ける理由は、二つの巻の中に複数の〈私〉の兆しがないことだけである。WW-GR-0005 と WW-R-9037 の後は、それを、共有される過去の中で続くという意味に読む。五巻を一人の経歴として書く時は、名の段で集めた合成だと断る。
- **Scope class and boundary:** SUBJECT（WW-SUB-001）。V01 から V05 の終わりまで。
- **Units drawn on:** 63 単位の全部。名で確かめた 37、参照で結んだ 3、名のない旅の魔女 22、主な語り手が別の人 1。 追記 — WW-TX-0006（2026-12-23）：第六巻の八つの語り手のうち、名の段で確認されたのは三つ（WW-X-1807、1809、1814。WW-R-1803〜1805）、可能にとどまるのは五つ（WW-X-1801、1805、1812、1816、1818）である。旅路の段は、どれも未決である（WW-X-1802、1806、1808、1810、1813、1815、1817、1819）。第六章と第八章の間だけ、薬の瓶によって同じ旅という可能が高い（WW-X-1821）。 Added — WW-TX-0007 (2026-12-23): The scope stays as it was, up to V05. Of the seven narrators in V07 who are compared with WW-SUB-001, three are confirmed at the name tier (WW-X-2107, 2109, 2121) and four are possible (WW-X-2101, 2105, 2115, 2117). At the journey tier, apart from the teacher of the serial and the narrator of V06 chapter 8 (WW-X-2123, confirmed), there is no connection with the earlier volumes. WW-X-2123 is the first confirmation in which the narrator of a unit from V03 onward is connected at the journey tier with the narrator of a unit of another volume (as far as the confirmed rows were looked up in the index of edges in the atlas).
- **Corpus and knowledge boundary:** V01 から V05 の本文。画像は台帳の注記による。
- **Warrant class:** OBSERVATION（名の分布と縁の状態）、INFERENCE（合成という扱い）。
- **Confidence and reason:** 高い。数は独立の評価者が数え直して一致した。 追記 — WW-TX-0006（2026-12-23）：第六巻の八つの語り手のうち、名の段で確認されたのは三つ（WW-X-1807、1809、1814。WW-R-1803〜1805）、可能にとどまるのは五つ（WW-X-1801、1805、1812、1816、1818）である。旅路の段は、どれも未決である（WW-X-1802、1806、1808、1810、1813、1815、1817、1819）。第六章と第八章の間だけ、薬の瓶によって同じ旅という可能が高い（WW-X-1821）。
- **Support:** 〔V03 s032.b0190–0192〕〔V03 s032.b0518–0519〕〔V03 s032.b0531–0533〕。WW-R-0901。第一、二巻の側の確認は WW-X-0302、0323、0604、0614、0633、0652、0662、0700、0701、0725。第三巻から後で最も強いのは WW-X-1502、1542、1551（どれも高い、可能）。
- **Counterevidence:** 飾りと師の記憶は巻をまたいで続く〔V05 s025.b0287〕〔V05 s029.b0176〕。ただし〈私〉たちが共にする範囲に入る。髪の話〔V05 s011.b0024〕は共有の外にあるが、二人まで絞るだけである（WW-X-9002）。
- **Strongest rival:** 第三巻第十四章は一章の趣向で、ほかの巻は初めから一人の旅を語っている。語り手自身が、ほかの〈私〉は自分の記憶から再現された、別の可能性の自分だろうと推す〔V03 s032.b0607〕。その推しが正しければ、旅路の段の問いは弱まる。ほかの〈私〉が本物か偶像かは決まっていない（WW-OE-1002）。
- **Discriminator:** 〈私〉の間で違うと本文が言う出来事を、第六巻から後の名のある語り手が自分の経験として語り、残る〈私〉を一人に絞ること。第五巻の髪の話〔V05 s011.b0024〕は題だけで、二人まで絞るにとどまる（WW-X-9002）。 Added — WW-TX-0007 (2026-12-23): イレイナ seven years earlier says that she has experience of going back in time 〔V07 s035.b0152〕. This touches on events that differ between the instances of 〈私〉 (“I”), but since it does not name one affair, the condition is not fulfilled (WW-X-2126, possible, medium to high).
- **Selection rule:** 五巻の全単位を、名、参照、名なし、別の語り手の四つに分けた。縁は、語り手どうしの SAME_REFERENT_CONFIRMED と POSSIBLE_SAME_REFERENT を全部見た。
- **Dependencies:** WW-C-0390.v2、WW-C-0915.v2。段の規則は WW-GR-0005 の (2)。
- **Route:** [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 3.1 節。
- **Current authority:** WW-CP-01 の版（v1、2026-12-23）。第二回の評価の後に文面を直した。第三回の評価の替えを当てた（2026-12-23）。

### WW-C-9002.v1

- **Proposition:** 五巻を通じて、名のある語り手の地の文は、出来事の有無についてはほぼ信じられる。手段の報告は、はっきりした形で一度破られる。順序と省略で読み手の理解を遅らせることは、どの巻にもある（V02 の例は、名のない第二章による）。
- **Scope class and boundary:** FORM。V01 から V05 の終わりまで。名のない単位には及ぼさない。
- **Units drawn on:** WW-U-0312、0603（名のない章）、0906、1202、1207、1210、1502、1503、1508、1509。
- **Corpus and knowledge boundary:** V01 から V05 の本文。画像は台帳の注記による。
- **Warrant class:** OBSERVATION（V04 の一件）、INFERENCE（広がり）。
- **Confidence and reason:** 中から高。V04 の一件は高い。ほかに見つからないことは、探し方の範囲に限る。
- **Support:** 〔V04 s021.b0341〕〔V04 s021.b0429–0430〕（金貨と言い、銅貨だった）。順序と省略：〔V01 s026.b0297–0303〕〔V02 s013.b0148–0151〕〔V03 s018.b0114–0116〕〔V04 s014.b0120–0154〕〔V05 s025.b0530–0551〕。
- **Counterevidence:** ほかに食い違う報告が二つある。V04 第十章は、すべてを聞いたと言った後で、一つだけ教えて欲しいと言わせる〔V04 s030.b0078〕〔V04 s030.b0319〕。V05 の恋文の住所と文面は、二つの章で合わない（WW-C-1539、WW-OE-1509、1513）。偽りか、省略か、誤記かは決まらない。V05 の指の場面は、折ったと読ませたまま少しの間置く〔V05 s029.b0160–0179〕。その場で名指される噓がある〔V05 s029.b0166–0167〕。語り手の見ていない所の偽りは、本文から知りえない。
- **Strongest rival:** 語り手は初めから信頼できず、本文が示すのは露見した分だけである。
- **Discriminator:** 手段ではなく出来事の有無について、名のある語り手の地の文が後で覆ること。
- **Selection rule:** 噓、冗談、実は、の類の語と、後の区間で言い直される報告を、五つの主精読と縁から集めて原文で開いた。五巻の全文を一文ずつ比べたのではない。
- **Dependencies:** WW-C-0394、0646.v2、1528、1539。この主張はどれも取り替えず、手段の報告という一点を足す。
- **Route:** [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 3.2.4 節と 4 節の項目 5。
- **Current authority:** WW-CP-01 の版（v1、2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。 後の版は WW-C-9002.v2（WW-R-1801、2026-12-23）。

### WW-C-9003.v1

- **Proposition:** 贈り物は思い出して悲しくなるので受け取らない、という旅人の決まりは、見つけた二例とも、言われたその場で外れる。
- **Scope class and boundary:** SUBJECT（語り手）。V01 と V02 の二つの場面。決まり一般には広げない。
- **Units drawn on:** WW-U-0314、WW-U-0609。
- **Corpus and knowledge boundary:** V01 から V05 の本文。画像は台帳の注記による。
- **Warrant class:** OBSERVATION。
- **Confidence and reason:** 高い（二例の中身）。型と言うには例が少ない。
- **Support:** 〔V01 s031.b0294–0296〕〔V02 s022.b0475–0481〕。後の巻で飾りを着けている〔V05 s025.b0287〕〔V05 s029.b0176〕。
- **Counterevidence:** 第四巻の別れでは、贈り物の話に、要らないと答える〔V04 s030.b0618–0619〕。理由は言わず、相手も物を持っていない〔V04 s030.b0621〕ので、決まりの例には数えない。言ったとおりに断る例は、滞在と同行の誘いに五つある（WW-C-0397）。旅を続けるという決まりは五巻で崩れない〔V04 s030.b0600–0601〕〔V05 s025.b0511〕。
- **Strongest rival:** 贈り物を断らないのは、相手が師とサヤだからで、決まりとの関わりはない。
- **Discriminator:** 関係の浅い相手からの贈り物に、同じ理由が言われる場面。
- **Selection rule:** 旅人として良い、良くないと言って行いを決める文を、五つの主精読の人物の節から集めた。旅人として、貰い物、贈り物の三語では五巻の本文を引き、この決まりを言う例はほかになかった。ほかの言い方は探していない。誘いを断る例は別に数えた。
- **Dependencies:** WW-C-0397。二つの場面の語り手が同じ旅路の人であることは、共有される過去の中で言える。
- **Route:** [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 3.2.2 節。
- **Current authority:** WW-CP-01 の版（v1、2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。 後の版は WW-C-9003.v2（WW-R-9091、2026-12-23）。

### WW-C-9003.v2

- **Proposition:** 贈り物は思い出して悲しくなるので受け取らない、という旅人の決まりは、二度言われる。二度目は、その場で外れて飾りを受け取る。一度目は、去って避けようとするうちに花が降り、受け取ったとは書かれない。
- **Scope class and boundary:** SUBJECT（語り手）。V01 と V02 の二つの場面。決まり一般には広げない。
- **Units drawn on:** WW-U-0314、WW-U-0609。
- **Corpus and knowledge boundary:** V01 から V05 の本文。画像は台帳の注記による。
- **Warrant class:** OBSERVATION。
- **Confidence and reason:** 高い（二例の中身）。外れるのは一例なので、型とは言わない。
- **Support:** 〔V01 s031.b0290–0299〕〔V01 s031.b0302–0315〕〔V02 s022.b0474–0483〕。後の巻で飾りを着けている〔V05 s025.b0287〕〔V05 s029.b0176〕。
- **Counterevidence:** 第四巻の別れでは、贈り物の話に、要らないと答える〔V04 s030.b0618–0619〕。理由は言わず、相手も物を持っていない〔V04 s030.b0621〕ので、決まりの例には数えない。言ったとおりに断る例は、第一巻の滞在と同行の誘いに五つあり（WW-C-0397）、第二巻にもある〔V02 s019.b0621–0622〕（WW-R-9059）。五巻の全部は数えていない。旅を続けるという決まりは五巻で崩れない〔V04 s030.b0600–0601〕〔V05 s025.b0511〕。
- **Strongest rival:** 飾りを受け取るのは、相手がサヤだからで、決まりが緩んだからではない。
- **Discriminator:** 関係の浅い相手からの贈り物に、同じ理由が言われる場面。
- **Selection rule:** 旅人として良い、良くないと言って行いを決める文を、五つの主精読の人物の節から集めた。旅人として、貰い物、贈り物の三語では五巻の本文を引き、この決まりを言う例はほかになかった。ほかの言い方は探していない。誘いを断る例は別に数えた。
- **Dependencies:** WW-C-0397。二つの場面の語り手が同じ旅路の人であることは、共有される過去の中で言える。
- **Route:** [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 3.2.2 節。二度とも外れると書くその節の文は、WW-R-9091 が改めた。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-9003.v1。改訂は WW-R-9091。

### WW-C-9004.v1

- **Proposition:** 師弟と母の線では、本文が読者に渡す材料と、語り手が知っていると認めることの差が、第三巻から第五巻の間で開く。第五巻は、認めない理由を、作者を知れば旅が終わるかもしれないという恐れとして、本人に言わせる。〔外部知識の混入の疑い〕
- **Scope class and boundary:** CROSS_UNIT。V03 から V05 の終わりまで。V01 は比べる元。
- **Units drawn on:** WW-U-0314、0907、0912、1504、1509。
- **Corpus and knowledge boundary:** V01 から V05 の本文。画像は台帳の注記による。
- **Warrant class:** OBSERVATION（材料と返事）、INFERENCE（差が開くこと）。
- **Confidence and reason:** 中から高。恐れは師と作者について言われる。母にまで及ぼすのは、WW-X-1559（中から高）が立つ場合に限る。
- **Support:** 〔V03 s019.b0008〕〔V05 s019.b0034–0035〕〔V05 s029.b0484–0496〕〔V05 s029.b0515–0523〕〔V05 s029.b0531–0532〕。
- **Counterevidence:** 本人は、もしかしたらと断って考える。とぼけは冗談の調子を持つ。フランの言う二つの事柄は、別の人のこととも読める〔V05 s029.b0504〕。
- **Strongest rival:** 語り手は本当に気付いておらず、読者だけが結んでいる。
- **Discriminator:** 語り手が、師か作者か母を名指して同じ人だと言うか、別の人だと言うこと。
- **Selection rule:** 母、師の師、作者のどれかの経歴か素性を言う行を、五巻から集めた。
- **Dependencies:** WW-C-0387、0404.v3（WW-R-9062、2026-12-23。前は v2）、0921、WW-X-0944、1518、1559、1560。
- **Route:** [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 3.3.1 節と 5.3.1 節。
- **Current authority:** WW-CP-01 の版（v1、2026-12-23）。第二回の評価が文面を見た。

### WW-C-9005.v1

- **Proposition:** 単位をまたいで順の決まった変化は、見つけた限りで四つの組である。サヤの身分、師とイレイナの間で口に出される言葉、アムネシアの記憶、ショコラとロザミアの間柄。どれも性格の変化とまでは言えない。
- **Scope class and boundary:** CROSS_UNIT。V01 から V05 の終わりまで。
- **Units drawn on:** WW-U-0301、0609。WW-U-0314、1509。WW-U-1201、1210、1506。WW-U-0604、1506。
- **Corpus and knowledge boundary:** V01 から V05 の本文。画像は台帳の注記による。
- **Warrant class:** OBSERVATION（両端の状態）、INFERENCE（順）。
- **Confidence and reason:** 中から高。師弟の組は WW-X-1551（高い、可能）を条件とする。
- **Support:** 〔V01 s009.b0285〕〔V02 s022.b0057〕。〔V01 s031.b0309〕〔V05 s029.b0541–0547〕。〔V04 s011.b0050〕〔V04 s030.b0587〕。〔V02 s014.b0311–0329〕〔V05 s021.b0157〕。
- **Counterevidence:** 一つの単位の中で年を隔てる変化は数えていない（シーラとフラン〔V05 s019.b0069–0076〕、サビーネ〔V03 s018.b0333〕、ユーリィ〔V04 s014.b0174〕）。ミナは、見えるものが変わっただけなので入れない。
- **Strongest rival:** 巻を追うごとに語り手が心を開いていくという、一本の成長の線。
- **Discriminator:** 線の上の二つの単位で、同じ種類の機会に違う選択が出ること。
- **Selection rule:** 単位をまたぐこと、前後が本文か時の行で決まること、両端が場面か本人の今の言葉で示されることの三つを満たすものを数えた。
- **Dependencies:** WW-T-0613、1506、1507、1515。V04 の第一章と第十章の順は、本文が決める（検査の文書の 3.5 節）。WW-X-1551。
- **Route:** [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 3.5 節。
- **Current authority:** WW-CP-01 の版（v1、2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-C-0911.v2

- **Proposition:** 原因を取り違えた救済の物語である。エステルは、変えられないと承知の上で、救えた世界があるという慰めを求めて遡る。救うべき人の像が誤っていたことでその慰めを奪われ、三年前に親友を処刑した人が、今度は十年前の少女を殺しかけ、記憶を失う。イレイナは止められなかった恐怖を引き受け、やり直しを戒める留保つきの結論に至る。批判の面として、その結論は、動けなかった人の事後の言葉でもある。
- **Scope class and boundary:** LOCAL_UNIT。WW-U-0911 の内だけ。
- **Units drawn on:** WW-U-0911。
- **Corpus and knowledge boundary:** V01 から V05 の本文。この主張は一つの単位の中だけで立つ。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中から高。出来事は本文にあり、批判の面は本文が言わない。
- **Support:** WW-E-1029、WW-E-1031、WW-E-1033、WW-E-1034。〔V03 s025.b0174〕〔V03 s025.b0176〕〔V03 s027.b0039–0046〕。
- **Counterevidence:** セレナの申告の真偽が決まらない（WW-OE-0977）。
- **Strongest rival:** セレナの側（虐待を隠した家庭と、殺人者を消費する国）の物語。
- **Discriminator:** 虐待の申告の真偽。
- **Selection rule:** WW-U-0911 の中で、エステルの遡る理由と、二人のセレナへの行いを言う行を集めた。
- **Dependencies:** WW-X-0982。WW-OE-0977、WW-OE-0981。
- **Route:** [V03 精読](readings/WW_MAIN_V03_READING_LOCAL_UNITS.md) D の WW-U-0911。改訂の理由は、この台帳の、Current authority が名指す WW-R。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-0911.v1（別冊、凍結）。改訂は WW-R-9073。

### WW-C-1209.v2

- **Proposition:** 漁を許す一言は、魚の毒の知識によって、街区を守る手に反転する。国王は、毒見の前に同意し、誓約書を交わしている。毒見は、誓いの後に出た国王の疑いを消し、食べられるのがアトリたちだけだという事実を隠したままにする。
- **Scope class and boundary:** LOCAL_UNIT。V04 第六章の取引の内だけ。
- **Units drawn on:** WW-U-1206。
- **Corpus and knowledge boundary:** V01 から V05 の本文。この主張は一つの単位の中だけで立つ。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中から高。順と、交渉の前にヴィオラが語り手に明かした説明は、本文にある〔V04 s020.b0065〕〔V04 s020.b0098–0118〕。国王が手を引くことは語り手の見込みで〔V04 s020.b0134〕、どの手が止めたかも書かれない。
- **Support:** 〔V04 s020.b0047〕〔V04 s020.b0056〕〔V04 s020.b0059〕〔V04 s020.b0066〕〔V04 s020.b0068–0088〕〔V04 s020.b0092–0094〕〔V04 s020.b0100–0104〕〔V04 s020.b0118〕。
- **Counterevidence:** 毒の説明は、交渉の前に語り手に向けたヴィオラの言葉だけによる。語られるのは交渉の場面の後である。
- **Strongest rival:** 国王を止めたのは魚ではなく、真相を書いた手紙である〔V04 s020.b0132–0133〕。
- **Discriminator:** 手紙を読んだ後の国王の振る舞いの記述。
- **Selection rule:** 第六章の取引の場面と、その後に語られる説明の場面を、続けて読んで集めた。
- **Dependencies:** WW-K-1214。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1206。改訂の理由は、この台帳の、Current authority が名指す WW-R。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-1209.v1（別冊、凍結）。改訂は WW-R-9081。

### WW-C-1210.v2

- **Proposition:** 最初の衝突は、脅しを意味する、敬礼に似た合図が原因だろう、とヴィオラは推し量る。どちらがどう取ったかは言わない。読みは二つある。(a) 兵の敬礼を、アトリたちが脅しと読んだ。(b) アトリの側が、脅しの合図を兵に向けた。(a) と (b) の区別は読み手のものである。
- **Scope class and boundary:** LOCAL_UNIT。V04 第六章の内だけ。
- **Units drawn on:** WW-U-1206。
- **Corpus and knowledge boundary:** V01 から V05 の本文。この主張は一つの単位の中だけで立つ。
- **Warrant class:** HYPOTHESIS（原因が合図だという所はヴィオラの推測。(a) と (b) は読み手の推測）。
- **Confidence and reason:** 全体は低から中。(a) だけなら中から高。別冊の行が本文と欄で分けていた強さを、この形にそろえる。
- **Support:** 〔V04 s018.b0194〕〔V04 s018.b0251〕〔V04 s020.b0016–0017〕〔V04 s020.b0141–0150〕。b0194 は、住民が敵意と受け取ったことの支えで、本当に敵意があったとみれば対抗になる。
- **Counterevidence:** 兵の側の記述がなく、推測はヴィオラ一人のもの〔V04 s020.b0150〕。
- **Strongest rival:** 住民が好戦的だという国の側の説明〔V04 s018.b0179〕、兵が荒らしに来たという住民の側の説明〔V04 s018.b0242〕、向こうが先に敵意を向けたという説明〔V04 s018.b0194〕。
- **Discriminator:** 兵の側から見た衝突の記述。
- **Selection rule:** 第六章で、衝突の起こりを言う台詞を集めた。
- **Dependencies:** WW-LW-1211。
- **Route:** [V04 精読](readings/WW_MAIN_V04_READING_LOCAL_UNITS.md) D の WW-U-1206。改訂の理由は、この台帳の、Current authority が名指す WW-R。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-1210.v1（別冊、凍結）。改訂は WW-R-9081。

### WW-C-1524.v2

- **Proposition:** 別れの日の予言は、泣くことと出ていくことの光景では当たり、見方の向きだけが逆だった、と語り手は言う。それは、泣く理由が予言の暗い見通しとは違った、という意味に取れる。これからも不幸な予言を続けるという中身が当たったかは決まらない。
- **Scope class and boundary:** LOCAL_UNIT。V05 第八章の、アネモネの最後の予言だけ。
- **Units drawn on:** WW-U-1508。
- **Corpus and knowledge boundary:** V01 から V05 の本文。この主張は一つの単位の中だけで立つ。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中から高。光景の一致と、見方が逆だという評があることは、本文にあり、高い〔V05 s025.b0580–0581〕。中から高なのは、予言の意味が外れたという解釈である。評は語り手のもので、泣く理由は一つに決まらない。
- **Support:** 〔V05 s025.b0487〕〔V05 s025.b0506–0507〕〔V05 s025.b0569–0577〕〔V05 s025.b0579–0581〕。
- **Counterevidence:** 旅人が去った日の朝にも予言をする姿が書かれる〔V05 s025.b0522〕。対話の前の朝とみる方が有力で、別れの後の朝とも読める（WW-OE-1543）。その後は書かれない。
- **Strongest rival:** 予言は意味でも当たった。本人は、見送って泣き、予言を続けると言っていた。
- **Discriminator:** 別れの後のアネモネの記述（WW-OE-1541、WW-OE-1543）。
- **Selection rule:** 第八章で、アネモネが自分の未来を言う台詞と、その後の出来事を並べた。
- **Dependencies:** WW-OE-1541、WW-OE-1543。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1508。改訂の理由は、この台帳の、Current authority が名指す WW-R。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-1524.v1（別冊、凍結）。改訂は WW-R-9084。

### WW-C-1502.v2

- **Proposition:** 書面で話すという決まりは、帽子が生む振る舞いを、本人が規則として語り直したものと読める。説明書の推奨が、職場で決まりとして伝わったという読みと並ぶ。
- **Scope class and boundary:** LOCAL_UNIT。V05 第二章の郵便局の決まりだけ。
- **Units drawn on:** WW-U-1502。
- **Corpus and knowledge boundary:** V01 から V05 の本文。この主張は一つの単位の中だけで立つ。
- **Warrant class:** INFERENCE。
- **Confidence and reason:** 中。帽子が書面の会話を生むことは、あとがきが言う〔V05 s012.b0379〕ので、疑わない。中なのは、決まりという言葉を本人が立てたという所である。局長の許可、帽子が取れた後の声、あとがきの三つの経路は、職場で決まりとして伝わったという対抗とも両立する。
- **Support:** 〔V05 s012.b0148〕〔V05 s012.b0249〕〔V05 s012.b0377–0381〕〔V05 s012.b0391〕。
- **Counterevidence:** 本人は規則と書く〔V05 s012.b0148〕。許可の言葉は、仕事の間の決まりを前提にしても読める〔V05 s012.b0249〕。
- **Strongest rival:** 説明書の推奨〔V05 s012.b0377〕が、職場で決まりとして伝わった。
- **Discriminator:** クチナシが決まりをだれから聞いたか、帽子を被る前に知っていたかの記述。規則を定めた文書か局長の命令の記述。
- **Selection rule:** 第二章で、書面で話すことの理由を言う行を集めた。
- **Dependencies:** WW-LW-1502。
- **Route:** [V05 精読](readings/WW_MAIN_V05_READING_LOCAL_UNITS.md) D の WW-U-1502。改訂の理由は、この台帳の、Current authority が名指す WW-R。
- **Current authority:** WW-CP-01 の版（v2、2026-12-23）。前の版は WW-C-1502.v1（別冊、凍結）。改訂は WW-R-9087。

*Added 2026-12-23 (WW-TX-0006).* WW-C-1823.v1 to WW-C-1827.v1 rest on more than one unit of WW-MAIN-V06; WW-C-9002.v2 replaces WW-C-9002.v1, which is kept and names it. They are mechanical copies of section K of the V06 annex; only the Route field was written out as links and, for the first five, the Current authority field added.

### WW-C-1823.v1 — 確かめないことが誤解を保つ

- **Proposition:** 第一、四、五、八章では、相手の気持ちか事情を、当人に確かめずに決めることが誤解を保ち、筋を動かす。そのうち二つ（第五章の呪い、第八章の薬）では、守るための行いが、守りたい人を傷つける。確かめられたかどうか、だれが責めを負うかは、章ごとに違う。
- **Scope class and boundary:** CROSS_UNIT。第六巻の四つの章。八章の規則ではない。
- **Units drawn on:** WW-U-1801、1804、1805、1808。比べに 1802、1803、1806、1807。
- **Corpus and knowledge boundary:** WW-MAIN-V06 の巻末（s042）まで。
- **Warrant class:** INFERENCE（四つの章の筋を並べた読み）。
- **Confidence and reason:** 中から高。四つの章では、誤解の中身と、それが解ける（または解けない）所が本文で示され、三つの章では、章の中のだれかが、決めていたことを名指す。巻の中心の形だとまでは言わない。
- **Support:** 第一章、ドロシーは笑い合う姿から裏切りと決める〔V06 s011.b0303–0313〕。第四章、薬剤師は石の意味から、男は閉じこもったことから、相手の気持ちを決める〔V06 s022.b0086〕〔V06 s022.b0138〕。第五章、ユースティアは、来た魔女を自分を奪う者と決める〔V06 s025.b0170–0173〕。第八章、ヴィヴィアンは、魔法のない人生に意味はないと言い〔V06 s034.b0073〕、友のような目に遭う人をなくすと言い、本人に、不幸になったと決めていたと指される〔V06 s036.b0466〕〔V06 s036.b0682〕〔V06 s036.b0693〕。守って害する二例は〔V06 s025.b0271–0276〕と〔V06 s036.b0278–0303〕。二つの母の比べは WW-X-1822。
- **Counterevidence:** 第二章では、事実を知ることが母を泣かせる〔V06 s016.b0003–0013〕。第七章では、知ろうとしたことが幻滅に終わる〔V06 s031.b0235〕。責めの重さは同じでない。第四章の二人は尋ねることができ、第五章の母は名乗れば危うくなり〔V06 s025.b0271〕、第八章の二人は、試験の一件から後、会っていない〔V06 s036.b0459〕。同じ所でヴィヴィアンは、友はそれなりに楽しくやっているだろうとも言うので、決めつけは一枚ではない。第一章では、イレイナに勘違いだと言われても疑いは解けない〔V06 s011.b0434–0450〕。
- **Strongest rival:** 誤解は短い話のよくある道具で、四つの章に共通することは、この巻について何も言わない。ほかの束ね方も立つ。姿か役を演じる話（第二、三、六、七、八章）と、知っていて言わない語り手（WW-C-1824）である。
- **Discriminator:** 前の条（語りか人物が、確かめずに決めたことを訳として名指すか）は、もう当てた。三つの章で満ちる。第四章ではほうきが、思いやりの行き過ぎによるすれ違いとまとめ〔V06 s022.b0165〕、第五章ではジュリオが、端から悪者と思って迎え撃ったと言い〔V06 s025.b0319〕、第八章ではエリザベスが、不幸になったと思っていたのだろうと言う〔V06 s036.b0682〕。第一章では見つけていない。筋の道具だという対抗は、その分だけ弱まる。まだ満ちていない条：四つの章のどれかで、当人が、誤解の中身に当たる事実を説明し、相手がそれを聞いた後も、同じ誤解が続くこと。その時は、確かめないことが保つという命題が崩れる。第一章が近い。イレイナは勘違いだと言い、自分は違うと打ち消すが〔V06 s011.b0434–0442〕、笑っていたと責められると黙り、訳を言わない〔V06 s011.b0443–0445〕。打ち消しだけなら、誤解は続く〔V06 s011.b0450〕。この条は四つの章を知った後に書いたので、この巻で満ちていないことは、試しの結果に数えない。四つを一つに束ねる言葉は、この巻にない。
- **Selection rule:** 八つの単位の主読と、六つの寄与の総合から、誤解か取り違えが筋を動かす箇所を集め、章の全部について当てはまるかを尋ねた。
- **Dependencies:** WW-C-1801、WW-C-1809、WW-C-1811、WW-C-1812、WW-C-1819、WW-X-1822。語り手がだれかには依らない。
- **Route:** [V06 精読](readings/WW_MAIN_V06_READING.md) E 5。
- **Current authority:** WW-TX-0006 の巻末で凍結した版（v1、2026-12-23）。

### WW-C-1824.v1 — 知っていたことを後で明かす

- **Proposition:** 第三、五、八章では、語り手は、筋の中の時点で知っていた大事なことを、読者には後で明かす。第一章にも軽い例がある。明かし方と、伏せたことの重さは章ごとに違う。はっきりした偽りの報告は、第三章だけにある。
- **Scope class and boundary:** CROSS_UNIT、FORM（語りの性質）。語り手の人となりについては仮説にとどめる。
- **Units drawn on:** WW-U-1803、1805、1808。軽い例に 1801。
- **Corpus and knowledge boundary:** WW-MAIN-V06 の巻末（s042）まで。
- **Warrant class:** OBSERVATION（知った時と明かす時のずれ）、INFERENCE（一つの形としてまとめること）。
- **Confidence and reason:** 語りの性質としては高い。ずれは三つの章とも本文の順と日付で確かめられる。人となりとしては低い。
- **Support:** 第三章、砂糖と手紙を後で言う〔V06 s017.b0313〕〔V06 s017.b0317–0347〕。第五章、シリスとの出会いを、家の話が終わった後に語る〔V06 s025.b0188–0247〕。第八章、相棒の正体と目的を六日目の後に語る〔V06 s036.b0614–0671〕。その前に、一か月前の区間で、母を名を出さずに書く〔V06 s036.b0188–0209〕。第一章、賭けたことを、辞退〔V06 s011.b0554–0556〕の後で言う〔V06 s011.b0586〕〔V06 s013.b0004–0010〕。
- **Counterevidence:** 第八章で読者が偽名の人を生徒だと信じるのは、口絵の紹介文がそう書くからでもある〔V06 画像 images/00004.jpeg、配置 s004.b0001〕。語り手だけの仕業ではない。第八章の順の訳は頁の数だという著者の言がある〔V06 s039.b0045〕。第二、四、七章には、この形が見つからない。第六章では、語り手は明かさないままで、別の声が明かす。
- **Strongest rival:** 筋の種明かしは短い話の普通の作りで、語り手の性質として数えるに当たらない。
- **Discriminator:** 読者に伏せたことを、語り手が、伏せたと自分で名指すこと。第三、五、八章には見つからない。人への噓は名指される〔V06 s017.b0302〕〔V06 s025.b0336〕。
- **Selection rule:** 八つの章の、語られる順と起きた順の違いを別冊 L の行で比べ、語り手が当時知っていたと分かるものだけを数えた。
- **Dependencies:** WW-C-1807、WW-C-1813、WW-C-1820、WW-T-1803、WW-T-1805、WW-T-1809。語り手を WW-SUB-001 と書くことには、WW-X-1807（確認）、WW-X-1812、WW-X-1818（可能）が要る。
- **Route:** [V06 精読](readings/WW_MAIN_V06_READING.md) E 6。
- **Current authority:** WW-TX-0006 の巻末で凍結した版（v1、2026-12-23）。 The later version is WW-C-1824.v2 (WW-R-2107, 2026-12-23).

### WW-C-1825.v1 — 自分の親切を小さく言う三つの形

- **Proposition:** 名のある語り手は、自分の親切を小さく報告する傾きがある。形は三つあり、一つの癖に束ねられない。自分からは言わない（第六章）、軽い訳を先に言う（第八章）、別の訳を後で足す（第一章）である。人に与えた害も小さく言うことがある。
- **Scope class and boundary:** SUBJECT。名の段の語り手、第六巻の三つの章。
- **Units drawn on:** WW-U-1801、1806、1808。比べに 1802、1807。
- **Corpus and knowledge boundary:** WW-MAIN-V06 の巻末（s042）まで。既刊は WW-C-0402 だけを引く。
- **Warrant class:** INFERENCE（行いと報告の比べ）。
- **Confidence and reason:** 中。はっきりした例は第六章の一つで、ほかの二つは、親切な訳も同じ章で言われる。
- **Support:** 第六章、見舞金と本のことは黒丸の区間で分かり〔V06 s028.b0326–0342〕、語り手は大したことはしていないと言う〔V06 s028.b0348–0350〕。第八章、うまいパンのためだと言い、その場の勢いだったとまとめる〔V06 s036.b0662–0664〕。第一章、報酬は要らないと言い〔V06 s011.b0554–0556〕、母に会って金を取る気がなくなったと地の文で言った後で〔V06 s011.b0560–0561〕、賭けのためだったと足す〔V06 s011.b0586〕。
- **Counterevidence:** 助けた訳を平らに書く所がある。昔の境遇に近い〔V06 s011.b0130〕、見捨てられなくなった〔V06 s036.b0667–0668〕。第二章では策を誇り、第七章では助言の失敗まで語る。害を小さく言う例は第六章にある〔V06 s028.b0349〕。
- **Strongest rival:** 落ちを付けるための語りの芸で、行いと比べて人となりを量るものではない。
- **Discriminator:** 語り手が、助けた訳を温かく言いすぎ、行いがそれに及ばない例。この巻では見つけた限りない。
- **Selection rule:** 八つの章で、語り手が人のためになることをした場面を WW-OP の行から拾い、その報告の有無と言い方を見た。
- **Dependencies:** WW-C-1803、WW-C-1816、WW-C-0402。語り手を結ぶ WW-X-1814（確認）、WW-X-1801、WW-X-1818（可能）。第一章と第八章の材料は、縁が可能にとどまる間は条件つきである。第六章の黒丸の区間の語り手がイレイナ自身なら（WW-OE-1831）、見舞金と本のことを先に読者へ出したのも、三人称で書いた本人になる。その時、〈自分からは言わない〉は、〈私〉と名乗る区間では自分から言い出さない、に狭まり、第六章の例は弱まる。どちらの場合も、確度は中のままとする。
- **Route:** [V06 精読](readings/WW_MAIN_V06_READING.md) F 1。
- **Current authority:** WW-TX-0006 の巻末で凍結した版（v1、2026-12-23）。 The later version is WW-C-1825.v2 (WW-R-2108, 2026-12-23).

### WW-C-1826.v1 — 手を出すかどうかに一つの規則はない

- **Proposition:** この巻でも、名のある語り手が手を出すか、黙るか、去るかは、報酬、危険、同情、原因のどれか一つでは分けられない。近くにいて顔の分かる一人には動きやすく、離れた多数には注意が向かない、という見方は仮説として残る。
- **Scope class and boundary:** SUBJECT。第六巻の八つの章。
- **Units drawn on:** WW-U-1801〜1808。
- **Corpus and knowledge boundary:** WW-MAIN-V06 の巻末（s042）まで。
- **Warrant class:** INFERENCE。仮説の部分は HYPOTHESIS。
- **Confidence and reason:** 規則がないことは高い（それぞれの規則に、この巻の中の反例がある）。仮説は低から中。
- **Support:** 報酬なしに助ける〔V06 s036.b0646–0664〕、報酬があるのに仕事を忘れる〔V06 s028.b0089〕、もてなされた相手に真相を告げずに去る〔V06 s025.b0293–0301〕、自分の売ったマッチの害を小さく言うだけで済ます〔V06 s028.b0349–0350〕。仮説の側：第一、二、六、八章で手を差しのべる相手は、どれも目の前の一人である。第四章で手を出すのはほうきなので、数えない。
- **Counterevidence:** 第七章では、すれ違うだけの女性が襲われかねないことを、助言の訳にする〔V06 s031.b0128–0134〕。
- **Strongest rival:** どの章も筋の都合で動き、方針を尋ねること自体が合わない。
- **Discriminator:** 仮説について：顔の分かる一人と、離れた多数の害とが同じ場面で比べられ、語り手が選ぶこと。この巻では、第三章が近いが、国の人々への害は語り手の言葉に出ないので、選んだのか気づかないのかが分からない。 Added — WW-TX-0007 (2026-12-23): Not fulfilled in V07. In chapter 3 the freedom of two people whose faces are known and the course of a country's war stand side by side in one conversation 〔V07 s017.b0260–0263〕, but the narrator disposes of the country with a flippant remark and does not say that she compared the two and chose. As to when a hand is lent and when not, there are chapter 2, where she is asked and helps; chapter 3, where she does not grant the request and helps in another form; chapter 5, where she knows and leaves; and chapter 9, where she shields someone without being asked 〔V07 s035.b0117–0119〕. No single rule is found. The proposition is about V06 and is not changed.
- **Selection rule:** WW-OP の行のうち、語り手が選んだものを全部並べた。
- **Dependencies:** WW-C-0396、WW-C-0643.v2（第一、二巻の同じ結果。この巻はそれに材料を足すが、版は変えない）。語り手を結ぶ八つの縁。第一、二、五、七、八章の材料は、縁が可能にとどまる間は条件つきである。
- **Route:** [V06 精読](readings/WW_MAIN_V06_READING.md) F 1。
- **Current authority:** WW-TX-0006 の巻末で凍結した版（v1、2026-12-23）。

### WW-C-1827.v1 — この巻の丸の記号

- **Proposition:** 第六巻では、白丸の後の区間はすべてイレイナの一人称で、黒丸の後の区間はすべてイレイナの一人称でない。章の頭の区間と、日付の行で始まる区間には記号がなく、この約束は及ばない。第六章の黒丸の区間の語り手がだれかは、記号からは決まらない。
- **Scope class and boundary:** FORM。第六巻だけ。既刊の約束は巻ごと、章ごとに違う（WW-C-0916、WW-C-1223、WW-C-1512）。
- **Units drawn on:** WW-U-1801〜1808。
- **Corpus and knowledge boundary:** WW-MAIN-V06 の巻末（s042）まで。
- **Warrant class:** OBSERVATION。
- **Confidence and reason:** 高い。白丸三十九、黒丸十一の全部を主任が数え直した。
- **Support:** 黒丸の後：第一章のドロシー〔V06 s011.b0258〕、第三章の結びの三人称〔V06 s019.b0004〕、第四章のほうき〔V06 s020.b0028–0030〕、第六章の三人称〔V06 s028.b0037〕。白丸の後の例：〔V06 s017.b0017–0020〕〔V06 s025.b0249–0252〕〔V06 s028.b0347–0350〕。
- **Counterevidence:** 記号のない所で声が替わる。第一章の頭はドロシー〔V06 s011.b0003–0004〕、第三章の頭は三人称〔V06 s017.b0003〕である。後書きにも黒丸が八つあるが、箇条の印で、数えない。
- **Strongest rival:** 丸は、語り手ではなく、焦点の人の交替を示す。第五章で、ほかの人の過去を語る区間が白丸であることが、これに反する〔V06 s025.b0070–0073〕〔V06 s025.b0249–0252〕。黒丸の側では、第六章の三人称の区間がどちらの読みとも合う。
- **Discriminator:** 黒丸の後にイレイナの一人称が来ること。この巻にはない。後の巻については WW-F-1809 の予想がこれを使う。
- **Selection rule:** 全部の丸を本文の順に並べ、直後の区間の一人称を見た。
- **Dependencies:** WW-OE-1831。
- **Route:** [V06 精読](readings/WW_MAIN_V06_READING.md) G 2。
- **Current authority:** WW-TX-0006 の巻末で凍結した版（v1、2026-12-23）。

### WW-C-9002.v2 — 名のある語り手の地の文の信頼

- **Proposition:** 六巻を通じて、名のある語り手の地の文は、外から見える行いと発言が起きたこと（だれが、どこで、何をし、何と言ったか）については、ほぼ信じられる。はっきりした偽りの報告は二度見つかり、種類が違う。第四巻第七章では、渡す行いは起きたが、渡した物が何かが偽りである（金貨と言い、銅貨だった）。第六巻第三章では、入れた物を薬のように言い、その薬が効いて相手が思考力を失ったという、起きていない変化を、起きたこととして述べる。だから、物が何であるか、行いが何を引き起こしたか、人がどんな状態にあるかの報告は、行いと発言の報告と同じほどには信じられない。第四巻の例は語り手のいない場面が覆し、第六巻の例は語り手自身が同じ章の中で正す。順序と省略で読み手の理解を遅らせることは、どの巻にもある（V02 の例は、名のない第二章による）。
- **Scope class and boundary:** FORM。V01 から V06 の終わりまで。名のない単位には及ぼさない。
- **Units drawn on:** WW-U-0312、0603（名のない章）、0906、1202、1207、1210、1502、1503、1508、1509、1803、1805、1808。
- **Corpus and knowledge boundary:** WW-MAIN-V06 の巻末（s042）まで。
- **Warrant class:** OBSERVATION（二件の食い違い）、INFERENCE（広がりと、知って書いたこと）。
- **Confidence and reason:** 中。二件はどちらも高い。前の版の中から高から下げる。前の版の見分けの条が第六巻の例で満ち、命題を狭めて残したからである。狭めた形は、まだ後の本文で試されていない。ほかに見つからないことは、探し方の範囲に限る。
- **Support:** 第四巻：〔V04 s021.b0341〕〔V04 s021.b0429–0430〕。第六巻：〔V06 s017.b0190〕〔V06 s017.b0194〕〔V06 s017.b0198〕〔V06 s017.b0200–0202〕〔V06 s017.b0215〕（薬のせいで真実を話すと言う）と〔V06 s017.b0313〕（入れたのは砂糖だった）。塊を入れたこと〔V06 s017.b0184〕とローリーが話したこと〔V06 s017.b0195〕は、後の種明かしでも崩れない。順序と省略：〔V01 s026.b0297–0303〕〔V02 s013.b0148–0151〕〔V03 s018.b0114–0116〕〔V04 s014.b0120–0154〕〔V05 s025.b0530–0551〕〔V06 s025.b0124〕〔V06 s036.b0457–0503〕。
- **Counterevidence:** 起きていない薬の効き目を起きたこととして述べる第六巻の文は、〈出来事の有無は信じられる〉という前の版の文への反例である。第五巻では、敵の指を折ったと読ませる擬音と、快く応えてくれたという文が、少し後で正される。指は限りまで曲げただけで、折っていない〔V05 s029.b0160–0195〕。曲げる行いは起きているので、狭めた命題の反例には数えないが、最も近い例である。第四巻の〈すべて〉と〈一つだけ〉の食い違い〔V04 s030.b0078〕〔V04 s030.b0319〕。第五巻の恋文の住所と文面（WW-C-1539、WW-OE-1509、WW-OE-1513）。第六巻第八章には、見かけだけを言い切る文がある〔V06 s036.b0058〕。語り手の見ていない所の偽りは、知りえない。
- **Strongest rival:** 語り手は初めから信頼できず、本文が示すのは露見した分だけである。命題を狭めたことは、反例に合わせて逃げただけだとも言える。第六巻の例については、記者を騙す見せかけの内側から書いた戯れで、偽りの報告に数えない、という読みもある。
- **Discriminator:** 名のある語り手が地の文で起きたと述べた、外から見える行いか発言が、起きていなかったと、後の本文で分かること。この条は、第六巻の例を知った後に書いた。だから、第一巻から第六巻で見つけていないことは、試しの結果に数えない。初めて試されるのは第七巻からである。
- **Selection rule:** 第五巻までは前の版のとおり。第六巻は、八章の一人称の地の文で、後の区間に言い直されるか衝突する報告を、章ごとの読みと六つの寄与から集め、原文で開いた。第三章と第五章を一文ずつ真偽の表にすることは、していない。
- **Dependencies:** WW-C-0394、WW-C-0646.v2、WW-C-1528、WW-C-1539、WW-C-1807、WW-C-1813、WW-C-1820。
- **Route:** [V06 精読](readings/WW_MAIN_V06_READING.md) E 6。前の版は [V05 境界の全体検査](checkpoints/WW_CP_01_CHECKPOINT.md) の 3.2.4 節と 4 節の項目 5。
- **Current authority:** WW-TX-0006 の版（v2、2026-12-23）。査読の所見を受けて、命題、確度、見分けの条を書き直した。前の版は WW-C-9002.v1。改訂は WW-R-1801。 The later version is WW-C-9002.v3 (WW-R-2106, 2026-12-23).

*Added 2026-12-23 (WW-TX-0007).* WW-C-2101.v1 and WW-C-2117.v1 to WW-C-2119.v1 rest on more than one unit of WW-MAIN-V07. WW-C-9002.v3, WW-C-1824.v2 and WW-C-1825.v2 replace WW-C-9002.v2, WW-C-1824.v1 and WW-C-1825.v1, which are kept and name them. They are mechanical copies of section I of the V07 reading; only the Route field was written out as links.

### WW-C-2101.v1 — Chapter 1 is a frame cut from the beginning of the story of chapter 6

- **Proposition:** The meeting in the shop in chapter 1 is the opening scene of the plot of chapter 6, separated off and placed at the head of the volume. From a reader of chapter 1 alone it is withheld both that the shopkeeper is herself a party to the story and that the 〈私〉 (“I”) received a request here.
- **Scope class and boundary:** CROSS_UNIT. Chapters 1 and 6 of V07 only.
- **Units drawn on:** WW-U-2101, 2106.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V07 (s042).
- **Warrant class:** INFERENCE (the reading that the scenes of the two chapters are one and the same single event).
- **Confidence and reason:** Very high. The narrator of chapter 6 looks back, as the narrator's own affair, on standing and reading in the shop on the first day, on the shopkeeper's old tale and on the invitation to the back. The strength of WW-X-2104 is the upper limit.
- **Support:** The end of chapter 1 〔V07 s011.b0028〕〔V07 s011.b0039–0041〕 and the recollection in chapter 6 〔V07 s025.b0352–0356〕〔V07 s025.b0380–0385〕.
- **Counterevidence:** The words of invitation, when repeated, do not agree character by character 〔V07 s025.b0381〕. Chapter 1 gives neither the name of the country nor the request.
- **Strongest rival:** Chapter 1 is a prologue that presents all the stories from chapter 2 on as old tales. This is weak, because the narrators of chapters 2 to 5 are not the shopkeeper but a travelling “I”, or サヤ (Saya) and フラン (Furan), who tell their own affairs.
- **Discriminator:** That a later volume has a sentence showing, after the scene of chapter 1, an event incompatible with the recollection of chapter 6 (another day, another shopkeeper).
- **Selection rule:** The beginnings and ends of the ten chapters were set side by side, and the places where a later chapter tells the same scene again were collected. Only this pair and chapters 7 and 10 (WW-X-2129) fit (as far as found).
- **Dependencies:** WW-X-2103, WW-X-2104, WW-T-2101, WW-SUB-392.
- **Route:** [V07 reading](readings/WW_MAIN_V07_READING.md) E 1.
- **Current authority:** The version frozen at the end of the volume in WW-TX-0007 (v1, 2026-12-23).

### WW-C-2117.v1 — Withholding why one came and telling only the reaction

- **Proposition:** In chapter 6 and in chapters 8 to 10 of V07, a narrator who is a travelling witch withholds from the reader the reason why she came to the place, and what she knew beforehand. Meanwhile the narration offers only reactions to events and something small that she really thinks, and later in the same story the narrator discloses the reason of her own accord. This says that the narration works in this way; it does not say that the narrator planned it so.
- **Scope class and boundary:** CROSS_UNIT, FORM. Two stories of V07. It is not called a habit of イレイナ (Ireina). If that could be said at all, it would be on the one instance of the serial only.
- **Units drawn on:** WW-U-2106, 2108, 2109, 2110. As a near instance 2105.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V07 (s042).
- **Warrant class:** OBSERVATION (the gap between the time of knowing and the time of disclosing), INFERENCE (taking the two as one form).
- **Confidence and reason:** Medium to high. That there is withholding can be verified in both stories from the narrator's own words. For the serial it remains undecided which sentences belong to the withholding and which to rough knowledge at the time (WW-OE-2133), so it is not set at high. As a plan, low.
- **Support:** In chapter 6 the encounter with the awakening is written as something sudden 〔V07 s023.b0093–0095〕, the matter of money is admitted in the narration 〔V07 s025.b0052–0055〕, and the request is disclosed later 〔V07 s025.b0380–0385〕. In the serial she tilts her head over the sand and over where the missing have gone 〔V07 s030.b0044–0045〕, and in chapter 10 discloses that she had come for this affair 〔V07 s036.b0098–0104〕. In between, the narration says of her own words that they ring false 〔V07 s036.b0016〕.
- **Counterevidence:** アルテ (Arute) in chapter 7 writes of a lie at once that it is a lie 〔V07 s027.b0144〕. In chapter 2 and in イレイナ's segment of chapter 4 this form is not found. The narrator of chapter 5 stops herself in the middle of realising 〔V07 s021.b0190–0193〕, but that is not withholding something she knows. In the serial the sentences also make sense if the teacher did not know the details, apart from the sand of the library. The narration of chapter 9 calls the journey of the two to the past an inescapable fate 〔V07 s033.b0113〕. This can also be taken as a sign that she had known beforehand, so it is not said that the withholding continues without a gap up to chapter 10.
- **Strongest rival:** It is the ordinary construction of a plot with an explanation at the end. For the serial there is also the explanation that the writing side added what was convenient chapter by chapter, so that the knowledge simply does not match.
- **Discriminator:** That in a later volume a narrator who has a name ends a story with the reason for coming still withheld and discloses it later in another story. The restriction “discloses it later in the same story” would then fall.
- **Selection rule:** For each narrator of the ten chapters, the things that later turn out to have been known to the narrator at the time of the scene were collected, and it was examined whether the sentences in between state only reactions.
- **Dependencies:** WW-C-1824.v2 (the broader form). WW-C-2110 (chapter 6). WW-X-2117 (name tier of the narrator of chapter 6, medium), WW-X-2121 (the teacher, confirmed). To call the instance of chapter 6 “イレイナ's” requires WW-X-2117.
- **Route:** [V07 reading](readings/WW_MAIN_V07_READING.md) E 6.
- **Current authority:** The version frozen at the end of the volume in WW-TX-0007 (v1, 2026-12-23).

### WW-C-2118.v1 — The circle marks of the serial

- **Proposition:** In chapters 7 to 10 every segment after a black circle is アルテ in the first person, and every segment after a white circle is イレイナ in the first person.
- **Scope class and boundary:** FORM. Chapters 7 to 10 of V07 only. It does not extend to the other chapters of the same volume.
- **Units drawn on:** WW-U-2107 to 2110. For comparison 2102 to 2106.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V07 (s042).
- **Warrant class:** OBSERVATION.
- **Confidence and reason:** Very high. In all twenty-four lines that hold only a mark (fourteen black, ten white) the first person and the forms of address directly after it agree.
- **Support:** Instances of black circles 〔V07 s027.b0114〕〔V07 s030.b0055–0057〕〔V07 s035.b0027–0029〕〔V07 s036.b0031–0034〕, instances of white circles 〔V07 s030.b0120–0125〕〔V07 s033.b0111–0113〕. White is attached also to イレイナ seven years earlier 〔V07 s035.b0082–0084〕.
- **Counterevidence:** In chapter 3 of the same volume a black circle goes back in time 〔V07 s015.b0086〕, and in chapter 6 the recollection of the “I” comes after a black circle 〔V07 s025.b0350–0352〕. The kana form of the first person breaks down four times in アルテ's segments (F 4).
- **Strongest rival:** The marks are attached not to the narrator but to the plot. White shows the main line, black a line apart from it. This is weak because chapter 7, which has only black circles, has no original line to be apart from; but since there is no mark at the head of a chapter, it cannot be ruled out entirely.
- **Discriminator:** That in a serial of a later volume the first person after a black circle is the same person as after the white circles of the same story.
- **Selection rule:** The lines that hold only a mark were picked out component by component, and the first person and the way the addressee is called in the segment directly after were examined.
- **Dependencies:** WW-SUB-416, WW-SUB-418, WW-X-2121.
- **Route:** [V07 reading](readings/WW_MAIN_V07_READING.md) G 2.
- **Current authority:** The version frozen at the end of the volume in WW-TX-0007 (v1, 2026-12-23).

### WW-C-2119.v1 — What is done in the past in the serial happens, as far as can be checked, as it was already known

- **Proposition:** In chapters 7 to 10, what is done by going to the past with the watch happens in the form in which it was already known, as far as it can be checked whether it was known before anyone went. This does not mean that a rule is stated by which the past cannot be changed.
- **Scope class and boundary:** CROSS_UNIT. Chapters 7 to 10 of V07 only, and only the past visited with the reversal watch. It does not extend to the time magic of V03 chapter 11.
- **Units drawn on:** WW-U-2107 to 2110.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V07 (s042).
- **Warrant class:** INFERENCE (a form common to three sets of loops).
- **Confidence and reason:** High. For the disappearance of the books, for the attack and the rescue of the eight-year-old, and for the watch that fell, the result is known as a fact of the present before anyone goes. The sale of the sand remains an instance that agrees with the past as it is taught, and is not counted as support. The reading that the past was rewritten and memory changed with it cannot be ruled out entirely, because the result is the same.
- **Support:** That the two books had disappeared is written from before アルテ finds the watch 〔V07 s027.b0088〕〔V07 s029.b0137–0149〕. That the dunes had disappeared is told before the identity of the seller 〔V07 s029.b0232–0237〕, but it is not written that this was known before the sale. The attack of seven years earlier is told as something of seven years ago before the two carry the golem there 〔V07 s027.b0004–0022〕〔V07 s029.b0195–0201〕〔V07 s035.b0039–0042〕. The same holds for the fact that the person who saved her was リナリア (Rinaria) 〔V07 s035.b0246–0250〕 and for the watch that hits the forehead 〔V07 s027.b0129–0132〕〔V07 s036.b0087–0089〕. リナリア says that she showed the past and does not say that she changed it 〔V07 s033.b0139–0142〕.
- **Counterevidence:** No sentence is found that says the past cannot be changed. The teacher says that the future is good because it is unknown, and tells them to say nothing 〔V07 s035.b0023–0025〕. This can also be taken as a caution that would be unnecessary if there were no danger of change.
- **Strongest rival:** The past was rewritten once and memory changed with it. Or: in a world that could change, things happened not to change.
- **Discriminator:** That later text shows, for a past visited with the reversal watch, a person who remembers the present from before the change, or a trace of a change.
- **Selection rule:** All occasions of going to the past in the four chapters were picked out, and it was examined whether the result was known on the side of the present before the going. The sale of the sand is not counted, because it is not written that it was known. The short daily returns are not counted, because their result does not appear in the present.
- **Dependencies:** WW-LW-2120, WW-X-2127, WW-X-2128, WW-X-2129, WW-T-2110.
- **Route:** [V07 reading](readings/WW_MAIN_V07_READING.md) E 2.
- **Current authority:** The version frozen at the end of the volume in WW-TX-0007 (v1, 2026-12-23).

### WW-C-9002.v3 — Reliability of the narration of named narrators

- **Proposition:** Throughout the seven volumes the narration of narrators who have a name can mostly be believed as to the occurrence of outwardly visible acts and speech (who did what where, and said what). A clear report written with knowledge, from the time of the scene, that it was false is found twice. In V04 chapter 7 what the thing handed over was is false (gold coins are said, and they were copper coins); in V06 chapter 3 a change that did not happen, the potion taking effect, is presented as having happened. Apart from this, a mistaken belief that the narrator held on the spot, and that later turned out to be wrong, is sometimes written without notice (V07 chapter 2). Sentences about another person's knowledge and about the cause of an event are of this kind. Therefore reports of what a thing is, of the effect of an act, of a person's state and knowledge, and of causes cannot be believed to the same degree as reports of acts and speech. Sentences about the narrator's own knowledge can sometimes not be distinguished from withholding (WW-C-1824.v2).
- **Scope class and boundary:** FORM. From V01 to the end of V07. It is not extended to units without a name. The same form in segments told by another person (フラン in V07 chapter 4, アルテ in V07 chapter 7) is set beside it for comparison only and is not counted.
- **Units drawn on:** WW-U-0312, 0603 (a chapter without a name), 0906, 1202, 1207, 1210, 1502, 1503, 1508, 1509, 1803, 1805, 1808, 2102, 2103, 2108, 2109, 2110. For comparison 2104, 2107.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V07 (s042).
- **Warrant class:** OBSERVATION (the discrepancies), INFERENCE (their extent, and the distinction of writing with knowledge).
- **Confidence and reason:** Medium, the same as the former version. V07 was the first text on which the discriminator of the former version was tested. No instance was found in which an act or a speech turns out not to have occurred. The confidence is not raised on the test of one volume. For the closest instance (the meal in chapter 3) three ways of taking it remain.
- **Support:** V04: 〔V04 s021.b0341〕〔V04 s021.b0429–0430〕. V06: 〔V06 s017.b0190〕〔V06 s017.b0194〕〔V06 s017.b0200–0202〕〔V06 s017.b0215〕 and 〔V06 s017.b0313〕. V07, instances of a mistaken belief written without notice: 〔V07 s014.b0339〕 and 〔V07 s014.b0496–0505〕. For comparison, in フラン's segment, 〔V07 s020.b0141〕 and 〔V07 s020.b0170〕. On the side of the test: for the rescue of the eight-year-old アルテ, the narratives from the two times convey the same movements and words 〔V07 s035.b0246–0250〕〔V07 s035.b0307–0322〕.
- **Counterevidence:** The sentence that says she was treated to supper 〔V07 s017.b0001〕 and, in the middle of the meal, the plate not touched even once up to then 〔V07 s017.b0171〕. The meal ends after that 〔V07 s017.b0173〕. There are three ways to take it: she ate later; it says in summary that she was invited; it pretends that she ate. With the first two there is no discrepancy, so it is not counted as a counterinstance. With the third it would be the first instance in which a report of an act breaks down. In Japanese the verb of the first sentence can report the eating or the hospitality; “was treated to” loosens the discrepancy slightly. The instances named in the former version also remain (the sound of the fingers and the love letter in V05, the “all” in V04, the sentence on status in V06 chapter 8). A falsehood about something the narrator did not see cannot be known.
- **Strongest rival:** The narrator is unreliable from the start, and the text shows only the part that has come to light. For the instance of the mistaken belief in V07 there is also the reading that, if she knew at the time of telling, it is the same as a false report.
- **Discriminator:** The condition of the former version is taken over as it stands: that later text shows that an outwardly visible act or speech, which a narrator who has a name stated in the narration to have occurred, had not occurred. It was not fulfilled in V07. It will be tested again in V08.
- **Selection rule:** Up to V06 as in the former version. For V07, reports in the narration of the ten segments of narrators who have a name that are restated by, or conflict with, a later segment were collected from the chapter readings and the six contributions, and opened in the source. A table of true and false sentence by sentence was not made.
- **Dependencies:** WW-C-0394, WW-C-0646.v2, WW-C-1528, WW-C-1539, WW-C-1807, WW-C-1813, WW-C-1820, WW-C-2103, WW-C-2105. WW-X-2105, WW-X-2107, WW-X-2121, which connect the narrators of V07.
- **Route:** [V07 reading](readings/WW_MAIN_V07_READING.md) E 6. The former version is in the [V06 reading](readings/WW_MAIN_V06_READING.md), E 6 and I.
- **Current authority:** The version of WW-TX-0007 (v3, 2026-12-23). The former version is WW-C-9002.v2, which stands in Japanese. The revision is WW-R-2106.

### WW-C-1824.v2 — Disclosing afterwards what one already knew

- **Proposition:** In chapters 3, 5 and 8 of V06, and in chapters 3 and 6 and chapters 8 to 10 of V07, the narrator, who is イレイナ or a travelling witch not named as such, discloses to the reader only afterwards something important that she already knew at that point of the plot. フラン's segment in chapter 4 has the same form. The way of disclosing and the weight of what was withheld differ from chapter to chapter.
- **Scope class and boundary:** CROSS_UNIT, FORM (a property of the narration). To the end of V06 and V07. As to the narrator's personality it is left at a hypothesis.
- **Units drawn on:** WW-U-1803, 1805, 1808, and as a slight instance 1801. WW-U-2103, 2106, 2108, 2109, 2110. As the instance of フラン 2104.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V07 (s042).
- **Warrant class:** OBSERVATION (the gap between the time of knowing and the time of disclosing), INFERENCE (bringing them together as one form).
- **Confidence and reason:** High as a property of the narration. The gap can be verified in every chapter from the order of the text and the narrator's own words. Low as personality.
- **Support:** V06 as in the former version. In V07 the place where the conversation with ルイス (Ruisu) took place is passed over in silence 〔V07 s015.b0148–0149〕 and told later 〔V07 s017.b0238–0271〕. The request is told later 〔V07 s025.b0380–0385〕. The reason for coming to the academy is told at the end 〔V07 s036.b0098–0104〕. フラン writes that the statue had no head and arms from the start after telling how they were made anew 〔V07 s020.b0141〕〔V07 s020.b0170〕.
- **Counterevidence:** In chapters 2 and 7 of V07 this form is not found. Chapter 5 is near it but does not withhold something known 〔V07 s021.b0190–0193〕. The Witch of Ash in chapter 4 only utters what she knows of the origin of the statue and to the end does not disclose where she learnt it 〔V07 s020.b0087–0088〕.
- **Strongest rival:** An explanation at the end is the ordinary construction of a short story and does not deserve to be counted as a property of the narrator.
- **Discriminator:** To the condition of the former version (that the narrator herself names what was withheld as withheld from the reader), 〔V07 s036.b0016〕 and 〔V07 s036.b0097–0098〕 in chapter 10 come near. The first sentence says that her words to the two ring false; it does not name a withholding from the reader. The second only discloses, with “as a matter of fact”. The condition is not fulfilled. It is left as it stands.
- **Selection rule:** For the two volumes, the differences between the order of telling and the order of events were compared by the WW-T rows, and only what the narrator is later known to have known at the time was counted.
- **Dependencies:** WW-C-1807, WW-C-1813, WW-C-1820, WW-C-2105, WW-C-2110, WW-C-2117. To write the narrator as WW-SUB-001 requires WW-X-1807, WW-X-1818, WW-X-2107, WW-X-2121 (confirmed), WW-X-1812 (possible), WW-X-2117 (possible, medium).
- **Route:** [V07 reading](readings/WW_MAIN_V07_READING.md) E 6. The former version is in the [V06 reading](readings/WW_MAIN_V06_READING.md), E 6 and I.
- **Current authority:** The version of WW-TX-0007 (v2, 2026-12-23). The former version is WW-C-1824.v1, which stands in Japanese. The revision is WW-R-2107.

### WW-C-1825.v2 — The form that makes one's own kindness small

- **Proposition:** The narrator who has a name tends to report her own kindness as small. There are several forms, and they cannot be bound together into one habit. Four are found: she does not say it of her own accord; she first gives a reason lighter than the act; she adds another reason later; she says it only where it does not reach the person. It can often be read that the small reason is also one of the real reasons. Harm done to others too is sometimes spoken of as small.
- **Scope class and boundary:** SUBJECT. The narrator at the name tier. V06 and V07.
- **Units drawn on:** WW-U-1801, 1806, 1808. WW-U-2102, 2103, 2109, 2110, and on condition 2106.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V07 (s042). Of the earlier volumes only WW-C-0402 is cited.
- **Warrant class:** INFERENCE (comparison of act and report).
- **Confidence and reason:** Medium, the same as the former version. The instances have increased, but for every one of them the reading remains that the light reason is simply true.
- **Support:** V06 as in the former version. In V07 she gives the dirt on her robe as the reason for taking the task on 〔V07 s014.b0215–0217〕, impatience as the reason for helping 〔V07 s017.b0279〕, one gold coin as the sign of being dazzled 〔V07 s017.b0309–0311〕, and adds a grudge over food to her reason for fighting 〔V07 s035.b0179–0180〕. The form of saying it where it does not reach is the wish for the two sleepers 〔V07 s038.b0002–0003〕 and, on condition, the thought she keeps to herself 〔V07 s025.b0466–0472〕.
- **Counterevidence:** There are places where the reason is stated plainly: why she does not listen to the wish 〔V07 s017.b0275〕, a teacher's duty 〔V07 s030.b0138〕, the duty for the sake of herself seven years earlier 〔V07 s036.b0103〕. Her praise of シャロン (Sharon) too is said face to face 〔V07 s014.b0512〕.
- **Strongest rival:** It is an art of narration for giving the story its closing twist and does not measure personality by comparison with acts.
- **Discriminator:** The condition of the former version is taken over as it stands: an instance in which the narrator tells the reason for helping too warmly and the act does not come up to it. In V07 too there is none as far as found.
- **Selection rule:** For the two volumes, scenes in which the narrator did something for another's benefit were picked out of the WW-OP rows, and it was examined whether and how she reports it.
- **Dependencies:** WW-C-1803, WW-C-1816, WW-C-0402, WW-V-2112, WW-V-2126, WW-V-2148. WW-X-1814, WW-X-1818, WW-X-2107, WW-X-2121 (confirmed), WW-X-1801, WW-X-2105 (possible), WW-X-2117 (possible, medium), which connect the narrators.
- **Route:** [V07 reading](readings/WW_MAIN_V07_READING.md) F 1. The former version is in the [V06 reading](readings/WW_MAIN_V06_READING.md), F 1 and I.
- **Current authority:** The version of WW-TX-0007 (v2, 2026-12-23). The former version is WW-C-1825.v1, which stands in Japanese. The revision is WW-R-2108.

## Annex claim index

Claims resting on one unit, WW-C-0301.v1 to WW-C-0388.v1. Five of that range (0346, 0378, 0380, 0387, 0388) are not listed here, because they stand in full in the section above. The label names the topic, not the conclusion; the proposition, its confidence and its rival are in the annex.

| Claim | Unit | Label | Annex |
|---|---|---|---|
| WW-C-0301.v1 | WW-U-0301 | 位階と携行物（ブローチ） | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0302.v1 | WW-U-0301 | ブローチの件でのサヤの隠し方 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0303.v1 | WW-U-0301 | イレイナの疑いの始まりと名づけ | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0304.v1 | WW-U-0301 | 対決の場面を解いたもの（教説と帽子） | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0305.v1 | WW-U-0301 | 語り手が伏せて後で明かす事実 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0306.v1 | WW-U-0301 | 括弧のない告発の一節の境界 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0307.v1 | WW-U-0302 | 花と善意の伝わり方 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0308.v1 | WW-U-0302 | 語り手の噓の及ぶ範囲 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0309.v1 | WW-U-0302 | 明かされる発話の種類と、書かれない動機 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0310.v1 | WW-U-0302 | 花の運び手としての語り手の位置 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0311.v1 | WW-U-0302 | 兄妹は動けないのか、動かないのか | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0312.v1 | WW-U-0303 | 変わらない事態と、動かない三者 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0313.v1 | WW-U-0303 | 巨漢の先送りの理由 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0314.v1 | WW-U-0303 | 題の〈捜す〉と、本文の〈救出〉 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0315.v1 | WW-U-0303 | 冗談と推測の取り消しの受け手 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0316.v1 | WW-U-0304 | 硬貨と値段の三つの説明、通用する偽物 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0317.v1 | WW-U-0304 | 陰謀の発覚の直接の原因 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0318.v1 | WW-U-0304 | 噓の相手と、読み手への断り | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0319.v1 | WW-U-0304 | 陰謀の全容を組み立てる三つの層 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0320.v1 | WW-U-0304 | 結びの格言の二つの聞き手 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0321.v1 | WW-U-0304 | 王の問題に手を出した動機 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0322.v1 | WW-U-0305 | 兄弟の故国の話の支え | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0323.v1 | WW-U-0305 | 授受の向きと、この章の騙し | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0324.v1 | WW-U-0305 | 金を稼ぐ噓についての語り手の自認 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0325.v1 | WW-U-0305 | 裁く資格のある者のいない懲悪 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0326.v1 | WW-U-0305 | 判定の理由の二つの説明 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0327.v1 | WW-U-0306 | 瓶が開く場面の、書かれない喜びと疑い | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0328.v1 | WW-U-0306 | この章が伏せる三つ | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0329.v1 | WW-U-0306 | 戻って確かめない選択 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0330.v1 | WW-U-0306 | 怒りの口実を消す形の介入 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0331.v1 | WW-U-0306 | 教訓にあたる文の位置 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0332.v1 | WW-U-0306 | エミルの好意と、書かれないニノの側 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0333.v1 | WW-U-0306 | 知らないでおくという構え | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0334.v1 | WW-U-0307 | 国の決まりの文面、目的、実際 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0335.v1 | WW-U-0307 | 王と王女の生まれと好みの交差 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0336.v1 | WW-U-0307 | 中立の申告の意味 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0337.v1 | WW-U-0307 | 口論の裏として見えたもの | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0338.v1 | WW-U-0307 | 裁定の辞退の三つの要素 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0339.v1 | WW-U-0307 | 結末の一言の読み | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0340.v1 | WW-U-0307 | 国王の言うことを誰も聞かないという総括 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0341.v1 | WW-U-0308 | 水に薬が入っていたという見立て | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0342.v1 | WW-U-0308 | 語り手が水を捨てた理由 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0343.v1 | WW-U-0308 | 杖に手が伸びた直接のきっかけ | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0344.v1 | WW-U-0308 | 結びの〈関係のない物語〉と実際の関与 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0345.v1 | WW-U-0308 | 見た目と中身の対応 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0347.v1 | WW-U-0308 | 昔話の結びと後日談の事実性 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0348.v1 | WW-U-0309 | 第九章の転回の二つの段 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0349.v1 | WW-U-0309 | 実力を認められることと、求めたもの | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0350.v1 | WW-U-0309 | 一か月と試験についてのフランの説明 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0351.v1 | WW-U-0309 | フランの教えの形と限定 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0352.v1 | WW-U-0309 | 耐えたことの診断と、その条件 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0353.v1 | WW-U-0309 | 結果の肯定と、方法への態度 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0354.v1 | WW-U-0309 | 冒頭の枠と、原因の帰し方 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0355.v1 | WW-U-0310 | 頼みへの拒絶と、最後の空白 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0356.v1 | WW-U-0310 | アベルの見破りの根拠 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0357.v1 | WW-U-0310 | ミナの不在についての三つの説明 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0358.v1 | WW-U-0310 | 承諾の理由と、小屋でのふるまい | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0359.v1 | WW-U-0310 | 来訪と、アベルの猶予の終わり | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0360.v1 | WW-U-0310 | 二人だけの問題という枠 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0361.v1 | WW-U-0310 | 相手のためと言われる欺き | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0362.v1 | WW-U-0311 | 冒頭の名乗りと、判定者の交替 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0363.v1 | WW-U-0311 | 内側へ入った直接の原因 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0364.v1 | WW-U-0311 | 下に見ることと、語り手の自認 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0365.v1 | WW-U-0311 | 双方の見下しという構図の出どころ | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0366.v1 | WW-U-0311 | 外側が得だという説明の条件 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0367.v1 | WW-U-0311 | 合わない者の行く末 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0368.v1 | WW-U-0311 | 取り替えられた基準と、残る形 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0369.v1 | WW-U-0312 | 動機を消した手紙の働き | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0370.v1 | WW-U-0312 | 滅亡の経緯の確かさの段 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0371.v1 | WW-U-0312 | 真相の前後で働きの変わる句と物 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0372.v1 | WW-U-0312 | 語り手の加勢と、労働の関わり | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0373.v1 | WW-U-0312 | 依頼を断った後の、告げない帰還 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0374.v1 | WW-U-0312 | 二人のミラロゼの断絶と連続 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K 文の限りは WW-R-9042。 |
| WW-C-0375.v1 | WW-U-0312 | 王の残虐と、王女の報復の並べ方 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K 文の限りは WW-R-9041。 |
| WW-C-0376.v1 | WW-U-0313 | 娘の願いと、母の用意 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0377.v1 | WW-U-0313 | この章で変わるもの（読者の知識） | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0379.v1 | WW-U-0313 | 三つ目の約束の扱われ方の違い | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0381.v1 | WW-U-0313 | 説明のつかない母の細部 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0382.v1 | WW-U-0314 | 通り過ぎる人と、別れたくない相手 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0383.v1 | WW-U-0314 | 旅の理由の言われ方 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0384.v1 | WW-U-0314 | 師の伏せ方と、かつての弟子 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0385.v1 | WW-U-0314 | 後から見せる順序 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0386.v1 | WW-U-0314 | この国の配慮の置き方 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0601.v1 | WW-U-0601 | プロローグで留まること | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0602.v1 | WW-U-0602 | 反対の言葉の訳され方と撤廃 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0603.v1 | WW-U-0602 | 客の回復の原因 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0604.v1 | WW-U-0603 | 戦いの停止と憎まれ役 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0605.v1 | WW-U-0603 | 冒頭の地の文と読み手 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0606.v1 | WW-U-0604 | 確かめずに決めた二つの誤り | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0607.v1 | WW-U-0604 | 護送の方角と再会 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0608.v1 | WW-U-0605 | 証言の記憶の欠け | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0609.v1 | WW-U-0606 | 流行の習慣と外の人 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0610.v1 | WW-U-0606 | 個性という解釈の帰属 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0611.v1 | WW-U-0607 | 最初の動きの見え方 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0612.v1 | WW-U-0607 | 転回の連なり | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0613.v1 | WW-U-0607 | エリーゼの選んだ案 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0614.v1 | WW-U-0608 | 息子の継いだもの | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0615.v1 | WW-U-0608 | 手紙の中身を知る者 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0616.v1 | WW-U-0609 | 言わないことの意味 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0617.v1 | WW-U-0609 | 噓の弁護の範囲 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0618.v1 | WW-U-0610 | 噓が作るもの | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0619.v1 | WW-U-0610 | 二つの企みの証拠の重さ | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0620.v1 | WW-U-0610 | 金貨百枚の行方 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0621.v1 | WW-U-0611 | 師弟の頼みと土産 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0622.v1 | WW-U-0611 | 語り手の沈黙の支え | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0623.v1 | WW-U-0612 | 反復と反転の骨格 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0624.v1 | WW-U-0612 | 制度への批判の出方 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0625.v1 | WW-U-0612 | 関与の意図と責任 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0626.v1 | WW-U-0613 | 戯作と結びの調子 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0627.v1 | WW-U-0613 | グールになった人々の範囲 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0629.v1 | WW-U-0614 | 故郷のための働きと喪失 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0630.v1 | WW-U-0614 | 因果の確かさの段 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0631.v1 | WW-U-0614 | どうすることもできないという判断 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0632.v1 | WW-U-0615 | 愛される力と探す一人 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0633.v1 | WW-U-0615 | 去り方と残る人 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0634.v1 | WW-U-0615 | 伏せられた掟と名 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0635.v1 | WW-U-0616 | エピローグの枠の閉じ方 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0637.v1 | WW-U-0616 | プロローグの問いの落ち着き先 | [V02 別冊](registers/WW_MAIN_V02_REGISTER_ANNEX.md) K |
| WW-C-0901.v1 | WW-U-0901 | 〈本当〉の指す先と助言のずれ | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K |
| WW-C-0902.v1 | WW-U-0902 | 語り手の総括とシャルロッテの証言 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K |
| WW-C-0903.v1 | WW-U-0903 | 改変記事の置き方 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K |
| WW-C-0904.v1 | WW-U-0904 | 偽装を暴いた来訪者と年中行事 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K |
| WW-C-0905.v1 | WW-U-0905 | 師弟の駆け引きと小瓶 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K |
| WW-C-0906.v1 | WW-U-0906 | 値段と価値、語り手の関わり | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K |
| WW-C-0907.v1 | WW-U-0907 | 二重の師弟と物の声 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K |
| WW-C-0908.v1 | WW-U-0908 | 二つの〈十年〉とベンチの生き物 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K |
| WW-C-0909.v1 | WW-U-0909 | 物と人の間の声 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K |
| WW-C-0910.v1 | WW-U-0910 | 名乗りと呼び名、売られるもの | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K |
| WW-C-0911.v1 | WW-U-0911 | 遡る救済の取り違え | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K。今の版は WW-C-0911.v2（この台帳の本文、WW-R-9073、2026-12-23） |
| WW-C-0912.v1 | WW-U-0912 | 外来者の文字と壁 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K |
| WW-C-0913.v1 | WW-U-0913 | 髪の取り違えと怒り | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K |
| WW-C-0914.v1 | WW-U-0914 | 本の成立の枠 | [V03 別冊](registers/WW_MAIN_V03_REGISTER_ANNEX.md) K |
| WW-C-1201.v1 | WW-U-1201 | 慰めの論理と忘れる当人 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1203.v1 | WW-U-1202 | 二日目の知識の差し控え | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1204.v1 | WW-U-1202 | ユーリィの〈毒〉 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K。文の限りは WW-R-9078 |
| WW-C-1205.v1 | WW-U-1203 | 修行の勧めと嫌いなもの | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1206.v1 | WW-U-1204 | 口頭の報告と遡りの語りの省略 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1207.v1 | WW-U-1204 | 伝説の読み替えと加害の口実 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1208.v1 | WW-U-1205 | 二つの落ちと評価の語 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1209.v1 | WW-U-1206 | 漁の許しと毒見の誓約 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K。今の版は WW-C-1209.v2（この台帳の本文、WW-R-9081、2026-12-23） |
| WW-C-1210.v1 | WW-U-1206 | 最初の衝突の原因の推測 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K。今の版は WW-C-1210.v2（この台帳の本文、WW-R-9081、2026-12-23） |
| WW-C-1211.v1 | WW-U-1207 | 書かない決意と日記の取り違え | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1212.v1 | WW-U-1207 | 身分の処罰と記録の証拠 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1213.v1 | WW-U-1208 | 狂言と剣の儀式 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1214.v1 | WW-U-1208 | 剣を抜いた証言と言い伝えの権威 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1215.v1 | WW-U-1208 | 日記の置き忘れと翌朝の誤読 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1216.v1 | WW-U-1209 | 疫病から凍結への連鎖 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1217.v1 | WW-U-1209 | 凍結と解凍の連鎖 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1220.v1 | WW-U-1210 | 帰郷から冤罪の解消への連鎖 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| 同（WW-C-1221.v1） | WW-U-1210 | 記憶の保持の願いと語りの存在条件 | [V04 別冊](registers/WW_MAIN_V04_REGISTER_ANNEX.md) K |
| WW-C-1501.v1 | WW-U-1501 | 日記が典拠か、視線を避ける小道具か | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1502.v1 | WW-U-1502 | 書面の決まりと帽子 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K。今の版は WW-C-1502.v2（この台帳の本文、WW-R-9087、2026-12-23） |
| WW-C-1503.v1 | WW-U-1502 | 括弧の切り替えと筋の転換点 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1504.v1 | WW-U-1503 | アイリスと大怪盗を名で結ばない書き方 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1505.v1 | WW-U-1503 | 結果を先に置く並べ替えの区切り | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1507.v1 | WW-U-1503 | 王女の依頼の言い換え | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1508.v1 | WW-U-1504 | 第四章の語り手と、枠の及ばないこと | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1509.v1 | WW-U-1504 | 鏡の主題の重なり | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1510.v1 | WW-U-1504 | 弟子二人が言い換えた規則 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1511.v1 | WW-U-1505 | 称賛の文句の使い回し | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1512.v1 | WW-U-1506 | 区切りの記号と語り手の名札 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1513.v1 | WW-U-1506 | 交互の語りと読者の優位 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1514.v1 | WW-U-1506 | 第六章の本体と枠の外 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1515.v1 | WW-U-1506 | 警句と噂を売る側の自己暴露 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1516.v1 | WW-U-1506 | 存在しない花の三つの目的 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1517.v1 | WW-U-1507 | 他人の不幸の甘さ | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1518.v1 | WW-U-1507 | 花についての語り手の総括 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1519.v1 | WW-U-1507 | 看板と札の読みのずれ | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1520.v1 | WW-U-1508 | 章頭の昔話の再掲 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1521.v1 | WW-U-1508 | 領主の言と感謝の後出し | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1522.v1 | WW-U-1508 | 語り手の自己規定と読者への虚偽 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1524.v1 | WW-U-1508 | 予言の光景と意味 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K。今の版は WW-C-1524.v2（この台帳の本文、WW-R-9084、2026-12-23） |
| WW-C-1525.v1 | WW-U-1508 | 慰めないという規定と励ます行為 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1526.v1 | WW-U-1509 | 名乗りの型とサヤ | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1527.v1 | WW-U-1509 | 一人称と記号は意識に従う | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1529.v1 | WW-U-1509 | 用心の私服と標的になること | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1531.v1 | WW-U-1509 | 素直になれない関係の並び | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1534.v1 | WW-U-1509 | 語り手の不言明という態度 | [V05 別冊](registers/WW_MAIN_V05_REGISTER_ANNEX.md) K |
| WW-C-1801.v1 | WW-U-1801 | 第一章の主な読み：知覚と結論 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1802.v1 | WW-U-1801 | 疑いの解け方 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1803.v1 | WW-U-1801 | 辞退の二つの訳 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1804.v1 | WW-U-1802 | 第二章の主な読み：脅しと心配 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1805.v1 | WW-U-1802 | 二つに一つの選択 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1806.v1 | WW-U-1803 | 第三章の主な読み：導く側と導かれる側 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1807.v1 | WW-U-1803 | ローリーの状態についての地の文の報告 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1808.v1 | WW-U-1803 | 試しが何を試すか | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1809.v1 | WW-U-1804 | 第四章の主な読み：弱った時の声 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1810.v1 | WW-U-1804 | 頼ることと熱 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1811.v1 | WW-U-1805 | 第五章の主な読み：守る行いの届き方 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1812.v1 | WW-U-1805 | 墓の人の同定 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1813.v1 | WW-U-1805 | 近道という訳と地の文 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1814.v1 | WW-U-1805 | 沈黙の訳 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1815.v1 | WW-U-1806 | 第六章の主な読み：同じ手口の二人 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1816.v1 | WW-U-1806 | 語り手の、自分の親切の言い方 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1817.v1 | WW-U-1807 | 第七章の主な読み：知るための装い | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1818.v1 | WW-U-1807 | 女性についての評の持ち主 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1819.v1 | WW-U-1808 | 第八章の主な読み：人の幸不幸を決めること | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1820.v1 | WW-U-1808 | 第八章の語り手の隠し方 | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1821.v1 | WW-U-1808 | ヴィヴィアンを動かしたもの | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-1822.v1 | WW-U-1808 | 個人の答えと仕組みの問い | [V06 別冊](registers/WW_MAIN_V06_REGISTER_ANNEX.md) K |
| WW-C-2102.v1 | WW-U-2102 | シャロン's title and skill | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2103.v1 | WW-U-2102 | The report about シャロン's knowledge | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2104.v1 | WW-U-2103 | The cures of the two, and how they overlap | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2105.v1 | WW-U-2103 | The omission of a weighty conversation | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2106.v1 | WW-U-2104 | What the attachment to the statue is directed at | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2107.v1 | WW-U-2104 | The master's face and イレイナ's face | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2108.v1 | WW-U-2105 | Two readings of the conversations in the village | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2109.v1 | WW-U-2105 | What 〈羊〉 (sheep) refers to | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2110.v1 | WW-U-2106 | The request the narrator withheld | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2111.v1 | WW-U-2106 | The memories of the two, and how they are forgotten | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2112.v1 | WW-U-2107 | Anticipation of the result in chapter 7 | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2113.v1 | WW-U-2108 | Two uses of the past | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2114.v1 | WW-U-2109 | The reading of the admiration and the friendship | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2115.v1 | WW-U-2109 | The correspondence of two voices | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |
| WW-C-2116.v1 | WW-U-2110 | The act of throwing the watch away, and the beginning | [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md) K |

V02 annex claims WW-C-0601.v1 to WW-C-0637.v1: WW-C-0628 and WW-C-0636 are not listed here because they stand in full in the section above.

V03 annex claims WW-C-0901.v1 to WW-C-0914.v1 each rest on one unit; none of them is repeated in full above. The claims of V03 that rest on more than one unit are WW-C-0915.v1 to 0922.v1 in the section above.

V04 annex claims WW-C-1201.v1 to WW-C-1221.v1: WW-C-1202, 1218 and 1219 rest on more than one unit and stand only in the section above. WW-C-1221.v1 stands in the annex for its local part (chapter 10) and in the section above for its extension to chapters 7 to 9. The claims of V04 that rest on more than one unit are WW-C-1202, 1218, 1219, 1221 and 1222 to 1227 in the section above.

V05 annex claims: 28 of the 39 claims of V05 rest on one unit or on the form of one unit and stand in the annex; none of them is repeated in full above. The eleven claims that rest on more than one unit are WW-C-1506, 1523, 1528, 1530, 1532, 1533 and 1535 to 1539 in the section above. Their fields for the strongest rival, the discriminator and the selection rule were written out from the reading when the rows were copied here; the reviewer checked these three fields in the second closure check. The corrections made after it (WW-C-1506, 1528, 1530 and 1538) have not been checked again.

V06 annex claims: WW-C-1801.v1 to WW-C-1822.v1 rest on one unit and stand in the annex; none of them is repeated in full above. WW-C-1823 to 1827 rest on more than one unit and stand in the section above. The labels were written for this index at the closeout.

V07 annex claims: WW-C-2102.v1 to WW-C-2116.v1 rest on one unit and stand in the annex; none of them is repeated in full above. WW-C-2101 and WW-C-2117 to 2119 rest on more than one unit and stand in the section above. The labels were written for this index and do not state the reading.

## Forecasts (WW-F)

Copied unchanged from section J 5 of [V01 精読](readings/WW_MAIN_V01_READING.md). They were frozen before any later volume was opened, and they are not genuinely held out (method section 11): the principal and the specialists declared that they may have met outside information about the work. A later transaction records an outcome in its own history and in the `Result` cell; it never changes the question, the rival or the confidence.

*Added 2026-12-23 (WW-CP-01, WW-R-9032).* WW-F-0301〜0320：外れる条件と境がなく、判定できない形である。遡って条件を付けない。経過だけを残し、予測の力に数えない。

| ID | Question or prediction | Rival | Boundary known to the author | Frozen at | Exposure note | Result |
|---|---|---|---|---|---|---|
| WW-F-0301 | 後の巻も、一つの章に一つの土地の短い話を主とし、同じ語り手の一人称で語られる（確信の程度は高）。 | 長い一続きの筋に移る。語り手が替わる章が現れる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持（例外を添える）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：一部支持（名の段では支持、旅路の段は第十四章により未決）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：一部支持（対抗の一部も当たる）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：一部支持（対抗の一部も当たる）。本文が示すこと：一章一土地が主。第二章と第三章は同じ土地。語り手が替わる章が複数ある。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：一章に一つの土地と一人称が主で、語り手の替わる章が混じる。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: One place and one first person to a chapter continue in six chapters; the remaining four chapters become one continuous story. Besides イレイナ and the “I” without a name there are three narrators. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0302 | 重い結末の話と、笑いの話が、引き続き混ぜて置かれる（高）。判定は、章の結末が閉じているか、調子がどう変わるかを、章ごとに記して行う。 | どちらか一方に傾く。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：第七章が重く、第五章と第九章が笑い、第八章は両方をもつ。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：重い話（第五章）と軽い話（第二、六、七章）が混じる。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: Weighty stories (chapters 3 and 5) and light ones (chapters 2 and 4) are mixed. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0303 | 自分を三人称で描く名乗りの型は、散らばって続き、章ごとに違う働きを与えられる（中から高）。 | 第一章と巻末で枠を作ったので、それを区切りとして消える。または、巻の初めと終わりだけに移る。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持（対抗の一部も当たる）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持（働きが章ごとに違う）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：G 節の表。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：名乗りの型が五回。芝居の中で使う例がある。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The self-introduction formula stands in five places. フラン uses it too, and in chapter 9 it is cut off in the middle (E 3). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0304 | 章の並びは、引き続き出来事の順とは限らず、旅立ちの前か修行の頃に戻る章がまた現れる（中）。 | 以後は時間の順に進む。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：一部支持（前半）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持（前半と後半）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：前半は支持。後半は当たらない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：前半は支持。後半は形を変えて近い。本文が示すこと：第四章がフランの修行の頃に戻る。語り手の修行ではない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：修行の頃へ戻る章も、章をまたぐ続きの話もない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The days as a disciple of a person who gives the name フラン are told in the last segment of chapter 4 〔V07 s020.b0102–0108〕 (to say that this is the フラン of the earlier volumes requires the possible edge WW-X-2112, very high). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0305 | 〈旅の途中〉のような続きものが、別の人物で、また置かれる（中から低）。 | この形は第一巻で閉じている。または、同じ三人が戻る。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：この巻に支えなし（外れとはまだ言えない）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持の候補（形の違いを添える）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持（〈旅の途中〉と形が違い、章が続く）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持（形は〈旅の途中〉と違う）。本文が示すこと：第六章で姉妹の線が姉妹の声で続く。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：修行の頃へ戻る章も、章をまたぐ続きの話もない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The serial is set up with two new students and a teacher. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0306 | サヤが場面に現れ、イレイナと会う（中から高）。渡した帽子〔V01 s009.b0499–0504〕が、その時に言及される（中から低）。 | 約束〔V01 s011.b0030–0033〕は開いたまま保たれる。または、約束によらない偶然の再会になる。第十四章の師との再会が、その前例である。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | WW-TX-0002（V02 の終わりまで）：支持（凍結時に〔外部知識の混入の疑い〕。予想の力の証拠に数えない）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：第二巻の判定を保つ（凍結時に〔外部知識の混入の疑い〕）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：前半は既刊の判定を保つ。後半は起きていない（凍結時に〔外部知識の混入の疑い〕）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：前半は支持。後半は起きていない。本文が示すこと：会う。渡した帽子は言われない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: サヤ appears in a scene but misses イレイナ and does not meet her (dependent on WW-X-2111). The pointed hat is mentioned only as part of the figure of an acquaintance 〔V07 s020.b0025〕; it is not written that it is the hat that was given. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0307 | フランが再び現れるか、その過去が語られる（中）。師は、次に会う時も、訪ねて来る側になる（低）。 | 師弟の線は第十四章で閉じ、以後は名が出るだけになる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | WW-TX-0002（V02 の終わりまで）：一部支持（凍結時に〔外部知識の混入の疑い〕）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：前半は支持、後半は判定できない（凍結時に〔外部知識の混入の疑い〕）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない（名指しのない言及だけ）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：前半は支持。後半は当たらない。本文が示すこと：第四章の過去と、第九章の再会。訪ねて来たのではなく、別の用で居合わせる。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: An affair of フラン's past is told (dependent on the possible edge WW-X-2112, very high). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0308 | 母の過去か、ニケの本の作者の本名が言われる（中）。言われるなら、二つは結びつく（中）。 | 手がかりだけが増え、言われない。または、作者は別の人である。反証になるのは、ニケが母とは別の人として場面に現れることである。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | WW-TX-0002（V02 の終わりまで）：起きていない。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：起きていない。対抗〈手がかりだけが増え、言われない〉に沿う。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。0310 には結ばれない手がかりが一つ増えた。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：起きていない（手がかりは増えた）〔外部知識の混入の疑い〕。本文が示すこと：言われない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：母の過去も、作者の本名も言われない。〈ニケの冒険譚〉が、イレイナの持ち歩く本として出るだけである〔V06 s022.b0008〕。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: Neither the mother nor the author of the books is named. Only the material on the master's face increases [suspected outside knowledge]. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0309 | 師の会いたい人〔V01 s021.b0012〕は、イレイナの母だった（低から中）。 | この巻に出ていない人である。または、明かされない。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | WW-TX-0002（V02 の終わりまで）：起きていない。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：起きていない。関係の材料は増えた。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。0310 には結ばれない手がかりが一つ増えた。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：起きていない。本文が示すこと：言われない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: Neither the mother nor the author of the books is named. Only the material on the master's face increases [suspected outside knowledge]. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0310 | 第十一章の、昔の旅の魔女〔V01 s025.b0257–0262〕は、母またはニケと結ばれる（低から中）。 | 瓜二つの他人のまま、二度と触れられない。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | WW-TX-0002（V02 の終わりまで）：起きていない。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：起きていない。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。0310 には結ばれない手がかりが一つ増えた。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：起きていない。本文が示すこと：言われない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: In chapter 4 a travelling witch of former times whose face could be mistaken for イレイナ's appears once more 〔V07 s018.b0047–0048〕〔V07 s020.b0153〕. Whether she is the same person as the travelling witch of V01 chapter 11 〔V01 s025.b0257–0262〕 is not written. She is connected neither with the mother nor with ニケ [suspected outside knowledge]. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0311 | 帰郷は、近い巻では描かれない（中から高）。根拠は、まだ先になりそうだという本人の言葉〔V01 s029.b0391–0392〕と、巻末の向き〔V01 s031.b0337–0339〕である。 | 早い時期に、一時の帰郷が描かれる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持（この巻まで）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持（この巻まで）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持（この巻まで）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持（この巻まで）。本文が示すこと：描かれない。フランが頼み、語り手はいずれと答える。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：帰郷も、母との約束も出ない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: There is no homecoming. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0312 | 第一巻の、順の決まらない章（第二、四、六、十、十一、十二章）は、後の巻でも位置が決まらない（中）。 | 後の巻が、どれかの土地か人に触れ、年数の付いた点に結びつける。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：触れる章がない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. No material that touches it has been found. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0313 | 旅立ちから第一章までの約二年のことが、回想の章として語られる（低から中）。 | 空いたままにされる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：起きていない。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：起きていない。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：起きていない。本文が示すこと：語られない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. No material that touches it has been found. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0314 | 一章だけの土地の人々（ニノ、アベル、ミナ、ミラロゼ、二つに分かれた国の人々）は、再び現れない（中）。J 4 のとおり、再登場や名を低く見積もる予想は、この巻の前半で三度外れ、後半では外れなかった。 | その中の誰か、または噂が、後の章に現れる。旅に出ることを口にしたミラロゼ〔V01 s026.b0410〕が、最も余地を残している。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持（この巻まで）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持（対抗の〈噂が現れる〉も一部当たる）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持（この巻まで）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持（この巻まで）。第一読の保留を改めた。本文が示すこと：名の挙がった人々は現れない。第九章のミナは、第一巻第十章のミナではなく、第一巻第一章で舞台に出なかった妹である（第 28 行）。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. No material that touches it has been found. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0315 | 手を貸すかどうかの分かれ方は、引き続き一つの方針に収まらない（高）。自分の危険を引き受けて動く章が、また現れる（中）。 | 第十二章は一度きりで、以後は、関わらない側に寄っていく。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持（WW-C-0643）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：分かれ方は一つに収まらない（F 節）。第九章で頭領の所へ乗り込む。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：手を貸す方針は一つにまとまらない（WW-C-1826）。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The policy of lending a hand does not come together into one (addition to WW-C-1826). An instance of acting at her own risk is in chapter 9 〔V07 s035.b0117–0119〕. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0316 | 母との三つの約束〔V01 s027.b0084–0098〕が、言葉として引かれるか、試される（中から低）。 | 約束は第十三章の中だけのもので、以後は語られない。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：起きていない。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：起きていない。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：起きていない。本文が示すこと：引かれない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：帰郷も、母との約束も出ない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. No material that touches it has been found. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0317 | 別れが辛いから留まらない、という第十四章の考え〔V01 s031.b0055–0057〕〔V01 s031.b0291–0299〕が、後の章の別れでも言葉になる（中）。 | 師が相手だった時に限られ、ほかの別れでは言われない。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：この巻では言葉にならない（近い情動はある）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：第九章で、長く一緒にいると別れが辛くなると語り手が言う〔V05 s029.b0416–0417〕。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. No material that touches it has been found. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0318 | 魔法の統括協会〔V01 s011.b0015〕が、名だけでなく、人か出来事として現れる（中）。病や死に対する魔法の限界が、はっきり述べられる（低から中）。 | 一度だけの名のまま残る。第十章の沈黙が、限界の唯一の示唆のまま残る。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：一部支持（前半）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：前半は支持、後半は起きていない。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：前半は起きていない。後半は限界の例が一つ（はっきり述べられるとまでは言えない）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：前半は支持。後半は起きていない。本文が示すこと：協会は第四章と第九章に人として現れる。病への限界は述べられない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：協会は仕事を頼む側として現れ、魔法で病を治せない限りが言われる。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The Association is mentioned once only, as the place that passes on the request to restore the statue 〔V07 s018.b0006〕. The healing magic of chapter 3 cures the eyes and in exchange takes away the power of magic 〔V07 s017.b0221–0224〕. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0319 | いつ、誰に向けて語っているのかは、明かされない（中）。 | 本か、手紙か、人に聞かせる話であることが示される。ニケの本と巻の形の近さ〔V01 s027.b0009〕が、その余地を残す。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持（対抗の一部も当たる）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持（対抗に近い材料が増えた。WW-C-1225）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。対抗の一部（人に聞かせる話）が第一章と第八章で当たる。本文が示すこと：第一章に作中の聞き手がいる。各章の文章の宛先は示されない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：語る時と相手は明かされない。自分の偽りを省みる文はない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The time of telling and the addressee are not disclosed. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0320 | 自分の偽りや、人の容貌への評価を、語り手が後から大きく省みることはない（中）。 | それを問う相手か場面が置かれる。第八章の、見た目で態度を変えたという自覚〔V01 s018.b0100〕が、その芽になる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持（第十三章を注意すべき近い例とする）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：一部支持。本文が示すこと：占いと噓は省みない。容貌の自賛はやめたと言う〔V05 s012.b0065〕が、すぐ崩れる。第九章で、魔法使いが嫌われる理由に自分の行いを数える。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：語る時と相手は明かされない。自分の偽りを省みる文はない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The teacher names in the narration that her own words ring false 〔V07 s036.b0016〕, but does not say that she regrets a falsehood. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0601 | サヤが再び場面に現れ、第八章のネックレスか小指の約束が言及される（中）〔外部知識の混入の疑い〕　外れる条件：第五巻の終わりまでに、サヤが場面に現れないか、現れてもネックレスと小指の約束のどちらにも触れられない | 約束は待つ言葉のまま開いておかれ、ネックレスは二度と言われない（S_RECUR の対抗と同じ） | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：この巻では外れていない（サヤは現れ、ネックレスの語は出る。境界は第五巻）。第二巻第八章のネックレスの言及としての支持は WW-X-0991 と旅路の段に依存するので、閉じる案は査読の第二の追補の後に取り下げた。凍結時に〔外部知識の混入の疑い〕があり、予想の力の証拠に数えない。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：この巻では外れていない（境界は第五巻）。凍結時に〔外部知識の混入の疑い〕。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：第九章にサヤが現れ、第八章でサヤに貰ったネックレスが言われる〔V05 s025.b0287〕。同じ物である縁は高い（第 14 行）。小指の約束は言われない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0602 | 魔法統括協会が、サヤの出ない場面で人か依頼として現れる（中）　外れる条件：第五巻の終わりまでに、協会がサヤの出ない場面で一度も名指されない | 協会は第八章のサヤのための設定で終わる | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：支持。閉じる案。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0603 | フランとの次の再会か、〈フランの冒険譚〉の話を師に告げる場面が語られる（中から低）　外れる条件：第五巻の終わりまでに、フランとの再会も、本のことを師に告げる場面も語られない | 師は出るが本には触れない（S_RECUR の対抗）。または第十章の予感だけで閉じる | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：起きていない（境界は第五巻）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない（境界は第五巻）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：第九章で再会し、本の作者の話をする。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0604 | 一つの章に一つの土地の作りと〈私〉の語りが続く（高）。プロローグとエピローグの枠も再び使われる（中）　外れる条件：第三巻で、一つの章が複数の土地にまたがる長い筋が主になるか、〈私〉でない語りが章の主になる（前半）。第五巻の終わりまでにプロローグとエピローグの対の枠が一度も使われない（後半） | 長い一続きの筋に移る。枠はこの巻だけの試み | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：前半：支持（〈私〉の語りを語りの形、つまり一人称の語りと読む場合。語り手の同一と読めば第十二章で外れる）。境界は第三巻なので、この読み方を明記して閉じる案。後半：起きていない（境界は第五巻）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。J 節の案により前半の判定を閉じ、後半は閉じない。WW-TX-0004（V04 の終わりまで）：後半：起きていない（境界は第五巻）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：後半は外れ。本文が示すこと：第一章は枠の始まりだが、対になる終わりがない。第八章は枠の場所に戻る途中の章である。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により後半の判定も閉じる |
| WW-F-0605 | 名のない章が続き、語り手の同定を章ごとに問う必要が残る（中から高）。名のない章の語り手がイレイナと別人だと分かる章は出ない（中）　外れる条件：第五巻の終わりまでに、すべての章の本文に語り手の名が出るようになる（前半）。名のない章の語り手がイレイナと別人だと本文で分かる章が出る（後半） | 各章に名が出るようになる。または別人の語り手の章が現れる（S_RECUR の対抗は第四章か第二章の型） | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：前半：支持（境界は第五巻なので閉じない）。後半：この巻では外れていない（第三の場合を添える。境界は第五巻）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：前半は支持、後半は外れていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：前半も後半も支持。本文が示すこと：第五章、第七章、第六章の結びに名が出ない。別人だと本文で分かる章はない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0606 | この巻の一章だけの人物（エリーゼ、エイヘミア、ショコラ、ロザミア、ルシエ、アナほか）は再び現れない（中から低）　外れる条件：第五巻の終わりまでに、括弧の中の人物の一人でも、名で再び場面に現れる | 少なくとも一人は再び現れる（S_RECUR の予想） | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：この巻では支持（境界は第五巻）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持（境界は第五巻）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れ。本文が示すこと：ショコラとロザミアが名で場面に現れる（第 26 行）。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0607 | 語り手が知っていることを言わずに去り、その結果が後の章で問われる章が出る（低から中）　外れる条件：第五巻の終わりまでに、語り手が言わずに去った事柄の結果が、後の章で問われる場面が一度も出ない | 黙って去ることは章の中だけで閉じる | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：起きていない（境界は第五巻）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れ。本文が示すこと：ない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0608 | 地の文が読み手を誤らせる章がまた出て、名のある章でも起こる（中）　外れる条件：第五巻の終わりまでに、地の文が読み手を誤らせ後で開示する章が出ないか、出ても名のない章だけである | 地の文の誤導は名のない章の一例（第二章）にとどまる | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：支持。条件を満たすので閉じる案。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0609 | 去った国に意図して戻る章が出る（低から中）　外れる条件：第五巻の終わりまでに、去った国に自分の意図で戻る章が出ない（頼まれた戻りと偶然の戻りは数えない） | 戻りは偶然か、頼まれた場合に限られる | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：起きていない（境界は第五巻）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れ。本文が示すこと：ない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる 追記 — WW-CP-01（2026-12-23、WW-R-9032）：前の結果に代わる。判定できない（OPEN）。主語は語り手と読む。V05 第一章の夜が別れの後の再訪なら支持、第八章の滞在の中なら外れで、WW-T-1502 が決めない。V03 第九章の戻りは頼まれた戻りで、数えない。WW-F-1514 の結果に従って判定する。主語を語り手とする読みは、結果を見た後に書いたものである。主語を狭めなければ、アムネシアの帰郷〔V04 s030.b0403〕が候補になる。支持とするには、第八章の家が〈去った国〉に当たることも要る。WW-TX-0006（V06 の終わりまで）：閉じない。本文が示すこと：期限は第五巻。第五巻第一章の夜の位置を決める文は、この巻にもない。依る行：WW-T-1502（開いた行）。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): not closed (stays as in WW-R-9032). What the text shows: The term was V05. As the course so far: the teacher seven years later had returned to ラトリタ by her own decision 〔V07 s036.b0098–0104〕. Row relied on: WW-X-2119, WW-X-2123 (for the course only). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-0610 | 母のことが服の一言より多く語られる（低から中）〔外部知識の混入の疑い〕　外れる条件：第五巻の終わりまでに、母についての言及が一文の短い言及の域を出ない | 短い言及が続くだけ | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：この巻では起きていない（境界は第五巻）。親についての材料は増えた。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れ。師匠を母と読めば多くが語られるが、本文は言わないので数えない。本文が示すこと：フランの一文と短い返事だけ〔V05 s029.b0531–0534〕。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる 追記 — WW-CP-01（2026-12-23、WW-R-9033）：前の結果に代わる。弱い支持（閉じたまま）。V03 第十二章でサヤが、名指しの関係で母について長く推し量る〔V03 s028.b0158–0159〕〔V03 s028.b0166–0168〕ので、外れる条件は満たされない。推測であり、母についての事実は増えない。予測の力には数えない。 |
| WW-F-0611 | 猫を拒む体質がもう一度使われる（低から中）　外れる条件：第五巻の終わりまでに、猫を拒む体質が本文で再び言われない | 第十四章の仕掛けとしてだけ残る | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：外れる条件には当たらない（本文で再び言われた）。〈使われる〉の側の支持は WW-X-0963 に依存するので、閉じる案は取り下げた。この巻では外れていない（境界は第五巻）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない（境界は第五巻）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れていない。ただし、第三巻の例は過ぎた国の回想で、体質が新しい場面で働いたのではないので、主文の〈使われる〉の支持は弱い。第二巻第十四章の仕掛け〔V02 s033.b0079〕としてだけ残るという対抗も崩れていない。本文が示すこと：第二章で、猫が相手なら逃げると言う〔V05 s012.b0048〕が、理由を言わず、猫も出ない。第一章の目録は猫の国の話の題だけを挙げる〔V05 s011.b0022〕。第五巻は体質の言及に数えない。体質は第三巻の語り手が既にもう一度言っている〔V03 s021.b0274〕。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0612 | 巻の結びは〈私なのでした〉の同じ閉じ方を続ける（中）　外れる条件：第三巻の結びの一行が〈私なのでした〉で閉じない | 二巻だけの型で変わる | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：外れ。境界は第三巻なので閉じる案。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0613 | 対立する二つの集団の間に立つ型が続き、結末は一つの型に収まらない（中）　外れる条件：第五巻の終わりまでに、対立する二つの集団の間に立つ章が一つもないか、あっても結末がすべて同じ型になる | この巻に偶然多く集まっただけで、後の巻では少ない | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：この巻では支持（境界は第五巻なので閉じない）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：この巻では支持（境界は第五巻）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。第一読は第五巻だけを見て保留としたが、条件は第五巻の終わりまでの全部の巻に及ぶ。本文が示すこと：第八章に近い例（予言者と街の人々）。第四巻の三つの章が既に条件を満たし、結末も分かれた。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0901 | 黒丸の区切りが後の巻でも使われ、黒丸の後は常にイレイナの一人称でない（中）　外れる条件：第五巻の終わりまでに黒丸が一度も使われないか、黒丸の後にイレイナの一人称の区間が来る | 第三巻だけの表記で、使われないか、例外が出る | WW-MAIN-V03 の終わり（s037） | WW-TX-0003、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0004（V04 の終わりまで）：この巻では支持（境界は第五巻なので閉じない）。第 25 行。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：WW-F-1204 と同じ。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0902 | サヤとイレイナが同じ場面に立ち、ネックレスか協会が話に出る（中）〔外部知識の混入の疑い〕　外れる条件：第五巻の終わりまでに、サヤとイレイナが同じ場面に立たないか、立ってもネックレスと協会のどちらにも触れられない | すれ違いが続く | WW-MAIN-V03 の終わり（s037） | WW-TX-0003、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0004（V04 の終わりまで）：この巻では外れる条件の側の材料（立っても、どちらにも触れない）。境界は第五巻なので閉じない。凍結時に〔外部知識の混入の疑い〕。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：第九章。協会もペンダントも話に出る〔V05 s027.b0143〕〔V05 s029.b0176〕。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0903 | シーラが再び場面に現れる（中から低）〔外部知識の混入の疑い〕　外れる条件：第五巻の終わりまでに、シーラが名で場面に現れない | 第十三章とその後日談だけの人物 | WW-MAIN-V03 の終わり（s037） | WW-TX-0003、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0004（V04 の終わりまで）：起きていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：第四章と第九章。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0904 | 多くのイレイナの問題が再び本文に出る。短髪の私かほかの〈私〉が再び現れるか、ある出来事が別の〈私〉の版として語り直される（低から中）　外れる条件：第五巻の終わりまでに、別の可能性のイレイナが場面にも言及にも現れない | 第十四章だけの仕掛けで、以後は言及もされない | WW-MAIN-V03 の終わり（s037） | WW-TX-0003、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0004（V04 の終わりまで）：起きていない。対抗の〈以後は言及もされない〉に沿う。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：言及として支持。本文が示すこと：第八章で、語り手が十六人の自分の話をする〔V05 s025.b0269〕。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0905 | 第十二章の壁の発案者、師匠、ニケ、イレイナの母のどれかの関係が、名か明言で本文に結ばれる（低から中）〔外部知識の混入の疑い〕　外れる条件：第五巻の終わりまでに、四者のどの二者も名か明言で結ばれない | 手がかりだけが重ねられ、結ばれない | WW-MAIN-V03 の終わり（s037） | WW-TX-0003、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0004（V04 の終わりまで）：起きていない（〔外部知識の混入の疑い〕）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れ。対抗（手がかりだけが重なる）に沿う。本文が示すこと：手がかりは増えたが、明言はない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる 追記 — WW-CP-01（2026-12-23、WW-R-9034）：師匠と発案者の組は、凍結の時に既に言われていた〔V03 s028.b0091〕ので数えない。残る五つの組について外れ。 |
| WW-F-0906 | エステルが再び場面に現れる（低）　外れる条件：第五巻の終わりまでに、エステルが名で場面に現れない | 第十一章だけの人物 | WW-MAIN-V03 の終わり（s037） | WW-TX-0003、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0004（V04 の終わりまで）：起きていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れ。本文が示すこと：名が出ない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0907 | 夢の悪魔が三度目に現れる（低）　外れる条件：第五巻の終わりまでに、三日の夢の悪魔が場面に現れない | 第二章と第十四章だけの存在 | WW-MAIN-V03 の終わり（s037） | WW-TX-0003、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0004（V04 の終わりまで）：起きていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れ。本文が示すこと：出ない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0908 | 第十四章で作られた本〈魔女の旅々〉か日記帳の交換が、後の巻の本文で再び言及される（低）　外れる条件：第五巻の終わりまでに、その本も日記帳の交換も本文で言及されない | 第十四章の中だけで閉じる | WW-MAIN-V03 の終わり（s037） | WW-TX-0003、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0004（V04 の終わりまで）：判定を保留する（第 23 行。査読は CONFIRM、R-04 の修正を条件に）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れ。第四巻の題の一致は、その本への言及とは決まらなかったので、条件を満たしたと数えない。本文が示すこと：どちらも言われない。語り手が自分の旅を本に喩える〔V05 s029.b0522〕が、その本への言及ではない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0909 | 後の巻の巻末の章も、書物や記録をめぐる枠で閉じる（低）　外れる条件：第四巻と第五巻の巻末の章が、どちらも書物や記録の枠で閉じない | 第三巻の閉じ方は一度きり | WW-MAIN-V03 の終わり（s037） | WW-TX-0003、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0004（V04 の終わりまで）：第四巻の分は外れる条件の半分を満たす。境界は第五巻。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れ。第四巻も満たさなかった。本文が示すこと：第九章は別れと新しい旅路で閉じる。終わり近くの会話は本を話題にするが、枠ではない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0910 | 第十一章のＡとＢの世界、あるいはロストルフの二つの過去に、後の巻の本文が触れる（低）　外れる条件：第五巻の終わりまでに、ロストルフかエステルとセレナの過去に本文が触れない | 第十一章と第十四章の一言だけで閉じる | WW-MAIN-V03 の終わり（s037） | WW-TX-0003、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0004（V04 の終わりまで）：起きていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れ。本文が示すこと：触れない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-1201 | アムネシアかアヴィリアが、後の巻で名で再び場面に現れるか、約束の手紙が届く（中）　外れる条件：第六巻の終わりまでに、どちらも名で場面に現れず、手紙も届かない | 第十章で閉じ、名だけ回想されるか、約束は別れの形式として回収されない | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：第六章で二人が名で場面に立つ〔V05 s021.b0013–0016〕。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-1202 | 語り手が第九章の殺害の真相を知っていることが、本文で語り手の言葉として示される（低）　外れる条件：第六巻の終わりまでに、語り手がルーデラの件に触れる文がない | 語られないまま | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：起きていない（境界は第六巻）。本文が示すこと：触れる文がない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：外れ。期限の終わりで閉じる。本文が示すこと：その件に触れる文がない（ルーデラの名と、アムネシア、アヴィリアの名を語で引き、八つの章を通読した）。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J |
| WW-F-1203 | アムネシアが第九章の殺害に、本文で触れる（謝罪か告白）（低）　外れる条件：第六巻の終わりまでに、アムネシアがルーデラの件に触れる文がない | 記憶の回復の範囲は書かれず、閉じたまま残る | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：起きていない（境界は第六巻）。本文が示すこと：触れる文がない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：外れ。期限の終わりで閉じる。本文が示すこと：アムネシアの名が出ない（同じ検索）。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J |
| WW-F-1204 | 黒丸の区切りは続き、黒丸の数は章の中で声の現れた順に付く（中）　外れる条件：第五巻の終わりまでに、黒丸の後にイレイナの一人称が来るか、黒丸二つが章の中で最初の語り手以外の声に付く | 数が人物に固定される例か、三つ以上の黒丸が出る | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：支持。数の部分は、黒丸二つの例がないので弱くしか試されない。本文が示すこと：黒丸は五つで、アヴィリアかサヤの区間に付き、イレイナの一人称の頭に来ない。黒丸二つは出ない。白丸二つが一度、姉妹のどちらでもない声に付く〔V05 s023.b0044〕。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-1205 | 語り手の日記〈魔女の旅々〉が再び本文で言及される（中）　外れる条件：第五巻の終わりまでに、語り手の日記の題が本文に出ない | 第七章だけの言及。日記と第三巻の本の関係は放置される | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：外れ。本文が示すこと：日記は第一章と第八章に出るが、題は言われない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-1206 | 巻の頭に、同じ巻の後の章の旅の断片を置く構成がまた使われる（低から中）　外れる条件：第五巻の第一章が、同じ巻の後の章の筋の途中の場面でない | 第四巻だけの構成 | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：条件つきの支持。WW-T-1502 は査読の後も開いたまま（第 17 行）。本文が示すこと：第一章は第八章と同じ聞き手と家の一夜。滞在の中なら条件を満たし、再訪なら満たさない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：閉じない。本文が示すこと：条件は第五巻について。第六巻の第一章は後の章の断片ではない。依る行：WW-T-1502（開いた行）。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): not closed. What the text shows: The condition concerned V05. As the course so far: chapter 1 of this volume is the beginning of the story of chapter 6. Row relied on: WW-T-1502 (an open row). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1207 | ほうきが人の姿になるか、語り手とほうきの会話がまた出る（中）　外れる条件：第五巻の終わりまでに、ほうきが話す場面がない | 第九章と第十章で閉じ、その場の道具にとどまる | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：外れ。本文が示すこと：ほうきが話す場面がない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-1208 | ヴィオラが再び名で現れる（低から中）〔外部知識の混入の疑い〕　外れる条件：第五巻の終わりまでに、ヴィオラが名で現れない | 第六章だけの人物 | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：外れ。本文が示すこと：名が出ない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-1209 | 信仰の都エストか、その魔法技術（鏡水晶など）が後の巻で言及される（低）　外れる条件：第五巻の終わりまでに、エストの名が出ない | 第十章で閉じる（商売の思いつき〔V04 s030.b0580〕は一行の冗談で終わる） | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：姉妹の出身とショコラの地図の行き先として名が出る〔V05 s021.b0055〕〔V05 s021.b0250〕。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-1210 | 名や姿を借りた〈イレイナの似姿〉の場面がまた置かれる（中）　外れる条件：第五巻の終わりまでに、語り手と取り違えられる他人か、語り手の姿をした他人の場面がない | この巻に偶然集まった | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：第九章でサヤが語り手の身体に入り、周りは語り手と取り違える。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-1211 | 語り手が第五巻の中で、自分の年か魔女歴を数で言う（低）　外れる条件：第五巻の終わりまでに、本人の言葉で年も魔女歴も数で言われない | 第三巻と第四巻だけ | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：外れ。本文が示すこと：言わない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-1212 | サヤとイレイナの名の段の語り手が、過去の回想でない同じ場面に立つ（中）〔外部知識の混入の疑い〕　外れる条件：第五巻の終わりまでに、サヤとイレイナが、回想でない同じ場面に立たない | すれ違いが続く。サヤの旅は語り手を探す旅ではない | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：支持（第 5、27 行）。本文が示すこと：第九章。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-1213 | 語り手に似た灰色の髪の昔の魔女の証言が、後の巻でまた一つ加わる（低から中）〔外部知識の混入の疑い〕　外れる条件：第五巻の終わりまでに、語り手に似た昔の魔女の証言がない | 第二章のボスの話（作り事にまみれた依頼の中の話）で止まる | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：支持。ただし性質の証言で、髪の色の証言ではない。本文が示すこと：フランが、師匠は語り手にそっくりだと言う〔V05 s029.b0485〕。灰色の髪は語り手の推量にしかない〔V05 s029.b0491〕。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-1214 | アムネシアのネックレスの贈り主が明かされる（低）　外れる条件：第六巻の終わりまでに、贈り主が本文で名指されない | 刑の小道具と読める余地のまま残る〔V04 s028.b0203〕 | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：起きていない（境界は第六巻）。本文が示すこと：触れる文がない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：外れ。期限の終わりで閉じる。本文が示すこと：名指されない。第三、四章のネックレスは別の人の物である。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J |
| WW-F-1501 | アネモネが名で再び場面に現れる（低）　外れる条件：第七巻の終わりまでに、アネモネが名で場面に現れない | 第八章で閉じる | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：期限は第七巻。閉じない。本文が示すこと：どの名も事物も、物語の区間に出ない（それぞれの名を語で引いた）。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): failed; closed at the end of its term. What the text shows: The name does not appear. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1502 | フランの師匠、語り手の母、〈ニケの冒険譚〉の作者のどれか二者の同一が、名か明言で示される（低から中）〔外部知識の混入の疑い〕　外れる条件：第七巻の終わりまでに、二者を結ぶ明言がない | 手がかりだけが重なり、語り手は見ないふりを続ける | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：期限は第七巻。閉じない。本文が示すこと：〈ニケの冒険譚〉は第四章に本として出るが〔V06 s022.b0008〕、二者を結ぶ文はない。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): failed; closed at the end of its term. What the text shows: There is no explicit statement that connects two of them. Only clues of likeness increase 〔V07 s018.b0047–0049〕〔V07 s020.b0153–0157〕. Row relied on: none (WW-C-2107 for the course only). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1503 | 語り手の帰郷が場面として描かれる（低）　外れる条件：第七巻の終わりまでに、帰郷の場面がない | 勧めだけが繰り返される | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：期限は第七巻。閉じない。本文が示すこと：ない。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): failed; closed at the end of its term. What the text shows: There is no scene of homecoming (the ten chapters were read through). Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1504 | サヤが再び名で場面に現れる（中）　外れる条件：第七巻の終わりまでに、サヤが名で場面に現れない | 第九章の別れで当分閉じる | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：期限は第七巻。閉じない。本文が示すこと：どの名も事物も、物語の区間に出ない（それぞれの名を語で引いた）。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): supported; closed. What the text shows: She narrates the first segment of chapter 4. The name appears once only, in the narration of the Witch of Ash 〔V07 s020.b0078〕. In サヤ's own segment there is only the witch name in the heading 〔V07 s018.b0003〕. Row relied on: WW-X-2111 (confirmed). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1505 | ミナが再び名で場面に現れる（低から中）　外れる条件：第七巻の終わりまでに、ミナが名で場面に現れない | 第九章だけの人物 | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：期限は第七巻。閉じない。本文が示すこと：どの名も事物も、物語の区間に出ない（それぞれの名を語で引いた）。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): failed; closed at the end of its term. What the text shows: The name does not appear. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1506 | 黒丸はイレイナでない声にだけ付く（中）　外れる条件：第六巻の終わりまでに、黒丸の後にイレイナの一人称が来るか、黒丸が使われない | 例外が出る、または使われない | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：支持。閉じる。本文が示すこと：十一の黒丸の後に、イレイナの一人称は一度も来ない。外れる条件のどちらも満たさない。第六章の三人称をイレイナが書いた余地は残るが、条件は一人称を問う。依る行：WW-C-1827、WW-OE-1831。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J |
| WW-F-1507 | 第六巻に、イレイナでない名のある語り手の章か区間がある（中から高）　外れる条件：第六巻のすべての語りが、イレイナか名のない声である | 第五巻の多声は一度きり | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：支持。閉じる。本文が示すこと：ドロシーが第一章の三つの区間を語る〔V06 s011.b0003–0092〕〔V06 s011.b0226–0314〕〔V06 s011.b0423–0478〕。名は相手の区間が与える〔V06 s011.b0099〕。依る行：WW-U-1801。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J |
| WW-F-1508 | 第六巻に、語り手の名が出ない章がある（中から高）　外れる条件：第六巻のすべての章に語り手の名が出る | すべての章に名が出る | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：外れ。閉じる。本文が示すこと：八つの章のすべてに名イレイナが出る（名を語で引いた）。依る行：WW-U-1801〜1808。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J |
| WW-F-1509 | 作中の聞き手に旅の話を語る枠が再び使われる（低から中）　外れる条件：第六巻の終わりまでに、作中の聞き手に旅の話を語る場面がない | 第五巻だけの枠 | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：外れ。閉じる。本文が示すこと：聞き手に旅の話を語る場面は、見つけた限りない。近いものは、報告書に添えた本〔V06 s028.b0337–0342〕と、読ませるための日記だが、どちらも条件の形ではない。依る行：WW-U-1804、WW-U-1806。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J |
| WW-F-1510 | 骨董堂か島国が再び言及される（低）　外れる条件：第七巻の終わりまでに、どちらも言及されない | クノーツの二章で閉じる | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：期限は第七巻。閉じない。本文が示すこと：どの名も事物も、物語の区間に出ない（それぞれの名を語で引いた）。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): failed; closed at the end of its term. What the text shows: The word for an antique dealer's shop appears once 〔V07 s033.b0133〕, but it is no mention of the shop of V05. The word for an island country does not appear. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1511 | フランとシーラが同じ場面に再び立つ（低から中）　外れる条件：第七巻の終わりまでに、二人が同じ場面に立たない | 年に一度の旅行は言及だけになる | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：期限は第七巻。閉じない。本文が示すこと：どの名も事物も、物語の区間に出ない（それぞれの名を語で引いた）。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): failed; closed at the end of its term. What the text shows: シーラ's name does not appear. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1512 | 名のない三つの語り手のどれかが、後の本文で名と結ばれる（低）　外れる条件：第七巻の終わりまでに、三つのどれも名と結ぶ文がない | 名のないまま残る | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：期限は第七巻。閉じない。本文が示すこと：どの名も事物も、物語の区間に出ない（それぞれの名を語で引いた）。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): failed; closed at the end of its term. What the text shows: No sentence that connects them with a name has been found. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1513 | ショコラとロザミアが再び名で現れる（低）　外れる条件：第七巻の終わりまでに、名で現れない | 第六章で閉じる | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：期限は第七巻。閉じない。本文が示すこと：どの名も事物も、物語の区間に出ない（それぞれの名を語で引いた）。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): failed; closed at the end of its term. What the text shows: The names do not appear. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1514 | 第一章の夜が、第八章の滞在の中か別れの後かを決める文が出る（低）　外れる条件：第七巻の終わりまでに、夜の位置を決める文がない | 決まらないまま残る | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：期限は第七巻。閉じない。本文が示すこと：決める文がない。依る行：WW-T-1502（開いた行）。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): failed; closed at the end of its term. What the text shows: There is no sentence that settles it. Row relied on: none (that WW-T-1502 stays open is what the failure consists of). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1515 | アムネシアの手紙か新しい故郷が言われる（低から中）　外れる条件：第七巻の終わりまでに、どちらも言われない | 約束は別れの形式として閉じる | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：期限は第七巻。閉じない。本文が示すこと：どの名も事物も、物語の区間に出ない（それぞれの名を語で引いた）。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): failed; closed at the end of its term. What the text shows: The name does not appear. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1516 | クチナシとの文通か、王女の件の後のフリージアが言われる（低）　外れる条件：第七巻の終わりまでに、どちらも言われない | 第三章で閉じる | WW-MAIN-V05 の終わり（s034） | WW-TX-0005、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0006（V06 の終わりまで）：期限は第七巻。閉じない。本文が示すこと：どの名も事物も、物語の区間に出ない（それぞれの名を語で引いた）。依る行：なし。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): failed; closed at the end of its term. What the text shows: The names do not appear. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1801 | 第七巻で、第一巻から第五巻までに名の出た人が、場面に現れる（高い）〔後書きによる〕　外れる条件：第七巻の物語の部分に、ほうき以外の既刊の名のある人が場面に現れない | この巻のように、新しい人だけで進む | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): supported; closed on the side of サヤ alone. What the text shows: In chapter 4 サヤ 〔V07 s018.b0003〕〔V07 s020.b0078〕 and フラン 〔V07 s020.b0102〕 appear as narrators. Either one is enough. エリザベス and ヴィヴィアン are persons of V06 and are not counted. Row relied on: WW-X-2111 (confirmed). WW-X-2112, on the side of フラン, is possible and is not counted as support. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1802 | 第七巻に、二つ以上の章か番号のある節にまたがる、一続きの話がある（中）〔後書きによる〕　外れる条件：第七巻のどの章も、出来事が次の章か節へ続かない | 一章に一つの土地が続く | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): supported; closed. What the text shows: Chapters 7 to 10 continue, each taking up the last event of the one before 〔V07 s030.b0057〕〔V07 s033.b0031〕〔V07 s036.b0003〕. Row relied on: WW-T-2108, WW-T-2110, WW-T-2112. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1803 | ほうきが、声か人の姿で、第八巻の終わりまでに出る（中から高）〔後書きによる〕　外れる条件：第八巻の終わりまでに、ほうきの台詞も語りもない | 道具としてだけ出る | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): term ends with V08; not closed. What the text shows: Neither speech nor narration by the broom is found. The only thing that is given a voice and speaks is the reversal watch 〔V07 s032.b0059–0067〕. The teacher says that she ordinarily talks with things of her own, but does not name the broom 〔V07 s032.b0054〕. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1804 | 若返りの薬か、それをくれた少女が、第八巻の終わりまでに言及される（低から中）　外れる条件：第八巻の終わりまでに、どちらの言及もない | 第八章で役目を終える | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): term ends with V08; not closed. What the text shows: There is no mention. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1805 | プリシラが、第八巻の終わりまでに名で場面に現れる（低から中）　外れる条件：第八巻の終わりまでに、名で場面に現れない | 再会の約束は、別れの冗談として閉じる | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): term ends with V08; not closed. What the text shows: The name does not appear. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1806 | ユースティア、ジュリオ、シリスは、第八巻の終わりまでに名で出ない（中から高）　外れる条件：第八巻の終わりまでに、三人のだれかの名が出る | 語り手が森の話をだれかにする | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): term ends with V08; not closed. What the text shows: The names of the three do not appear. Up to here this agrees with the prediction. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1807 | エリザベス、セラ、ヴィヴィアンは、第八巻の終わりまでに場面に出ない（中から高）　外れる条件：第八巻の終わりまでに、三人のだれかが場面に現れる | 学園かパン屋への再訪 | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): failed; closed. What the text shows: エリザベス appears as owner of the bakery 〔V07 s030.b0020–0022〕, ヴィヴィアン as a member of the teaching staff seven years earlier 〔V07 s035.b0177〕. セラ's name does not appear. Row relied on: WW-X-2120, WW-X-2125 (both confirmed). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1808 | 名のある語り手の地の文が、偽りと知りながら言い切った報告が、同じ章か後の章で覆る例が、第八巻の終わりまでにまた一つ以上ある（中）　外れる条件：第八巻の終わりまでに、WW-C-9002.v2 が挙げる二つに続く三つ目の例が見つからない。物が何か、行いの効き目、人の状態、行いや発言の有無のどれについての報告でも数える。含みだけの偽りと、省略と、人物への噓は数えない | 第三章だけの芝居 | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): not closed; term ends with V08. What the text shows: The answer differs by the way of counting. See the section of J on how WW-F-1808 is counted. Row relied on: WW-C-9002.v3, WW-C-2103. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1809 | 黒丸の後には、第七巻でもイレイナの一人称は来ない（中から高）　外れる条件：第七巻で、黒丸の後にイレイナの一人称が来るか、黒丸が使われない | 例外が出るか、使われない | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): failed; closed. What the text shows: After the two black circles of chapter 3 stands, in the first person, イレイナ, who gives her name in that chapter 〔V07 s015.b0054〕: 〔V07 s015.b0086–0119〕〔V07 s015.b0151–0172〕. Row relied on: The narrator's name is settled within WW-U-2103. The edge that it is the same person (WW-X-2107, confirmed) is needed for the name tier only. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1810 | 第七巻にも、日付か順の入れ替えで、事情を遅らせる章がある（中）　外れる条件：第七巻のどの章にも、後の場面を先に出す並びか、前の日へ戻る区切りがない。この巻の第一章のように、後の場面を章の初めに置いて前へ戻るものは数える。地の文の中の短い思い返しは数えない | 時の順に進む章だけになる | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): supported; closed. What the text shows: Chapter 3 places at its head a letter that is written later 〔V07 s015.b0003–0027〕. Chapter 4 places last the segment of about twenty years ago 〔V07 s020.b0090–0187〕. Chapter 6 goes back later to the day of the request 〔V07 s025.b0350–0385〕. Row relied on: WW-T-2103, WW-T-2104, WW-T-2107. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1811 | 第七巻に、語り手の名が本文に出ない章がある（低から中）　外れる条件：第七巻のすべての章に、語り手の名が出る | 名が出る形が続く | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): supported; closed. What the text shows: Chapters 1 and 6. Row relied on: WW-U-2101, WW-U-2106. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1812 | 第五章で語り手が森に入った訳が、第八巻の終わりまでに、語り手の言葉で確かめられる（低）　外れる条件：第八巻の終わりまでに、森に入った訳を語り手が言い切る文がない（森に触れるだけの文は、外れに数える） | 仮の形のまま残る | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): term ends with V08; not closed. What the text shows: There is no mention. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-2101 | The story of V08 does not make イレイナ of seven years later its narrator (high) [relies on the afterword]. Condition for failing: V08 has a segment in the first person of イレイナ that the text shows to be seven years later | It returns once as a frame | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2102 | アルテ or リナリア appears by name in a scene by the end of V09 (low). Condition for failing: by the end of V09 neither appears in a scene by name (the mere mention of the name is not counted) | They close with the serial | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2103 | ナターシャ or ルシェーラ appears by name by the end of V09 (low). Condition for failing: by the end of V09 neither name appears in the story | They close with chapter 6 | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2104 | シャロン appears by name in a scene by the end of V09 (low to medium). Condition for failing: by the end of V09 she does not appear in a scene by name | She is a person of one chapter only | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2105 | The name of フラン's master, or her relationship to the narrator イレイナ, is stated explicitly in the text by the end of V09 (low) [suspected outside knowledge]. Condition for failing: by the end of V09 there is neither the name nor a sentence that states the relationship outright (clues such as a similar face or a similar habit are not counted) | Only clues of likeness increase | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2106 | V08 has a segment in the first person of a narrator who has a name and is not イレイナ (medium to high). Condition for failing: the first-person segments of V08 are all イレイナ or voices without a name | It is a volume in which イレイナ alone narrates | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2107 | In V08 the narrator after a black circle is not one and the same voice throughout (medium). Condition for failing: after the black circles of V08 the first person is in every case that of the same one person; or black circles are not used two or more times | They are uniform as the convention of the volume | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2108 | By the end of V09 there is again one instance or more in which a narrator who has a name withholds what she knew beforehand, writes only the reaction, and later in the same story herself discloses that she had known (medium). Condition for failing: by the end of V09 there is none. The disclosing is limited to the narrator's own narration or speech. Merely skipping a scene and returning to it later is not counted | It is a manner of the two stories of this volume only | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2109 | The academy of ラトリタ or the bakery becomes a scene again by the end of V09 (low). Condition for failing: by the end of V09 there is no scene in that country | It closes with two times | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2110 | The affair of the village of beauties is recalled by the narrator by the end of V09 (low). Condition for failing: by the end of V09 there is no sentence in which the narrator touches on that village or its custom | The memory stays with its lid on | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2111 | By the end of V09 the narration of a narrator who has a name again has one or more reports of which the text shows that she knew at the time of the scene that they were false (medium). Counted are only those for which a sentence of the same chapter or a later one shows that the narrator knew the fact on the spot. It may be any of these: what a thing is, the effect of an act, a person's state and knowledge, whether an act or a speech took place. Not counted are what was believed at the time and later proved wrong, omissions, lies to a person of the story, and wording that can be taken in two ways. Condition for failing: by the end of V09 there is no instance that fits this way of counting | It is an act put on twice only, in V04 and V06 | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2112 | By the end of V08 the narration of a narrator who has a name again has one or more instances in which a mistaken belief held at the time is written without notice and turns out, in the same chapter or a later one, to have been wrong (medium to high). Condition for failing: V08 has no such instance. Sentences with a mark of conjecture (〈らしい〉 (it seems), 〈でしょう〉 (probably), 〈と思いました〉 (I thought)) are not counted | It is a manner concentrated in this volume | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2113 | In a story told by イレイナ in her teens, a sentence that touches on a promise or a plan to return later to the academy appears by the end of V09 (low). Condition for failing: by the end of V09 there is no sentence that touches on the disaster seven years later or on returning to the academy | It closes with the serial, and the narration of the journey stays silent | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2114 | The words of seven years earlier, that she has experience of going back in time, are explained by the end of V09 by naming which event it was (low). Condition for failing: by the end of V09 there is no sentence that names that experience | It remains only as something that recalls V03 chapter 11 | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2115 | Where the remaining reversal watch went is said by the end of V09 (low). Condition for failing: by the end of V09 there is no sentence that touches on the reversal watch | It stays unwritten | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |

WW-F-0601 to 0613 are copied from section J of [V02 精読](readings/WW_MAIN_V02_READING.md), with the falsifying condition and its judgement boundary written after the prediction. The default judgement boundary is the end of V05 unless the condition says otherwise.

WW-F-0901 to 0910 are copied from section J of [V03 精読](readings/WW_MAIN_V03_READING.md), with the falsifying condition written after the prediction; the default judgement boundary is the end of V05 unless the condition says otherwise. The V03 results of WW-F-0301 to 0320 and 0601 to 0613 are written after the earlier text of each Result cell; a cell that says the judgement is closed records the proposal of that section J for a forecast whose condition was decided inside its boundary. The question, the rival and the confidence of every forecast are unchanged.

WW-F-1201 to 1214 are copied from section J of [V04 精読](readings/WW_MAIN_V04_READING.md), with the falsifying condition written after the prediction; the judgement boundary is the one each condition names (the end of V05 or V06). The V04 results of the open forecasts of V01 to V03 are written after the earlier text of each Result cell; the forecasts that section J of V03 proposed to close (WW-F-0602, 0608, 0612 and the first half of 0604) are not judged again. No forecast is closed by V04. The question, the rival and the confidence of every forecast are unchanged.

WW-F-1501 to 1516 are copied from section J of [V05 精読](readings/WW_MAIN_V05_READING.md), with the falsifying condition written after the prediction; the judgement boundary is the one each condition names (the end of V06 or V07). The V05 results of the open forecasts of V01 to V04 are written after the earlier text of each Result cell, or in place of 未判定 for WW-F-1201 to 1214. They give the final position after the review. V05 closes 29 forecasts whose condition was met or whose boundary (the end of V05) was reached: WW-F-1201, WW-F-1204, WW-F-1205, WW-F-1207, WW-F-1208, WW-F-1209, WW-F-1210, WW-F-1211, WW-F-1212, WW-F-1213, WW-F-0901, WW-F-0902, WW-F-0903, WW-F-0904, WW-F-0905, WW-F-0906, WW-F-0907, WW-F-0908, WW-F-0909, WW-F-0910, WW-F-0601, WW-F-0603, WW-F-0604, WW-F-0605, WW-F-0606, WW-F-0607, WW-F-0610, WW-F-0611, WW-F-0613 (for 0604 its second half; the first half was closed by V03). WW-F-1202, 1203 and 1214 stay open to the end of V06; WW-F-1206 stays open because it depends on WW-T-1502. WW-F-0609 stays open for the same reason as WW-F-1206 (WW-T-1502) (added 2026-12-23, WW-CP-01, WW-R-9032). The V01 forecasts are not closed. The forecasts closed earlier (WW-F-0602, 0608, 0612) are not judged again. The question, the rival and the confidence of every forecast are unchanged.

WW-F-1801 to 1812 are copied from section J of [V06 精読](readings/WW_MAIN_V06_READING.md), with the falsifying condition written after the prediction; the judgement boundary is the one each condition names (the end of V07 or V08). WW-F-1801 to 1803 lean on the afterword of V06 and are counted apart from the nine that rest on the narrative. The V06 results of the open forecasts of V01 to V05 are written after the earlier text of each Result cell, or in place of 未判定 for WW-F-1501 to 1516, and give the wording of section J. V06 closes 7 forecasts: WW-F-1202, 1203, 1214, 1508 and 1509 failed, WW-F-1506 and 1507 were supported. The question, the rival and the confidence of every forecast are unchanged.

WW-F-2101 to 2115 are copied from section J of the [V07 reading](readings/WW_MAIN_V07_READING.md), with the condition for failing written after the prediction; the judgement boundary is the one each condition names (the end of V08 or V09). WW-F-2101 leans on the afterword of V07 and is counted apart from the other fourteen. The V07 results of the open forecasts of V01 to V06 are written in English after the earlier text of each Result cell and give the wording of section J; the word 未判定 (not yet judged) in the cells of WW-F-1801 to 1812 is kept as the state at the end of V06. V07 closes 18 forecasts: WW-F-1504, 1801, 1802, 1810 and 1811 were supported; WW-F-1501 to 1503, 1505, 1510 to 1516, 1807 and 1809 failed. The question, the rival and the confidence of every forecast are unchanged.

## Revisions (WW-R)

WW-R-0601 to WW-R-0613 change recurrence edges of WW-MAIN-V02 from proposals to `SAME_REFERENT_CONFIRMED` or `SAME_EVENT_RETOLD` on the reviewer's disposition (architecture section 5.2, rule 2), and WW-R-0613 also splits one proposed edge into two so that each edge has one type (rule 4). They revise no claim of V01. The edges are in the [atlas](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS.md); the review dispositions are in section 6 of the [transaction record](transactions/WW-TX-0002/WW_TX_0002_TRANSACTION_RECORD.md).

### WW-R-0601 — WW-X-0604 を SAME_REFERENT_CONFIRMED にする

- **Former version, formulation and boundary:** WW-X-0604（第一章の語り手と WW-SUB-001）は、候補の段で SAME_REFERENT_CONFIRMED の案（査読の処分待ち）。
- **Transition:** 査読の処分による確認。（REVISE）
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 門で名を問われて名乗る〔V02 s012.b0020〕。正確な引用は D 節の U02 にあり、照合の道具で EXACT_VERIFIED である。
- **Competing interpretation disposition:** 同じ名の別の若い旅の魔女。この章に兆しはない。
- **Affected atlas, persona, study and model routes:** WW-SUB-001 の同定の記録（第二巻第一章）、D 節 U02、別冊 L 節。
- **Propagation status:** 読みと別冊と累積の地図（WW-X の記録と、WW-SUB の同定の記録）に反映した。
- **Reviewer and date:** 第二段の査読、同定の表の第二行、CONFIRM。2026-12-21。

### WW-R-0602 — WW-X-0614 を SAME_REFERENT_CONFIRMED にする

- **Former version, formulation and boundary:** WW-X-0614（第三章の語り手と WW-SUB-001）は、候補の段で SAME_REFERENT_CONFIRMED の案（査読の処分待ち）。
- **Transition:** 査読の処分による確認。（REVISE）
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 名と魔女名を名乗る〔V02 s014.b0193〕。名と魔女名が第一巻の授与の場面と合う〔V01 s021.b0006〕。正確な引用は D 節の U04 にあり、照合の道具で EXACT_VERIFIED である。
- **Competing interpretation disposition:** 同じ名と魔女名を持つ別の魔女。兆しはない。
- **Affected atlas, persona, study and model routes:** WW-SUB-001 の同定の記録（第二巻第三章）、D 節 U04、別冊 L 節。
- **Propagation status:** 読みと別冊と累積の地図（WW-X の記録と、WW-SUB の同定の記録）に反映した。
- **Reviewer and date:** 第二段の査読、同定の表の第六行、CONFIRM。2026-12-21。

### WW-R-0603 — WW-X-0633 を SAME_REFERENT_CONFIRMED にする

- **Former version, formulation and boundary:** WW-X-0633（第六章の語り手（二番目の動きから）と WW-SUB-001）は、候補の段で SAME_REFERENT_CONFIRMED の案（査読の処分待ち）。
- **Transition:** 査読の処分による確認。（REVISE）
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 役人が名で呼び〔V02 s019.b0109〕、本人も名乗る〔V02 s019.b0164〕。正確な引用は D 節の U07 にあり、照合の道具で EXACT_VERIFIED である。
- **Competing interpretation disposition:** 同じ名の別の旅の魔女。兆しはない。最初の動きの語り手は番号を与えないまま（WW-OE-0630）。
- **Affected atlas, persona, study and model routes:** WW-SUB-001 の同定の記録（第二巻第六章）、D 節 U07、別冊 L 節。
- **Propagation status:** 読みと別冊と累積の地図（WW-X の記録と、WW-SUB の同定の記録）に反映した。
- **Reviewer and date:** 第二段の査読、同定の表の第七行、CONFIRM。2026-12-21。

### WW-R-0604 — WW-X-0652 を SAME_REFERENT_CONFIRMED にする

- **Former version, formulation and boundary:** WW-X-0652（第八章の語り手と WW-SUB-001）は、候補の段で SAME_REFERENT_CONFIRMED の案（査読の処分待ち）。
- **Transition:** 査読の処分による確認。（REVISE）
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** サヤが名で呼び〔V02 s022.b0135〕、地の文が魔女名を言う〔V02 s022.b0153〕。帽子を譲った過去〔V02 s022.b0131〕。正確な引用は D 節の U09 にあり、照合の道具で EXACT_VERIFIED である。
- **Competing interpretation disposition:** 同じ名と魔女名の別人。サヤが再会として認めるので退ける。
- **Affected atlas, persona, study and model routes:** WW-SUB-001 の同定の記録（第二巻第八章）、D 節 U09、別冊 L 節。
- **Propagation status:** 読みと別冊と累積の地図（WW-X の記録と、WW-SUB の同定の記録）に反映した。
- **Reviewer and date:** 第二段の査読、同定の表の第十行、CONFIRM。2026-12-21。

### WW-R-0605 — WW-X-0653 を SAME_REFERENT_CONFIRMED にする

- **Former version, formulation and boundary:** WW-X-0653（第八章のサヤと WW-SUB-002）は、候補の段で SAME_REFERENT_CONFIRMED の案（査読の処分待ち）。
- **Transition:** 査読の処分による確認。（REVISE）
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 語り手が、前に三角帽子を譲った少女だと認めて名で呼びかけ〔V02 s022.b0131–0132〕、サヤも語り手を名で呼ぶ〔V02 s022.b0135〕。〈ぼく〉、短い黒髪、東の故郷の習わしが合う〔V02 s022.b0126〕〔V02 s022.b0489〕。正確な引用は D 節の U09 にあり、照合の道具で EXACT_VERIFIED である。
- **Competing interpretation disposition:** 同じ名の別の魔女。互いが再会として認めるので退ける。第一巻第六章の見習い（WW-X-0305）には広げない。
- **Affected atlas, persona, study and model routes:** WW-SUB-002 の同定の記録（第二巻第八章）、D 節 U09、別冊 L 節。
- **Propagation status:** 読みと別冊と累積の地図（WW-X の記録と、WW-SUB の同定の記録）に反映した。
- **Reviewer and date:** 第二段の査読、同定の表の第十一行、CONFIRM。2026-12-21。

### WW-R-0606 — WW-X-0662 を SAME_REFERENT_CONFIRMED にする

- **Former version, formulation and boundary:** WW-X-0662（第九章の語り手と WW-SUB-001）は、候補の段で SAME_REFERENT_CONFIRMED の案（査読の処分待ち）。
- **Transition:** 査読の処分による確認。（REVISE）
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 名乗り〔V02 s024.b0041〕と、第一巻第一章の出来事を自分の経験として思い出す地の文〔V02 s024.b0050–0053〕。正確な引用は D 節の U10 にあり、照合の道具で EXACT_VERIFIED である。
- **Competing interpretation disposition:** 同じ名の別人。第一巻第一章の出来事の記憶で退ける。思い出される相手は WW-SUB-002 に結ばない（第十三行）。
- **Affected atlas, persona, study and model routes:** WW-SUB-001 の同定の記録（第二巻第九章）、D 節 U10、別冊 L 節。
- **Propagation status:** 読みと別冊と累積の地図（WW-X の記録と、WW-SUB の同定の記録）に反映した。
- **Reviewer and date:** 第二段の査読、同定の表の第十二行、CONFIRM。2026-12-21。

### WW-R-0607 — WW-X-0677 を SAME_REFERENT_CONFIRMED にする

- **Former version, formulation and boundary:** WW-X-0677（第十章のフランと WW-SUB-003）は、候補の段で SAME_REFERENT_CONFIRMED の案（査読の処分待ち）。
- **Transition:** 査読の処分による確認。（REVISE）
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 語り手が〈師匠たるフラン先生〉との再会を語り〔V02 s025.b0004〕、フランが〈ニケの冒険譚〉への憧れを話す〔V02 s025.b0005〕。正確な引用は D 節の U11 にあり、照合の道具で EXACT_VERIFIED である。
- **Competing interpretation disposition:** 同じ名の別の魔女。師弟の再会と本の話で退ける。銅像や本の〈魔女フラン〉は国の人々の像として分ける。語り手の側の縁 WW-X-0676 は POSSIBLE のまま。
- **Affected atlas, persona, study and model routes:** WW-SUB-003 の同定の記録（第二巻第十章）、D 節 U11、別冊 L 節。
- **Propagation status:** 読みと別冊と累積の地図（WW-X の記録と、WW-SUB の同定の記録）に反映した。
- **Reviewer and date:** 第二段の査読、同定の表の第十五行、CONFIRM。2026-12-21。

### WW-R-0608 — WW-X-0700 を SAME_REFERENT_CONFIRMED にする

- **Former version, formulation and boundary:** WW-X-0700（第十一章の語り手と WW-SUB-001）は、候補の段で SAME_REFERENT_CONFIRMED の案（査読の処分待ち）。
- **Transition:** 査読の処分による確認。（REVISE）
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 調査員に名を聞かれて名乗る〔V02 s026.b0085〕。正確な引用は D 節の U12 にあり、照合の道具で EXACT_VERIFIED である。
- **Competing interpretation disposition:** 同じ名の別の旅人。兆しはない。
- **Affected atlas, persona, study and model routes:** WW-SUB-001 の同定の記録（第二巻第十一章）、D 節 U12、別冊 L 節。
- **Propagation status:** 読みと別冊と累積の地図（WW-X の記録と、WW-SUB の同定の記録）に反映した。
- **Reviewer and date:** 第二段の査読、同定の表の第十七行、CONFIRM。2026-12-21。

### WW-R-0609 — WW-X-0701 を SAME_REFERENT_CONFIRMED にする

- **Former version, formulation and boundary:** WW-X-0701（第十二章の語り手と WW-SUB-001）は、候補の段で SAME_REFERENT_CONFIRMED の案（査読の処分待ち）。
- **Transition:** 査読の処分による確認。（REVISE）
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 魔女名と名を名乗る〔V02 s027.b0126〕。正確な引用は D 節の U13 にあり、照合の道具で EXACT_VERIFIED である。
- **Competing interpretation disposition:** 同じ名と魔女名の別の魔女。兆しはない。
- **Affected atlas, persona, study and model routes:** WW-SUB-001 の同定の記録（第二巻第十二章）、D 節 U13、別冊 L 節。
- **Propagation status:** 読みと別冊と累積の地図（WW-X の記録と、WW-SUB の同定の記録）に反映した。
- **Reviewer and date:** 第二段の査読、同定の表の第十八行、CONFIRM。2026-12-21。

### WW-R-0610 — WW-X-0725 を SAME_REFERENT_CONFIRMED にする

- **Former version, formulation and boundary:** WW-X-0725（第十四章の語り手と WW-SUB-001）は、候補の段で SAME_REFERENT_CONFIRMED の案（査読の処分待ち）。
- **Transition:** 査読の処分による確認。（REVISE）
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 門の兵士とルシエに名と魔女名を名乗る〔V02 s031.b0060〕〔V02 s031.b0127〕。正確な引用は D 節の U15 にあり、照合の道具で EXACT_VERIFIED である。
- **Competing interpretation disposition:** 同じ名と魔女名の別の魔女。兆しはない。
- **Affected atlas, persona, study and model routes:** WW-SUB-001 の同定の記録（第二巻第十四章）、D 節 U15、別冊 L 節。
- **Propagation status:** 読みと別冊と累積の地図（WW-X の記録と、WW-SUB の同定の記録）に反映した。
- **Reviewer and date:** 第二段の査読、同定の表の第二十行、CONFIRM。2026-12-21。

### WW-R-0611 — WW-X-0745 を SAME_REFERENT_CONFIRMED にする

- **Former version, formulation and boundary:** WW-X-0745（エピローグの語り手（WW-SUB-141）とプロローグの語り手（WW-SUB-052））は、候補の段で SAME_REFERENT_CONFIRMED の案（査読の処分待ち）。
- **Transition:** 査読の処分による確認。（REVISE）
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 語り手が樹を自分が雨宿りした樹だと言い〔V02 s034.b0013〕、雨で少しの間この場所を借りたと地の文が書く〔V02 s034.b0014〕。プロローグの雨宿りと合う〔V02 s011.b0006–0007〕〔V02 s011.b0020〕。正確な引用は D 節の U16 にあり、照合の道具で EXACT_VERIFIED である。
- **Competing interpretation disposition:** 同じ樹で別の時に雨宿りした別の人。兆しはない。枠の作りは支えだが根拠にしない。二つの番号は残し、イレイナとの縁（WW-X-0601、0746）は POSSIBLE のまま。
- **Affected atlas, persona, study and model routes:** WW-SUB-052 と WW-SUB-141 の同定の記録、D 節 U01 と U16、別冊 L 節。
- **Propagation status:** 読みと別冊と累積の地図（WW-X の記録と、WW-SUB の同定の記録）に反映した。
- **Reviewer and date:** 第二段の査読、同定の表の第二十三行、CONFIRM。2026-12-21。

### WW-R-0612 — WW-X-0644 を SAME_EVENT_RETOLD にする

- **Former version, formulation and boundary:** WW-X-0644（第六章の中で二度書かれる出来事。屋台の呼びかけ、役人への問い、パン屋の三組）は、候補の段で POSSIBLE_SAME_REFERENT（とても高い）。SAME_EVENT_RETOLD の案は、二十四行に入らず査読の処分がなかった。
- **Transition:** 査読の補遺による確認。（REVISE）
- **Revised formulation:** SAME_EVENT_RETOLD（三組とも）。
- **Decisive evidence:** 屋台では同じ呼びかけが読点一つの差で二度書かれ、肩に手を置く仕草と無人の販売所も合う〔V02 s019.b0097–0099〕〔V02 s019.b0151–0152〕。役人への問いは同じ文が二度出る〔V02 s019.b0130〕〔V02 s019.b0519〕。パン屋の出来事は二つの側から書かれる〔V02 s019.b0013–0025〕〔V02 s019.b0533–0537〕。決めるのは、語り手自身の結びつけ〔V02 s019.b0141〕〔V02 s019.b0522–0523〕と日の数え方である。正確な引用は D 節の U07 にあり、照合の道具で EXACT_VERIFIED である。
- **Competing interpretation disposition:** 同じ台詞を別の時にも言った、または似た場面に二度出会ったという読み。兆しはなく、語り手の結びつけと日の数え方に反する。
- **Affected atlas, persona, study and model routes:** D 節 U07、別冊 U07 の Limits、別冊 L 節。最初の動きの語り手（WW-OE-0630、査読の第八行）は動かない。
- **Propagation status:** 読みと別冊と累積の地図に反映した。
- **Reviewer and date:** 第二段の査読の補遺、CONFIRM。2026-12-21。

### WW-R-0613 — WW-X-0747 を樹と雨宿りの二つの縁に分けて確認にする

- **Former version, formulation and boundary:** WW-X-0747（エピローグの樹と雨宿りは、プロローグの樹と雨宿り）は、候補の段で POSSIBLE_SAME_REFERENT（とても高い）。SAME_REFERENT_CONFIRMED と SAME_EVENT_RETOLD の案は、査読の処分がなかった。
- **Transition:** 査読の補遺による確認と、辺の種類を一つにするための分け。番号は付け替えない（架構 5.2 の規則 4）。（REVISE）
- **Revised formulation:** 樹の縁は WW-X-0747 として SAME_REFERENT_CONFIRMED。雨宿りの縁は新しい WW-X-0767 として SAME_EVENT_RETOLD。
- **Decisive evidence:** 語り手が樹を自分が雨宿りした樹だと言い〔V02 s034.b0013〕、雨で少しの間この場所を借りたと地の文が書く〔V02 s034.b0014〕。プロローグの樹と雨宿りと合う〔V02 s011.b0004–0005〕〔V02 s011.b0020〕。正確な引用は D 節の U16 にあり、照合の道具で EXACT_VERIFIED である。この材料は WW-R-0611（語り手の同一）の根拠と同じで、二つの処分は一体である。
- **Competing interpretation disposition:** 同じ樹で別の時に雨宿りした、または似た樹と取り違えたという読み。兆しはない。丘の上と平原の言い方の差は、同じ平原の中の小さな丘と読めば合う。 限り：エピローグの〈雨が降ったから〉は同じ出来事の後からの要約で、プロローグで止まった理由の独立の証拠ではない（WW-C-0636 のまま）。間の章が二つの訪れの間に起きたとは言わない（WW-C-0635、WW-T-0601、WW-T-0637 のまま）。
- **Affected atlas, persona, study and model routes:** D 節 U16、別冊 U16 の Limits、別冊 L 節。
- **Propagation status:** 読みと別冊と累積の地図に反映した。
- **Reviewer and date:** 第二段の査読の補遺、CONFIRM。2026-12-21。

WW-R-0901 to WW-R-0923 come from the review of WW-MAIN-V03 (WW-TX-0003). WW-R-0901 revises the rule for WW-SUB-001: it is the referent at the name tier, and the journey of each narrator is carried by edges. WW-R-0902 to 0912 give the eleven V01 edges that WW-TX-0001 recorded as confirmed without a `WW-R` row the exact support of each unit and keep them (PRESERVE), as WW-GR-0004 requires; none is downgraded. WW-R-0913 to 0920 and 0923 confirm V03 narrator edges at the name tier; WW-R-0921 confirms a kind of invention, not its user; WW-R-0922 confirms one event told twice inside one chapter. WW-R-0913 to 0920 stand in one table in section I of the [V03 reading](readings/WW_MAIN_V03_READING.md), with a shared argument; they are written out here one by one from that table and that argument. The review dispositions and the closure check are in section 6 of the [transaction record](transactions/WW-TX-0003/WW_TX_0003_TRANSACTION_RECORD.md).

### WW-R-0901 — WW-SUB-001 を名の段の指示対象とする

- **Former version, formulation and boundary:** WW-SUB-001 は、名のある章の語り手に使う主体で、同じ名の語り手を同じ旅の一人として扱う前提を暗に含んでいた（第一巻、第二巻）。
- **Transition:** REVISE。 追記 — WW-TX-0006（2026-12-23）：第六巻からは、名の段の確認に、ほかの持ち主を除く材料を求める（WW-GR-0005 の (1)）。第六巻では、三つの章（WW-X-1807、1809、1814）を確認とし、別の持ち主を除く材料のない四つの章（WW-X-1801、1805、1812、1816）と、名の付き方が仕掛けになる章（WW-X-1818）を可能にとどめた。第一巻から第五巻の確認は、記録のとおりに立ち、さかのぼって改めない。巻の間の差は、決まりの差で、本文の変化ではない。
- **Revised formulation:** WW-SUB-001 は名の段の指示対象、つまり名イレイナを持つ者を指す。魔女名は、単位の本文に出る所ではそれと合うこと（灰の魔女）を条件とし、出ない所（第五章と第七章の見習いの時期、第十一章、第十四章の短髪の私）では名だけによる（閉じの確認 B-02 による改め）。旅路の連続は、単位ごとの縁（WW-X）で別に持つ。名が単位の本文で語り手に付く章には、名の段の確認を一様に与える。第一巻と第二巻の確認済みの縁は、それぞれの巻の本文の支えで旅路の段の意味を保つ（WW-R-0902〜0912、第二巻は WW-R-0601〜0613）。
- **Decisive evidence:** 第十四章で、同じ名と魔女名の〈私〉が多くいる。一人が名乗り〔V03 s032.b0069〕、別の一人が「いえ、私もイレイナなのですけど」〔V03 s032.b0093〕と返す。数は「ここにいるのは十四人です」〔V03 s032.b0190〕。
- **Competing interpretation disposition:** 第十四章のほかの〈私〉は記憶から作られた偶像で、名の段の分け方は要らないという読み（WW-OE-1002）。偶像と読んでも、第十一章の遡りの経験は第十四章の語り手の記憶と合わない〔V03 s032.b0519〕ので、名と旅路を分ける必要は残る。
- **Affected atlas, persona, study and model routes:** WW-SUB-001 の同定の記録、E 節、K 節、取引記録の第 6 節、別冊 L 節。
- **Propagation status:** 読みと別冊に反映し、累積の人物の台帳の WW-SUB-001 の記録に注記した。
- **Reviewer and date:** 第三巻の第二段の査読、同定の表の第 1 行、CONFIRM（条件：台帳の注記と一様な適用）。2026-12-21。 2026-12-23、WW-CP-01：第一巻と第二巻の確認済みの縁の旅路の段の意味は、WW-R-9037 が〈共有される過去の中で続く〉に改めた。

### WW-R-0902 — WW-X-0302（第三章、第五章の語り手とイレイナ）

- **Former version, formulation and boundary:** SAME_REFERENT_CONFIRMED（第一巻の査読の処分）。第三章と第五章の語り手は、第八章の語り手を介してイレイナにつながる。確度は高い。弱い環は WW-X-0307。
- **Transition:** PRESERVE。
- **Revised formulation:** 変えない。意味は旅路の段を含む。
- **Decisive evidence:** 第三章の語り手は巨漢から妹の話を聞く。「そして彼は話してくれました」〔V01 s013.b0052〕。第五章の語り手は自分を魔女と言い、「私、魔女ですから手品というのには」〔V01 s015.b0035〕、巨漢は「久しぶりだな、魔女のお嬢さん」〔V01 s015.b0129〕と呼ぶ。第八章の語り手は、同じ巨漢を「数日前に会った素敵な筋肉をした男」〔V01 s018.b0185〕と言い、兄弟に「あなたたち私と出会った頃は手品師だったでしょうに」〔V01 s018.b0265〕と言って否定されない。第八章の語り手は「先日滞在した東西に文化が二分されている国」〔V01 s018.b0007〕に滞在し、その国の第七章の語り手は「イレイナです」〔V01 s017.b0008〕と名乗る。
- **Competing interpretation disposition:** 別の〈私〉が同じ巨漢と兄弟に同じ経緯で会ったという読み。三つの章は、巨漢の側の承認（〈久しぶり〉〔V01 s015.b0129〕）と、第八章で兄弟が手品師だった過去を否定しないこと〔V01 s018.b0265–0266〕で結ばれ、〈数日前に会った〉は語り手自身の想起である〔V01 s015.b0131〕〔V01 s018.b0185〕ので数えない。第一巻の本文に兆しがないので退ける。WW-OE-1003 の依存は上のとおり。
- **Affected atlas, persona, study and model routes:** 累積の地図の WW-X-0302。変更なし。
- **Propagation status:** 縁の内容は変えない。この行を累積の論証の台帳に写し、累積の地図の縁には変更を加えていない。
- **Reviewer and date:** 第三巻の第二段の査読、同定の表の第 34 行（REJECT）を受けた主任の処置。閉じの確認で、WW-R-0902〜0912 に落ちる行はない（この行は C-01 の注により言い方を直した）。2026-12-21。 2026-12-23、WW-CP-01：この縁の旅路の段の意味は、WW-R-9037 が〈共有される過去の中で続く〉に改めた。

### WW-R-0903 — WW-X-0304（続きものの人物）

- **Former version, formulation and boundary:** SAME_REFERENT_CONFIRMED。巨漢、妹、兄弟が第三、第五、第八章で同じ人物。
- **Transition:** PRESERVE。
- **Revised formulation:** 変えない。
- **Decisive evidence:** 第三章で巨漢は「妹が先日、妙な連中に連れ去られたこと」〔V01 s013.b0054〕を語る。第五章で同じ男が「数日前に会った素敵な筋肉をした男」〔V01 s015.b0131〕として現れ、語り手は「妹さんは？」〔V01 s015.b0145〕と問う。第八章で巨漢は妹に「お前、屈強な男達に連れ去られたんじゃなかったのか」〔V01 s018.b0224〕と言う。
- **Competing interpretation disposition:** 同じ型の別の兄妹という読み。人物の側が互いを承認するので、語り手の同定とは独立に立つ。退ける。
- **Affected atlas, persona, study and model routes:** 累積の地図の WW-X-0304。変更なし。
- **Propagation status:** 縁の内容は変えない。この行を累積の論証の台帳に写した。
- **Reviewer and date:** 第 34 行を受けた主任の処置。閉じの確認で落ちる行はない。2026-12-21。

### WW-R-0904 — WW-X-0306（妹の連れ去りと、妹の言う交際）

- **Former version, formulation and boundary:** SAME_EVENT_RETOLD。第三章の連れ去りの話と第八章の妹の説明は同じ出来事。
- **Transition:** PRESERVE。
- **Revised formulation:** 変えない。
- **Decisive evidence:** 第三章で巨漢は「屈強な男たちだったと目撃者から聞いたこと」〔V01 s013.b0055〕を語る。第八章で妹は「ああ、あれは当時付き合ってた彼氏達よ」〔V01 s018.b0225〕と答える。問いと答えは同じ二人の間にある。
- **Competing interpretation disposition:** 別の連れ去りという読み。妹がその問いに直接答えるので退ける。語り手の旅路には依存しない。
- **Affected atlas, persona, study and model routes:** 累積の地図の WW-X-0306。変更なし。
- **Propagation status:** 縁の内容は変えない。この行を累積の論証の台帳に写した。
- **Reviewer and date:** 第 34 行を受けた主任の処置。閉じの確認で落ちる行はない。2026-12-21。

### WW-R-0905 — WW-X-0307（第七章の国と、第八章の〈先日滞在した国〉）

- **Former version, formulation and boundary:** SAME_REFERENT_CONFIRMED。
- **Transition:** PRESERVE。
- **Revised formulation:** 変えない。WW-X-0302 の弱い環であることも変えない。
- **Decisive evidence:** 第七章の国は「どうやらこの国は二つの文化が混ざり合った国のようです」〔V01 s017.b0034〕、「右側には東洋風、左側には西洋風の家屋が立ち並んでいます」〔V01 s017.b0035〕。第八章の語り手は「先日滞在した東西に文化が二分されている国」〔V01 s018.b0007〕と言う。
- **Competing interpretation disposition:** 東西に分かれた別の国という読み。第一巻にそのような別の国はなく、〈先日〉の時の近さも合う。退ける。
- **Affected atlas, persona, study and model routes:** 累積の地図の WW-X-0307。変更なし。
- **Propagation status:** 縁の内容は変えない。この行を累積の論証の台帳に写した。
- **Reviewer and date:** 第 34 行を受けた主任の処置。閉じの確認で落ちる行はない。2026-12-21。

### WW-R-0906 — WW-X-0320（昇格試験の二つの語り）

- **Former version, formulation and boundary:** SAME_EVENT_RETOLD。第一章の語り手の述懐と第九章の合格の日は同じ試験。
- **Transition:** PRESERVE。
- **Revised formulation:** 変えない。
- **Decisive evidence:** 第一章の語り手は「試験に合格できるのは、毎回決まって一人のみ」〔V01 s009.b0304〕と言い、「これは私が魔術試験で実際にやった小汚い手法です」〔V01 s009.b0341〕と自分の受験を語る。第九章で両親は「魔術試験合格おめでとう、イレイナ」〔V01 s019.b0005〕と言い、語り手は「周りがあまりにも弱かったので拍子抜けしてしまったんですよ」〔V01 s019.b0015〕と答える。
- **Competing interpretation disposition:** 第一章の語り手が別の回の試験を語るという読み。第一章の語り手は第一章で名を与えられ〔V01 s009.b0172〕、名の同じ別の受験者の兆しは第一巻にない。退ける。語りの調子の違い（小汚い手法と拍子抜け）は語り直しの変化として残す。
- **Affected atlas, persona, study and model routes:** 累積の地図の WW-X-0320。変更なし。
- **Propagation status:** 縁の内容は変えない。この行を累積の論証の台帳に写した。
- **Reviewer and date:** 第 34 行を受けた主任の処置。閉じの確認で落ちる行はない。2026-12-21。

### WW-R-0907 — WW-X-0322（師）

- **Former version, formulation and boundary:** SAME_REFERENT_CONFIRMED。第一章の〈先生〉とフランは同じ人。
- **Transition:** PRESERVE。
- **Revised formulation:** 変えない。
- **Decisive evidence:** 第一章の語り手は「魔女としての名が先生より」〔V01 s009.b0123〕与えられたと言い、ブローチを「先生と私の思い出でもあります」〔V01 s009.b0231〕と言う。第九章は「フラン先生との出会いでした」〔V01 s019.b0079〕と語り、フランは「あなたは灰の魔女イレイナです」〔V01 s021.b0006〕と魔女名を授ける。第十三章は「フラン先生との修行を経て、私は魔女となったのです」〔V01 s027.b0039〕。第十四章では「お久しぶりです。イレイナ」〔V01 s029.b0286〕と声をかける人が「フラン先生でした」〔V01 s029.b0287〕。第三巻の第十四章も、多くの〈私〉の師匠が同じだと言う〔V03 s032.b0533〕。
- **Competing interpretation disposition:** 師が二人いたという読み。魔女名を授ける場面が一つで、第一巻に別の師はない。退ける。
- **Affected atlas, persona, study and model routes:** 累積の地図の WW-X-0322、WW-SUB-003。変更なし。
- **Propagation status:** 縁の内容は変えない。この行を累積の論証の台帳に写した。
- **Reviewer and date:** 第 34 行を受けた主任の処置。閉じの確認で落ちる行はない。2026-12-21。

### WW-R-0908 — WW-X-0323（名のある七章のイレイナ）

- **Former version, formulation and boundary:** SAME_REFERENT_CONFIRMED。名のある七章の語り手は WW-SUB-001。
- **Transition:** PRESERVE。名の段の意味は WW-R-0901 のとおり。旅路の段の意味も、第一巻の本文の支えで保つ。
- **Revised formulation:** 変えない。
- **Decisive evidence:** 第一章「お名前、イレイナっていうんですね」〔V01 s009.b0172〕、第六章「私、イレイナと申します。旅人です」〔V01 s016.b0031〕、第七章「イレイナです」〔V01 s017.b0008〕、第九章〔V01 s019.b0005〕（WW-R-0906）、第十二章「イレイナです」〔V01 s026.b0063〕、第十三章「イレイナが旅立つことに反対しているのはお父さんだけでしょう？」〔V01 s027.b0059〕、第十四章「イレイナです」〔V01 s029.b0014〕と「灰の魔女です」〔V01 s029.b0018〕。旅路の支えとして、故郷が第七章「平和国ロベッタという国です」〔V01 s017.b0010〕と第十三章「平和国ロベッタから一歩も出たことがない当時の私は」〔V01 s027.b0011〕で合い、第十四章で第一章のサヤを「空を飛んでいたらいきなり女の子に衝突されましたっけ」〔V01 s029.b0157〕と思い出す。
- **Competing interpretation disposition:** 章ごとに別のイレイナという読み。第一巻の章は故郷と師と旅立ちの記憶を互いに引き継ぎ、入れ替わりの兆しがない。WW-OE-1003 の依存は上のとおり。
- **Affected atlas, persona, study and model routes:** 累積の地図の WW-X-0323、WW-SUB-001 の同定の記録。変更なし。
- **Propagation status:** 縁の内容は変えない。この行を累積の論証の台帳に写した。
- **Reviewer and date:** 第 34 行を受けた主任の処置。閉じの確認で落ちる行はない。2026-12-21。 2026-12-23、WW-CP-01：この縁の旅路の段の意味は、WW-R-9037 が〈共有される過去の中で続く〉に改めた。

### WW-R-0909 — WW-X-0324（サヤ）

- **Former version, formulation and boundary:** SAME_REFERENT_CONFIRMED。第一章のサヤと第十四章で思い出されるサヤは同じ人。
- **Transition:** PRESERVE。
- **Revised formulation:** 変えない。
- **Decisive evidence:** 第一章でサヤは「つい数時間前に私と衝突」〔V01 s009.b0152〕した少女で、「ぼく、サヤです」〔V01 s009.b0172〕と名乗る。第十四章の語り手は衝突を思い出し〔V01 s029.b0157〕、「サヤさんのことを思い出して」〔V01 s029.b0160〕と言う。
- **Competing interpretation disposition:** 名の同じ別の少女。衝突という同じ出来事で思い出されるので退ける。
- **Affected atlas, persona, study and model routes:** 累積の地図の WW-X-0324、WW-SUB-002。変更なし。
- **Propagation status:** 縁の内容は変えない。この行を累積の論証の台帳に写した。
- **Reviewer and date:** 第 34 行を受けた主任の処置。閉じの確認で落ちる行はない。2026-12-21。

### WW-R-0910 — WW-X-0325（イレイナの両親）

- **Former version, formulation and boundary:** SAME_REFERENT_CONFIRMED。第九章と第十三章の両親は同じ二人で、第十四章でフランの言う〈イレイナのお母様〉はその母である（第十四章は母だけを支え、父は支えない）。
- **Transition:** PRESERVE。
- **Revised formulation:** 変えない。
- **Decisive evidence:** 第九章で両親は「あなたは私たちの誇りよ」〔V01 s019.b0006〕と言い、語り手は「お父さんの問いに、私は答えました」〔V01 s019.b0014〕と書く。第十三章で「お母さんは特に驚いた様子も見せず」〔V01 s027.b0046〕、母は父だけが旅立ちに反対していると言う〔V01 s027.b0059〕。第十四章でフランは「そしたらイレイナのお母様に」〔V01 s029.b0388〕と語る。
- **Competing interpretation disposition:** 別の両親という読みには足場がない。退ける。
- **Affected atlas, persona, study and model routes:** 累積の地図の WW-X-0325、WW-SUB-025、WW-SUB-026。変更なし。第三巻の WW-X-0944 はこの縁を前提にする。
- **Propagation status:** 縁の内容は変えない。この行を累積の論証の台帳に写した。
- **Reviewer and date:** 第 34 行を受けた主任の処置。閉じの確認で落ちる行はない（この行は C-09 の注により言い方を直した）。2026-12-21。

### WW-R-0911 — WW-X-0326（ニケの冒険譚）

- **Former version, formulation and boundary:** SAME_REFERENT_CONFIRMED。第二、第十三、第十四章に名の出る小説は同じ本。
- **Transition:** PRESERVE。
- **Revised formulation:** 変えない。題の同一は語り手の同定に依存しない。
- **Decisive evidence:** 第二章『ニケの冒険譚』〔V01 s012.b0145〕、第十三章『ニケの冒険譚』〔V01 s027.b0008〕、第十四章『ニケの冒険譚』〔V01 s031.b0003〕と〔V01 s031.b0107〕。
- **Competing interpretation disposition:** 同じ題の別の本。足場がない。退ける。
- **Affected atlas, persona, study and model routes:** 累積の地図の WW-X-0326。変更なし。
- **Propagation status:** 縁の内容は変えない。この行を累積の論証の台帳に写した。
- **Reviewer and date:** 第 34 行を受けた主任の処置。閉じの確認で落ちる行はない。2026-12-21。

### WW-R-0912 — WW-X-0327（ロベッタと、遠い果ての国）

- **Former version, formulation and boundary:** SAME_REFERENT_CONFIRMED。平和国ロベッタと、第十二章の〈遠い遠い果ての国〉は同じ国。
- **Transition:** PRESERVE。
- **Revised formulation:** 変えない。第十二章の語り手がイレイナであること（WW-X-0323）に依存することも変えない。
- **Decisive evidence:** 第七章「平和国ロベッタという国です」〔V01 s017.b0010〕、第九章「なぜ平和国ロベッタなんかに来ていたのか」〔V01 s021.b0012〕、第十三章〔V01 s027.b0011〕、第十四章「平和国ロベッタという──遠い遠い、果ての国です」〔V01 s031.b0109〕。第十二章の語り手は「遠い遠い果ての国から来ました」〔V01 s026.b0061〕と言い、「イレイナです」〔V01 s026.b0063〕と名乗る。
- **Competing interpretation disposition:** 第十二章の〈果ての国〉は別の国という読み。第十四章が同じ句でロベッタを呼ぶので退ける。
- **Affected atlas, persona, study and model routes:** 累積の地図の WW-X-0327。変更なし。
- **Propagation status:** 縁の内容は変えない。この行を累積の論証の台帳に写した。
- **Reviewer and date:** 第 34 行を受けた主任の処置。閉じの確認で落ちる行はない。2026-12-21。

### WW-R-0913 — WW-X-0914 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-0914（第四章の語り手 WW-SUB-154 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い、旅路の段は UNRESOLVED）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段：UNRESOLVED。
- **Decisive evidence:** 「イレイナです。私の名前」〔V03 s014.b0171〕。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。魔女名は第一巻の「灰の魔女です」〔V01 s029.b0018〕とも合う。
- **Competing interpretation disposition:** 同じ名の別人ではなく、同じ名の別の〈私〉という読み。それは名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U04、別冊 B 節の主体の行、E 節、取引記録の第 6 節、別冊 L 節。
- **Propagation status:** 読みと別冊に反映し、累積の地図の縁と論証の台帳に写した。
- **Reviewer and date:** 第三巻の第二段の査読、同定の表の第 8 行、CONFIRM。2026-12-21。

### WW-R-0914 — WW-X-0922 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-0922（第五章の語り手 WW-SUB-161 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い、旅路の段は UNRESOLVED）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段：UNRESOLVED（修行の時期。WW-X-0923 は POSSIBLE）。
- **Decisive evidence:** 「魔女見習いのイレイナ！」〔V03 s017.b0004〕。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。この単位には魔女名の語がなく、名だけによる（閉じの確認 B-02）。
- **Competing interpretation disposition:** 同じ名の別人ではなく、同じ名の別の〈私〉という読み。それは名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U05、別冊 B 節の主体の行、E 節、取引記録の第 6 節、別冊 L 節。
- **Propagation status:** 読みと別冊に反映し、累積の地図の縁と論証の台帳に写した。
- **Reviewer and date:** 第三巻の第二段の査読、第 9 行、CONFIRM。2026-12-21。

### WW-R-0915 — WW-X-0928 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-0928（第六章の語り手 WW-SUB-164 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い、旅路の段は UNRESOLVED）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段：UNRESOLVED。
- **Decisive evidence:** 「私はイレイナ。灰の魔女、イレイナです」〔V03 s018.b0113〕。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。魔女名は第一巻の「灰の魔女です」〔V01 s029.b0018〕とも合う。
- **Competing interpretation disposition:** 同じ名の別人ではなく、同じ名の別の〈私〉という読み。それは名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U06、別冊 B 節の主体の行、E 節、取引記録の第 6 節、別冊 L 節。
- **Propagation status:** 読みと別冊に反映し、累積の地図の縁と論証の台帳に写した。
- **Reviewer and date:** 第三巻の第二段の査読、第 10 行、CONFIRM。2026-12-21。

### WW-R-0916 — WW-X-0943 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-0943（第七章の語り手 WW-SUB-171 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い、旅路の段は UNRESOLVED）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段：UNRESOLVED（WW-X-0942 は POSSIBLE、とても高い）。
- **Decisive evidence:** 「何をしているんですかイレイナ」〔V03 s019.b0158〕。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。この単位には魔女名の語がなく、名だけによる（閉じの確認 B-02）。
- **Competing interpretation disposition:** 同じ名の別人ではなく、同じ名の別の〈私〉という読み。それは名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U07、別冊 B 節の主体の行、E 節、取引記録の第 6 節、別冊 L 節。
- **Propagation status:** 読みと別冊に反映し、累積の地図の縁と論証の台帳に写した。
- **Reviewer and date:** 第三巻の第二段の査読、第 11 行、CONFIRM。2026-12-21。

### WW-R-0917 — WW-X-0960 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-0960（第九章の語り手 WW-SUB-187 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い、旅路の段は UNRESOLVED）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段：UNRESOLVED（WW-X-0961 は POSSIBLE、とても高い）。
- **Decisive evidence:** 「私はイレイナ。灰の魔女、イレイナです。」〔V03 s021.b0008〕。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。魔女名は第一巻の「灰の魔女です」〔V01 s029.b0018〕とも合う。
- **Competing interpretation disposition:** 同じ名の別人ではなく、同じ名の別の〈私〉という読み。それは名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U09、別冊 B 節の主体の行、E 節、取引記録の第 6 節、別冊 L 節。
- **Propagation status:** 読みと別冊に反映し、累積の地図の縁と論証の台帳に写した。
- **Reviewer and date:** 第三巻の第二段の査読、第 12 行、CONFIRM。2026-12-21。

### WW-R-0918 — WW-X-0976 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-0976（第十一章の語り手 WW-SUB-201 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い、旅路の段は UNRESOLVED）。巻の段階で確認の案を取り下げていた。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段：短髪の私の線、WW-X-0998 に依存。
- **Decisive evidence:** 「私、イレイナといいます」〔V03 s025.b0089〕。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。この単位には魔女名の語がなく、名だけによる（閉じの確認 B-02）。
- **Competing interpretation disposition:** 同じ名の別人ではなく、同じ名の別の〈私〉という読み。それは名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U11、別冊 B 節の主体の行、E 節、取引記録の第 6 節、別冊 L 節。
- **Propagation status:** 読みと別冊に反映し、累積の地図の縁と論証の台帳に写した。
- **Reviewer and date:** 第三巻の第二段の査読、第 2 行、CONFIRM（名の段）。2026-12-21。

### WW-R-0919 — WW-X-0990 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-0990（第十三章の語り手 WW-SUB-219 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い、旅路の段は UNRESOLVED）。巻の段階で確認の案を取り下げていた。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段：主人公の私の線、WW-X-0999 に依存。
- **Decisive evidence:** 「協力感謝するぜ。イレイナ」〔V03 s031.b0330〕。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。魔女名は第一巻の「灰の魔女です」〔V01 s029.b0018〕とも合う。
- **Competing interpretation disposition:** 同じ名の別人ではなく、同じ名の別の〈私〉という読み。それは名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U13、別冊 B 節の主体の行、E 節、取引記録の第 6 節、別冊 L 節。
- **Propagation status:** 読みと別冊に反映し、累積の地図の縁と論証の台帳に写した。
- **Reviewer and date:** 第三巻の第二段の査読、第 3 行、CONFIRM（名の段）。2026-12-21。

### WW-R-0920 — WW-X-0997 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-0997（第十四章の語り手 WW-SUB-227 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い、旅路の段は UNRESOLVED）。確認の案を出していなかった。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段：第十四章の中で〈主人公の私〉。
- **Decisive evidence:** 「私の名前はイレイナです。灰の魔女です。旅人です」〔V03 s032.b0069〕。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。魔女名は第一巻の「灰の魔女です」〔V01 s029.b0018〕とも合う。
- **Competing interpretation disposition:** 同じ名の別人ではなく、同じ名の別の〈私〉という読み。それは名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U14、別冊 B 節の主体の行、E 節、取引記録の第 6 節、別冊 L 節。
- **Propagation status:** 読みと別冊に反映し、累積の地図の縁と論証の台帳に写した。
- **Reviewer and date:** 第三巻の第二段の査読、第 4 行、CONFIRM（名の段）。2026-12-21。

### WW-R-0921 — WW-X-0962 を SAME_REFERENT_CONFIRMED にする（発明の種類）

- **Former version, formulation and boundary:** WW-X-0962（第七章の〈物を人に変える魔法〉と第九章で再び使われる魔法）は、SAME_REFERENT の案（査読待ち）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は発明の種類の同一で、二つの章の使い手が同じ〈私〉であることは含まない（WW-X-0942、WW-X-0961 は POSSIBLE、とても高い）。
- **Decisive evidence:** 第七章で語り手は「『物を人に変える魔法』です」〔V03 s019.b0115〕と見せる。第九章の語り手は、かけた魔法の一つを「フラン先生との修行の日々の中で」〔V03 s021.b0332〕作ったものと言い、物に命を与えて人の姿に変える魔法と説明する〔V03 s021.b0362〕。
- **Competing interpretation disposition:** 別の〈私〉が別に作った同じ種類の魔法という読み。種類の同一は変わらないので、この縁の意味の内では退ける必要がない。使い手の同一は開いたまま。
- **Affected atlas, persona, study and model routes:** D 節 U07、U09、E 節、I 節の WW-C-0917、別冊 L 節。
- **Propagation status:** 読みと別冊に反映し、累積の地図の縁と論証の台帳に写した。
- **Reviewer and date:** 第三巻の第二段の査読、同定の表の第 25 行、CONFIRM（発明の種類の同一として）。2026-12-21。

### WW-R-0922 — WW-X-0947 を SAME_EVENT_RETOLD にする

- **Former version, formulation and boundary:** WW-X-0947（第七章の受け手への手紙の中の場面と、語り手の区間の同じ場面）は、SAME_EVENT_RETOLD の案（査読待ち）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_EVENT_RETOLD。一つの章の中の二つの語りで、語り手の旅路に依存しない。
- **Decisive evidence:** 同じ台詞が、ルビの有無だけを違えて二度現れる。「今はもっとすごいものを作ってます。見てくれません？」〔V03 s019.b0013〕、「今はもっとすごいものを作ってます。見てくれません？」〔V03 s019.b0106〕。
- **Competing interpretation disposition:** 似た台詞の二つの場面という読み。前後の台詞も一致するので退ける。
- **Affected atlas, persona, study and model routes:** D 節 U07、別冊 L 節。
- **Propagation status:** 読みと別冊に反映し、累積の地図の縁と論証の台帳に写した。
- **Reviewer and date:** 第三巻の第二段の査読、同定の表の第 27 行、CONFIRM。2026-12-21。

### WW-R-0923 — WW-X-1008 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-1008（第十四章の短髪の私 WW-SUB-228 と WW-SUB-001、名の段）は、査読の後に立てた POSSIBLE_SAME_REFERENT、とても高い、確認の案。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る。旅路の段は WW-X-0998（POSSIBLE、高い）で第十一章の語り手と結ぶ。短髪の私が本物か、夢が記憶から作った偶像か（WW-OE-1002）は決めない。
- **Decisive evidence:** 別れの場面で、短髪の私が「ありがとう。イレイナさん」〔V03 s032.b0567〕と言い、語り手が「どういたしまして。イレイナさん」〔V03 s032.b0569〕と返す。返したのが語り手であることは「と私は返しました」〔V03 s032.b0570〕。短髪の私は王宮の十四人の〈私〉の一人である〔V03 s032.b0190〕。魔女名はこの単位の中で短髪の私に付かないので、名だけによる（WW-R-0901 の改めた定式）。
- **Competing interpretation disposition:** (1) 短髪の私は偶像で指示対象でないという読み。名の段の確認は、名を帯びる者として本文に立つことだけを言うので、この問いを決めずに立つ。短髪の私は自分の意思で国を出る〔V03 s032.b0571〕。(2) 〈イレイナさん〉は〈私〉どうしの戯れの呼び方という読み。同じ名を互いに呼ぶのは名乗りの重なり〔V03 s032.b0069–0070〕と同じ型で、名の共有を示すので退ける。
- **Affected atlas, persona, study and model routes:** D 節 U14、別冊 B 節の第十四章の主体の行、E 節、取引記録の第 6 節、別冊 L 節。
- **Propagation status:** 読みと別冊に反映し、累積の地図の縁と論証の台帳に写した。
- **Reviewer and date:** 第三巻の閉じの確認（WW-X-1008 の処分。取引記録の第 6 節）、CONFIRM（名の段、定式の直しが条件）。2026-12-21。

WW-R-1201 to WW-R-1218 come from the review of WW-MAIN-V04 (WW-TX-0004). WW-R-1201 to 1205 add V04 material to accepted rows of earlier volumes (PRESERVE): the earlier rows, their states and their wording are not edited, and no endpoint is closed. WW-R-1206 to 1214 confirm V04 narrator edges at the name tier, and WW-R-1215 to 1218 confirm four edges at the journey tier that place the narrators of chapters 1 and 6 to 10 on one journey within V04 (architecture section 5.2, rule 2). They change no V01 to V03 edge. WW-R-1206 to 1218 stand in full in section I of the [V04 reading](readings/WW_MAIN_V04_READING.md); the review dispositions are in section 6 of the [transaction record](transactions/WW-TX-0004/WW_TX_0004_TRANSACTION_RECORD.md).

### WW-R-1201 — WW-OE-1003（巻は多くの〈私〉の日記の選集か） に第四巻の資料を足す

- **Former version, formulation and boundary:** WW-OE-1003（巻は多くの〈私〉の日記の選集か）は OPEN。第三巻までの材料による。
- **Transition:** PRESERVE（資料の追記。元の行の状態と文面は変えない）。
- **Revised formulation:** 第四巻では、イレイナでない声（ユーリィ、三人称、ほうき、アムネシア、アヴィリア）の区間が多く、選集の読みは〈多くの語り手の声の選集〉の形に広がる。第七章の日記の題の一致を資料に足す。
- **Decisive evidence:** WW-C-1225、〔V04 s021.b0311〕
- **Competing interpretation disposition:** 依存：第 23 行。昇格と閉じは提案しない。
- **Affected atlas, persona, study and model routes:** WW-OE-1003（巻は多くの〈私〉の日記の選集か）、精読 I 節〈改訂の案〉。
- **Propagation status:** 読みに書き、閉じる段でこの記録に写した。元の行は変えていない。
- **Reviewer and date:** 第四巻の第二段の査読、第 23 行、CONFIRM（R-04 の修正を条件に）。2026-12-21。

### WW-R-1202 — WW-X-0977（魔力のための自己の犠牲） に第四巻の資料を足す

- **Former version, formulation and boundary:** WW-X-0977（魔力のための自己の犠牲）は、第一巻第十二章、第二巻第八章、第三巻第十一章を結ぶ型の縁。
- **Transition:** PRESERVE（資料の追記。元の行の状態と文面は変えない）。
- **Revised formulation:** 第九章のルーデラ（国のために自分の人間性を失う）を変奏に、第十章のエリミア（他人を殺して奪う）を反例に足す。
- **Decisive evidence:** WW-X-1226
- **Competing interpretation disposition:** 依存：第 24 行。昇格と閉じは提案しない。
- **Affected atlas, persona, study and model routes:** WW-X-0977（魔力のための自己の犠牲）、精読 I 節〈改訂の案〉。
- **Propagation status:** 読みに書き、閉じる段でこの記録に写した。元の行は変えていない。
- **Reviewer and date:** 第四巻の第二段の査読、第 24 行、CONFIRM（THEMATIC_ANALOGY、反例として）。2026-12-21。

### WW-R-1203 — WW-OE-0988（灰色の髪の昔の魔女の連鎖） に第四巻の資料を足す

- **Former version, formulation and boundary:** WW-OE-0988（灰色の髪の昔の魔女の連鎖）は OPEN。
- **Transition:** PRESERVE（資料の追記。元の行の状態と文面は変えない）。
- **Revised formulation:** 第二章のボスが若い頃に返り討ちにされた灰色の髪の魔女を、手がかりの一つとして記す。結ばない。
- **Decisive evidence:** WW-X-1206〔V04 s014.b0159–0163〕
- **Competing interpretation disposition:** 依存：第 16 行。〔外部知識の混入の疑い〕。昇格と閉じは提案しない。
- **Affected atlas, persona, study and model routes:** WW-OE-0988（灰色の髪の昔の魔女の連鎖）、精読 I 節〈改訂の案〉。
- **Propagation status:** 読みに書き、閉じる段でこの記録に写した。元の行は変えていない。
- **Reviewer and date:** 第四巻の第二段の査読、第 16 行、KEEP_POSSIBLE（低。結ばない）。2026-12-21。

### WW-R-1204 — WW-OE-1000（サヤが語り手を追うか） に第四巻の資料を足す

- **Former version, formulation and boundary:** WW-OE-1000（サヤが語り手を追うか）は OPEN。
- **Transition:** PRESERVE（資料の追記。元の行の状態と文面は変えない）。
- **Revised formulation:** 第二章の一年後、サヤは試験監督として旅をし、イレイナとの出会いを語る。旅の目的は書かれない。
- **Decisive evidence:** 〔V04 s014.b0194–0197〕
- **Competing interpretation disposition:** 依存：第 15 行。昇格と閉じは提案しない。
- **Affected atlas, persona, study and model routes:** WW-OE-1000（サヤが語り手を追うか）、精読 I 節〈改訂の案〉。
- **Propagation status:** 読みに書き、閉じる段でこの記録に写した。元の行は変えていない。
- **Reviewer and date:** 第四巻の第二段の査読、第 15 行、KEEP_POSSIBLE（WW-X-1205 は中）。2026-12-21。

### WW-R-1205 — 受理済みの性向の縁（同行を断る、金で態度が変わる） に第四巻の資料を足す

- **Former version, formulation and boundary:** 受理済みの性向の縁（同行を断る、金で態度が変わる）は、第三巻までの単位の材料による。
- **Transition:** PRESERVE（資料の追記。元の行の状態と文面は変えない）。
- **Revised formulation:** 第七章で同行を自分から申し出〔V04 s021.b0379〕、第九章と第十章でアムネシアに関わる報酬を受けない。反例として記す。同じ第十章で、記憶を保ったことの得と内情を使った商売を考えること〔V04 s030.b0578–0580〕を並べて記し、金の性向の反例は報酬の受け取りに限る（査読 R-08）。
- **Decisive evidence:** S-RECUR の総合 2.3、2.4、F 節
- **Competing interpretation disposition:** 依存：第 12 行。昇格と閉じは提案しない。
- **Affected atlas, persona, study and model routes:** 受理済みの性向の縁（同行を断る、金で態度が変わる）、精読 I 節〈改訂の案〉。
- **Propagation status:** 読みに書き、閉じる段でこの記録に写した。元の行は変えていない。
- **Reviewer and date:** 第四巻の第二段の査読、査読 R-08、ACCEPTED。2026-12-21。

### WW-R-1206 — WW-X-1201 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-1201（第一章の語り手 WW-SUB-234 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い）。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段は WW-X-1202（WW-R-1218）で別に持つ。既刊の語り手との旅路の段は UNRESOLVED。
- **Decisive evidence:** 同行者の呼びかけ「イレイナさんも忘れないでね」〔V04 s011.b0053〕に、語り手が「当然です」〔V04 s011.b0054〕と応じる。呼ばれた者と語り手が同じであることは応答で決まる。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。この単位に魔女名の語はなく、名だけによる。
- **Competing interpretation disposition:** 名が記録を通して別人に付く型（第七章、WW-X-1218）。ここでは呼ばれているのは記憶を失う側ではなく語り手の側で、同行者が名を知る経路は語り手の毎朝の名乗り（第八章〔V04 s022.b0040〕）に限られるので、呼びかけは実質的に語り手の自己申告の反映である。退ける。同じ名の別の〈私〉という読みは、名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U01〈単位の同定と語り手〉、E 節〈語り手の同定の連鎖〉、別冊 L 節の WW-X-1201、WW-SUB-001 の同定の記録。
- **Propagation status:** 読みと別冊に反映し、閉じる段で累積の地図の縁と論証の台帳の改訂の記録に写した。
- **Reviewer and date:** 第四巻の第二段の査読、〈査読に問うこと〉の第 2 行、CONFIRM（名の段）。2026-12-21。

### WW-R-1207 — WW-X-1203 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-1203（第二章の白丸の語り手 WW-SUB-236 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段：UNRESOLVED（巻の中でも既刊とも結ばれない）。
- **Decisive evidence:** 「申し遅れましたが私、イレイナといいます。灰の魔女イレイナです」〔V04 s012.b0190〕。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕と魔女名「灰の魔女です」〔V01 s029.b0018〕。
- **Competing interpretation disposition:** 名乗ったのが語り手でない者だという読み。名乗りは白丸の区間の地の文の〈私〉の台詞で、同じ章の人形は語り手の姿の物で名乗らない。退ける。
- **Affected atlas, persona, study and model routes:** D 節 U02〈単位の同定〉、E 節、別冊 L 節の WW-X-1203。
- **Propagation status:** 読みと別冊に反映し、閉じる段で累積の地図の縁と論証の台帳の改訂の記録に写した。
- **Reviewer and date:** 第四巻の第二段の査読、第 3 行、CONFIRM。2026-12-21。

### WW-R-1208 — WW-X-1207 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-1207（第三章の語り手 WW-SUB-242 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段：第一巻第一章の滞在との縁 WW-X-1208 は POSSIBLE（中から高）のままで、既刊の語り手との旅路の段は UNRESOLVED。
- **Decisive evidence:** サヤの呼びかけ「イレイナさんは何にします？」〔V04 s015.b0023〕と「イレイナさん、きのこ嫌いなんですか？」〔V04 s015.b0029〕。語り手は注文し、問いに「ええ。大嫌いです」〔V04 s015.b0031〕と応じる。サヤの呼びかけは語り手の名乗りに依らない独立の経路である。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。この単位に魔女名の語はなく、名だけによる。
- **Competing interpretation disposition:** サヤが語り手以外の者を呼ぶという読み。席は二人で、店員は名で呼ばれない。退ける。章の位置（サヤを教える日々）は旅路の段の材料で、名の段には足さない。
- **Affected atlas, persona, study and model routes:** D 節 U03〈単位の同定〉、E 節、別冊 L 節の WW-X-1207。
- **Propagation status:** 読みと別冊に反映し、閉じる段で累積の地図の縁と論証の台帳の改訂の記録に写した。
- **Reviewer and date:** 第四巻の第二段の査読、第 4 行、CONFIRM（名の段）。2026-12-21。

### WW-R-1209 — WW-X-1210 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-1210（第四章の語り手 WW-SUB-244 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段：第八章の語り手との縁 WW-X-1211 は POSSIBLE（中から高）のまま。
- **Decisive evidence:** 「どうも。イレイナです。旅の魔女です」〔V04 s016.b0097〕。ブローチ（魔女であること）は名乗りを支えるだけである。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。この単位に魔女名の語はなく、名だけによる。
- **Competing interpretation disposition:** 同じ名の別の〈私〉という読み。名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U04〈単位の同定〉、E 節、別冊 L 節の WW-X-1210。
- **Propagation status:** 読みと別冊に反映し、閉じる段で累積の地図の縁と論証の台帳の改訂の記録に写した。
- **Reviewer and date:** 第四巻の第二段の査読、第 5 行、CONFIRM。2026-12-21。

### WW-R-1210 — WW-X-1214 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-1214（第六章の語り手 WW-SUB-258 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段は WW-X-1215（WW-R-1215）で別に持つ。
- **Decisive evidence:** 牢でヴィオラに名を問われて「あ、イレイナといいます。旅の魔女です」〔V04 s018.b0105〕。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。この単位に魔女名の語はなく、名だけによる。
- **Competing interpretation disposition:** 同じ名の別の〈私〉という読み。名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U06〈単位の同定〉、E 節、別冊 L 節の WW-X-1214。
- **Propagation status:** 読みと別冊に反映し、閉じる段で累積の地図の縁と論証の台帳の改訂の記録に写した。
- **Reviewer and date:** 第四巻の第二段の査読、第 7 行、CONFIRM。2026-12-21。

### WW-R-1211 — WW-X-1216 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-1216（第七章の白丸の語り手 WW-SUB-265 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段は WW-X-1215（WW-R-1215）と WW-X-1217（WW-R-1216）で別に持つ。
- **Decisive evidence:** 国の外で「本当は私こそが灰の魔女イレイナであることを」〔V04 s021.b0354〕明かし、名を問われて「イレイナです」〔V04 s021.b0385〕と名乗る。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕と魔女名「灰の魔女です」〔V01 s029.b0018〕。
- **Competing interpretation disposition:** 同じ章で〈灰の魔女、イレイナ〉と呼ばれ拘束されたのはアムネシアである（WW-X-1218、NOT_SAME_REFERENT、第 17 行で CONFIRM）。名の一致だけでは決まらないので、決め手は三つが揃うことである。語り手の自己申告〔V04 s021.b0354〕、日記の持ち主として門番の質問に答えること〔V04 s021.b0304〕〔V04 s021.b0311〕、収容所の女性の筆跡が彼女自身の日記と同じに見え、彼女が自分をアムネシアと自覚すること〔V04 s021.b0365〕〔V04 s021.b0366〕。退ける。
- **Affected atlas, persona, study and model routes:** D 節 U07〈単位の同定〉、E 節、別冊 L 節の WW-X-1216 と WW-X-1218。
- **Propagation status:** 読みと別冊に反映し、閉じる段で累積の地図の縁と論証の台帳の改訂の記録に写した。
- **Reviewer and date:** 第四巻の第二段の査読、第 8 行、CONFIRM。2026-12-21。

### WW-R-1212 — WW-X-1219 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-1219（第八章の語り手 WW-SUB-272 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段は WW-X-1217（WW-R-1216）で別に持つ。
- **Decisive evidence:** 朝の名乗り「私は灰の魔女イレイナ。あなたの旅の同行者です」〔V04 s022.b0040〕と、村長への名乗り「灰の魔女イレイナと申します。旅人です」〔V04 s024.b0051〕。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕と魔女名「灰の魔女です」〔V01 s029.b0018〕。
- **Competing interpretation disposition:** 同じ名の別の〈私〉という読み。名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U08〈単位の同定〉、E 節、別冊 L 節の WW-X-1219。
- **Propagation status:** 読みと別冊に反映し、閉じる段で累積の地図の縁と論証の台帳の改訂の記録に写した。
- **Reviewer and date:** 第四巻の第二段の査読、第 9 行、CONFIRM。2026-12-21。

### WW-R-1213 — WW-X-1220 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-1220（第九章の語り手 WW-SUB-277 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い、呼びかけによる）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段は WW-X-1217（WW-R-1216）と WW-X-1224（WW-R-1217）で別に持つ。
- **Decisive evidence:** アムネシアの呼びかけ「イレイナさん……！」〔V04 s025.b0213〕と、ほうきの区間の「イレイナ様より十分すぎる程度に距離をとった」〔V04 s025.b0255〕。章頭の「そう、私です。」〔V04 s025.b0015〕が、星のブローチの魔女の描写を語り手自身に結ぶ。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。この単位に魔女名の語はなく、名だけによる。
- **Competing interpretation disposition:** 呼ぶ二者は独立ではない（どちらも同行の内側）。しかし語り手が呼びかけに応じて行動する（アムネシアを逃がす）ので、呼ばれた者が語り手であることは決まる。同じ名の別の〈私〉という読みは、名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U09〈単位の同定〉、E 節、別冊 L 節の WW-X-1220。
- **Propagation status:** 読みと別冊に反映し、閉じる段で累積の地図の縁と論証の台帳の改訂の記録に写した。
- **Reviewer and date:** 第四巻の第二段の査読、第 10 行、CONFIRM（名の段）。2026-12-21。

### WW-R-1214 — WW-X-1223 を SAME_REFERENT_CONFIRMED（名の段）にする

- **Former version, formulation and boundary:** WW-X-1223（第十章の語り手 WW-SUB-282 と WW-SUB-001）は POSSIBLE_SAME_REFERENT（名の段はとても高い、自己の名乗りによる）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。意味は名の段に限る（WW-R-0901）。旅路の段は WW-X-1217（WW-R-1216）と WW-X-1224（WW-R-1217）で別に持つ。
- **Decisive evidence:** 議会での名乗り「灰の魔女イレイナです。魔女です」〔V04 s028.b0087〕。照合の相手は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕と魔女名「灰の魔女です」〔V01 s029.b0018〕。年（「十八ですが」〔V04 s028.b0093〕）と第三巻第十一章の申告（「今年で十八歳です」〔V03 s025.b0111〕）の一致は、矛盾がないことを示すだけで、同一性を足さない。
- **Competing interpretation disposition:** 同じ名の別の〈私〉という読み。名の段の確認を妨げない。
- **Affected atlas, persona, study and model routes:** D 節 U10〈単位の同定〉、E 節〈既刊との縁〉、別冊 L 節の WW-X-1223。
- **Propagation status:** 読みと別冊に反映し、閉じる段で累積の地図の縁と論証の台帳の改訂の記録に写した。
- **Reviewer and date:** 第四巻の第二段の査読、第 11 行、CONFIRM（年は矛盾のなさを示すだけ）。2026-12-21。

### WW-R-1215 — WW-X-1215 を SAME_REFERENT_CONFIRMED（旅路の段）にする

- **Former version, formulation and boundary:** WW-X-1215（第六章の語り手 WW-SUB-258 と第七章の語り手 WW-SUB-265）は POSSIBLE_SAME_REFERENT（高い）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。旅路の段の縁で、二つの章の語り手は同じ旅の一人である。第六章が第七章の直前であることまでは言わない（〈ここ最近〉、WW-T-1206）。
- **Decisive evidence:** 第六章の語り手は、自分の居る国を「この国はですね、水没街区と呼ばれる場所なんですよー」〔V04 s018.b0111〕と教えられ、「水没街区、ですか……。聞いたことありませんね」〔V04 s018.b0113〕と応じる。第七章の語り手は、門番に最近最後に訪れた国を問われ、「もちろん私のことですので答えられます」〔V04 s021.b0304〕と言って「水没街区です」〔V04 s021.b0304〕と答え、門番は日記と照らして「正解だ」〔V04 s021.b0305〕と言う。語り手自身の記憶と日記の記録の二つが、第六章の旅を第七章の語り手のものとする。
- **Competing interpretation disposition:** 同じ名の別の魔女が同じ所を訪れたという読み。名の段の一致と記憶の一致の両方を偶然とする必要があり、本文に支えがない。退ける。
- **Affected atlas, persona, study and model routes:** D 節 U06 と U07〈単位の同定〉、E 節〈語り手の同定の連鎖〉、F 節の冒頭の (2) の種類の文、別冊 L 節の WW-X-1215。
- **Propagation status:** 読みと別冊に反映し、閉じる段で累積の地図の縁と論証の台帳の改訂の記録に写した。
- **Reviewer and date:** 第四巻の第二段の査読、第 12 行、CONFIRM（候補の POSSIBLE、高いより強い判断。査読 R-13）。2026-12-21。

### WW-R-1216 — WW-X-1217 を SAME_REFERENT_CONFIRMED（旅路の段）にする

- **Former version, formulation and boundary:** WW-X-1217（第七章の語り手 WW-SUB-265 と、第八章 WW-SUB-272、第九章 WW-SUB-277、第十章 WW-SUB-282 の語り手）は POSSIBLE_SAME_REFERENT（高い）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。第七章から第十章の語り手は同じ旅の一人である。第八章と第九章の前後は WW-T-1209（中）のまま。
- **Decisive evidence:** 第七章の語り手がアムネシアに「いいですか？　あなたのこれからの旅路に同行しても」〔V04 s021.b0379〕と申し出る。第八章の語り手は「彼女と行動を共にしてかれこれ一週間になりますが」〔V04 s022.b0045〕と書き、第九章の語り手は「行動を共にして一週間そこそこになりますが」〔V04 s025.b0019〕と書く。同行者は同じ WW-SUB-235 で、目的地も同じエストである。第十章の語り手の側では、エストの門の魔法使いが語り手に「アムネシアの同行者ということでよろしいか」〔V04 s028.b0055〕と問う。同じ同行者を連れて目的地に着いたのが第十章の語り手であることを、第十章の語り手の地の文の中の場面が示す。第十章で記憶の戻ったアムネシアは「イレイナさんに、会ったことを。」〔V04 s030.b0402〕思い出すが、これはアムネシアの区間の文で、名による支えにとどまる。第九章と第十章の直接の結び目は WW-R-1217。
- **Competing interpretation disposition:** 章の間で別の旅人が同行者を引き継いだという読み。語り手は毎朝、自分を同行者として名乗り直し〔V04 s022.b0040〕、日数と目的地が切れずに続き、引き継ぎの兆しはない。退ける。
- **Affected atlas, persona, study and model routes:** D 節 U07〜U10〈単位の同定〉、E 節、F 節の (2) の種類の文、別冊 L 節の WW-X-1217。
- **Propagation status:** 読みと別冊に反映し、閉じる段で累積の地図の縁と論証の台帳の改訂の記録に写した。
- **Reviewer and date:** 第四巻の第二段の査読、第 12 行、CONFIRM（査読 R-13）。2026-12-21。 2026-12-23、WW-CP-01：前後の見立ての強さは WW-R-9051 が落とした。

### WW-R-1217 — WW-X-1224 を SAME_REFERENT_CONFIRMED（旅路の段）にする

- **Former version, formulation and boundary:** WW-X-1224（第九章の語り手 WW-SUB-277 と第十章の語り手 WW-SUB-282）は POSSIBLE_SAME_REFERENT（高い）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。第十章の語り手は、第九章の凍結を自分の経験として持つ。
- **Decisive evidence:** 第九章の語り手は「何なら私も氷漬けになっていたんですけど。」〔V04 s027.b0061〕と書く。第十章の語り手はほうきに「私が凍っていた間に何があったか、教えてもらえますか」〔V04 s030.b0104〕と尋ね、議会場で使う解けない氷を「街を覆っていたものを真似て作り出した代物でした。」〔V04 s030.b0460〕と書く。
- **Competing interpretation disposition:** 同じ街で凍った別の旅人が第十章の語り手だという読み。同行者、ほうき、目的地が同じで、本文に支えがない。退ける。
- **Affected atlas, persona, study and model routes:** D 節 U09 と U10〈単位の同定〉、E 節、F 節〈変わったことと原因〉、別冊 L 節の WW-X-1224。
- **Propagation status:** 読みと別冊に反映し、閉じる段で累積の地図の縁と論証の台帳の改訂の記録に写した。
- **Reviewer and date:** 第四巻の第二段の査読、第 12 行、CONFIRM（査読 R-13）。2026-12-21。

### WW-R-1218 — WW-X-1202 を SAME_REFERENT_CONFIRMED（旅路の段）にする

- **Former version, formulation and boundary:** WW-X-1202（第一章の語り手 WW-SUB-234 と第七章〜第十章の語り手 WW-SUB-265、272、277、282）は POSSIBLE_SAME_REFERENT（高い）。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。第一章の語り手は第七章〜第十章と同じ旅の一人で、第一章の場面は第七章の出会いと第十章の記憶の回復の間にある。第一章と第八章、第九章の前後は確定しない（WW-T-1201 の未決の部分）。季節の緊張（WW-OE-1203）は時の位置の問いで、同一性を揺るがさない。
- **Decisive evidence:** 第一章の同行者は「彼女の名前は、アムネシア。」〔V04 s011.b0046〕で、白いローブ、白く短い髪とカチューシャ〔V04 s011.b0047–0048〕、記憶を失う呪い〔V04 s011.b0050〕を持ち、語り手を「イレイナさんも忘れないでね」〔V04 s011.b0053〕と名で呼ぶ。第七章で同行者が語り手を名で呼ぶのは、真相を明かした後の「よろしくね、イレイナさん」〔V04 s021.b0386〕からである。第十章で呪いは断頭台で解かれ（「呪いを解くのです」〔V04 s028.b0207〕）、記憶の戻ったアムネシアは「イレイナさんに、会ったことを。」〔V04 s030.b0402〕思い出す。
- **Competing interpretation disposition:** 第一章は別の二人の場面だという読み。同行者の名、外見、呪いがすべて第七章以下の人物と合い、本文に別の組の兆しがない。第一章の場面が第七章より前だという読み。同行者が語り手を名で呼ぶことは第七章の解決の後でしか起こらないので退ける。第十章の後だという読み。呪いが第一章でまだ続いているので退ける。
- **Affected atlas, persona, study and model routes:** D 節 U01〈単位の同定〉、C 節〈単位の間の関係〉、E 節〈単位の並びと枠〉〈語り手の同定の連鎖〉、F 節の (2) の種類の文、別冊 L 節の WW-X-1202。
- **Propagation status:** 読みと別冊に反映し、閉じる段で累積の地図の縁と論証の台帳の改訂の記録に写した。
- **Reviewer and date:** 第四巻の第二段の査読、第 12 行、CONFIRM（査読 R-13。確定の範囲は同じ旅人の一本の線まで）。2026-12-21。

WW-R-1501 to WW-R-1525 come from WW-MAIN-V05 (WW-TX-0005). WW-R-1501 to 1506 add V05 material to accepted rows of earlier volumes (PRESERVE): the earlier rows, their states and their wording are not edited, and no endpoint is closed. WW-R-1507 to 1511 confirm V05 narrator edges at the name tier. WW-R-1512 and 1513 confirm two edges at the journey tier, each limited to a pair of chapters within V05. WW-R-1514 to 1523 and 1525 confirm edges between persons (WW-R-1518: one map), and WW-R-1524 confirms the writer of the second letter only (architecture section 5.2, rule 2). They change no edge of V01 to V04. The edges are in [part 2 of the atlas](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md); WW-R-1507 to 1525 stand in full in section I of the [V05 reading](readings/WW_MAIN_V05_READING.md); the review dispositions are in section 6 of the [transaction record](transactions/WW-TX-0005/WW_TX_0005_TRANSACTION_RECORD.md).

### WW-R-1501 — WW-X-0993（星屑と夜闇の名の交差） に第五巻の資料を足す

- **Former version, formulation and boundary:** WW-X-0993（星屑と夜闇の名の交差）。型の縁。第三巻では交差が偶然か意図か決まらない。
- **Transition:** PRESERVE（資料の追記。元の行の状態と文面は変えない）。
- **Revised formulation:** 第三巻では交差が偶然か意図か決まらなかった。名付けた師匠の意図が、シーラの推測と師匠の照れを通して示されたことを足す。
- **Decisive evidence:** WW-X-1520、〔V05 s019.b0050–0054〕
- **Competing interpretation disposition:** 依存：第 20、21 行。昇格と閉じは提案しない。
- **Affected atlas, persona, study and model routes:** WW-X-0993（星屑と夜闇の名の交差）、精読 I 節〈改訂の案（WW-R）〉。
- **Propagation status:** 読みに書き、閉じる段でこの記録に写した。元の行は変えていない。
- **Reviewer and date:** 独立の査読は、この案を〈査読に問うこと〉の独立の行としては受けていない。依存する縁の行の処分（第 20、21 行）だけがある。2026-12-23。

### WW-R-1502 — WW-OE-0306（サヤの妹はなぜ先に帰ったか） に第五巻の資料を足す

- **Former version, formulation and boundary:** WW-OE-0306（サヤの妹はなぜ先に帰ったか）。OPEN。第一巻の材料による。
- **Transition:** PRESERVE（資料の追記。元の行の状態と文面は変えない）。
- **Revised formulation:** シーラの説明（二人を離して修行させるため）と、語り手の第九章の推量（愛想を尽かしたか）を足す。妹自身の理由は示されず、OPEN のまま。
- **Decisive evidence:** 〔V05 s029.b0438–0442〕
- **Competing interpretation disposition:** 依存：第 28 行。昇格と閉じは提案しない。
- **Affected atlas, persona, study and model routes:** WW-OE-0306（サヤの妹はなぜ先に帰ったか）、精読 I 節〈改訂の案（WW-R）〉。
- **Propagation status:** 読みに書き、閉じる段でこの記録に写した。元の行は変えていない。
- **Reviewer and date:** 独立の査読は、この案を〈査読に問うこと〉の独立の行としては受けていない。依存する縁の行の処分（第 28 行）だけがある。2026-12-23。

### WW-R-1503 — WW-OE-0988 と WW-OE-0466（師匠、ニケ、母の同一） に第五巻の資料を足す

- **Former version, formulation and boundary:** WW-OE-0988 と WW-OE-0466（師匠、ニケ、母の同一）。どちらも OPEN。第一巻と第三巻の材料と、WW-R-1203 が WW-OE-0988 に足した第四巻の材料による。
- **Transition:** PRESERVE（資料の追記。元の行の状態と文面は変えない）。
- **Revised formulation:** 第四章の娘の文、第三巻の手紙の受け手を経る道筋（WW-X-1518 から WW-X-0944）、第九章のフランの問いと母の傍点を足す。閉じない。作者との縁と母との縁の強さを分ける。
- **Decisive evidence:** WW-X-1518、WW-X-1559、WW-X-1560。
- **Competing interpretation disposition:** 依存：第 23、31、32 行。〔外部知識の混入の疑い〕昇格と閉じは提案しない。
- **Affected atlas, persona, study and model routes:** WW-OE-0988 と WW-OE-0466（師匠、ニケ、母の同一）、精読 I 節〈改訂の案（WW-R）〉。
- **Propagation status:** 読みに書き、閉じる段でこの記録に写した。元の行は変えていない。
- **Reviewer and date:** 独立の査読は、この案を〈査読に問うこと〉の独立の行としては受けていない。依存する縁の行の処分（第 23、31、32 行）だけがある。2026-12-23。 2026-12-23 の追記：1518 と 1560 の強さは WW-R-9063 が中から高に下げた。

### WW-R-1504 — WW-OE-0491（母のもとに帰るのはいつか） に第五巻の資料を足す

- **Former version, formulation and boundary:** WW-OE-0491（母のもとに帰るのはいつか）。OPEN。第一巻の材料による。
- **Transition:** PRESERVE（資料の追記。元の行の状態と文面は変えない）。
- **Revised formulation:** フランの二度目の頼みと、いずれという返事を足す。OPEN のまま。
- **Decisive evidence:** 〔V05 s029.b0531–0534〕、WW-X-1562。
- **Competing interpretation disposition:** 依存：第 5 行。昇格と閉じは提案しない。
- **Affected atlas, persona, study and model routes:** WW-OE-0491（母のもとに帰るのはいつか）、精読 I 節〈改訂の案（WW-R）〉。
- **Propagation status:** 読みに書き、閉じる段でこの記録に写した。元の行は変えていない。
- **Reviewer and date:** 独立の査読は、この案を〈査読に問うこと〉の独立の行としては受けていない。依存する縁の行の処分（第 5 行）だけがある。2026-12-23。

### WW-R-1505 — WW-OE-1003（巻は多くの〈私〉の日記の選集か） に第五巻の資料を足す

- **Former version, formulation and boundary:** WW-OE-1003（巻は多くの〈私〉の日記の選集か）。OPEN。第三巻の材料と、WW-R-1201 が足した第四巻の材料による。
- **Transition:** PRESERVE（資料の追記。元の行の状態と文面は変えない）。
- **Revised formulation:** 語り手がフランとサヤと姉妹に替わる章があることを足す。イレイナの日記の選集という形では、これらの章を置けない。第八章では日記が読み聞かせの典拠として使われる。
- **Decisive evidence:** WW-C-1508、WW-C-1514、〔V05 s025.b0258〕
- **Competing interpretation disposition:** 依存：第 38 行。昇格と閉じは提案しない。
- **Affected atlas, persona, study and model routes:** WW-OE-1003（巻は多くの〈私〉の日記の選集か）、精読 I 節〈改訂の案（WW-R）〉。
- **Propagation status:** 読みに書き、閉じる段でこの記録に写した。元の行は変えていない。
- **Reviewer and date:** 独立の査読は、この案を〈査読に問うこと〉の独立の行としては受けていない。依存する縁の行の処分（第 38 行）だけがある。2026-12-23。

### WW-R-1506 — WW-OE-1262（アムネシアの新しい故郷と約束の手紙） に第五巻の資料を足す

- **Former version, formulation and boundary:** WW-OE-1262（アムネシアの新しい故郷と約束の手紙）。OPEN。第四巻の材料による。
- **Transition:** PRESERVE（資料の追記。元の行の状態と文面は変えない）。
- **Revised formulation:** 姉妹が第六章に再び現れるが、故郷も手紙も言われない。OPEN のまま。
- **Decisive evidence:** 〔V05 s021.b0013–0016〕
- **Competing interpretation disposition:** 依存：第 24 行。昇格と閉じは提案しない。
- **Affected atlas, persona, study and model routes:** WW-OE-1262（アムネシアの新しい故郷と約束の手紙）、精読 I 節〈改訂の案（WW-R）〉。
- **Propagation status:** 読みに書き、閉じる段でこの記録に写した。元の行は変えていない。
- **Reviewer and date:** 独立の査読は、この案を〈査読に問うこと〉の独立の行としては受けていない。依存する縁の行の処分（第 24 行）だけがある。2026-12-23。

### WW-R-1507 — WW-X-1501 を SAME_REFERENT_CONFIRMED にする（名）

- **Former version, formulation and boundary:** WW-X-1501（第一章の語り手 WW-SUB-293 と WW-SUB-001）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。名の段だけの確認で、旅路の段の意味を持たない（WW-R-0901）。
- **Decisive evidence:** 聞き手が「イレイナ。早く早く！」〔V05 s011.b0046〕と急かし、語り手が「はいはい」〔V05 s011.b0047〕と応じて日記を読み始める。語り手は自分を「そう、私です。」〔V05 s011.b0015〕と〈私〉に折り返している。相手の側は第一巻の名乗り「イレイナです」〔V01 s017.b0008〕。
- **Competing interpretation disposition:** 呼ばれたのが語り手でないという読み。返事をして読み始めるのが語り手なので退ける。同じ名の別の〈私〉という読みは、名の段の確認を妨げない。旅路の問いとして残る。
- **Affected atlas, persona, study and model routes:** D_U01、E 節、別冊 L。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 1 行、CONFIRM。2026-12-22。

### WW-R-1508 — WW-X-1506 を SAME_REFERENT_CONFIRMED にする（名）

- **Former version, formulation and boundary:** WW-X-1506（第二章の語り手 WW-SUB-295 と WW-SUB-001）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。名の段だけの確認で、旅路の段の意味を持たない（WW-R-0901）。
- **Decisive evidence:** 本人の名乗り「私イレイナといいます」〔V05 s012.b0142〕。相手の側は「イレイナです」〔V01 s017.b0008〕。
- **Competing interpretation disposition:** 同じ名の別の〈私〉という読みは、名の段の確認を妨げない。旅路の問いとして残る。
- **Affected atlas, persona, study and model routes:** D_U02、E 節、別冊 L。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 2 行、CONFIRM。2026-12-22。

### WW-R-1509 — WW-X-1509 を SAME_REFERENT_CONFIRMED にする（名、魔女名）

- **Former version, formulation and boundary:** WW-X-1509（第三章の語り手 WW-SUB-302 と WW-SUB-001）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。名の段だけの確認で、旅路の段の意味を持たない（WW-R-0901）。
- **Decisive evidence:** 号外の題が「灰の魔女イレイナ」〔V05 s013.b0103〕を挙げ、語り手本人が「私の写真まで添付されている始末」〔V05 s013.b0105〕と自分のこととして受ける。元国王は本人を見て「君が灰の魔女君だね」〔V05 s013.b0164〕と呼ぶ。相手の側は「イレイナです」〔V01 s017.b0008〕と「灰の魔女です」〔V01 s029.b0018〕。
- **Competing interpretation disposition:** 記録を通して名が別人に付く型（受理済みの WW-X-1218）。本人が読み、写真があり、対面でも呼ばれるので退ける。同じ名の別の〈私〉という読みは、名の段の確認を妨げない。旅路の問いとして残る。
- **Affected atlas, persona, study and model routes:** D_U03、E 節、別冊 L。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 3 行、CONFIRM。2026-12-22。

### WW-R-1510 — WW-X-1538 を SAME_REFERENT_CONFIRMED にする（名、魔女名）

- **Former version, formulation and boundary:** WW-X-1538（第八章の語り手 WW-SUB-327 と WW-SUB-001）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。名の段だけの確認で、旅路の段の意味を持たない（WW-R-0901）。
- **Decisive evidence:** 本人の名乗り「イレイナといいます。灰の魔女です」〔V05 s025.b0127〕。相手の側は「イレイナです」〔V01 s017.b0008〕と「灰の魔女です」〔V01 s029.b0018〕。
- **Competing interpretation disposition:** 捕まった時に名乗った偽名という読み。その後も同じ名で呼ばれて応じ、偽ったと読ませる記述がないので退ける。同じ名の別の〈私〉という読みは、名の段の確認を妨げない。旅路の問いとして残る。
- **Affected atlas, persona, study and model routes:** D_U08、E 節、別冊 L。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 4 行、CONFIRM。2026-12-22。

### WW-R-1511 — WW-X-1550 を SAME_REFERENT_CONFIRMED にする（名）

- **Former version, formulation and boundary:** WW-X-1550（第九章の白丸の区間の語り手 WW-SUB-334 と WW-SUB-001）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。名の段だけの確認で、旅路の段の意味を持たない（WW-R-0901）。
- **Decisive evidence:** 本人の想起「私の名前はイレイナで。」〔V05 s027.b0218〕。相手の側は「イレイナです」〔V01 s017.b0008〕。
- **Competing interpretation disposition:** 入れ替わりの間は名が身体に付くという読み。名を言うのは意識の側で、サヤの姿の語り手をサヤが名で呼ぶ〔V05 s029.b0048〕ので退ける。同じ名の別の〈私〉という読みは、名の段の確認を妨げない。旅路の問いとして残る。
- **Affected atlas, persona, study and model routes:** D_U09、E 節、別冊 L。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 5 行、CONFIRM。2026-12-22。

### WW-R-1512 — WW-X-1510 を SAME_REFERENT_CONFIRMED にする（旅路（二つの章の間だけ））

- **Former version, formulation and boundary:** WW-X-1510（第二章の語り手 WW-SUB-295 と第三章の語り手 WW-SUB-302）は POSSIBLE_SAME_REFERENT、高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。確認は二つの章の間に限り、ほかの章へ広げない。
- **Decisive evidence:** 第二章の語り手は、誤配の恋文を「手癖が悪いのでこれをすぐに開封しました」〔V05 s012.b0292〕と書く。第三章の語り手は、同じ封筒について「クチナシさんに調べてもらうように頼んだような気がします」〔V05 s013.b0337〕と思い出し、章の初めに「城下街フリージア滞在三日目」〔V05 s013.b0003〕と数える。
- **Competing interpretation disposition:** 同じ街に来た別の〈私〉という読み。手紙を受け取り、預けたことを自分の記憶として言うので残らない。ほかの章へは広げない。
- **Affected atlas, persona, study and model routes:** D_U03、C 節、E 節、別冊 L。依る行は WW-T-1503。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 10 行、CONFIRM。2026-12-22。

### WW-R-1513 — WW-X-1539 を SAME_REFERENT_CONFIRMED にする（旅路（二つの章の間だけ））

- **Former version, formulation and boundary:** WW-X-1539（第一章の語り手 WW-SUB-293 と第八章の語り手 WW-SUB-327）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。確認は二つの章の間に限り、ほかの章へ広げない。
- **Decisive evidence:** 第一章の語り手は、日記の分は「ほとんど語り尽くしてしまったようでした」〔V05 s011.b0035〕と書く。第八章の語り手は、同じ聞き手に日記を読み聞かせた末に「ほとんど彼女に語り尽くしてしまっていました」〔V05 s025.b0372〕と書く。読み聞かせは「旅の最中につけてきた日記を朗読する」〔V05 s025.b0258〕習いである。
- **Competing interpretation disposition:** 聞き手が別人なら縁は成り立たないという読みは、WW-X-1505 の確認で退く。別の〈私〉が同じ家で同じ人に語ったという読みには、本文の支えがない。第一章の夜が滞在の中か再訪か（WW-T-1502）は、どちらでも縁を変えないので、開いたまま残す。
- **Affected atlas, persona, study and model routes:** D_U01、D_U08、E 節、別冊 L。依る行は WW-X-1502 の別の道筋、WW-T-1512。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 13 行、CONFIRM。2026-12-22。

### WW-R-1514 — WW-X-1505 を SAME_REFERENT_CONFIRMED にする（人）

- **Former version, formulation and boundary:** WW-X-1505（第一章の聞き手 WW-SUB-294 と第八章のアネモネ WW-SUB-328）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 第八章で本人が「私の名前はアネモネ」〔V05 s025.b0126〕と名乗り、紅葉と黄葉の中の古い家を「ここが私の家かも」〔V05 s025.b0184〕と言う。第一章の聞き手は「アネモネさん」〔V05 s011.b0057〕と呼ばれ、同じ景色の古民家〔V05 s011.b0004–0005〕で、断定に「当然かも」〔V05 s011.b0043〕と付ける。
- **Competing interpretation disposition:** 同じ名と外見の別人という読み。家、夜の習い、語り尽くした日記まで揃うので残らない。呼び捨てと〈さん〉の差〔V05 s011.b0046〕〔V05 s025.b0584〕は、仲と時の差で、人の別を示さない。名だけ、口癖だけなら確認しない。名が本名かは別の問いとして残る（WW-K-1525）。
- **Affected atlas, persona, study and model routes:** D_U01、D_U08、E 節、F 節、別冊 L。依る行は WW-C-1523。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 16 行、CONFIRM。2026-12-22。

### WW-R-1515 — WW-X-1514 を SAME_REFERENT_CONFIRMED にする（名、魔女名）

- **Former version, formulation and boundary:** WW-X-1514（第四章の語り手と WW-SUB-003（フラン））は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 本人の名乗り「私の名前はフランです」〔V05 s017.b0247〕と、師匠が授ける「だから星屑の魔女ね」〔V05 s019.b0042〕。相手の側では、第一巻のフランが自分を「星屑の魔女があなたを正式な魔女として認めます」〔V01 s019.b0319〕と言う。
- **Competing interpretation disposition:** なし。弟子がイレイナであること〔V05 s015.b0025〕も合う。
- **Affected atlas, persona, study and model routes:** D_U04、E 節、F 節、別冊 L。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 20 行、CONFIRM。2026-12-22。

### WW-R-1516 — WW-X-1522 を SAME_REFERENT_CONFIRMED にする（名と旅路）

- **Former version, formulation and boundary:** WW-X-1522（第六章のアムネシアと WW-SUB-235）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 第六章の語り手は「わたしの名前はアムネシ──」〔V05 s021.b0225〕と名乗りかけ、一か月前を「確かイレイナさんと出会う直前のことだった」〔V05 s021.b0303〕と日記から思い出す。第四巻では「この国出身のアムネシアという者」〔V04 s028.b0049〕と名乗る。
- **Competing interpretation disposition:** なし。〈私〉が複数いるという対抗は、姉妹の側には本文にない。
- **Affected atlas, persona, study and model routes:** D_U06、E 節、F 節、別冊 L。依る行は WW-T-1506。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 24 行、CONFIRM。2026-12-22。

### WW-R-1517 — WW-X-1523 を SAME_REFERENT_CONFIRMED にする（名と旅路）

- **Former version, formulation and boundary:** WW-X-1523（第六章のアヴィリアと WW-SUB-283）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 第六章の本人の言「アヴィリアという名前があるのです」〔V05 s021.b0171〕と、第四巻の本人の名乗り「わたしの名前はアヴィリア」〔V04 s030.b0004〕、「アムネシアはわたしの姉に当たります」〔V04 s030.b0006〕。
- **Competing interpretation disposition:** なし。姉との組〔V05 s021.b0013〕〔V05 s021.b0015〕も合う。
- **Affected atlas, persona, study and model routes:** D_U06、E 節、F 節、別冊 L。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 24 行、CONFIRM。2026-12-22。

### WW-R-1518 — WW-X-1524 を SAME_REFERENT_CONFIRMED にする（物）

- **Former version, formulation and boundary:** WW-X-1524（ショコラの渡した地図と第四巻第九章の地図）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 渡した本人が「『このへん！』と書いた地図を渡したら彼女、とっても喜んでくれましたわ」〔V05 s021.b0250〕と言う。第四巻の持ち主アムネシアは「『このへん！』って丸印してあるじゃん？」〔V04 s025.b0008〕と言う。
- **Competing interpretation disposition:** 同じ語を書いた別の地図という読み。同じ人が、同じ目的地エストへ、同じ頃〔V05 s021.b0303〕に持つので残らない。渡した経緯は、ショコラの話をアヴィリアが要約した伝聞のままである。
- **Affected atlas, persona, study and model routes:** D_U06、E 節、G 節、別冊 L。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 25 行、CONFIRM。2026-12-22。

### WW-R-1519 — WW-X-1525 を SAME_REFERENT_CONFIRMED にする（名と旅路）

- **Former version, formulation and boundary:** WW-X-1525（第六章のショコラとロザミアと WW-SUB-066、WW-SUB-065）は POSSIBLE_SAME_REFERENT、高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 第六章の本人の名乗り「わたくしの名はショコラですわ」〔V05 s021.b0175〕と「私の名はロザミアという」〔V05 s021.b0222〕。第二巻の本人の名乗り「私はショコラ」〔V02 s014.b0194〕と「ロザミアだ」〔V02 s014.b0159〕。
- **Competing interpretation disposition:** 同名の別の夫婦という読み。王女の身分〔V05 s023.b0018〕〔V02 s014.b0194〕、夫婦の仲〔V05 s021.b0315〕〔V02 s014.b0340〕、国の決まり〔V05 s021.b0318〕〔V02 s016.b0062〕が揃うので残らない。あとがきの言は数えない。
- **Affected atlas, persona, study and model routes:** D_U06、E 節、別冊 L。依る行は WW-T-1507、WW-F-0606。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 26 行、CONFIRM。2026-12-22。

### WW-R-1520 — WW-X-1553 を SAME_REFERENT_CONFIRMED にする（名と旅路）

- **Former version, formulation and boundary:** WW-X-1553（第九章のサヤと WW-SUB-002）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 第九章の本人の名乗り「ぼくです。サヤです。」〔V05 s027.b0012〕と、第一巻の本人の名乗り「ぼく、サヤです」〔V01 s009.b0172〕。
- **Competing interpretation disposition:** 同名の別人という読み。師匠シーラ〔V05 s029.b0273〕〔V03 s031.b0408〕と、妹に置いて行かれた件〔V05 s029.b0431〕〔V01 s009.b0287〕が揃うので残らない。〈私〉ごとのサヤという問いは、語り手の旅路の段（WW-X-1551）に残る。
- **Affected atlas, persona, study and model routes:** D_U09、E 節、F 節、別冊 L。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 27 行、CONFIRM。2026-12-22。

### WW-R-1521 — WW-X-1554 を SAME_REFERENT_CONFIRMED にする（人）

- **Former version, formulation and boundary:** WW-X-1554（ミナ WW-SUB-335 と第一巻第一章のサヤの妹）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** ミナ本人が「私が姉さんを置いていったあと魔法を教えた」〔V05 s029.b0431〕と言う。第一巻のサヤは妹について「そしてあの子だけ先に帰りました」〔V01 s009.b0287〕と言う。第一巻では妹本人の言葉はなく、姉の言だけである。
- **Competing interpretation disposition:** 妹が二人いたという読みには、本文の材料がない。第一巻第十章のミナ（WW-SUB-029）は、村の男の娘で姉も東国の出身もなく、名が同じだけの別の人とする。 追記 — WW-CP-01（2026-12-23、WW-R-9089）：第一巻のミナに姉や東国の出身がないとは書かれていない。書かれないだけである（WW-R-9089）。
- **Affected atlas, persona, study and model routes:** D_U09、E 節、F 節、別冊 L。依る行は WW-OE-0306。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 28 行、CONFIRM。2026-12-22。

### WW-R-1522 — WW-X-1555 を SAME_REFERENT_CONFIRMED にする（名と旅路）

- **Former version, formulation and boundary:** WW-X-1555（第九章のシーラと WW-SUB-220）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 第九章の語り手が、本人を前に「金色の魔女を──シーラさんを見つめ」〔V05 s029.b0273〕と名を書く。第四章の地の文は「夜闇の魔女シーラ」〔V05 s015.b0011〕、第三巻の本人は「あたしはシーラ」〔V03 s029.b0036〕と名乗る。
- **Competing interpretation disposition:** なし。サヤの師匠であること〔V05 s015.b0023〕〔V05 s029.b0273〕と、フランとの姉妹弟子の関係〔V05 s029.b0421〕も合う。煙管は根拠に数えない。
- **Affected atlas, persona, study and model routes:** D_U09、E 節、F 節、別冊 L。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 29 行、CONFIRM。2026-12-22。

### WW-R-1523 — WW-X-1556 を SAME_REFERENT_CONFIRMED にする（名と旅路）

- **Former version, formulation and boundary:** WW-X-1556（第九章のフランと WW-SUB-003）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 第九章の語り手が「黒髪の魔女を──フラン先生を見つめていました」〔V05 s029.b0274〕と書き、本人は「私の師匠の話は、もうしましたよね、イレイナ」〔V05 s029.b0478〕と言う。第四章の本人の名乗りは「私の名前はフランです」〔V05 s017.b0247〕。
- **Competing interpretation disposition:** なし。姉妹弟子の関係〔V05 s029.b0421〕も合う。
- **Affected atlas, persona, study and model routes:** D_U09、E 節、F 節、別冊 L。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 29 行、CONFIRM。2026-12-22。

### WW-R-1524 — WW-X-1511 を SAME_REFERENT_CONFIRMED にする（人（二通目だけ））

- **Former version, formulation and boundary:** WW-X-1511（第二章の二通目の恋文の書き手 WW-SUB-299 と王女プルメリア WW-SUB-301）は POSSIBLE_SAME_REFERENT、高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。二通目に限る。
- **Decisive evidence:** 王女本人が、語り手の読み上げる手紙を「それ私の手紙じゃないの！」〔V05 s013.b0374〕と叫ぶ。読み上げた「わたくしの心はぽっかりと穴が開いてしまって」〔V05 s013.b0373〕は、第二章の二通目の「わたくしの心はぽっかりと穴が開いてしまって」〔V05 s012.b0293〕と同じ文である。二通目として写される文は、寂しさを言う前半も〔V05 s013.b0371〕、心を埋めてと願う後半も〔V05 s013.b0373〕、すべて第三章の朗読に現れる。違うのはダッシュの置き方と、第三章の朗読のほうが長く、前と間と後に第二章の写さない文をもつことである〔V05 s013.b0369〕〔V05 s013.b0371〕〔V05 s013.b0376〕〔V05 s013.b0383〕（WW-OE-1513）。
- **Competing interpretation disposition:** 写しか代筆という読み。本人が自分の手紙と認めるので残らない。一通目（攫ってほしいという頼み〔V05 s012.b0114〕）には本人の承認がなく、語り手の推量〔V05 s013.b0418〕だけなので、確認に含めず POSSIBLE、高いのままにする。
- **Affected atlas, persona, study and model routes:** D_U02、D_U03、別冊 L。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 18 行、該当の部分に CONFIRM。2026-12-22。

### WW-R-1525 — WW-X-1515 を SAME_REFERENT_CONFIRMED にする（名と旅路）

- **Former version, formulation and boundary:** WW-X-1515（第四章のシーラと第三巻第十三章のシーラ WW-SUB-220）は POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。
- **Decisive evidence:** 第四章の地の文「夜闇の魔女シーラ」〔V05 s015.b0011〕と、本人の「あたしもあんたの弟子に会ったぜ」〔V05 s015.b0027〕。第三巻の本人の名乗り「あたしはシーラ」〔V03 s029.b0036〕と、語り手の書く名刺の「夜闇の魔女シーラ」〔V03 s031.b0078〕。
- **Competing interpretation disposition:** 同名の別人という読み。魔女名と、弟子がサヤであること〔V05 s015.b0023〕〔V03 s031.b0408〕が合うので残らない。弟子に会ったという話が第三巻第十三章の出会いの語り直しであること（WW-X-1516）は、場所も中身も言われないので、確認せず高いのままにする。
- **Affected atlas, persona, study and model routes:** D_U04、E 節、F 節、別冊 L。
- **Propagation status:** 読みと別冊に反映し、取引を閉じる段で累積の地図の縁と論証台帳の改訂の記録に写した。
- **Reviewer and date:** 第五巻の第二段の査読、〈査読に問うこと〉の第 21 行、該当の部分に CONFIRM。2026-12-22。

*Added 2026-12-23 (WW-CP-01).* WW-R-9001 to WW-R-9058 are the revisions of the checkpoint after WW-MAIN-V05. 〈検査の文書〉 is the [checkpoint document](checkpoints/WW_CP_01_CHECKPOINT.md); its section 13.4 quotes the words that were replaced.

### WW-R-9001 — WW-C-0390 を v2 に改める

- **Former version, formulation and boundary:** WW-C-0390.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** 名の段と旅路の段を分ける。五巻の一人の証拠には使わない。旅路の段を〈共有される過去の中で続く〉と読むのは WW-GR-0005 の後。全文は論証の台帳の WW-C-0390.v2。
- **Decisive evidence:** 〔V03 s032.b0518–0519〕〔V03 s032.b0531〕。
- **Competing interpretation disposition:** 第三巻第十四章を一章の趣向とする読みは、第一巻の中の判断を変えないので残る。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0390（Current authority）、WW-C-0390.v2（新しい版の全文）。
- **Reviewer and date:** 独立の評価の第一回は向きを支持した（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9002 — WW-C-0391 を v2 に改める

- **Former version, formulation and boundary:** WW-C-0391.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** 型を語りの手とし、語り手の証拠から外す。全文は論証の台帳の WW-C-0391.v2。
- **Decisive evidence:** 〔V03 s028.b0138–0140〕〔V05 s027.b0011–0012〕。
- **Competing interpretation disposition:** サヤが型をイレイナの話から移したという読みは、本文が言わない。どちらでも、型は二人を分けない。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0391（Current authority）、WW-C-0391.v2（新しい版の全文）。
- **Reviewer and date:** 独立の評価の第一回は向きを支持した（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9003 — WW-C-0649 を v2 に改める

- **Former version, formulation and boundary:** WW-C-0649.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** 七か所に直し、語り手の証拠から外す。全文は論証の台帳の WW-C-0649.v2。
- **Decisive evidence:** 〔V02 s026.b0227–0228〕〔V03 s028.b0138–0140〕。
- **Competing interpretation disposition:** 同上。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0649（Current authority）、WW-C-0649.v2（新しい版の全文）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9004 — WW-C-0393 を v2 に改める

- **Former version, formulation and boundary:** WW-C-0393.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** 第九章を入れ、選び方と判別を書き直す。範囲は第一巻のまま。全文は論証の台帳の WW-C-0393.v2。
- **Decisive evidence:** 〔V01 s019.b0229–0256〕。
- **Competing interpretation disposition:** 形の都合とする対抗は残る。第一回の評価の後に V02 と V05 の材料で範囲を広げた案は、選んだ数え方だったので取り下げた。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0393（Current authority）、WW-C-0393.v2（新しい版の全文）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9005 — WW-C-0404 を v2 に改める

- **Former version, formulation and boundary:** WW-C-0404.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** 像を四つの辺に分け、選び方を直す。全文は論証の台帳の WW-C-0404.v2。
- **Decisive evidence:** 〔V03 s019.b0008〕〔V05 s029.b0484–0504〕。
- **Competing interpretation disposition:** 一人とする読みは、どの辺も確認でないので採らない。〔外部知識の混入の疑い〕
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0404（Current authority）、WW-C-0404.v2（新しい版の全文）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。 2026-12-23 の追記：四つの辺のうち二つの強さは WW-R-9062 が下げ、今の版は v3 である。

### WW-R-9006 — WW-C-0639 を v2 に改める

- **Former version, formulation and boundary:** WW-C-0639.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** 直接の列に第二、九章を足す。全文は論証の台帳の WW-C-0639.v2。
- **Decisive evidence:** 〔V02 s013.b0148–0155〕〔V02 s024.b0250–0258〕。
- **Competing interpretation disposition:** 来訪者の無責任を描くという対抗は、直接の例が増えて弱まる。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0639（Current authority）、WW-C-0639.v2（新しい版の全文）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9007 — WW-C-0642 を v2 に改める

- **Former version, formulation and boundary:** WW-C-0642.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** 本人の断りのある章を五つに直す。全文は論証の台帳の WW-C-0642.v2。
- **Decisive evidence:** 〔V02 s021.b0047〕〔V02 s025.b0103–0104〕。
- **Competing interpretation disposition:** 一人称の形の性質とする対抗は残る。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0642（Current authority）、WW-C-0642.v2（新しい版の全文）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9008 — WW-C-0643 を v2 に改める

- **Former version, formulation and boundary:** WW-C-0643.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** 手を貸す章を足し、満ちていた判別を替える。全文は論証の台帳の WW-C-0643.v2。
- **Decisive evidence:** 〔V02 s033.b0098–0109〕。
- **Competing interpretation disposition:** 関係の深さで説明する読みは、第十四章で弱まる。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0643（Current authority）、WW-C-0643.v2（新しい版の全文）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9009 — WW-C-0644 を v2 に改める

- **Former version, formulation and boundary:** WW-C-0644.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** 第十二章の相手を直す。全文は論証の台帳の WW-C-0644.v2。
- **Decisive evidence:** 〔V02 s029.b0095–0098〕。
- **Competing interpretation disposition:** 章の調子で決まるという対抗は残る。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0644（Current authority）、WW-C-0644.v2（新しい版の全文）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9010 — WW-C-0646 を v2 に改める

- **Former version, formulation and boundary:** WW-C-0646.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** 一人称の地の文に限る。全文は論証の台帳の WW-C-0646.v2。
- **Decisive evidence:** 〔V02 s019.b0013〕〔V02 s019.b0534–0535〕。
- **Competing interpretation disposition:** 信頼できない語り手とする対抗は、語り手の決まらない例を足しても強まらない。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0646（Current authority）、WW-C-0646.v2（新しい版の全文）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第一回の評価も、経過の追記を求めた上で支持した。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9011 — WW-C-0653 を v2 に改める

- **Former version, formulation and boundary:** WW-C-0653.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** 〈初めて〉を外し、決まらない判別と書く。全文は論証の台帳の WW-C-0653.v2。
- **Decisive evidence:** 〔V02 s022.b0392–0398〕〔V02 s031.b0323–0325〕。
- **Competing interpretation disposition:** 読み手が結んだ対だとする対抗は残る。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0653（Current authority）、WW-C-0653.v2（新しい版の全文）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9012 — WW-C-0915 を v2 に改める

- **Former version, formulation and boundary:** WW-C-0915.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** イレイナの〈私〉に限る。全文は論証の台帳の WW-C-0915.v2。
- **Decisive evidence:** 〔V03 s028.b0007〕〔V03 s028.b0118〕。
- **Competing interpretation disposition:** 変わらない。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0915（Current authority）、WW-C-0915.v2（新しい版の全文）。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9013 — WW-C-1506 を v2 に改める

- **Former version, formulation and boundary:** WW-C-1506.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** 小鳥の語を第三章だけとし、支えを一つ外す。全文は論証の台帳の WW-C-1506.v2。
- **Decisive evidence:** 〔V05 s013.b0319〕。
- **Competing interpretation disposition:** 別々に来たとする対抗は残る。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-1506（Current authority）、WW-C-1506.v2（新しい版の全文）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9014 — WW-C-1530 を v2 に改める

- **Former version, formulation and boundary:** WW-C-1530.v1（全文は論証の台帳）。
- **Transition:** DOWNGRADE。
- **Revised formulation:** 確度を中から、低から中へ。全文は論証の台帳の WW-C-1530.v2。
- **Decisive evidence:** 〔V05 s017.b0204–0205〕〔V05 s029.b0251〕。
- **Competing interpretation disposition:** 似ていることから嫌うという説明を、支えから対抗へ移した。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-1530（Current authority）、WW-C-1530.v2（新しい版の全文）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。確度を下げることは、第二回の評価が支持した。

### WW-R-9015 — WW-C-1538 を v2 に改める

- **Former version, formulation and boundary:** WW-C-1538.v1（全文は論証の台帳）。
- **Transition:** REVISE。
- **Revised formulation:** 七を八にし、伝聞の類に入る条件と、境の例を書く。全文は論証の台帳の WW-C-1538.v2。
- **Decisive evidence:** 〔V05 s029.b0392–0394〕〔V05 s029.b0128〕〔V05 s024.b0229–0234〕。
- **Competing interpretation disposition:** 読み手の分け方だとする対抗は残る。
- **Affected atlas, persona, study and model routes:** 論証の台帳の主張。これに依る総合と肖像。凍結した文の誤りは、検査の文書の 8.8 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-1538（Current authority）、WW-C-1538.v2（新しい版の全文）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9016 — 後の巻の材料を足す主張（0387、0397、0398、0405、0647、0406、0641、0918、0921）

- **Former version, formulation and boundary:** 九つの主張の v1。
- **Transition:** PRESERVE。
- **Revised formulation:** 命題と確度は変えない。足す文は検査の文書の 13.4.1 節にある。
- **Decisive evidence:** 検査の文書の 13.4.1 節の所在。
- **Competing interpretation disposition:** どの対抗も動かない。0387 は、同一の縁を通さずに母の側を強めない。
- **Affected atlas, persona, study and model routes:** 論証の台帳
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0387（Support）、WW-C-0397（Counterevidence）、WW-C-0398（Support）、WW-C-0405（Support）、WW-C-0647（Support）、WW-C-0406（Support）、WW-C-0641（Support）、WW-C-0918（Support）、WW-C-0921（Support）。
- **Reviewer and date:** 独立の評価の第一回は向きを支持した（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。0387 を強めないことは、第一回の評価の所見による。

### WW-R-9017 — 欄だけを直す主張（0394、0638、0919、1202、1221、1222、1227、1528、0916、1223）

- **Former version, formulation and boundary:** 十の主張の v1。
- **Transition:** REVISE。
- **Revised formulation:** 命題と確度は変えない。足す文は検査の文書の 13.4.1 節にある。
- **Decisive evidence:** 検査の文書の 13.4.1 節の所在。
- **Competing interpretation disposition:** どの対抗も動かない。
- **Affected atlas, persona, study and model routes:** 論証の台帳
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0394（Scope class and boundary、Discriminator）、WW-C-0638（Selection rule）、WW-C-0919（Selection rule）、WW-C-1202（Support）、WW-C-1221（Counterevidence）、WW-C-1222（Units drawn on）、WW-C-1227（Support）、WW-C-1528（Strongest rival、Discriminator、Counterevidence、Selection rule）、WW-C-0916（Scope class and boundary）、WW-C-1223（Scope class and boundary）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価の替えを当てた（2026-12-23）。

### WW-R-9018 — 第四巻の六つの主張の対抗の欄（文を立てるのは五つ）

- **Former version, formulation and boundary:** 対抗を反証の欄に書いたという断り。反証の欄に対抗はない。
- **Transition:** REVISE。
- **Revised formulation:** 検査の文書の 13.4.1 節の表の文を五つの主張に書く。WW-C-1226 には立てない。
- **Decisive evidence:** 六行の反証の欄。
- **Competing interpretation disposition:** 新しく立てた対抗は、まだ試していない。
- **Affected atlas, persona, study and model routes:** 論証の台帳
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-1218（Strongest rival）、WW-C-1221（Strongest rival）、WW-C-1223（Strongest rival）、WW-C-1224（Strongest rival）、WW-C-1227（Strongest rival）、WW-C-1226（Strongest rival）。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9019 — WW-X-0308 の強さを下げる

- **Former version, formulation and boundary:** POSSIBLE_SAME_REFERENT、高。
- **Transition:** DOWNGRADE。
- **Revised formulation:** 中。
- **Decisive evidence:** 〔V01 s024.b0061〕〔V01 s024.b0151〕。同じ種類の WW-X-0609、0646 は中。
- **Competing interpretation disposition:** フランも同じ身分と語り口を持つ（V05 第四章）。
- **Affected atlas, persona, study and model routes:** 地図。WW-SUB-001 の条件つきの層。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-0308（Confidence、Competing grouping）。人物の台帳の WW-SUB-001（V03 の欄の追記）。
- **Reviewer and date:** 独立の評価の第一回は向きを支持した（2026-12-23）。第二回の評価が文面を見た。強さを下げることを支持した。第二回の評価の後に文面を直した。第三回の評価の替えを当てた（2026-12-23）。

### WW-R-9020 — WW-X-0303、0601、0746 の強さを下げる

- **Former version, formulation and boundary:** POSSIBLE_SAME_REFERENT、高い。
- **Transition:** DOWNGRADE。
- **Revised formulation:** 中から高。0303 の理由は強く、0601 と 0746 の理由は弱い。瞳の色が書かれる 0309、0713、0901、0904 は高いのまま。
- **Decisive evidence:** 〔V01 s014.b0328〕〔V02 s011.b0008〕〔V02 s034.b0009〕〔V03 s020.b0016〕〔V03 s028.b0071〕。瞳の色：〔V01 s025.b0007〕〔V02 s030.b0007〕〔V03 s011.b0005〕〔V03 s012.b0010〕。
- **Competing interpretation disposition:** 灰色の髪の別の旅の魔女。装いは対抗を弱めない。
- **Affected atlas, persona, study and model routes:** 地図。WW-SUB-001 の条件つきの層。WW-X-0745。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-0303（Confidence、Competing grouping）、WW-X-0601（Confidence、Competing grouping）、WW-X-0746（Confidence、Competing grouping）。人物の台帳の WW-SUB-001（V03 の欄の追記）、WW-SUB-011（Identity status across units）。
- **Reviewer and date:** 第二回の評価が文面を見た。強さを下げることを支持した。第二回の評価の後に文面を直した。第三回の評価の替えを当てた（2026-12-23）。

### WW-R-9021 — 八つの縁の支えから名乗りの型を外す

- **Former version, formulation and boundary:** 型を支えに数える（WW-X-0303、0309、0601、0626、0713、0746、0901、0904）。
- **Transition:** REVISE。
- **Revised formulation:** 型は、独立の支えにも補いにも数えない。強さは、9020 の三つのほかは変わらない。
- **Decisive evidence:** 〔V03 s028.b0138–0140〕〔V05 s027.b0011–0012〕。
- **Competing interpretation disposition:** 語りの形の韻としては WW-X-0902 が残る。
- **Affected atlas, persona, study and model routes:** 地図。WW-C-0391.v2、0649.v2。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-0303（Evidence of identity or analogy）、WW-X-0309（Evidence of identity or analogy）、WW-X-0601（Evidence of identity or analogy）、WW-X-0626（Evidence of identity or analogy）、WW-X-0713（Evidence of identity or analogy）、WW-X-0746（Evidence of identity or analogy）、WW-X-0901（Evidence of identity or analogy）、WW-X-0904（Evidence of identity or analogy）。
- **Reviewer and date:** 独立の評価の第一回は向きを支持した（2026-12-23）。第二回の評価が文面を見た。補いにも数えないことを支持した。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9022 — WW-X-1212 の再検討

- **Former version, formulation and boundary:** POSSIBLE_SAME_REFERENT、中から高。
- **Transition:** OPEN。
- **Revised formulation:** 強さは動かさず、習慣の一致が固有かを次に確かめる。
- **Decisive evidence:** 第四巻第五章の習慣の行。
- **Competing interpretation disposition:** 身分と語り口だけなら中。
- **Affected atlas, persona, study and model routes:** 地図。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-1212（Confidence）。
- **Reviewer and date:** 独立の評価の第一回は向きを支持した（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9023 — 師、受け手、作者、母の縁の反例の欄〔外部知識の混入の疑い〕

- **Former version, formulation and boundary:** WW-X-0312、0944、0984、0985、0986、1559。反例か対抗の欄が空か、材料が足りない。
- **Transition:** REVISE。
- **Revised formulation:** 検査の文書の 13.4.2 節の文。強さは変えない。0944 の支えは、査読の追記が既に正しい。
- **Decisive evidence:** 〔V03 s028.b0071〕〔V03 s028.b0090〕〔V03 s028.b0147〕〔V03 s028.b0232〕〔V03 s025.b0111〕〔V01 s009.b0119–0122〕。
- **Competing interpretation disposition:** 三つを一人とする読みは残るが、数えて強めない。
- **Affected atlas, persona, study and model routes:** 地図。WW-OE-0466、0988。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-0984（Counterinstances、Evidence of identity or analogy）、WW-X-0985（Counterinstances、Evidence of identity or analogy）、WW-X-0986（Counterinstances、Evidence of identity or analogy）、WW-X-0944（Counterinstances）、WW-X-0312（Counterinstances）。地図の第二部の WW-X-1559（Counterinstances）。
- **Reviewer and date:** 独立の評価の第一回は向きを支持した（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。 2026-12-23 の追記：ここで見直すとした三つの強さは WW-R-9063 が定めた。

### WW-R-9024 — 第五巻の旅路の段の五つの縁

- **Former version, formulation and boundary:** 互いの独立について書いていない。
- **Transition:** REVISE。
- **Revised formulation:** 同じ対抗を分け合い、数えて強めない。
- **Decisive evidence:** 〔V03 s032.b0531〕。
- **Competing interpretation disposition:** 別の〈私〉という対抗は、五つに同じ力で掛かる。
- **Affected atlas, persona, study and model routes:** 地図の第二部。
- **Propagation status:** 2026-12-23 に適用した。地図の第二部の WW-X-1502（Counterinstances）、WW-X-1540（Counterinstances）、WW-X-1542（Counterinstances）、WW-X-1551（Counterinstances）、WW-X-1552（Counterinstances）。
- **Reviewer and date:** 独立の評価の第一回は向きを支持した（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9025 — WW-X-1514 と WW-SUB-003 の根拠から着任の時を外す

- **Former version, formulation and boundary:** 〈先生になった進路〉を一致の一つに数える。
- **Transition:** REVISE。
- **Revised formulation:** 先生であることは一致。着任の時は数えない。確認の状態は変えない。
- **Decisive evidence:** 〔V01 s029.b0305〕〔V05 s019.b0062〕。
- **Competing interpretation disposition:** 二つの学校が同じか別かは WW-OE-9001。
- **Affected atlas, persona, study and model routes:** 地図の第二部。人物の台帳の WW-SUB-003。
- **Propagation status:** 2026-12-23 に適用した。地図の第二部の WW-X-1514（Evidence of identity or analogy）。人物の台帳の WW-SUB-003（WW-MAIN-V05（2026-12-23 に追記））。
- **Reviewer and date:** 独立の評価の第一回は向きを支持した（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9026 — WW-X-1541 と 0999 に、髪の話による絞り込みを足す

- **Former version, formulation and boundary:** 十六人の話だけで、どの〈私〉かは決まらない。
- **Transition:** REVISE。
- **Revised formulation:** 型と強さは変えない。二人まで絞れる条件を書く。
- **Decisive evidence:** 〔V05 s011.b0024〕〔V05 s025.b0269〕〔V03 s032.b0385–0391〕。
- **Competing interpretation disposition:** 短髪の私。他人の日記の話を語る〈私〉。
- **Affected atlas, persona, study and model routes:** 地図、地図の第二部。WW-X-9002。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-0999（Evidence of identity or analogy）。地図の第二部の WW-X-1541（Counterinstances）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9027 — 第一、二巻の八つの縁の欄

- **Former version, formulation and boundary:** WW-X-0345、0348、0350、0672、0698、0714、0733、0764。
- **Transition:** REVISE。
- **Revised formulation:** 検査の文書の 13.4.2 節の文。型と強さは変えない。
- **Decisive evidence:** 検査の文書の 13.4.2 節の所在。
- **Competing interpretation disposition:** 変わらない。
- **Affected atlas, persona, study and model routes:** 地図。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-0345（Meaningful variation、Allowed scope of generalization）、WW-X-0348（Counterinstances）、WW-X-0350（Meaningful variation）、WW-X-0672（Meaningful variation）、WW-X-0698（見出し、Evidence of identity or analogy、Meaningful variation）、WW-X-0714（Evidence of identity or analogy）、WW-X-0733（Units、Meaningful variation、Confidence）、WW-X-0764（Meaningful variation）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9028 — WW-X-0727 の確度の欄

- **Former version, formulation and boundary:** 型は UNRESOLVED で、確度の欄は確認。
- **Transition:** REVISE。
- **Revised formulation:** 未決。
- **Decisive evidence:** 査読の第 22 行の処分の文。
- **Competing interpretation disposition:** 二匹を同じとする読みも、別とする読みも、本文は決めない。
- **Affected atlas, persona, study and model routes:** 地図。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-0727（Confidence、Allowed scope of generalization）。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9029 — WW-X-0992 に第五巻の材料を足す

- **Former version, formulation and boundary:** 中。
- **Transition:** PRESERVE。
- **Revised formulation:** 材料を足し、中のまま。
- **Decisive evidence:** 〔V05 s029.b0438〕〔V02 s022.b0154〕。
- **Competing interpretation disposition:** 語り手を先生とする対抗は弱まる。先生がシーラだとは言わない。
- **Affected atlas, persona, study and model routes:** 地図。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-0992（Evidence of identity or analogy）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9030 — 第三巻の六つの比較の縁の欄

- **Former version, formulation and boundary:** WW-X-0902、0931、0934、0948、0974、0989。
- **Transition:** REVISE。
- **Revised formulation:** 検査の文書の 13.4.2 節の文。
- **Decisive evidence:** 検査の文書の 13.4.2 節の所在。
- **Competing interpretation disposition:** 0934 では、語り手の癖とする読みに反例が付く。
- **Affected atlas, persona, study and model routes:** 地図。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-0989（見出し、Evidence of identity or analogy、Meaningful variation）、WW-X-0934（見出し、Units、Evidence of identity or analogy、Counterinstances）、WW-X-0948（見出し、Evidence of identity or analogy）、WW-X-0931（Units、Evidence of identity or analogy）、WW-X-0974（Evidence of identity or analogy）、WW-X-0902（Evidence of identity or analogy）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9031 — 時の行の欄

- **Former version, formulation and boundary:** WW-T-0310、0622、0625、0637、0903、0904、0906、0909、0911、0912、1206、1208。
- **Transition:** REVISE。
- **Revised formulation:** 検査の文書の 13.4.3 節の文。論証の WW-R-1215 は書き換えず、この行が名指す。
- **Decisive evidence:** 検査の文書の 13.4.3 節の所在。
- **Competing interpretation disposition:** 並びの別の読みは、検査の文書の 13.4.3 節に書いた所のほか変わらない。
- **Affected atlas, persona, study and model routes:** 地図。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-T-0310（Contrary evidence）、WW-T-0622（Story-time relation and uncertainty、Order of telling、Supporting evidence）、WW-T-0625（Order of telling）、WW-T-0637（Order of telling）、WW-T-0903（Story-time relation and uncertainty）、WW-T-0904（Mode）、WW-T-0909（Mode）、WW-T-0906（Mode）、WW-T-0911（Story-time relation and uncertainty）、WW-T-0912（見出し、Events related、Story-time relation and uncertainty）、WW-T-1206（見出し、Events related、Story-time relation and uncertainty、Feasible alternative orderings）、WW-T-1208（Story-time relation and uncertainty）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9032 — WW-F-0609 の結果を開く

- **Former version, formulation and boundary:** 外れ。閉じる（WW-TX-0005）。
- **Transition:** REVISE。
- **Revised formulation:** 判定できない。主語を語り手とする読みは結果を見た後のもので、狭めなければアムネシアの帰郷が候補になる。閉じた予想は 29、開いたままは 25（V05 の終わりの 54 のうち）。
- **Decisive evidence:** 〔V05 s011.b0046〕〔V05 s025.b0584〕〔V03 s021.b0654–0666〕〔V03 s023.b0013〕〔V04 s030.b0403〕。
- **Competing interpretation disposition:** 滞在の中とする読みに傾くが、WW-T-1502 は開いている。
- **Affected atlas, persona, study and model routes:** 論証の台帳の予想の節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-F-0609（Result）、WW-F の節の V05 の段落（文）、WW-F-0301〜0320（節の注）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9033 — WW-F-0610 の結果を改める〔外部知識の混入の疑い〕

- **Former version, formulation and boundary:** 外れ。閉じる（WW-TX-0005）。
- **Transition:** REVISE。
- **Revised formulation:** 弱い支持。閉じたまま。
- **Decisive evidence:** 〔V03 s028.b0158–0159〕〔V03 s028.b0166–0168〕。
- **Competing interpretation disposition:** 推測を除く読みは、凍結した条件を後から変えるので採らない。
- **Affected atlas, persona, study and model routes:** 論証の台帳の予想の節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-F-0610（Result）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9034 — WW-F-0905 の結果に、除いた組を足す〔外部知識の混入の疑い〕

- **Former version, formulation and boundary:** 外れ。
- **Transition:** PRESERVE。
- **Revised formulation:** 外れのまま。師匠と発案者の組は数えない。
- **Decisive evidence:** 〔V03 s028.b0090–0091〕。
- **Competing interpretation disposition:** その組を数えれば支持になるが、凍結の時に既に言われていた。
- **Affected atlas, persona, study and model routes:** 論証の台帳の予想の節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-F-0905（Result）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9035 — WW-OE-1522 の正誤

- **Former version, formulation and boundary:** 既刊の本文に語られない訪問。
- **Transition:** REVISE。
- **Revised formulation:** 話の入る場は V01 第十四章にある。名が出たとは書かれないので OPEN のまま。
- **Decisive evidence:** 〔V01 s031.b0048–0051〕〔V05 s015.b0025〕。
- **Competing interpretation disposition:** 既刊の間の書かれない訪問も残る。
- **Affected atlas, persona, study and model routes:** 地図の開いた端。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-OE-1522（題、注（道の欄））。
- **Reviewer and date:** 独立の評価の第一回は向きを支持した（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9036 — WW-OE-0306 に語り手の二つの答えを足す

- **Former version, formulation and boundary:** 妹が先に帰った理由。OPEN。WW-R-1502 が V05 の材料を足した。
- **Transition:** PRESERVE。
- **Revised formulation:** 二つの答えが違うことを書く。
- **Decisive evidence:** 〔V01 s009.b0493〕〔V05 s029.b0440〕〔V05 s029.b0438〕。
- **Competing interpretation disposition:** 慰め、記憶違い、考えの変化のどれかは決まらない。
- **Affected atlas, persona, study and model routes:** 地図の開いた端。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-OE-0306（注（道の欄））。
- **Reviewer and date:** 独立の評価の第一回は向きを支持した（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9037 — 第一、二巻の旅路の段の確認の意味

- **Former version, formulation and boundary:** 名の段と旅路の段の両方で確認（WW-R-0901 の Revised formulation の終わりの文、WW-R-0902〜0912、第二巻の WW-R-0601〜0613）。
- **Transition:** REVISE。
- **Revised formulation:** 〈共有される過去の中で続く〉と読む。段の欄に〈共有〉と書く。確認の記録は残す。段の欄を書くのは、名のある語り手の十の縁である。名のない語り手どうしの WW-X-0745 には書かず、確認はそのまま残す。
- **Decisive evidence:** 〔V03 s032.b0523〕〔V03 s032.b0531〕〔V03 s032.b0402〕〔V03 s032.b0385–0391〕。
- **Competing interpretation disposition:** 第一、二巻だけを例外とする読みは、二巻の中に兆しがないという理由だけに立つ。死者の楽園から逃げなかったとされる〈私〉がいる〔V03 s032.b0523〕が、それは別の〈私〉の推し当てである。V02 第十二章の語り手が国を出たこと〔V02 s029.b0094〕と合わせても、多くて一人を除くだけで、これを決めない。
- **Affected atlas, persona, study and model routes:** 地図。人物の台帳の WW-SUB-001。第二巻の六つの縁の債務が片付く。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-0302（Tier）、WW-X-0323（Tier）、WW-X-0604（Tier）、WW-X-0614（Tier）、WW-X-0633（Tier）、WW-X-0652（Tier）、WW-X-0662（Tier）、WW-X-0700（Tier）、WW-X-0701（Tier）、WW-X-0725（Tier）。人物の台帳の WW-SUB-001（V03 の欄の追記）。論証の台帳の WW-R-0901、0902、0908（行の終わり）。
- **Reviewer and date:** WW-GR-0005 の後に適用した。基になる規則は、第二回の評価が支持した。第二回の評価の後に文面を直した。第三回の評価の替えを当てた（2026-12-23）。

### WW-R-9038 — 機械の修理

- **Former version, formulation and boundary:** 検査の文書の 13.4.4 節の表の六十五行。凍結した別冊の値と、地図の欄が違う。
- **Transition:** REVISE。
- **Revised formulation:** 検査の文書の 13.4.4 節の表の文を書く。判断は加えない。
- **Decisive evidence:** 検査の文書の 13.4.4 節の表。
- **Competing interpretation disposition:** なし。
- **Affected atlas, persona, study and model routes:** 地図。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-T-0601（見出し、Events related）、WW-T-0611（見出し、Events related）、WW-T-0609（Feasible alternative orderings）、WW-T-0613（Feasible alternative orderings）、WW-T-0621（Feasible alternative orderings）、WW-X-0608（Confidence、Meaningful variation）、WW-X-0649（Confidence、Meaningful variation）、WW-X-0668（Confidence、Meaningful variation）、WW-X-0682（Confidence、Meaningful variation）、WW-X-0712（Confidence、Meaningful variation）、WW-X-0717（Confidence、Meaningful variation、Units）、WW-X-0719（Confidence、Meaningful variation）、WW-X-0729（Confidence、Meaningful variation）、WW-X-0733（Confidence、Units）、WW-X-0737（Confidence、Meaningful variation）、WW-X-0750（Confidence、Meaningful variation）、WW-X-0752（Confidence、Meaningful variation）、WW-X-0757（Confidence、Meaningful variation）、WW-X-0627（Confidence、Evidence of identity or analogy）、WW-X-0646（Meaningful variation）、WW-X-0654（Confidence、Meaningful variation、Evidence of identity or analogy）、WW-X-0663（Meaningful variation）、WW-X-0675（Meaningful variation）、WW-X-0678（Meaningful variation）、WW-X-0684（Confidence、Evidence of identity or analogy）、WW-X-0704（見出し）、WW-X-0722（Confidence、Meaningful variation）、WW-X-0747（Meaningful variation）、WW-X-0767（Meaningful variation）、WW-X-0626（Meaningful variation、Confidence）、WW-X-0650（Meaningful variation）、WW-X-0657（Meaningful variation）、WW-X-0676（Meaningful variation、Confidence）、WW-X-0679（Meaningful variation、Confidence）、WW-X-0687（Meaningful variation）、WW-X-0711（Meaningful variation）、WW-X-0713（Meaningful variation、Confidence）、WW-X-0726（Meaningful variation、Confidence）、WW-X-0746（Meaningful variation）、WW-X-0751（Meaningful variation、Confidence）、WW-X-0763（Meaningful variation）、WW-X-0664（Units）、WW-X-0709（Units）、WW-X-0710（Units）、WW-X-0754（Units）、WW-X-0913（Confidence）、WW-X-0923（Confidence）、WW-X-0953（Confidence）、WW-X-0963（Confidence）、WW-X-0964（Confidence）、WW-X-0970（Confidence）、WW-X-0987（Confidence）、WW-X-0991（Confidence）、WW-X-1000（Confidence）、WW-X-1001（Confidence）、WW-X-1007（Confidence）、WW-X-0902（Confidence、見出し）、WW-X-0903（Confidence）、WW-X-0907（Confidence）、WW-X-0912（Confidence）、WW-X-0940（見出し）、WW-X-0971（見出し）、WW-X-0975（見出し）、WW-X-0979（見出し）、WW-X-0995（Confidence）。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価の後に文面を直した。第三回の評価の替えを当てた（2026-12-23）。

### WW-R-9039 — 第二巻の精読 236 行の正誤

- **Former version, formulation and boundary:** 第一巻第六章の一文を旅の規則とし、崩れるとする。
- **Transition:** REVISE。
- **Revised formulation:** 規則として立てられていない。WW-C-0651 のとおり。
- **Decisive evidence:** WW-C-0651 の行。
- **Competing interpretation disposition:** 変わらない。
- **Affected atlas, persona, study and model routes:** 第二巻の精読を使う総合。
- **Propagation status:** 2026-12-23 に適用した。累積の台帳に変える欄はない。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 独立の監査の所見を、検査の分析者が原文で開き直して受けた（2026-12-23）。第二回の評価が文面を見た。

### WW-R-9040 — V01 第十二章の手紙：書いた人の数と、句の作り手

- **Former version, formulation and boundary:** WW-REL-0381（V01 別冊 3182 行）と局所単位 2466 行は、城の者の一人に書かせたとする。局所単位 2554 行は、章題の句を考えたのは彼女自身だと言い切る。
- **Transition:** REVISE。
- **Revised formulation:** 書かせた人の数は書かれない。〈閉じ込めた城の者に、横で指示して書かせる〉と読む。句の作り手がミラロゼだというのは、指示して綴らせたことからの推論（高い）である。
- **Decisive evidence:** 〔V01 s026.b0378〕。
- **Competing interpretation disposition:** 綴った者が言い回しを決めたという読みは除けないが、支えはない。
- **Affected atlas, persona, study and model routes:** 凍結した別冊と局所単位は書き換えない。人物の台帳の関係の表と、WW-SUB-040 の経路の行から指す。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-040 の経路（V01 の行の終わり）、WW-REL-0381（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 040 の書き手の報告（D1、D4）。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9041 — 記憶が戻ったミラロゼへの問いの数

- **Former version, formulation and boundary:** WW-REL-0374（V01 別冊 3105 行）は、語り手は一つ問うとする。WW-C-0375.v1（同 4998 行）は、唯一の問いは手順への問いだとする。
- **Transition:** REVISE。
- **Revised formulation:** 問いは二つある。顚末については一つで、なぜ記憶を代償にしたかを問う。別れ際に、これからどうするかを問う。0375 の命題は〈顚末への唯一の問いは〉と限る。確度は変えない。
- **Decisive evidence:** 〔V01 s026.b0389–0390〕〔V01 s026.b0409〕。
- **Competing interpretation disposition:** 別れ際の問いは挨拶にすぎないという読みでも、数は二つである。
- **Affected atlas, persona, study and model routes:** WW-C-0375 の索引の行。人物の台帳の関係の表と、WW-SUB-040 の経路の行。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0375（索引）（道の欄）。人物の台帳の WW-SUB-040 の経路（V01 の行の終わり）、WW-REL-0374（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 040 の書き手の報告（D2、D8）。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9042 — WW-C-0374.v1 の〈台詞の形は変わらない〉

- **Former version, formulation and boundary:** 記憶の前と後で、台詞の形、冗談の引き方、くすりという笑いは変わらないとする（V01 別冊 4986 行）。
- **Transition:** REVISE。
- **Revised formulation:** 台詞の形が変わらないというのは、翌朝の台詞に限る。冗談の引き方と、くすりという笑いについての文は変えない。反証に、記憶が戻った時、同じ語が六度続くこと〔V01 s026.b0344〕を足す。確度は変えない。
- **Decisive evidence:** 〔V01 s026.b0344〕〔V01 s026.b0402–0406〕。
- **Competing interpretation disposition:** 記憶が戻る瞬間の乱れだけで、話し方は変わっていないという読みは残る。
- **Affected atlas, persona, study and model routes:** WW-C-0374 の索引の行。WW-SUB-040 の経路の行。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0374（索引）（道の欄）。人物の台帳の WW-SUB-040 の経路（V01 の行の終わり）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 040 の書き手の報告（D7）。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。第三回の評価の替えを当てた（2026-12-23）。

### WW-R-9043 — V01 精読 146 行の〈若い〉

- **Former version, formulation and boundary:** 記憶のない若い女性に声をかけられるとする。
- **Transition:** REVISE。
- **Revised formulation:** 〈若い〉を落として読む。年齢の記述は章にない。
- **Decisive evidence:** 〔V01 s026.b0050〕。
- **Competing interpretation disposition:** 王女という語から若さを推すことはできるが、本文は言わない。
- **Affected atlas, persona, study and model routes:** 凍結した V01 精読。総合と肖像が、この一文を年齢の根拠にしない。
- **Propagation status:** 2026-12-23 に適用した。累積の台帳に変える欄はない。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 040 の書き手の報告（D3）。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9044 — WW-X-0907：ミラロゼは国を出ると言い切らない

- **Former version, formulation and boundary:** 二人とも国を出ると言い、同行の求めがミラロゼにだけあるとする（V03 別冊 2846 行、V03 局所単位 289 行、地図）。
- **Transition:** REVISE。
- **Revised formulation:** ミラロゼは旅と同行を口にし、すぐ冗談だと引いて、まだ何も考えていないと言う。シャルロッテは出て行くと言い切る。型は SITUATION_VARIATION のまま。
- **Decisive evidence:** 〔V01 s026.b0410–0414〕〔V03 s012.b0128–0130〕。
- **Competing interpretation disposition:** 冗談だという言葉のほうが装いだという読みは、WW-OE-0454 として開いたまま。
- **Affected atlas, persona, study and model routes:** 地図の WW-X-0907。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-0907（見出し、Evidence of identity or analogy、Meaningful variation）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 040 の書き手の報告（D5、査読者の N2）。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。第三回の評価の替えを当てた（2026-12-23）。

### WW-R-9045 — WW-SUB-040 の〈ほかの単位では使っていない〉

- **Former version, formulation and boundary:** 同一の状態の欄は、V01 第十二章だけとする。
- **Transition:** PRESERVE。
- **Revised formulation:** 同一の判断は変えない。V03 第十四章に、名と王宮だけが〈私〉たちの記憶として出ることを足す。本人は現れない。
- **Decisive evidence:** 〔V03 s032.b0048〕〔V03 s032.b0172〕。
- **Competing interpretation disposition:** 変わらない。
- **Affected atlas, persona, study and model routes:** 人物の台帳の WW-SUB-040。WW-X-1007。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-040（Identity status across units）。
- **Reviewer and date:** 肖像 040 の書き手の報告（D6）。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9046 — WW-PS-0354 の、戦う理由の数

- **Former version, formulation and boundary:** 戦う理由は三つ述べられるとする（V01 別冊 2081 行）。
- **Transition:** REVISE。
- **Revised formulation:** 数を言わない。使命、判断の材料のなさ、手紙への感触のほかに、国を離れられないこと、国の始末を自分で付けること、国を出れば追われることも言われる。
- **Decisive evidence:** 〔V01 s026.b0080〕〔V01 s026.b0201〕〔V01 s026.b0219〕。
- **Competing interpretation disposition:** 三つに束ね直すことはできるが、束ね方は読み手のものである。
- **Affected atlas, persona, study and model routes:** WW-SUB-040 の経路の行。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-040 の経路（V01 の行の終わり）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 040 の書き手の報告（査読者の N1）。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9047 — V04 の三つの行の、話し手と報告の宛先

- **Former version, formulation and boundary:** WW-V-1242（V04 別冊 3025 行）は門番への答えをアムネシアの声とする。WW-V-1287（同 3070 行）は傍点の台詞をアムネシアの地の文とする。WW-PS-1221（同 1446 行）は、門番の問いへの答えを、アムネシアについての報告とする。
- **Transition:** REVISE。
- **Revised formulation:** 1242 の話し手は第七章の語り手 WW-SUB-265。1287 は第十章の語り手 WW-SUB-282 がエリミアに言う台詞（speaking）。1221 の〈Others’ reports〉から、日記の持ち主についての答えを外す。
- **Decisive evidence:** 〔V04 s021.b0302–0322〕〔V04 s021.b0438〕〔V04 s030.b0393〕。
- **Competing interpretation disposition:** 門番は囚人のことのつもりで問うが、答えの中身は日記の持ち主のことである。
- **Affected atlas, persona, study and model routes:** 人物の台帳の WW-SUB-235、265、282 の経路の行。WW-REL-1235。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-235 の経路（WW-U-1207 WW-V、WW-U-1210 WW-V、V04 の行の終わり、V05 の行の終わり）、WW-SUB-265 の経路（WW-U-1207 WW-V）、WW-SUB-282 の経路（WW-U-1210 WW-V）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 235 の書き手の報告（第 2、3、4 項）。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9048 — WW-PS-1202 の〈明るく〉

- **Former version, formulation and boundary:** 自分は忘れると、明るく言うとする（V04 別冊 908 行）。
- **Transition:** REVISE。
- **Revised formulation:** 諦めたように笑いながら言う。
- **Decisive evidence:** 〔V04 s011.b0044〕。
- **Competing interpretation disposition:** 明るさが覆いであるかという問いは残る。この行はその支えにはならない。
- **Affected atlas, persona, study and model routes:** WW-SUB-235 の経路の行。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-235 の経路（V04 の行の終わり、V05 の行の終わり）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 235 の書き手の報告（第 5 項）。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9049 — V04 局所単位 1445、1584 行の、姉妹の年の順

- **Former version, formulation and boundary:** 1445 行は、姉の入団から一年後に妹が入団し、さらに一年後に妹が上司になったとする。1584 行は、上司になってからさらに一年後に疎遠になったとする。
- **Transition:** REVISE。
- **Revised formulation:** 姉の入団から妹の入団までの長さは書かれない。妹の入団が決まってから一年後に、妹が上司になる。関係が冷えるのはその後である。妹が働き始めて一年が過ぎた頃には、二人は顔を合わせなくなっている。上司になった時に近い頃と読める（推論、中から高）。さらに一年を足す根拠は本文にない。
- **Decisive evidence:** 〔V04 s030.b0171〕〔V04 s030.b0192〕〔V04 s030.b0202〕〔V04 s030.b0205〕。
- **Competing interpretation disposition:** 入団の決定と働き始めの間に日があれば、二つの一年は少しずれる。順は変わらない。
- **Affected atlas, persona, study and model routes:** WW-T-1210 はこの年数を書いていないので変えない。WW-SUB-235 と WW-SUB-283 の経路の行。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-235 の経路（V04 の行の終わり、V05 の行の終わり）、WW-SUB-283 の経路（V04 の行の終わり、V05 の行の終わり）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 235 の書き手の報告（第 6 項）と、肖像 283 の書き手の報告（第 8、15 項）。二つの忠実性の査読が原文で確かめた。検査の分析者が開き直し、三つの項を一つの文にまとめた（2026-12-23）。第三回の評価の替えを当てた（2026-12-23）。

### WW-R-9050 — アムネシアの、人を斬らないという言葉と行い

- **Former version, formulation and boundary:** WW-PS-1524（V05 別冊 1597 行）と V05 局所単位 857 行は、言と行が合うとする。WW-OP-1519（同 3266 行）は不殺の言と合うとする。反証は茶化しだけを挙げる。
- **Transition:** REVISE。
- **Revised formulation:** 合うのは V05 第六章の中に限る。反証に、V04 第九章で彼女がルーデラを刺したこと〔V04 s027.b0030〕を足す。妹は、虫一匹殺せないような人だと語る〔V04 s030.b0285〕が、これは記憶を失う前の姉についての評で、ルーデラの件を知っていたかは書かれない。剣は人を殺めるためのものではないという言葉を、過去の事実の報告としては読まない。
- **Decisive evidence:** 〔V05 s021.b0289〕〔V04 s027.b0030〕〔V04 s027.b0040–0042〕〔V04 s030.b0285〕。
- **Competing interpretation disposition:** 頼まれて、ほかに方法がない時のことなので、信条とは別だという読みも立つ。彼女がその件を覚えているかは、V05 第六章では決まらない。
- **Affected atlas, persona, study and model routes:** WW-SUB-235 の経路の行。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-235 の経路（V04 の行の終わり、V05 の行の終わり）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 235 の書き手の報告（第 7 項）。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。第三回の評価の替えを当てた（2026-12-23）。

### WW-R-9051 — WW-T-1209 の〈第八章が先が中〉

- **Former version, formulation and boundary:** 第八章との前後は未決、第八章が先が中。根拠は章の並びと、旅の向きの読み（V04 精読 170 行、局所単位 1379 行、V04 別冊 3634 行）。
- **Transition:** DOWNGRADE。
- **Revised formulation:** 前後は未決。見立ての強さを落とす。
- **Decisive evidence:** 〔V04 s025.b0019〕。
- **Competing interpretation disposition:** 第九章の方がエストに近いという読みは、順と両立するが、順を言う本文はない。章の並びは時の証拠にしない。
- **Affected atlas, persona, study and model routes:** 地図の WW-T-1209。WW-R-1216 が前後を〈WW-T-1209（中）〉と引くので、その行の終わりに〈2026-12-23、WW-CP-01：前後の見立ての強さは WW-R-9051 が落とした〉と足す。この順を結論に使う主張は見つからない。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-R-1216（行の終わり）。地図の WW-T-1209（Story-time relation and uncertainty）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 235 の書き手の報告（第 8 項）。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。第三回の評価の替えを当てた（2026-12-23）。

### WW-R-9052 — WW-OP-1241 の〈決める〉

- **Former version, formulation and boundary:** この件を誰にも言わないと決めるとする（V04 別冊 3117 行）。
- **Transition:** REVISE。
- **Revised formulation:** 言えない、これからも言わないだろう、という見込みを述べる。
- **Decisive evidence:** 〔V04 s027.b0040–0042〕。
- **Competing interpretation disposition:** 見込みを決意と読むことはできるが、決意の語はない。
- **Affected atlas, persona, study and model routes:** WW-SUB-235 の経路の行。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-235 の経路（V04 の行の終わり、V05 の行の終わり）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 235 の書き手の報告（第 9 項。査読が足した）。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9053 — WW-PS-1234 の証拠と内面の欄

- **Former version, formulation and boundary:** アヴィリアの状態の証拠に〔V04 s030.b0124–0127〕〔V04 s030.b0168〕を挙げ、内面は外からの視点だけとする（V04 別冊 1808、1822 行）。
- **Transition:** REVISE。
- **Revised formulation:** 挙げた二つは、イレイナの地の文と、アムネシアの思い出話の頭で、証拠から外す。行いは〔V04 s030.b0223–0235〕と〔V04 s030.b0426–0452〕。内面は、本人が一人称で語る区間〔V04 s030.b0282–0326〕にある。ただし b0325 はイレイナの台詞である。
- **Decisive evidence:** 〔V04 s030.b0124–0127〕〔V04 s030.b0168〕〔V04 s030.b0282–0299〕。
- **Competing interpretation disposition:** 本人の語りも、姉を救う計画を伏せて読者を遅らせるので、内面の全部ではない。
- **Affected atlas, persona, study and model routes:** WW-SUB-283 の経路の行。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-283 の経路（V04 の行の終わり、V05 の行の終わり）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 283 の書き手の報告（第 1、2 項）。忠実性の査読の裁定に従い、検査の分析者が開き直した（2026-12-23）。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9054 — V04 第十章の三つの声の行

- **Former version, formulation and boundary:** WW-V-1275 は、イレイナの声の行にエリミアの台詞〔V04 s030.b0361〕を引く。WW-V-1277 は、アヴィリアの語りの証拠に〔V04 s030.b0325〕を挙げる。WW-V-1278 は、エリミアの相手にアヴィリアを挙げ、引用をイレイナの地の文〔V04 s030.b0509〕から取る（V04 別冊 3058、3060、3061 行）。
- **Transition:** REVISE。
- **Revised formulation:** 1275 から b0361 を外す。1277 から b0325 を外す。1278 の相手からアヴィリアを外し（引いた所の相手は語り手である）、b0509 は、口調の変わったことを語り手が書く文として扱い、台詞の引用にしない。
- **Decisive evidence:** 〔V04 s030.b0325〕〔V04 s030.b0361〕〔V04 s030.b0480–0490〕〔V04 s030.b0509〕。
- **Competing interpretation disposition:** エリミアはアヴィリアの話をイレイナにする。二人が話す場面は、この章に見つからない。
- **Affected atlas, persona, study and model routes:** WW-SUB-282、283、284 の経路の行。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-283 の経路（V04 の行の終わり、V05 の行の終わり）、WW-SUB-282 の経路（V04 の行の終わり）、WW-SUB-284 の経路（V04 の行の終わり）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 283 の書き手の報告（第 3、4、5 項。第 14 項は査読が見つけた）。忠実性の査読の裁定に従い、検査の分析者が開き直した（2026-12-23）。第三回の評価の替えを当てた（2026-12-23）。

### WW-R-9055 — WW-REL-1252 と 1253 の境界の状態

- **Former version, formulation and boundary:** 姉妹は記憶を保って別れるとする（V04 別冊 2812、2830 行と、人物の台帳の関係の表）。
- **Transition:** REVISE。
- **Revised formulation:** 記憶を保ち、共に旅に出る。別れるのはイレイナとである。
- **Decisive evidence:** 〔V04 s030.b0591–0597〕〔V04 s030.b0602–0608〕。
- **Competing interpretation disposition:** 行き先が決まっていないことは残る（WW-OE-1262）。
- **Affected atlas, persona, study and model routes:** 人物の台帳の関係の表の二行。WW-SUB-235、283 の経路の行。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-283 の経路（V04 の行の終わり、V05 の行の終わり）、WW-REL-1252（境界の状態）、WW-REL-1253（境界の状態）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 283 の書き手の報告（第 12 項。査読が見つけた）。忠実性の査読の裁定に従い、検査の分析者が開き直した（2026-12-23）。第三回の評価の替えを当てた（2026-12-23）。

### WW-R-9056 — WW-REL-1536 の〈姉妹から〉

- **Former version, formulation and boundary:** 悔やみと警句の引用を、姉妹二人からイレイナへの行とする（V05 別冊 2795 行、V05 局所単位 849 行、人物の台帳の関係の表）。
- **Transition:** REVISE。
- **Revised formulation:** 三つの材料は、どれもアムネシアの語りか言葉である。行はアムネシアからイレイナへとする。アヴィリアは相槌を打つだけである〔V05 s023.b0034〕。
- **Decisive evidence:** 〔V05 s021.b0056〕〔V05 s023.b0011〕〔V05 s023.b0033〕。
- **Competing interpretation disposition:** アヴィリアがイレイナをどう見るかは、この章に材料がない。
- **Affected atlas, persona, study and model routes:** 人物の台帳の関係の表と、WW-SUB-283 の経路の行。WW-SUB-001 と 235 の経路は変わらない。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-283 の経路（WW-U-1506 WW-REL、V04 の行の終わり、V05 の行の終わり）、WW-REL-1536（向き）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 283 の書き手の報告（第 7 項）。忠実性の査読の裁定に従い、検査の分析者が開き直した（2026-12-23）。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9057 — WW-OE-1531 の証拠

- **Former version, formulation and boundary:** 赤面の理由が伏せられる証拠に〔V05 s021.b0170〕を含む（V05 別冊 901 行）。
- **Transition:** REVISE。
- **Revised formulation:** b0170 の赤面は、話の事情が見える〔V05 s021.b0166–0169〕ので外す。理由が伏せられるのは〔V05 s021.b0116–0117〕だけである。問いは OPEN のまま。
- **Decisive evidence:** 〔V05 s021.b0116–0117〕〔V05 s021.b0166–0170〕。
- **Competing interpretation disposition:** 変わらない。
- **Affected atlas, persona, study and model routes:** 地図の WW-OE-1531。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-OE-1531（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 283 の書き手の報告（第 13 項。査読が見つけた）。忠実性の査読の裁定に従い、検査の分析者が開き直した（2026-12-23）。第三回の評価が文面を確かめた（2026-12-23）。

### WW-R-9058 — アヴィリアについての三つの精読の文の、所在と番号

- **Former version, formulation and boundary:** V04 精読 318 行は、上司になった時の本心が姉に分からない証拠に〔V04 s030.b0225〕を引く。V04 精読 286 行は、アヴィリアへの評価が変わる例に WW-REL-1250 を指す。V05 精読 363 行は、妹が世話を焼く証拠に〔V05 s021.b0101–0102〕を引く。
- **Transition:** REVISE。
- **Revised formulation:** 318 行：b0225 は、手紙の件を断られた時のことである。286 行：1250 はイレイナからアムネシアへの行で、番号が合わない。文を残すなら WW-REL-1255 と、真偽を確かめるまで協力しないこと〔V04 s030.b0090–0091〕と、確かめた後の約束〔V04 s030.b0124–0125〕を指す。363 行：引いた所は同じ寝床を断る場面で、〔V05 s021.b0008–0019〕が合う。
- **Decisive evidence:** 〔V04 s030.b0225〕〔V04 s030.b0090–0091〕〔V04 s030.b0124–0125〕〔V05 s021.b0008–0019〕。
- **Competing interpretation disposition:** 286 行が、名を取り違えてアムネシアへの評価を言おうとしたのかは決まらない。
- **Affected atlas, persona, study and model routes:** 凍結した精読。二つの巻の精読を使う総合。
- **Propagation status:** 2026-12-23 に適用した。累積の台帳に変える欄はない。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 283 の書き手の報告（第 9、10、11 項。第 10 項は査読が一部だけ認めた）。忠実性の査読の裁定に従い、検査の分析者が開き直した（2026-12-23）。第三回の評価が文面を確かめた（2026-12-23）。

*Added 2026-12-23 (WW-CP-01, after the character monographs).* WW-R-9059 to WW-R-9093 are the second correction batch of the checkpoint. The checkpoint document is frozen: its errors are named in the last table of the list of errors in frozen files below. The rows of the table `Monograph qualification` that some of these revisions name are corrected by the rows appended when the monographs are placed. Two evaluators read the draft of this batch in two parts, and each read its part again after it was applied. The small changes they then asked for are in; that last wording was not shown to them again.

### WW-R-9059 — 同行を申し出たのはエリーゼで、断ったのはイレイナである

- **Former version, formulation and boundary:** V02 別冊の WW-OP-0625 は、同行の申し出を断る機会の主をエリーゼとする。WW-OE-0638 は、断る理由を持つ人をエリーゼとする。WW-REL-0636（イレイナからエリーゼへ）は〈同行の申し出を断られる〉、WW-REL-0637（エリーゼからイレイナへ）は〈同行を断る〉と書く。四つとも向きが逆である。
- **Transition:** REVISE（向きを逆にする）。
- **Revised formulation:** 旅に戻ると言うイレイナに、エリーゼが寂しいと言い、ついていくことを申し出る。イレイナが断る。WW-OP-0625：決めるのは WW-SUB-001、相手は WW-SUB-077。機会は〈申し出を受けて断る〉。行の番号は変えない（肖像 077 がこの番号に依る）。WW-OE-0638：理由を持つ人はイレイナ。問いの文と OPEN は変えない。WW-REL-0636：〈同行の申し出を断る〉。WW-REL-0637：〈同行を申し出て断られ、軽口で引く〉。
- **Decisive evidence:** 〔V02 s019.b0618〕〔V02 s019.b0619〕〔V02 s019.b0621〕〔V02 s019.b0622〕〔V02 s019.b0623〕。
- **Competing interpretation disposition:** 逆に読む余地はない。b0623 はイレイナに名で呼びかける台詞で、断られた側の言葉である。V02 局所単位の有向の関係の文と、取引記録 WW-TX-0002 は、向きを正しく書いている。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 001 と 077 の経路、関係の表、地図の開いた端の表。WW-C-0397 が数える V01 の五つの誘いは動かない。検査の文書の 3.2.2 節の、同行の申し出を断るという文は V01 の例に限るので変えない。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-077 の経路（V02）（WW-OP）、WW-SUB-001 の経路（V02）（WW-OP）、WW-REL-0636（道の欄）、WW-REL-0637（道の欄）。地図の WW-OE-0638（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 077 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9060 — WW-T-0609 の反対の証拠の欄

- **Former version, formulation and boundary:** WW-T-0609（墓の前の別れと、役人への報告）。反対の証拠の欄が立っていない。
- **Transition:** REVISE（欄だけ。順と強さは変えない）。
- **Revised formulation:** 欄の文を書く。語る順のほかに前後を示す言葉がないこと、支えの二つの行がほかの意味にも取れることを挙げる。強さは中から高のまま。
- **Decisive evidence:** 〔V02 s019.b0581–0604〕〔V02 s019.b0608–0642〕〔V02 s019.b0585〕〔V02 s019.b0604〕。
- **Competing interpretation disposition:** 報告が先で、再訪は見込みだという読みは残る。二つの行の見込みとも取れる所が、その読みを支える。
- **Affected atlas, persona, study and model routes:** 地図の WW-T-0609。肖像 077。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-T-0609（Contrary evidence）。
- **Reviewer and date:** 肖像 077 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。欄の文は、肖像 077 の締めの査読の 6 節 C の文である。

### WW-R-9061 — エリーゼについての、そのほかの行と文

- **Former version, formulation and boundary:** WW-REL-0643 は、父が〈一人前になったら弓をやると約束した〉とする。WW-REL-0644 は、相手が両親を殺したとする。WW-LW-0613 は、エリーゼが食事と金を敵の施しと見るとする。WW-V-0648 は、呼び方が魔女さんから名へ移るとし、WW-REL-0637 も同じことを書く。WW-REL-0638 と 0642 は、報酬が渡されたと読める。V02 精読と局所単位は、妹の死を認めたことを、断らずに事実として書く。
- **Transition:** REVISE（狭める）。
- **Revised formulation:** 0643：父は、帰ったら弓を教えると言う。一人前になることは、本人の側の思いである。0644：攫おうとしてもみ合い、二人が足を滑らせて死んだという、役人の話である。0613：本人の思いは、贈られた物が国の人々に駄目にされた、というところにある。施しそのものを敵と見るとは言えない。0648、0637：名は初めから出るので、呼び方の移りとは言わない。所在は〔V02 s019.b0562〕〔V02 s019.b0615〕。0638、0642：渡すのは頼まれた段までで、渡した場面はない。妹の死を認めたことは、墓と埋葬の頼みからの推論（中から高）として書く。
- **Decisive evidence:** 〔V02 s019.b0187–0188〕〔V02 s019.b0475–0478〕〔V02 s019.b0211〕〔V02 s019.b0055–0062〕〔V02 s019.b0246〕〔V02 s019.b0266〕〔V02 s019.b0562〕〔V02 s019.b0615〕〔V02 s019.b0591–0595〕〔V02 s019.b0576〕〔V02 s019.b0613〕〔V02 s019.b0635〕。
- **Competing interpretation disposition:** 妹の死については、本人がはっきり言葉にする所がない。認めていないという読みは弱いが、消えない。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 077 の経路と関係の表。地図の規則の表。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-REL-0637（道の欄）、WW-REL-0643（道の欄）、WW-REL-0644（道の欄）、WW-REL-0638（道の欄）、WW-REL-0642（道の欄）、WW-SUB-077 の経路（V02）。地図の WW-LW-0613（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 077 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9062 — WW-C-0404 を v3 に改める〔外部知識の混入の疑い〕

- **Former version, formulation and boundary:** WW-C-0404.v2。第二の辺（手紙の受け手と第四章の師匠）と第三の辺（第四章の師匠と作者）を高いとする。
- **Transition:** DOWNGRADE。
- **Revised formulation:** 二つの辺を中から高に下げる。第四の辺（第四章の師匠と母）は中から高のまま、第一の辺（受け手と母）は高いのまま。V03 第十二章の師との縁（中）は、像の辺に数えない。像の強さ（中）は変えない。全文は論証の台帳の WW-C-0404.v3。
- **Decisive evidence:** WW-R-9063 の所在。
- **Competing interpretation disposition:** 四つの辺がどれも立つ時にだけ一人になる。辺を並べて強さを上げない。
- **Affected atlas, persona, study and model routes:** WW-R-9005、9023。WW-C-0921、9004。人物の台帳の 003、172、213、308。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0404.v3 の全文、WW-C-0404.v2（Current authority）、WW-C-9004.v1（Dependencies）、WW-R-9005（行の終わり）。
- **Reviewer and date:** 肖像 308 の書き手の報告と締めの査読。検査の分析者が四つの縁を一度に見直した（2026-12-23）。

### WW-R-9063 — 第五巻第四章の師匠の四つの縁の強さを、一緒に定め直す〔外部知識の混入の疑い〕

- **Former version, formulation and boundary:** WW-X-1517（V03 第十二章の師と）高い。WW-X-1518（V03 第七章の手紙の受け手と）高い。WW-X-1559（イレイナの母と）中から高で、上限を 1518 の高いに置く。WW-X-1560（〈ニケの冒険譚〉の作者と）高い。
- **Transition:** DOWNGRADE（1517、1518、1560。1559 の強さは変えず、上限の注だけを改める）。四つとも POSSIBLE_SAME_REFERENT のまま。
- **Revised formulation:** 1517 は中。1518、1559、1560 は中から高。1518 と 1559 の違いは次のとおり。1518 は、師匠が手紙の受け手だという縁である。受け手がイレイナの親であることは手紙が言う〔V03 s019.b0008〕が、母だとは言わない。1559 は、その師匠がイレイナの母だという、もう一段先の縁である。二つが同じ強さになるのは、師匠が女性なので〔V05 s017.b0015〕〔V05 s019.b0023〕、1518 が正しければ 1559 が外れることはほとんどないからである。似ているという言〔V05 s029.b0484–0485〕は、二つの縁の両方を同じ向きに支えるので、片方にだけ足して差を作らない。母を指す語の傍点〔V05 s029.b0531〕は、1559 の支えから外す。その語を強めるだけで、師匠と母が同じ人だとは言わないからである。縁と食い違わないとだけ言える。語り手が自分のほうが似ていると言う所の傍点〔V05 s029.b0490〕は、これとは別で、似ている向きを言うだけである。支えから外しても、1559 の強さは 1518 と師匠の性から出るので、変わらない。1560 は、これらに続く別の推論で、1518 の強さに足さない。0986（V03 第十二章の師と受け手、中）は変えない。
- **Decisive evidence:** 1518：弟子の一致〔V03 s019.b0025〕〔V03 s019.b0051〕〔V05 s015.b0055–0060〕、娘〔V05 s019.b0034–0035〕、フランの師として出る人がほかにないこと〔V05 s019.b0004〕〔V05 s019.b0041–0042〕。高いとしないのは、同じ人だと言う文がなく、娘が名指されないからである。1517：見習いのフランと旅をする師〔V03 s028.b0071〕。呼び方は、第三巻では先生、第五巻では師匠である〔V03 s028.b0083〕〔V03 s028.b0119〕〔V05 s015.b0080〕。第十二章の師には娘もほかの弟子も出ない。1560：教えた人と憧れた魔女を並べて問う台詞〔V05 s029.b0495〕〔V05 s029.b0504〕、語り手の推し〔V05 s029.b0489–0493〕、第一巻のフランの言〔V01 s031.b0013–0015〕。二つの事柄を並べただけとも読め、作者は公にされない〔V05 s029.b0510–0513〕。第三巻の壁の話は、第十二章の師と作者を結ぶ〔V03 s028.b0091〕〔V03 s028.b0207〕が、第五巻の師匠には、師たちを一人とみる判断を通してしか届かないので、支えに数えない。
- **Competing interpretation disposition:** 師匠は、受け手とも母とも作者とも別の、似た人だという読みが残る。1517 には、二人の師に続けて就いたという読みが残る。第三巻の地の文にも師匠の語はある〔V03 s028.b0082〕〔V03 s028.b0085〕ので、呼び方の差は台詞の間の差に限る。
- **Affected atlas, persona, study and model routes:** 地図の第二部の四つの縁。地図の WW-X-0984〜0986。WW-C-0404.v3。人物の台帳の 003、172、213、308 と資格の 213。検査の文書の 5.3.1 節と 7.4.2 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-R-9023（行の終わり）、WW-R-1503（行の終わり）。人物の台帳の WW-SUB-003（WW-MAIN-V05）、WW-SUB-172（WW-MAIN-V05）、WW-SUB-213（WW-MAIN-V05）、WW-SUB-308（Alias or hidden-identity boundary）。地図の WW-X-0984（Evidence of identity or analogy）、WW-X-0985（Evidence of identity or analogy）、WW-X-0986（Evidence of identity or analogy）。地図の第二部の WW-X-1517（Evidence of identity or analogy、Meaningful variation、Counterinstances、Confidence）、WW-X-1518（Evidence of identity or analogy、Confidence）、WW-X-1559（Evidence of identity or analogy、Confidence）、WW-X-1560（Evidence of identity or analogy、Confidence）。資格の表の 213 の行の誤りは、肖像を置く時に足す新しい行で正す。今ある行は変えていない。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 308 の書き手の報告と、忠実性の査読の二度の裁定（1517、1518、1559 と、締めの査読の C-06 の 1560）。検査の分析者が原文を開き直し、四つを一緒に決めた（2026-12-23）。査読の結論と同じである。肖像の突き合わせの三人目の検査者も、1560 を中から高とし、傍点を支えに数えないとする。V05 の独立の査読は 1517、1518、1560 を高いで認めていた。適用の前に、評価者がこの下げを読み、四つの強さを支持した。

### WW-R-9064 — 308、238、204 の状態の行を足す

- **Former version, formulation and boundary:** V05 別冊の WW-PS-1519 は、師匠（308）の五つの場面を一行にまとめ、反証と対抗する原因の欄が空に近い。V04 別冊には 238 の、V03 別冊には 204 の状態の行がない。V03 別冊の WW-K-0942 は、抱かれた時の語り手の推測だけを書く。
- **Transition:** REVISE（行を足す。WW-PS-1519 は凍結したまま、五行への入り口として読む）。
- **Revised formulation:** 人物の台帳に WW-PS-9001〜9005（308）、9006〜9009（238）、9010〜9011（204）と WW-K-9001 を置く。202 と 196 には、まだ状態の行がない。
- **Decisive evidence:** 各行の所在。
- **Competing interpretation disposition:** どの行も、二つ以上の原因を並べ、選ばない。WW-PS-9008 だけは、本気でなかったと推せる（中）。計画をイレイナと決めた後だからである。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 308、238、204 の経路と資格の行。検査の文書の 7.3 節と 7.7 節と 11 節。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-PS-9001〜9011、WW-K-9001、WW-SUB-308 の経路（V05）、WW-SUB-238 の経路（V04）、WW-SUB-204 の経路（V03）。資格の表の 238 の行の誤りは、肖像を置く時に足す新しい行で正す。今ある行は変えていない。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 三つの肖像の書き手が下書きした行を、検査の分析者が原文で一つずつ試し、短く書き直した（2026-12-23）。

### WW-R-9065 — 第九章の台詞の話し手と、父の同意

- **Former version, formulation and boundary:** 人物の台帳の WW-SUB-026 は、V01 第九章の〔V01 s019.b0006〕と〔V01 s019.b0017〕を母の台詞と確かめられるとする。WW-V-0427 は、どちらの親かを決めておらず、誤りはない。WW-OE-0470 は、父の同意を言うのは母の言葉だけだとする。WW-LW-0344、WW-PS-0360、WW-REL-0387 と V01 精読 F 3 も、父自身の言に触れない。
- **Transition:** REVISE（狭める）。
- **Revised formulation:** 二つの台詞は、口調と、話すのが二人だけであることからの強い推論で、母のものとする（高い）。名指されるのは父の問い〔V01 s019.b0013–0014〕だけである。〔V01 s019.b0005〕が父のものであることは決めない。同意については、父自身が、約束はしたかもしれないと言う〔V01 s027.b0053〕。約束があったことを半ば認める言葉で、だれが約束したか、いつ同意したかは言わない。WW-OE-0470 は OPEN のまま。
- **Decisive evidence:** 〔V01 s019.b0005–0018〕〔V01 s027.b0052–0053〕〔V01 s027.b0061–0066〕。
- **Competing interpretation disposition:** 黙ったのは、同意した覚えがないまま言い負かされたからだという読みは残る。V01 局所単位 2708 行は b0053 を正しく引いている。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 025 と 026。地図の WW-OE-0470 と WW-LW-0344。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-026（Identity status across units）、WW-REL-0387（道の欄）、WW-SUB-025 の経路（V01）、WW-SUB-026 の経路（V01）。地図の WW-OE-0470（道の欄）、WW-LW-0344（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 026 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9066 — アベルの単位の時と、偽の恋人への応じ方

- **Former version, formulation and boundary:** 資格の表と検査の文書は、アベルの単位を一晩の会話とし、偽の恋人に話を合わせたと書く。WW-OP-0382 は、試してから打ち明けるとする。WW-REL-0355 と V01 局所単位は、手と口づけを求めて試したと、事実として書く。
- **Transition:** REVISE（狭める）。
- **Revised formulation:** 夕食より前の、一度の面会である。初めは恋人として応じ、本物ではないと自分から告げる。いつ偽物と知ったかは書かれない（WW-OE-0420、OPEN）。試したというのは、語り手の受けた感じと本人の冗談からの読み（中）にとどめる。村人に疎まれているというのは、本人の見方である。
- **Decisive evidence:** 〔V01 s024.b0031〕〔V01 s024.b0148〕〔V01 s024.b0188〕〔V01 s024.b0056〕〔V01 s024.b0045〕〔V01 s024.b0050〕〔V01 s024.b0176〕。
- **Competing interpretation disposition:** 初めから知っていて芝居をしたという読みは残る。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 028 の経路、関係の表、資格の行。検査の文書の 7.3 節と 7.5 節。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-REL-0355（道の欄）、WW-SUB-028 の経路（V01）。資格の表の 028 の行の誤りは、肖像を置く時に足す新しい行で正す。今ある行は変えていない。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 028 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9067 — アベルの手紙が明かすもの（WW-X-0333）

- **Former version, formulation and boundary:** 地図の WW-X-0333、V01 別冊の同じ行、V01 精読は、アベルの手紙は開けば事情を明かすとする。
- **Transition:** REVISE（狭める）。
- **Revised formulation:** 本人の話では、手紙は、気持ちと、死ぬ見込みと、幸せを願うことを伝える。作り話だったことまで書いたとは言わない。文面は示されない。縁の型と強さは変えない。
- **Decisive evidence:** 〔V01 s024.b0110〕。
- **Competing interpretation disposition:** 書いてあったが言わなかった、という見込みは消えない。
- **Affected atlas, persona, study and model routes:** 地図の WW-X-0333。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-0333（Meaningful variation）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 028 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。締めの査読が三つの所を確かめた。

### WW-R-9068 — ショコラとロザミア：嫉妬の原因と、口調と、怯え

- **Former version, formulation and boundary:** V05 別冊の WW-PS-1526 の反証の欄と V05 局所単位は、隠したことが嫉妬を生んだとする。検査の文書の 3.4 節の表は、二つの巻で二人の口調が変わらないと読める。V02 別冊の WW-PS-0609 は反証の欄を空とし、王子の名に怯えたとする。
- **Transition:** REVISE（原因の向きを逆にし、残りは狭める）。
- **Revised formulation:** WW-PS-1526：嫉妬は、旅人と親しく過ごしたことに向く。隠しても防げなかった。隠したことが落ち込みをどれだけ重くしたかは決まらない。3.4 節：変わらないのは語尾と敬語の型で、自称の書き方と呼びかけの語は違う。WW-PS-0609：怯えたのは王子の姿を見た時である。反証は、落ち着いた行い〔V02 s014.b0366〕と、怖いという言葉〔V02 s014.b0298–0299〕〔V02 s014.b0329〕が並ぶこと。
- **Decisive evidence:** 〔V05 s021.b0252–0258〕〔V05 s021.b0379〕〔V05 s021.b0407〕〔V02 s014.b0194〕〔V05 s021.b0175〕〔V02 s014.b0321〕〔V05 s021.b0386〕〔V02 s014.b0284–0287〕〔V02 s014.b0298–0299〕。
- **Competing interpretation disposition:** 隠さなければ嫉妬しなかったという読みには、行の支えがない。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 066 の経路。検査の文書の 3.4 節。WW-X-1525 の確認は口調に依らないので変えない。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-066 の経路（V02）、WW-SUB-066 の経路（V05）。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 066 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9069 — エイヘミアの評の持ち主と、国王の側の行い

- **Former version, formulation and boundary:** WW-PS-0625 は、策士という評をサヤのものとし、剣の攻撃を受けたのを本人とし、反証と内面の欄を空とする。WW-REL-0653 と関係の表は、国王が彼女を追放し、詫びたとする。WW-K-0634 は所在が足りない。WW-K-0635 と WW-E-0691 は、筆談なので剣の規則の保証がないとする。V02 精読 92 行は、用がなくなって追い出されたとする。
- **Transition:** REVISE（評の持ち主と、詫びの相手を逆にし、残りは狭める）。
- **Revised formulation:** WW-PS-0625：策士は語り手の語〔V02 s022.b0249〕、重いはサヤの語〔V02 s022.b0270〕。剣に当たるのはサヤで、彼女の知らせは当たった後に来る〔V02 s022.b0377–0383〕。反証は、噓を禁じる剣を作りながら噓をついたこと〔V02 s022.b0251–0252〕と、捨てられた後の思い〔V02 s022.b0269〕。内面は、語り手のまとめの中にある〔V02 s022.b0240〕。WW-REL-0653：詫びは国の人々に向く〔V02 s022.b0446〕。彼女については、職に戻したこと〔V02 s022.b0449〕だけが言われる。追放はされた側の言葉で、だれが決めたかは言わない〔V02 s022.b0264〕。WW-K-0634：所在に〔V02 s022.b0253〕を足す。WW-K-0635、WW-E-0691：筆談でも規則は効く。字を後から消すか、手を加えた場合は、保証がない〔V02 s022.b0067〕〔V02 s022.b0086–0089〕〔V02 s022.b0320–0321〕。92 行：能なしとみなされて、と書く〔V02 s022.b0264〕。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** 王が追放を決めたという読みは自然だが、行の支えがない。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 089 と 090 の経路、関係の表。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-REL-0653（境界の状態、道の欄）、WW-SUB-089 の経路（V02）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 089 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9070 — ネコ神さまの場面の所在と、経路から落ちた行

- **Former version, formulation and boundary:** 資格の表と検査の文書は、〔V02 s033.b0174–0182〕を追われて慌てる場面とし、来歴の語りを b0040 から始める。人物の台帳の 131 の経路には、話し方の八行と関係の四行がない。関係の表の四行は、番号のない猫とする。経路の注は、三つの話し方の行を話し手の決まらない行に入れる。WW-V-0745 は、語りの一文を台詞とする。WW-LW-0634 は、力の届く範囲と、離れた後のことを強く書く。V02 局所単位は、人々の前で鳴く場面に牢の行を引き、昔の名を初めて人に言ったと書く。
- **Transition:** REVISE。
- **Revised formulation:** 取り乱すのは、投げられた時である〔V02 s033.b0159–0180〕。来歴は〔V02 s033.b0034–0068〕。経路に WW-V-0734〜0736、0740〜0741、0743、0745〜0746、WW-REL-0684、0689（この人から）、0685、0688（この人へ）を足す。関係の表の猫は WW-SUB-131 である。WW-V-0745：〔V02 s033.b0072〕は語りの文なので、話すという印を外す。WW-LW-0634：愛情を注ぐのは人々の殆どである〔V02 s033.b0061〕。猫が離れた後に愛情が消え、人々が次々と国を離れたことは、語り手が後でルシエから聞く〔V02 s033.b0265〕ので、猫の話だけが支えではない。局所単位：人々の前で鳴くのは〔V02 s031.b0269–0275〕である（〔V02 s031.b0368〕は牢）。昔の名については、呼ばれなくなった名を語り手に言ったとだけ書く〔V02 s033.b0226–0236〕。初めてとは言わない。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** WW-X-0727 の UNRESOLVED は、ほかの単位の猫との縁の話で、第十四章の中の話し手を揺らさない。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 131 と 136 の経路、関係の表、資格の行。検査の文書の 7.3 節。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-131 の経路（V02）（単位の行）、V02 の話し方の注（経路の注）、WW-REL-0684（向き）、WW-REL-0685（向き）、WW-REL-0688（向き）、WW-REL-0689（向き）。地図の WW-LW-0634（道の欄）。資格の表の 131 の行の誤りは、肖像を置く時に足す新しい行で正す。今ある行は変えていない。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 131 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9071 — サビーネの招きと、受けた叱りと、王女であった時

- **Former version, formulation and boundary:** WW-REL-0920 は、サビーネが謝罪を受けるとし、イレイナを招くとする。WW-REL-0919 は二つの所在が合わない。WW-PS-0915 は、語り手を招いたとする。V03 精読 74 行と 285 行は、旅の後に王女になったと読める。V03 局所単位は、語る順、返事の相手、裏門で見たことの効き目、招いた人を、本文より強く書く。検査の文書の 7.3 節は、普通の国にするという考えと、裏での手立てを書く。
- **Transition:** REVISE（狭める）。
- **Revised formulation:** WW-REL-0920：〔V03 s018.b0129–0131〕は叱る言葉で、謝罪を受ける場面ではない。招いた人は書かれず、招待されとだけある〔V03 s018.b0337〕。味見役に呼んだことは、イレイナが言い当て、サビーネが認める〔V03 s018.b0359–0360〕。WW-REL-0919：勧めは〔V03 s018.b0269〕、承知は〔V03 s018.b0283〕、招きは〔V03 s018.b0337〕。WW-PS-0915：王宮で迎える、と書く。V03 精読：初めて会った時から王女である〔V03 s018.b0235–0241〕。局所単位：常体の問い〔V03 s018.b0127〕は名乗り〔V03 s018.b0112〕の後である。相手を名で呼ぶ〔V03 s018.b0264〕より前、と書く。語り手の相槌〔V03 s018.b0348〕は、旅人の見方の話〔V03 s018.b0347〕への返事で、普通が一番という言葉〔V03 s018.b0351〕への返事ではない。裏門で見た仕組み〔V03 s018.b0158〕が考えを変えたというのは推論（低から中）である。安い菓子の手立ては語り手に明かし、国の人々に明かすかは書かれない〔V03 s018.b0356–0358〕。7.3 節：普通の国が幸せだという考えと、安い材料で菓子を広める手立て。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** サビーネの計らいで招かれたという読みは残る（低から中。WW-OE-0933）。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 165 の経路、関係の表。検査の文書の 7.3 節。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-REL-0920（道の欄）、WW-REL-0919（道の欄）、WW-SUB-165 の経路（V03）。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 165 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9072 — ほうきの噓の所在、礼と詫び、物に戻ること

- **Former version, formulation and boundary:** 資格の表と検査の文書は、人に噓をつく所を〔V03 s021.b0490–0553〕とする。人物の台帳の 188 は、ほかの主体と結ぶ縁はないとする。WW-PS-0923 と WW-REL-0938 は、詫びを遮ったこと、物に戻ることを事実として書く。WW-REL-0937、WW-OP-0927、WW-K-0934 は、感謝を口にしないとする。WW-OP-0925、WW-E-1018 と V03 局所単位も、遮られた言葉を詫びとする。WW-V-0942 と V03 局所単位は、偽りの身分の台詞の語尾を〈ですわ〉とする。WW-OE-0965 には、後の巻の候補がない。
- **Transition:** REVISE（狭める）。
- **Revised formulation:** 噓の所在は〔V03 s021.b0509–0551〕と〔V03 s021.b0572〕である。縁は WW-X-1221（中、WW-SUB-278 と）がある。遮られた言葉の中身は書かれず、それを詫びと取るのは、ほうき自身の推し量りである〔V03 s021.b0646–0649〕〔V03 s021.b0654〕。物に戻る場面はなく、願いを言う所で切れ、同じ章の結びで戻っていたと分かる〔V03 s021.b0647–0659〕〔V03 s023.b0030–0031〕。助けた礼は門の外で口にする〔V03 s021.b0646〕。口にしないのは、ふだん運んでくれることへの感謝〔V03 s023.b0022–0026〕である。WW-V-0942 の語尾は〈ですの〉〔V03 s021.b0223〕と〈ませんわ〉〔V03 s021.b0238〕〔V03 s021.b0503〕〔V03 s021.b0505〕〔V03 s021.b0539〕で、初めの四つは身分を偽る前〔V03 s021.b0509〕にあり、残る一つはベッドに言う。WW-OE-0965：WW-X-1221 が立つ場合（中）の候補として、V04 の人の姿で話すほうき〔V04 s025.b0262〕を足す。ほうきの姿で話す所〔V04 s030.b0087〕は、人の姿の答えにはならない。OPEN のまま。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** 遮られた言葉が詫びであった見込みは高い。前の手紙に詫びがある〔V03 s021.b0027–0028〕からである。それでも、地の文が事実として言うのではない。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 188、187 の経路、関係の表、資格の行。地図の WW-OE-0965。検査の文書の 7.3 節。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-188（Alias or hidden-identity boundary）、WW-REL-0938（境界の状態、道の欄）、WW-REL-0937（道の欄）、WW-SUB-187 の経路（V03）、WW-SUB-188 の経路（V03）。地図の WW-OE-0965（道の欄）。資格の表の 188 の行の誤りは、肖像を置く時に足す新しい行で正す。今ある行は変えていない。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 188 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。詫びの点は、肖像の突き合わせの検査者も挙げた。

### WW-R-9073 — WW-C-0911 を v2 に改める

- **Former version, formulation and boundary:** WW-C-0911.v1（V03 別冊）。エステルが親友を二度殺しかけたとする。V03 局所単位 2023 行も同じ。
- **Transition:** REVISE（出来事の数え方。中心の読みと強さは変えない）。
- **Revised formulation:** 一度目は、三年前に親友を処刑した。殺しかけたのではない。二度目は、十年前の少女の首を絞め、時間切れで離れた。全文は論証の台帳の WW-C-0911.v2。
- **Decisive evidence:** 〔V03 s025.b0174〕〔V03 s025.b0176〕〔V03 s027.b0039–0046〕。
- **Competing interpretation disposition:** 少女と親友を同じ人とみるかは WW-X-0982 による。ほかの対抗は v1 のまま。
- **Affected atlas, persona, study and model routes:** 論証の台帳の索引。人物の台帳の 202。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0911.v2 の全文、WW-C-0911.v1（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 202 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9074 — エステルの住む所、処刑の命、帰った後の記憶、ほか

- **Former version, formulation and boundary:** WW-REL-0955 は、エステルが国を離れて暮らすとし、王が処刑を命じたとする。WW-REL-0951 は、処刑を国王の命とし、抱く所を〔V03 s025.b0354〕とする。WW-REL-0950 は、何も覚えていないとし、やる気のないのをエステルの応対とする。WW-REL-0949 は、処刑を知る所を〔V03 s025.b0119〕とする。WW-V-0955 は、〈きみ〉から名へ移るとする。WW-LW-0926 は、魔力の源を足りなく書く。V03 局所単位は、漢字の単数の自称を二例とし、エステルが仲良しの家族を知っていたと書く。
- **Transition:** REVISE（狭める）。
- **Revised formulation:** 0955：国に住む〔V03 s025.b0078–0105〕。離れたのは修行の五年〔V03 s025.b0161–0163〕である。王と国民は急かしたとだけ言われる〔V03 s025.b0176〕。〔V03 s025.b0164〕は、王が務めに招く行である。0951：抱くのは〔V03 s025.b0333〕。0950：イレイナの名は覚えている〔V03 s027.b0063〕。忘れたのは、セレナと、遡ったことである〔V03 s027.b0070〕。やる気がないと言われるのはイレイナである〔V03 s025.b0095–0098〕。0949：処刑を聞くのは〔V03 s025.b0174–0176〕。0955（話し方）：〈きみ〉と名は並んで使われる〔V03 s025.b0140〕〔V03 s025.b0149〕〔V03 s027.b0063〕。0926：血と、削って溜めた魔力と、今ある魔力の全部〔V03 s025.b0192–0196〕。鐘は〔V03 s027.b0042–0046〕。WW-K-0942、WW-REL-0952：少女が後で確かに悟る所は WW-K-9001 に置く。局所単位：漢字の単数は三例〔V03 s025.b0287〕〔V03 s025.b0372〕〔V03 s025.b0374〕。仲良しと書かれるのは二人の友人関係〔V03 s025.b0159–0160〕で、一家についてのエステルの言葉はない。WW-X-0982：黒い布が、語られた計画〔V03 s025.b0277〕〔V03 s025.b0391〕と少女の認めた計画〔V03 s025.b0460–0462〕で合うことを記録に足す。強さは変えない。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** 王の側が実質は命じたという読みは残るが、本文の言葉は急かす段までである。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 202 の経路、関係の表。地図の WW-LW-0926 と WW-X-0982。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-REL-0955（境界の状態、道の欄）、WW-REL-0950（境界の状態、道の欄）、WW-REL-0951（道の欄）、WW-REL-0949（道の欄）、WW-SUB-202 の経路（V03）。地図の WW-X-0982（Evidence of identity or analogy）、WW-LW-0926（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 202 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9075 — 少女セレナの計画、説明、エステルへの見方、番号の札

- **Former version, formulation and boundary:** WW-REL-0954 と WW-OP-0943 は、強盗を装って殺したとする。人物の台帳の WW-SUB-206 は、母が少女の申告の中だけに出るとする。WW-REL-0952 は、行いの順が前後する。検査の文書の 7.3 節の 204 は、虐げられて壊れたという本人の説明とし、エステルをどう思っていたかの材料を一つだけ挙げる。人物の台帳の札のいくつかは、括弧の途中で切れている。
- **Transition:** REVISE（文を狭める。札は機械の直し）。
- **Revised formulation:** 0954、0943：両親を殺したと言い、強盗を装う計画だったと認める〔V03 s025.b0452〕〔V03 s025.b0461–0462〕。語り手が見た時は変装していない〔V03 s025.b0442〕。布は荷から出る〔V03 s025.b0465–0466〕。206：父と母は、語り手の話にも両親として出る〔V03 s025.b0378〕。倒れていた三人〔V03 s025.b0434〕の中にいることは、問いと答え〔V03 s025.b0450〕〔V03 s025.b0452〕からの推論である。0952：刺した後で弱いと言い〔V03 s025.b0434〕〔V03 s025.b0448〕、親友はいないと言い〔V03 s025.b0471〕、もっと真面目に刺せばよかったと言い〔V03 s025.b0498〕、絞められて人殺しと言う〔V03 s027.b0010〕。7.3 節：虐げられていたから殺したという本人の説明。壊れていたと少女について言うのは語り手である〔V03 s025.b0487〕。エステルへの見方の材料は、名を思い出すこと〔V03 s025.b0471–0474〕のほかに、弱いという評〔V03 s025.b0448–0449〕、言い当てて喜ぶこと〔V03 s025.b0475–0477〕、笑いながら名を呼ぶこと〔V03 s025.b0498〕〔V03 s025.b0506〕、人殺しという言葉〔V03 s027.b0010〕がある。ただし、それは十年後のエステルに向く。子どもの頃のエステルをどう思っていたかは、名を思い出す所しか材料がない。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** 壊れてたという本人の言葉〔V03 s025.b0456〕は、家を言うのか自分を言うのか決まらない。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 203、204、206、208 の行、経路の見出し、関係の表、資格の行。検査の文書の 7.3 節。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-206（First unit and basis there）、WW-SUB-182（Allowed naming at this frontier）、WW-SUB-192（Allowed naming at this frontier）、WW-SUB-199（Allowed naming at this frontier）、WW-SUB-200（Allowed naming at this frontier）、WW-SUB-203（Allowed naming at this frontier）、WW-SUB-208（Allowed naming at this frontier）、WW-SUB-218（Allowed naming at this frontier）、WW-SUB-232（Allowed naming at this frontier）、WW-SUB-203 の経路（見出し）、WW-REL-0934（札）、WW-REL-0936（札）、WW-REL-0939（札）、WW-REL-0940（札）、WW-REL-0941（札）、WW-REL-0946（札）、WW-REL-0948（札）、WW-REL-0951（札）、WW-REL-0955（札）、WW-REL-0956（札）、WW-SUB-175 の経路（見出し）、WW-SUB-182 の経路（見出し）、WW-SUB-192 の経路（見出し）、WW-SUB-199 の経路（見出し）、WW-SUB-208 の経路（見出し）、WW-SUB-218 の経路（見出し）、WW-SUB-232 の経路（見出し）、WW-SUB-169（Allowed naming at this frontier）、WW-SUB-175（Allowed naming at this frontier）、WW-REL-0929（札）、WW-REL-0954（道の欄）、WW-REL-0952（道の欄）、WW-SUB-204 の経路（V03）。資格の表の 204 の行の誤りは、肖像を置く時に足す新しい行で正す。今ある行は変えていない。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 204 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。札の切れは、検査の分析者が同じ形を台帳の全体で探して足した。

### WW-R-9076 — サヤ：教え子の時と、第五巻の振る舞い

- **Former version, formulation and boundary:** WW-PS-1206 は、サヤを後輩の魔女とし、修行と言われて挑むとする。WW-REL-1213 は、先輩として慕い、勧めに従うとする。WW-PS-1540 は、自分は人気の魔女と思い込むとし、語り手と戦うとする。WW-PS-0303 は、隠したことを、偽りの陳述ではなく、真である文の選び方によるとする。WW-OE-1209 には、イレイナが前にサヤへもハンカチを渡したことが挙がっていない。
- **Transition:** REVISE（狭める）。
- **Revised formulation:** 1206：魔女見習いを目指す教え子である〔V04 s015.b0013〕。語り手の分のきのこも皿に移され、二人ぶんほどになった皿に絶望する〔V04 s015.b0015–0020〕。1213：魔法を教わる相手〔V04 s015.b0003〕で、渡されて絶望する所で段が切れ、食べたかは書かれない〔V04 s015.b0019–0020〕。数日後に食い違いに気付いて言い返す〔V04 s015.b0029–0032〕。1540：楽な仕事と喜び〔V05 s027.b0010〕、かわいいという声に振り返る〔V05 s027.b0085–0088〕。語り手とは同じ側に立って推し量りを出す〔V05 s029.b0109–0116〕。戦わないとは言わない〔V05 s029.b0243〕。0303：在りかについて噓の答えをした文はない、とだけ言う。相手を誤らせうる言葉はある〔V01 s009.b0216〕〔V01 s009.b0225〕。妹に甘えてきたという語り手の解釈は、後の巻の本人の言葉〔V05 s027.b0171〕が、甘えていたという部分だけを支える。1209：イレイナが、初めて会った日にサヤへハンカチを渡したこと〔V01 s009.b0085–0086〕を足す。OPEN のまま。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** サヤが初めから騙したという読みも、好意だけで弁護する読みも採らない。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 002 の経路、関係の表。地図の WW-OE-1209。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-REL-1213（道の欄）、WW-SUB-002 の経路（V01）、WW-SUB-002 の経路（V04）、WW-SUB-002 の経路（V05）。地図の WW-OE-1209（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 002 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9077 — フラン：捕まった時の行いと、経歴の表

- **Former version, formulation and boundary:** WW-V-1546 は、三つの台詞をイレイナとシーラに向けたものとし、常体は最後だけとする。WW-OP-1513、WW-PS-1515 と V05 局所単位は、一人で待って捕まるとする。WW-PS-0631 は、書いた時期が書かれないとだけ言う。検査の文書の 8.6.2 節は、シーラが加わってから半年とし、魔女名を貰う時を故郷に帰る頃とし、国に魔法使いが多いことを二つの学校を別とみる材料にする。
- **Transition:** REVISE（狭める）。
- **Revised formulation:** 1546：〔V05 s029.b0328〕はイレイナの身体のサヤに、〔V05 s029.b0424〕はサヤに、〔V05 s029.b0550〕は語り手に向く。常体は後の二つに混じる。1513、1515：一人で新聞から情報を探り〔V05 s017.b0123〕、向こうから来るなら好都合だと言い〔V05 s017.b0138–0141〕、話の途中で囲まれる〔V05 s017.b0149–0153〕。0631：国王が荷を買ったのは十年くらい前という話〔V02 s025.b0092〕があるので、書いたのはそれより前になる（伝聞）。8.6.2 節：半年は、シーラが見習いになった後の旅の長さである〔V05 s019.b0038–0040〕。加わってから見習いになるまでの長さは、すぐとだけ書かれる。魔女名は、師匠が故郷へ戻った頃に貰う〔V05 s019.b0041〕。魔法使いが多いこと〔V01 s029.b0100〕は、魔女がいないこと〔V05 s019.b0002〕と食い違わないので、別とみる材料としては弱い。二つの章の部屋の作りは合う〔V01 s029.b0361〕〔V01 s029.b0371〕〔V05 s015.b0004〕〔V05 s015.b0006〕。訪ねた国の部屋が V05 の語りの部屋だとみる材料で（WW-R-9035）、故郷の学校かどうかは決めない。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** 二つの学校が同じか別かは決まらないまま（WW-OE-9001）。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 003 の経路。検査の文書の 8.6.2 節。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-003 の経路（V02）、WW-SUB-003 の経路（V05）。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 003 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9078 — ユーリィの章：日付、コーヒー、涙、手紙、向き

- **Former version, formulation and boundary:** WW-OP-1202 は、語り手のしたことをユーリィの選びとする。WW-PS-1204 は、毒と信じたコーヒーを押しつけるとし、涙を三度否認するとする。WW-PS-1203 は、語り手を看板娘、口説かれる日々とし、反対の証拠にほかの人の行いを挙げる。V04 局所単位は、喫茶店の再会を翌日、人形を見張って吐くのを五日間、出したコーヒーにクスリが入っていたとし、見届けられないという言葉をボスの本心のように書く。WW-REL-1204 は敵意から憧れ、WW-REL-1206 は依存から自立とする。WW-K-1204 は、クスリを吐き気の原因と決める。WW-C-1204.v1 は、対抗の欄に命題と同じことを書く。V04 の主精読は、父の噓を知りながら受け入れると書く。検査の文書と資格の表は、自分の語りを二つの区間、再会を翌日とし、構えを冷たい殺し屋とする。
- **Transition:** REVISE（狭める。担い手は改める）。
- **Revised formulation:** OP-1202：選ぶのは語り手（WW-SUB-236）で、相手は男である〔V04 s012.b0097–0099〕。毒の誤信ではなく、匂いで気付いた語り手の対処を示す〔V04 s012.b0087〕。PS-1204：薬の入ったコーヒーを出す〔V04 s012.b0064〕。本人が毒という語を使うのは、後でコーヒー一般について言う所〔V04 s012.b0121〕だけで、毒入りと言うのは語り手である〔V04 s012.b0098〕。涙の否認は、三つの場面の五つの台詞にある〔V04 s012.b0244〕〔V04 s012.b0247〕〔V04 s014.b0052〕〔V04 s014.b0182〕〔V04 s014.b0184〕。内面の語りではなく、台詞である。手紙は、初めはイレイナの物として受け取り〔V04 s014.b0104–0111〕、一年後に中身で父の物と知る〔V04 s014.b0176–0178〕。PS-1203：客である〔V04 s012.b0041〕〔V04 s012.b0056〕。口説かれるのは初日の一度である〔V04 s012.b0068–0100〕。手紙を書いたのはボス、渡したのは語り手である。日付：再会は、ユーリィが解雇を告げられた日と同じ日である〔V04 s014.b0007〕〔V04 s014.b0040〕。吐くと書かれるのは四日目までで、五日目は店に来ることだけが書かれる〔V04 s012.b0151–0155〕。REL-1204：解雇の日には、一生恨むと言う〔V04 s014.b0043〕。一年後には恨みの言葉はなく、教わったことを認め〔V04 s014.b0197〕、ハンカチを持つ〔V04 s014.b0201〕。憧れは推論に置く。REL-1206：自立は、旅先の言葉〔V04 s014.b0192〕〔V04 s014.b0217〕からの推論である。K-1204：自分のクスリが原因だという読みは推論（中から高）で、何の薬か、なぜ吐くかは開いたままにする（WW-OE-1205）。二つの行は、この形で両立する。V-1204：〔V04 s012.b0252〕は地の文ではなく、語り手への台詞である。V-1206：〔V04 s014.b0028〕はユーリィへの台詞である。LW-1203：〔V04 s012.b0026〕はユーリィの地の文、〔V04 s012.b0060〕は店員に化けたユーリィの台詞で、店長と客の言ではない。別冊と局所単位の〈見届けられない〉は、本人の言い方の引き写しで、理由は WW-OE-1207 のまま。主精読：受け取った時の噓は、封筒の中身についてのイレイナの言葉である〔V04 s014.b0178〕。父の芝居まで悟ったかは WW-OE-1206 のまま開く。噓で娘を守るという所は、読みの印を付ける。WW-C-1204.v1：対抗は、本当に毒を盛ったという読みに読み替える。命題と強さは変えない。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** クスリが原因でないという読みは、日課の後に吐くという順〔V04 s012.b0008–0011〕で弱い。それでも、地の文は原因を言わない。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 236、237 の経路、関係の表、資格の行。論証の台帳の索引。検査の文書の 7.3 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-1204.v1（道の欄）。人物の台帳の WW-SUB-237 の経路（V04）、WW-SUB-236 の経路（V04）、WW-REL-1204（道の欄）、WW-REL-1206（道の欄）、WW-SUB-238 の経路（V04）。地図の WW-LW-1203（道の欄）。資格の表の 237 の行の誤りは、肖像を置く時に足す新しい行で正す。今ある行は変えていない。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 237 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。WW-K-1204 の点は、肖像の突き合わせの検査者も挙げた。

### WW-R-9079 — ボスの手紙の話し方と、見届けられないという言葉

- **Former version, formulation and boundary:** WW-V-1210 は、〔V04 s014.b0235〕をユーリィの語りとする。WW-OE-1207 は、見届けられない理由の候補に病、身の危険、組織の事情を挙げる。
- **Transition:** REVISE（担い手を改める。開いた所は変えない）。
- **Revised formulation:** 〔V04 s014.b0235〕は、ボスの手紙の追伸である〔V04 s014.b0232–0236〕。同じ決まり文句を、娘の語り〔V04 s014.b0218〕と父の手紙が分け合う。WW-OE-1207：本人が言うのは、この世界が汚れていることと、だから離れたいのかと言われて認めることまでである〔V04 s014.b0142–0145〕。三つの候補のどれにも行の支えはない。OPEN のまま。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** なし。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 238 の経路。地図の WW-OE-1207。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-238 の経路（V04）、WW-SUB-237 の経路（V04）。地図の WW-OE-1207（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 238 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9080 — ヴィオラの章：接近と拒み、王の頼み、口調、手話の通訳

- **Former version, formulation and boundary:** WW-REL-1226 は、アトリがヴィオラに近づき、好意をもつとする。WW-REL-1225 は、拒まれた後の接近を書かない。WW-REL-1228 は、語り手への依頼とする。WW-REL-1231 と WW-PS-1217 は、国王が命じ、国への忠誠があるとする。WW-V-1233 と局所単位は、長音が真剣な八つの発話で落ちるとする。WW-V-1237 は、毒の言い方の対を足りなく書く。WW-LW-1211 と局所単位は、手話の意味がすべてヴィオラを通るとする。局所単位は、国王がアトリに試食させるとする。WW-COV-1205 に、口絵のヴィオラの紹介文の記載がない。
- **Transition:** REVISE（狭める）。
- **Revised formulation:** 1226：思いは拒む〔V04 s018.b0317〕〔V04 s018.b0321〕〔V04 s020.b0013〕。返事〔V04 s018.b0322〕と、調査の付き合い〔V04 s018.b0202–0203〕は続ける。〔V04 s018.b0214〕は人から聞いた話である。1225：拒まれても近づき続ける〔V04 s018.b0232〕〔V04 s020.b0030–0034〕〔V04 s020.b0083〕〔V04 s020.b0116〕。毒見の役にアトリを出すのもヴィオラである〔V04 s020.b0068〕。1228：おねだりは、和解の交渉を引き受ける時に長へ向けて言う〔V04 s018.b0273–0280〕。語り手には、髪を撫でる触れ方もある〔V04 s018.b0122〕。1231、PS-1217：命令でも忠誠でもなく、弱みを握られた頼みである〔V04 s018.b0158〕〔V04 s018.b0167〕〔V04 s018.b0180〕〔V04 s018.b0186–0187〕。1233：ふざけた台詞でも長音のないものがあり〔V04 s018.b0120〕〔V04 s020.b0028〕〔V04 s020.b0030〕〔V04 s020.b0033〕、毒の説明の初めの台詞には付く〔V04 s020.b0100–0104〕。毒の説明で落ちるのは〔V04 s020.b0107〕〔V04 s020.b0111〕〔V04 s020.b0118〕である。真剣さの印とみる強さは中とする。1237：毒の言い方の対は〔V04 s020.b0077〕と〔V04 s020.b0111〕、語り手は〔V04 s020.b0092〕。1211：解説を通るのは一部である〔V04 s018.b0312–0320〕〔V04 s020.b0004〕〔V04 s020.b0127〕〔V04 s020.b0146–0148〕。二人のやりとり〔V04 s018.b0321–0346〕には通訳が書かれない。試食：ヴィオラが言い出し、国王は料理を命じる〔V04 s020.b0068–0069〕。COV-1205：口絵にヴィオラの紹介文があることを添える（台詞ではない。美少女考古学者の名乗りに〈自称〉と付き、優れた学者だが性格に難があるという趣旨）〔V04 画像 images/00004.jpeg、配置 s004.b0001〕。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** 長音が落ちることを真剣さの印とみる読みは残る。反例のため、一つで使わない。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 259、261 の経路、関係の表。地図の WW-LW-1211。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-REL-1226（道の欄）、WW-REL-1225（道の欄）、WW-REL-1228（道の欄）、WW-REL-1231（道の欄）、WW-SUB-258 の経路（V04）、WW-SUB-261 の経路（V04）。地図の WW-LW-1211（道の欄）、WW-U-1206（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 261 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。口絵は、第二の評価者と検査の分析者がそれぞれ開いて読んだ。

### WW-R-9081 — WW-C-1209 と WW-C-1210 を v2 に改める

- **Former version, formulation and boundary:** WW-C-1209.v1 は、毒見が誓約を成り立たせるとし、強さを命題の中で高い、強さの欄で中から高とする。対抗の欄は命題と同じである。WW-C-1210.v1 も、対抗の欄が命題と同じで、強さが二つある。V04 局所単位 804 行と主精読 142 行は、毒見が誓いを成り立たせるとする。
- **Transition:** REVISE。
- **Revised formulation:** 1209：国王は毒見の前に、同意し〔V04 s020.b0056〕、誓約書を交わしている〔V04 s020.b0059〕。疑いは誓いの後に出て〔V04 s020.b0066〕、毒見はその疑いを消す〔V04 s020.b0068–0088〕。強さは中から高にそろえる。対抗は、手紙の真相が国王を止めた、という読み。1210：ヴィオラが言うのは、合図が原因だろうということまでで、どちらがどう取ったかの二つの読みは、読み手のものと分ける。強さは低から中にそろえ、対抗に、住民が好戦的だから、兵が荒らしに来たから、向こうが先に敵意を向けたから、の三つを置く。全文は論証の台帳の v2。
- **Decisive evidence:** 〔V04 s020.b0056〕〔V04 s020.b0059〕〔V04 s020.b0066〕〔V04 s020.b0068–0088〕〔V04 s020.b0132–0133〕〔V04 s018.b0179〕〔V04 s018.b0194〕〔V04 s018.b0242〕〔V04 s020.b0150〕。
- **Competing interpretation disposition:** 1209 では、毒見がなければ国王が誓いを破ったかもしれない、という読みは残る。
- **Affected atlas, persona, study and model routes:** 論証の台帳の索引。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-1210.v2 の全文、WW-C-1209.v2 の全文、WW-C-1209.v1（道の欄）、WW-C-1210.v1（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 261 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9082 — シーラ：内面の声、月のブローチ、修行と妹、〈あんた〉、伏せ字の暴露

- **Former version, formulation and boundary:** 資格の行と 7.3 節は、内面の語りは一度もないとする。WW-OE-1554 は、月のブローチの意味を位の印か私物かで開く。V05 主精読は、サヤが妹に頼るのを見て二人を離したと書く。検査の文書の B-16 は、弟子を早く魔女にするために妹を帰らせたと書く。WW-V-1517 は、〈あんた〉を和解の後だけとする。WW-K-1530、V05 主精読、V05 局所単位は、暴露を後ろの人に気付かなかった結果とする。
- **Transition:** REVISE（狭める）。WW-OE-1554 は閉じる（CLOSED_BY_LATER_DISCLOSURE。答えは前の巻にあるが、使える値の中でいちばん近い）。
- **Revised formulation:** 内面：本人の語りは一度もない。V03 の三人称の声が短く内面に触れる〔V03 s031.b0394〕〔V03 s031.b0404–0405〕。ブローチ：協会に登録した人が着ける印である〔V02 s022.b0057〕〔V02 s022.b0160〕。シーラは協会の魔女である〔V03 s029.b0036〕。位の印でも私物でもない。修行：すぐ魔女になるための修行をさせたかったから帰らせた、とだけ言う〔V05 s029.b0438〕。だれの修行かは書かれない。妹を見て離したのではなく、人に頼る傾向があると言う。〈あんた〉：フランに〈あんた〉と言う前に、親しくない協会の役員に〈あんたら〉と言う〔V05 s017.b0056〕。複数で相手も違うので反証ではなく、関係の指標とみる読みの対抗の材料として足す。暴露：シーラは、目の前にイレイナがいるのに、と言う〔V05 s029.b0314〕。後ろのサヤが見えていないというのは、語り手の推し量りである〔V05 s029.b0320〕。本人の前だったと言う台詞〔V05 s029.b0323〕が、うっかりか、わざとかは決まらない。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** うっかりという読みが素直である。からかいの流れ〔V05 s029.b0314〕〔V05 s029.b0321〕があるので、わざとという読みも残す。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 220 の資格の行。地図の WW-OE-1554。検査の文書の 7.3 節と、付録の写しではない評価の節の B-16。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-220 の経路（V05）。地図の WW-OE-1554（道の欄、状態）。資格の表の 220 の行の誤りは、肖像を置く時に足す新しい行で正す。今ある行は変えていない。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 220 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9083 — 師匠の名付けの場面と、挿絵

- **Former version, formulation and boundary:** 検査の文書の 7.3 節と 9.1 節の E1-1 は、魔女名の意味を当てられて拗ねるとする。WW-V-1519 は、卑語を弟子への言葉とする。人物の台帳の WW-SUB-308 は、名も容姿も出ないとする。
- **Transition:** REVISE（狭める）。
- **Revised formulation:** すねて黙るのは、たとえが通じないと言われた時である〔V05 s019.b0050–0053〕。シーラに意味を推し量られると、頰が赤くなる〔V05 s019.b0053–0054〕。卑語〔V05 s017.b0003〕は依頼の相手へ向く。挿絵〔V05 画像 images/00013.jpeg、配置 s016.b0001〕に師匠が描かれるという読みは、低から中の推論で、イレイナとみる読みもある。検査の分析者は画像を開いていない。
- **Decisive evidence:** 〔V05 s019.b0050–0054〕〔V05 s017.b0003〕。
- **Competing interpretation disposition:** 挿絵の人は決めない。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 308。検査の文書の 7.3 節と 9.1 節の E1-1。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-SUB-308（Reference as the text establishes it）、WW-SUB-308 の経路（V05）。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 308 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9084 — WW-C-1524 を v2 に改める

- **Former version, formulation and boundary:** WW-C-1524.v1（V05 別冊）。予言は光景で当たり、意味で外れる、高い。
- **Transition:** REVISE（命題を狭め、強さを中から高に下げる）。
- **Revised formulation:** 別れの予言に限る。泣くことと出ていくことは当たり、向きが逆だと語り手が言う。これからも不幸な予言を続けるという中身は、当たったか決まらない。泣く理由は、街の人が分かっていると告げられたことで、別れと切り離せない。全文は論証の台帳の v2。
- **Decisive evidence:** 〔V05 s025.b0506–0507〕〔V05 s025.b0569–0577〕〔V05 s025.b0579–0581〕。
- **Competing interpretation disposition:** 予言は意味でも当たったという読みは、続きの中身が決まらない限り残る。
- **Affected atlas, persona, study and model routes:** 論証の台帳の索引。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-1524.v2 の全文、WW-C-1524.v1（道の欄）。地図の WW-LW-1522（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 328 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9085 — アネモネ：第一章の夜の材料、〈かも〉の用例、関係の向き、言い直しの札

- **Former version, formulation and boundary:** WW-T-1502 は、甲と乙の材料を一つずつ挙げる。WW-V-1536 は、語り手の評を本人の発話の用例に入れる。WW-REL-1545 は、不吉な言葉で警告し、気づかいとする。V05 局所単位 1065 行は、告白の全体を SELF_REPORT とする。
- **Transition:** REVISE（狭める）。WW-T-1502 は材料を足し、傾きは変えない。
- **Revised formulation:** T-1502：乙の側の弱い材料に、昼から話していること〔V05 s011.b0011〕と空腹〔V05 s011.b0045〕がある。第八章では、昼は別れて調べ、話は夕食の後である〔V05 s025.b0255–0258〕。甲の側に、昨日聞いたという台詞〔V05 s011.b0021〕、その日に語った話〔V05 s011.b0033〕を足す。最後の夜には話がほとんど語り尽くされていたこと〔V05 s025.b0372–0373〕は、前からの範囲の中にある。V-1536：〔V05 s025.b0177〕と〔V05 s025.b0488〕は語り手の評で、評の所在に〔V05 s025.b0211〕を足す。発話の用例は〔V05 s025.b0188〕〔V05 s025.b0455〕〔V05 s025.b0480〕〔V05 s025.b0487〕〔V05 s025.b0490〕〔V05 s025.b0506〕。間は、ダッシュ、読点、点線の三つの形で入る。昔話の中で引かれる予言〔V05 s025.b0010〕〔V05 s025.b0015〕〔V05 s025.b0020〕〔V05 s025.b0024〕と、役人の娘への予言〔V05 s025.b0297〕に〈かも〉はない。REL-1545：感謝されない形を自分で選ぶ〔V05 s025.b0475–0479〕。局所単位：本人の言葉と示す印は〔V05 s025.b0466〕までで、〔V05 s025.b0467–0479〕は地の文の言い切りである。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** 地の文の言い切りも、本人の話の言い直しと読むのが自然である。札の限りを示すだけで、中身は変えない。
- **Affected atlas, persona, study and model routes:** 地図の WW-T-1502。人物の台帳の 328 の経路。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-REL-1545（道の欄）、WW-SUB-328 の経路（V05）。地図の WW-T-1502（Supporting evidence、Contrary evidence）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 328 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9086 — クチナシ：礼の言葉、文通、知った時、関係の状態

- **Former version, formulation and boundary:** WW-PS-1505、WW-REL-1506 と V05 局所単位は、罰に感謝を書くとする。局所単位は、筆談の語に社畜を挙げ、語り手一人への礼はないとする。WW-PS-1514 は、だるいと本人が書くとする。WW-K-1503 は、効果を語り手から知るとする。WW-REL-1506 は、縁は切れたとする。WW-REL-1508 には、鳩との後の材料がない。検査の文書の 7.3 節の 296 は、怠けたいと言うとし、二つの単位が WW-X-1510 で確認済みとする。
- **Transition:** REVISE（狭める）。
- **Revised formulation:** 礼の文字〔V05 s012.b0255〕は、給料の約束と昼食を抜く罰を合わせた台詞〔V05 s012.b0254〕の直後である。罰への感謝とみるのは、語り手の評〔V05 s012.b0256〕である。社畜は語り手の言葉〔V05 s012.b0212〕で、筆談の丁寧体は局長に対してだけという限りも、語り手への筆談〔V05 s012.b0021〕〔V05 s012.b0023〕〔V05 s012.b0447〕〔V05 s012.b0449〕で外れる。語り手への礼は〔V05 s012.b0150〕にある。だるいは語り手の要約〔V05 s013.b0475〕で、本人が書くのは〔V05 s013.b0078〕。効果をいつ知ったかは書かれず、遅くとも新聞を読み上げられた時である〔V05 s012.b0437–0444〕（推論）。局長との縁は、自首したと伝えられる所〔V05 s012.b0435–0444〕までが書かれる。鳩とは、後の章で捜し物を頼み〔V05 s013.b0267〕、怠けを見る〔V05 s013.b0530–0532〕。WW-X-1510 が結ぶのは二つの章の語り手で、クチナシは名と手紙で結ばれる〔V05 s012.b0307〕〔V05 s013.b0335〕。休む暇がないと言う人〔V05 s012.b0021〕〔V05 s012.b0163〕である。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** 帽子の下での礼を罰への感謝とみる読みは、語り手の評として残る。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 296 の経路、関係の表。検査の文書の 7.3 節。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-REL-1506（境界の状態、道の欄）、WW-REL-1508（道の欄）、WW-SUB-296 の経路（V05）。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 296 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9087 — WW-C-1502 を v2 に改め、強さを中に下げる

- **Former version, formulation and boundary:** WW-C-1502.v1 と WW-LW-1502（V05 別冊）。書面の決まりは、帽子が生む振る舞いを本人が規則として語り直したもの、中から高。
- **Transition:** DOWNGRADE。
- **Revised formulation:** 三つの経路は、どれも、説明書の推奨が職場で決まりとして伝わったという対抗と両立する。局長の言葉〔V05 s012.b0249〕は、仕事を忘れよと言った上で話すのを許すので、仕事の間の決まりがあることとも合う。強さは中とする。全文は論証の台帳の v2。
- **Decisive evidence:** 〔V05 s012.b0249〕〔V05 s012.b0377〕。
- **Competing interpretation disposition:** 決まりという言葉の出どころについては、対抗と命題が並んで残る。帽子の働きは動かない。WW-C-1538.v2 の八つの強さは、もう中なので変えない。
- **Affected atlas, persona, study and model routes:** 論証の台帳の索引。地図の WW-LW-1502。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-1502.v2 の全文、WW-C-1502.v1（道の欄）。地図の WW-LW-1502（道の欄）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 296 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9088 — プルメリア：誤配を知らないこと、結末の場所、父への言葉、恋の札

- **Former version, formulation and boundary:** WW-K-1508、WW-PS-1511、V05 局所単位 347 行は、王女が誤配を知らなかったとする。WW-REL-1513、WW-U-1503 と関係の表は、国を出たとする。WW-REL-1515 は元国王から王女への行で、逆の向きを父への手紙だけとする。WW-OP-1511 は、処刑を待つ選択肢を挙げる。局所単位 403 行は、恋愛の感情を本文が確かに示すとする。検査の文書の 7.3 節は、第二章をチラシの名だけとする。
- **Transition:** REVISE（狭める）。
- **Revised formulation:** 誤配を知らないというのは、語り手の推し量りである〔V05 s013.b0392–0393〕。二人が歩くのは、同じ国の大通りである〔V05 s013.b0516–0519〕〔V05 s013.b0545〕。出たのは城である。語り手は、王女がこの日を最後に国から消えたと言う〔V05 s013.b0446〕が、表向きの名目は病気療養で〔V05 s013.b0447〕、二人が国を出る場面は書かれない。父について王女は、号外は父の作らせた物で自分の意思ではないと言い〔V05 s013.b0149–0151〕、心配をかけたと言い〔V05 s013.b0426〕、許しがないとうつむく〔V05 s013.b0461–0462〕。処刑は王女の言葉で〔V05 s013.b0406〕、父は死刑まではいかないと言う〔V05 s013.b0187〕。恋の言葉は文面に強くある〔V05 s013.b0367〕〔V05 s013.b0376〕〔V05 s013.b0383〕が、本人は色恋に興味がないと言う〔V05 s013.b0402〕ので、手紙の外では名を付けない。打ち明ける段にも語尾の〈わ〉は五つの台詞にあり〔V05 s013.b0400〕〔V05 s013.b0402〕〔V05 s013.b0407〕〔V05 s013.b0419〕〔V05 s013.b0426〕、減るとは言えない。第二章には、写真と〔V05 s012.b0055–0056〕、評判と〔V05 s012.b0059–0061〕、二通目の手紙〔V05 s012.b0293〕がある。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** 本人の否認は照れとも読め、語り手は真に受けない〔V05 s013.b0403–0404〕〔V05 s013.b0453〕。恋愛という読みは、強い推論として残る。
- **Affected atlas, persona, study and model routes:** 人物の台帳の 301 の関係の表。検査の文書の 7.3 節。
- **Propagation status:** 2026-12-23 に適用した。人物の台帳の WW-REL-1513（境界の状態、道の欄）、WW-REL-1515（道の欄）、WW-SUB-301 の経路（V05）。地図の WW-U-1503（道の欄）。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 301 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9089 — ミナ：第一巻の同じ名の人と、箱を守る行い

- **Former version, formulation and boundary:** WW-R-1521 の対抗の欄と V05 主精読 785 行、V05 局所単位 1189 行は、第一巻のミナに姉も東国の出身もないとする。WW-OP-1551 は、煙の前の行動なので愛着の証拠になるとする。
- **Transition:** REVISE（狭める）。WW-X-1554 と WW-X-9004 は変えない。
- **Revised formulation:** 第一巻のミナに姉や東国の出身があるかは、書かれない。別の人とみる材料は、村の男の娘で、北の国へ行ったまま所在が分からないことである。姿の材料が別の人とみる側に付くのは、第十章の語り手を灰色の髪のイレイナとみる時だけである（WW-X-0308、可能、中）。その章は、語り手の髪の色を書かない。第一巻のミナは、第十章の語り手と瓜二つだと言われ〔V01 s022.b0084〕、第五巻のミナは黒髪である〔V05 s029.b0081〕。二人のミナが似るとは書かれない。WW-OP-1551：愛着の証拠とみる強さは中とし、箱と任務を守るという対抗〔V05 s027.b0142–0161〕を置く。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** 第一巻のミナとの同名は、なお偶然とみる。
- **Affected atlas, persona, study and model routes:** 論証の台帳の WW-R-1521。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-R-1521（Competing interpretation disposition）。人物の台帳の WW-SUB-335 の経路（V05）。凍結した文は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 335 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9090 — 十六人の数え方（WW-X-9002 と三つの条件）

- **Former version, formulation and boundary:** WW-X-9002 と検査の文書の 3.1.3 節と 8.4.3 節は、十六人のうち髪を切られたのは二人とし、語り手が十六人の一人であることを条件とする。
- **Transition:** REVISE（数の言い方を狭める。強さと条件の数は変えない）。
- **Revised formulation:** 数えた十六人は、初めの十四人と二人で〔V03 s032.b0190–0192〕、短髪の〈私〉は後から来る〔V03 s032.b0278–0287〕〔V03 s032.b0338〕。髪を切られた二人は、集まった〈私〉のうちの主人公と短髪の〈私〉で〔V03 s032.b0385–0391〕、短髪の〈私〉は数えた十六人に入らない。条件は、語り手が、集まった〈私〉の一人であること、と読み替える。
- **Decisive evidence:** 〔V03 s032.b0190–0192〕〔V03 s032.b0385–0391〕。
- **Competing interpretation disposition:** 第八章の言う十六人〔V05 s025.b0269〕を、短髪の〈私〉も含むゆるい数え方とみる読みは残る。どちらでも、残るのは二人である。
- **Affected atlas, persona, study and model routes:** 地図の第二部の WW-X-9002。検査の文書の 3.1.3 節と、8.4.3 節の二つの所。
- **Propagation status:** 2026-12-23 に適用した。地図の第二部の WW-X-9002（Evidence of identity or analogy、Confidence）、WW-X-1541（Competing grouping）。検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 001 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9091 — WW-C-9003 を v2 に改める：決まりが外れるのは一度

- **Former version, formulation and boundary:** WW-C-9003.v1。贈り物は受け取らないという決まりは、二例とも、その場で外れる。検査の文書の 3.2.2 節も、二度とも受け取るとする。
- **Transition:** REVISE（二例のうち一例を外す）。
- **Revised formulation:** 決まりを言うのは二度で、貰って外れるのは、飾りの一度だけである〔V02 s022.b0474–0483〕。第一巻では、貰う前に去ろうと考えていて〔V01 s031.b0290–0299〕、花は降って過ぎる〔V01 s031.b0302–0315〕。受け取ったとは書かれない。全文は論証の台帳の v2。
- **Decisive evidence:** 上の所在。
- **Competing interpretation disposition:** 花を浴びて喜ぶことを、受け取ったとみる読みは残る。その場合も、物は残らない。
- **Affected atlas, persona, study and model routes:** 論証の台帳の WW-C-9003.v1。検査の文書の 3.2.2 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-9003.v2 の全文、WW-C-9003.v1（Current authority）。地図の WW-X-0656（Meaningful variation）。凍結した文と検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 001 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9092 — フランの師が母であること（WW-C-0921 の条件）

- **Former version, formulation and boundary:** WW-C-0921.v1 と検査の文書の 3.6 節は、母か父かは言わないとする。
- **Transition:** REVISE（欄だけを狭める。命題と強さは変えない）。
- **Revised formulation:** V05 の師匠は女性である〔V05 s017.b0015〕〔V05 s019.b0023〕。V05 の師匠が、V03 第七章の手紙の受け手（WW-SUB-172）と同じ人なら、親は母である。同一が中から高の推論（WW-X-1518）なので、母というのも推論に置く。〔外部知識の混入の疑い〕
- **Decisive evidence:** 〔V03 s019.b0008〕〔V05 s017.b0015〕〔V05 s019.b0023〕。
- **Competing interpretation disposition:** フランに二人の師がいたという読みでは、父も残る。
- **Affected atlas, persona, study and model routes:** 論証の台帳の WW-C-0921。検査の文書の 3.6 節。
- **Propagation status:** 2026-12-23 に適用した。論証の台帳の WW-C-0921.v1（Support）。検査の文書は書き換えず、この節の終わりの〈凍結した文の正誤〉の表に挙げた。
- **Reviewer and date:** 肖像 026 の書き手の報告。忠実性の査読が原文で確かめ、検査の分析者が開き直した（2026-12-23）。

### WW-R-9093 — 別の旅の魔女の足場：四つの縁の対抗の欄

- **Former version, formulation and boundary:** WW-X-0301、WW-X-0309、WW-X-0626、WW-X-0713 の対抗の欄は、別の旅の魔女の足場、または兆しがないとする。
- **Transition:** REVISE（欄だけ）。縁の強さは変えない。WW-X-0308 は WW-R-9019 で直してある。
- **Revised formulation:** 第三巻は、灰色の髪の別の魔女〔V03 s028.b0071〕と、似た昔の旅の魔女〔V03 s028.b0232–0234〕を出す。足場がないと言えるのは、それぞれの巻の中だけである。
- **Decisive evidence:** 〔V03 s028.b0071〕〔V03 s028.b0232–0234〕。
- **Competing interpretation disposition:** 第三巻の二つの所が同じ人を指すかは決めない。どちらも、これらの場面の旅人だという材料はない。
- **Affected atlas, persona, study and model routes:** 地図の四つの縁。
- **Propagation status:** 2026-12-23 に適用した。地図の WW-X-0301（Competing grouping）、WW-X-0309（Competing grouping）、WW-X-0626（Competing grouping、Meaningful variation）、WW-X-0713（Competing grouping）。
- **Reviewer and date:** 前の適用の報告の 6.3 節で残した点。検査の分析者が原文を開いた（2026-12-23）。

### 凍結した文の正誤（WW-CP-01、本文は書き換えない）

凍結した精読、別冊、取引記録、寄与は書き換えない。次の文は、右の WW-R が名指す。

| 凍結した所 | 誤り | 名指す WW-R |
|---|---|---|
| V01 精読 890、903、1044 行 | 0393、0394、0404 の選択の規則と判別 | 9004、9017、9005 |
| V01 精読 313、459 行、V01 別冊 5859、5896、5919 行 | 0345、0348、0350 | 9027 |
| V01 別冊 5273 行 | 0310 | 9031 |
| V02 精読 236 行 | 第一巻第六章の一文を旅の規則とし、崩れると言う。正しくは WW-C-0651 のとおり、規則として立てられていない | 9039 |
| V02 精読 238、254、295、299、303、311、503、515、519、523、531、543、559 行 | 0653、0639、0646、0642、0643、0644、0649 | 9003、9006〜9011 |
| V02 別冊 3569、3662、3688、3704、3723、3754 行 | 0622、0672、0698、0714、0733、0764 | 9031、9027 |
| V03 精読 229、756、757 行 | 0934、0609、0610 | 9030、9032、9033 |
| V03 単位 2109、2160、2353 行、V03 別冊 2520、2815、2816、2819、2822、2824、2825、2886、2978、2985 行 | 0912、0992、0903、0904、0906、0909、0911、0931、0989 | 9029、9030、9031 |
| V04 精読 168、219、491、494、641 行、V04 別冊 3631、3633 行 | 1206、1221、1202、1208 | 9031、9017 |
| V05 精読 243、246、250、264、551、570、572、573、579、905、922、923 行 | 1538、1506、1528、1530、0905、0609、0610 | 9013〜9015、9017、9032〜9034 |
| V05 単位 77、393 行、V05 別冊 3950、4103 行、取引記録 WW-TX-0005 第 6 節 C-4 | 1541、1506、1530、1538 | 9026、9013、9014、9015 |

次は、肖像の仕事が見つけた誤りである。書いた本人と忠実性の査読が原文で確かめ、検査の分析者が開き直した。

| 凍結した所 | 誤り | 名指す WW-R |
|---|---|---|
| V01 別冊 3182、3105、4986、4998、2081 行 | WW-REL-0381、0374、WW-C-0374、0375、WW-PS-0354 | 9040〜9042、9046 |
| V01 精読 146 行、V01 局所単位 2466、2554 行 | 〈若い〉、手紙を書いた者の数、句の作り手 | 9043、9040 |
| V03 別冊 2846 行、V03 局所単位 289 行 | WW-X-0907 | 9044 |
| V04 別冊 908、1446、3025、3070、3117、3634 行 | WW-PS-1202、1221、WW-V-1242、1287、WW-OP-1241、WW-T-1209 | 9047、9048、9051、9052 |
| V04 精読 170 行、V04 局所単位 1379 行 | WW-T-1209 | 9051 |
| V04 局所単位 1445、1584 行 | 姉妹の年の順 | 9049 |
| V04 精読 491 行、V04 局所単位 1490 行 | 第七章から第九章は病と言う（WW-C-1202） | 9017 |
| V04 別冊 1808、1822、2812、2830、3058、3060、3061 行 | WW-PS-1234、WW-REL-1252、1253、WW-V-1275、1277、1278 | 9053〜9055 |
| V04 精読 286、318 行、V05 精読 363 行 | アヴィリアについての文の所在と番号 | 9058 |
| V05 別冊 901、2795 行、V05 局所単位 849 行 | WW-OE-1531、WW-REL-1536 | 9057、9056 |
| V05 別冊 1597、1599、3266 行、V05 局所単位 857 行 | 不殺の言と行 | 9050 |

次は、肖像の仕事の後の訂正が名指す文である。書いた本人、忠実性の査読、突き合わせの検査の報告を、検査の分析者が原文で開き直した（2026-12-23）。適用の前に、第二の評価者が全部の行を開いて見た。

| 凍結した所 | 誤り | 名指す WW-R |
|---|---|---|
| V01 別冊 960、1199、2168、3244 行 | WW-LW-0344、WW-OE-0470、WW-PS-0360、WW-REL-0387 | 9065 |
| V01 別冊 2892、3756 行 | WW-REL-0355、WW-OP-0382 | 9066 |
| V01 別冊 5710 行 | WW-X-0333 | 9067 |
| V01 別冊 1256 行 | WW-PS-0303 | 9076 |
| V01 精読 593 行 | 父の言い分 | 9065 |
| V01 精読 360 行 | アベルの手紙 | 9067 |
| V01 局所単位 1959、2064 行 | 疎まれていること（本人の見方）、試したこと | 9066 |
| V02 別冊 808、2000、2011、2810 行 | WW-OE-0638、WW-REL-0636、WW-REL-0637、WW-OP-0625 | 9059 |
| V02 別冊 497、2011、2022、2066、2077、2088、2658 行 | WW-LW-0613、WW-REL-0637、WW-REL-0638、WW-REL-0642、WW-REL-0643、WW-REL-0644、WW-V-0648 | 9061 |
| V02 別冊 1005 行 | WW-PS-0609 | 9068 |
| V02 別冊 332、333、1261、2187、2971 行 | WW-K-0634、WW-K-0635、WW-PS-0625、WW-REL-0653、WW-E-0691 | 9069 |
| V02 別冊 728、2764 行 | WW-LW-0634、WW-V-0745 | 9070 |
| V02 別冊 1357 行 | WW-PS-0631 | 9077 |
| V02 別冊 3646 行 | WW-X-0656 | 9091 |
| V02 精読 341、647 行 | 妹の死を認めたこと | 9061 |
| V02 精読 92 行 | 追い出された訳 | 9069 |
| V02 精読 333 行 | 決まりが外れる数 | 9091 |
| V02 局所単位 1039 行 | 妹の死を認めたこと | 9061 |
| V02 局所単位 2171、2285 行 | 鳴く場面の所在、昔の名 | 9070 |
| V02 局所単位 1311 行 | 決まりが外れる数 | 9091 |
| V03 別冊 313 行 | WW-K-0942 | 9064 |
| V03 別冊 1081、1617、1628 行 | WW-PS-0915、WW-REL-0919、WW-REL-0920 | 9071 |
| V03 別冊 305、806、1209、1815、1826、2355、2423、2425、2597 行 | WW-K-0934、WW-OE-0965、WW-PS-0923、WW-REL-0937、WW-REL-0938、WW-V-0942、WW-OP-0925、WW-OP-0927、WW-E-1018 | 9072 |
| V03 別冊 2760 行 | WW-C-0911.v1 | 9073 |
| V03 別冊 606、1947、1958、1969、2013、2368 行 | WW-LW-0926、WW-REL-0949、WW-REL-0950、WW-REL-0951、WW-REL-0955、WW-V-0955 | 9074 |
| V03 別冊 1980、2002、2441 行 | WW-REL-0952、WW-REL-0954、WW-OP-0943 | 9075 |
| V03 精読 74、285 行 | 王女であった時 | 9071 |
| V03 局所単位 881、949、967、1047 行 | 裏門の知識の効き目、問いの順、招いた人、返事の相手 | 9071 |
| V03 局所単位 1482、1486、1512、1545 行 | 詫び、偽りの身分の語尾 | 9072 |
| V03 局所単位 2023 行 | 出来事の数 | 9073 |
| V03 局所単位 1904、1961 行 | 一家の仲、自称の数 | 9074 |
| V04 別冊 811、1012、2098 行 | WW-OE-1209、WW-PS-1206、WW-REL-1213 | 9076 |
| V04 別冊 320、385、928、956、1936、1972、2987、2989、3078、3294 行 | WW-K-1204、WW-LW-1203、WW-PS-1203、WW-PS-1204、WW-REL-1204、WW-REL-1206、WW-V-1204、WW-V-1206、WW-OP-1202、WW-C-1204.v1 | 9078 |
| V04 別冊 809、2993 行 | WW-OE-1207、WW-V-1210 | 9079 |
| V04 別冊 35、193、529、1320、2314、2332、2368、2422、3016、3020 行 | WW-COV-1205、WW-U-1206、WW-LW-1211、WW-PS-1217、WW-REL-1225、WW-REL-1226、WW-REL-1228、WW-REL-1231、WW-V-1233、WW-V-1237 | 9080 |
| V04 別冊 3394、3414 行 | WW-C-1209.v1、WW-C-1210.v1 | 9081 |
| V04 精読 334 行 | だれの噓か | 9078 |
| V04 精読 142 行 | 毒見と誓いの順 | 9081 |
| V04 局所単位 162、196、200、203、216、220、258 行 | 再会の日、クスリの同定、吐いた日の数、毒の同定、読みの印 | 9078 |
| V04 局所単位 765、787、828 行 | 通訳の範囲、言い出した人、長音の範囲と強さ | 9080 |
| V04 局所単位 804 行 | 毒見と誓いの順、強さ | 9081 |
| V05 別冊 918、4045、4046、4087、4088 行 | 開いた端の行の中の 1560 の強さ、WW-X-1517、WW-X-1518、WW-X-1559、WW-X-1560 | 9063 |
| V05 別冊 1435 行 | WW-PS-1519 | 9064 |
| V05 別冊 1631 行 | WW-PS-1526 | 9068 |
| V05 別冊 2023 行 | WW-PS-1540 | 9076 |
| V05 別冊 1323、3240、3260 行 | WW-PS-1515、WW-V-1546、WW-OP-1513 | 9077 |
| V05 別冊 318、924、3211 行 | WW-K-1530、WW-OE-1554、WW-V-1517 | 9082 |
| V05 別冊 3213 行 | WW-V-1519 | 9083 |
| V05 別冊 705、3848 行 | WW-LW-1522、WW-C-1524.v1 | 9084 |
| V05 別冊 2957、3230、4009 行 | WW-REL-1545、WW-V-1536、WW-T-1502 | 9085 |
| V05 別冊 291、1043、1295、2255、2291 行 | WW-K-1503、WW-PS-1505、WW-PS-1514、WW-REL-1506、WW-REL-1508 | 9086 |
| V05 別冊 345、3444 行 | WW-LW-1502、WW-C-1502.v1 | 9087 |
| V05 別冊 117、296、1211、2381、2417、3258 行 | WW-U-1503、WW-K-1508、WW-PS-1511、WW-REL-1513、WW-REL-1515、WW-OP-1511 | 9088 |
| V05 別冊 3298 行 | WW-OP-1551 | 9089 |
| V05 精読 225、235、237、599 行 | 1517、1518、1559、1560 の強さ | 9063 |
| V05 精読 355 行 | 暴露の原因、離した理由 | 9082 |
| V05 精読 135 行 | 予言の当たり外れ | 9084 |
| V05 精読 245 行 | 決まりの強さ | 9087 |
| V05 精読 785 行 | 書かれないこと | 9089 |
| V05 局所単位 519、1229 行 | 1518、1560 の強さ | 9063 |
| V05 局所単位 857 行 | 嫉妬の原因 | 9068 |
| V05 局所単位 509、527 行 | 捕まった時の行い | 9077 |
| V05 局所単位 561、1219、1341 行 | 対抗の材料〈あんたら〉、暴露の原因、ブローチの意味 | 9082 |
| V05 局所単位 1075、1151 行 | 予言の当たり外れの限り、予言の当たり外れ | 9084 |
| V05 局所単位 1065 行 | 札の限り | 9085 |
| V05 局所単位 223、239、241 行 | だれの言葉か、礼の所在、礼の向き | 9086 |
| V05 局所単位 173 行 | 決まりの強さ | 9087 |
| V05 局所単位 347、381、403 行 | 推し量りの主、語尾の〈わ〉、恋の札 | 9088 |
| V05 局所単位 1189 行 | 書かれないこと | 9089 |

次は、凍結した [検査の文書](checkpoints/WW_CP_01_CHECKPOINT.md) の文の正誤である（2026-12-23）。文書は書き換えない。左の文は文書にそのまま残り、今の読みは右の文と、名指す WW-R にある。文の一部だけを写した所がある。その残りの部分は、この訂正では判断していない。

文書の 13 節の写しと、9 節、14 節、15 節の処分の記録には、表に挙げていない所にも、古い強さと古い言い方が残る（例えば、WW-X-1518 と WW-X-1560 の高い、贈り物が二度とも受け取られること）。13 節の新しい行の写しには、後の版が入っていない。今の文は台帳にある。

| 検査の文書の所 | 文書にある文 | 正しい文 | 名指す WW-R |
|---|---|---|---|
| 3.1.3 節の三つの群の後の段落（148 行） | 髪を切られたことも、十六人のうち二人だけの出来事である | 髪を切られたことも、集まった〈私〉のうち二人だけの出来事である | 9090 |
| 3.2.2 節（182 行） | 二度とも、その後で受け取る。二度目は、 | 一度目は、去ろうとするうちに花が降り、受け取ったとは書かれない〔V01 s031.b0299–0315〕。二度目は、その後で受け取り、 | 9091 |
| 3.2.2 節（183 行） | 見つけた限り二度言われ、二度ともその場で外れる。 | 見つけた限り二度言われ、貰って外れるのは二度目だけである。 | 9091 |
| 3.4 節の表、恋人から新婚の旅行者への行（276 行） | 二人の口調 | 語尾と敬語の型。自称の書き方〔V02 s014.b0194〕〔V05 s021.b0175〕と呼びかけの語〔V02 s014.b0321〕〔V05 s021.b0386〕は違う | 9068 |
| 3.6 節の表（330 行） | 源の文が言う〔V03 s019.b0008〕。母か父かは言わない | 源の文が言う〔V03 s019.b0008〕。その文は母か父かを言わない。V05 の師匠が手紙の受け手（WW-SUB-172）と同じ人なら母である〔V05 s017.b0015〕〔V05 s019.b0023〕（推論）〔外部知識の混入の疑い〕 | 9092 |
| 3.6.4 節の 3（342 行） | 贈り物を受け取らないという旅人の決まりは、見つけた二例とも、言われたその場で外れる。 | 贈り物を受け取らないという旅人の決まりは、二度言われ、貰って外れるのは一度だけである。 | 9091 |
| 5.3.1 節の 5（693 行） | V05 の師匠と、V03 の師（WW-X-1517、高い）、手紙の受け手（WW-X-1518、高い）。 | V05 の師匠と、V03 の師（WW-X-1517、中）、手紙の受け手（WW-X-1518、中から高）。 | 9063 |
| 5.3.1 節の 6（694 行） | V05 の師匠と、作者（WW-X-1560、高い）。 | V05 の師匠と、作者（WW-X-1560、中から高）。 | 9063 |
| 5.3.1 節、7 の道（700 行） | 行が上限を WW-X-1518 の高いに置き、中から高にとどめたのは正しい。 | 行の中から高は変えない。1518 も中から高に下げたので、二つは同じ強さになる。受け手がイレイナの親で、師匠が女性なので、受け手だとすれば母でないことはほとんどない。母の語の傍点〔V05 s029.b0531〕は、第二の道の材料に数えない。 | 9063 |
| 5.3.1 節、強さの不揃い（702 行） | 強さの不揃いが一つある（2026-12-23 の追記）。V05 の師匠は、V03 の師と高い（1517）、手紙の受け手とも高い（1518）で結ばれる。 | V05 の師匠は、V03 の師と中（1517）、手紙の受け手と中から高（1518）で結ばれる。0986 の中と合うので、不揃いはない。 | 9063 |
| 5.3.1 節、強さの不揃い（702 行） | V05 の二つで 0986 を上げてはならない。三つを一緒に見直す。 | V05 の二つで 0986 を上げてはならない。三つは一緒に見直した。1517 は中、1518 は中から高、0986 は中のままである。 | 9063 |
| 5.3.1 節、結論（704 行） | 母と受け手（高い）、師匠と受け手（高い）、師匠と作者（高い）の三本を別々に保ち | 母と受け手（高い）、師匠と受け手（中から高）、師匠と作者（中から高）の三本を別々に保ち | 9063 |
| 7.3 節の 220、欠け（1048 行） | 内面の語りは一度もない。V03 の囮 | 本人の語りは一度もない。内面は V03 の三人称の声が短く触れる〔V03 s031.b0394〕〔V03 s031.b0404–0405〕。V03 の囮 | 9082 |
| 7.3 節の 296、反例（1077 行） | 怠けたいと言うのに、誤配の処理の後で | 辞めたいと書くのに〔V05 s013.b0078〕、誤配の処理の後で | 9086 |
| 7.3 節の 296、同一（1079 行） | 二つの単位の旅路の段は WW-X-1510 で確認済み。 | 二つの単位は、名と手紙で結ぶ〔V05 s012.b0307〕〔V05 s013.b0335〕。WW-X-1510 が結ぶのは語り手である。 | 9086 |
| 7.3 節の 301、単位（1095 行） | V05 1503（1502 はチラシの名だけ）。 | V05 1503。1502 には、写真と評判〔V05 s012.b0055–0061〕と、二通目の手紙〔V05 s012.b0293〕が出る。 | 9088 |
| 7.3 節の 237、理由（1106 行） | 二つの区間に自分の語りがある。 | 四つの区間に自分の語りがある〔V04 s012.b0003〕〔V04 s012.b0104〕〔V04 s014.b0004〕〔V04 s014.b0172〕。 | 9078 |
| 7.3 節の 237、理由（1106 行） | 翌日は語り手と過ごし〔V04 s014.b0043–0116〕 | 同じ日に語り手と過ごし〔V04 s014.b0043–0116〕 | 9078 |
| 7.3 節の 237、反例（1107 行） | 冷たい殺し屋の構えは、涙を否認する言葉の繰り返しで崩れる〔V04 s012.b0244〕〔V04 s014.b0182–0185〕 | スパイを気取る構え〔V04 s012.b0161〕〔V04 s012.b0231〕は、涙を否認する言葉の繰り返しで崩れる〔V04 s012.b0244〕〔V04 s014.b0182–0185〕 | 9078 |
| 7.3 節の 308、反例（1127 行） | 二人を共にあるものとして名付け、意味を当てられて拗ねること〔V05 s019.b0050–0054〕 | 二人を共にあるものとして名付け〔V05 s019.b0050〕、意味を推し量られて赤くなること〔V05 s019.b0053–0054〕 | 9083 |
| 7.3 節の 188、理由（1136 行） | 人に噓をつき〔V03 s021.b0490–0553〕 | 人に噓をつき〔V03 s021.b0509–0551〕〔V03 s021.b0572〕 | 9072 |
| 7.3 節の 238、注意（1150 行） | 人を殺すかどうかは、語り手の推量による所がある〔V04 s014.b0143〕。状態の行がない（7.7 節）。 | 人を殺すかどうかは、語り手の推量による所がある〔V04 s014.b0143〕。状態の行は WW-PS-9006〜9009。 | 9064 |
| 7.3 節の 131、理由（1166 行） | 追われて慌て〔V02 s033.b0174–0182〕 | 投げられて取り乱し〔V02 s033.b0159–0180〕 | 9070 |
| 7.3 節の 131、理由（1166 行） | 飼い猫だった来歴を語り〔V02 s033.b0040–0068〕 | 飼い猫だった来歴を語り〔V02 s033.b0034–0068〕 | 9070 |
| 7.3 節の 204、反例（1197 行） | 虐げられて壊れたという本人の説明〔V03 s025.b0452–0456〕 | 虐げられていたから殺したという本人の説明〔V03 s025.b0452–0456〕 | 9075 |
| 7.3 節の 204、欠け（1198 行） | エステルをどう思っていたかは、いないと言った親友としてすぐ名を思い出すこと〔V03 s025.b0471–0474〕しか材料がない。 | 子どもの頃のエステルをどう思っていたかは、いないと言った親友としてすぐ名を思い出すこと〔V03 s025.b0471–0474〕しか材料がない。十年後のエステルへの言葉は別にある〔V03 s025.b0448–0449〕〔V03 s025.b0475–0477〕〔V03 s025.b0498〕〔V03 s025.b0506〕〔V03 s027.b0010〕。 | 9075 |
| 7.3 節の 165、反例（1217 行） | 普通の国にするという考えと、その裏で菓子を広める手立て〔V03 s018.b0349–0357〕 | 普通の国が幸せだという考えと、安い材料で菓子を広める手立て〔V03 s018.b0349–0357〕 | 9071 |
| 7.3 節の 028、理由（1226 行） | 偽の恋人に話を合わせ〔V01 s024.b0020–0058〕 | 偽の恋人に応じ、相手が本物ではないことを、自分から告げ〔V01 s024.b0020–0058〕 | 9066 |
| 7.3 節の 028、注意（1230 行） | **注意：** 一晩の会話だけである。 | **注意：** 夕食より前の、一度の面会だけである。 | 9066 |
| 7.4.2 節の表の 213（1258 行） | 308 との縁は高いの可能（WW-X-1517）。 | 308 との縁は中の可能（WW-X-1517）。 | 9063 |
| 7.5 節の表の D（1317 行） | 028 は一晩の会話 | 028 は一度の面会 | 9066 |
| 7.7 節の 2（1336 行） | 196 と 204 も同じである。 | 状況ごとの状態の行がないのは、202 と 196 である。238、204、308 の行は WW-PS-9001〜9011 として足した。 | 9064 |
| 評価の記録、WW-X-9002 の節（1598 行） | 二つを合わせれば、十六人のうちで残るのは二人である。 | 二つを合わせれば、集まった〈私〉のうちで残るのは二人である。 | 9090 |
| 評価の記録、三つの条件（1604 行） | V05 の語り手が、あの十六人の中にいること。 | V05 の語り手が、あの日に集まった〈私〉の中にいること。 | 9090 |
| 評価の記録の B-16（1622 行） | シーラは、弟子を早く魔女にするために妹を帰らせたと言う〔V05 s029.b0438〕。 | シーラは、すぐ魔女になるための修行をさせたかったから帰らせたと言う〔V05 s029.b0438〕。だれの修行かは言わない。 | 9082 |
| 8.6.2 節の表（1709 行） | シーラが加わってから半年ほど三人で旅をした。師匠が故郷に帰る頃に魔女名を受け、旅の後は故郷に戻って先生になった | シーラが見習いになってから半年ほど三人で旅をした。師匠が故郷へ戻った頃に魔女名を受け、旅の後は故郷に戻って先生になった | 9077 |
| 8.6.2 節の表（1711 行） | 小説に憧れて、旅をしながら書いていた時期があり、金に困っていた | 小説に憧れて、旅をしながら書いていた時期があり、金に困っていた。書いた物は十年くらい前に売られている〔V02 s025.b0092〕（伝聞） | 9077 |
| 8.6.2 節、二つの学校（1714 行） | 別とする側の材料は、V01 の国に魔法使いがそれなりに多く〔V01 s029.b0100〕、語り手が故郷と言わないことで、推論は中にとどまる。 | 別とする側の材料は、語り手が V01 の国をフランの故郷と言わないことで、推論は中にとどまる。V01 の部屋と V05 の部屋の作りは合う〔V01 s029.b0371〕〔V05 s015.b0004〕（WW-R-9035）。これは、V05 の語りの場所が V01 の国だとみる材料で、故郷かどうかは決めない。 | 9077 |
| 評価の記録の E1-1（1914 行） | 魔女名の意味を当てられると、拗ねて黙り、頰を赤くする〔V05 s019.b0050–0054〕。 | 魔女名のたとえが通じないとすねて黙り〔V05 s019.b0051–0053〕、意味を推し量られると頰を赤くする〔V05 s019.b0053–0054〕。 | 9083 |
| 11 節の表（2292 行） | 238、202、204、196、308 の状況ごとの状態の行 | 202、196 の状況ごとの状態の行（238、204、308 は足した） | 9064 |
| 11 節の表（2291 行） | `WW-X-0986`、1517、1518 の強さの釣り合い、WW-X-1212 の再検討 | WW-X-1212 の再検討。0986、1517、1518 の強さは定めた（中、中、中から高） | 9063 |

*Added 2026-12-23 (WW-TX-0006).* WW-R-1801 and WW-R-1803 to 1805 come from WW-MAIN-V06. WW-R-1801 revises WW-C-9002. WW-R-1803 to 1805 confirm three V06 narrator edges at the name tier; they change no edge of V01 to V05. WW-R-1802 was a proposed confirmation of WW-X-1801; the reviewer withdrew the disposition at the closure check, the row was taken out, and the number stays unused. The edges are in [part 2 of the atlas](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md). The rows are mechanical copies of section I of the [V06 reading](readings/WW_MAIN_V06_READING.md); 〈D〉, 〈E 3〉 and 〈F 1〉 in them are sections of that reading and 〈別冊 L〉 is section L of the [V06 annex](registers/WW_MAIN_V06_REGISTER_ANNEX.md). The review dispositions are in section 6 of the [transaction record](transactions/WW-TX-0006/WW_TX_0006_TRANSACTION_RECORD.md).

### WW-R-1801 — WW-C-9002 を v2 に改める：偽りの報告は二度、信じられる範囲は狭まる

- **Former version, formulation and boundary:** WW-C-9002.v1。出来事の有無はほぼ信じられ、手段の報告は、はっきりした形で一度破られる。見分けの条は、手段ではなく出来事の有無について、名のある語り手の地の文が後で覆ること。範囲は V01 から V05 の終わりまで。
- **Transition:** REVISE（例を一つ足し、信じられるとする範囲を狭め、確度を中に下げる）。
- **Revised formulation:** はっきりした偽りの報告は二度見つかる。ほぼ信じられるとするのは、外から見える行いと発言が起きたことに限る。物が何か、行いの効き目、人の状態の報告は、そこに入れない。見分けの条も替えた。新しい条は、名のある語り手が地の文で起きたと述べた、外から見える行いか発言が、起きていなかったと、後の本文で分かること。確度は、中から高から、中に下げた。範囲は V06 の終わりまで。全文は WW-C-9002.v2。
- **Decisive evidence:**〔V06 s017.b0194〕〔V06 s017.b0200–0201〕〔V06 s017.b0313〕。薬が効いて思考力を失ったという変化は、起きていない。
- **Competing interpretation disposition:** 前の版の見分けの条は、第六巻第三章で満ちたと読む。効き目を出来事に数えなければ満ちていないとも言えるが、その数え方は、例を見た後で選んだものになる。だから、条を守ったとは言わず、命題を狭めたと言う。新しい条も例を知って書いたので、既に読んだ六巻では試しにならない。見せかけの内側から書いた戯れだという読みは残る。その場面の近くに、中身が偽りだという合図は見つからない。策があることだけは言われる〔V06 s017.b0198〕。
- **Affected atlas, persona, study and model routes:** 論証の台帳の WW-C-9002.v1（Current authority に、v2 への道を足す）。肖像 001 の第三節と第十六節は、前の版を引く。この巻の WW-C-1807、WW-C-1824、予想 WW-F-1808。
- **Propagation status:** 精読、別冊、統合の記録に反映した。累積の台帳には、巻の締めで適用する。 2026-12-23 に写した（WW-TX-0006 の巻の締め）。
- **Reviewer and date:** 査読の R-03（重い所見）を主任が原文で確かめて採った。2026-12-23。

### WW-R-1803 — WW-X-1807 を SAME_REFERENT_CONFIRMED にする（名の段）

- **Former version, formulation and boundary:** WW-X-1807（第三章の語り手 WW-SUB-352 と WW-SUB-001）は、候補の段で POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。名の段だけ。旅路の段は WW-X-1808 のまま UNRESOLVED である。
- **Decisive evidence:** 手紙が灰の魔女イレイナと名指し〔V06 s017.b0007〕、その手紙は本人が書き、自分の写真を付けた〔V06 s017.b0345–0346〕。語り手のいない結びの三人称も、灰の魔女と呼ぶ〔V06 s019.b0004〕。
- **Competing interpretation disposition:** 別人が名と魔女名を借りている、という案は、本人の手紙に寄らない結びの三人称が退ける。手紙の中身は偽りだが、偽るのは行いで、名ではない。
- **Affected atlas, persona, study and model routes:** D の第三章、E 3、F 1、別冊 L。
- **Propagation status:** 精読と別冊に反映した。累積の地図の縁には、巻の締めで写す。 2026-12-23 に写した（WW-TX-0006 の巻の締め）。
- **Reviewer and date:** 第六巻の査読、同定の表の第 2 行、CONFIRM（名の段のみ）。主任が原文で確かめた。2026-12-23。

### WW-R-1804 — WW-X-1809 を SAME_REFERENT_CONFIRMED にする（名の段）

- **Former version, formulation and boundary:** WW-X-1809（第四章の語り手 WW-SUB-359 と WW-SUB-001）は、候補の段で POSSIBLE_SAME_REFERENT、とても高い。候補の支えは、ほうきの魔法と本であった。本を外した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。名の段だけ。旅路の段は WW-X-1810 のまま UNRESOLVED である。
- **Decisive evidence:** ほうきが名を呼び〔V06 s020.b0017〕〔V06 s020.b0030〕、本人は自分のほうきを自分の魔法で人の姿にする〔V06 s020.b0040〕。物を人の姿にする魔法は、第三巻の語り手が自分で作ったものである〔V03 s019.b0097〕〔V03 s021.b0362〕。師のフランは、人の姿にするものは自分も作ったことがないと書く〔V03 s019.b0022〕。
- **Competing interpretation disposition:** 同じ名の別の魔女が、同じ魔法を自分で作ったという案は、支える材料がない。〈ニケの冒険譚〉はほかの人も読む本なので、支えから外した。ほうきが既刊のほうきと同じかは、別の縁（WW-X-1811、中）で、ここでは使わない。
- **Affected atlas, persona, study and model routes:** D の第四章、E 3、F 1、別冊 L。
- **Propagation status:** 精読と別冊に反映した。累積の地図の縁には、巻の締めで写す。 2026-12-23 に写した（WW-TX-0006 の巻の締め）。
- **Reviewer and date:** 第六巻の査読、同定の表の第 3 行、CONFIRM（名の段のみ）。主任が原文で確かめた。2026-12-23。

### WW-R-1805 — WW-X-1814 を SAME_REFERENT_CONFIRMED にする（名の段）

- **Former version, formulation and boundary:** WW-X-1814（第六章の語り手 WW-SUB-373 と WW-SUB-001）は、候補の段で POSSIBLE_SAME_REFERENT、とても高い。確認の案を査読に回した。
- **Transition:** REVISE。
- **Revised formulation:** SAME_REFERENT_CONFIRMED。名の段だけ。旅路の段は WW-X-1815 のまま UNRESOLVED である。
- **Decisive evidence:** 灰の魔女イレイナと、名と魔女名を並べて名乗る〔V06 s026.b0004〕。縮む前に、協会の仕事を受けた灰の魔女として役所に迎えられる〔V06 s026.b0088–0093〕。記憶は続き〔V06 s026.b0013〕、薬を飲ませた相手が同じ人と見分け〔V06 s028.b0060–0062〕、元の姿に戻る〔V06 s028.b0280〕。
- **Competing interpretation disposition:** 縮んだ語り手が別人だという案は、記憶の続きと、相手の見分けが退ける。変わるのは年と姿で、名の付き方ではない。
- **Affected atlas, persona, study and model routes:** D の第六章、E 3、F 1、別冊 L。
- **Propagation status:** 精読と別冊に反映した。累積の地図の縁には、巻の締めで写す。 2026-12-23 に写した（WW-TX-0006 の巻の締め）。
- **Reviewer and date:** 第六巻の査読、同定の表の第 4 行、CONFIRM（名の段のみ）。主任が原文で確かめた。2026-12-23。

*Added 2026-12-23 (WW-TX-0007).* WW-R-2101 to 2103 and WW-R-2105 to 2121 come from WW-MAIN-V07. WW-R-2101 to 2103 and 2110 to 2120 confirm fourteen V07 edges; WW-R-2109 confirms WW-X-1818 of V06 at the name tier; WW-R-2105 adds material to WW-X-1559 without changing it; WW-R-2106 to 2108 give new versions of WW-C-9002, 1824 and 1825; WW-R-2121 changes the state of WW-OE-1841. WW-R-2104 was meant for a confirmation of WW-X-2112; the reviewer kept that edge possible, and the number is not used and will not be used again. The edges are in [part 2 of the atlas](STORY_DISCLOSURE_AND_RECURRENCE_ATLAS_PART_02.md). The rows are mechanical copies of section I of the [V07 reading](readings/WW_MAIN_V07_READING.md); only the date of copying was added to the field Propagation status. The letters D, E 3, F 1 and J in them are sections of that reading, and “annex L” is section L of the [V07 annex](registers/WW_MAIN_V07_REGISTER_ANNEX.md). The review dispositions are in section 6 of the [transaction record](transactions/WW-TX-0007/WW_TX_0007_TRANSACTION_RECORD.md).

### WW-R-2101 — WW-X-2107 set to SAME_REFERENT_CONFIRMED (chapter 3, name tier)

- **Former version, formulation and boundary:** WW-X-2107. At the stage of the candidate text POSSIBLE_SAME_REFERENT, very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_REFERENT_CONFIRMED. Name tier only. The journey tier stays UNRESOLVED as WW-X-2108.
- **Decisive evidence:** The name the narrator gives 〔V07 s015.b0054〕 and the witch name of the sender of the letter 〔V07 s015.b0005〕. It is the narrator who wrote the letter 〔V07 s017.b0286–0287〕.
- **Competing interpretation disposition:** The proposal of another witch with the same name and witch name. V04 chapter 7 has an instance of this pair attached to another person (WW-X-1218) 〔V04 s021.b0171〕〔V04 s021.b0354〕. That was a confusion of records, as the text shows. In this segment the person gives the name herself, and there is no device of confusion. What the letter falsifies is the death of the two, not the sender's name.
- **Affected atlas, persona, study and model routes:** D chapter 3, E 3, F 1, annex L. WW-F-1809 in J.
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (question 5). Written by the principal.

### WW-R-2102 — WW-X-2111 set to SAME_REFERENT_CONFIRMED (サヤ of chapter 4, name tier)

- **Former version, formulation and boundary:** WW-X-2111. At the stage of the candidate text POSSIBLE_SAME_REFERENT, very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_REFERENT_CONFIRMED. Name tier only. WW-SUB-002.
- **Decisive evidence:** The witch name in the heading 〔V07 s018.b0003〕, the official's words 〔V07 s020.b0033〕, the name サヤ that the Witch of Ash gives in the narration 〔V07 s020.b0078〕, the revered witch with grey hair 〔V07 s018.b0047〕. On the other side, the self-introduction as the Witch of Charcoal 〔V02 s022.b0151〕 and the witch names and names written side by side 〔V02 s022.b0307〕.
- **Competing interpretation disposition:** For the proposal that the Association gives the same witch name to two persons no material is found.
- **Affected atlas, persona, study and model routes:** D chapter 4, E 3, F 2, annex L. WW-F-1801, 1504 in J.
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (table of edges; none of the numbered questions names this edge). Written by the principal.

### WW-R-2103 — WW-X-2109 set to SAME_REFERENT_CONFIRMED (the Witch of Ash of chapter 4, name tier)

- **Former version, formulation and boundary:** WW-X-2109. At the stage of the candidate text POSSIBLE_SAME_REFERENT, very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_REFERENT_CONFIRMED. Name tier only. The journey tier stays UNRESOLVED as WW-X-2110.
- **Decisive evidence:** The witch name in the heading 〔V07 s018.b0003〕, and that she says to herself サヤ, the name of an acquaintance 〔V07 s020.b0025〕〔V07 s020.b0078〕. On the other side, the names and witch names of the two written side by side 〔V02 s022.b0307〕. Dependent on WW-X-2111.
- **Competing interpretation disposition:** The proposal that it is the master is ruled out by the interval of about twenty years 〔V07 s018.b0049〕. The face of the statue is not counted as support. It remains that the name does not appear in the segment, but the witch name, and the relationship of being the witch whom サヤ reveres, exclude another bearer.
- **Affected atlas, persona, study and model routes:** D chapter 4, E 3, F 1, annex L.
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (question 7). Written by the principal.

### WW-R-2105 — Material on the statue's face added to WW-X-1559

- **Former version, formulation and boundary:** WW-X-1559 (the master of フラン, WW-SUB-308, and イレイナ's mother, WW-SUB-026). POSSIBLE_SAME_REFERENT, medium to high. Scope to the end of V05.
- **Transition:** PRESERVE.
- **Revised formulation:** Proposition, strength and scope are not changed. To the field for the basis is added that the face of the statue is the face of フラン's master 〔V07 s020.b0153–0157〕 and that サヤ takes it for the face of the Witch of Ash 〔V07 s018.b0047–0049〕.
- **Decisive evidence:** The two passages above. The edge that the master of chapter 4 and the master of V05 are the same person (WW-X-2113) stays at possible, high, so the material does not go beyond that upper limit either.
- **Competing interpretation disposition:** Likeness shows neither kinship nor identity. The reading remains that these are the eyes of サヤ, who sees the person she reveres in everything [suspected outside knowledge].
- **Affected atlas, persona, study and model routes:** WW-X-1559 in the atlas. WW-SUB-308 and WW-SUB-026 in the persona ledger. WW-C-2107.
- **Propagation status:** Entered in the reading and the annex. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** The independent critical review accepted that type and strength are not changed, 2026-12-23 (question 9). Written by the principal.

### WW-R-2106 — WW-C-9002 revised to v3: the report of a belief held at the time is separated from a false report

- **Former version, formulation and boundary:** WW-C-9002.v2. A clear false report is found twice. What can mostly be believed is limited to the occurrence of outwardly visible acts and speech. Scope from V01 to the end of V06.
- **Transition:** REVISE (the scope is extended to V07 and one kind of report is added).
- **Revised formulation:** False reports written with knowledge from the time of the scene are, as before, two. Added is that a mistaken belief about another person's knowledge or about a cause, which the narrator held on the spot, is sometimes written without notice. The confidence stays at medium. The discriminator too is taken over as it stands. The full text is WW-C-9002.v3.
- **Decisive evidence:** 〔V07 s014.b0339〕 and 〔V07 s014.b0496–0505〕.
- **Competing interpretation disposition:** The reading is kept that, if she knew of the error at the time of telling, giving no notice is no different from a falsehood. Even so, the instances of V04 and V06 are sentences chosen within the scene to deceive the other person or the reader, and the instance of chapter 2 is not. If the sentence on the meal 〔V07 s017.b0001〕 were counted as a counterinstance, the discriminator would be fulfilled and the centre of the proposition would break down. The reason for not counting it is that the sentence on the plate belongs to one moment in the middle of the meal and the meal ends after that 〔V07 s017.b0171–0173〕, so that it can be taken either that she ate later or that it says in summary that she was invited.
- **Affected atlas, persona, study and model routes:** WW-C-9002.v2 in the register of claims (the route to v3 is added to Current authority). The section of portrait 001 that cites the former version. WW-C-2103, WW-C-2105. The way the prediction WW-F-1808 is counted.
- **Propagation status:** Entered in the reading, the annex and the record of the integration. Applied to the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** The independent critical review accepted the conclusion and had the ways of taking the sentence changed to three (R-12), 2026-12-23 (questions 4, 6, 11, 13). Written by the principal.

### WW-R-2107 — WW-C-1824 revised to v2: scope extended to V07

- **Former version, formulation and boundary:** WW-C-1824.v1. Chapters 3, 5 and 8 of V06, and slightly chapter 1. Scope V06 only.
- **Transition:** REVISE (only the scope is extended; the confidence is not changed).
- **Revised formulation:** Chapters 3 and 6 and chapters 8 to 10 of V07 are added, and フラン's segment in chapter 4. The sentence on clear false reports is moved to WW-C-9002 and dropped here. The full text is WW-C-1824.v2.
- **Decisive evidence:** 〔V07 s015.b0148–0149〕 and 〔V07 s017.b0238–0271〕. 〔V07 s025.b0380–0385〕. 〔V07 s036.b0098–0104〕.
- **Competing interpretation disposition:** The rival remains that an explanation at the end is the ordinary construction of a short story. The increase in instances does not weaken this rival, because every instance functions as an explanation at the end. The confidence for personality is therefore not raised.
- **Affected atlas, persona, study and model routes:** WW-C-1824.v1 in the register of claims. WW-C-2110, WW-C-2117.
- **Propagation status:** Entered in the reading and the record of the integration. Applied to the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Accepted by the independent critical review, 2026-12-23 (question 19). Written by the principal.

### WW-R-2108 — WW-C-1825 revised to v2: scope extended to V07, and one form added

- **Former version, formulation and boundary:** WW-C-1825.v1. Three forms. Chapters 1, 6 and 8 of V06. Confidence medium.
- **Transition:** REVISE (the scope is extended and the form of saying it only where it does not reach the person is added; the confidence is not changed).
- **Revised formulation:** Four forms. Chapters 2, 3, 9 and 10 of V07 are added, and on condition chapter 6. The full text is WW-C-1825.v2.
- **Decisive evidence:** 〔V07 s017.b0275–0279〕, 〔V07 s017.b0309–0311〕, 〔V07 s035.b0179–0180〕, 〔V07 s038.b0002–0003〕.
- **Competing interpretation disposition:** Sentences that state the reason plainly stand in the same chapters 〔V07 s017.b0275〕〔V07 s036.b0103〕. It is therefore not made into the character of a person who cannot be candid.
- **Affected atlas, persona, study and model routes:** WW-C-1825.v1 and WW-C-0402 in the register of claims. The route of WW-SUB-001 in the persona ledger.
- **Propagation status:** Entered in the reading and the record of the integration. Applied to the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Accepted by the independent critical review, 2026-12-23. Written by the principal.

### WW-R-2109 — WW-X-1818 set to SAME_REFERENT_CONFIRMED (V06 chapter 8, name tier)

- **Former version, formulation and boundary:** WW-X-1818. At the end of the volume in WW-TX-0006 POSSIBLE_SAME_REFERENT, very high. The reason it was not confirmed was that, in a chapter in which the attachment of names is the device, the only material excluding another person was possible edges.
- **Transition:** REVISE (stands because WW-X-2121 and WW-X-2123 are both CONFIRM).
- **Revised formulation:** SAME_REFERENT_CONFIRMED. Name tier only. It rests on the two confirmed edges, WW-X-2121 and WW-X-2123. Of the journey tier, WW-X-1819, only the part between it and the serial of V07 is taken up by WW-X-2123; the rest stays UNRESOLVED.
- **Decisive evidence:** The teacher, who is called by witch name and name 〔V07 s032.b0059–0061〕, speaks of events that belong to V06 chapter 8 only as those of herself seven years earlier, when she pretended to be a student 〔V07 s035.b0111〕〔V07 s035.b0199–0202〕. The name of that narrator is at 〔V06 s036.b0045〕.
- **Competing interpretation disposition:** The reason given in V06, that there is no material excluding another person, is weakened because a witch name is attached to the person who has the single unrepeatable event. It remains that this is a chapter in which the attachment of names is the device, but only on the partner's side is a name declared to be false 〔V06 s036.b0677〕.
- **Affected atlas, persona, study and model routes:** WW-X-1818, WW-X-1819 in the atlas. Among the claims of V06, those that have WW-X-1818 as a condition (WW-C-1824.v2, 1825.v2, 1826). WW-C-9001.v1.
- **Propagation status:** After the ruling, the type was changed in the reading and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** The independent critical review ruled that it stands, 2026-12-23 (questions 14, 23). Written by the principal.

### WW-R-2110 — WW-X-2103 set to SAME_REFERENT_CONFIRMED (the narrators of chapters 1 and 6)

- **Former version, formulation and boundary:** WW-X-2103. At the stage of the candidate text POSSIBLE_SAME_REFERENT, very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_REFERENT_CONFIRMED. Journey tier, between these two chapters only. The edges to WW-SUB-001 (WW-X-2101, 2117) are not moved.
- **Decisive evidence:** The narrator of chapter 6 tells of standing and reading on the first day, and of the old tale, as the narrator's own affair 〔V07 s025.b0352–0356〕〔V07 s025.b0380–0385〕〔V07 s011.b0014–0041〕.
- **Competing interpretation disposition:** The proposal of a similar shopkeeper in a similar shop, and another traveller, is ruled out by the agreement of the words of invitation and of the day of the request. That the words do not agree character by character is sufficiently explained by the variation of retelling.
- **Affected atlas, persona, study and model routes:** D chapters 1 and 6, E 1, E 3, annex L. WW-C-2101.
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (question 1). Written by the principal.

### WW-R-2111 — WW-X-2104 set to SAME_EVENT_RETOLD (the meeting in the shop)

- **Former version, formulation and boundary:** WW-X-2104. At the stage of the candidate text UNRESOLVED (placed as in the index of edges of V05; it did not have the form laid down in WW-GR-0005 (4), POSSIBLE_SAME_REFERENT with the note “event”), strength very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_EVENT_RETOLD. This one event only.
- **Decisive evidence:** The material that was being read, the shopkeeper's old tale, the invitation to the back, and their order 〔V07 s011.b0015–0041〕〔V07 s025.b0352–0385〕.
- **Competing interpretation disposition:** The proposal of another occasion falls, because chapter 6 says that it was the time of the first visit. The identical words of greeting 〔V07 s011.b0022〕〔V07 s025.b0335〕 belong to another day and are not counted.
- **Affected atlas, persona, study and model routes:** D chapters 1 and 6, E 1, annex L. WW-T-2101, WW-C-2101, WW-SUB-392.
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (question 1). Written by the principal.

### WW-R-2112 — WW-X-2119 set to SAME_REFERENT_CONFIRMED (the academy of ラトリタ)

- **Former version, formulation and boundary:** WW-X-2119. At the stage of the candidate text POSSIBLE_SAME_REFERENT, very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_REFERENT_CONFIRMED. Identity of the country and the academy only.
- **Decisive evidence:** The name of the country and the name of the academy 〔V07 s027.b0019〕〔V07 s027.b0067〕〔V06 s034.b0006〕〔V06 s036.b0616〕, the former time when the courses were divided 〔V07 s027.b0067〕〔V06 s036.b0058〕.
- **Competing interpretation disposition:** For the proposal of another academy of the same name there is no material. The differences in the institution are sufficiently explained by the interval of seven years.
- **Affected atlas, persona, study and model routes:** E 1, E 3, annex L. WW-OE-1841.
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (question 14). Written by the principal.

### WW-R-2113 — WW-X-2120 set to SAME_REFERENT_CONFIRMED (エリザベス of the bakery, and the shop)

- **Former version, formulation and boundary:** WW-X-2120. At the stage of the candidate text POSSIBLE_SAME_REFERENT, very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_REFERENT_CONFIRMED. WW-SUB-419 and WW-SUB-385, and the shop.
- **Decisive evidence:** The name 〔V07 s030.b0020–0022〕〔V06 s036.b0611〕, a bakery with an eating area and coffee 〔V07 s030.b0003–0005〕〔V06 s036.b0625–0632〕. イレイナ seven years earlier takes the bread of that bakery along on her journey 〔V07 s035.b0121〕.
- **Competing interpretation disposition:** The proposal of another shopkeeper of the same name is ruled out by the way the shop is made. In V06 she had said that she would close the shop 〔V06 s036.b0629〕; why she carried on is not written.
- **Affected atlas, persona, study and model routes:** D chapters 7 and 8, E 3, F 3, annex L. WW-F-1807 in J.
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (question 14). Written by the principal.

### WW-R-2114 — WW-X-2121 set to SAME_REFERENT_CONFIRMED (the teacher of the serial, name tier)

- **Former version, formulation and boundary:** WW-X-2121. At the stage of the candidate text POSSIBLE_SAME_REFERENT, very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_REFERENT_CONFIRMED. Name tier only. The journey tier is divided between WW-X-2122 and WW-X-2123.
- **Decisive evidence:** The watch, given a voice, calls her by witch name and name, and she herself accepts it 〔V07 s032.b0059–0061〕.
- **Competing interpretation disposition:** That the caller is a tool does not weaken the material of the name, because she herself does not deny it. The proposal of another person with the same name and witch name: V04 chapter 7 has an instance of this pair attached to another person (WW-X-1218) 〔V04 s021.b0171〕〔V04 s021.b0354〕. That was a confusion of records, as the text shows. In this segment the person answers when she is called, and there is no device of confusion.
- **Affected atlas, persona, study and model routes:** D chapters 7 to 10, E 3, F 1, annex L. WW-X-1818 (WW-R-2109).
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (question 14). Written by the principal.

### WW-R-2115 — WW-X-2123 set to SAME_REFERENT_CONFIRMED (the travelling witch of seven years earlier and the narrator of V06 chapter 8, journey tier)

- **Former version, formulation and boundary:** WW-X-2123. At the stage of the candidate text POSSIBLE_SAME_REFERENT, very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_REFERENT_CONFIRMED. Journey tier. Only the one continuous line from V06 chapter 8 to chapters 7 to 10. It is not used for the journey before that.
- **Decisive evidence:** That until the other day she had pretended to be a student of the academy 〔V07 s035.b0111〕〔V06 s036.b0038〕〔V06 s036.b0048〕, the affair in which ヴィヴィアン (Vivian) tried to teach magic to a student who was not a mage 〔V07 s035.b0199–0202〕〔V06 s036.b0590–0598〕〔V06 s038.b0014–0024〕, the bread of that bakery 〔V07 s035.b0121〕〔V06 s036.b0625–0650〕.
- **Competing interpretation disposition:** The proposal of another “I” who has the same events is ruled out because the same people know her face at an interval of a few days. The discrepancy about the season is left as a question of order (WW-T-2111).
- **Affected atlas, persona, study and model routes:** E 2, E 3, F 1, annex L. WW-T-2108, WW-T-2111, WW-C-9001.v1 (since V03 this is the first confirmation of a journey tier across volumes). WW-X-1819.
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (question 14). Written by the principal.

### WW-R-2116 — WW-X-2124 set to SAME_REFERENT_CONFIRMED (ナターシャ of the two chapters)

- **Former version, formulation and boundary:** WW-X-2124. At the stage of the candidate text POSSIBLE_SAME_REFERENT, very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_REFERENT_CONFIRMED. WW-SUB-420 and WW-SUB-392. The order of the presents of the two chapters is not decided.
- **Decisive evidence:** Her own self-introduction 〔V07 s032.b0120〕〔V07 s025.b0359〕 and the affair of having sealed the ancient dragon 〔V07 s032.b0151–0154〕〔V07 s032.b0195〕〔V07 s025.b0362–0364〕.
- **Competing interpretation disposition:** The proposal of another witch of the same name falls, because the name carries a single unrepeatable event.
- **Affected atlas, persona, study and model routes:** D chapters 6 and 8, E 1, F 3, annex L.
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (question 14). Written by the principal.

### WW-R-2117 — WW-X-2125 set to SAME_REFERENT_CONFIRMED (ヴィヴィアン)

- **Former version, formulation and boundary:** WW-X-2125. At the stage of the candidate text POSSIBLE_SAME_REFERENT, very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_REFERENT_CONFIRMED. WW-SUB-423 and WW-SUB-387.
- **Decisive evidence:** The name 〔V07 s035.b0177〕〔V06 s036.b0095〕 and the affair of trying to teach magic to a student 〔V07 s035.b0199–0200〕〔V06 s038.b0020〕.
- **Competing interpretation disposition:** The proposal of another member of the teaching staff of the same name is ruled out by the single affair.
- **Affected atlas, persona, study and model routes:** D chapter 9, E 3, F 3, annex L. WW-F-1807 in J. WW-OE-1840.
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (question 14). Written by the principal.

### WW-R-2118 — WW-X-2127 set to SAME_EVENT_RETOLD (the rescue of the eight-year-old アルテ)

- **Former version, formulation and boundary:** WW-X-2127. At the stage of the candidate text UNRESOLVED (placed as in the index of edges of V05; it did not have the form laid down in WW-GR-0005 (4), POSSIBLE_SAME_REFERENT with the note “event”), strength very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_EVENT_RETOLD. This one event only. By this WW-OE-2125 (the person who saved her seven years earlier) becomes CLOSED_BY_LATER_DISCLOSURE 〔V07 s035.b0246–0250〕.
- **Decisive evidence:** The attack in ラトリタ (Ratorita) seven years earlier 〔V07 s027.b0019〕, the girl of about eight who has fallen 〔V07 s027.b0025–0030〕〔V07 s035.b0239–0241〕, the rubble split clean in two with a sharp sound 〔V07 s027.b0032–0036〕〔V07 s035.b0247–0248〕, the hand that strokes the head 〔V07 s027.b0045〕〔V07 s035.b0313〕. She herself says that the sight is familiar, and that she was remembering what had happened seven years earlier 〔V07 s035.b0242〕〔V07 s035.b0306〕. The words that were spoken have not remained the first time 〔V07 s027.b0039–0040〕 and are therefore not counted as agreement.
- **Competing interpretation disposition:** The proposal that a similar rescue took place twice is ruled out by her own remembering. The proposal that the past was rewritten does not deny that it is the same event.
- **Affected atlas, persona, study and model routes:** D chapters 7 and 9, E 2, annex L. WW-C-2114, WW-C-2119. WW-OE-2125.
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (question 14). Written by the principal.

### WW-R-2119 — WW-X-2128 set to SAME_EVENT_RETOLD (the attack of seven years earlier)

- **Former version, formulation and boundary:** WW-X-2128. At the stage of the candidate text UNRESOLVED (placed as in the index of edges of V05; it did not have the form laid down in WW-GR-0005 (4), POSSIBLE_SAME_REFERENT with the note “event”), strength very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_EVENT_RETOLD. This one event only. By this WW-OE-2126 (where the golem came from) becomes CLOSED_BY_LATER_DISCLOSURE 〔V07 s035.b0038–0039〕〔V07 s035.b0060〕.
- **Decisive evidence:** In the lesson 〔V07 s029.b0195–0201〕, the teacher's account 〔V07 s033.b0070–0075〕 and the scene itself 〔V07 s035.b0039〕〔V07 s035.b0288–0301〕 the country, the year, the golem and the travelling witch who defeated it agree.
- **Competing interpretation disposition:** For the proposal of another attack in the same year there is no material.
- **Affected atlas, persona, study and model routes:** D chapters 7 and 9, E 2, annex L. WW-C-2119. WW-OE-2126.
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (question 14). Written by the principal.

### WW-R-2120 — WW-X-2129 set to SAME_EVENT_RETOLD (the watch that fell)

- **Former version, formulation and boundary:** WW-X-2129. At the stage of the candidate text UNRESOLVED (placed as in the index of edges of V05; it did not have the form laid down in WW-GR-0005 (4), POSSIBLE_SAME_REFERENT with the note “event”), strength very high.
- **Transition:** REVISE (stands by the ruling CONFIRM of the critical review).
- **Revised formulation:** SAME_EVENT_RETOLD. This one event only. By this WW-OE-2124 (who dropped the watch) becomes CLOSED_BY_LATER_DISCLOSURE 〔V07 s036.b0081–0089〕. Which of the two watches it was stays open.
- **Decisive evidence:** The sound of the blow, the cry, the place in front of the incinerator, the silver watch 〔V07 s027.b0126–0138〕〔V07 s036.b0082–0089〕.
- **Competing interpretation disposition:** The proposal of another country bumpkin on another night falls, because the sound and the cry are written with the same characters. Which of the two watches it was remains undecided (WW-X-2130).
- **Affected atlas, persona, study and model routes:** D chapters 7 and 10, E 2, annex L. WW-C-2119. WW-OE-2124.
- **Propagation status:** After the ruling, the type was changed in the reading, the annex and the register rows. Copied into the cumulative registers when the volume is closed. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** Ruling CONFIRM of the independent critical review, 2026-12-23 (question 14). Written by the principal.

### WW-R-2121 — State of WW-OE-1841 set to PARTLY_ADDRESSED

- **Former version, formulation and boundary:** WW-OE-1841 (whether the difference between the two courses of the academy changes). OPEN. Scope to the end of V06.
- **Transition:** REVISE (stands because WW-X-2119 is CONFIRM).
- **Revised formulation:** PARTLY_ADDRESSED. In the academy seven years later the courses have become one 〔V07 s027.b0067〕〔V07 s033.b0100〕. The rule of expulsion remains 〔V07 s027.b0056〕. How the difference ended, and who changed it, is not written. That the courses became one answers only the difference in the institution; what became of the students' looking down on one another is not found in the serial.
- **Decisive evidence:** 〔V07 s027.b0067〕.
- **Competing interpretation disposition:** That the courses are gone does not show that the difference is gone. In chapter 7 both magic subjects and general subjects are set for the same student.
- **Affected atlas, persona, study and model routes:** WW-OE-1841 in the index of open endpoints in the atlas.
- **Propagation status:** Written in LOOKING_BACK, in the record of the integration. Copied into the cumulative registers when the volume is closed. In the field for the addition, the matter of looking down was added. Copied on 2026-12-23 (closeout of WW-TX-0007).
- **Reviewer and date:** The independent critical review ruled that it stands, 2026-12-23 (questions 14, 23). Written by the principal.

| History ID | Date | Operation | Result |
|---|---|---|---|
| WW-EH-001 | 2026-11-07 | Initialized evidence, argument, revision, dispute and forecast schemas | No invented literary thesis, source excerpt or prediction |
| WW-EH-002 | 2026-12-11 | Added the routing amendment for the volume register annex | Physical home of unit-local rows changed; schemas' fields unchanged; still no claim, evidence or forecast row |
| WW-EH-003 | 2026-12-13 | Recorded the claims and forecasts of WW-MAIN-V01 (WW-TX-0001) | WW-C-0389.v1 to 0408.v1 in full; five annex claims that draw on more than one unit repeated in full; 83 index lines for the other annex claims; WW-F-0301 to 0320 frozen; no revision and no dispute row, because no earlier claim existed; schemas and earlier text unchanged |
| WW-EH-004 | 2026-12-21 | Recorded the claims, forecasts and revisions of WW-MAIN-V02 (WW-TX-0002) | WW-C-0638.v1 to 0653.v1 in full; two annex claims that draw on a second unit repeated in full; 35 index lines for the other annex claims; WW-F-0601 to 0613 frozen; V02 results written in the Result cells of WW-F-0301 to 0320 (none closed); new section Revisions with WW-R-0601 to 0613; no dispute row; a dated state line under the administrative table; schemas and earlier text otherwise unchanged |
| WW-EH-005 | 2026-12-21 | Recorded the claims, forecasts and revisions of WW-MAIN-V03 (WW-TX-0003) | WW-C-0915.v1 to 0922.v1 in full; 14 index lines for the annex claims WW-C-0901 to 0914; WW-F-0901 to 0910 frozen; V03 results written in the Result cells of WW-F-0301 to 0320 and 0601 to 0613 (5 closed); WW-R-0901 to 0923 (one rule revised, eleven V01 edges kept with exact support, eleven V03 edges confirmed); no dispute row; earlier rows and text unchanged except the Result cells |
| WW-EH-006 | 2026-12-21 | Treated the reviewer's second closure addendum on the V03 forecast results (WW-TX-0003) | WW-F-0601: closing proposal withdrawn, not falsified in V03, support depends on WW-X-0991 and the journey tier; WW-F-0604: the first half closed as supported with the reading of the first-person narration written out; closed forecasts now 4 (0602, 0608, 0612, first half of 0604); state line updated; not reviewed again; earlier rows and text unchanged |
| WW-EH-007 | 2026-12-21 | Recorded the claims, forecasts and revisions of WW-MAIN-V04 (WW-TX-0004) | WW-C-1202, 1218, 1219, 1221 and 1222 to 1227 in full (v1); 18 index lines for the annex claims; WW-F-1201 to 1214 frozen; V04 results written in the Result cells of the open forecasts of V01 to V03 (none closed); WW-R-1201 to 1205 (V04 material added to earlier rows, PRESERVE) and WW-R-1206 to 1218 (nine name-tier and four journey-tier edges confirmed); a dated state line under the administrative table; no dispute row; earlier rows and text unchanged except the appended Result cells |
| WW-EH-008 | 2026-12-23 | Recorded the claims, forecasts and revisions of WW-MAIN-V05 (WW-TX-0005) | WW-C-1506, 1523, 1528, 1530, 1532, 1533 and 1535 to 1539 in full (v1); 28 index lines for the annex claims; WW-F-1501 to 1516 frozen; V05 results written in the Result cells of the open forecasts of V01 to V04 (30 closed, 24 left open); WW-R-1501 to 1506 (V05 material added to earlier rows, PRESERVE) and WW-R-1507 to 1525 (five name-tier edges, two journey-tier edges within V05, twelve other edges confirmed); a dated state line under the administrative table; no dispute row; earlier rows and text unchanged except the Result cells |
| WW-EH-009 | 2026-12-23 | Applied the checkpoint WW-CP-01 | WW-C-9001.v1 to 9005.v1 and fifteen v2 claims (0390, 0391, 0393, 0404, 0639, 0642, 0643, 0644, 0646, 0649, 0653, 0915, 1506, 1530, 1538) in full, the v1 rows kept with a pointer; fields of earlier claims changed as WW-R-9016 to 9018 and 9041 to 9042 name them; WW-F-0609 reopened, WW-F-0610 and 0905 results amended; a dated line added to WW-R-0901, 0902, 0908 and 1216; WW-R-9001 to 9058 and the list of errors in frozen files; no other row changed |
| WW-EH-010 | 2026-12-23 | Applied the second correction batch of WW-CP-01, after the character monographs | WW-C-0404.v3, 0911.v2, 1209.v2, 1210.v2, 1502.v2, 1524.v2 and 9003.v2 in full, the earlier versions kept with a pointer; strengths of 0404 (two of its links), 1502 and 1524 lowered; WW-R-9059 to 9093, a third list of errors in frozen files and a list of errors in the frozen checkpoint document; dated sentences added to WW-R-1503, 1521, 9005 and 9023; the Support field of WW-C-0921, the Dependencies field of WW-C-9004 and index cells of annex claims changed as WW-R-9062, 9073, 9078, 9081, 9084, 9087, 9091, 9092 name them; two evaluators read this batch in two parts before it was applied and asked for listed changes; each read its part again after it was applied, and the small changes they then asked for are in; no other row changed |
| WW-EH-011 | 2026-12-23 | Recorded the claims, forecasts and revisions of WW-MAIN-V06 (WW-TX-0006) | WW-C-1823 to 1827 in full (v1) and WW-C-9002.v2, the v1 kept with a pointer; 22 index lines for the annex claims; WW-F-1801 to 1812 frozen; V06 results written in the Result cells of 41 open forecasts of V01 to V05 (7 closed); WW-R-1801 (WW-C-9002 revised) and WW-R-1803 to 1805 (three name-tier edges confirmed), WW-R-1802 unused; dated additions to WW-C-0391.v2, 0402.v1, 0641.v1, 0649.v2 and 9001.v1 and to WW-R-0901; a dated state line under the administrative table; no dispute row; other earlier rows and text unchanged |
| WW-EH-012 | 2026-12-23 | Recorded the claims, forecasts and revisions of WW-MAIN-V07 (WW-TX-0007) | WW-C-2101 and 2117 to 2119 in full (v1), and WW-C-9002.v3, 1824.v2 and 1825.v2, the earlier versions kept in Japanese with a pointer; 15 index lines for the annex claims; WW-F-2101 to 2115 frozen; V07 results added to the Result cells of 46 open forecasts of V01 to V06 (18 closed); WW-R-2101 to 2103 and 2105 to 2121, WW-R-2104 unused; dated additions to WW-C-0391.v2, 0397.v1, 0402.v1, 0405.v1, 0639.v2, 0641.v1, 0643.v2, 0649.v2, 0651.v1, 1536.v1, 1826.v1 and 9001.v1; a dated state line under the administrative table; no dispute row; new rows and additions in English (WW-GR-0006); other earlier rows and text unchanged |
