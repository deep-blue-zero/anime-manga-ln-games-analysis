---
title: "Wandering Witch — Evidence, Argument and Revision Register"
artifact_id: WW_ARGUMENT_REGISTER
artifact_type: evidence_argument_revision_register
version: "1.13"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: WW-INITIAL
authority_scope: "Cumulative claims resting on more than one unit, the index of annex claims, frozen forecasts and revisions; the full arguments live in the readings"
source_boundary: "WW-MAIN-V01 (WW-WV-0001), WW-MAIN-V02 (WW-WV-0002), WW-MAIN-V03 (WW-WV-0003), WW-MAIN-V04 (WW-WV-0004), WW-MAIN-V05 (WW-WV-0005), WW-MAIN-V06 (WW-WV-0006), WW-MAIN-V07 (WW-WV-0007) and WW-MAIN-V08 (WW-WV-0008) only, with the checkpoint WW-CP-01 at the end of WW-MAIN-V05; main volumes 09–25 and the 2014 Upper and Lower editions unadmitted"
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

*State after 2026-12-23 (WW-TX-0008).* The initialized table is still kept as written. WW-EA-001: WW-MAIN-V08 is admitted and read; its literary locators are constructed on the same scheme. WW-EA-002: local and cross-unit support are kept apart for V08; a claim that depends on a narrator being イレイナ names the edge it depends on, and the narrators of chapters 3 and 6 are joined to that name only as possible, very high. WW-EA-003: unchanged. WW-EA-004: eleven more forecasts are frozen with falsifying conditions; none is genuinely held out.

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
- **Discriminator:** 〈私〉の間で違うと本文が言う出来事を、第六巻から後の名のある語り手が自分の経験として語り、残る〈私〉を一人に絞ること。第五巻の髪の話〔V05 s011.b0024〕は題だけで、二人まで絞るにとどまる（WW-X-9002）。 Added — WW-TX-0007 (2026-12-23): イレイナ seven years earlier says that she has experience of going back in time 〔V07 s035.b0152〕. This touches on events that differ between the instances of 〈私〉 (“I”), but since it does not name one affair, the condition is not fulfilled (WW-X-2126, possible, medium to high). Added — WW-TX-0008 (2026-12-23): Not met in V08. The volume names its narrator in five chapters (WW-X-2404, 2422, 2434 confirmed; WW-X-2409, 2429 possible, very high) and, as far as found, tells of no event that differs between the several who say “I” in V03 chapter 14.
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
- **Discriminator:** 語り手が、師か作者か母を名指して同じ人だと言うか、別の人だと言うこと。 Added — WW-TX-0008 (2026-12-23): Not met in V08. Three denials of the likeness between the travelling witch and イレイナ stand without comment 〔V08 s034.b0337〕〔V08 s034.b0339〕〔V08 s034.b0378〕. Nobody is named as the same or as another person.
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
- **Discriminator:** 線の上の二つの単位で、同じ種類の機会に違う選択が出ること。 Added — WW-TX-0008 (2026-12-23): For teacher and pupil the last answer of V08 〔V08 s036.b0037〕 is a further step only if V08 lies after V05, which no row fixes.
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
- **Discriminator:** 仮説について：顔の分かる一人と、離れた多数の害とが同じ場面で比べられ、語り手が選ぶこと。この巻では、第三章が近いが、国の人々への害は語り手の言葉に出ないので、選んだのか気づかないのかが分からない。 Added — WW-TX-0007 (2026-12-23): Not fulfilled in V07. In chapter 3 the freedom of two people whose faces are known and the course of a country's war stand side by side in one conversation 〔V07 s017.b0260–0263〕, but the narrator disposes of the country with a flippant remark and does not say that she compared the two and chose. As to when a hand is lent and when not, there are chapter 2, where she is asked and helps; chapter 3, where she does not grant the request and helps in another form; chapter 5, where she knows and leaves; and chapter 9, where she shields someone without being asked 〔V07 s035.b0117–0119〕. No single rule is found. The proposition is about V06 and is not changed. Added — WW-TX-0008 (2026-12-23): V08 has no single rule for stepping in either, and no choice between one known face and many distant persons was found there.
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
- **Discriminator:** That a later volume has a sentence showing, after the scene of chapter 1, an event incompatible with the recollection of chapter 6 (another day, another shopkeeper). Added — WW-TX-0008 (2026-12-23): The discriminator is not touched. V08 has the same construction in its chapter 1 (WW-C-2401).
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
- **Discriminator:** That in a serial of a later volume the first person after a black circle is the same person as after the white circles of the same story. Added — WW-TX-0008 (2026-12-23): V08 has no serial. In its chapter 7 the black circle stands before sections of the pupil and the white one before those of イレイナ, and the pupil, フラン, narrates her own. Its chapter 4 uses the circles otherwise.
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
- **Current authority:** The version of WW-TX-0007 (v3, 2026-12-23). The former version is WW-C-9002.v2, which stands in Japanese. The revision is WW-R-2106. The later version is WW-C-9002.v4 (WW-R-2403, 2026-12-23).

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
- **Current authority:** The version of WW-TX-0007 (v2, 2026-12-23). The former version is WW-C-1824.v1, which stands in Japanese. The revision is WW-R-2107. The later version is WW-C-1824.v3 (WW-R-2404, 2026-12-23).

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
- **Current authority:** The version of WW-TX-0007 (v2, 2026-12-23). The former version is WW-C-1825.v1, which stands in Japanese. The revision is WW-R-2108. The later version is WW-C-1825.v3 (WW-R-2405, 2026-12-23).

*Added 2026-12-23 (WW-TX-0008).* WW-C-2401.v1, WW-C-2407.v1, WW-C-2418.v1 and WW-C-2419.v1 rest on more than one unit of WW-MAIN-V08. WW-C-9002.v4, WW-C-1824.v3 and WW-C-1825.v3 replace WW-C-9002.v3, WW-C-1824.v2 and WW-C-1825.v2, which are kept and name them. They are mechanical copies of section I of the V08 reading; only the Route field was written out as links.

### WW-C-2401.v1 — Chapter 1 is an opening cut off from the story of chapter 7

- **Proposition:** The departure told in chapter 1 is the beginning of the journey that ends in the reunion of chapter 7, separated from it by five chapters. Its narrator is the grown フラン (Furan), and the woman to be met is イレイナ. A reader of chapter 1 alone cannot know this.
- **Scope class and boundary:** CROSS_UNIT. Chapters 1 and 7 of V08.
- **Units drawn on:** WW-U-2401, WW-U-2407; for the comet also WW-U-2406.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V08 (s040).
- **Warrant class:** INFERENCE.
- **Confidence and reason:** Very high for the joining of the two chapters and for the narrator, high for the woman (WW-X-2402). Day, comet, long wait, the teaching received, the question whether she will be surprised, and a sentence in nearly the same words agree, and no other person of the volume fits. The specialists who rate it say high.
- **Support:** 〔V08 s011.b0003–0016〕〔V08 s034.b0478〕〔V08 s034.b0549–0554〕; a badly fitting door of フラン's 〔V05 s015.b0004–0006〕〔V01 s029.b0361〕.
- **Counterevidence:** Chapter 7 mentions no calendar, pamphlet or departure. The sentence that the days with her began on this day fits the travelling witch better than イレイナ 〔V08 s011.b0011〕〔V08 s032.b0140–0152〕. “Again” must pass over the many meetings of the year of training.
- **Strongest rival:** フラン narrates and the woman is her master. No meeting with the master on that day is told or promised, and フラン says for whom she came.
- **Discriminator:** A later passage in which フラン tells of her wait or her departure in terms that do not fit chapter 1, or in which another person is said to have left for that day.
- **Selection rule:** The two chapters that speak of a meeting on a day of the comet. Chapter 6 speaks of the comet and of no such meeting.
- **Dependencies:** WW-X-2401 (possible, very high), WW-X-2402 (possible, high), WW-X-2432 (the comet as an object, confirmed), WW-T-2401.
- **Route:** [V08 reading](readings/WW_MAIN_V08_READING_LOCAL_UNITS.md) D WW-U-2401, Strongest rival; [V08 reading](readings/WW_MAIN_V08_READING.md) E 1.
- **Current authority:** This version (WW-TX-0008, v1, 2026-12-23).

### WW-C-2407.v1 — A decisive fact is kept from the reader until a test has succeeded

- **Proposition:** In chapters 2 and 5 the narrator, イレイナ, learns something decisive in passing, does not tell the reader, and discloses it after a test has succeeded. What the narration states about the events in the meantime is true.
- **Scope class and boundary:** FORM. Chapters 2 and 5 of V08. Chapter 6 is a neighbouring case and not included.
- **Units drawn on:** WW-U-2402, WW-U-2405; for comparison WW-U-2406.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V08 (s040).
- **Warrant class:** OBSERVATION (time of knowing and of telling), INFERENCE (one technique).
- **Confidence and reason:** High. In both chapters the narrator herself supplies later what she had known. The claim is a special case of WW-C-1824.v3, the one in which a test stands between knowing and telling; it adds no independent support to that claim and takes none from it.
- **Support:** The scratches 〔V08 s014.b0082–0084〕〔V08 s014.b0391–0394〕. The hooded woman 〔V08 s025.b0379–0384〕〔V08 s025.b0412–0413〕〔V08 s025.b0488–0523〕.
- **Counterevidence:** The two are not alike in candour. Chapter 5 announces that something is put aside 〔V08 s025.b0382〕, chapter 2 gives no sign. The scratches are first on legs and arms, later on face and hands 〔V08 s014.b0036〕〔V08 s014.b0385〕; this is loose and falsifies nothing. In chapter 6 there is no test, and a catastrophe comes first 〔V08 s030.b0352–0361〕.
- **Strongest rival:** It is what any story with a late solution does, and says nothing of this narrator.
- **Discriminator:** A chapter told by the same narrator in which such a fact is left out and a statement about the events in the meantime is false; or one in which the test fails and the fact is still disclosed only then.
- **Selection rule:** The five chapters in which イレイナ narrates. In 2, 5 and 6 she knows something decisive before the reader does; in 3 no such fact was found; in 7 she does not herself supply what she left out about her nights.
- **Dependencies:** WW-C-2403, WW-C-2411. For one narrator in both chapters: WW-X-2423, WW-X-2404 and WW-X-2422 (confirmed). A special case of WW-C-1824.v3.
- **Route:** [V08 reading](readings/WW_MAIN_V08_READING_LOCAL_UNITS.md) D WW-U-2405, Narration; [V08 reading](readings/WW_MAIN_V08_READING.md) E 6.
- **Current authority:** This version (WW-TX-0008, v1, 2026-12-23).

### WW-C-2418.v1 — Help by deeds, information withheld from the person concerned

- **Proposition:** In chapters 2, 5, 6 and 7 of V08 イレイナ withholds from a person information that this person would want, while she does something for the same person. This describes her conduct in the volume. It is no trait and names no motive.
- **Scope class and boundary:** SUBJECT. V08, name tier.
- **Units drawn on:** WW-U-2402, WW-U-2405, WW-U-2406, WW-U-2407; WW-U-2403 with the least weight.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V08 (s040).
- **Warrant class:** INFERENCE (several acts brought together).
- **Confidence and reason:** Medium. The single cases are certain, their common ground is not.
- **Support:** The fee for the likeness 〔V08 s014.b0451–0452〕; the hooded woman 〔V08 s025.b0379〕; what the sister at home said 〔V08 s030.b0297〕〔V08 s030.b0314〕; the survival of the girl 〔V08 s034.b0062〕. Perhaps the arrested merchant 〔V08 s017.b0147–0152〕, where it is not said that she kept silent.
- **Counterevidence:** She tells マトリシカ (Matorishika) to her face that she can die 〔V08 s014.b0246〕, mocks the guard aloud 〔V08 s017.b0117〕, and tells the soldiers everything 〔V08 s030.b0474–0478〕. ココ (Koko) is deceived about the ears and hears only afterwards of the report that costs her her best earner 〔V08 s025.b0233–0237〕〔V08 s025.b0536–0539〕, so that withholding is not always joined to help.
- **Strongest rival:** Stories with late solutions need silent heroines. The test is a withheld fact that serves no surprise, since the reader already has it. The sister's request and the girl's survival are of that kind, and speak against the rival.
- **Discriminator:** In a later volume, a scene in which she could withhold such a fact at no cost to the plot and tells it at once, repeated in more than one chapter.
- **Selection rule:** The WW-OP rows in which イレイナ holds information that concerns another person: 2402 to 2406, 2412 to 2414, 2416 and 2422. Four fit (2403, 2414, 2416, 2422) and one fits with little weight (2405). Five do not: the official at the pond is told something true and misleading, and nothing is done for him by it (2402) 〔V08 s014.b0334–0336〕; the fault in the recipe is told after the cure (2404), the people of the West are absent (2406), and from ココ she withholds without doing anything for her (2412, 2413). The chapters were not read through again with this question.
- **Dependencies:** WW-X-2404, WW-X-2422, WW-X-2434 (confirmed at the name tier); WW-X-2409, WW-X-2429 (possible, very high).
- **Route:** [V08 reading](readings/WW_MAIN_V08_READING.md) F 1.
- **Current authority:** This version (WW-TX-0008, v1, 2026-12-23).

