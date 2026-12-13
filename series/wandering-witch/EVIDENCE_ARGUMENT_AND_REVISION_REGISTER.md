---
title: "Wandering Witch — Evidence, Argument and Revision Register"
artifact_id: WW_ARGUMENT_REGISTER
artifact_type: evidence_argument_revision_register
version: "1.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: WW-INITIAL
authority_scope: "Cumulative claims resting on more than one unit, the index of annex claims, and frozen forecasts; the full arguments live in the readings"
source_boundary: "WW-MAIN-V01 (WW-WV-0001) only; main volumes 02–25 and the 2014 Upper and Lower editions unadmitted"
created: 2026-11-07
last_updated: 2026-12-13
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

### WW-C-0394.v1

- **Proposition:** 語り手は、出来事を偽って聞き手に伝えることはないと見えるが、知っていることや決めたことを後に回すことは、五つの章でする。第一、四、八、十二章では、開いた後に疑問が閉じる。第十章だけが、開いても閉じない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、WW-U-0301、0304、0308、0310、0312。
- **Corpus and knowledge boundary:** V01 の本文。第四、十章は同定の条件付き。
- **Warrant class:** OBSERVATION（位置）、INFERENCE（働き）。
- **Confidence and reason:** 高（五つの例）。中から高（偽りがないという否定）。
- **Support:** WW-X-0336。〔V01 s009.b0403–0405〕〔V01 s009.b0461〕〔V01 s014.b0293〕〔V01 s014.b0376〕〔V01 s018.b0153–0154〕〔V01 s024.b0136〕〔V01 s024.b0172–0176〕〔V01 s026.b0297〕〔V01 s026.b0301〕。
- **Counterevidence:** 第八章は、伏せたのか忘れていたのかが、笑いの中で曖昧である。
- **Strongest rival:** 謎を作るための普通の手順で、語り手の性質とは関係がない。
- **Discriminator:** 伏せた理由を語り手が説明する言葉。どの章にもない。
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
- **Counterevidence:** 第十四章では、泊まりの誘いは断るが、もう一日の招きは受ける。第六章でも、食事の誘いは受ける。
- **Strongest rival:** 旅人を主人公にする形の上の必要で、留まれば話が終わる。
- **Discriminator:** 留まる章が後の巻に現れること。
- **Selection rule:** その場を去ることを止める言葉だけを、誘いに数えた。仕事の依頼と食事の誘いは別にした。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.5。F 1。

### WW-C-0398.v1

- **Proposition:** 師が弟子にした瓶の稽古を、弟子はサヤに、ほぼ同じ形で使う。説明の言葉、失敗の繰り返し、教える側の態度が対応し、生徒たちへの授業では、弟子が師の教え方を意識して真似る。しかしサヤとの場面では、由来を言わない。
- **Scope class and boundary:** CROSS_UNIT、WW-U-0301、0309、0314。
- **Corpus and knowledge boundary:** V01 の本文。
- **Warrant class:** OBSERVATION（形の一致と、第十四章の本人の言葉）、INFERENCE（第一章が師の形を引き継ぐこと）。
- **Confidence and reason:** 中。形の一致は強いが、第一章に由来の言葉がない。
- **Support:** WW-X-0319。〔V01 s009.b0343–0358〕〔V01 s019.b0287–0307〕〔V01 s031.b0125〕〔V01 s031.b0158–0160〕。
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
- **Discriminator:** 動機を大きく、または温かく言いすぎる例の数。この巻では、ほとんど見つからない。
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

### WW-C-0405.v1

- **Proposition:** 多くの章は、最後の帰結の手前で止まり、去った土地のその後は語られない。止まることに重さを持たせるのは、止まった所に読み手の注意を向ける言葉を置く第六章と第十章で、第三、五、七章では、話の軽い切り上げとして働く。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）。
- **Corpus and knowledge boundary:** V01 の本文。第十章は同定の条件付き。
- **Warrant class:** OBSERVATION（章の終わり）、INFERENCE（重さの違い）。
- **Confidence and reason:** 高（分布）。中から高（重さ）。
- **Support:** 〔V01 s016.b0302–0308〕〔V01 s024.b0035〕〔V01 s024.b0168〕〔V01 s017.b0221–0224〕〔V01 s013.b0078〕〔V01 s015.b0165〕。反対側に〔V01 s011.b0027〕〔V01 s018.b0277〕〔V01 s029.b0388〕。
- **Counterevidence:** 第四章、第九章、第十二章の城の話では、主な疑問が章の中で閉じる。
- **Strongest rival:** 短編の普通の終わり方である。
- **Discriminator:** 去った土地の消息が、後の巻で語られること。
- **Selection rule:** 章の中心の出来事の結果が、語り手に知られたかどうかで分けた。
- **Route:** [V01 精読](readings/WW_MAIN_V01_READING.md) E 4.9。

