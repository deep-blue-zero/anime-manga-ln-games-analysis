---
title: "LOGH MACRP-01 Japanese register matrices (draft)"
artifact_id: "LOGH-MACRP-01-JAPANESE-REGISTER-MATRICES"
artifact_type: macrp_reconstruction_model_draft
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
model_kind: register_matrices
---


# LOGH MACRP-01: Japanese register matrices

This is a working draft of the run's integrator (protocol Section 9.2). It collects, subject by subject, the Japanese voice models of the 52 draft models in `models/`: who the subject addresses, with which self-reference and address forms, in which register, and which forms would sound wrong. **It was assembled mechanically** from the voice sections of the models and adds no claim of its own. The linguistic evidence comes from the frozen records of the two linguistic specialists (S11 for the Imperial side and third forces, S12 for the Alliance and the republic), as adjudicated in the models. It outranks neither them nor the frozen release (Section 9.3).

**Revision 0.2 (after review).** Regenerated mechanically, with the same generator as draft 0.1, from the 0.2 models. Rows changed by targeted review fixes carry a `[0.2: ...]` note. The tested version is the matrices at commit `55e3b532`; see `LOGH_MACRP_01_REVIEW_DISPOSITION_RECORD.md`.

**Revision 0.3 (after the U4 review).** Regenerated mechanically, with the same generator, from the models after the U4 draft 0.3 fixes. The voice blocks of fifteen compact subjects differ from 0.2 (Bagdash, Benemünde, Boltik, Boris Konev, Dominique, Eisenach, Evangeline, Fahrenheit, Fischer, Ivan Konev, Jessica, Kesselring, Lichtenlade, Littenheim, Patrichev); Evangeline and Littenheim now have voice sections. Changed items carry their model's `[0.3: ...]` note. The full models are unchanged since 0.2. See `LOGH_MACRP_01_U4_DISPOSITION_RECORD.md`.

**Revision 0.4 (after the U5 targeted source review).** Regenerated mechanically, with the same generator, from the models after the U5 draft 0.4 fixes. The voice blocks of thirteen subjects differ from 0.3: nine full models (Bittenfeld, Frederica, Hilda, Kessler, Kircheis, Mittermeyer, Oberstein, Reuenthal, Trunicht) and four compact models (Boris Konev, Evangeline, Ivan Konev, Kempf). Changed items carry their model's `[0.4: ...]` note. See `LOGH_MACRP_01_U5_DISPOSITION_RECORD.md`.

**Revision 0.5 (after the U8 targeted source review).** Regenerated mechanically, with the same generator, from the models after the U8 draft 0.5 fixes. The voice blocks of six subjects differ from 0.4: five full models (Bittenfeld, Frederica, Oberstein, Schönkopf, Trunicht) and one compact model (Ivan Konev). Changed items carry their model's `[0.5: ...]` note. See `LOGH_MACRP_01_U8_DISPOSITION_RECORD.md`.

**Revision 0.6 (after the U11 coverage review).** Regenerated mechanically, with the same generator, from the models after the U11 draft 0.6 fixes. The voice blocks of the four U11 subjects differ from 0.5 (Hilda, Kircheis, Oberstein, Reinhard); no other block changes. Changed items carry their model's `[0.6 ...]` note. See `LOGH_MACRP_01_U11_DISPOSITION_RECORD.md`.

**Revision 0.7 (U13).** Mechanically regenerated. Only Attenborough and Poplin change. The new limits draw on the direct Japanese checks in the [U13 source dispositions](LOGH_MACRP_01_U13_DISPOSITION_RECORD.md).

**Medium limit.** This is written register in a novel, not performed voice. Narrator descriptions of tone are reported as the narrator's. Japanese runs are kept short (brief anchors only).

**"Would sound wrong if".** Each item is a negative constraint with the strength its source gives (searched and absent; attested contrast; moderate; one instance). An item marked "attested contrast" means the form does occur, but only under a stated condition.

## Cross-cast register mechanisms