### WW-C-2419.v1 — Set sentences return in the same words and do something else

- **Proposition:** In chapters 2, 3, 6 and 7 a sentence or phrase returns in the same or nearly the same words after its situation has changed, and the second use performs another act than the first.
- **Scope class and boundary:** FORM. V08. No statement about a narrator, since two narrators and several speakers take part.
- **Units drawn on:** WW-U-2402, WW-U-2403, WW-U-2406, WW-U-2407.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V08 (s040).
- **Warrant class:** OBSERVATION (the wording), INFERENCE (the changed act).
- **Confidence and reason:** Medium to high. The returns can be checked; how much the act has changed is judged case by case.
- **Support:** 〔V08 s014.b0184–0185〕〔V08 s014.b0191–0192〕; 〔V08 s014.b0230〕〔V08 s016.b0012〕; 〔V08 s017.b0053〕〔V08 s017.b0183〕; 〔V08 s028.b0029〕〔V08 s030.b0174〕; 〔V08 s030.b0115〕〔V08 s030.b0563〕; 〔V08 s032.b0024〕〔V08 s032.b0118〕〔V08 s032.b0188〕; 〔V08 s036.b0015〕〔V08 s036.b0037〕.
- **Counterevidence:** The librarian of chapter 7, too, has never thought of the question 〔V08 s034.b0212〕, but the sentence itself does not return there, and the case is not counted. Chapter 1 has no such return within itself. In chapter 4 repeated lines keep their act 〔V08 s022.b0030–0031〕〔V08 s024.b0220–0221〕. In chapter 5 an introduction turns from an aside into speech, a lighter case 〔V08 s025.b0012〕〔V08 s025.b0252〕.
- **Strongest rival:** Every refrain gains sense from its second place, so that the finding is trivial.
- **Discriminator:** Whether the second use can be understood without the first. For the last lines of chapters 3 and 7 it cannot. A volume whose refrains are all intelligible alone would limit the claim to V08.
- **Selection rule:** Repeated sentences noted in the seven units by the principal and S-LANG; all seven chapters were eligible. Repetition of single words was left out.
- **Dependencies:** WW-V-2407, WW-V-2409, WW-V-2425, WW-V-2433, WW-V-2437.
- **Route:** [V08 reading](readings/WW_MAIN_V08_READING.md) E 5.
- **Current authority:** This version (WW-TX-0008, v1, 2026-12-23).

### WW-C-9002.v4 — Reliability of the narration of named narrators

- **Proposition:** Throughout the eight volumes the narration of narrators who have a name can mostly be believed as to the occurrence of outwardly visible acts and speech. A clear report written with knowledge, from the time of the scene, that it was false is found twice, in V04 chapter 7 and in V06 chapter 3. A mistaken belief of the moment is sometimes written without notice (V07 chapters 2 and 4, V08 chapter 7). Reports of what a thing is, of the effect of an act, of a person's state and knowledge, and of causes cannot be believed to the same degree. Reports on the narrator's own knowledge can sometimes not be told from withholding (WW-C-1824.v3); chapters 2, 5 and 6 of V08 are cases. New in V08 are two kinds. A sentence may be false by one use of a name and exact by another (chapter 6). And where a second named narrator is present, the acts agree while a summary of habits and an account of one's own nights do not (chapter 7).
- **Scope class and boundary:** FORM. From V01 to the end of V08. Counted are the segments of every narrator who has a name, whoever it is. This changes v3, which had set the segments of フラン (V07 chapter 4) and of アルテ (Arute, V07 chapter 7) beside the claim for comparison only. They are now counted by the same rule as フラン's sections in V08 chapter 7. The claim is not extended to units without a named narrator. The false statements of the outside narrator of V08 chapter 4 are set beside it for comparison and not counted.
- **Units drawn on:** Those of v3, with WW-U-2104 and 2107, which v3 had for comparison, and WW-U-2402, 2403, 2405, 2406, 2407. WW-U-1504 (V05 chapter 4, told by フラン) falls under the rule as well. It was not gone through for this claim; only 〔V05 s019.b0062〕 was used. For comparison WW-U-2404.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V08 (s040).
- **Warrant class:** OBSERVATION (the discrepancies), INFERENCE (their extent).
- **Confidence and reason:** Medium, as before. The discriminator was tested on a second volume and not met. The confidence is not raised, because the nearest case is nearer than that of V07 and because a second witness exists in one chapter only. The changed rule of counting moves nothing: it adds one mistaken belief of the kind already named and no false report.
- **Support:** As in v3. V07 chapter 4: フラン writes as if parts of the statue had broken off on the way, and hears later that they had been lost in a war 〔V07 s020.b0141〕〔V07 s020.b0170〕; v3 had this case for comparison. In V08 the two narrators of chapter 7 agree on what happened: the promise 〔V08 s034.b0478〕〔V08 s034.b0549〕, the grey-haired witch 〔V08 s032.b0087〕〔V08 s034.b0320–0325〕, the shrine 〔V08 s032.b0209〕〔V08 s032.b0282–0299〕. Chapters 2 and 5 leave out and do not falsify 〔V08 s014.b0391–0394〕〔V08 s025.b0488–0523〕.
- **Counterevidence:** (1) The summary that she searched every morning 〔V08 s034.b0175〕 against two days without a search in her own diary 〔V08 s034.b0261〕〔V08 s034.b0267〕. It may sum up the first days. (2) The stabbing told in exchanged names 〔V08 s030.b0091〕〔V08 s030.b0370–0373〕; the act occurred, and by the names borne since then the sentence is exact. (3) A remark of the guard that the scene does not contain 〔V08 s017.b0027–0030〕〔V08 s017.b0005–0014〕. (4) “There is nothing” in a shrine where a girl lies 〔V08 s032.b0282〕, corrected at once. (5) フラン's return to her home in V05 〔V05 s019.b0062〕 against the ruin of V08 〔V08 s034.b0573–0575〕, open (WW-X-2442). (6) The sister who “vanished from this country” 〔V08 s032.b0038〕 and lies in the shrine 〔V08 s032.b0185〕; where she went was seen by nobody, and the sentence most likely gives what the girl believed. The instances named in v3 remain.
- **Strongest rival:** The narrator is unreliable from the start, and the text shows only the part that has come to light. Chapter 7 gives this rival its best support so far, since the falsity about the nights becomes known only because someone else looked.
- **Discriminator:** As before: that later text shows that an outwardly visible act or speech, which a named narrator stated in the narration to have occurred, had not occurred. Not fulfilled in V08. Words spoken to a person of the story 〔V08 s034.b0132〕 are not reports of the narration and do not count.
- **Selection rule:** For V08, the reports of the narration which D or a specialist marks as restated by, or in conflict with, another passage; each was opened in the source. For V07 chapters 4 and 7 the cases noted in v3 were taken over; the two chapters were not gone through again. V05 chapter 4, which the former versions did not list, was not gone through, and it was not searched whether the earlier volumes have further segments of this kind that are missing from the list. A table of true and false sentence by sentence was not made.
- **Dependencies:** Those of v3; WW-C-2403, WW-C-2411, WW-C-2414, WW-C-2416; WW-X-2404, WW-X-2422, WW-X-2433, WW-X-2434 (confirmed at the name tier); WW-X-2409, WW-X-2429 (possible, very high).
- **Route:** [V08 reading](readings/WW_MAIN_V08_READING.md) E 6. The former version is in the [V07 reading](readings/WW_MAIN_V07_READING.md), E 6 and I.
- **Current authority:** This version (WW-TX-0008, v4, 2026-12-23). The former version is WW-C-9002.v3. The revision is WW-R-2403.

### WW-C-1824.v3 — Disclosing afterwards what one already knew

- **Proposition:** In chapters 3, 5 and 8 of V06, chapters 3, 6 and 8 to 10 of V07, and chapters 2, 5 and 6 of V08, the narrator, who is イレイナ or a travelling witch not named as such, discloses to the reader only afterwards something important that she already knew at that point of the plot. フラン's segment in V07 chapter 4 has the same form. The way of disclosing and the weight of what was withheld differ from chapter to chapter.
- **Scope class and boundary:** CROSS_UNIT, FORM (a property of the narration). V06 to V08. As to the narrator's personality it is left at a hypothesis.
- **Units drawn on:** Those of v2, with WW-U-2402, 2405, 2406.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V08 (s040).
- **Warrant class:** OBSERVATION (the gap between the time of knowing and the time of disclosing), INFERENCE (bringing them together as one form).
- **Confidence and reason:** High as a property of the narration, low as personality; both as before.
- **Support:** As in v2. V08: 〔V08 s014.b0082–0084〕〔V08 s014.b0391–0394〕; 〔V08 s025.b0382〕〔V08 s025.b0488–0523〕; 〔V08 s030.b0109–0115〕〔V08 s030.b0356–0361〕.
- **Counterevidence:** As in v2. In chapter 3 of V08 no such disclosure was found. In chapter 7 イレイナ tells the reader at once that the girl is フラン 〔V08 s034.b0062〕, and what she leaves out about her nights is disclosed by フラン and not by herself.
- **Strongest rival:** An explanation at the end is the ordinary construction of a short story and does not deserve to be counted as a property of the narrator.
- **Discriminator:** As printed in v2: that the narrator herself names what was withheld as withheld from the reader. V08 chapter 5 meets it for the circumstances: she says in the narration that they are put aside for now 〔V08 s025.b0382〕 and later takes them up 〔V08 s025.b0488〕. There the withholding is shown as an act of the narrator, which speaks against the strongest rival in this one chapter; it does not decide the others, and the confidence stays. She does not say that the decisive fact, the woman who recommended ミスティ (Misuti), is among what she puts aside. A sharper condition is therefore set for the time from V09 on, and has not been applied to V08: that she names the decisive fact as withheld, or says that what she holds back is the decisive thing.
- **Selection rule:** As before, extended to the five chapters of V08 that イレイナ narrates.
- **Dependencies:** Those of v2; WW-C-2403, WW-C-2407, WW-C-2411. For イレイナ: WW-X-2404, WW-X-2422 (confirmed at the name tier), WW-X-2429 (possible, very high).
- **Route:** [V08 reading](readings/WW_MAIN_V08_READING.md) E 6. The former version is in the [V07 reading](readings/WW_MAIN_V07_READING.md), E 6 and I.
- **Current authority:** This version (WW-TX-0008, v3, 2026-12-23). The former version is WW-C-1824.v2. The revision is WW-R-2404.

### WW-C-1825.v3 — The form that makes one's own kindness small

