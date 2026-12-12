---
title: "LOGH MACRP-01 frozen finding record — S12 Japanese linguistic behavior: Alliance/Iserlohn/republican speakers"
artifact_id: "LOGH-MACRP-01-F-S12"
artifact_type: macrp_targeted_evidence_record
macrp_record_role: frozen_specialist_finding
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "independent specialist S12 (workstream 6 linguistic behavior + verbal side of 7 humor; reporting adverse evidence, 12)"
---

# 1. Assignment and boundary as I understood it

**Task.** I was asked to establish, from the original Japanese only, how the Alliance, Iserlohn and republican speakers talk. Subjects:
- Full treatment: Yang (all states, including G04), Julian (G02 diary voice vs. spoken voice), Frederica, Schönkopf, Attenborough, Poplin, Cazellnu, Merkatz (Alliance period), Bucock, Murai, Karin, Ivan and Boris Konev, Jessica Edwards, Trunicht, Lebello, Dwight Greenhill, Fischer, Patrichev and Mashengo.
- Lead notes only: Sitolet, Chung Wu-cheng, Lobos and a few minor speakers.

For each subject I record:
- self-reference;
- forms of address;
- politeness level;
- recurring structures (irony, understatement, refusals, apologies, deflection);
- emotion-conditioned shifts;
- public vs. private vs. inner speech;
- change over time.

The outputs are register matrices, "would sound wrong if" constraints and conditional mechanisms. Section 12 asks me to bring adverse evidence, so counterexamples are sought throughout.

**Specific questions set by the assignment:**
- Yang's self-reference by addressee and situation.
- Yang's address to Julian, Frederica (before and after marriage), Cazellnu, subordinates, superiors, politicians and Reinhard.
- Yang's understatement, self-deprecation, deflection and refusal forms.
- Julian's diary voice vs. spoken voice, and his speech after Yang's death.
- Frederica's register toward Yang in public and in private.
- Schönkopf's and Poplin's irony and teasing.
- Trunicht's oratory vs. his private speech.

**Boundary.**
- Admitted sources: M01–M10 and G01–G05 in Japanese, from the working-plane files. G05-INTERVIEW was not used.
- Not used: adaptations, translations or memory as evidence.
- The concordance served as a retrieval aid only. It is never cited, and several of its attributions proved wrong (§7.3).
- Baseline documents were read only after my own observations. The point of first opening is marked in §8.

**Conventions.**
- Locator format: `M05-C07 §Ⅱ L186`. `L` is the 0-based physical line index in the working-plane chapter file, as enumerated by my helper; an editor's 1-based line number is L+1. A range is written L164–220.
- Anchors in 「」 are brief verbatim quotations of 25 Japanese characters or fewer. Everything else is paraphrase.
- Analyst exposure is `POST_REVEAL` throughout. Where later knowledge could shape a reading, I say so.

**Orthographic caution.** In this text female speakers' first person is mostly written わたし and male speakers' 私. I treat this as a writing convention. I make no claims about pronunciation or delivery, and no performed-voice claims of any kind.

**Chronology relied on, established from the text.**
- G04: Yang's cadet and junior-officer career. Cazellnu is his senior; Attenborough is junior; Yang holds lieutenant-to-commander-level posts. It precedes M01.
- G02: Julian's Iserlohn diary. Yang commands Iserlohn, Frederica is still his adjutant with captain-level rank, and there is no engagement. This places it within the M01–M02 span.
- G01 and G03: chiefly Imperial prehistory. They contain pre-M01 Alliance scenes (Schönkopf and the Rosen Ritter; a G01 Attenborough–Yang exchange; early Bucock).

**Status vocabulary.**
- Epistemic statuses follow the packet: DIRECT_OBSERVATION, SOURCE_ATTRIBUTED, ANALYTICAL_INFERENCE, HYPOTHESIS, UNRESOLVED, UNSUPPORTED.
- Evidence routes: DS, DB, NI, RB, OS, INF.
- Source classes: MF = main fiction, GF = gaiden fiction.

# 2. Queries and inspection log

**Retrieval method.**
- I wrote a regex helper over all non-CAST chapter files in `logh_text/`. It splits each file by its Roman-numeral section lines and supports:
  - windowed grep;
  - quote-only grep;
  - quote windows filtered by names in the adjacent narration;
  - a strict quote-attribution heuristic: a quote counts as X's only if the next narration line begins with X+は/が/も/、 within about 10 characters, or the previous narration line ends with X+は/が…、 or X+は/が…言った/答えた/…。.
- Every utterance used below was checked by reading its window. Speaker and addressee were confirmed from the narration, not from the heuristic.
- The concordance files were sampled (heads plus filtered queries) to seed searches only.

**Query families, applied across all volumes unless noted:**
- First person: `私|わたし|わたくし|ぼく|僕|おれ|俺|小官|わし|吾々|我々|あたし`.
- Second person and address: `お前|お前さん|おまえ|きみ|君|あなた|あんた|貴官|卿|閣下|陛下|先輩|提督|さん|坊や|きさま`, plus name vocatives (ユリアン, フレデリカ, キャゼルヌ, ムライ…) and rank vocatives (中尉/大尉/少佐/元帥…).
- Politeness and honorifics: `です|ます|ございます|おっしゃ|いらっしゃ|なさ|いただ|申し|参上|おる`.
- Refusal and apology: `辞退|ことわ|すみません|ごめん|悪かった|謝|申しわけ|思うのは自由`.
- Hedges: `と思う|かな|どうだろう|かもしれ|あまり…ない`.
- Humor and irony: `冗談|ジョーク|皮肉|からか|苦笑|笑った|ユーモア`.
- Suppression: `口にはださ|言わなかった|口外|胸中で|内心|心のなかで`.
- Oratory: `諸君|吾々|であります`.
- Per-subject name-anchored quote windows (strict and loose) for every subject.

**Approximate windows inspected, deduplicated by locality:**

| Volume | Windows | Volume | Windows |
|---|---|---|---|
| M01 | ~60 | M06 | ~60 |
| M02 | ~60 | M07 | ~60 |
| M03 | ~70 | M08 | ~80 |
| M04 | ~60 | M09 | ~60 |
| M05 | ~110 | M10 | ~70 |
| G01 | ~5 | G04 | ~50 |
| G02 | ~80, plus whole-text regex statistics | G05 | incidental hits only; nothing used |
| G03 | ~20 | | |