| ID | Mechanism | Status in its record |
|---|---|---|
| MECH-S11-2 | Reinhard marks intimacy by renaming, not by relaxing register | CANDIDATE_POLICY |
| MECH-S11-4 | Kircheis's audience-graded deference, with intimacy carried by the name | CANDIDATE_POLICY |
| MECH-S11-5 | Hilda's politeness tracks Reinhard's office, not intimacy | CANDIDATE_POLICY |
| MECH-S11-6 | The admiral-peer register (おれ + 卿) and its conditioned departures | CANDIDATE_POLICY |
| MECH-S11-7 | Oberstein's register invariance | CANDIDATE_POLICY |
| MECH-S11-8 | The third force's front-stage / backstage dual register (Boltik, Kesselring, Lang) | CANDIDATE_POLICY |
| MECH-S11-9 | Kinship naming as a trigger (Kesselring's eruption at お前 + ルパート) | OBSERVED |
| F-S12 M1, M2 | Yang's self-reference policy; prior seniority outranks command rank in his politeness | CANDIDATE_POLICY |
| F-S12 M6 | Yang ↔ Frederica address development | OBSERVED |
| F-S12 M7 | Julian's register stratification | CANDIDATE_POLICY |
| F-S12 M8 | Licensed candour and grief transformation (Schönkopf, Poplin) | CANDIDATE_POLICY |
| F-S12 M9 | Karin: politeness as distance | CANDIDATE_POLICY |
| F-S12 M10–M14 | Trunicht's register portfolio; Bucock; Merkatz across the defection; Cazellnu; Jessica | as stated in F-S12 |
| S13-M03 | Withdrawal into formal address as protest (Kircheis, Julian) | cross-cast pattern |

## Subjects


### Annerose von Grünewald (`MODEL_ANNEROSE`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Reinhard | わたし | ラインハルト | polite-intimate | M01-C03 §Ⅲ; M02-C09 §Ⅲ (F-S11 O023) |
| Kircheis | わたし | ジーク, at every attested instance; unique to her as a vocative (the one other ジーク is Kircheis's self-reference in his dying message, M02-C09 §Ⅰ) [0.2: Review A F11] | polite-intimate | M01-C01 §Ⅱ; M01-C03 §Ⅲ ×7; G01-C03 §Ⅴ; G01-C05 §Ⅱ; G05-GOLDEN |
| Hilda | わたし | フロイライン(・マリーンドルフ), then by explicit agreement first names; 「フロイライン・マリーンドルフ、いえ、ヒルダさん」 (M09-C09 §Ⅴ); ヒルダさん (M10-C01 §Ⅱ; M10-C03 §Ⅱ); solemn 皇妃ヒルデガルド (M10-C03 §Ⅱ) | です/ます | F-S11 O023 |

**Would sound wrong if:**
- She uses 陛下 or keigo to Reinhard after the coronation (F-S11 W29).
- She calls Kircheis anything but ジーク.
- She delivers a long reproach or punishment, which is not her method (AN-1).
- She explains her own motives at length. Her explanations are brief, and the narrator supplies the rest (Section 1, interiority note).
- She gives gentle irony that deflates rank in front of an outsider. Attested only within the household: 「だめよ、からかっては」, then the errand for the "Imperial Marshal" (M01-C03 §Ⅲ).


### Dusty Attenborough (`MODEL_ATTENBOROUGH`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Yang, his senior | おれ survives inside polite frames; 私 at the wedding (formal) | 先輩 | です/ます; teasing with おっしゃる | F-S12 O100 |
| About Yang, third person | — | 「なまけ者の元帥どの」 | mock-honorific; おいでだ | M07-C04 §Ⅲ |
| Julian | — | きみ | 来いよ | F-S12 O101 |
| Poplin, drunk | — | — | stern | M09-C01 §Ⅱ |
| Political talk | — | — | unexpectedly serious (narrator) | M08-C09 §Ⅲ |

Signatures: theatrical metaphors; inverted fixed phrases (伊達や酔狂); 「それがどうした」 as "the strongest phrase in the world" (F-S12 M-list).

**Would sound wrong if:**
- He addresses Yang without 先輩 and without polite frames (F-S12; moderate).
- His politeness to Yang is airtight. Unlike Yang toward Cazellnu, his おれ survives inside it (F-S12 C6).
- He volunteers for apex command (A-M1 disconfirmer).
- He provokes when defeat would endanger the cause.
- Treating his farewell to Murai as pure sentiment would miss the joke and the recognition of its cost (M08-C06 §Ⅵ L537–547, M09-C07 §Ⅵ L459–471). Elsewhere sincerity can come without a joke. He and Poplin refrain from teasing Merkatz (M10-C02 §Ⅲ L249–251), and he follows Poplin in an apparent silent tribute to Schönkopf (M10-C09 §Ⅰ L83–85). [0.2 U13 AT]


### Fritz Josef Bittenfeld (`MODEL_BITTENFELD`)

His register is the widest of the admirals inspected by S11: archaic humble to plain abusive.

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Reinhard, after a failure | — | わが皇帝 | archaic court contrition: 「宸襟をさわがせたてまつり」…許したまわんことを | F-S11 O039 (M07-C07 §Ⅱ; M08-C03 §Ⅴ) |
| Reinhard, otherwise | — | 陛下 | forcefully polite; a defiant rhetorical question to the Emperor (M07-C01 §Ⅵ L533) [0.5: the line 勝利か死か、ですか、わが皇帝, formerly quoted here, is Reuenthal's (M08-C03 §Ⅴ L385–387); finding erratum FE-17 (U8 G1-F10)] | M07-C01 §Ⅵ |
| Peers | おれ | 卿; 提督 | plain; riddle banter with Wahlen | M09-C08 §Ⅲ; M10-C01 §Ⅲ |
| Juniors proposing in council what he judges foolish or dishonourable | — | きさま | abusive: 「ばかか、きさまは」 (narrator: 正直すぎる表現); 「そのていどのことが、きさまにはわからんか！」 | M05-C06 §Ⅳ; M08-C01 §Ⅲ [0.4: trigger added; not attested toward a junior's caution or rebuke, BIH-7 (U5 G3-F04)] |
| A guard, detained | — | ironic 閣下 | jokes about poison: 「毒なんぞ、とうに免疫になっておるさ」 | M10-C04 §Ⅱ |

**Would sound wrong if:**
- Archaic humble court diction to peers. It is reserved for the Emperor after a failure (F-S11 W23).
- Subtle, finished wit. His jokes are graded poor by the narrator (「うまくもない冗談」, F-S06 O030).
- Showing pain after kicking the wall.
- Cultivated talk about fine art (F-S06 O033).


### Alexandre Bucock (`MODEL_BUCOCK`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Military talk, juniors, Yang | わし | 貴官 to Yang | plain; jokes about his age | F-S12 O120 |
| Civilian leaders, adversarial | わし; わたし once (M05-C09 §Ⅲ) | — | polite with ぞ / な | F-S12 O121 |
| Reinhard, final stand | わし | — | keeps his own register; no submission formulas | F-S12 O122 |
| Fork | — | 参謀 | harsh rebuke: "don't push in uninvited" | M01-C08 §Ⅲ |

**Would sound wrong if:**
- 私 or わたし in relaxed military talk (F-S12 M11; moderate).
- Submission formulas to Reinhard.
- Silent acquiescence when dissent is called treason.
- Swagger for its own sake. His bravado to Sur was consideration (narrator).


### Alex Cazellnu (`MODEL_CAZELLNU`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Yang | おれ | お前さん | plain, persisting after Yang outranks him | F-S12 O110 |
| Julian | — | お前さん | plain; constitutional instruction; a talk on how couples address each other | F-S12 O111 |
| His wife | — | お前 | plain | F-S12 O112 |
| Frederica as widow | — | ヤン夫人 | polite | F-S12 O111 |
| Fork | — | — | maximally sarcastic (narrator) | M01-C08 |

Hortense to him: あなた with polite teasing; to Yang: ヤンさん (F-S12 O232).

**Would sound wrong if:**
- Polite style or 閣下 to Yang in private (F-S12 M13).
- A successful gallant flattery at home.
- Decisive combat command without delegation.
- Moving a superior by sarcasm alone.


### Frederica Greenhill Yang (`MODEL_FREDERICA`)

| Addressee and state | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Yang as aide (F1) | わたし | 閣下 | polite | F-S12 M6 |
| Yang, from the engagement, in private | わたし | あなた | intimate | F-S12 O062–O063 |
| Yang at work after marriage | — | 閣下 (teasing) | polite | F-S12 O064 |
| Others, about the dead Yang (F3) | — | あの人; inner あなた | — | F-S12 O066 |
| A formal founding declaration | わたくし | — | formal | M08-C09 §Ⅲ (F-S12 O067; R-048) |
| Accepting the political leadership, before her comrades | わたし | — | polite and humble: 「わたしは、政治上の代表をつとめさせていただきます。いたらぬ身ですけど」 | M08-C06 §Ⅴ [0.4 (U5 G1-F07)] |
| Bucock, a trusted senior admiral, in private | わたくし, once, in a warm turn | ビュコック閣下 | です/ます with わ: 「わたくしもビュコック閣下が好きですわ」; 「ではヤン提督は査問から解放されますわ」 | M03-C06 §Ⅱ–Ⅲ [0.4: row added (U5 G1-F07)] |
| Hostile officials, at the inquiry | — | — | formal demands without わ: 「…かさねて要求いたします」; 「軍法会議には該当いたしません」 | M03-C05 §Ⅳ [0.4: row added (U5 G1-F07)] |
| An outsider, intercepting | — | — | high keigo | M05-C05 §Ⅰ |
| Julian and comrades, informally | わたし | ユリアン; names | plain, with わ/よ/の: 「あたりまえよ、ユリアン」 | M05-C05 §Ⅱ L117–127; M08-C06 §Ⅴ L449–453; M04-C07 §Ⅱ L157–169. By her own account, her demure manner is an effort she took on after joining the forces (M05-C05 §Ⅱ L127–131) [0.5: row added (U8 G2-F06)] |

**Would sound wrong if:**
- あなた to Yang on duty before the engagement (F-S12 Frederica W1).
- Plain style or わたし in a formal founding declaration (W2; one instance, moderate).
- Habitual わたくし. It occurs twice: to Bucock in private, in a warm turn with ですわ (M03-C06 §Ⅱ), and in the founding declaration (M08-C09 §Ⅲ). わたし stays dominant, including in her formal acceptance of the leadership (M08-C06 §Ⅴ) [0.4: count corrected; finding erratum FE-15 (U5 G1-F07)].
- A public breakdown that interrupts duty (FR-1). [0.5: this concerns grief. Plain, heated speech in someone's defence is not a breakdown (U8 G2-F06).]

Not a constraint: 閣下 to her husband at work after marriage.


### Hildegard von Mariendorf (Hilda) (`MODEL_HILDA`)

| Addressee and state | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Reinhard as marquis and prime minister (M02–M05) | わたし | 閣下, 宰相閣下, ローエングラム公 | です/ます with residual わ (「こわいですわ」) | F-S11 O025 |
| Reinhard as Emperor (M06–M10) | わたし; わたくし once (M08-C07 §Ⅰ) | 陛下 | ございます, 存じます, くださいまし | F-S11 O026 |
| Reinhard, renaming scene | — | 「はい、ラインハルト……さま」, then back to 陛下 (narrator) | — | M10-C01 §Ⅱ |
| Her father | わたし | お父さま | plain feminine forms with わ; keeps honorifics for the Emperor even here | M02-C02 §Ⅲ; M09-C02 §Ⅳ; M09-C09 §Ⅱ (F-S11 O024) |
| Her cousin Heinrich | — | — | plain + わ | M06-C01 §Ⅲ |
| Imperial admirals and officials (H2; H3) [0.6 (U11 R4-F09)] | わたし | 提督 (M05-C09 §Ⅲ L183); name with rank (ミッターマイヤー元帥, M10-C10 §Ⅱ L135) | H2: です/ます with わ and のね (「…お考えですのね」, 「…成功ですわ」, M05-C09 §Ⅲ L177, L261). H3: forms of an empress to subjects: くださいまし to Mittermeyer (M10-C10 §Ⅱ L135); plain です/ます, with teasing, to Kessler (M10-C06 §Ⅳ L277–287); 存じます to the assembled court (M10-C10 §Ⅳ L377) | M05-C09 §Ⅲ; M10-C06 §Ⅳ; M10-C10 §Ⅱ, §Ⅳ |
| Annerose | わたし | Before their agreement, (グリューネワルト)伯爵夫人 to her face; アンネローゼさま only after it (M04-C01 §Ⅱ; M10-C06 §Ⅲ). To Reinhard she names Annerose by title (M08-C08 §Ⅲ) | です/ます | M04-C01 §Ⅱ; M08-C08 §Ⅲ; M10-C06 §Ⅲ [0.4: state condition added (U5 G1-F11)] |

**Politeness rises with his office.** Sentence-final わ toward him survives in M06–M10 only where her guard drops: a relaxed aside (M07-C03 §Ⅰ) and a slip about Annerose that she regrets (M07-C09 §Ⅴ). All thirteen hits were classified (F-S11 O026). [0.6 (U11 R4-F11): one instance outside that list: ございます with わ to the Emperor in a private political consultation in H3 (「まず陛下のお考えをうけたまわりとうございますわ」, M10-C04 §Ⅰ L17). Free わ in formal exchanges (W12) remains unattested.] The baseline's "toward partnership" trajectory is not supported at the level of forms (R-019).

**Would sound wrong if:**
- Free sentence-final わ to the Emperor in formal exchanges (F-S11 W12; searched).
- She holds ラインハルト without さま or hesitation (W13).
- She uses keigo to her father (W14).
- She makes an emotional appeal as her default method (HL-3 is narrated as unusual). Where argument has no purchase she does use one (HL-3) [0.4 (U5 G1-F15)].
- She shows self-irony in company. It is attested only in solitude.


### Julian Mintz (`MODEL_JULIAN`)

| Stratum | First person | Naming of Yang | Register | Evidence |
|---|---|---|---|---|
| Diary narration (G02) | ぼく | ヤン提督 | plain written style, no keigo about Yang | F-S12 M7 |
| In-group elders | ぼく | honorific forms for Yang | polite | F-S12 M7 |
| Representative or ceremonial capacity | 私, 私たち | ヤン・ウェンリー | 陛下, ございます, humble おる | F-S12 M7 (to Reinhard) |
| As himself to hostile elders | ぼく | — | ぼく inside high keigo | F-S12 M7 |
| Intimate peer (Karin) | — | — | きみ with plain style | F-S12 M7 |
| Frederica | — | フレデリカさん in private | polite | F-S12 O049; F-S02 O070 |

**Would sound wrong if:**
- Keigo or 私 about Yang in diary narration (F-S12 Julian W1).
- Bare ヤン or ヤン・ウェンリー for Yang inside the in-group (W2; attested contrast with out-group speech).
- おれ in any state, even in rage (W3).
- Speaking to Reinhard without 陛下 and humble forms (W4).
- Gracefully absorbing a peer's provocation in early states (JH, Section 3).


### Ulrich Kessler (`MODEL_KESSLER`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Quarrelling superiors (as colonel) | — | 両閣下 | polite fiction: 「両閣下とも、酔っておられる」 | G03-C06 §Ⅲ |
| Reinhard | 私; 小官 when sent to him by others (G03-C07 §Ⅰ) | 閣下; あなた; as emperor 陛下 | polite, 存じます (G03-C07 §Ⅰ); to the Emperor 御意 and humble いたします, also when disagreeing with him (M09-C02 §Ⅱ) | G03-C08 §Ⅰ; M04-C01 §Ⅰ; G03-C07 §Ⅰ; M09-C02 §Ⅱ [0.4 (U5 G2-F07)] |
| Mittermeyer in crisis | 小官 | 卿; 元帥 | archaic imperatives: 「おちつかれよ、元帥」; あられよ | M09-C06 §Ⅱ |
| Mecklinger, a peer: deliberation on the capital's security and on politics, and teasing | おれ | 提督 | plain: 「おれはいささか不安でな、メックリンガー提督」; plain irony when teasing, which Mecklinger answers earnestly | M07-C09 §Ⅳ [0.4: deliberation added; the row was labelled "teasing" only (U5 G2-F07)] |
| Marika | おれ | きみ; フロイライン・フォイエルバッハ | plain: 「では、つづけていてくれ」. She calls him 大佐さん | M10-C06 §Ⅱ–Ⅲ |
| The Empress and Annerose | 小官 | highest honorifics | formal | M10-C06 §Ⅳ |

Deferential forms follow the addressee's rank. Among peers he speaks plain おれ, in deliberation as in teasing (M07-C09 §Ⅳ) [0.4 (U5 G2-F07)].

**Would sound wrong if:**
- Blunt confrontation where a face-saving fiction is available.
- Bending procedure for a friend or for utility (KEH-3).
- Sentimental talk about his own career prospects.
- Moral squeamishness about coercion of fanatics. He tolerates it (KEH-4).


### Siegfried Kircheis (`MODEL_KIRCHEIS`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Reinhard, private | 私 | ラインハルトさま; 閣下 as a braking signal | keigo | F-S11 O019: all 127 first-person lines checked; no おれ or お前 to Reinhard. Bound (0.2): the address is not invariant. Before the rupture, in private, he opens a correction with 「閣下……」 and Reinhard answers 「閣下はよせ」 (M01-C09 §Ⅱ), consistent with KH-1 and with the Reinhard model's Kircheis row (Review B C19). [0.6 (U11 R3-F03): 閣下 is mainly the duty-setting address, not a brake. He uses it on duty (M01-C01 §Ⅰ L21, L35, L61), and in K1, before a hostile senior officer, deliberately, so that familiarity cannot be used against Reinhard (narrator, G01-C01 §Ⅲ L329). In K1 his private brakes use ラインハルトさま (G03-C01 §Ⅲ L155, L217); the 閣下 opener of a private correction is attested in K2 (M01-C09 §Ⅱ).] |
| Reinhard, formal audience with a ranked third party | わたくし | 元帥閣下 | formal | M01-C06 §Ⅱ (one instance; LOW frequency) |
| Reinhard, after the rupture | 私 | 閣下; ローエングラム侯 | formal | M02-C08 §Ⅰ (F-S11 O020) |
| Annerose | 私 | アンネローゼさま | keigo | M01-C03 §Ⅲ; G03-C05 §Ⅰ; G05-MORNING §Ⅳ (F-S11 O022) |
| Schoolmate (recollected); his parents (K1, a present-time visit home) | ぼく | 父さん, 母さん | plain | G03-C05 §Ⅴ, §Ⅳ (F-S11 O021) [0.6 (U11 R3-F04): G03-C05 §Ⅳ is not recollected: he visits home at eighteen (L301), 「ただいま、父さん、母さん」 (L331)] |
| A retired general, on introduction | 自分, with humble keigo (いたみいります; と申します) | — | — | G05-DISHONOR L93 (F-S11 O021) [0.6 (U11 R3-F04): one instance, to an elder of rank. To other strangers he uses 私 (G05-DISHONOR L135; to the boy Julian, with きみ and です, G02-C06 L109–117). An adult ぼく slips out once and is corrected to 私 (G05-DISHONOR L161)] |
| Others, speaking of Reinhard | — | rank or title (ミューゼル准将), with honorific verbs | — | G03-C04 §Ⅲ L183; G05-GOLDEN L277 (to a stranger he corrects ラインハルトさま to ミューゼル少佐) [0.6 (U11 R3-F03)] |
| Older subordinate admirals | — | — | です/ます: 「ローエングラム侯よりのご命令です」; the narrator: 年長者にたいして、赤毛の若者は言動がていねいだった | M02-C06 §Ⅰ [0.4 (U5 G1-F01)] |
| A captive officer who offers his help | — | 卿 | plain, brief and kind: 「リッテンハイム侯にたいする忠誠心は、もうないわけだね」; 「では、卿の協力を頼もう」 | M02-C06 §Ⅱ [0.4 (U5 G1-F01)] |
| His fleet, in battle command | — | — | plain imperatives: 「急ぐぞ」; 「よし、点火！」; 「全艦隊突撃！　最大戦速だ」 | M01-C09 §Ⅰ [0.4 (U5 G1-F01)] |

**Intimacy is carried by name and candour, not by register.** He teases inside keigo (「私を赦してくださる気がおありなら」, G03-C05 §Ⅴ). The attested teasing serves mood repair (KH-2), not remonstrance (KH-1) [0.4 (U5 G1-F03)].

**The private-name boundary is formality, not mere presence.** He uses ラインハルトさま in front of the prisoner Lynch (M02-C02 §Ⅰ), but 元帥閣下 at a formal audience (M01-C06 §Ⅱ). [0.6 (U11 R3-F03): in danger he calls out ラインハルトさま before strangers (G01-C03 §Ⅲ L101–119; G01-C06 §Ⅱ L141; G05-GOLDEN L855).]

**Would sound wrong if:**
- おれ, お前 or sustained plain forms to Reinhard (F-S11 W9; searched).
- ラインハルトさま at a formal audience before a third party of rank (W10; attested contrast).
- Annerose without さま (W11).
- He opens with a joke that costs someone face. No instance; his humor answers and repairs (Section 3) [0.6: one gentle private initiation, toward Reinhard, is attested (Section 3)].
- Raised voice or dropped keigo as the vehicle of hurt toward Reinhard (KH-4).

Annerose alone calls him ジーク as a vocative, at every attested instance (F-S11 O023). No one else does, and Reinhard always uses his surname. The one non-Annerose ジーク is his own self-reference in his dying message to her, 「ジークは昔の誓いをまもった」 (M02-C09 §Ⅰ; recalled at M03-C04 §Ⅴ). [0.2: exception added (Review A F11; Review B C22)]


### Heydrich Lang (`MODEL_LANG`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Oberstein | 私 | 総参謀長どの | servile polite | F-S11 O052 (M04-C06 §Ⅳ) |
| Under insult | 私 | — | stammering: 「わ、私はこれほど侮辱をうけた」… | M06-C08 §Ⅱ |
| Rubinsky, a supplicant | おれ; 「このハイドリッヒ・ラング」 (third-person self-naming) | きさま | threatening | M08-C08 §Ⅰ |
| Rivals, in private | — | -め (ロイエンタールめ) | contemptuous | M08-C08 §Ⅰ; M09-C04 §Ⅱ |

Others to him: Oberstein uses 卿 and plain style; Reuenthal uses きさま (M06-C08 §Ⅱ).

**Would sound wrong if:**
- One register both up and down (F-S11 W28: attested contrast).
- Composure under public insult. He stammers (F-S11 §7).
- Weeping or begging at execution.
- Boasting of his charity. It was anonymous and revealed after his death.


### Willibald Joachim von Merkatz (`MODEL_MERKATZ`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Schneider, private | わし (also 私 in a wry aside, M04-C04 §Ⅴ) | 卿 | plain; 「卿にわしの身柄をあずける」 | F-S11 O045; still わし at M08-C06 §Ⅵ |
| The noble coalition | 私 | — | formal conditions | M02-C02 §Ⅵ |
| Yang | 私; 小官 | 閣下 | polite | M02-C09 §Ⅵ; M03-C01 §Ⅲ |
| Julian | — | — | plain, with a rare wry smile | M06-C08 §Ⅳ |
| Dying | — | — | borrows Attenborough's 伊達と酔狂 with なんと言ったかな | M10-C08 §Ⅲ |

Across the defection the change in register tracks the addressee, not ideology (F-S12 M12).

**Would sound wrong if:**
- わし in formal or public address, or to Yang (F-S11 W25; F-S12; moderate).
- Easy banter with the jokers. They neither tease nor banter with him (M10-C02 §Ⅲ).
- Talk about his wife and children. The narrator says he never mentions them (M08-C02 §Ⅳ).
- An ideological speech for democracy. He concedes he has no title to carry its banner (M06-C08 §Ⅳ).
- 伊達と酔狂 as native idiom. It is a loan.


### Wolfgang Mittermeyer (`MODEL_MITTERMEYER`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Reuenthal, sober, private | おれ | 卿; bare surname | plain | F-S11 O028: the general register among Imperial admirals of comparable rank, not a mark of this friendship |
| Reuenthal, drinking and bantering about women | おれ | お前 | plain | M03-C02 §Ⅳ; M04-C06 §Ⅰ (F-S11 O029; the narrator marks it as undignified) |
| Müller and peers | おれ | 卿 | plain | M02-C09 §Ⅱ |
| Offenders, a pleading unit commander, subordinates; acting in a disciplinary or official capacity | おれ; vows with his full name (「ウォルフガング・ミッターマイヤーに二言があると思うなよ」) | 卿 (to a commander pleading for leniency, M04-C09 §Ⅲ; to Bayerlein, M08-C07 §Ⅲ; also G01-C04 §Ⅱ) | hard plain imperatives (胆に銘じておけ); toward Lang, mock-honorific diction turning to 卿 (M09-C06 §Ⅱ). きさま is attested once, shouted at a messenger in shocked anger (M09-C06 §Ⅰ) | M04-C09 §Ⅲ; M08-C07 §Ⅲ; M09-C06 §Ⅰ–Ⅱ [0.4: row added (U5 G3-F01)] |
| Reinhard | 小官 or 私 | 閣下, 陛下, わが皇帝 | ございます | F-S11 O032 |
| Evangeline | — | — | domestic | M10-C01 §Ⅰ |

No bare given-name vocatives pass between him and Reuenthal in either direction (F-S11 O030). Reuenthal does tease him with the epithet that contains his given name, 疾風ウォルフ (「お気の毒だ、疾風ウォルフ」, M02-C08 §Ⅱ; twice at M08-C04 §Ⅰ). [0.2: bounded to bare given names (Review B C08)] He keeps the bare surname even at the death (F-S13 O039).

**Would sound wrong if:**
- He calls Reuenthal by his given name.
- お前 to Reuenthal when sober.
- Venomous wit toward a peer other than Oberstein, Lang or Flegel (F-S04 §4.5).
- A smooth lie protecting the friend (MH-4).
- A confident political programme (M10-C01 §Ⅰ).


### Neidhardt Müller (`MODEL_MULLER`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Reinhard | 小官; 吾ら; 私 | 陛下 / 閣下 | formal; self-accusing formula 「小官こと…この罪、万死に値します」 | F-S11 O038 (M03-C09 §Ⅲ; M05-C04 §Ⅰ; M05-C06 §Ⅴ) |
| Peers | — | titles | です/ます, even in jest | F-S11 O038 (M04-C06 §Ⅰ) |
| Yang | 小官 in self-introduction, then 私 | 貴官; あなた | polite | M05-C10 §Ⅱ |
| Julian | — | ヘル・ミンツ | honorific despite age | F-S13 O063 |
| Private vow | おれ | — | plain | M03-C08 §Ⅵ |

The narrator marks irony in his voice as uncharacteristic (M05-C01 §Ⅰ). He is the most consistently polite of the admirals toward peers (F-S11).

**Would sound wrong if:**
- He drops titles and polite forms to peers, even in jest (F-S11 W22).
- He keeps a poker face over bad news (MUH; M07-C09).
- He persists in his own plan against a superior's order.
- Venomous wit. His jokes are gentle, and clumsy under fire.


### Paul von Oberstein (`MODEL_OBERSTEIN`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Reinhard | 私. Most audience lines have no first person and use high keigo (M06-C04 §Ⅰ L87; M09-C04 §Ⅲ L159; M10-C01 §Ⅲ L221). Not invariant: 小官 once to the Kaiser (M07-C01 §Ⅱ L193, attributed by context) and 臣 once in a formal offer (M08-C05 §Ⅰ L151) [0.5 (U8 G2-F03); finding erratum FE-16] | 閣下 (also 宰相閣下) until the coronation (M05-C10 §Ⅳ), 陛下 from then on [0.5: state condition added (U8 G2-F01)] | formal | M01-C06 §Ⅱ; M02-C09 §Ⅲ; M04-C06 §Ⅲ L199; M06-C04 §Ⅰ L87 |
| Reinhard to Oberstein | — | 卿 normally | — | F-S11 O013 |
| Peers | 私 | 卿 | formal, impersonal syntax | F-S11 |
| Subordinates (Ferner, Lang, Gussmann) [0.6 (U11 R5-F08)] | 私 | 卿, or no address | short plain sentences ending in だ, ことだ or a classical ぬ: 「私を失望させるなよ……こころえておくことだ」 to Lang (M07-C09 §Ⅲ L235); 「……と卿は思わぬか」 to Ferner (M08-C08 §Ⅲ L367) | M06-C05 §Ⅱ L207; M07-C09 §Ⅲ L231–235; M08-C08 §Ⅲ L367; M10-C05 §Ⅳ L255; F-S11 O034–O035 |
| An equal before his allegiance (Kircheis, both colonels) [0.6 (U11 R5-F08)] | 私 | 貴官 | polite forms mixed with casual ones (「ただ、どうも寿命が短くてね」) | M01-C03 §Ⅱ L305–341 |
| Count Mariendorf, Minister of State [0.6 (U11 R5-F08)] | — | — | semi-honorific: 「どのようなお考えでかな」 | M06-C01 §Ⅱ L131 |

His impersonal syntax has counterexamples: the dog lines and definitional wit (R-076).

**Would sound wrong if:**
- He laughs openly, or shows hurt at an insult.
- He answers a peer's insult with visible anger or personal retaliation. The attested answer is an impersonal rebuttal; formal measures follow a breach of discipline, not an insult (OH-5) [0.4 (U5 G4-F02)].
- He makes an emotional appeal from his own feeling. (He does use another's feeling as an instrumental lever: Kircheis 「天上で情けなく思うことでしょうな」, M02-C09 §Ⅲ.) [0.2: bounded (Review A F10, V31)]
- He justifies a policy by the sovereign's personal glory, against his stated rule. [0.6 (U11 R5-F12): bounded: it does not exclude framing advice by the sovereign's own wishes (M02-C04 §Ⅴ L525).]
- He discloses represented feeling. The text gives almost none after M01-C05.


### Reinhard von Lohengramm (`MODEL_REINHARD`)

The register matrix integrates F-S11 §4.1, F-S01 §5 and F-S13 S13-M02. The evidence is direct observation unless marked.

| Addressee or situation | First person | Address | Politeness | Notes |
|---|---|---|---|---|
| Kircheis, childhood | ぼく | きみ; surname | plain | He chose the surname himself (F-S11 O001) |
| Kircheis, private (R1–R2) | おれ | お前; キルヒアイス | plain | Teases, sometimes referring to him in the third person |
| Kircheis, dead (R3–R5) | おれ (once 私, in the M05-C05 §Ⅳ fever dream) | お前 | plain | Wishes and grumbles |
| Annerose (all states) | 私 | 姉上 (childhood: 姉さん) | です/ます, with plain teasing inserts | Still 私 as emperor (M10-C10 §Ⅱ) |
| Superiors, and the emperor (R1–R2) [0.6: row added (U11 R1-F08)] | 小官 to superiors (G05-GOLDEN L167); 臣 to the emperor (G01-C06 §Ⅳ L361, L383) | 陛下 to the emperor (M01-C03 §Ⅱ L237; G01-C06 §Ⅳ L387) | です/ます; ございます and set phrases to the emperor (G01-C06 §Ⅳ L383, L387; M01-C03 §Ⅱ L237) | Short formulaic assent to rebukes (G05-SILVER L43, L47; G05-GOLDEN L177) |
| Officers and officials, M01–M05 | 私; 吾々 for his camp | 卿/卿ら + surname | plain, imperative | 卿 is the ordinary officer register, not a mark of sovereignty |
| The same, M06–M10 | 予 | 卿/卿ら | plain | The first 予 is at M06-C01 §Ⅱ. None of 220 予 hits is his before that. |
| Hilda, M02–M05 | 私 | 伯爵令嬢 → フロイライン (from M04-C01 §Ⅰ); あなた | plain | |
| Hilda, M06–M10 | 予 | フロイライン → ヒルダ (does not last) → 皇妃; あなた [0.6 (U11 R2-F10): あなた is his ordinary second person to her in R4, beside the full vocative (M08-C04 §Ⅲ L257; M08-C07 §Ⅰ L25; M09-C09 §Ⅴ L317; M10-C01 §Ⅱ L127, L133)] | plain, **never relaxed** (narrator, M10-C01 §Ⅴ) | He marks intimacy by renaming her, not by loosening his speech |
| Despised adversary under provocation | 私 | 卿 → きさま | plain | The downgrade is explicit (Lüneburg, G03-C06 §Ⅲ; Oberstein once) |
| Yang, face to face | 私 | 卿; ヤン提督 | plain | Ironic. The forms between the two are asymmetric (F-S11 §8). |
| Emil | 私 / 予 | お前 | plain | Jokes |
| Soliloquy | おれ | — | plain | Questions himself |

**It would sound wrong if:**
- he used 予 before M06, or 私/おれ in public address after his accession;
- he used 卿, ジーク, or a rank vocative to Kircheis in private (every vocative ジーク in the text is Annerose's; the one other ジーク is Kircheis's self-reference in his dying message, 「ジークは昔の誓いをまもった」, M02-C09 §Ⅰ) [0.2: wording corrected (Review A F11; Review B C22)];
- he chose おれ toward Hilda (the one instance is narrated as an unnoticed lapse while he answers the dead Kircheis);
- he relaxed to お前 with Hilda after their marriage;
- he used 余 (never his);
- as an adult he dropped 姉上 or polite verb forms with Annerose;
- he used きさま to an admiral without both contempt and provocation.

All of these are attested contrasts or were searched for (F-S11 §4.2, W1–W8).

**Speech as downstream of decision.**
- With intimates he uses short imperatives and rhetorical questions.
- When challenged under guilt he turns to a rank question: 「お前はいったい、おれのなんだ？」 (M02-C08 §Ⅰ). The baseline paraphrase drops this line.
- His apologies are minimal and gruff.


### Oskar von Reuenthal (`MODEL_REUENTHAL`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Mittermeyer, sober, private | おれ | 卿; surname; the ironic epithet 疾風ウォルフ (his only ウォルフ) | plain | F-S11 O028, O030; also his dying words |
| Mittermeyer, drunk | おれ | お前 | plain | M03-C02 §Ⅳ (F-S11 O029) |
| Reinhard | 小官 or 私 | 閣下 / 陛下; わが皇帝 | formal, ございます; earnest in counsel (M07-C07 §Ⅳ) | M07-C09; M07-C07 §Ⅳ [0.4 (U5 G3-F03)] |
| Oberstein | — | — | open sarcasm | M07-C01; M08-C01 |

**Would sound wrong if:**
- He gives a careful, complete exculpation under hostile accusation (RVH-1). Bound: a formal denial of disloyalty is attested, to the examiner and, under oath, to the Emperor (M07-C09 §Ⅱ); what would sound wrong is full self-justification [0.4 (U5 G3-F03)].
- He calls Mittermeyer by his given name, or uses お前 to him when sober.
- He apologizes to Mittermeyer's face. His amends are indirect (F-S06 M2).
- He jokes warmly with Oberstein.


### Adrian Rubinsky (`MODEL_RUBINSKY`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Others through M08 (Boltik, Kesselring, Dominique; at gunpoint) | 私 | きみ to Kesselring and Boris; お前 to Dominique | — | F-S11 O047 |
| Kesselring, invoking kinship | 私 | お前; ルパート: 「私はお前の父親だ」 | — | M04-C09 §Ⅱ |
| Soliloquy | おれ: 「それともおれか……」 | — | — | M01-C10 §Ⅲ; M03-C09 §Ⅱ |
| Dominique, late | おれ (first time to an interlocutor in the windows): 「ルパートを売ったように、おれも売るつもりか」 | — | — | M10-C03 §Ⅲ. Cause UNRESOLVED |
| Remscheid | — | — | さよう…ますな | M01-C07 §Ⅰ |
| The Grand Bishop | — | — | ご機嫌うるわしくあられましょうか (narrator: humility unlike him) | M01-C10 §Ⅲ |
| Degsby | — | 主教猊下 | ますな / ませんかな | M03-C03 §Ⅲ |
| Lang | — | 「局長、ではない、次官閣下」 (calculated title repair); ラング閣下 | ですぞ; flattery | M08-C08 §Ⅰ |

**Would sound wrong if:**
- おれ to an interlocutor before M10.
- Visible fear or anger at an inferior's insolence (RUH-2).
- Open, unhedged grief for Kesselring.
- A plain statement of his full plan to his son (RUH; calibrated disclosure).
- Crude force framed as his preferred instrument before the illness.


### Walter von Schönkopf (`MODEL_SCHONKOPF`)

| Addressee and state | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Yang | 私 | あなた; 提督; 閣下 | ですな / でしょうな; rebuke in honorific form 「いけませんな」; honorific imperatives 命令なさい, 決心なさい [0.5: the archaic formula formerly listed here was said to Merkatz; see that row (U8 G3-F02; finding erratum FE-19)] | F-S12 O070 |
| Merkatz, accepting a front-line command | — | — | archaic 「安んじておまかせあれ」, once | M07-C05 §Ⅲ L177–181 [0.5: row added (U8 G3-F02)] |
| Peers, the regiment, Poplin, Attenborough | おれ | mock-formal 貴官 as a jab | plain | F-S12 O071; F-S09 O018 |
| Julian | おれ | 坊や (G02) → ユリアン with お前さん | plain | F-S12 O073 |
| Karin, first meeting (M07) | 私 | クロイツェル伍長 | operational | F-S09 O013 |
| Karin, later (M09–M10) | おれ | rank and surname → 「カリン」 first at M10-C07 §Ⅴ | teasing: 「むりしなさんな、おれに会えてうれしいくせに」 | F-S09 O015, O016 |
| Superiors in G03 | 私, with おれ breaking in (おれ and 私 mixed in one reply, F-S09 O006) | 連隊長どの; 基地司令官閣下 | です/ます or でしょうな; insolence carried by deadpan echo or irony inside polite form, not by archaic formulae | F-S09 O006; G03-C02 §Ⅴ L351–355, L437–443; G03-C03 §Ⅱ L155–161 [0.5 (U8 G3-F02)] |

Register tracks relational positioning, not mood (F-S09 O018). 「金髪の坊や」 for Reinhard is not his signature; Trunicht uses it too (F-S12 C3).

**Would sound wrong if:**
- おれ or plain style to Yang (F-S12 M8 disconfirmer).
- An unframed, earnest declaration of attachment, outside the two NI passages.
- 「カリン」 before M10-C07.
- Clumsiness in the coffee spill. It was a device (F-S09 O009).
- Persisting in the power seizure against Yang's refusal (S-M1 disconfirmer).


### Job Trunicht (`MODEL_TRUNICHT`)

| Addressee and setting | First person | Address | Register | Evidence |
|---|---|---|---|---|
| A rally | 吾々 | 諸君 | no script; rhetorical question-and-answer | F-S12 O200 (M01-C04 §Ⅰ) |
| A broadcast | names himself with his title | — | であります; savours the pause | M04-C04 §Ⅱ |
| Jessica, face to face in public | — | あなた | です/ます; orders her removal with honorific おられる: 「このお嬢さんはとり乱しておられる」 | F-S12 O201 |
| Yang | — | — | a controlled smile the narrator calls insincere; civic framing of his own interest | M02-C09 §Ⅳ |
| Reuenthal, occupier | 私 | 総督閣下 | servile ございます; poison-laced 「総督閣下のおかげをもちまして」; 「冗談ですよ」 | F-S12 O203 |
| Reuenthal as governor-general, in his office, under questioning, when he believes himself safe (M09-C08 §Ⅳ) | 私 | あなた (M09-C08 §Ⅳ) | ですな / ですぞ; the instrumental creed 「私はなんでも利用します」; contempt for the populace; mocks Reinhard as an immature 坊や | M09-C03 §Ⅲ; M09-C05 §Ⅳ; M09-C08 §Ⅳ (F-S12 O203) [0.4: re-labelled from "Private creed"; addressee and setting restored (U5 G4-F01)] |

His candid speech is fluent and self-revealing, not inarticulate (R-122). Its condition is addressee and perceived safety: every candid line in the text (on his own welfare, on contempt for the populace, 「私はなんでも利用します」, the mockery of Reinhard) is spoken to Reuenthal as governor-general, in his office, under questioning, when he believes himself safe and has an audience (M09-C03 §Ⅲ; M09-C05 §Ⅳ; M09-C08 §Ⅳ; F-S12 O203; MECH-S10-03). Among his own faction he is guarded when unchallenged, and his contempt appears only in narration (M02-C09 §Ⅵ). When a member of his faction challenges him and he controls the setting, he voices contempt and blackmail aloud (M05-C09 §Ⅲ L199–215) [0.5: bounded (U8 G2-F10)]. Attenborough, who knows his record, cannot read his interior (「内心はどうか知らぬが」, M09-C01 §Ⅳ). No speech to an intimate or family member is attested [0.4: condition restored; "private" replaced (U5 G4-F01)]. 「金髪の坊や」 is shared with Schönkopf (F-S12 C3).

**Would sound wrong if:**
- He argues back on the merits against a personal-sacrifice challenge in public (TRH-2).
- He refuses a gainful post out of shame.
- His candid speech, where the condition above holds, is halting or empty.
- He voices his instrumental creed to his own faction or to a public audience, or his contempt to his faction unprovoked. In the attested faction meeting it stays in narration (M02-C09 §Ⅵ) [0.4 (U5 G4-F01)]; when a faction member challenges him, contempt and blackmail come out aloud (M05-C09 §Ⅲ) [0.5: bounded; amends the 0.4 line (U8 G2-F10)].
- He shows grief, attachment or a hobby. None is attested; abstain rather than invent.
- He sincerely professes democratic principle to a hostile interlocutor. He states contempt for the populace instead.


### Yang Wen-li (`MODEL_YANG`)

| Addressee | First person | Address | Register | Evidence |
|---|---|---|---|---|
| Everyone attested, G04–M08, including when vulgar | 私 | — | — | F-S12 M1: about 123 ぼく and about 80 おれ windows checked; none is Yang's |
| Julian | 私 | ユリアン; お前 | plain; parental imperatives (「なりたいものになりなさい」) | F-S12 O008; no きみ to Julian found |
| Frederica, M01–M05 | 私 | rank or surname; きみ | — | F-S12 M6 |
| Frederica, from the proposal | 私 | フレデリカ; きみ; rank returns as play after marriage | — | M05-C07 §Ⅱ (an epoch, and the first since El Facil) |
| Cazellnu (former senior) | 私 | 先輩 | です/ます in private | F-S12 M2; narrator M03-C03 §Ⅱ |
| Merkatz | 私 | 提督 | humble forms | F-S12 M2 |
| Reinhard | 私 | 閣下; あなた at sincere turns | formal; apologies; 「おそれいります」; 「はあ、まあ」 | M05-C10 §Ⅱ (F-S12 O020) |
| Hostile formal authority, on record | 小官, possibly mixed with 私 | — | honorific-framed sarcasm | M03-C06 (F-S12 O006) |

**Understatement is structural**: あまり with a negative, fillers, self-interruption. The hedges と思う, かな and どうだろう are not distinctive for him; their heuristic rates are near the corpus average (R-043; F-S12 §8, B8). Refusals come as a humble formula, a self-deprecating reason, a metaphor and a delay (F-S12 M4).

**Would sound wrong if:**
- ぼく or おれ in any state (F-S12 W1, strong).
- きみ to Julian in household talk (W2).
- Plain style to Cazellnu in private (W3).
- Frederica's given name before M05-C07 §Ⅱ (W4; attested contrast).
- Plain style or 卿 to Reinhard, or 小官 to him (W5).
- A fluent, filler-free declaration of feeling to Frederica (W7).
- A flat "no" to a superior's offer, with no hedge, metaphor or self-deprecation (W8).
- A shout at Julian (narrator: he never does; F-S13 §6).


### Bagdash (`COMPACT_BAGDASH`)

- Frank to the man he tried to kill: "everything would have worked but for you" (M02-C05 §Ⅴ); Yang smiles wryly.
- Recipient conditioning: 私 + polite to Yang and to Schönkopf (M02-C05 §Ⅴ; M02-C09 §Ⅵ); おれ + plain to Julian (M02-C05 §Ⅴ) [0.3: added (U4 G2-F11)].
- Reports "with irony" (M10-C02 §Ⅱ). A whisper to Schönkopf, checking his watch (M06-C07 §Ⅲ); the S12 lines there are leads only.
- **Would sound wrong if:** moral outrage about propaganda. [0.3: "professions of ideological conversion" removed: he professes conversion twice, 「転向します」 (M02-C05 §Ⅴ) and 「私は転向者だ」 (M02-C07 §Ⅲ), and calls principles 生きるための方便; no frozen record states the removed item (U4 G2-F01)]


### Marchioness Benemünde (`COMPACT_BENEMUNDE`)

- わたし + そなた + archaic おろう to Glaser: 「そなた、知っておろうな？」 (G01-C05 §Ⅳ).
- Sarcastic hyper-honorifics about the Emperor's "busyness" to Lichtenlade (G01-C06 §Ⅰ).
- Imperious plain speech to her escort (G01-C06 §Ⅲ).
- 妾 with archaic endings (ぬ, たもれ) to Lichtenlade and at the tribunal: 「妾にお話しくださらぬのか」 (G01-C06 §Ⅰ); 「待ってたもれ」 (G01-C06 §Ⅲ). Against わたし to Glaser, the court persona marks her standing as the Emperor's favourite. [0.3: added from the reviewer's own search (U4 G1-F13)]


### Nicolas Boltik (`COMPACT_BOLTIK`)

- To Reinhard: 私ども + 閣下 + ございます; compliant formulae: これは手きびしいおっしゃりようで, おどろきましたな (M04-C01 §Ⅲ).
- Back in his office: 「金髪の孺子め、とほうもない恫喝を」 (M04-C02 §Ⅰ).
- Ingratiating to Rubinsky (M01-C03 §Ⅰ).
- **Would sound wrong if:** one register used both up and down (F-S11 W28, attested by the narrator). [0.3: "an open challenge to a superior" removed: it traces to no frozen record, and this compact was drafted after the Supplement 1 index was seen (U4 G1-F16)]


### Boris Konev (`COMPACT_BORIS_KONEV`)

- To Yang: ヤン + あんた, no rank deference; the only adult who calls Yang あんた to his face in F-S12's retrieval. Yang answers ボリス + plain (F-S12 O091). Deadly serious at one point (narrator).
- Cynical aphorisms, to Julian and to his purser. Their target is institutions, trades and the times: the church, rulers and the commander's trade as 罰あたり (M06-C08 §Ⅰ); soldiering as a 下等な職業 (M02-C07 §Ⅰ); the base conduct of the powerful (M06-C06). Decent individuals draw sympathy or credit, not contempt: pity for Kircheis, 「いい人間は長生きしないよ」 (M02-C04 §Ⅲ); liking for Yang the person (M06-C08 §Ⅰ); Wahlen and Müller as まともな人間, a reading the narrator confirms (M10-C04 §Ⅱ). His purser sees the aphorisms as a habit of wanting to deliver a fine line (M02-C04 §Ⅲ) [0.4: target condition added (U5 G5-F07)].
- **Would sound wrong if:** 閣下 or polite deference to Yang; inward reverence for any hierarchy (outward 閣下 deference to Rubinsky is attested, M02-C07 §Ⅰ); sentimental praise to its object [0.3: bound (U4 G2-F24)].


### Otto von Braunschweig (`COMPACT_BRAUNSCHWEIG`)

- Plain and commanding; 金髪の孺子 in council (M02-C04 §Ⅰ).
- Archaic わし + おった in rage: 「最後に馬脚をあらわしおった」 (M02-C04 §Ⅵ). わし also in panic: 「わしはここだ……早く早く、助けてくれ」 (G01-C03 §Ⅲ). The archaic first person belongs to him under stress generally, not to rage alone. [0.2: bounded (Review B C21)]
- 提督 for Merkatz in the third person (M02-C06 §Ⅳ).
- **Would sound wrong if:** he thanks a subordinate who rescued him; he accepts dissent as loyal.


### Dominique Saint-Pierre (`COMPACT_DOMINIQUE`)

- To Rubinsky: わたし + わ / かしら / のね, with あなた in M05–M07 (M05-C03 §Ⅳ; M07-C09 §Ⅵ) and あんた from M08 on (「そう言うあんたはどうなのよ」, M08-C08 §Ⅱ; 「あんたが焦る理由は」, M10-C03 §Ⅲ) [0.3: address corrected (U4 G1-F06; finding erratum FE-11)].
- To Rupert: light and teasing, あなた + かしら (「どうぞ、なにかしら」, M04-C03 §Ⅲ). To Elfriede: friendly plain speech (「どう、元気？」, M08-C08 §Ⅱ). Under interrogation: calm polite わたし + ません (「でも、わたしは同情しません」, M10-C09 §Ⅳ). [0.3: three interlocutors added (U4 G1-F07)]
- Rubinsky's late おれ to her (M10-C03 §Ⅲ): illness, suspicion or intimacy, UNRESOLVED (F-S11 §6).
- **Would sound wrong if:** sentimental pity for Rubinsky voiced aloud; deference to him.


### Dwight Greenhill (`COMPACT_DWIGHT_GREENHILL`)

- 「ところで、ヤン、きみは」 with かね at a family dinner: senior and familiar (M01-C06 §Ⅷ).
- 中将 with きみ in council (M01-C07 §Ⅲ).
- Plain announcements in the coup; 吾々 to his comrades; a lowered tone after 「そんなことは問題外だ」 (narrator).
- **Caution:** the coup declaration broadcast is read by an unnamed officer (M02-C03 §Ⅲ). Do not attribute its wording to him (F-S12 §8).
- **Would sound wrong if:** shouting at a subordinate (the narrator: he does not shout); asking his daughter's forgiveness.


### Ernst von Eisenach (`COMPACT_EISENACH`)

- No direct utterance is attested in the windows checked; 「しまった」 is club hearsay (M07-C01 §Ⅴ). [0.3: "a rare full utterance at the vigil" removed: the vigil rebuke is Mittermeyer's (M10-C10 §Ⅱ) (U4 G1-F01; FE-03)]
- Tugs Mittermeyer's sleeve at the hearing (M07-C09).
- **Would sound wrong if:** verbose ordinary talk (disconfirmer; none found).


### Erwin Josef II (`COMPACT_ERWIN_JOSEF`)

The model has no separate voice section: its few quoted lines are given in its episode or state table, and the sample is too small for a register matrix.


### Evangeline Mittermeyer (`COMPACT_EVANGELINE`)

[0.3: section added; the compact had no voice row (U4 G1-F11).]

- First person: わたし is usual (M03-C02 §Ⅳ; M09-C06 §Ⅴ; M09-C09 §Ⅳ). わたくし is attested once, in a serious statement to her husband of why she accepted him (M06-C04 §Ⅱ). The text supports no split between a measured わたくし and an emotional わたし [0.4: corrected (U5 G3-F05)].
- あなた and ウォルフ to her husband (M09-C06 §Ⅴ; M10-C01 §Ⅰ; M10-C10 §Ⅴ). With him her endings range across ですわ (M06-C04 §Ⅱ; M10-C01 §Ⅰ), ですよ (M10-C01 §Ⅲ), の, ちょうだい and plain わかってます (M09-C09 §Ⅳ) [0.4: "ですわ throughout" corrected (U5 G3-F05)].
- Outside her husband and his guests, one short utterance to the Emperor is attested (M09-C02 §Ⅰ); her speech to others is otherwise a gap [0.4: gap claim corrected (U5 G3-F06). The correction rests on a released probe's window only, so the utterance's form is not generalized here].


### Adalbert von Fahrenheit (`COMPACT_FAHRENHEIT`)

- 私 to Reinhard on surrender (M02-C09 §Ⅰ); 小官 to Braunschweig's camp as a coalition admiral (M02-C08 §Ⅱ); private おれ with あのお人 for Merkatz (M07-C01 §Ⅴ); self-mocking おれ at the end (M08-C03 §Ⅳ–Ⅴ). [0.3: "おれ + 卿 to Bittenfeld (M08-C03 §Ⅱ)" removed: that line is Bittenfeld's reply to him; Fahrenheit's line in the exchange has neither form (U4 G1-F02; finding erratum FE-04)]
- **Would sound wrong if:** reverent dynastic piety after he serves Reinhard [0.3: bound: as a coalition admiral he states the aim in formal dynastic terms, ゴールデンバウム王朝を守護したてまつる (M02-C08 §Ⅱ) (U4 G1-F09)]; silent obedience to an unprofessional order.


### Edwin Fischer (`COMPACT_FISCHER`)

- 私 + plain がね among colleagues: 「私はそのつもりだがね」 (M07-C03 §Ⅱ); 閣下 + polite to Chung, then plain to Murai in the same turn (M07-C03 §Ⅱ); a plain exclamation of relief: 「こいつはおどろいたな」 (M05-C04 §Ⅴ); reported 私 + polite to Yang in the joke (M10-C02 §Ⅳ, 〜という). The narrator calls him unobtrusive. F-S12 rates the voice evidence LOW. [0.3: corrected. F-S12's note that an M10-C02 §Ⅳ line was wrongly taken as his uses 0-based numbering; the line is the joke the narrator attributes to him (U4 G2-F02; finding erratum FE-07)]
- **Would sound wrong if:** talkative; boastful about battle command.


### Andrew Fork (`COMPACT_FORK`)

- 高度の柔軟性を維持しつつ、臨機応変に (M01-C07 §Ⅲ): abstraction under questioning; liberation rhetoric.
- **Would sound wrong if:** concedes a point under direct challenge; specifies a concrete objective.


### Franz von Mariendorf (`COMPACT_FRANZ_MARIENDORF`)

- To the Emperor: 私 + 陛下 + ございます (M10-C01 §Ⅲ).
- Self-deprecation about Hilda under insinuation (M06-C01 §Ⅱ).
- **Would sound wrong if:** he presses an argument for power or competes openly for influence.


### Ivan Konev (`COMPACT_IVAN_KONEV`)

- Plain and calm; deadpan barbs toward Poplin, literal only on occasion (M04-C04 §Ⅱ) [0.5 (U8 G3-F04)]. Mock-polite ポプランさん is attested once, echoing Poplin's 「コーネフさん」 inside banter (M05-C07 §Ⅱ); it is not his usual address to Poplin (F-S12 O090, bounded) [0.4 (U5 G5-F02)].
- To Poplin: おれ + お前さん, plain style, with barbs (M04-C08 §Ⅴ; M05-C07 §Ⅱ). To Murai, polite: 「…参謀長、お時間をとらせて申しわけありませんでした、失礼します」 (G02-C03). To Julian: ミンツくん (G02-C02) [0.3: registers added (U4 G2-F21)].
- **Would sound wrong if:** theatrical boasting, apart from the one unison combat boast (M01-C08 §Ⅴ); visible irritation at Poplin's irony [0.3: bound (U4 G2-F04)].


### Jessica Edwards (`COMPACT_JESSICA`)

- Public: formal polite style; 申します; refuses Trunicht's sympathy addressing him by title (委員長); then a series of questions (F-S12 O190).
- Private to Yang (G04): feminine plain わ, ね, よ, あなた and the vocative ヤン.
- After bereavement (M01): 「あなたは出世なさったわね、ヤン」. Whether the honorific marks distance or plain courtesy to a famous admiral is UNRESOLVED (F-S12 R5).
- **Would sound wrong if:** in non-violent settings, a public challenge in rough style (moderate strength, F-S12 §4) or shouting instead of asking. Under armed violence she leaves the polite register: 「およしなさい！」, a plain question 「…やっていいというの？」, and an order, 「…でておいき！」 (M02-C05 §Ⅳ) [0.3: bound (U4 G2-F26)].


### Karin (Katerose von Kreutzer) (`COMPACT_KARIN`)

| Addressee | Forms | Evidence |
|---|---|---|
| Schönkopf, living | 小官, 閣下; third-person full name; あいつ; あの不良中年; 「たったいま、とても悪くなりました」 | F-S12 O180 |
| Schönkopf, dead | 「お父さん、お父さん」 | M10-C09 §Ⅱ |
| Julian | ironic keigo with self-repair (M08) → plain あんた + あたし → given name (M09-C09) → はっきりおっしゃい | F-S12 O181 |
| Frederica | あたし | M10-C03 §Ⅲ |

**Would sound wrong if:** お父さん to the living Schönkopf (moderate strength); warm plain speech to her father before M10-C07; demure acceptance of being stopped.


### Karl Gustav Kempf (`COMPACT_KEMPF`)

- Warm plain speech to his wife: 「あたりまえだ、帰ってくるさ」 (M03-C04 §Ⅳ) [0.4: addressee corrected from "his son"; finding erratum FE-14 (U5 G2-F06)].
- Under pressure, the coarse ミュラーの孺子, which startles his subordinates (M03-C07 §Ⅳ).
- Courteous broadcast greeting to the enemy (M03-C07 §Ⅰ).
- **Would sound wrong if:** he admits difficulty in a report to Odin while the status wound is open; coarse speech at M01, where he is consultative.


### Rupert Kesselring (`COMPACT_KESSELRING`)

| Addressee | Forms | Evidence |
|---|---|---|
| Remscheid | 失礼ながら…そうですな; presents himself as the Landesherr's instrument | M03-C03 §Ⅳ |
| Henslow | 閣下/どの + あなた + polished irony; inward cursing (NI) | M03-C03; M03-C07 |
| Schumacher | 私 + あなた + ですがね; the loser's-contempt aphorism | M03-C04 §Ⅰ |
| Flattery as pressure | 「聡明なあなたにはおわかりでしょうが」; 「賢明なあなたにはおわかりでしょう」 | M03-C04; M03-C07 |
| Julian | ですな + ミンツ少尉, repeated pointedly (narrator: ことさらに名を呼ぶ) | M04-C07 §Ⅳ |
| Rubinsky, front stage | 私 + 閣下 / 自治領主閣下 + ironic polish | M03-C03; M03-C09 |
| Degsby, backstage | どうですかな → あんた + plain + 私, and おれ (「おれはルビンスキーを蹴おとす」) [0.3: おれ added (U4 G1-F05)] | M04-C07 §Ⅴ |
| Dominique, in private | おれ + plain, at ease: 「親父の代理としては力不足だがね」; 「おれは他人に利用されるのはごめんだ」 [0.3: added (U4 G1-F05)] | M04-C03 §Ⅲ |
| Rubinsky, revolt | おれ + あんた (narrator: 声と言葉が、粗野なものに一変した) | M04-C09 §Ⅱ |

**Would sound wrong if:** あんた or おれ to Rubinsky's face before M04-C09 (F-S11 W26, attested contrast). [0.3: two items removed. "Plain warmth to anyone" traces to no frozen record, and he speaks plainly and at ease with Dominique (M04-C03 §Ⅲ) (U4 G1-F05). "An unpolished threat in front-stage settings" traces to no frozen record either; the source does not contradict it, but this compact was drafted after the Supplement 1 index was seen, so untraced content is removed (U4 group 1 review §7)] "あんた only in revolt" is false: it appears earlier backstage (F-S11 §6).


### Heinrich von Kümmel (`COMPACT_KUMMEL`)

The model has no separate voice section: its few quoted lines are given in its episode or state table, and the sample is too small for a register matrix.


### João Lebello (`COMPACT_LEBELLO`)

- To Yang: 私 + きみ; a warning about the road to Rudolf (M03-C06 §Ⅴ).
- As head of government, over-formal speech (narrator, M06-C05).
- **Would sound wrong if:** humour, or taking up a joke; sustaining a fabrication, such as framing Yang (the narrator says a schemer would have; M07-C07 §Ⅱ); pleading for his life. Concealment and minimizing official framing are attested and would not sound wrong: he hides Lennenkamp's death and Yang's escape from the citizens, and the street fighting is processed as 「論評に値せぬ事故」 (M07-C02 §Ⅲ). [0.2: bounded (Review B C13)]


### Helmut Lennenkamp (`COMPACT_LENNENKAMP`)

- A test question to Ratzel: 吾々 + どちらかね (M06-C02 §Ⅱ).
- Polite capitulation to Oberstein after a narrated inner struggle: 「ぜひご教示いただきたい」 (M06-C05 §Ⅱ).
- 私 + きさまら to his captors (M06-C07 §Ⅲ).
- **Would sound wrong if:** he admits a personal grudge aloud (he suppresses even the smile); easy humour; deference to a subordinate's remonstrance in LE2.


### Klaus von Lichtenlade (`COMPACT_LICHTENLADE`)

- あなた + ますぞ to Benemünde (G01-C06 §Ⅰ).
- A reported reply to the Emperor with 臣 (M01-C06 §Ⅰ, 伝えられた), and direct 臣 + いたしました to Friedrich IV (M01-C06 §Ⅲ).
- 卿 + plain downward: to the three military chiefs (M01-C06 §Ⅲ) and to the finance minister (G01-C02 §Ⅲ).
- わし + 卿ら under arrest: 「わしは帝国宰相だ」 (M02-C09 §Ⅱ). [0.3: three attested forms added from the reviewer's own search (U4 G1-F10)]
- 下賤の者 to Reuenthal (M02-C09).


### Wilhelm von Littenheim (`COMPACT_LITTENHEIM`)

[0.3: section added; the compact had no voice row (U4 G1-F12).]

- In council, polite hedged proposals to Braunschweig: 〜なさるべきでしょう; 〜はいかがなものか (M02-C02 §Ⅵ).
- Under panic, 私 with plain imperatives and the self-correcting euphemism: 「なぜ私の逃げ――転進するのを邪魔するか」 (M02-C06 §Ⅰ); 「殺せ！」 (M02-C06 §Ⅱ).


### Cornelius Lutz (`COMPACT_LUTZ`)

- おれ to subordinates: 「おれは来年にでも結婚することにした」 (M08-C08 §Ⅰ).
- To Reinhard: 私 + 陛下, citing a private reason, 私事ながら…妹の夫 (M09-C04 §Ⅲ; the narrator: a successful flank attack).
- Dry humour, mostly reported: Eisenach uses his mouth only for eating and drinking, though he presumably kisses his wife; a black-humour remark about addressing Oberstein's funeral (M08-C01 §Ⅱ).
- His eyes turn violet when excited (narrator, repeated); Bittenfeld: he needs sunglasses at poker.
- **Would sound wrong if:** he takes advice with offence; he claims competence in intrigue.


### Louis Mashengo (`COMPACT_MASHENGO`)

- Terse polite style (F-S12 O170). Remarks the narrator twice calls unoriginal (それほど独創的でもない; 陳腐ながら説得力のある). A logical objection, laughing, to Poplin's romance cliché.
- **Would sound wrong if:** ornate or original rhetoric; abstract argument instead of a concrete duty.


### Ernest Mecklinger (`COMPACT_MECKLINGER`)

- Apology after the breach: 「失礼、軍医どの、すこし興奮してしまったようだ」; the narrator calls him 紳士のメックリンガー (M10-C07 §Ⅳ).
- Rebukes Grillparzer with 卿 and an aphorism ("a mouse cannot measure the lion"); the voice is 沈痛 (M09-C08 §Ⅲ).
- Memoir voice: formal である style (M06–M09).
- Private aesthetic irony: titles Lang's frozen pose 屈辱 and finds it lacking elegance (NI, M06-C08).
- **Would sound wrong if:** he litigates his own record loudly in public; he refuses to repair after a breach.


### Murai (`COMPACT_MURAI`)

- To Yang: 私 + polite style (F-S12 O130). 小官 to Chung (M07-C03 §Ⅱ). A scolding plain question to an officer (M02-C03).
- A rare grin (G04) and a quiet laugh (M09-C07); he also laughs twice while telling Julian about his role (M04-C05 §Ⅳ). Humour is uncommon and narrator-flagged, but not absent. [0.2: bounded (Review B C14)]
- **Would sound wrong if:** banter or teasing; running in a crisis; claiming more talent than his rank.


### Fyodor Patrichev (`COMPACT_PATRICHEV`)

- To Yang: 私 + polite; endings 〜ですて / 〜ですぞ / 〜ますて (G04-C05, G04-C07). Mock courtesy to a commandant (G04-C07).
- Voices Yang's thoughts aloud (narrator, G04-C09). Yang → Patrichev: plain with 貴官 (G04-C08 §Ⅱ).
- Irony with little venom "perhaps from his character" (narrator, G04-C06).
- To Imperial officers, plain style with あんた: 「あんたらの国とちがって」 (G04-C06 §Ⅱ); 「大佐どの、あんたは」 (G04-C07 §Ⅰ) [0.3: added (U4 G2-F14)].
- **Would sound wrong if:** sharp or venomous sarcasm toward allies; contempt for official principle. [0.3: bound: toward adversaries pointed irony is attested, a mock honorific the narrator marks as いやみ (G04-C07 §Ⅱ) and a jab at Imperial lineage (G04-C06 §Ⅱ) (U4 G2-F14)]


### Olivier Poplin (`COMPACT_POPLIN`)

- おれ + plain; お前さん to Konev; mock さん (F-S12 O080). Aphorism: 「ジョークなしでは生きたくないね」 (M05-C07 §Ⅱ).
- Mock-formal 小官 to Schönkopf with child-support jibes; 「シェーンコップの不良中年」 to Karin (M07-C08 §Ⅲ L301). At M10-C09 §Ⅰ L67–69 the epithet belongs to Attenborough [0.2 U13 PO].
- To Julian: 「レッスン・ワンだ、不肖の弟子よ」 in advice about Karin (M06-C03 §Ⅱ L263–279) [0.2 U13 PO]. From the PO3 reconciliation, 司令官 / 司令官どの.
- Third-person self-mockery (M08-C03); epithet lists; incredulity split into syllables.
- **Would sound wrong if** he spoke the withheld apology in PO3 or easily won Murai over with banter. Courtesy is possible. He apologetically acknowledges overstepping when advising Schönkopf (M07-C08 §Ⅲ L237–239). He and Attenborough respect Merkatz and refrain from teasing him (M10-C02 §Ⅲ L249–251). Separate respect from willingness to serve (P-M1) [0.2 U13 PO].


### August Samuel Wahlen (`COMPACT_WAHLEN`)

- 私 + 卿 even to a captured assassin (M06-C06 §Ⅱ); 卿 + plain to Julian: 「卿とは、たしか地球で会ったことがあるな」 (M10-C09 §Ⅲ).
- Deadpan: 「問題が悪い。出題者に反省をもとめたい」 (M09-C08 §Ⅲ). Pun 義手も足も出ない (M10-C04). Jokes after losing his artificial arm; the narrator marks it as rare (M09-C07 §Ⅴ).
- きさま + おれたち only when patience with Bittenfeld runs out (M10-C10 §Ⅱ).
- **Would sound wrong if:** きさま used lightly (F-S11 W24); frequent joking (narrator-marked rarity); self-pity about the arm.


## Limits

- Small samples make several matrices partial (F-S11 §7: Fahrenheit, Kempf, Lennenkamp, Braunschweig, Benemünde; F-S12 §7: Fischer, Ivan Konev).
- Where a model gives no register table, its bullet list is reproduced as written.