- **Proposition:** The narrator who has a name tends to report her own kindness as small. There are several forms, and they cannot be bound together into one habit. Four were found: she does not say it of her own accord; she first gives a reason lighter than the act; she adds another reason later; she says it only where it does not reach the person. It can often be read that the small reason is also one of the real reasons. Harm done to others, and profit made by them, is sometimes told in the same light tone.
- **Scope class and boundary:** SUBJECT. The narrator at the name tier. V06 to V08.
- **Units drawn on:** Those of v2, with WW-U-2402, 2405, 2406, 2407.
- **Corpus and knowledge boundary:** To the end of WW-MAIN-V08 (s040).
- **Warrant class:** INFERENCE (comparison of act and report).
- **Confidence and reason:** Medium, as before. In V08 another narrator confirms one act that イレイナ's narration does not report. One act with a second witness does not decide what the other reports are worth.
- **Support:** As in v2. V08: the box burnt and sympathy denied twice 〔V08 s028.b0166–0167〕〔V08 s030.b0165–0167〕; the nights over books of magic, reported by フラン 〔V08 s034.b0276–0278〕 and passed off as study of the ruin 〔V08 s034.b0132〕; the wish that the days might go on, in the diary alone 〔V08 s034.b0260〕〔V08 s034.b0273〕; the praise of a teacher to someone who cannot know who is meant 〔V08 s034.b0454〕.
- **Counterevidence:** She says openly that she did not want the traveller to die 〔V08 s030.b0518〕. The same diary shows that some of her silences hide envy and disgust 〔V08 s034.b0121–0123〕〔V08 s034.b0245〕〔V08 s034.b0332–0335〕. In chapter 2 the light tone covers a fee 〔V08 s014.b0438–0452〕.
- **Strongest rival:** It is an art of narration for giving the story its closing twist and does not measure personality by comparison with acts.
- **Discriminator:** As before: an instance in which the narrator tells the reason for helping too warmly and the act does not come up to it. V08 has a near case. At the inn she says that it would have to be stopped at once if ミスティ were being ruined 〔V08 s025.b0413〕, when she already had reason to doubt that. The condition is hypothetical and she does act, so that it is not counted as met.
- **Selection rule:** For V06 and V07 as in v2, scenes of help picked out of the WW-OP rows, with the question whether and how she reports them. For V08, the scenes of help in chapters 2, 5, 6 and 7 that D discusses; a complete list was not made.
- **Dependencies:** Those of v2; WW-C-2414, WW-K-2430, WW-V-2444. WW-X-2404, WW-X-2422, WW-X-2434 (confirmed at the name tier), WW-X-2429 (possible, very high).
- **Route:** [V08 reading](readings/WW_MAIN_V08_READING.md) F 1. The former version is in the [V07 reading](readings/WW_MAIN_V07_READING.md), F 1 and I.
- **Current authority:** This version (WW-TX-0008, v3, 2026-12-23). The former version is WW-C-1825.v2. The revision is WW-R-2405.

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
| WW-C-2402.v1 | WW-U-2402 | Use given to someone who counts herself worthless | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2403.v1 | WW-U-2402 | A decisive perception left out, every act told true | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2404.v1 | WW-U-2403 | Ignorance and knowledge end in the same closedness | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2405.v1 | WW-U-2404 | Evil is recognised by its costume | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2406.v1 | WW-U-2404 | The outside narration twice says what is not so | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2408.v1 | WW-U-2405 | A belief in power makes itself true | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2409.v1 | WW-U-2405 | She keeps away because she fears her own wanting | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2410.v1 | WW-U-2406 | Twins are one person: false in nature, true in society | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2411.v1 | WW-U-2406 | The exchange withheld without notice | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2412.v1 | WW-U-2406 | The end answers the need to be seen | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2413.v1 | WW-U-2407 | The promise of a tomorrow is kept twice | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2414.v1 | WW-U-2407 | Two narrators make each other checkable | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2415.v1 | WW-U-2407 | Words without a first speaker | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2416.v1 | WW-U-2407 | The report of the girl's death is the belief of the moment | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |
| WW-C-2417.v1 | WW-U-2407 | One always knew more | [V08 annex](registers/WW_MAIN_V08_REGISTER_ANNEX.md) K |

V02 annex claims WW-C-0601.v1 to WW-C-0637.v1: WW-C-0628 and WW-C-0636 are not listed here because they stand in full in the section above.

V03 annex claims WW-C-0901.v1 to WW-C-0914.v1 each rest on one unit; none of them is repeated in full above. The claims of V03 that rest on more than one unit are WW-C-0915.v1 to 0922.v1 in the section above.

V04 annex claims WW-C-1201.v1 to WW-C-1221.v1: WW-C-1202, 1218 and 1219 rest on more than one unit and stand only in the section above. WW-C-1221.v1 stands in the annex for its local part (chapter 10) and in the section above for its extension to chapters 7 to 9. The claims of V04 that rest on more than one unit are WW-C-1202, 1218, 1219, 1221 and 1222 to 1227 in the section above.

V05 annex claims: 28 of the 39 claims of V05 rest on one unit or on the form of one unit and stand in the annex; none of them is repeated in full above. The eleven claims that rest on more than one unit are WW-C-1506, 1523, 1528, 1530, 1532, 1533 and 1535 to 1539 in the section above. Their fields for the strongest rival, the discriminator and the selection rule were written out from the reading when the rows were copied here; the reviewer checked these three fields in the second closure check. The corrections made after it (WW-C-1506, 1528, 1530 and 1538) have not been checked again.

V06 annex claims: WW-C-1801.v1 to WW-C-1822.v1 rest on one unit and stand in the annex; none of them is repeated in full above. WW-C-1823 to 1827 rest on more than one unit and stand in the section above. The labels were written for this index at the closeout.

V07 annex claims: WW-C-2102.v1 to WW-C-2116.v1 rest on one unit and stand in the annex; none of them is repeated in full above. WW-C-2101 and WW-C-2117 to 2119 rest on more than one unit and stand in the section above. The labels were written for this index and do not state the reading.

V08 annex claims: WW-C-2402.v1 to WW-C-2406.v1 and WW-C-2408.v1 to WW-C-2417.v1 rest on one unit and stand in the annex; none of them is repeated in full above. WW-C-2401, 2407, 2418 and 2419 rest on more than one unit and stand in the section above. The labels do not state the reading.

## Forecasts (WW-F)

Copied unchanged from section J 5 of [V01 精読](readings/WW_MAIN_V01_READING.md). They were frozen before any later volume was opened, and they are not genuinely held out (method section 11): the principal and the specialists declared that they may have met outside information about the work. A later transaction records an outcome in its own history and in the `Result` cell; it never changes the question, the rival or the confidence.

*Added 2026-12-23 (WW-CP-01, WW-R-9032).* WW-F-0301〜0320：外れる条件と境がなく、判定できない形である。遡って条件を付けない。経過だけを残し、予測の力に数えない。