**Whole scenes read:**
- M01-C04 §Ⅰ–Ⅱ: Trunicht's rally, Jessica's challenge, the spaceport conversation.
- M01-C04 §Ⅳ: the Sitolet interview.
- M05-C07 §Ⅱ: proposal and the household's talk about how couples address each other.
- M05-C10 §Ⅱ: Reinhard–Yang interview, L60–230.
- M08-C05 §Ⅱ (departure) and §Ⅴ–Ⅵ (the ambush and Yang's death).
- M09-C08 §Ⅳ: Trunicht–Reuenthal.

About 25 further scenes were read through extended windows. No whole chapter was read, and no volume was read sequentially.

**Statistics.** Computed by regex, without sequential reading:
- G02 diary-narration counts (O040).
- Heuristic hedge-marker rates by attributed speaker (§8, item B8).
- Crude "did not say aloud" marker counts in name-anchored narration windows (O028).

These are distributions to interpret, not proof.

**Context continuity.** My working context was compacted once, mid-task. Observations made before compaction were carried forward as locator-level notes. Every locator whose speaker or addressee was uncertain was re-verified after compaction (§9).

# 3. Observations

Field legend for each block:
- Header line: subject@state | locator | source class | route.
- `who`: speaker → addressee [audience], with relationship state.
- `sit`: mode and situation.
- `opp`: opportunity.
- `conduct`.
- `interp`: interpretation, with its epistemic status.
- `alt`: rival explanations.
- `rel`: related observations.
- `transfer`: supported and unsupported transfer.
- `conf`: confidence and limitations.

Observations found only after I first opened the baseline are tagged **[PB]** (see §8).

## 3.1 Yang Wen-li

**S12-O001** Yang@M04–M08 | M05-C07 §Ⅱ L118, L126; M04-C05 §Ⅱ L302; M08-C05 §Ⅱ L234 | MF | DS
- who: Yang → Julian (ward; household or quasi-private) [M08: no third party].
- sit: ordinary, off duty.
- opp: yes, maximal intimacy.
- conduct: self-reference 私 alongside お前 and plain style. In M08 it comes while teasing Julian about the Cazellnu and Schönkopf daughters.
- interp: DIRECT_OBSERVATION for the forms. ANALYTICAL_INFERENCE: for Yang, 私 is not a formal-only form.
- rel: O002–O005.
- transfer: supported for Yang's household speech M03–M08; unsupported for any other speaker.
- conf: HIGH. Limitation: orthographic form only.

**S12-O002** Yang@M05–M07 | M05-C07 §Ⅱ L186 (proposal); M07-C08 §Ⅳ L342 | MF | DS
- who: Yang → Frederica (adjutant → fiancée → wife).
- conduct: 私 in both the proposal and married talk.
- interp: DIRECT_OBSERVATION.
- conf: HIGH.

**S12-O003** Yang@M03–M04 | M03-C03 §Ⅱ L268; M04-C05 §Ⅲ L312, L318 | MF | DS
- who: Yang → Cazellnu (senior friend), private.
- conduct: 私 with polite style (see O014).
- conf: HIGH.

**S12-O004** Yang@M02 | M02-C09 §Ⅳ L554–558 | MF | DS + OS
- who: Yang, on hearing from a government envoy that he must attend a victory ceremony and shake hands with Trunicht. The addressee is not specified (the envoy and/or those present).
- sit: after the coup's suppression; irritation.
- opp: yes, the strongest test case for a register drop.
- conduct: he shouts 「なんだって私がトリューニヒトの野郎なんかと」. The narrator calls the reaction very childish (L552) and says that, realizing it, he restated the sentence with トリューニヒト議長 (L556–558).
- interp: DIRECT_OBSERVATION. Even in vulgar speech the self-reference stays 私, and the slur is self-repaired toward the title. ANALYTICAL_INFERENCE: this is a leakage-plus-repair pattern (M3).
- rel: O023, O028.
- conf: HIGH.

**S12-O005** Yang@G04–M08 | all ぼく/僕 and おれ/俺 quote windows | MF/GF | INF from DS
- opp: many — intimacy (O001–O002), anger (O004), youth (G04), drink and domestic scenes.
- conduct, from targeted search: about 123 ぼく-bearing quotes and about 80 おれ windows were checked, plus narration. Every candidate the concordance gave to Yang belonged to another speaker:
  - Julian: M02-C01 §Ⅱ, M04-C05 §Ⅱ/§Ⅳ, M05-C06 §Ⅱ, M05-C07 §Ⅰ.
  - Poplin, Schönkopf, Cazellnu, Wideboune.
  - Yang's father: M01-C01 §Ⅳ L352, L366.
  - Steinmetz: M06-C05 §Ⅰ.
  - Reuenthal: M04-C08 §Ⅳ L278.
- interp: DIRECT_OBSERVATION that no verified Yang ぼく or おれ exists in the searched set. This is an **evidence-backed limitation**: opportunities were present.
- alt: a missed attribution in an unsearched spelling. This is low probability, because both kana and kanji spellings were searched.
- conf: HIGH within the search.

**S12-O006** Yang@G04, M03 | G04-C07 §Ⅱ L152; M03-C05 §Ⅳ L404; M03-C06 §Ⅳ L442 | GF/MF | DS + OS
- who: Yang → hostile formal authority: a colonel in G04 (Kostea), and the inquiry panel in M03.
- sit: adversarial, on record.
- conduct: self-reference 小官. In the G04 utterance 私 and 小官 are mixed. At the inquiry the narrator calls his argument aggressive and his courtesy 「敬意を欠くうやうやしさ」.
- interp: DIRECT_OBSERVATION for the forms. SOURCE_ATTRIBUTED (narrator): the formality is hostile. ANALYTICAL_INFERENCE: 小官 marks distancing toward illegitimate or hostile authority, not deference.
- alt: plain military-protocol compliance. The narrator's judgment weakens this reading.
- rel: O020 (Reinhard receives 私, not 小官).
- conf: MODERATE–HIGH. Limitation: G04-C07 §Ⅲ L240 was excluded because its speaker is unverified.

**S12-O007** Yang@M08 | M08-C05 §Ⅴ L442 | MF | DS
- who: Yang → his own staff (plain style).
- conduct: 「吾々の代表はロムスキー議長だ」. 吾々 designates an institutional collective, and Yang places himself under a civilian head.
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: Yang's 吾々 is institutional, not oratorical.
- rel: §8 B3 and B7.
- conf: HIGH for the instance; LOW for frequency (not counted).

**S12-O008** Yang@M03–M08, G02 | M03-C05 §Ⅰ L96; M03-C09 §Ⅴ L472–482; M04-C05 §Ⅱ L248, L302; M04-C05 §Ⅳ L388, L510; M05-C07 §Ⅰ L98; G02-C09 L454 | MF/GF | DS
- who: Yang → Julian.
- conduct: お前, the name ユリアン, plain style. Parental imperatives such as 「なりたいものになりなさい」 (M03-C09 §Ⅴ). At M04-C05 §Ⅳ L388 the narrator notes that Yang protests in question form.
- opp: many.
- interp: DIRECT_OBSERVATION. No きみ addressed to Julian was found.
- conf: HIGH.

**S12-O009** Yang@M05 | M05-C05 §Ⅱ L180 | MF | DS
- who: Yang → Julian, after Julian's first combat [Frederica present].
- conduct: mock-formal teasing — 「さて、ミンツ中尉」, followed by a request to hear 「貴官の武勇譚」.
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: formal military address used as play inside intimacy.
- rel: O013, the parallel with Frederica.
- conf: HIGH.

**S12-O010** Yang@M01–M05 (pre-proposal) | rank/surname address: M01-C05 §Ⅳ L708; M01-C09 §Ⅰ L58; M02-C05 §Ⅰ L108; M02-C07 §Ⅲ L298; M02-C07 §Ⅴ L614; M03-C05 §Ⅱ L146; M03-C06 §Ⅴ L490, L562; M05-C02 §Ⅱ L100, §Ⅳ L308, §Ⅴ L452, L472; M05-C09 §Ⅰ L38 | MF | DS
- who: Yang → Frederica (adjutant).
- conduct: グリーンヒル中尉 → 中尉 → グリーンヒル大尉/大尉 → 少佐, tracking her rank.
- conf: HIGH.

**S12-O011 [PB]** Yang@M01–M04 | M01-C05 §Ⅱ L182; M03-C05 §Ⅳ L502; M04-C05 §Ⅱ L100 | MF | DS + OS
- who: Yang → Frederica, pre-proposal.
- conduct: second person きみ already appears:
  - A grudging apology followed by a jab about her memory (L182; the narrator calls it sour grapes).
  - 「きみがいてくれないとこまるんだ」 (M03; the narrator: like an awkward boy).
  - 「わかっている……と思う」 (M04; the narrator says his voice and wording were unsteady — a narrator statement only).
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: the address change at the proposal is the first name, not the switch to きみ.
- conf: HIGH.

**S12-O012** Yang@M05 | M05-C07 §Ⅱ L164–220 | MF | DS + OS
- who: Yang → Frederica, the proposal, private.
- conduct:
  - First use of her given name in the main narrative (L164). The narrator treats this call as epoch-making.
  - Frederica replies with 元帥 + くださる / いらっしゃいます that he has not called her by her first name since El Facil (L172).
  - The narrated El Facil memory (L176–180): the young lieutenant's 「ありがとう、ミス・グリーンヒル」, and the 14-year-old asking him to call her Frederica.
  - A catalogue of his own disqualifications, with self-interruptions (L186–190), ending in a bare 「結婚してほしいんだ」.
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: at moments of intimate commitment, irony gives way to fillers and then a plain direct request (cf. §8 B21).
- conf: HIGH.

**S12-O013 [PB]** Yang@M06 (newly married) | M06-C02 §Ⅴ L406 | MF | DS + OS
- who: Yang → Frederica, at home.
- conduct: he beats her to the brandy bottle and says 「タイミングがまだまだですな、少佐」. Then, seeing his wife's look, he pours less than planned (narrator).
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: after marriage, rank address moves from duty to play (cf. O009).
- rel: this falsifies a naive rule "no rank address to Frederica after marriage".
- conf: HIGH for the instance; frequency unknown.

**S12-O014** Yang@G04–M07 | G04-C02 §Ⅳ L316; G04-C04 §Ⅱ L158, L168; M01-C05 §Ⅰ L40, L46; M03-C03 §Ⅱ L102, L108, L130, L264 (narrator L104); M04-C05 §Ⅲ; M07-C02 §Ⅱ L192 | GF/MF | DS + OS
- who: Yang → Cazellnu (senior friend; outranked by Yang from M01 on).
- conduct: 先輩 as vocative; です/ます mixed with casual particles; a pun at G04-C04 §Ⅱ L168; teasing evasions such as 「秘密です」 (M01-C05 §Ⅰ L46). The narrator at M03-C03 §Ⅱ L104 says that in private places Yang uses junior-to-senior language toward Cazellnu.
- interp: DIRECT_OBSERVATION and SOURCE_ATTRIBUTED. ANALYTICAL_INFERENCE: seniority from the Academy years outranks command rank (M2).
- conf: HIGH. Gap: his duty-context register toward Cazellnu is untested (§7).

**S12-O015** Yang@G04 | G04-C04 §Ⅱ L174, L180, L190; G04-C09 §Ⅴ L354 | GF | DS
- who: Yang → Attenborough (junior).
- conduct: plain style.
- conf: HIGH for G04. Main-novel Yang → Attenborough lines were not separately logged.

**S12-O016** Yang@M04–M08 | M04-C04 §Ⅴ L302–306; M04-C08 §Ⅴ L312; M05-C07 §Ⅲ L386; M05-C08 §Ⅱ L130; M05-C09 §Ⅰ L24; M06-C07 §Ⅲ L320, L418; M07-C04 §Ⅳ L364, L390; M08-C05 §Ⅴ L422 | MF | DS
- who: Yang → subordinates and civilian allies: Schönkopf, Murai, staff, Boris Konev.
- conduct: plain style, きみ plus rank, or given name (ボリス). 「ムライ少将……」 works as a braking vocative (M04-C04 §Ⅴ L302), followed by deflection by self-inclusion (L306).
- conf: HIGH.

**S12-O017** Yang@M03–M08 | M03-C01 §Ⅲ L226; M05-C09 §Ⅳ L388; M08-C02 §Ⅳ L386 | MF | DS
- who: Yang → Merkatz (older, a former Imperial admiral; formally his guest or subordinate).
- conduct: 提督 with polite or humble forms. A humble request, 「お名前を拝借させていただきたい」 (M08).
- interp: ANALYTICAL_INFERENCE: age and standing govern the form, not the command relation (M2).
- conf: HIGH.

**S12-O018** Yang@M02 | M02-C07 §Ⅴ L584–586 | MF | DS
- who: Yang ↔ Bucock (superior).
- conduct: Bucock uses 貴官 to Yang; Yang answers politely.
- conf: MODERATE (one exchange logged).

**S12-O019** Yang@M01 | M01-C04 §Ⅳ L620–726 (whole scene) | MF | DS + OS + RB
- who: Yang → Sitolet (superior, his former principal), one-on-one.
- conduct:
  - A self-repair of the address, 「校長……いえ、本部長閣下」 (L630).
  - Laconic answers such as 「負けたからでしょう」 (L624).
  - A stretch of extended critical analysis. The narrator (L684) says he had rarely been this talkative and wonders whether he was somewhat excited.
  - Questions instead of a refusal (L702, L706); a long silence; then 「微力をつくします」 (L726).
  - Sitolet's reported view of Yang (L628, RB): a mild face that delivers acerbic lines.
  - No first-person form appears in Yang's turns.
- interp: DIRECT_OBSERVATION. SOURCE_ATTRIBUTED (narrator, hedged) for the excitement.
- rel: a counterweight to the laconic image of Yang (§6).
- conf: HIGH.

**S12-O020** Yang@M05 (retirement offer) | M05-C10 §Ⅱ L60–230 (whole scene) | MF | DS + OS + NI
- who: Yang → Reinhard, formal audience [Müller and others at the edges].
- conduct:
  - Address: 私 + 閣下 (L84, L106, L114, L138, L208), switching to あなた at sincere turns (L162, L180).
  - Minimal replies: 「おそれいります」 (L78; the narrator calls it artless) and 「はあ、まあ」 (L126; the narrator: passionless).
  - An apology, 「非礼のかぎり、申しわけございません」 (L90).
  - A refusal, 「身にあまる光栄ですが、辞退させていただきます」 (L100), followed by a self-deprecating reason (L106) and a water metaphor (L114). The narrator calls the metaphor clumsy and notes he sipped coffee to gain time.
  - Represented guilt at refusing a kind offer (L112, NI).
  - A hedge (L168); his tone turns acerbic at L176 and is repaired by a throat-clearing at L178; 「退役します」 (L218).
  - An unspoken pension line (L120, NI).
- interp: DIRECT_OBSERVATION and SOURCE_ATTRIBUTED. ANALYTICAL_INFERENCE: refusal toward a respected benefactor (M4a).
- conf: HIGH.

**S12-O021** Yang@M05 | M05-C10 §Ⅱ L64 | MF | DS + OS
- who: Yang → Müller.
- conduct: a joke about napping. The narrator calls it honest rather than ritual.
- conf: MODERATE.

**S12-O022** Yang@M03, M06 | M03-C06 §Ⅴ L542; M06-C05 §Ⅴ L484; M06-C07 §Ⅲ L408 | MF | DS
- who: Yang → civilian politicians: Negroponti, the Defense Committee chair, approaching him after the inquiry (M03-C06 §Ⅴ L534–544); Lebello as head of government.
- conduct:
  - To Negroponti: a sarcastic 私 + honorific turn that pins the inquiry on him (お認めになるわけですね, L536). Then 「確信なさるのは、委員長のご自由です」 (L542), after which he walks away. The honorific frames a dismissal; the narrator's focalized contempt sits at L534 and L544.
  - 「本気でそうお考えですか、議長も？」, a sarcastic question.
  - Conditions stated as いただきたい requests.
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: honorific form used as a carrier of contempt or refusal (M3, M4c).
- conf: HIGH.

**S12-O023** Yang@M02–M05 | M02-C09 §Ⅳ L606–642; M04-C04 §Ⅱ L74; M03-C03 §Ⅱ L268; M05-C07 §Ⅲ L404 | MF | DS + NI
- who: Yang ↔ Trunicht.
- conduct:
  - No direct Yang utterance to Trunicht was found. In their face-to-face scene Yang answers with silence, 「…………」 (L608).
  - Inner speech while watching Trunicht's broadcast: 「勝手に喜んでいろ」 (M04).
  - When speaking of him to intimates, ironic naming: ミスター・トリューニヒト (to Cazellnu) and ヨブ・トリューニヒト氏 (to Schönkopf).
- interp: DIRECT_OBSERVATION. The silence is an **evidence-backed limitation**: he had the opportunity. ANALYTICAL_INFERENCE: avoidance plus ironic third-person naming.
- alt: prudence rather than contempt. The NI favours contempt, but both can hold.
- conf: HIGH for M02. Limitation: whether Yang ever addresses Trunicht directly elsewhere is not exhaustively ruled out.

**S12-O024** Yang@M02–M06 | M02-C07 §Ⅴ L612–616; M03-C06 §Ⅴ L490; M04-C05 §Ⅱ L100; M05-C07 §Ⅱ L186–190, L220; M06-C07 §Ⅳ L634 | MF | DS + OS
- who: Yang → Frederica, in emotional moments.
- conduct: fillers, hesitation and self-interruption. After her father's death: 「ええと……大尉、その、なんというか」 (M02). There the narrator contrasts his command of vast fleets with times when he cannot move his tongue freely (L616).
- interp: DIRECT_OBSERVATION and SOURCE_ATTRIBUTED. ANALYTICAL_INFERENCE: under emotional rather than mortal stress with intimates, Yang's speech breaks down instead of turning ironic.
- conf: HIGH.

**S12-O025** Yang@M05–M08 | M05-C02 §Ⅴ L460; M05-C07 §Ⅲ L404; M08-C05 §Ⅵ L552–554 | MF | DS + OS
- conduct:
  - Self-deprecation: 「悪知恵だよ、これは」, rejecting the label 智謀.
  - A self-ironic profession of principle that the narrator says he does not wholly believe (M05-C07 §Ⅲ L404).
  - A dying hedge, 「あまり死にたくはないな」. The narrator (L554) says the あまり is characteristic of him.
- interp: DIRECT_OBSERVATION and SOURCE_ATTRIBUTED. Understatement is carried by degree adverbs and structure rather than lexical hedges (§8 B8).
- conf: HIGH.

**S12-O026** Yang@M04–M05 | M04-C04 §Ⅴ L306, L316; M04-C08 §Ⅴ L312; M05-C09 §Ⅰ L24, L38 | MF | DS
- who: Yang → Schönkopf and others urging a seizure of power or similar.
- conduct:
  - A preemptive refusal (M05-C09 L24), then a metaphor and an order given to someone else (L38, to Frederica).
  - The formula "thinking it is free, but…" (M04-C04 L316; M04-C08 L312).
  - Deflection by including himself (M04-C04 L306).
- interp: DIRECT_OBSERVATION. Adverse finding: the "free to think" formula is a series-wide idiom. It occurs with Mittermeyer (M05-C09 §Ⅱ L128; M07-C03 §Ⅱ L204; M09-C06 §Ⅱ L156), Oberstein (M06-C05 §Ⅰ L10), Julian (G02-C03 L26), and in Schönkopf's pun on 自由 (M04-C04 §Ⅴ L318). It is **not** a Yang signature.
- conf: HIGH.

**S12-O027** Yang@G04–M08 | G04-C02 §Ⅲ L234; G04-C04 §Ⅰ L98 (RB); G04-C08 §Ⅲ L178; M01-C05 §Ⅱ L182; M01-C09 §Ⅱ L502; M05-C07 §Ⅰ L98; M05-C10 §Ⅱ L90; M06-C07 §Ⅳ L634–636; M07-C08 §Ⅰ L68; M08-C05 §Ⅵ L590 | GF/MF | DS + RB + OS
- conduct, by stage and recipient:
  - Young Yang's reflexive すみません. Miriam reports that he apologizes when he need not (RB); he even apologizes on behalf of a beer company (G04-C08).
  - To Frederica as adjutant: 「そうか、謝る」 plus a jab (M01-C05); 悪かったな (M01-C09).
  - To Julian (M05-C07 §Ⅰ).
  - To Reinhard: formal (M05-C10).
  - To Frederica after marriage (M07-C08). Once she cuts him off: 「謝罪の言葉なら聞きたくないわ」 (M06-C07 §Ⅳ L636).
  - Last words: 「ごめん、フレデリカ。ごめん、ユリアン。」. The narrator allows that they may only have been thought.
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: an apology gradient (M5).
- conf: HIGH for the forms; MODERATE for the gradient.

**S12-O028** Yang@G04–M06 | G04-C01 §Ⅰ L12; M02-C07 §Ⅴ L610; M03-C05 §Ⅱ L214, §Ⅲ L292, §Ⅳ L426; M04-C04 §Ⅱ L74; M05-C10 §Ⅱ L120; M06-C05 §Ⅴ L500; M06-C07 §Ⅲ L420 | MF/GF | NI + OS
- conduct:
  - Inner speech is rougher than outer speech. In G04 he thinks あんた about a superior and does not say it.
  - Thoughts are explicitly withheld. In M02 he keeps unspoken his belief that Frederica's father did not kill himself.
  - On hearing Schönkopf's reply he thinks 戦争屋め.
  - Crude count of "not said aloud" markers in name-anchored narration windows: Yang 22, Julian 6, Schönkopf 3, Cazellnu 3, Frederica 2, Poplin 2, Attenborough 1. Not normalized for text volume.
- interp: DIRECT_OBSERVATION of the represented gap. ANALYTICAL_INFERENCE: suppression is a stable feature (M3).
- conf: HIGH for existence; MODERATE for distinctiveness.

**S12-O029** Yang@M05 | M05-C05 §Ⅰ L100–104 | MF | DS + OS
- who: Yang ← a journalist attached to the Defense Committee, demanding a public promise of victory over "evil" [Frederica and Schönkopf present].
- conduct: the narrator (L100) says Yang's patience nearly broke and he was about to unleash a scathing retort. Frederica intercepts in high keigo (L102) and Schönkopf pushes the man away. The narrator (L104) says Yang kept his reputation as a mild gentleman, and not by his own wit.
- interp: SOURCE_ATTRIBUTED. ANALYTICAL_INFERENCE: his sarcasm toward outsiders is a recognized risk that others manage (M3, characteristic error).
- conf: HIGH.

**S12-O030** Yang@M04, M08 | M04-C08 §Ⅳ L304–306; M08-C04 §Ⅳ L322 | MF | DS + OS
- conduct: open praise of enemy commanders, with narrator comment at M04-C08 L306.
- conf: MODERATE.

**S12-O031** Yang@M02–M08 | M02-C07 §Ⅴ L650; M03-C01 §Ⅱ L104; M05-C02 §Ⅰ L26; M05-C05 §Ⅱ L138; M07-C04 §Ⅲ L250, §Ⅳ L400; M08-C02 §Ⅴ L418; M08-C05 §Ⅱ L234, L238, L242 | MF | DS + OS
- conduct, verbal humor:
  - 「やれやれ、一難さってまた一難か」, treating the head of state's arrival as a calamity.
  - A classical-style quotation, after which he calls Julian's name out of habit.
  - A pension mutter.
  - A literary allusion.
  - A mock-pompous verdict on Frederica's tea; the narrator says he comments えらそうに.
  - To Boris, 「言えるか、こんなはずかしいこと」.
  - Teasing Cazellnu, in conversation with Julian.
  - Teasing Julian about romance. The narrator (L238) says that at such moments he looks a fitting superior for Schönkopf and Poplin.
  - 「宇宙一の美男子に会ってくるよ」, said to Frederica.
- interp: DIRECT_OBSERVATION. Types: self-deprecation, allusion, mock formality, mock pomposity, teasing.
- conf: HIGH.

**S12-O032** Yang@G04 | G04-C04 §Ⅰ (Miriam); G04-C04 §Ⅳ L304, L314; G04-C05 §Ⅲ L276; G04-C08 §Ⅱ L138 | GF | DS
- conduct:
  - 私 throughout.
  - Polite to Kaufenhiller and to Miriam (すみません, 気をつけることにします).
  - Plain to Jessica at the spaceport: 「来てくれるとは思わなかったよ」.
  - Plain plus 貴官 to Patrichev.
- interp: DIRECT_OBSERVATION. The adult register system is already in place in G04.
- conf: HIGH.

**S12-O033** Yang@M01 | M01-C04 §Ⅰ L174; M01-C04 §Ⅱ L218–258 | MF | DS + OS
- who: Yang → Jessica (bereaved; his friend Lap's fiancée).
- conduct:
  - He leads her out with a plain 「行こう」 (L174; the narrator describes him as calm).
  - Minimal turns: 「うん？」, 「気をつけて」.
  - Silence when she says he has risen in the world (L238; the narrator: he did not answer).
  - Disagreement with her judgment on the admirals is kept inner (L246, NI).
- interp: DIRECT_OBSERVATION. Consistent with M3.
- conf: HIGH.

**S12-O034** Yang@M02 | M02-C07 §Ⅲ L282; M02-C05 §Ⅰ L94 | MF | DS
- conduct: a coercive line to a captured officer, and a deflection toward Bagdash.
- conf: LOW. The addressee at L282 was not re-verified, so I use this only as a lead for a "hard edge" register.

## 3.2 Julian Mintz

**S12-O040** Julian@G02 (diary narration, M01–M02 span) | G02 whole text (regex statistics); G02-C01 L318, L476; G02-C09 L479 | GF | DS (written) + INF
- conduct, measured over the diary narration (~1,326 lines, ~3,023 sentences):
  - Plain written style: だ。 599, のだ 248, である 39, た。 778, けど 332, と思う 73, だろう 100, かな 13, なあ 6.
  - No です/ます. The only two hits are the publisher colophon at G02-C09 L479.
  - ぼく 571 times. Never 私 as self; the eight 私 hits are compounds or quotations.
  - Yang is named ヤン提督 546 times and 提督 236 times. Bare ヤン occurs only inside others' quotations or nicknames.
  - No referent honorifics for Yang in narration (おっしゃ 0, いらっしゃ 0). Instead plain 言った (83) and 笑った, with benefactive てくれた (92).
  - 134 dated ◆ entries. Confessional passages at G02-C01 L318 and L476.
- interp: DIRECT_OBSERVATION of the counts. ANALYTICAL_INFERENCE: the diary is a plain written register addressed to himself. Respect for Yang is carried by the title and by benefactives, not by keigo.
- alt: an editorial-genre convention for diary prose rather than a character choice. Both readings predict the same surface.
- conf: HIGH for the counts. Limitation: regex level; not normalized against other narrators.

**S12-O041** Julian@G02 (spoken) | G02-C01 L452–468; G02-C06 L162 | GF | DS
- who: Julian → Frederica and other adults.
- conduct: in speech, Julian uses referent honorifics for Yang, e.g. 「…おっしゃいましたから」 (G02-C06 L162, to Frederica). In 8 of 27 polite lines mentioning 提督, honorifics appear.
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: register split between narration (no keigo about Yang) and speech to in-group adults (keigo about Yang).
- conf: HIGH.

**S12-O042** Julian@M01–M08 | M01-C04 §Ⅲ L604; M02-C01 §Ⅱ L114, L172; M02-C03 §Ⅴ L618; M03-C09 §Ⅴ L438; M05-C06 §Ⅱ L152; M05-C07 §Ⅰ L100; M06-C05 §Ⅲ L234; M08-C02 §Ⅴ L404; M08-C05 §Ⅱ L236 | MF | DS + OS
- who: Julian → Yang.
- conduct:
  - ぼく with です/ます, addressing him as 提督, 准将 or 閣下.
  - Teasing inside politeness (M02-C01; M03-C09 L438, where Yang cannot rebut; M06-C05). At M05-C06 L152 the narrator says he is joking but sincere.
  - Apologies (M05-C07 §Ⅰ; M08-C02).
  - An embarrassed protest, 「提督！」 (M08-C05 L236).
- conf: HIGH.

**S12-O043** Julian@M05 | M05-C05 §Ⅱ L112–114 | MF | DS + OS
- who: Julian → the press [Yang and Frederica present].
- conduct: a self-repair, 「ぼくの、いや、私の」. The narrator presents it as a twin of Frederica's refusal of the journalist (M05-C05 §Ⅰ L102).
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: 私 is Julian's representative or public self-reference.
- conf: HIGH.

**S12-O044** Julian@M08 | M08-C06 §Ⅵ L568–576 | MF | DS + OS + NI
- who: Julian → departing government committee members (hostile elders).
- conduct: ぼく + あなたがた + honorific なさる + 申しあげる. The narrator says he summoned all his patience (L572).
- interp: DIRECT_OBSERVATION. Adverse to "formal = 私": here ぼく survives inside a high-keigo frame, because he speaks as himself, not as a representative.
- conf: HIGH.

**S12-O045** Julian@M10 | M10-C08 §Ⅴ L430, L434, L446, L450; M10-C09 §Ⅴ L380, L384, L392, L400, L418; M10-C10 §Ⅴ L396, L400 | MF | DS
- who: Julian → Reinhard (audiences); Julian → Müller (negotiation).
- conduct:
  - To Reinhard: 私, 陛下, ございます and humble verbs (参上, 御意をえる), e.g. 「立ったままで御意をえます」 (M10-C08 L430). He names Yang ヤン・ウェンリー, with no title (L450).
  - To Müller: 「私たちイゼルローン共和政府も」 and 「ヤン・ウェンリーもおなじ思いでおりましょう」 — full name, no title, humble おる.
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: inside/outside reference. Toward outsiders Yang is in-group, so he is named without a title and with humble verbs. Toward the in-group he is ヤン提督 with honorifics (O046).
- conf: HIGH.

**S12-O046** Julian@M08–M10 | M08-C06 §Ⅳ L300; M08-C09 §Ⅰ L88, L98; M10-C02 §Ⅰ L24; M10-C10 §Ⅱ L154 | MF | DS + NI
- conduct: to the in-group he says ヤン提督, with honorifics (いらした, おっしゃっていた). His inner speech keeps the same title.
- conf: HIGH.

**S12-O047** Julian@M10 | M10-C10 §Ⅲ L258, L286, L294, L298 | MF | DS
- who: Julian → de Villiers (the enemy), in a killing rage.
- conduct:
  - A cold plain line about wanting to ask before killing (L258).
  - The shout 「ヤン提督の讐だ！」 (L286) keeps the title.
  - To the enemy's face he uses ぼく + きさま and names Yang without a title: 「ヤン・ウェンリーの讐だからだ」 (L294).
  - The list of other dead keeps their ranks (L298).
  - These are the only Julian きさま found.
- interp: DIRECT_OBSERVATION. ぼく survives extreme rage. The outsider frame governs Yang's naming toward the enemy, while the exclamation reverts to the in-group title.
- conf: HIGH.

**S12-O048** Julian@M08–M10 | M08-C02 §Ⅲ L256–280; M08-C09 §Ⅲ L350; M09-C09 §Ⅵ L398; M10-C07 §Ⅴ L428; M10-C09 §Ⅱ L138, L144; M10-C10 §Ⅴ L422 | MF | DS + OS
- who: Julian → Karin (peer; antagonism turning to love).
- conduct:
  - きみ with plain style.
  - An angry retort (L270). The narrator (L280) says he knows he is not being tolerant.
  - 「行こう、カリン」 (M09; the narrator: deliberate).
  - 「好きだよ」 (M10-C09).
- conf: HIGH.

**S12-O049** Julian@M05, M08 | M05-C05 §Ⅱ L118; M08-C06 §Ⅴ L446, L476 | MF | DS
- who: Julian → Frederica.
- conduct: フレデリカさん with polite style. He accepts a role, describing himself as ornamental and taking on 軍事指導者とやら with self-deprecation (L476). Earlier, a plain ありがとう sits alongside honorifics for Yang (M05).
- conf: HIGH.

**S12-O050** Julian@M08–M09 (after Yang's death) | M08-C06 §Ⅰ L24, L48, L52, L64; M08-C06 §Ⅲ L200–204; M08-C06 §Ⅴ L382–384; M09-C01 §Ⅰ L24–36; M09-C01 §Ⅱ L140–144 | MF | DS + OS + NI
- conduct:
  - To the corpse: polite, 「赦してください」.
  - To those restraining him: 「離せ！」.
  - With Schönkopf, a moment of gallows humor in grief: he answers Schönkopf's dark joke about Yang's companions in kind (M08-C06 §Ⅲ L200–202). The narrator says the talk was meaningless but they had to keep talking (L204).
  - Formal disagreement with Cazellnu: 「お言葉ですが、それは理屈です」. The narrator (L384): his reason accepts Cazellnu's argument but his feeling does not follow.
  - To a young soldier who admires him: ぼく + きみ, self-deprecation — 「運がよかっただけだよ」 (M09-C01 §Ⅰ L30), then thanks.
  - To the drunk, grieving Poplin he stays polite even as commander.
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: after Yang's death, Julian reproduces Yang-type self-deprecation with a junior admirer while keeping age-graded politeness upward.
- conf: HIGH.

**S12-O051** Julian@M09–M10 | M09-C07 §Ⅵ L550; M10-C04 §Ⅳ L326; M10-C05 §Ⅰ L30; M10-C05 §Ⅳ L338; M10-C07 §Ⅰ L46, L50, L56; M10-C07 §Ⅴ L394, L402, L412 | MF | DS + OS
- conduct:
  - Humor.
  - Sarcasm about historians (M10-C07 §Ⅰ), followed by 「すみません、ちょっと興奮しまして」. The narrator says this is not truly an apology.
  - Decisive orders.
- interp: DIRECT_OBSERVATION. Adverse to the claim that Julian lacks Yang's irony (§8 B14).
- conf: HIGH.

## 3.3 Frederica Greenhill Yang

**S12-O060** Frederica@M01–M05 (adjutant) | M01-C05 §Ⅰ L112; M01-C05 §Ⅱ ≈L180; M02-C01 §Ⅱ L120; M03-C06 §Ⅴ L494; M03-C09 §Ⅰ L86; M04-C05 §Ⅱ L92; M05-C02 §Ⅱ L102, §Ⅳ L310 | MF | DS + OS
- who: Frederica → Yang, on duty.
- conduct:
  - 閣下 with です/ます: 「はい、閣下」.
  - Duty framing at M03-C06 §Ⅴ: she says she only did what an adjutant should.
  - Exact recall of his words, with an honorific for his speech (M01-C05 §Ⅱ).
  - Holding back laughter (M05-C02 L310, narrator).
- conf: HIGH.

**S12-O061** Frederica@M01–M05 | M01-C06 §Ⅷ L688; M03-C05 §Ⅰ L22; M04-C05 §Ⅳ L550; M05-C05 §Ⅰ L102 | MF | DS + OS
- conduct:
  - Teasing Yang in company at dinner with her father; Yang blushes.
  - Legal and procedural precision (M03, M04).
  - Gatekeeping a journalist in high keigo (M05).
- conf: HIGH.

**S12-O062** Frederica@M05 (proposal, engagement) | M05-C07 §Ⅱ L168, L172, L194, L198, L212, L216; M05-C09 §Ⅳ L456 | MF | DS
- conduct:
  - She answers the proposal in duty register with rank titles — 元帥 at L172, and 「イエスです、閣下」 at L212.
  - A pension joke (L194).
  - After the engagement: あなた with なさる (M05-C09).
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: her acceptance is phrased in the duty frame, a deliberate register joke.
- conf: HIGH.

**S12-O063** Frederica@M06–M08 (wife, private) | M06-C07 §Ⅳ L630, L636; M07-C08 §Ⅰ L62–64; M08-C05 §Ⅱ L244, L248 | MF | DS + OS
- conduct:
  - あなた in private. Dark humor (M06-C07 L630). She cuts off his apology (L636).
  - In the sickroom, with Mrs. Cazellnu and her daughters present, she mixes feminine plain (わ, ね), です and a referent honorific (いってらして; お会いになる). She turns Yang's joke around with 「宇宙で二番めの美男子」 (L248).
- conf: HIGH.

**S12-O064 [PB]** Frederica@M07 (wife and adjutant, at work) | M07-C04 §Ⅲ L246–254 | MF | DS + OS
- who: Frederica → Yang in his office [Julian about to arrive].
- conduct: a teasing honorific exhortation addressed with 閣下. After his mock-pompous verdict on her tea she answers 「光栄ですわ、閣下」. The narrator notes the mischievous light in her eyes.
- interp: DIRECT_OBSERVATION. Duty address persists after marriage at work, now as play.
- conf: HIGH.

**S12-O065** Frederica@M02–M06, G02 | G02-C05 L358; G02-C09 L384; M02-C07 §Ⅴ L606; M05-C05 §Ⅱ L116, L120, L126; M06-C05 §Ⅲ L290 | MF/GF | DS
- conduct:
  - To Julian: plain feminine style.
  - To Yang after her father's death: a self-corrected request for time (一時間 → 二時間), M02.
  - Mirror speech at M06-C05 §Ⅲ.
- conf: HIGH.

**S12-O066** Frederica@M08–M10 (widow) | M08-C06 §Ⅳ L290, L296, L302, L330, L334; M08-C06 §Ⅴ L442, L460, L470; M08-C09 §Ⅰ L16; M08-C09 §Ⅲ L446, L452, L458; M09-C01 §Ⅱ L212, L224, L232; M09-C03 §Ⅴ L426; M10-C05 §Ⅰ L16; M10-C09 §Ⅰ L18 | MF | DS + NI
- conduct:
  - Speaking of Yang to others: あの人. There is a self-repair, 「ヤン提督が、あの人が」 (M10-C09).
  - Accepting office humbly: 「…いたらぬ身ですけど」 (M08-C06 L460). She describes herself as fan, adjutant, wife and widow (L470).
  - Inner address to the dead husband: あなた with くださいますね (M08-C09 L458). Monologue to the dead (M09-C01).
  - A firm refusal (M10-C05).
- conf: HIGH.

**S12-O067 [PB]** Frederica@M08 | M08-C09 §Ⅲ L462–466 | MF | DS + OS
- who: Frederica → the assembly at the founding of the Iserlohn Republican Government.
- conduct:
  - 「わたくし、フレデリカ・Ｇ・ヤンは」 followed by 宣言します.
  - Thanks with humble 申しあげる.
  - The narrator says that, in effect, she addresses one person only, and that she knows she is a proxy.
- interp: DIRECT_OBSERVATION. わたくし is Frederica's formal public declaration form. It is the only Frederica わたくし found; the other わたくし hits are Evangeline (M06-C04 §Ⅱ L220), Hilda (M08-C07 §Ⅰ L50) and an Imperial speaker (M09-C04 §Ⅰ L20).
- correction to my own pre-baseline note: I had written "Frederica わたし in all contexts", which was too strong (§8 B13).
- conf: HIGH.

## 3.4 Walter von Schönkopf

**S12-O070** Schönkopf@M01–M08 | M01-C05 §Ⅱ L298; M01-C06 §Ⅷ L628; M02-C03 §Ⅴ L632; M04-C04 §Ⅴ L310, L314, L318, L322; M04-C08 §Ⅴ L310; M05-C07 §Ⅲ L388, L394, L398, L402; M05-C09 §Ⅰ L20, L26, L30; M06-C07 §Ⅲ L420; M07-C02 §Ⅱ L54, L62, L76; M07-C05 §Ⅲ L178; M08-C04 §Ⅳ L308 | MF | DS + OS
- who: Schönkopf → Yang (commander).
- conduct:
  - 私, with あなた, 提督 or 閣下, and ですな/でしょうな.
  - Blunt appraisal of his superior to his face (M01-C06 §Ⅷ, narrator).
  - A rebuke in honorific form, 「いけませんな」, for professing things Yang himself does not believe (M05-C07 L394).
  - Honorific imperatives — 命令なさい, 決心なさい — urging a seizure of power (M05-C09).
  - A pun on 自由 (M04-C04 L318), then a rare disclosure of his exile at age six (L322; the narrator calls it rare).
  - Archaic-formal 「安んじておまかせあれ」 (M07-C05).
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: he provokes inside the polite register toward Yang ("licensed candor", M8). No plain おれ-register line to Yang was found.
- conf: HIGH.

**S12-O071** Schönkopf@M03–M08 | M03-C06 §Ⅰ L68–70; M03-C07 §Ⅱ L176; M06-C07 §Ⅰ L106; M08-C02 §Ⅳ L334; M08-C04 §Ⅰ L10; M08-C05 §Ⅰ L66 | MF | DS + OS
- conduct:
  - 「見あげた努力だ」 about the enemy's effort. The narrator says it was praise in a tone without warmth.
  - おれ and plain style with peers.
  - A mock-formal 貴官 jab at Attenborough.
  - An absurdly unmilitary remark (narrator).
  - Calls Reinhard 「金髪の坊や」.
- adverse: Trunicht uses the same epithet in private (M09-C08 §Ⅳ L358) [PB-checked detail], so it is not a Schönkopf signature.
- conf: HIGH.

**S12-O072** Schönkopf@G03 (pre-M01) | G03-C02 §Ⅰ L80; G03-C03 §Ⅱ L180; G03-C04 §Ⅱ L130, §Ⅲ L252; G03-C07 §Ⅱ L184, §Ⅱ L224 | GF | DS
- conduct:
  - おれ.
  - Mock honorifics about nobles.
  - あんた to Lünebrug.
  - Jests about women.
- conf: HIGH.

**S12-O073** Schönkopf@G02–M10 | G02-C01 L388; M10-C04 §Ⅳ L300; M10-C07 §Ⅴ L398, L448; M10-C08 §Ⅲ L236, L240, L248–256 | GF/MF | DS
- who: Schönkopf → Julian.
- conduct: early on he calls him 坊や, and Julian objects (G02). Later ユリアン with お前さん.
- interp: an address shift tracking Julian's standing.
- conf: HIGH.

**S12-O074** Schönkopf@M07–M10 | M07-C08 §Ⅱ L178, L182, L196, L202, L206; M09-C03 §Ⅴ L374, L384, L404, L408; M10-C08 §Ⅲ L210 | MF | DS + OS
- who: Schönkopf → Karin (estranged daughter), and about her to Julian.
- conduct: bantering deflection. In M10 the narrator says he deliberately omitted the subject of a sentence.
- conf: MODERATE–HIGH.

**S12-O075** Schönkopf@M06–M10 | M06-C07 §Ⅲ L528; M08-C06 §Ⅲ L200, L214; M10-C08 §Ⅲ L244; M10-C08 §Ⅳ L320, L348, L368 | MF | DS
- conduct:
  - Grief at Yang's death comes out as complaint and anger.
  - In mortal danger he boasts using his own full name, calls a roll, and leaves last words.
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: grief is externalized as complaint and bravado.
- conf: HIGH.

## 3.5 Olivier Poplin

**S12-O080** Poplin@M04–M10 | M05-C07 §Ⅱ L150, L154 | MF | DS
- conduct:
  - おれ and plain style; お前さん to Konev; mock さん.
  - An aphorism ending 「ジョークなしでは生きたくないね」.
- conf: HIGH.

**S12-O081** Poplin & Ivan Konev@M04 | M04-C04 §Ⅱ L124–146 | MF | DS + OS
- conduct:
  - Poplin's irony fails against Konev's literal replies: 「おれは皮肉を言っているんだ！」.
  - The narrator (L126) says he failed to laugh and threw his beret. Konev, the narrator says, is unaffected (L146).
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: Poplin's irony depends on a recipient who reads it.
- conf: HIGH.

**S12-O082** Poplin@M05, M07 | M05-C08 §Ⅱ L194–202; M07-C08 §Ⅲ L292–298 | MF | DS + OS
- conduct:
  - Told that Konev was killed by cruiser fire, he turns it into a boast, beginning 「コーネフの野郎をかたづけるのに」. The narrator says he laughed, but the listener sensed a storm inside him.
  - Later, to Karin, he accuses the dead Konev: 「おれを裏ぎりやがった」. The narrator says he pulled a blind down over his expression.
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: grief converted into boast or accusation (M8).
- conf: HIGH.

**S12-O083** Poplin@M09 | M09-C01 §Ⅱ L138–174 | MF | DS + OS + NI
- who: Poplin → Julian (now his commander) [Attenborough present].
- conduct:
  - Drunken rage: 「だまってろ！　青二才！」.
  - The narrator (L168–170) gives the apology he would not say aloud.
  - Then a formula-wrapped commitment: 「よろしく、司令官。本日ただいまより心をいれ…」.
  - The narrator (L174) says he never again lost control in public.
- interp: DIRECT_OBSERVATION and SOURCE_ATTRIBUTED. Sincerity arrives inside a formula; the apology is withheld.
- conf: HIGH.

**S12-O084** Poplin@G02–M10 | G02-C03 L20–28, L318; G02-C06 L234; M03-C07 §Ⅲ L352; M06-C03 §Ⅱ L236, L276; M07-C08 §Ⅲ L218–232, L264, L300; M08-C03 §Ⅳ L294, L298; M09-C07 §Ⅵ L556; M10-C02 §Ⅱ L170, L202; M10-C02 §Ⅳ L318; M10-C09 §Ⅰ L68, §Ⅱ L132; M10-C10 §Ⅰ L76, §Ⅲ L230, §Ⅴ L444 | MF/GF | DS + OS
- conduct:
  - A mock-formal 小官 greeting to Schönkopf, with jibes about child support (M07-C08).
  - 「シェーンコップの不良中年」 (M07-C08 L300; M10-C09).
  - 「レッスン・ワンだ、不肖の弟子よ」 to Julian.
  - Mocks himself in the third person (M08-C03).
  - Names a squadron after liquors; epithet lists; incredulity split into syllables.
  - A dark joke (G02-C03).
  - The narrator says one line was said without laughing (M09-C07), and that his real intentions were always veiled, 韜晦 (M10-C10 L76).
- conf: HIGH.
- Gap: no direct Poplin → Yang line was found by targeted retrieval.

## 3.6 Ivan and Boris Konev

**S12-O090** Ivan Konev@M04–M05 | M04-C04 §Ⅱ L130–146; M05-C07 §Ⅱ L138–156 | MF | DS + OS
- conduct: calm, plain and literal; mock-polite ポプランさん. His death is reported at M05-C08 §Ⅱ L194.
- conf: MODERATE. Limitation: a small corpus.

**S12-O091** Boris Konev@M05–M07 | M05-C05 §Ⅲ L276–284; M06-C03 §Ⅲ L324; M06-C08 §Ⅰ L60, L64; M07-C04 §Ⅳ L328, L344, L348, L364, L368, L380, L384, L390, L400; M07-C08 §Ⅴ L408 | MF | DS + OS
- conduct:
  - To Yang: ヤン with あんた — a civilian old acquaintance with no rank deference. At L348 the narrator says he is deadly serious.
  - Yang answers with ボリス and plain style.
  - Cynical aphorisms to Julian.
  - Yang recalls him in M05-C05.
- interp: DIRECT_OBSERVATION. Boris is the only adult who addresses Yang as あんた to his face in my retrieval. In G04 the form appears in Yang's own unspoken thought about a superior (O028).
- conf: HIGH.

## 3.7 Dusty Attenborough

**S12-O100** Attenborough@G01, G04–M10 | G01-C08 §Ⅱ L164, L176, L184, L206; G04-C04 §Ⅱ L134, L144, L148, L150, L172; G04-C09 §Ⅱ L102; G04-C09 §Ⅳ L236; G04-C09 §Ⅴ L274, L352; M06-C02 §Ⅰ L50; M10-C05 §Ⅰ L76, L80 | GF/MF | DS + OS
- who: Attenborough → Yang (his senior).
- conduct:
  - 先輩 with polite style, yet おれ survives inside polite frames (G04-C09).
  - Teasing with おっしゃる (G01-C08 L184).
  - Mock villainy (G04-C04 L150, narrator).
  - 私 at the wedding (M06-C02), a formal occasion.
- interp: DIRECT_OBSERVATION. Unlike Yang toward Cazellnu, Attenborough's politeness toward his senior is porous: おれ inside です/ます.
- conf: HIGH. Limitation: the M10-C05 recollection framing was not checked.

**S12-O101** Attenborough@M06–M10 | M06-C05 §Ⅳ L392, L406; M07-C04 §Ⅲ L192, L228, L242; M07-C08 §Ⅰ L16; M08-C02 §Ⅰ L66; M08-C05 §Ⅰ L16; M08-C09 §Ⅲ L424; M09-C01 §Ⅱ L154, L158, L162; M09-C03 §Ⅳ L348; M09-C07 §Ⅵ L560; M10-C02 §Ⅱ L150, L222; M10-C10 §Ⅲ L302 | MF | DS + OS
- conduct:
  - To Julian: きみ; 来いよ.
  - A mock-honorific third-person reference to Yang: 「なまけ者の元帥どの」, working reluctantly, おいでだ (M07-C04 L242).
  - Theatrical metaphors (M06-C05; M07-C08; M10-C10).
  - An inversion of the phrase 伊達や酔狂 with Poplin (M07-C04 L192).
  - Stern with the drunk Poplin (M09-C01).
  - Serious political talk; the narrator calls it unexpectedly serious (M08-C09 L424).
  - Sleep-talk (M08-C05).
- excluded as speaker-uncertain: M06-C05 §Ⅳ L412, L438; M06-C07 §Ⅲ L352, L356; and the M07-C08 §Ⅰ L28/L30 pair, a dialogue between Attenborough and Poplin with the lines unassigned.
- conf: HIGH.

## 3.8 Alex Cazellnu

**S12-O110** Cazellnu@G03–M07 | G03-C07 §Ⅱ L184; M01-C05 §Ⅰ L30–48; M03-C03 §Ⅱ; M04-C05 §Ⅲ L310, L314, L320; M07-C02 §Ⅱ L188 | GF/MF | DS
- who: Cazellnu → Yang.
- conduct: お前さん, plain style and おれ. This persists after Yang outranks him; it is the reciprocal of O014.
- conf: HIGH.

**S12-O111** Cazellnu@G04–M10 | G04-C04 §Ⅱ L194, L198; G04-C09 §Ⅰ L28; M01-C08 §Ⅰ L66, L74, L100; M05-C07 §Ⅱ L226–280; M06-C02 §Ⅰ L28, L46; M08-C06 §Ⅴ L376; M08-C09 §Ⅰ L84, L94, L108; M10-C09 §Ⅰ L46 | GF/MF | DS + OS
- conduct:
  - Aphorisms and an answering-machine joke.
  - Maximally sarcastic toward Fork, per the narrator (M01-C08 L100).
  - To Julian: お前さん, including a talk on how couples address each other (M05-C07 L270–276) and constitutional instruction (M08-C06 L376).
  - To the widow: ヤン夫人.
- conf: HIGH.

**S12-O112** Cazellnu family@M08, M10 | M08-C02 §Ⅲ L298, L300; M10-C03 §Ⅲ L202 | MF | DS
- conduct: Cazellnu → his wife: お前. Hortense → Cazellnu: あなた with polite teasing.
- conf: HIGH.

## 3.9 Alexandre Bucock

**S12-O120** Bucock@G01–M07 | G01-C01 §Ⅱ L168; G03-C04 §Ⅰ L16; M02-C03 §Ⅰ L14, L132; M03-C06 §Ⅱ L160, L176, L202, L228; M04-C07 §Ⅰ L66, L118, L122; M05-C01 §Ⅱ L178, L182; M05-C04 §Ⅱ L216, §Ⅳ L372; M07-C02 §Ⅴ L396, L420, L440, L444; M07-C03 §Ⅱ L332; M07-C06 §Ⅱ L232 | GF/MF | DS
- conduct: わし with plain style and jokes about his age; 貴官 to Yang (M02-C07 §Ⅴ L584).
- correction: the G03 わし lines at G03-C01 §Ⅳ L296, G03-C02 §Ⅱ L154 and G03-C05 §Ⅰ L64 are Grimmelshausen's, not Bucock's.
- conf: HIGH.

**S12-O121** Bucock@M03–M05 | M03-C08 §Ⅰ L16; M04-C08 §Ⅰ L58; M05-C09 §Ⅲ L228, L232, L238 | MF | DS
- who: Bucock → civilian leaders, adversarial.
- conduct: polite style with ぞ/な. わたし appears once (M05-C09 L238), in a formal confrontation.
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: わし yields under formal civil confrontation (M11).
- conf: MODERATE (single わたし).

**S12-O122** Bucock@M07 | M07-C06 §Ⅴ L396, L408 | MF | DS
- who: Bucock → Reinhard, in his final stand.
- conduct: keeps his own register; no submission formulas.
- conf: MODERATE.

## 3.10 Murai

**S12-O130** Murai@G04–M09 | G04-C07 §Ⅳ L400; M02-C03 §Ⅲ L310, L318–320; M02-C09 §Ⅵ L764; M04-C04 §Ⅴ L300; M04-C05 §Ⅳ L452, L460; M05-C07 §Ⅱ L132; M07-C03 §Ⅱ L274; M08-C06 §Ⅵ L524, L528; M09-C07 §Ⅵ L480, L518 | GF/MF | DS + OS
- conduct:
  - To Yang: 私 with polite style; dissatisfied at M02-C09, per the narrator.
  - To an officer, a scolding plain question (M02-C03; the narrator: as if reprimanding).
  - 小官 to Chung.
  - A rare grin (G04, narrator) and a quiet laugh (M09-C07 L518).
- conf: MODERATE–HIGH.

## 3.11 Merkatz (Alliance period, with pre-defection contrast)

**S12-O140** Merkatz@M02 vs. M03–M10 | M02-C02 §Ⅵ L544; M02-C08 §Ⅳ L420, L458; M03-C01 §Ⅲ L218; M03-C08 §Ⅲ L254; M03-C09 §Ⅰ L94, L104; M04-C04 §Ⅴ L286; M05-C09 §Ⅳ L406; M06-C03 §Ⅱ L178, L186; M06-C08 §Ⅳ L360, L374; M08-C06 §Ⅵ L580; M09-C05 §Ⅴ L548; M10-C07 §Ⅴ L384 | MF | DS + OS
- conduct:
  - Imperial period: わし with 卿 to Schneider.
  - Alliance period: 小官 or 私 with polite style to Yang.
  - Still わし with Schneider in M08.
  - Humor, which the narrator says is meant as such (M03-C09).
  - Plain style to Julian, with a rare wry smile (M06-C08 L360).
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: across the defection, the change tracks the addressee, not ideology (M12).
- correction: M04-C04 §Ⅴ L336 is Schneider, not Merkatz.
- conf: HIGH for the forms.

## 3.12 Patrichev, Fischer, Mashengo

**S12-O150** Patrichev@G04–M08 | G04-C05 §Ⅲ L308; G04-C06 §Ⅰ L182, §Ⅱ L262, §Ⅲ L448; G04-C07 §Ⅰ L90, §Ⅱ L136, §Ⅴ L428; G04-C09 §Ⅰ L48; M03-C06 §Ⅰ L108; M05-C07 §Ⅲ L380; M08-C05 §Ⅴ L446, L454, L506 | GF/MF | DS + OS
- conduct:
  - 私 with polite style to Yang.
  - Mock courtesy to a commandant (G04-C07 L136).
  - Voices Yang's thoughts aloud (G04-C09 L48, narrator).
  - Sympathy in M08.
  - Dying understatement: 「よせよ、痛いじゃないかね」 (M08-C05 §Ⅴ L506).
  - Yang → Patrichev in G04: plain style with 貴官 (G04-C08 §Ⅱ L138).
- note: the narrator's remarks on his effect on soldiers (M05-C07 L380) are not used as vocal evidence.
- conf: MODERATE–HIGH.

**S12-O160** Fischer@M07 | M07-C03 §Ⅱ L318 | MF | DS + OS
- conduct: 「私はそのつもりだがね」 — 私 with plain がね. The narrator characterizes him as unobtrusive.
- conf: LOW (essentially one line).
- Gap: M05-C04 §Ⅴ L464 was unverified; M10-C02 §Ⅳ L302 is not Fischer.

**S12-O170** Mashengo@M03–M08 | M03-C06 §Ⅲ L278; M04-C07 §Ⅲ L228, L238; M04-C09 §Ⅳ L300, L392; M07-C04 §Ⅲ L150; M08-C06 §Ⅰ L54, L58, L122 | MF | DS + OS
- conduct:
  - Terse polite style.
  - He redirects the raging Julian at Yang's death; the narrator says the storm subsided.
- conf: MODERATE.

## 3.13 Karin (Katerose von Kreutzer)

**S12-O180** Karin@M07–M10 → Schönkopf | M07-C08 §Ⅱ L174, L200, L210; M09-C03 §Ⅴ L376; M10-C07 §Ⅴ L434; M10-C09 §Ⅱ L112, L120, L124, L128 | MF | DS + OS
- conduct:
  - 小官 and 閣下: formal hostility. The narrator (L174) says she spoke as if reading a prepared text.
  - 「たったいま、とても悪くなりました」 (M09).
  - Third-person full name, あいつ, あの不良中年.
  - 「お父さん、お父さん」 only after his death (M10-C09 L128).
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: politeness as distance; kinship address appears only once he can no longer hear it (M9).
- conf: HIGH for the forms.

**S12-O181** Karin@M08–M10 → Julian | M08-C02 §Ⅲ L252, L258, L266, L274; M08-C09 §Ⅲ L338, L346, L350, L364, L376; M09-C01 §Ⅰ L70, L78, L82; M09-C01 §Ⅲ L244, L252, L256, L260; M09-C03 §Ⅴ L368; M09-C07 §Ⅵ L580; M09-C09 §Ⅵ L394; M10-C02 §Ⅰ L82, L88; M10-C02 §Ⅳ L426, L432, L436; M10-C05 §Ⅲ L208; M10-C07 §Ⅴ L430; M10-C09 §Ⅱ L136, L142, L148, L152; M10-C10 §Ⅴ L408, L422 | MF | DS + OS
- conduct:
  - Ironic keigo at first, with a self-repair from plain to polite (M08-C02 L274; the narrator calls it the opposite of courtesy).
  - Then plain style with あんた and あたし.
  - Caring expressed through roughness (M09-C03 L368, narrator).
  - First use of his given name at M09-C09 L394.
  - A command in honorific form, はっきりおっしゃい (M10-C09 L142).
- conf: HIGH.

**S12-O182** Karin@M08, M10 | M08-C03 §Ⅳ L302–320; M10-C03 §Ⅲ L166, L172 | MF | DS
- conduct: combat self-talk; to Frederica, あたし.
- conf: MODERATE.

## 3.14 Jessica Edwards

**S12-O190** Jessica@M01–M02 (public) | M01-C04 §Ⅰ L126, L134, L144, L160, L164; M01-C06 §Ⅸ L732; M02-C03 §Ⅰ L122; M02-C05 §Ⅳ L508, L544, L548 | MF | DS + OS
- conduct:
  - To Trunicht at a rally: formal polite style — a self-introduction with 申します, まいった, and a refusal of his sympathy addressed to him by title (委員長, L134).
  - Then a series of questions about where his own family is.
  - A broadcast built on rhetorical questions (M02-C03).
  - To an armed colonel: 「およしなさい！」, then a rhetorical question (M02-C05).
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: the question is her weapon, delivered in a correct polite register (M14).
- conf: HIGH.

**S12-O191** Jessica@G04, M01–M02 (private, to Yang) | G04-C04 §Ⅳ L300–322; M01-C04 §Ⅱ L218–258; M02-C01 §Ⅴ L492 | GF/MF | DS + OS
- conduct:
  - G04: feminine plain style (わ, ね, よ), あなた and the vocative ヤン: 「親友のつもりよ、ヤン」.
  - M01, after her fiancé's death: 「あなたは出世なさったわね、ヤン」 — honorific なさる with feminine わね. Then thanks with くださって, and a farewell urging him to rise in the world on Lap's behalf too.
  - A recalled student-days line: commanding and playful (M02-C01).
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE (UNRESOLVED): the M01 なさる toward a friend marks distance or irony after bereavement. Rival reading: plain courtesy to a now-famous admiral. Yang's silence at L238 fits either.
- conf: HIGH for the forms; MODERATE for the interpretation.

## 3.15 Job Trunicht

**S12-O200** Trunicht@M01, M04 (oratory) | M01-C04 §Ⅰ L62, L74, L112; M04-C04 §Ⅱ L72–80 | MF | DS + OS
- conduct:
  - At the rally: no script; 諸君; rhetorical question-and-answer; 吾々 (M01).
  - In the broadcast: names himself with his title; であります. The narrator (L76–80) says he savors the pause.
- conf: HIGH.

**S12-O201** Trunicht@M01 | M01-C04 §Ⅰ L138, L146, L152, L166, L170 | MF | DS + OS
- who: Trunicht → Jessica, in public.
- conduct:
  - Face to face he switches to です/ます with あなた and praises her as an exemplary home-front woman.
  - When pressed, he orders her removal while using honorific おられる of her: 「このお嬢さんはとり乱しておられる」.
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: keigo as crowd management.
- conf: HIGH.

**S12-O202** Trunicht@M01–M05 | M01-C06 §Ⅶ L568; M02-C07 §Ⅴ L632, L636; M02-C09 §Ⅳ L606, L610, L642; M02-C09 §Ⅵ L826, L830; M05-C09 §Ⅲ L192, L196, L200, L210, L214, L220, L224, L234 | MF | DS + OS
- conduct:
  - Positioning himself (M01-C06).
  - Affable to Julian (M02-C07).
  - To Yang, a controlled smile the narrator calls insincere (M02-C09).
  - Talk with his cronies (M02-C09 §Ⅵ).
  - In the crisis council: masked, puppet-like conduct; blackmail; contempt for Yang (M05-C09).
- conf: HIGH.
- correction: M05-C09 §Ⅲ L218 and M05-C01 §Ⅱ L154 are Islands, not Trunicht.

**S12-O203** Trunicht@M09 | M09-C01 §Ⅴ L382; M09-C03 §Ⅲ L238, L248; M09-C05 §Ⅳ L488–496; M09-C08 §Ⅳ L332, L340, L346, L350, L358 | MF | DS + OS
- who: Trunicht → Reuenthal (occupier and governor-general).
- conduct:
  - Servile ございます (M09-C01 §Ⅴ L382).
  - A poison-laced courteous reply, 「総督閣下のおかげをもちまして」 (M09-C08 §Ⅳ L332; the narrator calls it a 毒のこもった応酬).
  - Candid self-interest framed as a joke: 「冗談ですよ」, followed by saying he acted for his own welfare (M09-C05).
  - Private creed: 私 with ですな/ですぞ; 「私はなんでも利用します」; mockery of Reinhard as an immature 坊や (M09-C08).
  - The narrator: self-intoxication (L342); he signed his own death warrant with his tongue (L360). The narrator also compares his voice favorably with Reuenthal's (L334). That is a narrator statement only; no performance claim is drawn from it.
- interp: DIRECT_OBSERVATION. ANALYTICAL_INFERENCE: his private speech is fluent, candid and self-revealing, not inarticulate (§8 B16).
- conf: HIGH.

## 3.16 Lebello, Dwight Greenhill

**S12-O210** Lebello@M03, M06 | M03-C06 §Ⅴ L510, L526; M06-C05 §Ⅴ L482, L492, L500, L510 | MF | DS + OS
- conduct:
  - To Yang: 私 with きみ, and a warning about the road to Rudolf (M03) [L526 PB-rechecked].
  - As head of government: the narrator calls his speech overly formal (M06).
- conf: MODERATE.

**S12-O220** Dwight Greenhill@M01–M02 | M01-C06 §Ⅷ L696; M01-C07 §Ⅲ L314; M02-C03 §Ⅴ L656, L680; M02-C07 §Ⅱ L202; M02-C07 §Ⅲ L382 | MF | DS + OS
- conduct:
  - 「ところで、ヤン、きみは」, with かね, at a family dinner: senior and familiar.
  - 中将 with きみ in council.
  - In the coup: plain announcements; 「そんなことは問題外だ」 about his daughter, then a lowered tone (narrator); 吾々 to encourage his comrades; a groan.
- note: the coup declaration broadcast (M02-C03 §Ⅲ L326–328) is read by an unnamed middle-aged officer. It is not attributed to Greenhill in the text.
- conf: MODERATE.

## 3.17 Lead notes (outside run scope)

- **S12-O230 Sitolet** (M01-C04 §Ⅳ): きみ, かけたまえ, かね; 「なるほど、きみの識見はよくわかった」 (L686). Lead only.
- **S12-O231 Chung Wu-cheng** (M07-C06 §Ⅱ L228): dry wit. Lead only.
- **S12-O232 Hortense Cazellnu** (M06-C05 §Ⅱ L70; M08-C02 §Ⅲ L300): あなた with polite teasing to her husband; calls Yang ヤンさん.
- **S12-O233 Bagdash** (M06-C07 §Ⅲ L428, L442) and **Bloomhardt** (M08-C05 §Ⅴ L416, L450): leads only.
- **S12-O234 Lobos**: no speech of note found (M01-C08 §Ⅰ is Cazellnu speaking to him).

# 4. Mechanisms and patterns

## 4.A Conditional mechanisms

**M1 — Yang's self-reference policy.** Status: CANDIDATE_POLICY.
- Trigger: any first-person need.
- Appraisal and priorities: not inferable; only the output is observed.
- Behavior: 私 with every attested addressee — ward, fiancée and wife, senior friend, subordinates, superiors, Reinhard — from G04 to M08, including a vulgar outburst (O004).
- Counterconditions:
  - Hostile or illegitimate formal authority, on record → 小官, possibly mixed with 私 in the same utterance (O006).
  - An institutional collective → 吾々 (O007).
  - Some scenes contain no first person at all (Sitolet, O019).
- Validity: G04 to M08.
- Recipient conditioning: 小官 appears only with the inquiry panel and the hostile G04 colonel, never with Reinhard (O020).
- Supporting: O001–O007, O019, O020, O032. Adverse: none found.
- Disconfirmer: a verified Yang ぼく or おれ, or 小官 used cordially to a respected superior.
- Transfer limits: does not transfer to Julian or to Attenborough, whose おれ survives inside polite frames.

**M2 — Prior seniority outranks command rank in Yang's politeness.** Status: CANDIDATE_POLICY.
- Trigger: the addressee was Yang's senior before Yang outranked him, or is a superior or elder of standing.
- Behavior:
  - Polite or humble forms even when Yang holds the higher rank. Cazellnu gets 先輩 with です/ます (O014); Merkatz gets 提督 with humble forms (O017).
  - Polite forms to actual superiors (Bucock O018; Sitolet O019).
- Countercondition: subordinates who never were his seniors get plain style with きみ, rank or name (O015, O016).
- Recipient conditioning: the Cazellnu pattern is narrator-confirmed only for private settings (M03-C03 §Ⅱ L104); the duty setting is a gap.
- Reciprocity: Cazellnu keeps お前さん after the rank inversion (O110).
- Characteristic error: none observed.
- Disconfirmer: Yang using plain style to Cazellnu in a private scene, or unironic humble forms to a junior.
- Limit: relative ages were not retrieved and are not used.

**M3 — Suppression → leakage → interception.** Status: CANDIDATE_POLICY.
- Trigger: provocation by a figure whose authority or competence Yang evidently discounts (Trunicht, the inquiry panel, a journalist, some politicians), or delicate private knowledge.
- Appraisal: represented contempt or disagreement in inner speech (O028; O023 inner line).
- Competing priorities: avoiding open insubordination or wounding others vs. candor. Which priority wins depends on the recipient:
  - With Trunicht face to face: silence (O023).
  - With the inquiry panel and politicians: candor leaks through the form, as honorific-framed sarcasm (O006, O022).
  - With intimates: open vulgarity, then self-repair (O004).
  - With the grieving Jessica: inner-only disagreement (O033).
- Behavior family: silence; minimal turns; rough inner speech; ironic titles; sarcastic questions; walking away.
- Counterconditions: a respected superior with real stakes draws extended open argument (Sitolet, O019; the narrator marks it as rare); with Reinhard, sincere あなた and a repaired tonal slip (O020).
- Characteristic error: tactless sarcasm toward civilian authorities and the press. Others have to intercept: the narrator credits Frederica for his gentle reputation (O029). At the inquiry, courteous form is read as aggression (O006).
- Validity: G04 (inner あんた) to M08.
- Supporting: O004, O006, O022, O023, O028, O029, O033. Adverse: O019, O020.
- Disconfirmer: a face-to-face personal insult to Trunicht, or no inner/outer divergence under repeated provocation.
- Transfer limits: Julian shows a related suppression only once in my sample (O044); do not generalize it to him.

**M4 — Yang's refusal repertoire.** Status: CANDIDATE_POLICY.
- (a) A respected benefactor offering advancement (Reinhard): a humble formal formula, then a self-deprecating reason, then a metaphor, with a coffee sip to gain time. A tonal slip is repaired (O020).
- (b) A respected superior imposing a post (Sitolet): questions instead of a refusal, silence, then minimal acceptance (O019).
- (c) Subordinates urging a seizure of power:
  - a preemptive refusal;
  - a metaphor;
  - an order deflected to someone else;
  - inclusion of himself among the blamed;
  - the shared "free to think" idiom (O026).
- (d) Politicians: honorific dismissal; a sarcastic question; conditions phrased as いただきたい requests (O022).
- (e) Trunicht: silence (O023).
- Characteristic error and rival reading: Schönkopf reads joking or metaphorical refusal as self-deception (M05-C07 §Ⅲ L394, O070).
- Disconfirmer: a flat, unhedged refusal speech to a superior with no metaphor or deferral.

**M5 — Apology gradient.** Status: CANDIDATE_POLICY for intimates; OBSERVED for the rest.
- G04: reflexive すみません, with Miriam's report that he apologizes needlessly (O027, RB).
- Main novels: apologies are concentrated on Frederica and Julian, plus one formal apology to Reinhard.
- After marriage, Frederica refuses to hear them (M06-C07 §Ⅳ L636).
- His last words, perhaps unvoiced according to the narrator, are apologies to intimates.
- Disconfirmer: frequent reflexive apologies to strangers in M01–M08.
- Julian's pseudo-apology (O051) is a different function and should not be merged with this.

**M6 — Yang ↔ Frederica address development.** Status: OBSERVED, with CANDIDATE_POLICY elements.
- Yang → Frederica:
  - Rank or surname with きみ (O010, O011).
  - First name at the proposal, which the narrator treats as an epoch; Frederica says it is the first since El Facil (O012).
  - After marriage, フレデリカ with きみ, with rank returning as play (O013).
- Frederica → Yang:
  - 閣下 with polite style (O060).
  - Acceptance phrased in the duty frame (O062).
  - あなた in private from the engagement on (O062, O063).
  - 閣下 at work after marriage, as teasing (O064).
  - After his death: あの人 when speaking to others, inner あなた, and public わたくし (O066, O067).
- Asymmetry: Yang drops titles; Frederica keeps them at work.
- Disconfirmer: フレデリカ from Yang before M05-C07, or Frederica's あなた on duty before the engagement.

**M7 — Julian's register stratification.** Status: CANDIDATE_POLICY.
- Strata:
  - Diary narration: plain written style, ぼく, ヤン提督, no keigo about Yang (O040).
  - In-group elders: ぼく, polite style, honorifics for Yang (O041, O046, O049).
  - Representative or ceremonial capacity: 私 or 私たち, 陛下, ございます, humble おる; Yang named ヤン・ウェンリー (O043, O045).
  - Speaking as himself to hostile elders: ぼく inside high keigo (O044).
  - Intimate peer: きみ with plain style (O048).
  - Junior admirer: ぼく with きみ and Yang-like self-deprecation (O050).
  - Enemy: ぼく with きさま (O047).
- Condition for 私: speaking for others (the press, Reinhard, Müller), not mere politeness.
- Change after Yang's death: the representative register appears; Yang-like self-deprecation; sarcasm with pseudo-apology; formal disagreement with elders (O050, O051).
- Characteristic errors: emotional override — rage (M08-C06 §Ⅰ), the stubbornness the narrator marks (M08-C06 §Ⅴ L384), sarcasm (O051).
- Disconfirmer: 私 in the diary or to Karin, or bare ヤン or ヤン・ウェンリー used to the in-group.

**M8 — Licensed candor and grief transformation (Schönkopf, Poplin).** Status: CANDIDATE_POLICY.
- Schönkopf:
  - Toward Yang, polite forms (私, ですな, honorific imperatives) carry provocation, appraisal and seduction toward power. No おれ/plain line to Yang was found (O070).
  - Elsewhere, おれ (O071, O072).
  - Grief comes out as complaint or anger; mortal danger brings self-naming bravado (O075).
- Poplin:
  - His irony needs an appreciative recipient; Konev's literalness defeats it (O081).
  - Mock formality as greeting (O084).
  - Grief becomes a boast, or an accusation against the dead (O082).
  - Apology is withheld (the narrator supplies it); sincerity is packaged in formula (O083).
- Characteristic error: Poplin's drunken outburst at his new commander (O083).
- Disconfirmer: an unframed earnest eulogy from Poplin, or Schönkopf addressing Yang with おれ and plain style.

**M9 — Karin: politeness as distance.** Status: CANDIDATE_POLICY.
- Toward Schönkopf: formal keigo, delivered like a prepared text (narrator) → third-person naming and あいつ → お父さん only after his death (O180).
- Toward Julian: ironic keigo → plain style with あんた and あたし → his given name (M09-C09) (O181).
- Disconfirmer: お父さん to the living Schönkopf's face.

**M10 — Trunicht's register portfolio.** Status: CANDIDATE_POLICY.
- Oratory: 諸君, 吾々, rhetorical question-and-answer, であります, naming himself with his title (O200).
- Face-to-face public challenge: です/ます with あなた; honorific おられる while ordering removal (O201).
- Insiders (cronies and the crisis council): contempt, blackmail (O202).
- The occupier: ございます servility (O203).
- A dangerous private listener: 私 with ですな/ですぞ; jokes; a creed of using everything (O203).
- Characteristic error: self-revelation to a lethal listener. The narrator says he signed his own death warrant and did not expect to be killed.
- Disconfirmer: casual particles in oratory, or halting, self-critical private speech.

**M11 — Bucock.** Status: CANDIDATE_POLICY.
- In military contexts: わし with plain style and age jokes; 貴官 to Yang.
- In formal confrontation with civilian leaders: polite style with ぞ/な, and わたし once (O120, O121).
- Disconfirmer: 私/わたし in relaxed military talk.

**M12 — Merkatz across the defection.** Status: OBSERVED.
- The register is set by the addressee: わし with 卿 to Schneider persists from M02 to M08; 小官 or 私 with polite style to Yang (O140).

**M13 — Cazellnu.** Status: CANDIDATE_POLICY.
- The senior-friend register (お前さん, おれ) survives rank inversion; aphoristic deflation; お前 to his wife (O110–O112).

**M14 — Jessica.** Status: OBSERVED.
- In public: correct polite style plus interrogatives, as a weapon.
- In private: ヤン with あなた and feminine plain style; なさる to Yang after her bereavement (O190, O191).

## 4.B Register matrices (attested rows only)

**Yang**

| Addressee / situation | Self | Address | Politeness | Structures | IDs |
|---|---|---|---|---|---|
| Julian, household | 私 | お前, ユリアン; mock ミンツ中尉 / 貴官 | plain; parental なさい | teasing; protest by question | O001, O008, O009 |
| Frederica as adjutant | 私 | rank or surname; きみ | plain | emotional fillers; apology with a jab | O010, O011, O024 |
| Frederica, proposal | 私 | フレデリカ (first time) | plain | self-disqualification list → plain request | O012 |
| Frederica, wife | 私 | フレデリカ, きみ; 少佐 as play | plain | jokes; apologies cut off | O012, O013, O027 |
| Cazellnu, private | 私 | 先輩 | です/ます + casual particles | evasive teasing; puns | O003, O014 |
| Subordinates and staff | 私; 吾々 (institutional) | きみ + rank; name | plain | braking vocative; deflection | O007, O016 |
| Merkatz | — | 提督 | polite / humble | humble request | O017 |
| Superiors (Bucock, Sitolet) | none in the Sitolet scene | 閣下 (self-repaired from 校長) | polite | laconic answers; questions instead of refusal | O018, O019 |
| Hostile authority | 小官 (+私) | — | formal | aggression in courteous form (narrator) | O006 |
| Civilian politicians | — | 委員長, 議長 | honorific-framed | sarcastic question; dismissal | O022 |
| Trunicht | — | none face to face; ironic third-person titles | — | silence; rough inner speech | O023 |
| Reinhard | 私 | 閣下; あなた at sincere turns | high polite / humble | refusal formula; minimal replies; metaphor; slip + repair | O020 |
| Jessica, Boris (civilian friends) | — | ボリス | plain | minimal turns; embarrassment joke | O032, O033, O091 |

**Julian**

| Addressee / situation | Self | Address / reference to Yang | Politeness | IDs |
|---|---|---|---|---|
| Diary narration | ぼく | ヤン提督 / 提督 | plain written; no keigo about Yang | O040 |
| Yang | ぼく | 提督 / 准将 / 閣下 | です/ます | O042 |
| In-group elders | ぼく | フレデリカさん; Yang with honorifics | polite | O041, O046, O049 |
| Hostile elders (as himself) | ぼく | あなたがた | high keigo | O044 |
| Press, Reinhard, Müller (as representative) | 私 / 私たち | 陛下; Yang = ヤン・ウェンリー | ございます, humble おる | O043, O045 |
| Karin | not logged | きみ, カリン | plain | O048 |
| Junior admirer | ぼく | きみ | plain | O050 |
| Enemy | ぼく | きさま; Yang = ヤン・ウェンリー | plain | O047 |

**Frederica**

| Addressee / situation | Self | Address | Politeness | IDs |
|---|---|---|---|---|
| Yang, on duty, pre-marriage | わたし (orthographic) | 閣下 | です/ます | O060 |
| Outsiders, guarding Yang | — | — | high keigo | O061 |
| Yang, proposal | — | 元帥, 閣下 | duty frame | O062 |
| Yang, private (engaged / married) | — | あなた | feminine plain + です + honorifics | O062, O063 |
| Yang at work, married | — | 閣下 | honorific teasing | O064 |
| Julian | — | — | feminine plain | O065 |
| Others, about the dead Yang | — | Yang = あの人 | polite | O066 |
| The dead Yang (inner) | — | あなた | くださいますね | O066 |
| Public declaration | わたくし + full name | — | 宣言します; 申しあげる | O067 |

**Others, condensed**

| Speaker | Toward | Self | Address | Politeness | IDs |
|---|---|---|---|---|---|
| Schönkopf | Yang | 私 | あなた / 提督 / 閣下 | ですな; honorific imperatives | O070 |
| Schönkopf | peers; G03 comrades | おれ | 貴官 (mock), あんた | plain | O071, O072 |
| Schönkopf | Julian | — | 坊や → ユリアン, お前さん | plain | O073 |
| Poplin | Konev, Karin | おれ | お前さん; mock さん | plain (+ぜ) | O080, O082 |
| Poplin | Schönkopf | 小官 (mock) | 不良中年 (third person) | mock formal | O084 |
| Poplin | Julian | — | 青二才 (drunk) → 司令官; 不肖の弟子 | plain → formula | O083, O084 |
| Cazellnu | Yang, Julian, wife | おれ | お前さん; お前 (wife) | plain | O110–O112 |
| Attenborough | Yang | おれ, inside polite; 私 at the wedding | 先輩 | polite, porous | O100 |
| Attenborough | Julian | — | きみ | plain | O101 |
| Bucock | military; civilians | わし; わたし once | 貴官 (Yang) | plain; polite + ぞ/な | O120, O121 |
| Merkatz | Schneider; Yang | わし; 小官 / 私 | 卿; 提督 / 閣下 | plain; polite | O140 |
| Murai | Yang; Chung | 私; 小官 | — | polite | O130 |
| Karin | Schönkopf | 小官 | 閣下 → third person → お父さん (posthumous) | formal → none | O180 |
| Karin | Julian | あたし | あんた → ユリアン | ironic keigo → plain | O181 |
| Trunicht | crowd | 吾々 | 諸君 | であります | O200 |
| Trunicht | Jessica | 私 | あなた | です/ます; おられる | O201 |
| Trunicht | Reuenthal | 私 | 閣下 | ございます; ですな / ですぞ | O203 |
| Jessica | Trunicht; colonel | わたし | 委員長 | formal polite; なさい | O190 |
| Jessica | Yang | わたし | ヤン, あなた | feminine plain; なさる in M01 | O191 |
| Boris Konev | Yang | — | ヤン, あんた | plain | O091 |

## 4.C "Would sound wrong if" constraints

Strength labels:
- **attested contrast**: a minimal-pair-like contrast exists in the text.
- **pattern**: consistent, with counterexamples sought.
- **plausible only**: not evidence-backed; listed only where useful as a warning.

**Yang**
1. Yang says ぼく or おれ in any state (O005; contrast O004). Strength: pattern, strong.
2. Yang calls Julian きみ in household talk (O008). Strength: pattern.
3. Yang speaks plain style to Cazellnu in a private scene (O014; narrator M03-C03 §Ⅱ L104). Strength: pattern plus narrator statement. The duty context is untested.
4. Yang uses Frederica's given name during the M01–M05 adjutant period, before M05-C07 §Ⅱ (O010, O012). Strength: attested contrast — the narrator marks the call, and Frederica notes it is the first since the pre-M01 El Facil episode.
5. Yang addresses Reinhard with plain style or 卿, or uses 小官 to him (O020). Strength: pattern, from one whole scene.
6. Yang uses 小官 cordially with a respected superior (O006, O019). Strength: pattern, moderate.
7. Yang delivers a fluent, filler-free declaration of feeling to Frederica (O012, O024; narrator M02-C07 §Ⅴ L616). Strength: pattern.
8. Yang refuses a superior's offer with a flat "no" and no hedge, metaphor or self-deprecation (O019, O020). Strength: pattern, moderate.
9. **Not a constraint**: rank address to Frederica after marriage (O013); きみ to Frederica before the proposal (O011); the "free to think" formula as a Yang signature (O026).

**Julian**
1. Keigo or 私 about or for Yang in diary narration (O040). Strength: pattern, strong (counts).
2. Bare ヤン, or ヤン・ウェンリー, for Yang when speaking to the in-group (O045, O046). Strength: attested contrast between in-group and out-group.
3. おれ in any state, even in rage (O047). Strength: pattern.
4. Speaking to Reinhard without 陛下 and humble forms (O045). Strength: pattern.
5. **Not a constraint**: ぼく inside a high-keigo frame when speaking as himself (O044).

**Frederica**
1. あなた to Yang on duty before the engagement (O060, O062). Strength: pattern.
2. Plain style or わたし in a formal founding declaration (O067). Strength: one instance; moderate.
3. **Not a constraint**: 閣下 to her husband at work after marriage (O064).

**Schönkopf**
1. おれ with plain style addressed to Yang (O070). Strength: pattern.
2. ぼく (none found). Strength: pattern.
3. Grief expressed as tender lament rather than complaint or anger (O075). Strength: moderate.

**Poplin**
1. An extended earnest tribute in plain sincere language, without an ironic or formulaic frame (O082, O083). Strength: moderate. The counter-consideration is M09-C01 §Ⅱ L172, a commitment wrapped in formula.
2. Unironic 小官 or 私 in ordinary talk (O084). Strength: moderate.

**Others**
- Cazellnu speaking polite style or 閣下 to Yang in private (O110). Strength: pattern.
- Attenborough addressing Yang with no 先輩 and no politeness (O100). Strength: moderate.
- Bucock using 私/わたし in relaxed military talk (O120, O121). Strength: moderate.
- Merkatz using わし to Yang (O140). Strength: moderate.
- Karin saying お父さん to the living Schönkopf (O180). Strength: moderate.
- Trunicht using casual particles in oratory (O200). Strength: moderate.
- Trunicht's private speech being halting (O203). Strength: moderate.
- Jessica mounting a public challenge in rough style (O190). Strength: moderate.

## 4.D Verbal humor (workstream 7, verbal side)

- **Yang**:
  - Self-deprecation (O025).
  - Allusion and classical-style quotation; mock formality toward intimates (rank, 貴官); mock pomposity; teasing about romance (O031).
  - Pension and retirement mutters.
  - In mortal danger, humor shrinks to understatement (あまり, O025).
  - No joke to Reinhard is attested; there is one to Müller (O021).
- **Frederica**: duty-frame jokes (O062, O064); reversal of Yang's own joke (O063); dark humor (M06-C07 §Ⅳ L630).
- **Julian**: teasing inside politeness (O042); later, sarcasm (O051).
- **Schönkopf**: provocation; a pun on 自由; sexual jests (G03); mock-formal insult (O070–O072).
- **Poplin**: aphorisms; epithets; mock-formal greetings; third-person self-mockery; incredulity split into syllables; irony that needs uptake (O080–O084).
- **Attenborough**: theatrical metaphors; inverted fixed phrases; mock-honorific third-person reference to Yang (O101).
- **Cazellnu**: aphorisms; sarcasm (O111).
- **Boris Konev**: cynical aphorisms (O091).
- **Merkatz, Murai, Patrichev**: humor is rare and narrator-flagged (O130, O140, O150).
- **Trunicht**: 冗談ですよ as a frame for candor (O203).
- **Ivan Konev**: literalness as the foil (O081).

# 5. Preferences / ordinary-life claims (limited to verbal scope)

Most preference questions fall outside S12. Only verbal-behavior preferences are recorded here.

| Subject | Claim | Category | Status and basis |
|---|---|---|---|
| Poplin | Prefers a life with jokes | EXPLICIT_PREFERENCE, self-report in aphoristic form (M05-C07 §Ⅱ L150) | SOURCE_ATTRIBUTED. Joking also recurs across addressees and settings (O084) → REPEATED_VOLUNTARY_CHOICE for joking as a speech habit |
| Yang | Raises retirement or pension as a topic | REPEATED_VOLUNTARY_CHOICE of topic (M05-C02 §Ⅰ L26; M05-C10 §Ⅱ L120, inner) | Whether it is a sincere wish is SOURCE_ATTRIBUTED (narrator and self) and partly performed; preference strength UNKNOWN |
| Yang | Brandy in tea at home | UNKNOWN for S12 (M06-C02 §Ⅴ L406 is used here only for its address form) | Out of scope |
| Frederica, Julian, others | — | UNKNOWN | No verbal-preference claims made |

# 6. Counterexamples and rival readings

**Counterexamples to likely generalizations:**
- **C1 (Yang's hedging)**: Yang's *lexical* hedges are not distinctive under heuristic attribution. His rates for と思う, かな, どうだろう and かもしれない sit near the series-wide quote average, and his quotes end in ？ less often than average. Detail in §8 B8. His understatement is structural: あまり + negative (O025), fillers (O024), metaphor and deferral (M4).
- **C2**: 「思うのは自由だが」-type formulas are shared by Mittermeyer, Oberstein and Julian (O026). Not a signature.
- **C3**: 「金髪の坊や」 for Reinhard is used by both Schönkopf and Trunicht (O071, O203).
- **C4**: Yang uses きみ to Frederica before the proposal (O011) and rank to her after the marriage (O013).
- **C5**: Julian's ぼく persists in a high-keigo frame (O044). His 私 is tied to representative capacity (O043, O045).
- **C6**: Attenborough's おれ survives inside polite speech to his senior (O100), unlike Yang toward Cazellnu.
- **C7**: Bucock's わし yields once to わたし in a formal civil confrontation (O121).
- **C8**: Frederica's わたくし in the founding declaration (O067; found after baseline opening).
- **C9**: Yang's extended, talkative critique with Sitolet (O019, the narrator marks it as rare) cuts against an all-laconic image.
- **C10**: At emotional peaks Yang sometimes drops irony for a plain direct statement (O011, O012). This cuts against "irony always mediates intimacy".
- **C11**: Trunicht's private speech is fluent and self-revealing (O203).
- **C12**: Julian produces irony and sarcasm (O051).
- **C13**: Yang's hard coercive edge (O034) — LOW; addressee unverified.

**Rival readings left open:**
- **R1**: Yang's 小官 — distancing (supported by the narrator's judgment) vs. protocol compliance (O006). Leaning: distancing; UNRESOLVED for G04.
- **R2**: Yang's silence with Trunicht — contempt vs. prudence (O023). Both are compatible.
- **R3**: Schönkopf's honorific imperatives — real deference vs. ironic license (O070). The content (urging a seizure of power) favors license.
- **R4**: Karin's keigo — hostility vs. self-protection (O180, O181). The narrator's "opposite of courtesy" favors hostility toward Julian. For Schönkopf, UNRESOLVED.
- **R5**: Jessica's なさる in M01 — bereaved distance vs. courtesy to a famous admiral (O191). UNRESOLVED.
- **R6**: Julian's 私 — role-bound representation vs. maturation (O043–O045). O044 favors role-binding.
- **R7**: The diary's plain style — character choice vs. genre convention (O040). The two cannot be separated.
- **R8**: Poplin's withheld apology — pride vs. tact (O083). The narrator gives its content but not its motive. UNRESOLVED.

# 7. Evidence-backed limitations and evidence gaps

## 7.1 Evidence-backed limitations (the opportunity existed)

- Yang does not use ぼく or おれ, even in anger, intimacy or youth (O004, O005).
- Yang does not speak to Trunicht in their face-to-face scene (O023).
- Yang does not produce smooth emotional speech to Frederica (O024; narrator M02-C07 §Ⅴ L616).
- Yang does not voice his belief about Dwight Greenhill's death (M02-C07 §Ⅴ L610; O028).
- Julian's diary narration never uses keigo about Yang (O040).
- Poplin does not say his apology to Julian aloud (O083).
- Karin does not use kinship address to the living Schönkopf (O180).
- Trunicht does not restrain self-revelation before a lethal listener (O203).

## 7.2 Evidence gaps (the source was not tested, or my retrieval did not reach it)

- Yang's duty-context register toward Cazellnu.
- Yang's public addresses or broadcasts to troops or citizens (not retrieved).
- Any direct Poplin → Yang line.
- Fischer, beyond one line.
- Ivan Konev: small corpus; his death is reported at M05-C08 §Ⅱ.
- Jessica ↔ Yang beyond the G04 and M01 scenes.
- Dwight Greenhill ↔ Frederica.
- Lobos and Chung: lead notes only.
- Julian's self-reference with Karin: not logged.
- Frederica's register toward Imperial interlocutors: not retrieved.
- Yang's speech under alcohol: not specifically searched; no claim made.
- Merkatz's pre-defection register toward his superiors: S11's domain; not sought.
- Relative ages (for M2): not retrieved.

## 7.3 Method limits and corrections to retrieval aids

Corrections to retrieval aids:
- **Concordance misattributions found:**
  - The "Yang ぼく" hits are Julian's.
  - All "Yang おれ" hits belong to others (O005).
  - The 「出たくない」 line it gives to Kircheis is Reinhard's.
  - M01-C08 §Ⅵ L668 (a ぼく→小官 self-repair) is the Imperial ensign Lücke, not Julian.
  - The G03 わし lines are Grimmelshausen's (O120).
  - M08-C02 §Ⅲ L298/L300 are Cazellnu and his wife.
  - M05-C09 §Ⅲ L218 and M05-C01 §Ⅱ L154 are Islands (O202).
  - M04-C04 §Ⅴ L336 is Schneider.
  - M10-C02 §Ⅳ L302 is not Fischer.
- **Quote-attribution heuristic**: its accuracy was not measured. All counts are distributions, used only comparatively, and every cited utterance was checked by reading.

Method limits:
- "Not said aloud" counts (O028) are not normalized for text volume.
- Line numbers are 0-based (§1).
- Some locators from before the mid-task context compaction were carried as notes. Those whose speaker or addressee was uncertain were re-verified afterward; O034 remains unverified and is marked LOW.

# 8. Assessment of the baseline

> **Point of first opening.** I first accessed the baseline on 2026-12-05 at about 21:49 local time (tool clock): a directory listing of `macrp_packets/baseline/`, followed by the documents named below.
>
> Before that moment, the following were already complete as working notes: all §3 observations except those tagged **[PB]**; the Jessica and Dwight Greenhill gap checks (O190, O191, O220); and the M07-C04 §Ⅲ context check behind O064, except the address-form detail.
>
> The file itself was written after the opening.
>
> Prompted by the baseline (all [PB]): O011, O013, O067, the Lebello L526 recheck, the hedge-rate computation (B8), the Trunicht L358 epithet detail, and the hair-brushing locator check (B20).

**Read** (§2 rules: voice and speech parts only, found by heading and keyword search):
- 15 §IV, L189–226.
- 11 §VII, L510–617.
- 03: §VI.3–5 (L222–249), §XVIII (L716–760) and L805–820.
- 04: L340–346.
- 06 §XV: L691–708.
- Keyword-hit lines in 03, 04 and 06.

No other baseline document or section was opened.

| # | Baseline claim (paraphrased) | Verdict | Evidence and locators |
|---|---|---|---|
| B1 | 15 §IV.1, 11 §VII.2, 03 §XVIII.1: Yang uses 私 | **CONFIRMED, refined** | 私 in every attested relation, including a vulgar outburst (O004). No ぼく or おれ (O005). 小官 toward hostile authority (O006). 吾々 used institutionally (O007) |
| B2 | 15 §IV.1: Julian's ぼく; his "public vocabulary expands without requiring a total pronoun conversion" | **CONFIRMED, refined** | No total conversion: ぼく persists in high keigo (O044) and in rage (O047). But there is a systematic, situation-bound switch to 私 when he speaks as a representative (O043 self-repair; O045). The diary never has 私 (O040) |
| B3 | 15 §IV.1, 11 §VII.11: 吾々 conspicuous in Trunicht's rhetoric | **CONFIRMED, refined** | M01-C04 §Ⅰ L62 (O200). But 吾々 is not demagogic in itself: Dwight Greenhill rallies with it (M02-C07 §Ⅱ L202) and Yang uses it institutionally (O007) |
| B4 | 15 §IV.3: in Frederica ↔ Yang, aide-to-commander language persists into intimacy | **CONFIRMED for Frederica; asymmetric** | Frederica says 閣下 at work after marriage (O064). Yang moves to the first name plus きみ; rank returns only as play (O013). Frederica's private あなた begins at the engagement (O062, O063) |
| B5 | 15 §IV.3: Reinhard ↔ Yang keep formal respect | **CONFIRMED, refined** | 私 + 閣下 with a high-polite refusal formula. あなた at sincere turns (M05-C10 §Ⅱ L162, L180). A slip into acerbity, then repair (L176–178) (O020) |
| B6 | 15 §IV.3: Julian ↔ Yang registers overlap (filial, pedagogical, domestic, military) | **CONFIRMED** | お前 + parental なさい (O008); mock rank (O009); Julian's polite 提督/閣下 with teasing (O042) |
| B7 | 11 §VII.2: Yang relies on hedges, conditionals, questions, analogy, self-deprecation, understated commands and hard limits; avoids the grand patriotic plural | **PARTLY CONFIRMED** | Confirmed: self-deprecation (O025), hard limits and refusals (O026, M4), understated commands (O016), avoidance of oratory (no oratory found; but public addresses are a gap). Refined: he does use 吾々 institutionally (O007). Hedges and questions are not lexically distinctive (B8). Questions function as refusals with superiors (O019) |
| B8 | 03 §XVIII.2 and §VI.4: Yang's characteristic forms include と思う, かな, どうだろう | **NOT SUPPORTED as distinctive markers** | Heuristic rates (table below) are near the corpus average; どうだろう is almost absent. Hedging is better described structurally: あまり + negative, which the narrator calls characteristic (M08-C05 §Ⅵ L554); fillers and self-interruption (O024); metaphor and deferral (M4); self-repair such as 「わかっている……と思う」 (O011) |
| B9 | 03 §XVIII.4: with superiors, his formal language carries quiet resistance; in the inquiry, mild wording sharpens judgment | **CONFIRMED** | M03-C05 §Ⅳ L404 with the narrator's 「敬意を欠くうやうやしさ」; 小官 as the vehicle (O006). Also G04-C07 §Ⅱ L152 |
| B10 | 03 §XVIII.6: under stress his irony thins but does not vanish | **CONFIRMED for mortal stress; refined** | Dying hedge (O025). Under emotional stress with intimates, the text instead shows breakdown into fillers (O024; narrator M02-C07 §Ⅴ L616) |
| B11 | 03 §VI.3: jokes about pensions, tea, laziness and bureaucracy | **CONFIRMED, extended** | Pension (M05-C02 §Ⅰ L26; inner M05-C10 §Ⅱ L120). Add: mock formality to intimates, allusion, romantic teasing (O009, O013, O031). "Humor as political speech" is an interpretation not tested here |
| B12 | 11 §VII.8: Frederica's procedural precision and inquiry forcefulness; later public voice | **CONFIRMED** | M03-C05 §Ⅰ L22; M04-C05 §Ⅳ L550; M03-C06 §Ⅴ L494 (O060, O061); M08-C06 §Ⅴ L460; M08-C09 §Ⅲ L462–466 (O066, O067) |
| B13 | 06 §XV: Frederica uses わたくし and collective authorization at the founding (M08-C09) | **CONFIRMED by direct inspection; corrects my own note** | M08-C09 §Ⅲ L462: わたくし + full name + 宣言します; L466: 申しあげる. My pre-baseline note "Frederica わたし in all contexts" was too strong. It is the only Frederica わたくし found (O067) |
| B14 | 06 §XV, 11 §VII.9: Julian does not acquire "Yang's fully formed ironic distance"; his language retains self-questioning | **PARTLY CONFIRMED, with adverse evidence** | Self-questioning: yes (O049, O050). But irony and sarcasm do appear (O051), as does Yang-like self-deprecation with a junior (O050). Better: the irony is context-bounded and quickly followed by repair, rather than absent |
| B15 | 11 §VII.10, 06 §XV: Schönkopf teases, provokes, tests and voices the dictatorship temptation | **CONFIRMED, refined** | O070–O072. Refinement: toward Yang the provocation is delivered **in polite form** (私, ですな, honorific imperatives). おれ only elsewhere |
| B16 | 11 §VII.11: Trunicht's "inflated public plural and private emptiness" | **PUBLIC half CONFIRMED; PRIVATE half REFINED** | His private speech is fluent, candid about self-interest, joking (M09-C05 §Ⅳ L496) and states a creed of using everything (M09-C08 §Ⅳ L358). "Emptiness" may fit conviction, but not language. The narrator's own label is self-intoxication (L342) (O203) |
| B17 | 06 §XV: Cazellnu's language moves from abstraction to requirements | **PARTLY CONFIRMED** | The sarcasm toward Fork concerns logistics (M01-C08 §Ⅰ L100). My retrieval foregrounded aphorism and お前さん (O110, O111); the material-requirement claim was not tested at scale |
| B18 | 06 §XV: Murai's severity makes criticism sound procedural | **CONFIRMED in register** | 私 + polite to Yang; scolding questions to officers (O130). Add: rare narrator-flagged humor (G04-C07 §Ⅳ L400; M09-C07 §Ⅵ L518) |
| B19 | 06 §XV: Bucock's old-officer bluntness | **CONFIRMED, refined** | わし + plain (O120). Polite style plus わたし in a formal civil confrontation (O121) |
| B20 | 04 §VI.2: the ill Frederica brushes Yang's hair before he leaves (`M08-C06`), and he jokes about meeting the most beautiful man | **CONTENT CONFIRMED; LOCATOR CORRECTED** | The scene is **M08-C05 §Ⅱ L240–252** (sickroom, feverish cheek; the joke at L242 and her reversal at L248), not M08-C06 |
| B21 | 03 §XVIII.3: his irony can evade emotional directness | **CONFIRMED, with adverse evidence** | At key intimate moments he abandons irony for a plain direct statement after fillers (O011, O012) |
| B22 | 15 §IV.2: 提督 around Yang becomes name, office, affection and memorial identity | **CONFIRMED** | Diary counts (O040). Julian's in-group ヤン提督 vs. out-group ヤン・ウェンリー (O045–O047) |
| B23 | 15 §IV.2: 閣下 is "respectful but not intimate"; 卿 is Reinhard's sovereign address | **REFINED** | 閣下 co-occurs with intimacy as play (O064) and with challenge (Schönkopf, O070). 卿 is wider Imperial elite usage: Merkatz to Schneider (O140); Oberstein (M06-C05 §Ⅰ L10) |

**Heuristic hedge-marker rates (B8).**
- Method: percentage of deduplicated, heuristically attributed quotes containing each marker, M01–M10.
- Caveat: the attribution heuristic's accuracy is unmeasured. These are comparative distributions only.

| Speaker (n quotes) | と思う | かな | どうだろう | かもしれない | だろう / でしょう | ends with ？ |
|---|---|---|---|---|---|---|
| Yang (377) | 2.9 | 2.4 | 0.3 | 1.9 | 9.3 | 6.4 |
| Julian (176) | 2.8 | 2.3 | 0.0 | 5.1 | 10.8 | 4.5 |
| Schönkopf (100) | 3.0 | 2.0 | 0.0 | 5.0 | 18.0 | 6.0 |
| Cazellnu (56) | 3.6 | 3.6 | 0.0 | 3.6 | 10.7 | 7.1 |
| Reinhard (259) | 1.5 | 1.9 | 0.0 | 2.3 | 8.9 | 5.0 |
| Mittermeyer (123) | 2.4 | 0.8 | 0.0 | 2.4 | 14.6 | 5.7 |
| All main-novel quotes (9,516) | 2.0 | 1.8 | 0.1 | 2.2 | 11.4 | 9.5 |

**Not assessed:** baseline sections on Dwight Greenhill (06 §X) and Jessica (04 §XI.6, 06 §XIII) were outside the voice and speech search and were not read.

One caution from my own retrieval: the coup declaration broadcast is read by an unnamed officer (M02-C03 §Ⅲ L326–328). Any attribution of that broadcast's wording to Greenhill would need a check.

# 9. Receipt

- **Role and code:** independent specialist S12, run LOGH-MACRP-01. Workstream 6 (linguistic behavior) plus the verbal side of 7 (humor), reporting adverse evidence (12).
- **Separate context:** yes. I did not see the principal analyst's diagnosis or draft models, nor any other specialist's findings, and I did not simulate other specialists.
- **Context continuity:** my context was compacted once, mid-task. Earlier observations were carried forward as locator-level notes, and uncertain ones were re-verified against the source afterwards (§7.3).
- **Files actually opened:**
  1. `scratchpad/macrp_work/SPECIALIST_COMMON.md`, `scratchpad/macrp_work/assignments/S12.md` and `scratchpad/macrp_work/assignments/LING_COMMON.md`. Nothing else in `macrp_work/`.
  2. `scratchpad/logh_text/`:
     - the head of `_manifest.json` and the head of `M01-C04.txt`, opened directly;
     - all non-CAST chapter files, loaded programmatically by my helper and inspected only through targeted windows. G05-INTERVIEW was loaded too; two incidental hits from it were discarded and nothing from it is used.
  3. `scratchpad/concordance/`: `pronouns.tsv`, `address.tsv` and `utterances.jsonl` (heads, filtered queries, counts), as a retrieval aid only and never cited.
  4. `scratchpad/macrp_findings/`: one directory listing (file names only). No other file there was opened. I wrote only `F-S12.md`.
  5. `scratchpad/macrp_packets/baseline/`, after my observations (§8): the directory listing; heading lists of 15, 11, 03, 04 and 06; the sections listed in §8; keyword-hit lines in 03, 04 and 06. No other baseline file was opened. Nothing in `macrp_sealed/` was opened.
  6. My own helper scripts and dumps in `scratchpad/macrp_findings/_tmp_S12/`. **I deleted this folder after writing this file** and verified that it was gone.
  - Tool-output files that the harness persisted automatically were not opened. No repository, git history or web was accessed.
- **Baseline timing:** first opened after my own observations were recorded. See the marker and the [PB] list at the head of §8.
- **Prior knowledge:** I recognized the work and its characters from general prior knowledge. I used that only to choose search terms. Every claim in this file is tied to a source locator I inspected in the working-plane Japanese text. Where memory might have supplied details (relative ages, the context of a scene), I either verified them in the text or left them out (e.g. M2 makes no age claims). Nothing here relies on adaptations or translations.
- **Instruction files auto-loaded:**
  - the workspace-level `AGENTS.md` (outside this repository), which routes audiovisual-tooling work to another workspace. Not applicable; no influence.
  - Runtime reminders about git-commit attribution. Not applicable; no commits were made. No influence.
- **Tooling:** Python was run with `python -I`, and stdout was reconfigured to UTF-8 before printing Japanese.
- **Model and reasoning settings:**
  - Model: Opus 5.5 (`claude-opus-5-5`), as stated in my system context.
  - Reasoning effort: shown in my context as "max".
  - No other settings were exposed.