### WW-C-0406.v1

- **Proposition:** 口絵と挿絵は、本文の順より先に、語り手の名、師の姿、別れの花びらを読者に渡す。画像は、本文にない表情を足し、二箇所で本文と食い違う。したがって、筋の事実の根拠にはしない。
- **Scope class and boundary:** CROSS_UNIT（巻の全体）、s000〜s035 の画像。
- **Corpus and knowledge boundary:** V01 の画像と本文。
- **Warrant class:** OBSERVATION（画像と配置）、INFERENCE（読む順への働き）。
- **Confidence and reason:** 高（食い違い）。中から高（働き）。
- **Support:** 〔V01 画像 images/00002.jpeg、配置 s002.b0001〕〔V01 画像 images/00003.jpeg、配置 s003.b0001〕〔V01 画像 images/00004.jpeg、配置 s004.b0001〕〔V01 画像 images/00016.jpeg、配置 s020.b0001〕〔V01 画像 images/00022.jpeg、配置 s028.b0001〕〔V01 s031.b0302–0318〕〔V01 s019.b0026〕〔V01 s027.b0116–0120〕〔V01 s027.b0140–0142〕。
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
- **Support:** WW-E-0576。〔V01 s029.b0395〕〔V01 s031.b0002–0018〕〔V01 s027.b0010〕〔V01 s027.b0036〕〔V01 s027.b0120–0133〕。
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
| WW-C-0374.v1 | WW-U-0312 | 二人のミラロゼの断絶と連続 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0375.v1 | WW-U-0312 | 王の残虐と、王女の報復の並べ方 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0376.v1 | WW-U-0313 | 娘の願いと、母の用意 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0377.v1 | WW-U-0313 | この章で変わるもの（読者の知識） | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0379.v1 | WW-U-0313 | 三つ目の約束の扱われ方の違い | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0381.v1 | WW-U-0313 | 説明のつかない母の細部 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0382.v1 | WW-U-0314 | 通り過ぎる人と、別れたくない相手 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0383.v1 | WW-U-0314 | 旅の理由の言われ方 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0384.v1 | WW-U-0314 | 師の伏せ方と、かつての弟子 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0385.v1 | WW-U-0314 | 後から見せる順序 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |
| WW-C-0386.v1 | WW-U-0314 | この国の配慮の置き方 | [V01 別冊](registers/WW_MAIN_V01_REGISTER_ANNEX.md) K |

## Forecasts (WW-F)

Copied unchanged from section J 5 of [V01 精読](readings/WW_MAIN_V01_READING.md). They were frozen before any later volume was opened, and they are not genuinely held out (method section 11): the principal and the specialists declared that they may have met outside information about the work. A later transaction records an outcome in its own history and in the `Result` cell; it never changes the question, the rival or the confidence.