| ID | Question or prediction | Rival | Boundary known to the author | Frozen at | Exposure note | Result |
|---|---|---|---|---|---|---|
| WW-F-0301 | 後の巻も、一つの章に一つの土地の短い話を主とし、同じ語り手の一人称で語られる（確信の程度は高）。 | 長い一続きの筋に移る。語り手が替わる章が現れる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持（例外を添える）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：一部支持（名の段では支持、旅路の段は第十四章により未決）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：一部支持（対抗の一部も当たる）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：一部支持（対抗の一部も当たる）。本文が示すこと：一章一土地が主。第二章と第三章は同じ土地。語り手が替わる章が複数ある。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：一章に一つの土地と一人称が主で、語り手の替わる章が混じる。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: One place and one first person to a chapter continue in six chapters; the remaining four chapters become one continuous story. Besides イレイナ and the “I” without a name there are three narrators. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: One place and one first person to a chapter in 2, 5 and 6. Exceptions are chapter 3 with two cities, 4 with an outside narrator, 7 with two who say “I”. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0302 | 重い結末の話と、笑いの話が、引き続き混ぜて置かれる（高）。判定は、章の結末が閉じているか、調子がどう変わるかを、章ごとに記して行う。 | どちらか一方に傾く。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：第七章が重く、第五章と第九章が笑い、第八章は両方をもつ。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：重い話（第五章）と軽い話（第二、六、七章）が混じる。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: Weighty stories (chapters 3 and 5) and light ones (chapters 2 and 4) are mixed. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: Comic and grave stories are mixed (E 1). Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0303 | 自分を三人称で描く名乗りの型は、散らばって続き、章ごとに違う働きを与えられる（中から高）。 | 第一章と巻末で枠を作ったので、それを区切りとして消える。または、巻の初めと終わりだけに移る。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持（対抗の一部も当たる）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持（働きが章ごとに違う）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：G 節の表。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：名乗りの型が五回。芝居の中で使う例がある。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The self-introduction formula stands in five places. フラン uses it too, and in chapter 9 it is cut off in the middle (E 3). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: The introduction formula stands in chapters 5, 6 and 7, each time altered 〔V08 s025.b0012〕〔V08 s025.b0252〕〔V08 s028.b0042〕〔V08 s032.b0218–0219〕. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0304 | 章の並びは、引き続き出来事の順とは限らず、旅立ちの前か修行の頃に戻る章がまた現れる（中）。 | 以後は時間の順に進む。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：一部支持（前半）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持（前半と後半）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：前半は支持。後半は当たらない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：前半は支持。後半は形を変えて近い。本文が示すこと：第四章がフランの修行の頃に戻る。語り手の修行ではない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：修行の頃へ戻る章も、章をまたぐ続きの話もない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The days as a disciple of a person who gives the name フラン are told in the last segment of chapter 4 〔V07 s020.b0102–0108〕 (to say that this is the フラン of the earlier volumes requires the possible edge WW-X-2112, very high). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: The order of the chapters is not that of the events. Chapter 7 goes back to フラン's childhood, not to イレイナ's training. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0305 | 〈旅の途中〉のような続きものが、別の人物で、また置かれる（中から低）。 | この形は第一巻で閉じている。または、同じ三人が戻る。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：この巻に支えなし（外れとはまだ言えない）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持の候補（形の違いを添える）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持（〈旅の途中〉と形が違い、章が続く）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持（形は〈旅の途中〉と違う）。本文が示すこと：第六章で姉妹の線が姉妹の声で続く。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：修行の頃へ戻る章も、章をまたぐ続きの話もない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The serial is set up with two new students and a teacher. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: Chapters 4 and 5 share a town, and 1 and 7 one event. There is no serial in the sense of V01. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0306 | サヤが場面に現れ、イレイナと会う（中から高）。渡した帽子〔V01 s009.b0499–0504〕が、その時に言及される（中から低）。 | 約束〔V01 s011.b0030–0033〕は開いたまま保たれる。または、約束によらない偶然の再会になる。第十四章の師との再会が、その前例である。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | WW-TX-0002（V02 の終わりまで）：支持（凍結時に〔外部知識の混入の疑い〕。予想の力の証拠に数えない）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：第二巻の判定を保つ（凍結時に〔外部知識の混入の疑い〕）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：前半は既刊の判定を保つ。後半は起きていない（凍結時に〔外部知識の混入の疑い〕）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：前半は支持。後半は起きていない。本文が示すこと：会う。渡した帽子は言われない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: サヤ appears in a scene but misses イレイナ and does not meet her (dependent on WW-X-2111). The pointed hat is mentioned only as part of the figure of an acquaintance 〔V07 s020.b0025〕; it is not written that it is the hat that was given. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: サヤ appears; she and イレイナ do not meet. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0307 | フランが再び現れるか、その過去が語られる（中）。師は、次に会う時も、訪ねて来る側になる（低）。 | 師弟の線は第十四章で閉じ、以後は名が出るだけになる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | WW-TX-0002（V02 の終わりまで）：一部支持（凍結時に〔外部知識の混入の疑い〕）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：前半は支持、後半は判定できない（凍結時に〔外部知識の混入の疑い〕）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない（名指しのない言及だけ）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：前半は支持。後半は当たらない。本文が示すこと：第四章の過去と、第九章の再会。訪ねて来たのではなく、別の用で居合わせる。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: An affair of フラン's past is told (dependent on the possible edge WW-X-2112, very high). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: フラン's past is told, and it is she who comes to イレイナ 〔V08 s034.b0541–0553〕 (WW-X-2433). The row carries a mark of possible outside knowledge. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0308 | 母の過去か、ニケの本の作者の本名が言われる（中）。言われるなら、二つは結びつく（中）。 | 手がかりだけが増え、言われない。または、作者は別の人である。反証になるのは、ニケが母とは別の人として場面に現れることである。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | WW-TX-0002（V02 の終わりまで）：起きていない。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：起きていない。対抗〈手がかりだけが増え、言われない〉に沿う。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。0310 には結ばれない手がかりが一つ増えた。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：起きていない（手がかりは増えた）〔外部知識の混入の疑い〕。本文が示すこと：言われない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：母の過去も、作者の本名も言われない。〈ニケの冒険譚〉が、イレイナの持ち歩く本として出るだけである〔V06 s022.b0008〕。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: Neither the mother nor the author of the books is named. Only the material on the master's face increases [suspected outside knowledge]. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: Neither the mother nor the author of the books is named. For the person フラン wanted to see there is a new rival (WW-X-2443). Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0309 | 師の会いたい人〔V01 s021.b0012〕は、イレイナの母だった（低から中）。 | この巻に出ていない人である。または、明かされない。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | WW-TX-0002（V02 の終わりまで）：起きていない。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：起きていない。関係の材料は増えた。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。0310 には結ばれない手がかりが一つ増えた。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：起きていない。本文が示すこと：言われない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: Neither the mother nor the author of the books is named. Only the material on the master's face increases [suspected outside knowledge]. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: Neither the mother nor the author of the books is named. For the person フラン wanted to see there is a new rival (WW-X-2443). Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0310 | 第十一章の、昔の旅の魔女〔V01 s025.b0257–0262〕は、母またはニケと結ばれる（低から中）。 | 瓜二つの他人のまま、二度と触れられない。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | WW-TX-0002（V02 の終わりまで）：起きていない。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：起きていない。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。0310 には結ばれない手がかりが一つ増えた。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：起きていない。本文が示すこと：言われない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: In chapter 4 a travelling witch of former times whose face could be mistaken for イレイナ's appears once more 〔V07 s018.b0047–0048〕〔V07 s020.b0153〕. Whether she is the same person as the travelling witch of V01 chapter 11 〔V01 s025.b0257–0262〕 is not written. She is connected neither with the mother nor with ニケ [suspected outside knowledge]. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: A travelling witch who looks like イレイナ appears again. She is joined to フラン's master (WW-X-2438), and to the witch of V01 chapter 11 by nothing that was found. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0311 | 帰郷は、近い巻では描かれない（中から高）。根拠は、まだ先になりそうだという本人の言葉〔V01 s029.b0391–0392〕と、巻末の向き〔V01 s031.b0337–0339〕である。 | 早い時期に、一時の帰郷が描かれる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持（この巻まで）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持（この巻まで）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持（この巻まで）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持（この巻まで）。本文が示すこと：描かれない。フランが頼み、語り手はいずれと答える。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：帰郷も、母との約束も出ない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: There is no homecoming. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: There is no homecoming of イレイナ. Two others go home, one to an attack and one to a ruin. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0312 | 第一巻の、順の決まらない章（第二、四、六、十、十一、十二章）は、後の巻でも位置が決まらない（中）。 | 後の巻が、どれかの土地か人に触れ、年数の付いた点に結びつける。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：触れる章がない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. No material that touches it has been found. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: no material that touches it was found. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0313 | 旅立ちから第一章までの約二年のことが、回想の章として語られる（低から中）。 | 空いたままにされる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：起きていない。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：起きていない。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：起きていない。本文が示すこと：語られない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. No material that touches it has been found. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: no material that touches it was found. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0314 | 一章だけの土地の人々（ニノ、アベル、ミナ、ミラロゼ、二つに分かれた国の人々）は、再び現れない（中）。J 4 のとおり、再登場や名を低く見積もる予想は、この巻の前半で三度外れ、後半では外れなかった。 | その中の誰か、または噂が、後の章に現れる。旅に出ることを口にしたミラロゼ〔V01 s026.b0410〕が、最も余地を残している。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持（この巻まで）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持（対抗の〈噂が現れる〉も一部当たる）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持（この巻まで）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持（この巻まで）。第一読の保留を改めた。本文が示すこと：名の挙がった人々は現れない。第九章のミナは、第一巻第十章のミナではなく、第一巻第一章で舞台に出なかった妹である（第 28 行）。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. No material that touches it has been found. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: The names ニノ (Nino), アベル (Aberu) and ミラロゼ (Miraroze) do not appear. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0315 | 手を貸すかどうかの分かれ方は、引き続き一つの方針に収まらない（高）。自分の危険を引き受けて動く章が、また現れる（中）。 | 第十二章は一度きりで、以後は、関わらない側に寄っていく。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持（WW-C-0643）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：分かれ方は一つに収まらない（F 節）。第九章で頭領の所へ乗り込む。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：手を貸す方針は一つにまとまらない（WW-C-1826）。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The policy of lending a hand does not come together into one (addition to WW-C-1826). An instance of acting at her own risk is in chapter 9 〔V07 s035.b0117–0119〕. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: No single rule for helping (WW-C-1826). Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0316 | 母との三つの約束〔V01 s027.b0084–0098〕が、言葉として引かれるか、試される（中から低）。 | 約束は第十三章の中だけのもので、以後は語られない。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：起きていない。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：起きていない。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：起きていない。本文が示すこと：引かれない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：帰郷も、母との約束も出ない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. No material that touches it has been found. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: no material that touches it was found. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0317 | 別れが辛いから留まらない、という第十四章の考え〔V01 s031.b0055–0057〕〔V01 s031.b0291–0299〕が、後の章の別れでも言葉になる（中）。 | 師が相手だった時に限られ、ほかの別れでは言われない。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：この巻では言葉にならない（近い情動はある）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：第九章で、長く一緒にいると別れが辛くなると語り手が言う〔V05 s029.b0416–0417〕。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：触れる材料を見つけていない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. No material that touches it has been found. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: A near thought in chapter 5, with another reason 〔V08 s027.b0007–0008〕. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0318 | 魔法の統括協会〔V01 s011.b0015〕が、名だけでなく、人か出来事として現れる（中）。病や死に対する魔法の限界が、はっきり述べられる（低から中）。 | 一度だけの名のまま残る。第十章の沈黙が、限界の唯一の示唆のまま残る。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：一部支持（前半）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：前半は支持、後半は起きていない。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：前半は起きていない。後半は限界の例が一つ（はっきり述べられるとまでは言えない）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：前半は支持。後半は起きていない。本文が示すこと：協会は第四章と第九章に人として現れる。病への限界は述べられない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：協会は仕事を頼む側として現れ、魔法で病を治せない限りが言われる。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The Association is mentioned once only, as the place that passes on the request to restore the statue 〔V07 s018.b0006〕. The healing magic of chapter 3 cures the eyes and in exchange takes away the power of magic 〔V07 s017.b0221–0224〕. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: The Association acts through a campaign 〔V08 s018.b0009〕. マトリシカ has met nobody who could cure her 〔V08 s014.b0207〕. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0319 | いつ、誰に向けて語っているのかは、明かされない（中）。 | 本か、手紙か、人に聞かせる話であることが示される。ニケの本と巻の形の近さ〔V01 s027.b0009〕が、その余地を残す。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持（対抗の一部も当たる）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持（対抗に近い材料が増えた。WW-C-1225）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。対抗の一部（人に聞かせる話）が第一章と第八章で当たる。本文が示すこと：第一章に作中の聞き手がいる。各章の文章の宛先は示されない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：語る時と相手は明かされない。自分の偽りを省みる文はない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The time of telling and the addressee are not disclosed. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: The time and the listener of イレイナ's telling are not disclosed. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0320 | 自分の偽りや、人の容貌への評価を、語り手が後から大きく省みることはない（中）。 | それを問う相手か場面が置かれる。第八章の、見た目で態度を変えたという自覚〔V01 s018.b0100〕が、その芽になる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0002（V02 の終わりまで）：支持（第十三章を注意すべき近い例とする）。経路は [V02 精読](readings/WW_MAIN_V02_READING.md) J。判定は閉じない。WW-TX-0003（V03 の終わりまで）：支持。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：一部支持。本文が示すこと：占いと噓は省みない。容貌の自賛はやめたと言う〔V05 s012.b0065〕が、すぐ崩れる。第九章で、魔法使いが嫌われる理由に自分の行いを数える。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：経過だけを足す。閉じない。本文が示すこと：語る時と相手は明かされない。自分の偽りを省みる文はない。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): only the course so far is added; not closed. What the text shows: The teacher names in the narration that her own words ring false 〔V07 s036.b0016〕, but does not say that she regrets a falsehood. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): only the course is added; not closed. What the text shows: No large later self-reproach for a falsehood was found. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-0601 | サヤが再び場面に現れ、第八章のネックレスか小指の約束が言及される（中）〔外部知識の混入の疑い〕　外れる条件：第五巻の終わりまでに、サヤが場面に現れないか、現れてもネックレスと小指の約束のどちらにも触れられない | 約束は待つ言葉のまま開いておかれ、ネックレスは二度と言われない（S_RECUR の対抗と同じ） | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：この巻では外れていない（サヤは現れ、ネックレスの語は出る。境界は第五巻）。第二巻第八章のネックレスの言及としての支持は WW-X-0991 と旅路の段に依存するので、閉じる案は査読の第二の追補の後に取り下げた。凍結時に〔外部知識の混入の疑い〕があり、予想の力の証拠に数えない。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：この巻では外れていない（境界は第五巻）。凍結時に〔外部知識の混入の疑い〕。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：第九章にサヤが現れ、第八章でサヤに貰ったネックレスが言われる〔V05 s025.b0287〕。同じ物である縁は高い（第 14 行）。小指の約束は言われない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0602 | 魔法統括協会が、サヤの出ない場面で人か依頼として現れる（中）　外れる条件：第五巻の終わりまでに、協会がサヤの出ない場面で一度も名指されない | 協会は第八章のサヤのための設定で終わる | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：支持。閉じる案。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0603 | フランとの次の再会か、〈フランの冒険譚〉の話を師に告げる場面が語られる（中から低）　外れる条件：第五巻の終わりまでに、フランとの再会も、本のことを師に告げる場面も語られない | 師は出るが本には触れない（S_RECUR の対抗）。または第十章の予感だけで閉じる | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：起きていない（境界は第五巻）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない（境界は第五巻）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：支持。本文が示すこと：第九章で再会し、本の作者の話をする。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0604 | 一つの章に一つの土地の作りと〈私〉の語りが続く（高）。プロローグとエピローグの枠も再び使われる（中）　外れる条件：第三巻で、一つの章が複数の土地にまたがる長い筋が主になるか、〈私〉でない語りが章の主になる（前半）。第五巻の終わりまでにプロローグとエピローグの対の枠が一度も使われない（後半） | 長い一続きの筋に移る。枠はこの巻だけの試み | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：前半：支持（〈私〉の語りを語りの形、つまり一人称の語りと読む場合。語り手の同一と読めば第十二章で外れる）。境界は第三巻なので、この読み方を明記して閉じる案。後半：起きていない（境界は第五巻）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。J 節の案により前半の判定を閉じ、後半は閉じない。WW-TX-0004（V04 の終わりまで）：後半：起きていない（境界は第五巻）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：後半は外れ。本文が示すこと：第一章は枠の始まりだが、対になる終わりがない。第八章は枠の場所に戻る途中の章である。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により後半の判定も閉じる |
| WW-F-0605 | 名のない章が続き、語り手の同定を章ごとに問う必要が残る（中から高）。名のない章の語り手がイレイナと別人だと分かる章は出ない（中）　外れる条件：第五巻の終わりまでに、すべての章の本文に語り手の名が出るようになる（前半）。名のない章の語り手がイレイナと別人だと本文で分かる章が出る（後半） | 各章に名が出るようになる。または別人の語り手の章が現れる（S_RECUR の対抗は第四章か第二章の型） | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：前半：支持（境界は第五巻なので閉じない）。後半：この巻では外れていない（第三の場合を添える。境界は第五巻）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：前半は支持、後半は外れていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：前半も後半も支持。本文が示すこと：第五章、第七章、第六章の結びに名が出ない。別人だと本文で分かる章はない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0606 | この巻の一章だけの人物（エリーゼ、エイヘミア、ショコラ、ロザミア、ルシエ、アナほか）は再び現れない（中から低）　外れる条件：第五巻の終わりまでに、括弧の中の人物の一人でも、名で再び場面に現れる | 少なくとも一人は再び現れる（S_RECUR の予想） | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：この巻では支持（境界は第五巻）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：支持（境界は第五巻）。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れ。本文が示すこと：ショコラとロザミアが名で場面に現れる（第 26 行）。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0607 | 語り手が知っていることを言わずに去り、その結果が後の章で問われる章が出る（低から中）　外れる条件：第五巻の終わりまでに、語り手が言わずに去った事柄の結果が、後の章で問われる場面が一度も出ない | 黙って去ることは章の中だけで閉じる | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：起きていない（境界は第五巻）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れ。本文が示すこと：ない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0608 | 地の文が読み手を誤らせる章がまた出て、名のある章でも起こる（中）　外れる条件：第五巻の終わりまでに、地の文が読み手を誤らせ後で開示する章が出ないか、出ても名のない章だけである | 地の文の誤導は名のない章の一例（第二章）にとどまる | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：支持。条件を満たすので閉じる案。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。J 節の案により判定を閉じる |
| WW-F-0609 | 去った国に意図して戻る章が出る（低から中）　外れる条件：第五巻の終わりまでに、去った国に自分の意図で戻る章が出ない（頼まれた戻りと偶然の戻りは数えない） | 戻りは偶然か、頼まれた場合に限られる | WW-MAIN-V02 の終わり（s038） | WW-TX-0002、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0003（V03 の終わりまで）：起きていない（境界は第五巻）。経路は [V03 精読](readings/WW_MAIN_V03_READING.md) J。判定は閉じない。WW-TX-0004（V04 の終わりまで）：起きていない。経路は [V04 精読](readings/WW_MAIN_V04_READING.md) J。判定は閉じない。WW-TX-0005（V05 の終わりまで）：外れ。本文が示すこと：ない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。J 節の案により判定を閉じる 追記 — WW-CP-01（2026-12-23、WW-R-9032）：前の結果に代わる。判定できない（OPEN）。主語は語り手と読む。V05 第一章の夜が別れの後の再訪なら支持、第八章の滞在の中なら外れで、WW-T-1502 が決めない。V03 第九章の戻りは頼まれた戻りで、数えない。WW-F-1514 の結果に従って判定する。主語を語り手とする読みは、結果を見た後に書いたものである。主語を狭めなければ、アムネシアの帰郷〔V04 s030.b0403〕が候補になる。支持とするには、第八章の家が〈去った国〉に当たることも要る。WW-TX-0006（V06 の終わりまで）：閉じない。本文が示すこと：期限は第五巻。第五巻第一章の夜の位置を決める文は、この巻にもない。依る行：WW-T-1502（開いた行）。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): not closed (stays as in WW-R-9032). What the text shows: The term was V05. As the course so far: the teacher seven years later had returned to ラトリタ by her own decision 〔V07 s036.b0098–0104〕. Row relied on: WW-X-2119, WW-X-2123 (for the course only). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): not closed (as in WW-R-9032). What the text shows: its boundary is V05. As the course: フラン returns of her own will to the country she fled 〔V08 s034.b0549〕〔V08 s034.b0599〕, but the forecast is read as one about its narrator. Row relied on: WW-T-1502 has no bearing from V08. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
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
| WW-F-1206 | 巻の頭に、同じ巻の後の章の旅の断片を置く構成がまた使われる（低から中）　外れる条件：第五巻の第一章が、同じ巻の後の章の筋の途中の場面でない | 第四巻だけの構成 | WW-MAIN-V04 の終わり（s036） | WW-TX-0004、2026-12-21 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | WW-TX-0005（V05 の終わりまで）：条件つきの支持。WW-T-1502 は査読の後も開いたまま（第 17 行）。本文が示すこと：第一章は第八章と同じ聞き手と家の一夜。滞在の中なら条件を満たし、再訪なら満たさない。経路は [V05 精読](readings/WW_MAIN_V05_READING.md) J。判定は閉じない。WW-TX-0006（V06 の終わりまで）：閉じない。本文が示すこと：条件は第五巻について。第六巻の第一章は後の章の断片ではない。依る行：WW-T-1502（開いた行）。経路は [V06 精読](readings/WW_MAIN_V06_READING.md) J. WW-TX-0007 (to the end of V07): not closed. What the text shows: The condition concerned V05. As the course so far: chapter 1 of this volume is the beginning of the story of chapter 6. Row relied on: WW-T-1502 (an open row). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): not closed. What the text shows: its boundary is V05. As the course: chapter 1 of V08 stands before the events of the last chapter and is no piece out of its middle. Row relied on: WW-T-1502 (open). Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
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
| WW-F-1803 | ほうきが、声か人の姿で、第八巻の終わりまでに出る（中から高）〔後書きによる〕　外れる条件：第八巻の終わりまでに、ほうきの台詞も語りもない | 道具としてだけ出る | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): term ends with V08; not closed. What the text shows: Neither speech nor narration by the broom is found. The only thing that is given a voice and speaks is the reversal watch 〔V07 s032.b0059–0067〕. The teacher says that she ordinarily talks with things of her own, but does not name the broom 〔V07 s032.b0054〕. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): failed; closed at the end of its term. What the text shows: No speech or narration by the broom. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-1804 | 若返りの薬か、それをくれた少女が、第八巻の終わりまでに言及される（低から中）　外れる条件：第八巻の終わりまでに、どちらの言及もない | 第八章で役目を終える | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): term ends with V08; not closed. What the text shows: There is no mention. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): failed; closed at the end of its term. What the text shows: No mention found. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-1805 | プリシラが、第八巻の終わりまでに名で場面に現れる（低から中）　外れる条件：第八巻の終わりまでに、名で場面に現れない | 再会の約束は、別れの冗談として閉じる | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): term ends with V08; not closed. What the text shows: The name does not appear. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): failed; closed at the end of its term. What the text shows: The name does not appear. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-1806 | ユースティア、ジュリオ、シリスは、第八巻の終わりまでに名で出ない（中から高）　外れる条件：第八巻の終わりまでに、三人のだれかの名が出る | 語り手が森の話をだれかにする | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): term ends with V08; not closed. What the text shows: The names of the three do not appear. Up to here this agrees with the prediction. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): borne out; closed. What the text shows: None of the names appears. The adventurer who frees slaves, in the diary 〔V08 s034.b0230〕, has no name and is identified with nobody. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-1807 | エリザベス、セラ、ヴィヴィアンは、第八巻の終わりまでに場面に出ない（中から高）　外れる条件：第八巻の終わりまでに、三人のだれかが場面に現れる | 学園かパン屋への再訪 | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): failed; closed. What the text shows: エリザベス appears as owner of the bakery 〔V07 s030.b0020–0022〕, ヴィヴィアン as a member of the teaching staff seven years earlier 〔V07 s035.b0177〕. セラ's name does not appear. Row relied on: WW-X-2120, WW-X-2125 (both confirmed). Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1808 | 名のある語り手の地の文が、偽りと知りながら言い切った報告が、同じ章か後の章で覆る例が、第八巻の終わりまでにまた一つ以上ある（中）　外れる条件：第八巻の終わりまでに、WW-C-9002.v2 が挙げる二つに続く三つ目の例が見つからない。物が何か、行いの効き目、人の状態、行いや発言の有無のどれについての報告でも数える。含みだけの偽りと、省略と、人物への噓は数えない | 第三章だけの芝居 | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): not closed; term ends with V08. What the text shows: The answer differs by the way of counting. See the section of J on how WW-F-1808 is counted. Row relied on: WW-C-9002.v3, WW-C-2103. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): failed under the reading adopted; closed. What the text shows: The only candidate, the sentence on the stabbing 〔V08 s030.b0091〕, is exact by the names the two have borne since, and follows what the girl with the knife believed 〔V08 s030.b0371–0372〕. By the names of birth it would be a hit by one of two ways of counting. See the section of J on WW-F-1808. Row relied on: WW-C-2411, WW-C-9002.v4. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-1809 | 黒丸の後には、第七巻でもイレイナの一人称は来ない（中から高）　外れる条件：第七巻で、黒丸の後にイレイナの一人称が来るか、黒丸が使われない | 例外が出るか、使われない | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): failed; closed. What the text shows: After the two black circles of chapter 3 stands, in the first person, イレイナ, who gives her name in that chapter 〔V07 s015.b0054〕: 〔V07 s015.b0086–0119〕〔V07 s015.b0151–0172〕. Row relied on: The narrator's name is settled within WW-U-2103. The edge that it is the same person (WW-X-2107, confirmed) is needed for the name tier only. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1810 | 第七巻にも、日付か順の入れ替えで、事情を遅らせる章がある（中）　外れる条件：第七巻のどの章にも、後の場面を先に出す並びか、前の日へ戻る区切りがない。この巻の第一章のように、後の場面を章の初めに置いて前へ戻るものは数える。地の文の中の短い思い返しは数えない | 時の順に進む章だけになる | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): supported; closed. What the text shows: Chapter 3 places at its head a letter that is written later 〔V07 s015.b0003–0027〕. Chapter 4 places last the segment of about twenty years ago 〔V07 s020.b0090–0187〕. Chapter 6 goes back later to the day of the request 〔V07 s025.b0350–0385〕. Row relied on: WW-T-2103, WW-T-2104, WW-T-2107. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1811 | 第七巻に、語り手の名が本文に出ない章がある（低から中）　外れる条件：第七巻のすべての章に、語り手の名が出る | 名が出る形が続く | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): supported; closed. What the text shows: Chapters 1 and 6. Row relied on: WW-U-2101, WW-U-2106. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. |
| WW-F-1812 | 第五章で語り手が森に入った訳が、第八巻の終わりまでに、語り手の言葉で確かめられる（低）　外れる条件：第八巻の終わりまでに、森に入った訳を語り手が言い切る文がない（森に触れるだけの文は、外れに数える） | 仮の形のまま残る | WW-MAIN-V06 の終わり（s042） | WW-TX-0006、2026-12-23 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 (at the end of WW-MAIN-V06). WW-TX-0007 (to the end of V07): term ends with V08; not closed. What the text shows: There is no mention. Row relied on: none. Route: [V07 reading](readings/WW_MAIN_V07_READING.md) J. WW-TX-0008 (to the end of V08): failed; closed at the end of its term. What the text shows: No such sentence. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2101 | The story of V08 does not make イレイナ of seven years later its narrator (high) [relies on the afterword]. Condition for failing: V08 has a segment in the first person of イレイナ that the text shows to be seven years later | It returns once as a frame | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): borne out; closed. The author had announced it 〔V07 s039.b0049〕, so that it is no hit from the text alone. What the text shows: No first-person segment is shown to be seven years later. In chapter 6 イレイナ takes four years of travel for about as long as her own 〔V08 s028.b0181〕. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2102 | アルテ or リナリア appears by name in a scene by the end of V09 (low). Condition for failing: by the end of V09 neither appears in a scene by name (the mere mention of the name is not counted) | They close with the serial | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): not yet. What the text shows: Neither name appears. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2103 | ナターシャ or ルシェーラ appears by name by the end of V09 (low). Condition for failing: by the end of V09 neither name appears in the story | They close with chapter 6 | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): not yet. What the text shows: Neither name appears; the two unnamed persons of chapter 2 do not count. Row relied on: WW-X-2406, WW-X-2407 (course only). Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2104 | シャロン appears by name in a scene by the end of V09 (low to medium). Condition for failing: by the end of V09 she does not appear in a scene by name | She is a person of one chapter only | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): came true; closed. What the text shows: She is one of the four of chapter 4 〔V08 s020.b0118–0136〕. Row relied on: WW-X-2417 (confirmed). Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2105 | The name of フラン's master, or her relationship to the narrator イレイナ, is stated explicitly in the text by the end of V09 (low) [suspected outside knowledge]. Condition for failing: by the end of V09 there is neither the name nor a sentence that states the relationship outright (clues such as a similar face or a similar habit are not counted) | Only clues of likeness increase | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): not yet. What the text shows: Neither. Likeness is expressly not counted. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2106 | V08 has a segment in the first person of a narrator who has a name and is not イレイナ (medium to high). Condition for failing: the first-person segments of V08 are all イレイナ or voices without a name | It is a volume in which イレイナ alone narrates | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): came true; closed. What the text shows: フラン tells the opening and the four black sections of chapter 7, among them two long ones, and gives her name in the story 〔V08 s034.b0057〕〔V08 s034.b0189–0282〕〔V08 s034.b0487–0525〕. Row relied on: none; the name within the chapter is enough. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2107 | In V08 the narrator after a black circle is not one and the same voice throughout (medium). Condition for failing: after the black circles of V08 the first person is in every case that of the same one person; or black circles are not used two or more times | They are uniform as the convention of the volume | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): failed as printed; closed, with the defect of the wording stated. What the text shows: After the black circles of chapter 4 speaks a narrator outside the story, after those of chapter 7 フラン. The prediction fits, and the printed condition for failing, which speaks of the first person, is met as well, for chapter 4 only because there is none. It counts neither for nor against a rule of the black circle. See the section of J on WW-F-2107. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2108 | By the end of V09 there is again one instance or more in which a narrator who has a name withholds what she knew beforehand, writes only the reaction, and later in the same story herself discloses that she had known (medium). Condition for failing: by the end of V09 there is none. The disclosing is limited to the narrator's own narration or speech. Merely skipping a scene and returning to it later is not counted | It is a manner of the two stories of this volume only | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): came true, already on chapter 5 alone; closed. What the text shows: Chapter 5: she cannot nod to the theory, and why is told after the test 〔V08 s025.b0412–0414〕〔V08 s025.b0488–0523〕. Chapter 6: her unease, and its ground after the attack 〔V08 s030.b0314–0315〕〔V08 s030.b0356–0361〕. In both, more than a scene is skipped, for the reaction stands in the text without its reason. Row relied on: WW-C-2407, WW-C-2411. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2109 | The academy of ラトリタ or the bakery becomes a scene again by the end of V09 (low). Condition for failing: by the end of V09 there is no scene in that country | It closes with two times | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): not yet. What the text shows: None. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2110 | The affair of the village of beauties is recalled by the narrator by the end of V09 (low). Condition for failing: by the end of V09 there is no sentence in which the narrator touches on that village or its custom | The memory stays with its lid on | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): not yet. What the text shows: No sentence found. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2111 | By the end of V09 the narration of a narrator who has a name again has one or more reports of which the text shows that she knew at the time of the scene that they were false (medium). Counted are only those for which a sentence of the same chapter or a later one shows that the narrator knew the fact on the spot. It may be any of these: what a thing is, the effect of an act, a person's state and knowledge, whether an act or a speech took place. Not counted are what was believed at the time and later proved wrong, omissions, lies to a person of the story, and wording that can be taken in two ways. Condition for failing: by the end of V09 there is no instance that fits this way of counting | It is an act put on twice only, in V04 and V06 | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): not yet. What the text shows: No instance. The sentence on the stabbing can be taken in more than one way, by the names of birth, by the names borne since, or by the belief of the girl who held the knife, and such wording is expressly excluded. If it were taken by the names of birth alone, one would still have to count the night at the fire, on which she heard the truth, as the scene. Row relied on: WW-C-2411. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2112 | By the end of V08 the narration of a narrator who has a name again has one or more instances in which a mistaken belief held at the time is written without notice and turns out, in the same chapter or a later one, to have been wrong (medium to high). Condition for failing: V08 has no such instance. Sentences with a mark of conjecture (〈らしい〉 (it seems), 〈でしょう〉 (probably), 〈と思いました〉 (I thought)) are not counted | It is a manner concentrated in this volume | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): came true; closed. What the text shows: The girl's death 〔V08 s032.b0209〕, corrected on waking 〔V08 s032.b0305〕. The sentence has no mark of conjecture. Row relied on: WW-C-2416. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2113 | In a story told by イレイナ in her teens, a sentence that touches on a promise or a plan to return later to the academy appears by the end of V09 (low). Condition for failing: by the end of V09 there is no sentence that touches on the disaster seven years later or on returning to the academy | It closes with the serial, and the narration of the journey stays silent | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): not yet. What the text shows: No sentence found. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2114 | The words of seven years earlier, that she has experience of going back in time, are explained by the end of V09 by naming which event it was (low). Condition for failing: by the end of V09 there is no sentence that names that experience | It remains only as something that recalls V03 chapter 11 | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): not yet. What the text shows: No sentence of hers. The passage in chapter 7 is フラン's. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2115 | Where the remaining reversal watch went is said by the end of V09 (low). Condition for failing: by the end of V09 there is no sentence that touches on the reversal watch | It stays unwritten | To the end of WW-MAIN-V07 (s042) | WW-TX-0007, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged (at the end of WW-MAIN-V07). WW-TX-0008 (to the end of V08): not yet. What the text shows: No mention found. Row relied on: none. Route: [V08 reading](readings/WW_MAIN_V08_READING.md) J. |
| WW-F-2401 | V09 has at least one scene in which フラン and イレイナ, both named, are on the road together as companions (medium). Scenes from the year of training are not counted, nor is a chance meeting in one place. Condition for failing: V09 has no such scene | The agreement of the last page is all there is, and V09 begins with イレイナ alone | To the end of WW-MAIN-V08 (s040) | WW-TX-0008, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2402 | If V09 has a scene that fulfils WW-F-2401, a later passage of V09 shows or says that the two have parted (medium to high). Condition for failing: V09 has such a scene and no later passage that shows or says so. If V09 has no such scene, the prediction is without object and is not counted | They stay together beyond the volume | To the end of WW-MAIN-V08 (s040) | WW-TX-0008, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2403 | V09 and V10 have no sentence that gives the name of フラン's master or states her relation to イレイナ outright (medium) [suspected outside knowledge]. Likeness, hints and denials do not count as such a sentence. Condition for failing: one such sentence stands in V09 or V10 | Now that フラン has told so much, the name follows soon | To the end of WW-MAIN-V08 (s040) | WW-TX-0008, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2404 | In V09 or V10 a sentence speaks of イレイナ's reaction to cats or its loss, or she touches a cat in a scene (low to medium). Condition for failing: neither volume has such a sentence or scene | The detail has done its work in V08 | To the end of WW-MAIN-V08 (s040) | WW-TX-0008, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2405 | The name マトリシカ occurs in V09 or V10, in a scene or as a mention (low to medium). Condition for failing: the name occurs in neither | The address closes her story | To the end of WW-MAIN-V08 (s040) | WW-TX-0008, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2406 | One of the two sisters of V08 chapter 6 is mentioned or appears in V09 or V10 under the name フレデリカ or ルナリーク (low). Condition for failing: neither name occurs there for either of them | The gate has closed their story | To the end of WW-MAIN-V08 (s040) | WW-TX-0008, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2407 | V09 or V10 has a scene in which イレイナ and アムネシア, both named, speak with each other, whatever its place in time (medium). Condition for failing: neither volume has such a scene | Longing remains the point, and the meeting stays put off | To the end of WW-MAIN-V08 (s040) | WW-TX-0008, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2408 | A sentence in V09 or V10 says or presupposes that イレイナ once taught フラン, or that フラン had known her before she became her teacher (medium). Condition for failing: neither volume has such a sentence | The matter stays within its chapter | To the end of WW-MAIN-V08 (s040) | WW-TX-0008, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2409 | V09 has a first-person segment whose narrator is given a name in V09 that is not イレイナ (medium to high). Condition for failing: V09 has no such segment | V09 is told by イレイナ and by voices without a name | To the end of WW-MAIN-V08 (s040) | WW-TX-0008, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2410 | In V09 or V10 something that イレイナ says or narrates about her own conduct is contradicted on a matter of fact by another person's narration or by a document of the story (low to medium). Her own later correction is not counted. Condition for failing: neither volume has such a contradiction | The diary was a single device | To the end of WW-MAIN-V08 (s040) | WW-TX-0008, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |
| WW-F-2411 | No sentence of V09 or V10 says that the people of either capital of V08 chapter 3 came from ビエラ (high). Condition for failing: one such sentence stands in V09 or V10 | A later chapter names their origin | To the end of WW-MAIN-V08 (s040) | WW-TX-0008, 2026-12-23 | Frozen before exposure to later volumes; not genuinely held out (method section 11). | not yet judged |

WW-F-0601 to 0613 are copied from section J of [V02 精読](readings/WW_MAIN_V02_READING.md), with the falsifying condition and its judgement boundary written after the prediction. The default judgement boundary is the end of V05 unless the condition says otherwise.

WW-F-0901 to 0910 are copied from section J of [V03 精読](readings/WW_MAIN_V03_READING.md), with the falsifying condition written after the prediction; the default judgement boundary is the end of V05 unless the condition says otherwise. The V03 results of WW-F-0301 to 0320 and 0601 to 0613 are written after the earlier text of each Result cell; a cell that says the judgement is closed records the proposal of that section J for a forecast whose condition was decided inside its boundary. The question, the rival and the confidence of every forecast are unchanged.

WW-F-1201 to 1214 are copied from section J of [V04 精読](readings/WW_MAIN_V04_READING.md), with the falsifying condition written after the prediction; the judgement boundary is the one each condition names (the end of V05 or V06). The V04 results of the open forecasts of V01 to V03 are written after the earlier text of each Result cell; the forecasts that section J of V03 proposed to close (WW-F-0602, 0608, 0612 and the first half of 0604) are not judged again. No forecast is closed by V04. The question, the rival and the confidence of every forecast are unchanged.

WW-F-1501 to 1516 are copied from section J of [V05 精読](readings/WW_MAIN_V05_READING.md), with the falsifying condition written after the prediction; the judgement boundary is the one each condition names (the end of V06 or V07). The V05 results of the open forecasts of V01 to V04 are written after the earlier text of each Result cell, or in place of 未判定 for WW-F-1201 to 1214. They give the final position after the review. V05 closes 29 forecasts whose condition was met or whose boundary (the end of V05) was reached: WW-F-1201, WW-F-1204, WW-F-1205, WW-F-1207, WW-F-1208, WW-F-1209, WW-F-1210, WW-F-1211, WW-F-1212, WW-F-1213, WW-F-0901, WW-F-0902, WW-F-0903, WW-F-0904, WW-F-0905, WW-F-0906, WW-F-0907, WW-F-0908, WW-F-0909, WW-F-0910, WW-F-0601, WW-F-0603, WW-F-0604, WW-F-0605, WW-F-0606, WW-F-0607, WW-F-0610, WW-F-0611, WW-F-0613 (for 0604 its second half; the first half was closed by V03). WW-F-1202, 1203 and 1214 stay open to the end of V06; WW-F-1206 stays open because it depends on WW-T-1502. WW-F-0609 stays open for the same reason as WW-F-1206 (WW-T-1502) (added 2026-12-23, WW-CP-01, WW-R-9032). The V01 forecasts are not closed. The forecasts closed earlier (WW-F-0602, 0608, 0612) are not judged again. The question, the rival and the confidence of every forecast are unchanged.