| ID | Question or prediction | Rival | Boundary known to the author | Frozen at | Exposure note | Result |
|---|---|---|---|---|---|---|
| WW-F-0301 | 後の巻も、一つの章に一つの土地の短い話を主とし、同じ語り手の一人称で語られる（確信の程度は高）。 | 長い一続きの筋に移る。語り手が替わる章が現れる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0302 | 重い結末の話と、笑いの話が、引き続き混ぜて置かれる（高）。判定は、章の結末が閉じているか、調子がどう変わるかを、章ごとに記して行う。 | どちらか一方に傾く。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0303 | 自分を三人称で描く名乗りの型は、散らばって続き、章ごとに違う働きを与えられる（中から高）。 | 第一章と巻末で枠を作ったので、それを区切りとして消える。または、巻の初めと終わりだけに移る。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0304 | 章の並びは、引き続き出来事の順とは限らず、旅立ちの前か修行の頃に戻る章がまた現れる（中）。 | 以後は時間の順に進む。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0305 | 〈旅の途中〉のような続きものが、別の人物で、また置かれる（中から低）。 | この形は第一巻で閉じている。または、同じ三人が戻る。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0306 | サヤが場面に現れ、イレイナと会う（中から高）。渡した帽子〔V01 s009.b0499–0504〕が、その時に言及される（中から低）。 | 約束〔V01 s011.b0030–0033〕は開いたまま保たれる。または、約束によらない偶然の再会になる。第十四章の師との再会が、その前例である。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | 未判定 |
| WW-F-0307 | フランが再び現れるか、その過去が語られる（中）。師は、次に会う時も、訪ねて来る側になる（低）。 | 師弟の線は第十四章で閉じ、以後は名が出るだけになる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | 未判定 |
| WW-F-0308 | 母の過去か、ニケの本の作者の本名が言われる（中）。言われるなら、二つは結びつく（中）。 | 手がかりだけが増え、言われない。または、作者は別の人である。反証になるのは、ニケが母とは別の人として場面に現れることである。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | 未判定 |
| WW-F-0309 | 師の会いたい人〔V01 s021.b0012〕は、イレイナの母だった（低から中）。 | この巻に出ていない人である。または、明かされない。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | 未判定 |
| WW-F-0310 | 第十一章の、昔の旅の魔女〔V01 s025.b0257–0262〕は、母またはニケと結ばれる（低から中）。 | 瓜二つの他人のまま、二度と触れられない。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。〔外部知識の混入の疑い〕 | 未判定 |
| WW-F-0311 | 帰郷は、近い巻では描かれない（中から高）。根拠は、まだ先になりそうだという本人の言葉〔V01 s029.b0391–0392〕と、巻末の向き〔V01 s031.b0337–0339〕である。 | 早い時期に、一時の帰郷が描かれる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0312 | 第一巻の、順の決まらない章（第二、四、六、十、十一、十二章）は、後の巻でも位置が決まらない（中）。 | 後の巻が、どれかの土地か人に触れ、年数の付いた点に結びつける。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0313 | 旅立ちから第一章までの約二年のことが、回想の章として語られる（低から中）。 | 空いたままにされる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0314 | 一章だけの土地の人々（ニノ、アベル、ミナ、ミラロゼ、二つに分かれた国の人々）は、再び現れない（中）。J 4 のとおり、再登場や名を低く見積もる予想は、この巻の前半で三度外れ、後半では外れなかった。 | その中の誰か、または噂が、後の章に現れる。旅に出ることを口にしたミラロゼ〔V01 s026.b0410〕が、最も余地を残している。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0315 | 手を貸すかどうかの分かれ方は、引き続き一つの方針に収まらない（高）。自分の危険を引き受けて動く章が、また現れる（中）。 | 第十二章は一度きりで、以後は、関わらない側に寄っていく。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0316 | 母との三つの約束〔V01 s027.b0084–0098〕が、言葉として引かれるか、試される（中から低）。 | 約束は第十三章の中だけのもので、以後は語られない。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0317 | 別れが辛いから留まらない、という第十四章の考え〔V01 s031.b0055–0057〕〔V01 s031.b0291–0299〕が、後の章の別れでも言葉になる（中）。 | 師が相手だった時に限られ、ほかの別れでは言われない。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0318 | 魔法の統括協会〔V01 s011.b0015〕が、名だけでなく、人か出来事として現れる（中）。病や死に対する魔法の限界が、はっきり述べられる（低から中）。 | 一度だけの名のまま残る。第十章の沈黙が、限界の唯一の示唆のまま残る。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0319 | いつ、誰に向けて語っているのかは、明かされない（中）。 | 本か、手紙か、人に聞かせる話であることが示される。ニケの本と巻の形の近さ〔V01 s027.b0009〕が、その余地を残す。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |
| WW-F-0320 | 自分の偽りや、人の容貌への評価を、語り手が後から大きく省みることはない（中）。 | それを問う相手か場面が置かれる。第八章の、見た目で態度を変えたという自覚〔V01 s018.b0100〕が、その芽になる。 | WW-MAIN-V01 の終わり（s035） | WW-TX-0001、2026-12-13 | 後の巻を開く前に凍結した。本当に未接触の予想ではない（方法書第十一節）。 | 未判定 |

| History ID | Date | Operation | Result |
|---|---|---|---|
| WW-EH-001 | 2026-11-07 | Initialized evidence, argument, revision, dispute and forecast schemas | No invented literary thesis, source excerpt or prediction |
| WW-EH-002 | 2026-12-11 | Added the routing amendment for the volume register annex | Physical home of unit-local rows changed; schemas' fields unchanged; still no claim, evidence or forecast row |
| WW-EH-003 | 2026-12-13 | Recorded the claims and forecasts of WW-MAIN-V01 (WW-TX-0001) | WW-C-0389.v1 to 0408.v1 in full; five annex claims that draw on more than one unit repeated in full; 83 index lines for the other annex claims; WW-F-0301 to 0320 frozen; no revision and no dispute row, because no earlier claim existed; schemas and earlier text unchanged |