WW-F-1801 to 1812 are copied from section J of [V06 精読](readings/WW_MAIN_V06_READING.md), with the falsifying condition written after the prediction; the judgement boundary is the one each condition names (the end of V07 or V08). WW-F-1801 to 1803 lean on the afterword of V06 and are counted apart from the nine that rest on the narrative. The V06 results of the open forecasts of V01 to V05 are written after the earlier text of each Result cell, or in place of 未判定 for WW-F-1501 to 1516, and give the wording of section J. V06 closes 7 forecasts: WW-F-1202, 1203, 1214, 1508 and 1509 failed, WW-F-1506 and 1507 were supported. The question, the rival and the confidence of every forecast are unchanged.

WW-F-2101 to 2115 are copied from section J of the [V07 reading](readings/WW_MAIN_V07_READING.md), with the condition for failing written after the prediction; the judgement boundary is the one each condition names (the end of V08 or V09). WW-F-2101 leans on the afterword of V07 and is counted apart from the other fourteen. The V07 results of the open forecasts of V01 to V06 are written in English after the earlier text of each Result cell and give the wording of section J; the word 未判定 (not yet judged) in the cells of WW-F-1801 to 1812 is kept as the state at the end of V06. V07 closes 18 forecasts: WW-F-1504, 1801, 1802, 1810 and 1811 were supported; WW-F-1501 to 1503, 1505, 1510 to 1516, 1807 and 1809 failed. The question, the rival and the confidence of every forecast are unchanged.

*Note on the wording of WW-F-2109 and WW-F-2113, added 2026-12-23 after the review of pull request 1071.* In both, the printed condition for failing is not the denial of the prediction: a text can leave both unfulfilled. (WW-F-2107 had the opposite fault; there both were fulfilled.) The frozen words are not altered. Only text after the end of WW-MAIN-V07, where the two were frozen, is counted. The outcomes are read as follows.

| Forecast | Case | Prediction | Printed condition for failing | Outcome |
|---|---|---|---|---|
| WW-F-2109 | A scene at the academy or the bakery | fulfilled | not met | came true |
| WW-F-2109 | No scene in that country | not fulfilled | met | failed |
| WW-F-2109 | A scene in that country, but neither at the academy nor at the bakery | not fulfilled | not met | indeterminate |
| WW-F-2113 | In a story told by イレイナ in her teens, a sentence on a promise or a plan to return to the academy | fulfilled | not met | came true |
| WW-F-2113 | No sentence on the disaster seven years later or on returning to the academy | not fulfilled | met | failed |
| WW-F-2113 | A sentence that touches on the disaster, with none on returning | not fulfilled | not met | indeterminate |
| WW-F-2113 | A sentence on returning, but told by another narrator or by an older イレイナ | not fulfilled | not met | indeterminate |
| WW-F-2113 | A sentence on returning told by イレイナ in her teens that is neither a promise nor a plan, for example that she did not go back | not fulfilled | not met | indeterminate |

If several cases occur, a fulfilled prediction decides. A scene at the bakery outside that country would fulfil the prediction of WW-F-2109 and its condition for failing together; it would be reported as such and not counted.

*Indeterminate* means that the forecast did not come true and did not fail as printed. It closes at the end of its term in that state, unless the result depends on an open row (WW-GR-0005 (5)), counts neither as a success nor as a failure, and supports no claim; the prediction is not widened afterwards so that the case would fit it. The same reading applies to WW-F-2110, 2114 and 2115, and in marginal cases to 2103 and 2111: where neither the prediction nor the printed condition is fulfilled, the outcome is indeterminate. The review proposed that this be fixed before V09 is read. That was no longer possible: the run had already read V09 in a transaction that is not part of this publication (WW-TX-0009), so the note is not a safeguard set before exposure. It follows from the printed words alone, and the results for V09 belong to that transaction.

WW-F-2401 to 2411 are copied from section J of the [V08 reading](readings/WW_MAIN_V08_READING.md), with the condition for failing written after the prediction; the judgement boundary is the one each condition names (the end of V09 or V10). WW-F-2402 has no object, and is not counted, if WW-F-2401 fails; WW-F-2403 shares its result with WW-F-2105 should that one come true in V09. The V08 results of 43 earlier forecasts are written after the earlier text of each Result cell and come from the tables of the same section; the words not yet judged in the cells of WW-F-2101 to 2115 are kept as the state at the end of V07. V08 closes 12 forecasts: WW-F-1806, 2101, 2104, 2106, 2108 and 2112 came true; WW-F-1803, 1804, 1805, 1808, 1812 and 2107 failed. The question, the rival and the confidence of every forecast are unchanged.

## Revisions (WW-R)

*Division into parts, 2026-12-23.* All full blocks of revisions, with the introductory paragraphs of their groups and the list of errors in frozen texts from the checkpoint WW-CP-01, were moved from this place to [part 2 of this register](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER_PART_02.md), word for word, because this file was near the limit of WW-GR-0004 (4). Part 2 carries `part_of` and the authority of the whole; new revisions are written there and receive a line here. The table below was taken by script from the headings of the blocks; the blocks govern.

| ID | Heading of the block in [part 2](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER_PART_02.md) |
|---|---|
| WW-R-0601 | WW-X-0604 を SAME_REFERENT_CONFIRMED にする |
| WW-R-0602 | WW-X-0614 を SAME_REFERENT_CONFIRMED にする |
| WW-R-0603 | WW-X-0633 を SAME_REFERENT_CONFIRMED にする |
| WW-R-0604 | WW-X-0652 を SAME_REFERENT_CONFIRMED にする |
| WW-R-0605 | WW-X-0653 を SAME_REFERENT_CONFIRMED にする |
| WW-R-0606 | WW-X-0662 を SAME_REFERENT_CONFIRMED にする |
| WW-R-0607 | WW-X-0677 を SAME_REFERENT_CONFIRMED にする |
| WW-R-0608 | WW-X-0700 を SAME_REFERENT_CONFIRMED にする |
| WW-R-0609 | WW-X-0701 を SAME_REFERENT_CONFIRMED にする |
| WW-R-0610 | WW-X-0725 を SAME_REFERENT_CONFIRMED にする |
| WW-R-0611 | WW-X-0745 を SAME_REFERENT_CONFIRMED にする |
| WW-R-0612 | WW-X-0644 を SAME_EVENT_RETOLD にする |
| WW-R-0613 | WW-X-0747 を樹と雨宿りの二つの縁に分けて確認にする |
| WW-R-0901 | WW-SUB-001 を名の段の指示対象とする |
| WW-R-0902 | WW-X-0302（第三章、第五章の語り手とイレイナ） |
| WW-R-0903 | WW-X-0304（続きものの人物） |
| WW-R-0904 | WW-X-0306（妹の連れ去りと、妹の言う交際） |
| WW-R-0905 | WW-X-0307（第七章の国と、第八章の〈先日滞在した国〉） |
| WW-R-0906 | WW-X-0320（昇格試験の二つの語り） |
| WW-R-0907 | WW-X-0322（師） |
| WW-R-0908 | WW-X-0323（名のある七章のイレイナ） |
| WW-R-0909 | WW-X-0324（サヤ） |
| WW-R-0910 | WW-X-0325（イレイナの両親） |
| WW-R-0911 | WW-X-0326（ニケの冒険譚） |
| WW-R-0912 | WW-X-0327（ロベッタと、遠い果ての国） |
| WW-R-0913 | WW-X-0914 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-0914 | WW-X-0922 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-0915 | WW-X-0928 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-0916 | WW-X-0943 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-0917 | WW-X-0960 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-0918 | WW-X-0976 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-0919 | WW-X-0990 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-0920 | WW-X-0997 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-0921 | WW-X-0962 を SAME_REFERENT_CONFIRMED にする（発明の種類） |
| WW-R-0922 | WW-X-0947 を SAME_EVENT_RETOLD にする |
| WW-R-0923 | WW-X-1008 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-1201 | WW-OE-1003（巻は多くの〈私〉の日記の選集か） に第四巻の資料を足す |
| WW-R-1202 | WW-X-0977（魔力のための自己の犠牲） に第四巻の資料を足す |
| WW-R-1203 | WW-OE-0988（灰色の髪の昔の魔女の連鎖） に第四巻の資料を足す |
| WW-R-1204 | WW-OE-1000（サヤが語り手を追うか） に第四巻の資料を足す |
| WW-R-1205 | 受理済みの性向の縁（同行を断る、金で態度が変わる） に第四巻の資料を足す |
| WW-R-1206 | WW-X-1201 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-1207 | WW-X-1203 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-1208 | WW-X-1207 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-1209 | WW-X-1210 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-1210 | WW-X-1214 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-1211 | WW-X-1216 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-1212 | WW-X-1219 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-1213 | WW-X-1220 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-1214 | WW-X-1223 を SAME_REFERENT_CONFIRMED（名の段）にする |
| WW-R-1215 | WW-X-1215 を SAME_REFERENT_CONFIRMED（旅路の段）にする |
| WW-R-1216 | WW-X-1217 を SAME_REFERENT_CONFIRMED（旅路の段）にする |
| WW-R-1217 | WW-X-1224 を SAME_REFERENT_CONFIRMED（旅路の段）にする |
| WW-R-1218 | WW-X-1202 を SAME_REFERENT_CONFIRMED（旅路の段）にする |
| WW-R-1501 | WW-X-0993（星屑と夜闇の名の交差） に第五巻の資料を足す |
| WW-R-1502 | WW-OE-0306（サヤの妹はなぜ先に帰ったか） に第五巻の資料を足す |
| WW-R-1503 | WW-OE-0988 と WW-OE-0466（師匠、ニケ、母の同一） に第五巻の資料を足す |
| WW-R-1504 | WW-OE-0491（母のもとに帰るのはいつか） に第五巻の資料を足す |
| WW-R-1505 | WW-OE-1003（巻は多くの〈私〉の日記の選集か） に第五巻の資料を足す |
| WW-R-1506 | WW-OE-1262（アムネシアの新しい故郷と約束の手紙） に第五巻の資料を足す |
| WW-R-1507 | WW-X-1501 を SAME_REFERENT_CONFIRMED にする（名） |
| WW-R-1508 | WW-X-1506 を SAME_REFERENT_CONFIRMED にする（名） |
| WW-R-1509 | WW-X-1509 を SAME_REFERENT_CONFIRMED にする（名、魔女名） |
| WW-R-1510 | WW-X-1538 を SAME_REFERENT_CONFIRMED にする（名、魔女名） |
| WW-R-1511 | WW-X-1550 を SAME_REFERENT_CONFIRMED にする（名） |
| WW-R-1512 | WW-X-1510 を SAME_REFERENT_CONFIRMED にする（旅路（二つの章の間だけ）） |
| WW-R-1513 | WW-X-1539 を SAME_REFERENT_CONFIRMED にする（旅路（二つの章の間だけ）） |
| WW-R-1514 | WW-X-1505 を SAME_REFERENT_CONFIRMED にする（人） |
| WW-R-1515 | WW-X-1514 を SAME_REFERENT_CONFIRMED にする（名、魔女名） |
| WW-R-1516 | WW-X-1522 を SAME_REFERENT_CONFIRMED にする（名と旅路） |
| WW-R-1517 | WW-X-1523 を SAME_REFERENT_CONFIRMED にする（名と旅路） |
| WW-R-1518 | WW-X-1524 を SAME_REFERENT_CONFIRMED にする（物） |
| WW-R-1519 | WW-X-1525 を SAME_REFERENT_CONFIRMED にする（名と旅路） |
| WW-R-1520 | WW-X-1553 を SAME_REFERENT_CONFIRMED にする（名と旅路） |
| WW-R-1521 | WW-X-1554 を SAME_REFERENT_CONFIRMED にする（人） |
| WW-R-1522 | WW-X-1555 を SAME_REFERENT_CONFIRMED にする（名と旅路） |
| WW-R-1523 | WW-X-1556 を SAME_REFERENT_CONFIRMED にする（名と旅路） |
| WW-R-1524 | WW-X-1511 を SAME_REFERENT_CONFIRMED にする（人（二通目だけ）） |
| WW-R-1525 | WW-X-1515 を SAME_REFERENT_CONFIRMED にする（名と旅路） |
| WW-R-9001 | WW-C-0390 を v2 に改める |
| WW-R-9002 | WW-C-0391 を v2 に改める |
| WW-R-9003 | WW-C-0649 を v2 に改める |
| WW-R-9004 | WW-C-0393 を v2 に改める |
| WW-R-9005 | WW-C-0404 を v2 に改める |
| WW-R-9006 | WW-C-0639 を v2 に改める |
| WW-R-9007 | WW-C-0642 を v2 に改める |
| WW-R-9008 | WW-C-0643 を v2 に改める |
| WW-R-9009 | WW-C-0644 を v2 に改める |
| WW-R-9010 | WW-C-0646 を v2 に改める |
| WW-R-9011 | WW-C-0653 を v2 に改める |
| WW-R-9012 | WW-C-0915 を v2 に改める |
| WW-R-9013 | WW-C-1506 を v2 に改める |
| WW-R-9014 | WW-C-1530 を v2 に改める |
| WW-R-9015 | WW-C-1538 を v2 に改める |
| WW-R-9016 | 後の巻の材料を足す主張（0387、0397、0398、0405、0647、0406、0641、0918、0921） |
| WW-R-9017 | 欄だけを直す主張（0394、0638、0919、1202、1221、1222、1227、1528、0916、1223） |
| WW-R-9018 | 第四巻の六つの主張の対抗の欄（文を立てるのは五つ） |
| WW-R-9019 | WW-X-0308 の強さを下げる |
| WW-R-9020 | WW-X-0303、0601、0746 の強さを下げる |
| WW-R-9021 | 八つの縁の支えから名乗りの型を外す |
| WW-R-9022 | WW-X-1212 の再検討 |
| WW-R-9023 | 師、受け手、作者、母の縁の反例の欄〔外部知識の混入の疑い〕 |
| WW-R-9024 | 第五巻の旅路の段の五つの縁 |
| WW-R-9025 | WW-X-1514 と WW-SUB-003 の根拠から着任の時を外す |
| WW-R-9026 | WW-X-1541 と 0999 に、髪の話による絞り込みを足す |
| WW-R-9027 | 第一、二巻の八つの縁の欄 |
| WW-R-9028 | WW-X-0727 の確度の欄 |
| WW-R-9029 | WW-X-0992 に第五巻の材料を足す |
| WW-R-9030 | 第三巻の六つの比較の縁の欄 |
| WW-R-9031 | 時の行の欄 |
| WW-R-9032 | WW-F-0609 の結果を開く |
| WW-R-9033 | WW-F-0610 の結果を改める〔外部知識の混入の疑い〕 |
| WW-R-9034 | WW-F-0905 の結果に、除いた組を足す〔外部知識の混入の疑い〕 |
| WW-R-9035 | WW-OE-1522 の正誤 |
| WW-R-9036 | WW-OE-0306 に語り手の二つの答えを足す |
| WW-R-9037 | 第一、二巻の旅路の段の確認の意味 |
| WW-R-9038 | 機械の修理 |
| WW-R-9039 | 第二巻の精読 236 行の正誤 |
| WW-R-9040 | V01 第十二章の手紙：書いた人の数と、句の作り手 |
| WW-R-9041 | 記憶が戻ったミラロゼへの問いの数 |
| WW-R-9042 | WW-C-0374.v1 の〈台詞の形は変わらない〉 |
| WW-R-9043 | V01 精読 146 行の〈若い〉 |
| WW-R-9044 | WW-X-0907：ミラロゼは国を出ると言い切らない |
| WW-R-9045 | WW-SUB-040 の〈ほかの単位では使っていない〉 |
| WW-R-9046 | WW-PS-0354 の、戦う理由の数 |
| WW-R-9047 | V04 の三つの行の、話し手と報告の宛先 |
| WW-R-9048 | WW-PS-1202 の〈明るく〉 |
| WW-R-9049 | V04 局所単位 1445、1584 行の、姉妹の年の順 |
| WW-R-9050 | アムネシアの、人を斬らないという言葉と行い |
| WW-R-9051 | WW-T-1209 の〈第八章が先が中〉 |
| WW-R-9052 | WW-OP-1241 の〈決める〉 |
| WW-R-9053 | WW-PS-1234 の証拠と内面の欄 |
| WW-R-9054 | V04 第十章の三つの声の行 |
| WW-R-9055 | WW-REL-1252 と 1253 の境界の状態 |
| WW-R-9056 | WW-REL-1536 の〈姉妹から〉 |
| WW-R-9057 | WW-OE-1531 の証拠 |
| WW-R-9058 | アヴィリアについての三つの精読の文の、所在と番号 |
| WW-R-9059 | 同行を申し出たのはエリーゼで、断ったのはイレイナである |
| WW-R-9060 | WW-T-0609 の反対の証拠の欄 |
| WW-R-9061 | エリーゼについての、そのほかの行と文 |
| WW-R-9062 | WW-C-0404 を v3 に改める〔外部知識の混入の疑い〕 |
| WW-R-9063 | 第五巻第四章の師匠の四つの縁の強さを、一緒に定め直す〔外部知識の混入の疑い〕 |
| WW-R-9064 | 308、238、204 の状態の行を足す |
| WW-R-9065 | 第九章の台詞の話し手と、父の同意 |
| WW-R-9066 | アベルの単位の時と、偽の恋人への応じ方 |
| WW-R-9067 | アベルの手紙が明かすもの（WW-X-0333） |
| WW-R-9068 | ショコラとロザミア：嫉妬の原因と、口調と、怯え |
| WW-R-9069 | エイヘミアの評の持ち主と、国王の側の行い |
| WW-R-9070 | ネコ神さまの場面の所在と、経路から落ちた行 |
| WW-R-9071 | サビーネの招きと、受けた叱りと、王女であった時 |
| WW-R-9072 | ほうきの噓の所在、礼と詫び、物に戻ること |
| WW-R-9073 | WW-C-0911 を v2 に改める |
| WW-R-9074 | エステルの住む所、処刑の命、帰った後の記憶、ほか |
| WW-R-9075 | 少女セレナの計画、説明、エステルへの見方、番号の札 |
| WW-R-9076 | サヤ：教え子の時と、第五巻の振る舞い |
| WW-R-9077 | フラン：捕まった時の行いと、経歴の表 |
| WW-R-9078 | ユーリィの章：日付、コーヒー、涙、手紙、向き |
| WW-R-9079 | ボスの手紙の話し方と、見届けられないという言葉 |
| WW-R-9080 | ヴィオラの章：接近と拒み、王の頼み、口調、手話の通訳 |
| WW-R-9081 | WW-C-1209 と WW-C-1210 を v2 に改める |
| WW-R-9082 | シーラ：内面の声、月のブローチ、修行と妹、〈あんた〉、伏せ字の暴露 |
| WW-R-9083 | 師匠の名付けの場面と、挿絵 |
| WW-R-9084 | WW-C-1524 を v2 に改める |
| WW-R-9085 | アネモネ：第一章の夜の材料、〈かも〉の用例、関係の向き、言い直しの札 |
| WW-R-9086 | クチナシ：礼の言葉、文通、知った時、関係の状態 |
| WW-R-9087 | WW-C-1502 を v2 に改め、強さを中に下げる |
| WW-R-9088 | プルメリア：誤配を知らないこと、結末の場所、父への言葉、恋の札 |
| WW-R-9089 | ミナ：第一巻の同じ名の人と、箱を守る行い |
| WW-R-9090 | 十六人の数え方（WW-X-9002 と三つの条件） |
| WW-R-9091 | WW-C-9003 を v2 に改める：決まりが外れるのは一度 |
| WW-R-9092 | フランの師が母であること（WW-C-0921 の条件） |
| WW-R-9093 | 別の旅の魔女の足場：四つの縁の対抗の欄 |
| WW-R-1801 | WW-C-9002 を v2 に改める：偽りの報告は二度、信じられる範囲は狭まる |
| WW-R-1803 | WW-X-1807 を SAME_REFERENT_CONFIRMED にする（名の段） |
| WW-R-1804 | WW-X-1809 を SAME_REFERENT_CONFIRMED にする（名の段） |
| WW-R-1805 | WW-X-1814 を SAME_REFERENT_CONFIRMED にする（名の段） |
| WW-R-2101 | WW-X-2107 set to SAME_REFERENT_CONFIRMED (chapter 3, name tier) |
| WW-R-2102 | WW-X-2111 set to SAME_REFERENT_CONFIRMED (サヤ of chapter 4, name tier) |
| WW-R-2103 | WW-X-2109 set to SAME_REFERENT_CONFIRMED (the Witch of Ash of chapter 4, name tier) |
| WW-R-2105 | Material on the statue's face added to WW-X-1559 |
| WW-R-2106 | WW-C-9002 revised to v3: the report of a belief held at the time is separated from a false report |
| WW-R-2107 | WW-C-1824 revised to v2: scope extended to V07 |
| WW-R-2108 | WW-C-1825 revised to v2: scope extended to V07, and one form added |
| WW-R-2109 | WW-X-1818 set to SAME_REFERENT_CONFIRMED (V06 chapter 8, name tier) |
| WW-R-2110 | WW-X-2103 set to SAME_REFERENT_CONFIRMED (the narrators of chapters 1 and 6) |
| WW-R-2111 | WW-X-2104 set to SAME_EVENT_RETOLD (the meeting in the shop) |
| WW-R-2112 | WW-X-2119 set to SAME_REFERENT_CONFIRMED (the academy of ラトリタ) |
| WW-R-2113 | WW-X-2120 set to SAME_REFERENT_CONFIRMED (エリザベス of the bakery, and the shop) |
| WW-R-2114 | WW-X-2121 set to SAME_REFERENT_CONFIRMED (the teacher of the serial, name tier) |
| WW-R-2115 | WW-X-2123 set to SAME_REFERENT_CONFIRMED (the travelling witch of seven years earlier and the narrator of V06 chapter 8, journey tier) |
| WW-R-2116 | WW-X-2124 set to SAME_REFERENT_CONFIRMED (ナターシャ of the two chapters) |
| WW-R-2117 | WW-X-2125 set to SAME_REFERENT_CONFIRMED (ヴィヴィアン) |
| WW-R-2118 | WW-X-2127 set to SAME_EVENT_RETOLD (the rescue of the eight-year-old アルテ) |
| WW-R-2119 | WW-X-2128 set to SAME_EVENT_RETOLD (the attack of seven years earlier) |
| WW-R-2120 | WW-X-2129 set to SAME_EVENT_RETOLD (the watch that fell) |
| WW-R-2121 | State of WW-OE-1841 set to PARTLY_ADDRESSED |
| WW-R-2401 | WW-X-2117 and WW-X-2101 raised to high |
| WW-R-2402 | Material on フラン's master added to six rows, and WW-X-1517 raised to high |
| WW-R-2403 | WW-C-9002 revised to v4: tested on V08, two kinds added, one rule of counting for all named narrators |
| WW-R-2404 | WW-C-1824 revised to v3: scope extended to V08; the printed condition met once, a sharper one set from V09 |
| WW-R-2405 | WW-C-1825 revised to v3: scope extended to V08 |
| WW-R-2406 | State of WW-OE-0696 set to CLOSED_BY_LATER_DISCLOSURE at the name tier |
| WW-R-2407 | WW-X-2404 set to SAME_REFERENT_CONFIRMED (the narrator of chapter 2, name tier) |
| WW-R-2408 | WW-X-2413 set to SAME_REFERENT_CONFIRMED (サヤ (Saya) of chapter 4) |
| WW-R-2409 | WW-X-2414 set to SAME_REFERENT_CONFIRMED (シーラ (Shīra) of chapter 4) |
| WW-R-2410 | WW-X-2415 set to SAME_REFERENT_CONFIRMED (アムネシア (Amuneshia) of chapter 4) |
| WW-R-2411 | WW-X-2416 set to SAME_REFERENT_CONFIRMED (ユーリィ (Yūri) of chapter 4) |
| WW-R-2412 | WW-X-2417 set to SAME_REFERENT_CONFIRMED (シャロン (Sharon) of chapter 4) |
| WW-R-2413 | WW-X-2420 set to SAME_REFERENT_CONFIRMED (サヤ's witch and アムネシア's helper) |
| WW-R-2414 | WW-X-2421 set to SAME_REFERENT_CONFIRMED (サヤ's witch and WW-SUB-001) |
| WW-R-2415 | WW-X-2422 set to SAME_REFERENT_CONFIRMED (the narrator of chapter 5, name tier) |
| WW-R-2416 | WW-X-2423 set to SAME_REFERENT_CONFIRMED (the narrators of chapters 2 and 5, journey tier) |
| WW-R-2417 | WW-X-2424 set to SAME_REFERENT_CONFIRMED (アヴィリア (Aviria) of chapter 5) |
| WW-R-2418 | WW-X-2425 set to SAME_EVENT_RETOLD (the deed in the newspaper) |
| WW-R-2419 | WW-X-2428 set to SAME_REFERENT_CONFIRMED (the two in the newspaper picture) |
| WW-R-2420 | WW-X-2431 set to SAME_REFERENT_CONFIRMED (the comet of chapters 1 and 6, as an object) |
| WW-R-2421 | WW-X-2432 set to SAME_REFERENT_CONFIRMED (the comet of chapters 1, 6 and 7, as an object) |
| WW-R-2422 | WW-X-2433 set to SAME_REFERENT_CONFIRMED (フラン (Furan) of chapter 7) |
| WW-R-2423 | WW-X-2434 set to SAME_REFERENT_CONFIRMED (the narrator of the white sections of chapter 7, name tier) |
| WW-R-2424 | WW-X-2438 set to SAME_REFERENT_CONFIRMED (the travelling witch and the master of V05) |
| WW-R-2425 | WW-X-2441 set to SAME_REFERENT_CONFIRMED (the younger fellow disciple and シーラ (Shīra)) |
| WW-R-2426 | State of WW-OE-0489 set to CLOSED_BY_LATER_DISCLOSURE at the name tier |
| WW-R-2701 | State of WW-OE-0655 set to CLOSED_BY_LATER_DISCLOSURE at the name tier |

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
| WW-EH-013 | 2026-12-23 | Moved the revisions to [part 2](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER_PART_02.md) (WW-GR-0004 (4)) | 196 blocks with their introductory paragraphs and the list of errors in frozen texts, compared byte for byte; an index stands in their place; no wording changed |
| WW-EH-014 | 2026-12-23 | Recorded the claims, forecasts and revisions of WW-MAIN-V08 (WW-TX-0008) | WW-C-2401, 2407, 2418 and 2419 in full (v1), and WW-C-9002.v4, 1824.v3 and 1825.v3, the earlier versions kept with a pointer; 15 index lines for the annex claims; WW-F-2401 to 2411 frozen; V08 results added to the Result cells of 43 forecasts (12 closed); WW-R-2401 to 2426 in part 2 with index lines; dated additions to WW-C-1826.v1, 9001.v1, 9004.v1, 9005.v1, 2101.v1 and 2118.v1 |
| WW-EH-016 | 2026-12-23 | After the review of pull request 1071: added a note on the wording of WW-F-2109 and WW-F-2113, and brought WW-R-2701 forward from WW-TX-0009 | The outcomes set out for the two forecasts, and the same reading named for WW-F-2103, 2110, 2111, 2114 and 2115; frozen words, results and confidence unchanged; index line of WW-R-2701 added, its block in [part 2](EVIDENCE_ARGUMENT_AND_REVISION_REGISTER_PART_02.md). The number WW-EH-015 belongs to WW-TX-0009 |
