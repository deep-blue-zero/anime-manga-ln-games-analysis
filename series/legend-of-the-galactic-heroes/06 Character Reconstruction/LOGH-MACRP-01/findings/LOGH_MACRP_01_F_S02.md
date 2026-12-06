---
title: "LOGH MACRP-01 frozen finding record — S02 Principals B: Yang, Julian, Frederica (psychology, cognition, ethics, competence, longitudinal states)"
artifact_id: "LOGH-MACRP-01-F-S02"
artifact_type: macrp_targeted_evidence_record
macrp_record_role: frozen_specialist_finding
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "independent specialist S02 (workstreams 1, 2, 3, 9, 10, 11; adverse evidence 12)"
---

# 1. Assignment and boundary as understood

Subjects: Yang Wen-li, Julian Mintz, Frederica Greenhill (Yang). Questions: what each notices, ignores or misreads; how each appraises people and situations; which motive wins when commitments conflict and under which conditions; responses to humiliation, criticism, failure, loss and uncertainty; characteristic errors, defences and blind spots; gaps between professed principle and conduct; where each is likely to err; military versus transferable practical competence; capacity versus willingness; conduct without rank or familiar structure; Julian's inheritance of Yang's dispositions and his divergences; developmental states (valid_from / valid_until, causes), separating genuine development from late disclosure; interiority classed as represented thought, narrator/historian verdict, or inference; G02 diary handled as first-person, viewpoint-bound evidence.

Boundary kept: Japanese text of M01–M10 and G01–G05 only, from the working-plane chapter files. No adaptation, translation, wiki or memory used as evidence. `*-CAST` files were excluded from searches. The concordance was consulted once, for pronoun rows; it was checked against the text and found unreliable (see O070), and it is not cited as evidence. I did not open G05-INTERVIEW. Baseline documents were opened only after sections 1–7 were written; section 8 marks that point.

Conventions. Locators take the form `M05-C09 §Ⅳ`; line numbers (Lnnn) refer to the working-plane file and are given only to help re-finding. Evidence routes: DS, DB, NI, RB, OS, INF. Epistemic status is given per proposition in square brackets: [DIRECT], [ATTRIB] (SOURCE_ATTRIBUTED), [INFER] (ANALYTICAL_INFERENCE), [HYP], [UNRES], [UNSUP]. analyst_exposure is POST_REVEAL throughout unless noted. Where later knowledge shapes a reading, I say so.

Chronology, as established from the text:
- G04: Yang is 21 and a newly promoted major after El Facil (G04-C01 §Ⅱ). Dated events fall in UC 788 (G04-C04 §Ⅰ). This precedes M01 by roughly eight years. M05-C07 §Ⅱ (Yang was a 21-year-old lieutenant at El Facil; Frederica was 14) and M06-C02 §Ⅰ (El Facil was eleven years earlier) agree with this.
- G01-C08: Yang is a commodore on Paetta's staff before Astarte, so it is pre-M01.
- G02: diary entries are dated from 796-12-01 to 797-04 (G02-C01 opening; G02-C09). G02-C01 retells the scene of M01-C10 §Ⅴ almost line for line, so G02 runs alongside the end of M01 and the start of M02.
- Ages used to anchor states. Julian: 12 at arrival (M01-C04 §Ⅲ), 17 at Vermilion (M05-C09 §Ⅳ), 19 in M10 (M10-C04 §Ⅳ, M10-C09 §Ⅴ). Frederica: 14 at El Facil, 23 at the coup (M02-C03 §Ⅴ), 25 at marriage (M06-C02 §Ⅰ), 27 in M10 (M10-C03 §Ⅲ).
- Publication order (M01–M10, then G01–G05) means the G02 and G04 interiority was written after the main series. It can enrich an earlier state but may also retrofit it. G02-C01's retelling of M01-C10 shows this: it adds a first-person motive that the main-text scene lacks (O009).

# 2. Queries and inspection log

Method: regular-expression retrieval with a small helper script that prints file, section and line. I then read local windows and expanded to the whole scene where needed. No whole chapter was read. The two largest reads were M08-C06 §Ⅴ (one section, about 145 lines, a single succession/consolation scene) and M02-C09 §Ⅳ–Ⅴ (about 150 lines, one continuous ceremony-and-aftermath scene that crosses a section break).

Queries (all volumes unless restricted):
- Retirement and money: `年金|退役|辞表|辞職|やめたい|辞めたい` (127 hits; triaged to Yang-relevant ones). Also `給料`-adjacent lines read within windows.
- Vermilion order: `停戦|無視|命令にしたが|命令を` (M05-C09).
- Household: `料理|台所|キッチン|家事|掃除|洗濯|生活能力|生活無能` (130 hits).
- Names: per-file counts of `フレデリカ`, `ユリアン`, `ヤン` (G only); `フレデリカ` lists for M02, M03-C05/06, M06-C05, M08-C09, M09, M10; `ユリアン` lists for M08-C06, M09-C01, M06-C03/06.
- Represented thought: `ヤンは.{0,30}(思っ|思う|考え|決心|決め|腹|ためら|後悔)` (G04); `ヤンは.{0,40}(思|考え|決|さと|気づ|覚悟)` (M06-C05/07); `ユリアンは.{0,40}(思|考え|決|感じ|自覚|ためら|迷)` (M10); `ぼく(は|も|自身).{0,40}(こわ|恥|反省|後悔|嫌|きら|腹|怒|くやし|悔)` (G02).
- Security: `危険|罠|護衛|警備|暗殺|用心|地球教` (M08-C02–C05).
- Protection pledge: `まもってさしあげ|お守りし|ぼくがまも|守ってさしあげ`.
- Politics: `トリューニヒト` (M01-C06–M02-C09); `ヤンは|ヤンの` (M03-C06); `憲法|立憲|議会` (M10).
- Marriage: `結婚` (M04–M05).
- Career: `軍人にな` (M01–M04, G02).
- Preference: counts of `紅茶`, `コーヒー`; `コーヒー.{0,20}(きらい|嫌い|まし|泥水)|…|コーヒーより`.
- Administration: `(書類|決裁|事務).{0,40}ヤン|ヤン.{0,40}(書類|決裁|事務)`.
- Grief and anger: `包帯|拳|なぐ|殴|たたきつけ` (M07-C07/08).
- Peers: `カリン|カーテローゼ` (M07-C04/08).
- Concordance: `pronouns.tsv` rows for Yang, Julian and Frederica; Yang-`ぼく` rows checked against the text (O070).

Approximate windows inspected, by volume (a window is a local read of about 10 to 150 lines around hits):
G01: 1 (C08 §Ⅱ). G02: about 10 (C01 ×4, C03, C05, C06, C08, C09 ×2). G03: 0. G04: about 8 (C01 §Ⅱ, plus short checks in C01, C04, C05, C06, C08, C09). G05: 0.
M01: 3 (C04 §Ⅲ; C05 §Ⅱ; C10 §Ⅴ). M02: 6 (C03 §Ⅴ; C05 §Ⅴ; C07 §Ⅲ; C07 §Ⅴ ×2; C09 §Ⅳ–Ⅴ). M03: about 9 (C01 §Ⅰ; C05 §Ⅳ; C06 §Ⅱ ×2, §Ⅲ, §Ⅳ ×2, §Ⅴ; C09 §Ⅴ). M04: 4 (C05 §Ⅱ ×2, §Ⅲ, §Ⅳ). M05: 5 (C07 §Ⅱ; C09 §Ⅰ, §Ⅳ; C10 §Ⅱ ×2). M06: about 11 (C02 §Ⅰ, §Ⅲ, §Ⅳ; C03 §Ⅰ; C05 §Ⅱ, §Ⅲ, §Ⅴ; C06 §Ⅰ, §Ⅲ–Ⅳ; C07 §Ⅰ, §Ⅳ). M07: 4 (C02 §Ⅰ–Ⅱ; C08 §Ⅰ, §Ⅲ, §Ⅴ). M08: about 13 (C05 §Ⅱ, §Ⅲ, §Ⅳ, §Ⅵ; C06 §Ⅰ, §Ⅲ, §Ⅳ, §Ⅴ, §Ⅵ; C09 §Ⅲ ×4). M09: 4 (C01 §Ⅱ, §Ⅲ, §Ⅳ; C03 §Ⅴ). M10: 7 (C02 §Ⅳ; C04 §Ⅳ; C05 §Ⅰ; C07 §Ⅰ; C08 §Ⅲ; C09 §Ⅰ, §Ⅴ).
Total: about 95 windows.

Uncited-source search. I chose windows without regard to what the baseline cites, since I had not seen it. I deliberately sought counterexamples to each pattern as it emerged: laziness against labour and pride; principled obedience against personal motive; trust against suspicion; Julian's "Yang is dull about people" against Yang's perceptiveness; Frederica's inability to cook against her improvement; Julian's replication of Yang against his divergence.

# 3. Observations

Fields are given where they apply. "Mode" is the focalizer or narrator mode.

## 3A. Yang Wen-li

### S02-O001 — young Yang on luck, rank and dependence
- subject/state: Yang@G04 (pre-M01; age 21, new major, awaiting assignment). Locator: G04-C01 §Ⅱ (L97–167). Gaiden fiction.
- mode: focalized narration with represented thought (NI); DS with Caselnes (a friendly senior).
- situation: ordinary, off duty, no crisis. opportunity: yes, to state attitudes to career and fame.
- conduct and interior: success makes him gloomy (L97). He thinks his El Facil success was luck and says so, yet dislikes hearing it from others, especially envious ones. The narrator remarks that he is "too young to be detached" (L119–123). He agrees with the estimate that he will go no higher than major (L131). Caselnes teases him about his habit of always talking about retiring (L149); the narrator adds that the army shields him from competitive civilian life, and that with under ten years' service he is not yet entitled to a pension (L165–167).
- interpretation: [DIRECT] the retirement talk is already habitual at 21. [INFER] At this state it coexists with structural dependence on the army: no pension yet, and protection from celebrity exploitation as Caselnes simulates it. Talk without action is therefore not by itself evidence of insincerity.
- alternatives: the retirement talk may be partly performed self-deprecation. [UNRES]
- related: O025, O024; M-YANG-6.
- transfer_supported: the luck/credit ambivalence as a young-officer state. transfer_unsupported: carrying the "major at most" self-image into M-series states, which the text never repeats.
- confidence: MODERATE (gaiden written after the main series; possible retrofit).

### S02-O002 — overthinking as self-diagnosed habit
- Yang@G04. G04-C04 §Ⅱ (L201–203). NI.
- In ordinary reflection on perspectivism, he catches himself thinking past practical limits into a "maze of thought". He calls it a bad habit, but more pleasant than painful, and resolves to keep his feet on the ground.
- interpretation: [DIRECT] self-diagnosis is represented. [INFER] It matches the later narrator remark that he "relativizes" his own and the enemy's positions even while resolving to fight (M07-C08 §Ⅴ L493), and the win-or-lose rumination of M02-C09 (O015).
- confidence: HIGH that the habit is represented. Whether it costs him in practice is never shown directly.

### S02-O003 — sarcastic needle, then compliance (G04)
- Yang@G04. G04-C06 §Ⅰ (L173–179). DS + NI.
- situation: crisis on a prison planet; a colleague (Bowley) presses him to go as hostage in the commandant's place.
- conduct: he answers mildly but sarcastically ("ごりっぱですね"). The narrator says he had already concluded he would have to go, and only wanted one barb "to settle his feelings". He then accepts.
- interpretation: [DIRECT] discharge first, then a dutiful decision. Template for M-YANG-3.
- related: O014, O016.
- confidence: HIGH for this scene.

### S02-O004 — discomfort at being served (G04) against later acceptance
- Yang@G04. G04-C08 §Ⅲ (L157–159). NI.
- At 21 he is unused to orderlies and thinks it odd for someone his age to use others. The narrator calls this "貧乏性" and says it applies only to himself.
- Contrast: M01-C04 §Ⅲ (L355–379). Julian takes over the household and Yang accepts it after one cup of good tea (O007).
- interpretation: [INFER] what he accepts is a ward's self-chosen competence, not service by rank. The text gives no evidence that he later uses orderlies routinely. [UNRES]
- confidence: MODERATE.

### S02-O005 — tea over coffee: an explicit preference with a stated reason
- Yang@G01 (pre-M01, commodore). G01-C08 §Ⅱ (L103–119). DS + NI.
- addressee: Lapp, an Academy classmate and close friend. Voluntary.
- conduct: declines Lapp's coffee and asks for tea; mock-polemic against "mud-coloured" drinks. Represented thought: life is finite and may be cut short, so there is no room to consume what one dislikes (L117).
- interpretation: [DIRECT] sincere dislike, with a represented reason. Preference category: EXPLICIT_PREFERENCE (see §5).
- related: O006; M05-C10 §Ⅱ L117 (the narrator calls him "紅茶一辺倒", yet he drinks Reinhard's coffee to gain time: an accommodation); M08-C05 §Ⅴ L419 (makes his own tea, judged only slightly better than coffee).
- confidence: HIGH.

### S02-O006 — El Facil coffee remark recalled by Frederica
- Yang@El Facil (age 21), as recalled in M01-C05 §Ⅱ (L157–185). RB (Frederica's memory); Yang does not remember.
- Frederica recalls that after drinking her coffee he said he would rather have had tea. Yang is embarrassed.
- interpretation: [ATTRIB] corroborates O005 from an independent occasion. It also bears on Frederica (O055).
- confidence: MODERATE (single memory, viewpoint-bound).

### S02-O007 — household, money and the soldier question with Julian (M01)
- Yang@M01 (captain/commodore period, retrospective) and Julian@12–14. M01-C04 §Ⅲ (L355–435). DB, DS, OS.
- conduct: Julian reorganizes the house in a week. Yang means to complain, asks for tea first, and "surrenders" on tasting it (L369–373). Caselnes remarks that the house is clean "for the first time in history"; Yang does not rebut (L377–379). Two years later Julian mentions early graduation. Yang tells him that a child need not follow the parent's trade, and that he will repay the state stipend himself so that Julian need not serve: "I have that much saved" (L405–409). Asked about soldiers he says "嫌いだよ"; asked why he became one, "no other talent" (L425–431).
- interpretation: [DIRECT] he is willing to spend his savings to keep Julian's options open. This is the only direct test of his money behaviour on another's behalf. [INFER] He accommodates Julian's management of the household rather than imposing his own disorder.
- related: O025 (money), O038 (Julian's side).
- confidence: HIGH.

### S02-O008 — the dictator's temptation, recognized and refused (M01)
- Yang@M01 end (just after Amritzer). M01-C10 §Ⅴ (L321–357). NI + DS. Addressee: Julian.
- interior: his strategist's mind proudly ("自負") sees how he could play the Imperial civil war; he feels "temptation". If he were a dictator he would do it; but as a soldier of a democracy he is constrained, and to exceed the constraint would make him Rudolf's successor (L321–323).
- speech: says that thinking only of winning makes a person endlessly base (L335). On marksmanship: no talent and no wish to practise; a commander who must shoot to defend himself has already lost (L349–353). Julian: "I will protect you." Yang: "I'm counting on you."
- interpretation: [DIRECT] the temptation and its refusal are both represented. [INFER] This is the first instance of M-YANG-1. The pride is real, and he disowns it.
- confidence: HIGH.

### S02-O009 — the same scene retold in Julian's diary (publication-order note)
- Julian@G02 (796-12). G02-C01 (L451–475). First-person diary.
- The diary repeats the M01-C10 exchange and adds Julian's interior: on hearing that Yang cannot shoot, he was glad, because here at least he could be useful (L467). It then compares his distance from Reinhard and from Yang, and says he never wished to serve a despotic state (L473–475).
- interpretation: [DIRECT, viewpoint-bound] motive of usefulness. [INFER] G02, written later, supplies interiority the main text lacks: a retrospective enrichment, not a contradiction.
- related: M-JUL-1.
- confidence: HIGH that the motive is stated in the diary.

### S02-O010 — keeping Frederica after her father's coup (M02)
- Yang@M02. M02-C03 §Ⅴ (L483–529). NI + DS. Addressee: Frederica (aide, 23), whose father leads the coup.
- interior: he is angry that he must fight his aide's father to protect a man like Trunicht. He accepts his own lot, since he chose the Academy for free history, but sees hers as cruel (L503–505).
- conduct: paces for a long time; puts on a casual smile for the worried Julian (L489). Opens with an inept "you look well" (L509). When she says she came expecting to be relieved, he asks curtly whether she wants to quit, then frames her staying as his functional need: poor memory, weak with machines (L527).
- outcome: she stays. In M03-C05 §Ⅳ (L501–505) she recalls the line as spoken in "a clumsy boy's tone", and the narrator says it has sustained her ever since.
- interpretation: [DIRECT] support given through self-deprecating function-talk rather than emotional language. [INFER] It works because the recipient decodes it (O056).
- confidence: HIGH.

### S02-O011 — Bagdash's gun: indifference to personal threat, calculative trust, shielding Julian
- Yang@M02. M02-C05 §Ⅴ (L619–689). DB, DS, NI.
- situation: Bagdash, a former enemy agent, is handed Yang's gun and points it at him as a joke. Julian draws on him.
- conduct: Yang glances up and goes back to his papers (L627). He overrides Julian's demand for punishment: future danger is no reason to kill now (L657). He appraises Bagdash as a man who calculates and will not betray while Yang keeps winning (L683). Then: "as far as possible I don't want you to kill" (L687). The narrator adds that Yang knows this is egoism, since he has other families' sons kill (L689).
- interpretation: [DIRECT] a self-recognized double standard favouring his own dependant. [INFER] He judges loyalty by incentive, not by character.
- related: O039 (Julian), O046; M-YANG-4.
- confidence: HIGH.

### S02-O012 — fabricated testimony: principle against means
- Yang@M02. M02-C07 §Ⅲ (L241–299). DS + NI.
- conduct: sends Frederica out, then orders Bagdash to testify that Reinhard instigated the coup. He believes this is true but has no proof, and offers to supply "a detailed script and physical evidence if needed", saying he knows it is unfair (L267, L283). He imagines Frederica protesting on her father's behalf and pushes the thought away (L277–281). Afterwards he feels "light self-disgust" (L291).
- interpretation: [DIRECT] willing to manufacture evidence for a claim he believes, to delegitimize a coup. [INFER] His scruple limits the seizure of power, not deception in war (see M-YANG-1, error clause). He keeps Frederica out of the room: protective exclusion (M-YANG-4).
- confidence: HIGH.

### S02-O013 — granting recovery time; privately doubting the "suicide"
- Yang@M02. M02-C07 §Ⅴ (L605–617). DS + NI.
- conduct: grants Frederica two hours. He recalls measuring his own recovery time after Jessica's death (L609). He privately doubts that Greenhill killed himself but sees no need to say so (L611). His consolation is halting ("気をおとさないように"); the narrator contrasts his command of millions with a tongue that will not move (L617).
- interpretation: [DIRECT] withholding a painful inference from a grieving subordinate; the inarticulacy is represented.
- related: O057, M-YANG-4.
- confidence: HIGH.

### S02-O014 — the Trunicht handshake and the "Rudolf thought"
- Yang@M02. M02-C09 §Ⅳ–Ⅴ (L551–699). DS, NI, DB. Audience: public ceremony; afterwards Julian alone.
- conduct and interior: blurts "トリューニヒトの野郎", then corrects himself to the title (L555–559). He reasons that refusing is impossible because the military must be seen to obey government, which is why he fought the coup (L585). His rationalization that he is shaking hands with the head of state, not with Trunicht, he himself knows to be deception (L591). Private thought: a state that cannot survive without vast sacrifice may as well perish (L599). During the handshake he suddenly suspects he has underestimated Trunicht, fears him, then wonders whether he is now overestimating him (L623–647). At home he scrubs his hands with disinfectant; the narrator calls this childlike (L651). He tells Julian that today was "dangerous": he caught himself asking what kind of democracy gives such a man power, and recognized it as the thought that made Rudolf and the coup leaders (L673–677). He hides his fear of Trunicht from Julian so as not to worry him (L685). When Julian leaves the room he pours a teacup full of brandy (L699).
- interpretation: [DIRECT] self-monitoring against authoritarian reasoning (M-YANG-1); rationalization recognized as rationalization; protective concealment (M-YANG-4); secret drinking behind his ward's back (§5).
- confidence: HIGH.

### S02-O015 — the win/lose dilemma, unresolved after ten years
- Yang@M02. M02-C09 §Ⅳ (L567–581). NI.
- He fantasizes losing badly so as to be released from service into a quiet rural life with drink, then rejects it because losing kills many. Winning also kills; "either way is no good". The narrator says he has not solved this in ten years and cannot stop thinking about it.
- interpretation: [DIRECT] a standing moral rumination, not a resolved stance. [INFER] His "reluctance" therefore has an ethical core as well as a temperamental one.
- confidence: HIGH.

### S02-O016 — the inquiry: tolerance, a decided explosion, then leverage
- Yang@M03. M03-C05 §Ⅳ (L509); M03-C06 §Ⅱ (L141–151), §Ⅳ (L297–447). NI, DS, OS.
- situation: under humiliating, irregular detention and hearings by Trunicht's faction; no rank leverage; isolated from staff.
- conduct: writes a resignation letter after wasting dozens of sheets, feeling unable to face Julian, Frederica and Caselnes, then calms himself by reasoning that Iserlohn holds without him (C05 L509). He keeps the letter in his pocket and finds the idle confinement days worse than the hearings (C06 L145–147). He bears the lectures silently, then answers with open sarcasm and a direct moral indictment of armchair warmongers (L309–333). The narrator says he could always have spoken so but had lacked occasion and could not be bothered (L315), and gives the maxim that patience is not always a virtue, since indulging children and the powerful makes them insolent (L317). He "decides to explode" at a chosen moment (L357). When news comes that Iserlohn is under attack, he makes the committee ask him, gently, to return (L397–403). He gives his reason for going as "my subordinates and friends are there" (L415). He admits to himself that the mobile-fortress tactic caught him off guard (L429) and that contingencies beyond it are "more than I'm paid for" (L435). He leaves with a barb demanding an explanation later (L443).
- interpretation: [DIRECT] graded response to humiliation: endurance, a prepared exit, a deliberate verbal offensive, then exploitation of the opponents' dependence. [INFER] Personal ties, not office, are given as his motive for returning.
- related: M-YANG-3; O017; O003.
- confidence: HIGH.

### S02-O017 — competitive pride and the wish for a free hand
- Yang@M03. M03-C06 §Ⅴ (L545–561). NI + DS.
- He thinks it would be intolerable to lose to Reinhard's subordinates, though Reinhard himself would be acceptable, then notices the thought and judges it conceit rather than confidence (L547–549). He wishes he could fight just once with strategic freedom (L553). He calls Iserlohn his home; the narrator links this to a childhood spent on his father's ship (L557–561).
- interpretation: [DIRECT] professional pride exists and is self-censored. A counterexample to any pure-reluctance model (§6).
- confidence: HIGH.

### S02-O018 — Julian's request to become a soldier: Yang cannot refuse
- Yang@M03 end; Julian@15–16. M03-C09 §Ⅴ (L455–537). DS + NI.
- conduct: hears the request; reads that Julian never expected a "no" ("the fifteen-year gap sees through you"); concedes because "with that face I can't say no" (L473–483). Gives "out of character" moral instruction: armies are by nature instruments of domination; the pen is stronger than the sword; he wanted to be a historian (L499–523). Represented self-reckoning: he has killed, stolen and deceived, excused only by the state's command (L497). Closing aside: neither one's own life nor others' goes as planned (L537).
- interpretation: [DIRECT] he gives way to Julian's emotional appeal while voicing his disagreement. [INFER] Second instance of M-YANG-6.
- confidence: HIGH.

### S02-O019 — soft voice as the sign of insistence
- Yang@M03. M03-C01 §Ⅰ (L51–57). OS.
- The narrator says Yang never raised his voice; a softened expression and voice were his habit precisely when he was pushing his will through. He disliked Julian's choice of career but would not override it, consenting grudgingly.
- interpretation: [ATTRIB] narrator-established habit. It matches "never shouted at me" (G02-C01 L309) and "ユリアン、ユリアン" (M04-C05 §Ⅱ L123).
- confidence: MODERATE-HIGH.

### S02-O020 — the Fezzan order: decision without explanation, inarticulate love
- Yang@M04. M04-C05 §Ⅱ (L95–155, L301–305), §Ⅲ (L309–331), §Ⅳ (L363–395). DS, NI, OS.
- conduct: hands Julian the transfer order without discussing it first. Julian erupts (O041). Yang argues formally (duty, volunteer status) and uses the reproachful double name (L113–127). The narrator suggests Yang may have overestimated Julian's maturity (L125). When Frederica implies Julian felt unneeded, Yang fumbles a definition of "need" that is not about usefulness, falls silent, and admits he should have talked first and been careless (L141–155). On a bench later he means to tell Julian that Caselnes's one good deed was bringing Julian to him, but feels the words would evaporate if spoken (L303–305). With Caselnes he gives the order and his own departure at 16 as reasons (§Ⅲ L313). He bristles at everyone's assumption that he cannot live without Julian; Caselnes says it is a fact (L319–321). He boasts reflexively that he can get up at seven (§Ⅳ L383–385). Julian notes that his drinking has risen markedly over the years but that his manner in drink has not degraded (L379).
- interpretation: [DIRECT] error by omission (no prior explanation) and inhibited verbal affection. [INFER] The stated reasons ("the order", "independence at 16") may not be the whole of his "sufficient grounds" (L151), which the text does not specify. [UNRES]
- related: M-YANG-4 (error clause); O041.
- confidence: HIGH.

### S02-O021 — the proposal
- Yang@M05 (before Vermilion). M05-C07 §Ⅱ (L161–223). DS + OS.
- conduct: uses her first name for the first time since El Facil. Lists his disqualifications: seven years older, lacking as a "生活人", full of faults, apparently abusing his position, bad timing before a battle (L187). Then: better to speak and regret than not speak and regret, and the request itself (L191). Asks anxiously for an answer she has forgotten to give (L207). Cannot find words afterwards (L221–223).
- interpretation: [DIRECT] self-deprecation as the frame for an intimate act; it parallels O010. The prose itself says he overcame indecision only with effort (L193).
- confidence: HIGH.

### S02-O022 — Vermilion: obedience without visible interior, plus a covert reserve
- Yang@M05. M05-C09 §Ⅰ (L19–39); §Ⅳ (L383–413). DS, DB; Frederica's perception.
- situation: on the verge of killing Reinhard; ordered by a capitulating government to cease fire; Schenkopp urges him to ignore it.
- conduct: "I know what you'll say, so don't." Then: "that strategy exists, but it isn't a suit in my size", and orders the retreat (L25, L39). No represented thought is given. Frederica perceives his silence as calm, but the narrator warns that this may be her affectionate misreading (L37). Later he does not voice criticism of the government; the narrator gives the reason that the capitulation's public rationale (saving citizens) made criticism impossible (L391). He proposes that Merkatz leave with warships, fuel and personnel, hidden from the victors, as a seed for later resistance (L401–413).
- interpretation: [DIRECT] formal obedience combined with a secret reservation of force against the spirit of surrender. [UNRES] The operative motive is not given here; see O023 for his own later account.
- confidence: HIGH for the conduct; motive UNRES.

### S02-O023 — Yang's own account of Vermilion; the second "Rudolf thought"
- Yang@M07 (Iserlohn retaken). M07-C08 §Ⅴ (L433–477). NI + DS. Addressee: Julian; Frederica present.
- interior: he catches himself thinking that the people always wanted a despot and are now getting the best kind (Reinhard), and shakes his head: "いや、ちがう" (L441–447).
- speech: democracy is the strong institutionalizing their own self-restraint; a democratic army may demand only pensions and paid leave (L449–453). When Julian says he wishes Yang had acted from private will, Yang rebukes him, then admits: at Vermilion he did not want to kill Reinhard; doing so felt dreadful; he may have used the government's order as a pretext to escape; "I'm always like this" (L469–477).
- interpretation: [ATTRIB, self-report] personal reluctance and possible avoidance as co-motives alongside principle. [DIRECT] a second instance of authoritarian self-monitoring (M-YANG-1).
- confidence: HIGH that the self-report exists. Self-report is not proof of the operative motive.

### S02-O024 — declining Reinhard; "retire" without hesitation
- Yang@M05 end. M05-C10 §Ⅱ (L105–123, L205–221). DS + NI.
- conduct: declines service under Reinhard with a "water you grew up on" metaphor. The narrator says he feared not the dictator's anger but felt guilty at refusing a kind offer (L113). He hides his real thought ("all I want is my pension") behind a solemn face (L121). He asks Reinhard to reject Bucock's offer to take sole responsibility (L209). He places complete trust in Reinhard's word (L213). Asked what he will do, he says "retire" with no hesitation (L217–219).
- interpretation: [DIRECT] guilt at refusing personal kindness changes his manner but not his decision (M-YANG-6). Performed seriousness hides a private motive. Trust in Reinhard's honour is categorical.
- confidence: HIGH.

### S02-O025 — pension life, money attitude and a historian's correction
- Yang@M06 (retired marshal, 32). M06-C02 §Ⅰ (L9–73). OS (narrator), document (memo), NI.
- The narrator says he never wished to be a soldier and had entered the Academy for free history (L9). His conscience pricks at a pension bought with blood, yet he cannot help smiling (L11). His memo says that being paid not to kill restores proper human existence; the narrator notes that historians who sanctify him ignore it (L13–15). On money: not a money-grubber, he "fully and soundly understood its value", but would never work harder to earn more. The historians' "no interest in money" is "one side of the truth" (L71). He accepts the steeper cut to a marshal's pension as fair, while feeling his ideal has been trampled (L71).
- interpretation: [ATTRIB] narrator corrects historian: valuing money is distinct from wanting to accumulate it. [DIRECT, memo] guilt and relief coexist.
- confidence: HIGH.

### S02-O026 — praising his wife's cooking: motive declared indeterminate
- Yang@M06. M06-C02 §Ⅲ (L231–249). OS + DS.
- He never complains about Frederica's cooking. The narrator says it is unclear whether he admires it, is sparing her feelings, or is simply indifferent (L231). He praises the El Facil sandwiches; the narrator says even he does not know whether that is fact or lip service, after eleven years (L243). He jokes "all things in between bread" (L247).
- interpretation: [UNRES], declared so by the narrator; a useful guard against inventing a motive.
- confidence: HIGH that the indeterminacy is textual.

### S02-O027 — arrest: wishful disbelief, legal reasoning, refusal of martyrdom
- Yang@M06. M06-C05 §Ⅲ (L271–281); §Ⅴ (L505–527). DS + NI.
- conduct: reassures Frederica that democracy will not execute without trial, said "half for the agents' ears" (L279–281). In detention he reads Lebello's speech as an epitaph addressed to posterity (L513). He had already reached Schenkopp's conclusion that he might be murdered but had not wanted to believe it, and now admits he was naive (L515). He would accept a lawful trial for disposing of fleet assets, but murder lies outside legitimate power (L521–523). He catches himself pitying a government so cornered and shakes it off (L525). He has no self-intoxication that would let him accept a martyr's death (L527).
- interpretation: [DIRECT] wishful disbelief about his own side (M-YANG-5); a legal-procedural line between punishment and murder that defines his override condition (M-YANG-2).
- confidence: HIGH.

### S02-O028 — keeping a corpse officially alive
- Yang@M06. M06-C07 §Ⅳ (L619–653). DS + NI.
- He decides, "with the face of swallowing bitter medicine", to keep the dead Lennenkamp alive officially: "blasphemy, but no other way" (L619–621). He thinks this earns him a seat in hell (L623). He apologizes to Frederica for her task, is cut off (O062), and reflects on whether a forced death or a forced life is worse (L653).
- interpretation: [DIRECT] deception accepted as necessary, with moral self-condemnation. It matches O012.
- confidence: HIGH.

### S02-O029 — refusing supreme leadership; a narrator-marked blind spot about Reinhard
- Yang@M07 (after escape). M07-C02 §Ⅰ–Ⅱ (L31–139). NI, DS, OS.
- The narrator says that at this point he gave no thought to Reinhard breaking his word (L31) and bore him no personal enmity (L35). Historians posit a "second-man" tendency (L45) [ATTRIB]. The narrator states that he never found an individual to whom to give political loyalty (L49).
- DS: the supreme leader must be a civilian; "I must not become leader" (L61). He concedes Schenkopp's point that the difference between him and Reinhard is ambition (覇気), not talent (L77–79). What he wants is that Lebello cover his absence (L89).
- NI: strategic reasons for not rushing to El Facil (L101–105). He suspects that honours offered by the government would be an assassination trap (L131–135).
- interpretation: [DIRECT] principled refusal plus strategic timing. [ATTRIB] trust in Reinhard's honour (here unreflective, later vindicated). [INFER] Suspicion is high toward governments and low toward Reinhard: recipient-conditioned trust.
- confidence: HIGH.

### S02-O030 — Bucock's death: physical grief, self-blame, accepting correction
- Yang@M07. M07-C08 §Ⅰ (L41–71); §Ⅳ (L335–339). DB, DS.
- conduct: asks whether the report can be corrected; crushes a hot paper cup and scalds his hand (L49–55); orders 72 hours of fleet mourning in a voice of "reason alone" (L57–59). He then bursts out that he is a hopeless fool for not foreseeing this and should have abducted Bucock (L61–65). Frederica argues that such guilt slights Bucock's own will and choice (L67). He accepts this and apologizes for his agitation (L69). After the mourning he walks upright again and the bandage comes off (§Ⅳ).
- interpretation: [DIRECT] loss is processed as a failure of foresight and protection (M-YANG-7), and is corrected by an appraisal that restores the dead man's agency.
- confidence: HIGH.

### S02-O031 — the final journey: refusing a proxy, leaving Julian behind
- Yang@M08. M08-C05 §Ⅱ (L171–239). DS + OS.
- conduct: rejects Julian's offer to go ahead as his proxy, because it would insult a sovereign who asked to meet as an equal and might lose the chance of peace (L181–183). The narrator says loss of confidence after Fischer's death was "one cause" he could not refuse (L187). He leaves Julian at Iserlohn; the narrator lists four possible reasons and calls it unclear (L211). He reassures Julian that he has relied on him since the boy arrived dragging a trunk bigger than himself (L221), and teases him about which girl he prefers (L235).
- interpretation: [DIRECT] political-courtesy reasoning prevails over security. [UNRES] why Julian stayed behind.
- confidence: HIGH.

### S02-O032 — the narrator's account of his risk assessment
- Yang@M08. M08-C05 §Ⅳ (L357–379). OS + NI.
- He enjoyed thought-games and examined his assassination risk from several angles, within the limits of his information (L361). A later critic says his gaze was fixed on Reinhard "like staring at the sun"; the narrator calls this exaggerated in degree but "right in direction" (L363–365). Terror was expected to target Reinhard (L369). He could not refuse the meeting (L373–379).
- interpretation: [ATTRIB] attention concentrated on the principal adversary; the third-party threat was out of informational reach. [INFER] See M-YANG-5. Note also that in M07-C02 (L131–135) he names the very pattern, a knife thrust while one's hands are full of gifts, but applies it to his own government.
- confidence: MODERATE-HIGH.

### S02-O033 — dying: protecting others first, apology last
- Yang@M08. M08-C05 §Ⅵ (L549–597). NI.
- He is glad Frederica and Julian are not with him; the idea of surviving through his guards' devotion does not occur to him, because "not involving them" comes first (L551). "あまり死にたくはないな", where the "あまり" is called characteristic (L553–555). He thinks of Frederica: she was happy merely to have him there, so he wants to stay healthy and with her (L555). Wounded, he is angry at his own uselessness, out of their reach, and walks on as if that could close the distance (L581). Last words: an apology to Frederica, Julian and everyone (L591).
- interpretation: [DIRECT] even in extremis the priority is the safety of dependants over self-rescue; self-reproach for failing them.
- confidence: HIGH.

## 3B. Julian Mintz

### S02-O034 — the diary's core confession: fear of being unneeded
- Julian@G02 (796-12, age about 14). G02-C01 (L309–319). First-person diary [viewpoint-bound].
- content: in two years and eight months Yang has never shouted at him; Yang's reproach is to scratch his head and say his name twice (L309). He suspects himself of presuming on Yang's indulgence (L311). He wishes Yang to stay incompetent at housework, since otherwise he would not be needed (L315), and admits a cook or orderly could replace him (L317). Then: "I am afraid of being told I'm no longer needed", so he will work not to be (L319). He rejects others' criticism that he is "too good a boy" as a misunderstanding, but cares only about Yang's misunderstanding (L319).
- interpretation: [DIRECT, self-report] a belonging-through-usefulness motive, stated by the subject. Anchor for M-JUL-1.
- limitations: a diary is self-presentation; it may compress or dramatize.
- confidence: HIGH that this is the diary's stated motive.

### S02-O035 — defending Yang against the laziness tease, with an aside conceding it
- Julian@G02. G02-C01 (L187–205). Diary.
- When Caselnes jokes that Yang would stop breathing if he could, Julian argues that Yang wins fleets as a cook makes omelettes and should not be blamed for doing nothing else (L205). Earlier the same diary concedes that Yang waiting home for Julian's cooking may just be because going out again is a bother (L191).
- interpretation: [DIRECT] partisan appraisal, with a flicker of realism.
- confidence: HIGH.

### S02-O036 — "Yang is dull about people": the diary's appraisal and a counterexample
- Julian@G02. G02-C01 (L327–329); G02-C03 (L75–107).
- Julian calls Yang "にぶい" about women, giving the example of an admiral's wife's advances that Yang did not notice (C01). When Frederica brings restaurant food passed off as home-made and Julian colludes, Yang taps Julian's forehead afterwards and calls him an accessory after the fact: he had seen through it (C03 L105).
- interpretation: [DIRECT] Yang perceives a domestic deception that Julian assumed he would miss. [INFER] Julian's "dull" verdict is domain-limited (romantic signals) and viewpoint-bound.
- confidence: MODERATE (two diary scenes).

### S02-O037 — sharpness in Yang's defence, then rapid self-reproach (G02)
- Julian@G02. G02-C06 (L295–315); G02-C08 (L91–103). Diary.
- C06: a former El Facil officer calls Yang "that man" and attributes his rise to luck. Julian answers with pointed sarcasm, "ready to be hit" (L309–311). On hearing that the man served nine years in a correctional camp, Julian regrets it: he cannot yet read others' situations and is "still a child" (L315). C08: irritated by something unrelated, he is curt with Yang, sees that he is presuming, and makes amends with brandy (L99–101).
- interpretation: [DIRECT] trigger (disrespect to Yang), a sharp retort, new information, then self-criticism. Template for M-JUL-4.
- confidence: HIGH (two scenes).

### S02-O038 — reasons for soldiering at 14: inheritance, debt, not burdening
- Julian@M01. M01-C04 §Ⅲ (L383–437). DS.
- "Because I'm a soldier's son"; the stipend must otherwise be repaid; "I can't impose that much" (L397, L403, L413). He then cites Reinhard entering service at 15 (L437).
- interpretation: [DIRECT] early reasons are duty, debt and not being a burden. [INFER] They are continuous with O034.
- confidence: HIGH.

### S02-O039 — wanting to kill on Yang's behalf (M02)
- Julian@M02 (about 15). M02-C05 §Ⅴ (L633–681). DS, DB.
- He holds Bagdash at gunpoint, asks whether he was tempted "for a moment", and argues that the attempt deserves death (L639–663). Afterwards he regrets not being ordered to stop him (L681). Yang declines and wants Julian not to kill (O011).
- interpretation: [DIRECT] protective vigilance with readiness to use lethal force; a legal-sounding pretext. Divergence from Yang's attitude to future-risk killing.
- related: O046 (distrust of the Empire), M-JUL-4.
- confidence: HIGH.

### S02-O040 — the request to become a soldier (M03)
- Julian@M03. M03-C09 §Ⅴ (L455–529). DS.
- He wants to defend liberty and citizens' rights. If refused he will be whatever Yang says (L465–469). He wants to be a soldier like Yang "at least in aspiration" (L509). Against Yang's pen-over-sword he replies that without people who make history, history-writers lose their value (L527).
- interpretation: [DIRECT] deference combined with confidence (Yang reads that he never expected refusal). [INFER] Orientation to action versus Yang's orientation to record: an early divergence (M-JUL-5).
- confidence: HIGH.

### S02-O041 — the Fezzan order: obedience reframed as personal loyalty
- Julian@M04 (16). M04-C05 §Ⅱ (L105–143). DS, NI, RB.
- He reads the order with rage; "refuse it for me"; threatens to revert to civilian status to escape it (L109, L121). He feels that anyone who could take such an order calmly must lack feeling (L111). He accepts with "Not because it's an order from the Joint Operations HQ. Because it's Admiral Yang's order", gives a perfect formal salute and leaves stiffly (L133–135). Frederica reads it as fear of being judged unneeded (L141).
- interpretation: [DIRECT] obedience framed as obedience to Yang personally, not to institutions; first instance of M-JUL-3. [ATTRIB] Frederica's reading matches O034.
- confidence: HIGH.

### S02-O042 — managing Yang's habits and holding back
- Julian@M04. M04-C05 §Ⅳ (L363–395). DS + NI.
- His own affairs are done early. He presses Yang on drinking and waking up, and wins the exchange ("the problem is next month, not 5,000 years on"), but stops there, not wanting to be too impertinent (L377–379). He answers Yang's self-defence only with a shrug (L391).
- interpretation: [DIRECT] household competence, plus self-limitation of his leverage over his guardian.
- confidence: HIGH.

### S02-O043 — infatuation, withdrawal, and choosing a method different from Yang's
- Julian@M05 (17). M05-C07 §Ⅱ (L225–293). DS, NI, RB.
- Caselnes reads his drinking before the toast as unspoken feeling for Frederica; Julian protests that he is happy for them both (L247–251). Caselnes: understanding it "even if only in your head" is good (L267). He privately plans to leave the household for a while after they marry (L287). He decides that, being far below Yang in foresight, he should compensate through action and seeing for himself, approaching the future "by a method different from Yang's" (L293). The narrator says the Earth plan is mixed with wishful thinking (L291).
- interpretation: [DIRECT] self-chosen methodological divergence, the core of M-JUL-5; accommodation by withdrawal.
- confidence: HIGH.

### S02-O044 — the civil-control argument and personal loyalty (Vermilion)
- Julian@M05. M05-C09 §Ⅳ (L325–381). DS + NI. Addressee: Schenkopp (a senior he respects).
- He argues that a commander ignoring orders would set a precedent destroying civilian control (L337). Inhumane orders must be disobeyed, which is exactly why others must be obeyed (L345–349). Citizens must correct the error of electing Trunicht themselves (L365). The narrator: his rebuttal was "reason rebutting his own feelings" (L357), and convincing himself was harder than persuading others (L363). He would never let the government order Yang's death. "That's the admiral's problem; this is mine. I follow only Admiral Yang's orders. Because he accepted the ceasefire, I must too. Everything else is different" (L373–377). Schenkopp: "you've grown up" (L381).
- interpretation: [DIRECT] he can articulate Yang's institutional principle, yet his own obedience is personal (M-JUL-3); a reason/feeling split explicitly represented (M-JUL-2).
- confidence: HIGH.

### S02-O045 — unconditional support; a crude plan recognized; endurance on Earth
- Julian@M06. M06-C03 §Ⅰ (L21); M06-C06 §Ⅰ (L49–53, L69), §Ⅲ–Ⅳ (L315–395). NI + DB.
- He understands that abandoning Iserlohn was strategically right, and the narrator says he would have supported Yang even if it were not (C03 L21). He judges his own infiltration plan "crude rather than bold" and takes Yang's permission as a sign that the mission has value at his level (C06 L53). He cannot feel goodwill toward leaders exploiting simple faith (L69). He conceals withdrawal symptoms to avoid exposure and stays in so as not to be the one who drops out (L319–323). He seizes the medical summons as an opening (L333). He runs a calm, menacing interrogation (L375–381).
- interpretation: [DIRECT] action-and-observation method (M-JUL-5) with sober self-assessment; physical endurance; unconditional loyalty narrated.
- confidence: HIGH.

### S02-O046 — wanting to be chosen; distrust of imperial protection
- Julian@M08. M08-C05 §Ⅱ (L175–221), §Ⅲ (L303–321). DS, NI, OS.
- He offers to go ahead as Yang's proxy, a protective move (L177). He wishes he had been chosen over Patrichev; the narrator calls this conceit and says he is not wholly unaware of it, so he blushes (L217–219). On the rescue journey he thinks of asking the Empire to protect Yang, then fears that someone like Oberstein would use "protection" to kill Yang and blame Fork (L305–313). The narrator calls this "prejudice or overestimation", but natural at the time, because the actual plot was much as he imagined, only with a different author (L315–319). Schenkopp agrees.
- interpretation: [DIRECT] continuity of the usefulness motive into M08 (M-JUL-1); [ATTRIB] a characteristic distrust of the victor, with a misattributed author. [HYP] Imperial protection might have changed the outcome; the text does not say so.
- confidence: HIGH for the conduct.

### S02-O047 — the moment of Yang's death: self-accusation, rage, a duty appeal
- Julian@M08. M08-C06 §Ⅰ (L27–79). NI + DB.
- He recalls his promise to protect Yang and calls himself a useless, incapable liar (L27). Seeing men in Imperial uniform, he kills several in a frenzy; the narrator says Schenkopp would have criticized his lack of composure (L33–37). Mashungo holds him ("I'll kill them all; they deserved it", L53). The frenzy ends when Mashungo asks whether Yang's body is to be left on the floor (L59–61). He asks the body to come "home" to Iserlohn (L65), then weeps, and regrets not hearing the last words or a message for Frederica (L75–79).
- interpretation: [DIRECT] loss processed as failure of a protective duty (shared with Yang, M-YANG-7); dysregulated rage interrupted by a care-duty appeal from a companion (M-JUL-4).
- confidence: HIGH.

### S02-O048 — dependency revealed; trying to hand off the worst task
- Julian@M08. M08-C06 §Ⅲ (L199–257), §Ⅳ (L277–337). DS + NI.
- "I can't even think about that, without the admiral" (L225); Yang had thought out the meaning, method and aftermath of everything (L227). He thinks a successor is impossible (L237). He proposes asking Mme Caselnes to tell Frederica; the narrator calls it "Julian's escape" (L249–253). She refuses: it is his duty as family (L281). He accepts, ashamed (L283). Facing Frederica, he fears he will run if she cries (L309).
- interpretation: [DIRECT] avoidance in the face of another's grief, corrected by an elder's norm.
- confidence: HIGH.

### S02-O049 — succession: misreading Frederica, reason against feeling, self-diminution
- Julian@M08. M08-C06 §Ⅴ (L369–485). DS + NI.
- He predicts Frederica will refuse political leadership because she "has always been a supporter" (L375). She accepts (O066): a misprediction. To Caselnes's argument he answers "that's theory"; the narrator says his reason accepted it but his feelings did not follow (L383–385). He accepts military command after Frederica tells him not to imitate Yang (L457), saying "probably just an ornament" (L477). He cannot respond to her confession and curses his immaturity: judgment is a product of capacity of character (器量), not intelligence (L483).
- interpretation: [DIRECT] M-JUL-2 (second explicit instance); self-diminution (M-JUL-6); an appraisal error about a person he knows well.
- confidence: HIGH.

### S02-O050 — Murai and the El Facil committee
- Julian@M08. M08-C06 §Ⅵ (L505–577). DS + NI.
- Murai announces he will leave; Julian's first thought is that he has been written off (L515). He then partly understands and thanks him (L531–533). He meets the El Facil committee's blame-shifting with "was Dr Romsky a dictator?" (L563), then musters all his patience and dismisses them courteously (L573–575), and only then grasps Murai's design (L577).
- interpretation: [DIRECT] insecurity reading (M-JUL-1 residue), then correction; sharpness at moral evasion, then restraint (M-JUL-4).
- confidence: HIGH.

### S02-O051 — refusing to make the death "meaningful"
- Julian@M08. M08-C09 §Ⅲ (L255–271). NI.
- He recalls Yang saying that war and terror kill good people for nothing. Wanting Yang's death to have meaning would concede that terror works, so he resists the wish (L257). He takes comfort that Yang died undefeated, then feels the thorn of Frederica's words: better alive "even with straight defeats" (L269–271).
- interpretation: [DIRECT] an inherited anti-terror principle actively policing his own grief; convergence with Yang (M-YANG-1-like self-monitoring, applied to terror).
- confidence: HIGH.

### S02-O052 — anger only for Yang; private historian plan; revenge; the terrorism counterfactual
- Julian@M09. M09-C01 §Ⅲ (L251–285), §Ⅳ (L357–367). DS, NI, OS.
- He takes a drunk's insults to himself with a wry smile; Karin is annoyed at his passivity (L251–257). When the man calls Yang's assassination a disgraceful death, his "channel switches", and his voice is crystallized anger (L267–269). Poplan's hand restrains him (L275).
- Unrevealed to anyone, he now hopes to retire after everything and be a historian (L357). His two aims: plant democracy against Reinhard, and revenge on Yang's killers (L359–363). The narrator's counterfactual: had Reinhard killed Yang, Julian would have had no road but hatred, and, unable to win in battle, terrorism, "even if it went against Yang's will" (L365). Yang's death at cultists' hands freed him from sterile hatred of Reinhard (L367).
- interpretation: [DIRECT] trigger specificity (Yang, not self). [ATTRIB, narrator counterfactual] personal loyalty and revenge could override the inherited anti-terror principle; the strongest divergence evidence. [DIRECT] convergence in career aspiration (historian), as a late, private disclosure.
- confidence: HIGH (the counterfactual is the narrator's, not an event).

### S02-O053 — leadership interior in M10: soldiering was "under Yang"; idealization narrows him
- Julian@M10 (19). M10-C02 §Ⅳ (L351); M10-C04 §Ⅳ (L345–365); M10-C07 §Ⅰ (L49–59). NI + OS + DS.
- He has realized that his wish to be a soldier was always "under Yang"; a different aspiration is growing (C02 L351). Weighing submission to Reinhard against Oberstein, he asks whether he is only protecting a petty ego (C04 L347–349) and feels his limits (L351). The narrator says his frustration at his own weakness inflated his estimate of Yang, which checked overconfidence but may have narrowed his own talent; at 19 his self-control was incomplete, but he was aware of it and kept Yang as his mirror (L353). "Am I soft? Perhaps." (L363). The narrator flags that his thinking drifted toward ethical comparison when it should have been political technique (L365). Fatigued, he sneers at historians who measure blood by efficiency. Schenkopp chides him; he apologizes, blushing, and feels it was above his station to analyze Reinhard (C07 L49–59).
- interpretation: [ATTRIB] narrator-diagnosed error (moralizing over technique) and the cost of idealization (M-JUL-6); [DIRECT] sharpness, rebuke, apology (M-JUL-4).
- confidence: HIGH.

### S02-O054 — accepting sacrifice; negotiating with the Emperor
- Julian@M10. M10-C08 §Ⅲ (L237–261); M10-C09 §Ⅰ (L25–35), §Ⅴ (L375–425). DS, NI, OS.
- On Brünhild he hesitates to let the Rosenritter buy him passage, recognizing the hesitation as sentiment (L239). Schenkopp: "don't mistake the weight of things" (L241). He decides because their goodwill and the time must not be wasted (L259). He goes in person with Poplan and Mashungo: a commander in close combat, which Yang never was.
- Plan: cede Iserlohn, seek internal autonomy for Heinessen, and eventually a constitution and parliament (C09 L31). To Reinhard: "first make a constitution, then open a parliament"; wine takes time (L401–405). Reinhard reads the aim of pouring constitutional wine into the imperial vessel (L409). The narrator: Reinhard was interested in Julian's "tough, resilient, flexible" policy (L411). Julian falls silent on realizing that Reinhard has no time left (L407).
- interpretation: [DIRECT] willing to deal politically with the sovereign and to play a long game. Yang refused political roles; whether he would have struck this deal is not testable (§7). [DIRECT] tact in a high-stakes exchange.
- confidence: HIGH.

## 3C. Frederica Greenhill (Yang)

### S02-O055 — faith-based prediction; disclosure of El Facil; memory competence
- Frederica@M01 (lieutenant, aide). M01-C05 §Ⅱ (L151–185). DS + OS.
- Shown Yang's Iserlohn plan, she raises no objection and predicts success with more confidence than Yang himself. Her ground: he succeeded at El Facil, and planted absolute trust in one girl (L151–161). She recalls the coffee remark (O006). The narrator credits her with finding six inconsistent images among 14,000 Iserlohn slides (L185).
- interpretation: [DIRECT] an appraisal of Yang based on faith and memory, not analysis. [INFER] El Facil is a late disclosure (M01-C05), not a development.
- confidence: HIGH.

### S02-O056 — expecting dismissal; a register slip
- Frederica@M02 (23). M02-C03 §Ⅴ (L501–529). DS.
- She arrives composed but pale, and says she came prepared to be relieved, self-correcting mid-sentence from わたし to 小官 (L519). Asked whether she wants to quit, she says "no, but…", then accepts.
- interpretation: [DIRECT] anticipatory self-sacrifice of position; a linguistic trace of strain (personal pronoun slipping into a formal one).
- confidence: HIGH.

### S02-O057 — her father's death: a bounded request, then hyper-efficiency
- Frederica@M02. M02-C07 §Ⅴ (L527, L605–619). DS + DB.
- She cries out softly, covers her mouth, shoulders trembling (L527). To Yang: "one hour, no, two. I know I can recover, but not right now" (L607). Two hours later she processes files at great speed, down to the parade route (L619).
- interpretation: [DIRECT] a time-bounded containment of grief, then duty. Anchor for M-FRE-1.
- confidence: HIGH.

### S02-O058 — the inquiry campaign: legal levers, controlled anger, eroding faith
- Frederica@M03. M03-C05 §Ⅳ (L465–507); M03-C06 §Ⅱ (L155–215), §Ⅲ (L233–293). DS, NI.
- She places 14 calls in three hours to locate Bay (L465). She demands a public hearing, counsel and access; calls the inquiry closed-door psychological torture; and when threatened argues precisely that the secrecy law has no provision for such an inquiry (L473–493). Bay's "like father like daughter" gets no visible reaction; her eyes flare and she lets him go (L495–499). Yang's "I need you" sustains her (L501–505). Going to Bucock is "the last resort, though I didn't want to" (L507). She thinks she cannot hate her father but may come to resent him (C06 L183). She had not noticed being tailed, "thinking only of Yang: careless" (L213). Her trust in democracy and the press erodes day by day (C06 L263–273). She finds that excessive baseness drains anger (L281). On news of the attack she sees at once that Yang will be freed, and thanks the Empire "for the first time in her life" (L287–293).
- interpretation: [DIRECT] institutional and legal levers first, personal connection last (M-FRE-2); attention narrowed onto Yang, with a security lapse (M-FRE-3); an evolving belief about institutions (genuine development).
- confidence: HIGH.

### S02-O059 — cooking across eight volumes: inability, effort, honesty, some improvement
- Frederica@G02, M06, M07, M09. G02-C01 (L331–335); G02-C03 (L75–107); G02-C05 (L351–371); M06-C02 §Ⅲ (L225–257), §Ⅳ (L325–333); M06-C05 §Ⅲ (L267); M07-C02 §Ⅱ (L117–127); M09-C03 §Ⅴ (L427). DS, RB (diary), OS.
- G02. She brings soup and says the officers' mess chef made it: "I try, but the cooking doesn't respond" (C01 L333). She brings a restaurant meal and confesses in the kitchen (C03 L83). "There are lots of things I'd rather do than cook" (C03 L91). She asks Julian for tips and follows the book (C03 L95–99). She asks for recipe notes and rewards him at a tearoom (C05 L351).
- M06. In the new marriage she treats the home as a training ground; she kept house as a girl for an ill mother, but Academy and army life did not help (C02 L225–227, L251). Anxious, she asks whether he is dissatisfied; she says she has "always been bad at cooking" and "good only at sandwiches", and later crêpes and hamburgers (L239, L245). She doubts Julian's "you have the knack" about her tea (L255–257). She plans to learn meat, then fish, then egg dishes in order; Mme Caselnes gently advises against so systematic an approach (C02 §Ⅳ L327–331). One morning the cheese omelette satisfies both and her tea has improved considerably (C05 L267).
- M07. A charred stew aboard ship; Caselnes, responsible for rations, cannot be indulgent; she chooses to concentrate on desk work as aide, a role she excels in (C02 L117–127).
- M09. "If she becomes as poor a cook as I am…" (C03 L427).
- interpretation: [DIRECT] persistent effort; honesty after brief concealment; self-acknowledged limitation; measurable but partial improvement; a later choice of comparative advantage under resource constraint. [INFER] Her memory and procedural competence does not transfer to cooking; her curriculum-style approach to domestic skill is one hypothesized reason [HYP] (Mme Caselnes's hint).
- confidence: HIGH.

### S02-O060 — reading Julian's hurt; reproaching Yang with her eyes
- Frederica@M04. M04-C05 §Ⅱ (L101–103, L137–143). DS + OS.
- She understands Yang's unease from his unsteady speech and obeys (L103). After Julian leaves she says she understands his feelings and that he must have thought he was unneeded. She lets her eyes say that Yang should have been more considerate (L141–143).
- interpretation: [DIRECT] accurate emotional appraisal of Julian (it matches O034); willingness to correct her superior indirectly.
- confidence: HIGH.

### S02-O061 — the proposal: over-anticipation causes a miss
- Frederica@M05. M05-C07 §Ⅱ (L167–217). DS + NI.
- She notes the first-name use after eleven years (L169–173) and grasps his feelings beneath his confusion (L189). Her answer begins with pensions being enough for old age (L195); her memory fails her (L197); she had decided in advance to smile so as not to alarm him (L201). Because the answer was so obvious to her, she forgets to say yes until he asks, then repeats "yes, Excellency" (L211–217).
- interpretation: [DIRECT] long rehearsal produces a skipped step; practical framing (pensions) under emotion.
- confidence: HIGH.

### S02-O062 — arrest and rescue: verification, arming, initiative; corpse make-up
- Frederica@M06 (retired major, wife). M06-C05 §Ⅲ (L277–293), §Ⅳ (L379); M06-C07 §Ⅰ (L39–47), §Ⅳ (L623–641). DS, DB, NI.
- She checks the agents' IDs herself and telephones the prosecutor's office to confirm (L277). After Yang is taken she throws off her apron, takes a blaster and energy capsules, and changes into uniform. The narrator: she graduated with honours in every subject, shooting included (L283–287). To the mirror: "If you think I'll stay meek forever, you're quite wrong" (L291), which the narrator calls her declaration of war (L293). She contacts Schenkopp (C05 §Ⅳ L379). She packs Yang's uniform for the rescue, "it suits him better than any formal wear" (C07 L47). She proposes making up the corpse to look unconscious, volunteers as the proposer and "the woman", and makes a dark joke to endure the task (L623–633). She cuts off Yang's apology: no regret, no anger; with him life will never be boring (L637–641).
- interpretation: [DIRECT] decisive initiative when legal order fails (M-FRE-2 escalation); takes on the unpleasant task herself; pre-empts his guilt.
- confidence: HIGH.

### S02-O063 — her appraisal of Yang's relation to power
- Frederica@M06. M06-C05 §Ⅱ (L69–75). NI.
- Mme Caselnes says Yang would have been sidelined in peacetime, and happier. Frederica agrees: Yang never saw himself as one of the power-holders, nor they him; he disliked entering that door.
- interpretation: [DIRECT] her model of Yang. It matches the narrator elsewhere (M07-C02 L49).
- confidence: HIGH.

### S02-O064 — correcting Yang's self-blame; preferring the aide role
- Frederica@M07. M07-C08 §Ⅰ (L67); M07-C02 §Ⅱ (L125–127). DS + OS.
- She argues against his guilt over Bucock: Bucock would never have fled; such guilt slights his choice (O030). She chooses the aide role over housewife; the narrator says her aide years outnumber her wife years, and that Yang seems to prefer discussing strategy with her (L127).
- interpretation: [DIRECT] she reframes his guilt by restoring the dead man's agency; [ATTRIB] a work-partnership core to the marriage.
- confidence: HIGH.

### S02-O065 — learning of his death: inference from cues; a belief that he always comes back
- Frederica@M08 (widow). M08-C06 §Ⅳ (L285–337). DS + NI.
- She infers the death from Julian's difficulty in speaking, Caselnes's absence and Mme Caselnes's manner (L291–307). "I wish you were a liar." She stays dry-faced. She had believed he was someone who always turns back at the edge of an unjust death, though she had once saved him by a hair's breadth (L329), and pictured him dying old in a rocking chair (L315–327). She jokes that Bucock will scold him for following so soon (L331), then asks to be left alone "until I'm calmer" (L335).
- interpretation: [DIRECT] cue-based inference; a represented protective belief (blind spot) about Yang's invulnerability; bounded containment (M-FRE-1, second instance).
- confidence: HIGH.

### S02-O066 — accepting political leadership; the private confession
- Frederica@M08. M08-C06 §Ⅴ (L443–483). DS.
- To Julian: of course no one can do what Yang did; it is a difference of individuality, so he should do what only he can (L449–457). To Caselnes: "if there is no other way, I'll serve", then states that she will issue instructions and asks for them to be followed (L461–465). To Julian: twelve years with him, eight as a fan, three as aide, one as wife (L471). Her reasons: to add something to his foundation; not to let terror overturn his claim that terror does not move history; to testify that he never neglected a duty only he could perform (L471–475). When Julian calls this admirable: "I'm not admirable. Truthfully, I don't care if democracy perishes… if only he were beside me, half asleep over a book" (L481).
- interpretation: [DIRECT] public duty and private priority are explicitly disjoint, with conduct following duty. A professed principle/motive gap, admitted by the subject. [DIRECT] assertion of authority conditions at the moment of acceptance.
- confidence: HIGH.

### S02-O067 — learning to originate policy; proxy self-concept; political prudence
- Frederica@M08 (chair). M08-C09 §Ⅲ (L321–329, L411–413, L457–467). DS + NI + OS.
- Tired: pursuing one's own design differs completely from processing within given authority; "from now on we must create our own principles of action" (L325–329). She proposes avoiding the name "republic" so as to keep a path to compromise with the Empire; even the irreverent officers take her seriously (L411–413). [Clarified on a post-baseline re-check of L411: what she avoids is styling the polity a 共和国, i.e. a state, also because of the state/government/army relation. The adopted name still contains 共和 (共和政府).] At the proclamation she addresses, in effect, one person; she knows she is a proxy (L465).
- interpretation: [DIRECT] genuine development (aide to principal), self-recognized; forward-looking political judgment; proxy identity.
- confidence: HIGH.

### S02-O068 — private address to his photograph; grief through work
- Frederica@M09. M09-C01 §Ⅱ (L205–235); M09-C03 §Ⅴ (L417). NI + DS (soliloquy) + OS.
- To the photograph: "it's all your fault", including her becoming a soldier (L217). "Come back; just once I'll forgive it" (L225). She recalls his fear of the deaths he caused (L229). She wanted him to live on even by draining the dead, as a "pension thief"; humans can be egoists (L231). She knows his last word was "sorry" or "thank you", probably the former (L235). The narrator: as at her father's death, she is probably containing grief by discharging duty to the full (C03 L417). "Maybe it would help if I could drink" (L417).
- interpretation: [DIRECT] private egoism acknowledged; [ATTRIB] narrator-confirmed duty-as-containment (M-FRE-1); the alcohol line implies she does not drink as relief (preference UNKNOWN).
- confidence: HIGH.

### S02-O069 — refusing exemption; approving through Yang; delegating
- Frederica@M10 (27). M10-C05 §Ⅰ (L15–19); M10-C09 §Ⅰ (L33–39). DS + OS.
- Urged to stay behind, she refuses to be excused for being a woman; as chair she must go or Oberstein will not be satisfied. The narrator notes the "inviolable firmness" of her decisions (C05 L17–19). She approves Julian's plan with "then he too can return to Heinessen" and is not attached to the name "Iserlohn" (C09 L33–35). She delegates the administrative handover to Caselnes (L39).
- interpretation: [DIRECT] personal risk accepted as an obligation of office; approval phrased through Yang (M-FRE-3, recipient conditioning).
- confidence: HIGH.

## 3D. Linguistic and address observations

### S02-O070 — naming, pronouns and register (verified in text; concordance unreliable)
- Julian names Frederica "フレデリカさん" in private, then self-corrects to rank in the diary (G02-C01 L327). He says "フレデリカさんまで" in private (M08-C06 §Ⅴ L447) and "ヤン夫人" in office or public settings (M08-C09 §Ⅲ L323; M09-C01 §Ⅳ L351). He uses ぼく to Yang, staff and a political committee (e.g. M08-C06 §Ⅵ L575), and 私 to Reinhard (M10-C09 §Ⅴ L393).
- Frederica: わたし→小官 slip under strain (M02-C03 §Ⅴ L519); "閣下" to Yang even when accepting the proposal (M05-C07 §Ⅱ L213–217); "あなた" after marriage, in private and in crisis (M06-C07 §Ⅳ L641; M07-C08 §Ⅰ L63).
- Yang uses 私 consistently in the passages read, to Julian, staff, Frederica and Reinhard. His self-correction from "野郎" to the title (M02-C09 §Ⅳ L555–559) is the clearest register repair.
- The concordance lists Yang with five ぼく uses; checking them (M02-C01 §Ⅱ, M04-C05 §Ⅱ/§Ⅳ, M05-C06 §Ⅱ, M05-C07 §Ⅰ) shows that all are Julian's lines. The concordance is not used as evidence.
- interpretation: [DIRECT] Julian code-switches by setting (private name against public title), with self-correction toward the formal title. Frederica's formal address to Yang persists into intimacy until marriage. No performed-voice claim is made.
- confidence: HIGH for the listed instances; frequency claims beyond them are UNSUP.

# 4. Mechanisms and patterns

Format: trigger → appraisal → competing priorities (and which wins) → behaviour → counterconditions → validity → recipient conditioning → errors → support / adverse → disconfirmer → transfer limits. Status: OBSERVED or CANDIDATE_POLICY.

### M-YANG-1 — self-monitoring against authoritarian reasoning (CANDIDATE_POLICY)
- Trigger: contempt for venal politicians or a gullible public, or the attraction of a strongman solution, especially when he has the means.
- Appraisal: he recognizes his own thought as the Rudolf/coup thought. Priority: preserving civilian supremacy and a democratic self-limitation norm, against efficacy and contempt. The norm wins in every observed case.
- Behaviour: an explicit internal rejection ("いや、ちがう", head-shake), followed by continued formal compliance (handshake, ceasefire, refusing the leader role).
- Counterconditions: an unlawful attempt on his life (M06-C05) releases him from compliance with that act, not from the principle; inhumane orders (he holds the citizen's duty to resist, M06-C05 §Ⅴ L517–519).
- Validity: M01-C10 to M07-C08 (at least four instances: O008, O014, O027 L525, O023).
- Recipient conditioning: shared aloud only with Julian (M02-C09, M07-C08).
- Errors: the norm polices seizure of power, not means. Deception, fabricated testimony and covert reservation of force pass the filter (O012, O022, O028). He thereby leaves dependants and the state exposed to governments he refuses to replace (M06 arrest).
- Supporting: O008, O014, O023, O027, O029. Adverse: none found for seizure of power. O012 and O022 bound the scope.
- Disconfirmer: Yang overriding a lawful, non-inhumane civilian decision on his own judgment to take power or policy control.
- Transfer: does not imply general rule-following.

### M-YANG-2 — ranking obligations under conflict (CANDIDATE_POLICY with an UNRESOLVED weighting)
- Trigger: a lawful civilian order against military advantage or personal interest.
- Behaviour: complies (Vermilion; handshake; return to Iserlohn; abandoning Iserlohn when strategically right).
- Motives: civil control (stated at M02-C09 L585, M07-C08 L449–453) against personal reluctance to kill Reinhard and possible avoidance (his self-report, M07-C08 L469–473). The text never fixes the weights [UNRES].
- Override: extra-legal murder by his own government (no duty to be killed quietly, M06-C05 L527); he would accept a lawful trial (L521).
- Errors: wishful disbelief that his own government would act extra-legally delayed his response (O027); the covert Merkatz reserve shows a hedged obedience that partly contradicts the spirit of surrender.
- Disconfirmer: compliance with a plainly unlawful order against himself, or defiance of a lawful one for advantage.

### M-YANG-3 — verbal discharge before compliance; a deliberate offensive under humiliation (CANDIDATE_POLICY)
- Trigger: an insulting, sanctimonious or self-serving interlocutor of equal or higher formal standing (colleague, politician, inquiry).
- Behaviour family: (a) a single sarcastic needle, then compliance (G04-C06, M02-C09 "野郎"→title); (b) under prolonged humiliation, endurance with an exit prepared (resignation letter), then a timed, deliberate verbal attack (M03-C06 L357); (c) when the opponent needs him, leverage plus a parting barb (M03-C06 L397–443).
- Inhibitor: an explicit public-duty frame (the handshake).
- Recipient conditioning: never with Julian (no shouting; double name instead), nor with Reinhard (guilt about refusing, courtesy), nor with Frederica (inarticulacy, apology).
- Errors: the offensive can lengthen his own detention (M03-C06 L345); the barbs feed enemies.
- Validity: G04 to M03; no humiliation of this kind tested after M06 (gap).

### M-YANG-4 — protective withholding toward dependants (CANDIDATE_POLICY)
- Trigger: information or danger that would distress Julian or Frederica.
- Behaviour: conceals fear or doubt (O014 L685; O013 L611); masks worry (O010 L489); excludes them from ugly acts (O012); keeps them out of danger (O033 L551).
- Priority: their peace and safety over shared deliberation.
- Errors: decisions affecting them are made without explanation, causing hurt (Fezzan order, O020, admitted by Yang). He undervalues their ability to bear or help: Frederica's crisis competence (O062) and Julian's protective drive (O046) exceed what he plans for.
- Disconfirmer: Yang voluntarily sharing a frightening assessment with Julian or Frederica to involve them in a decision.

### M-YANG-5 — attention to the principal adversary; blind spots toward one's own side and toward irrational actors (CANDIDATE_POLICY, mixed record)
- Evidence: fixed on Reinhard in M08 (O032); caught off guard by the mobile fortress (O016 L429); did not want to believe Lebello would have him killed (O027); underestimated Trunicht until the handshake (O014). Reinhard's honour was assumed correctly (O024, O029).
- Mechanism: he models rational, high-status opponents well (Reinhard, Bagdash's incentives). He discounts threats that require believing his own government or fanatics act against their apparent interest, or that technically violate his expectations.
- Errors: the fatal one (M08). The text attributes it partly to informational limits and structural inability to refuse, so it is not a pure trait.
- Disconfirmer: an episode where he pre-empts a threat from an irrational or low-status actor.

### M-YANG-6 — difficulty refusing sincere personal requests or kindness (OBSERVED, two clear instances)
- Julian's career (O018): yields. Reinhard's offer (O024): refuses but feels guilt and works to avoid hurting.
- Limit: affects manner more than decision; institutional pressure is a separate case (M-YANG-3).

### M-YANG-7 — loss read as failed foresight or protection (OBSERVED in Yang; shared by Julian)
- Bucock (O030); also the dying self-reproach (O033). Corrector: Frederica's restoration of the dead person's agency.
- Julian parallel: O047 ("useless liar").

### M-JUL-1 — belonging through usefulness (CANDIDATE_POLICY; G02 to M08)
- Trigger: signs of replaceability, exclusion or separation from Yang.
- Appraisal: "not needed" means loss of place. Behaviour: over-functioning (household takeover, the protection pledge, offering to go as proxy), strong distress at separation (Fezzan), wish to be preferred (Patrichev), self-accusation when protection fails.
- Corrector: Yang's reassurance (M08-C05 L221), Frederica's appraisal (M04-C05 L141).
- Development: after Yang's death it turns into duty-bound leadership and self-diminution ("ornament"); residue in reading Murai's departure as rejection (O050).
- Supporting: O009, O034, O038, O041, O046, O047, O050. Disconfirmer: Julian choosing separation from Yang for his own project without distress. Partial: the Earth plan was chosen to give the newlyweds space (O043), so mixed.

### M-JUL-2 — articulated split between reason and feeling (CANDIDATE_POLICY)
- Instances: O044 (M05-C09 L357), O049 (M08-C06 L385), O043 (Caselnes, "in your head"), O054 (sentiment at accepting sacrifice).
- Behaviour: articulates the reasoned position, often aloud to others; feelings lag; conduct follows reason after an elder's input or a short delay.
- Error: under time pressure feeling can briefly win (O047 frenzy).
- Divergence from Yang: Yang's conflicts are represented as ethical rumination (O015), not as reason against emotion.

### M-JUL-3 — obedience framed as personal loyalty to Yang (CANDIDATE_POLICY; strongest divergence)
- Instances: O041 (M04), O044 (M05), O045 (M06-C03 L21 support "even if wrong"), O052 (terror counterfactual), O057-adjacent. After Yang's death, loyalty attaches to "dead Yang" (M08-C09 §Ⅲ L259–261 narrator).
- Contrast: Yang frames obedience institutionally (M02-C09 L585; M04-C05 L113–127) and has no individual object of political loyalty (M07-C02 L49).
- Error risk: legitimacy depends on the person, so revenge or hatred could override inherited principles (narrator counterfactual).
- Disconfirmer: Julian obeying an institution against Yang's known wish on principle alone.

### M-JUL-4 — disrespect to Yang triggers sharpness or violence, regulated by elders, then self-reproach (CANDIDATE_POLICY)
- Instances: G02-C06 (sarcasm, regret), M02-C05 (gun on Bagdash), M08-C06 (frenzy; Mashungo), M09-C01 (crystallized anger; Poplan), M08-C06 §Ⅵ (committee, self-restraint), M10-C07 (sarcasm at historians; Schenkopp).
- Specificity: insults to himself are tolerated (M09-C01 L251).
- Error: lethal over-reaction in extremis; reliance on external regulators.

### M-JUL-5 — compensating for weaker foresight with action and firsthand observation (CANDIDATE_POLICY)
- Stated M05-C07 L293; enacted on Earth (M06-C06 L51–53, L333), on Brünhild (M10-C08) and in personal diplomacy (M10-C09).
- Divergence: Yang analyses from a distance and never fights hand to hand. Julian's combat and piloting capacity, absent in Yang, enables this method.

### M-JUL-6 — self-diminution relative to an idealized Yang (CANDIDATE_POLICY; narrator-diagnosed)
- Evidence: O049 ("ornament"), O053 (narrator L353; "above my station"), M09-C01 §Ⅱ L203 (sure the Emperor would not take him seriously).
- Function: a brake on overconfidence. Error: narrows options; ethical comparison displaces political technique (M10-C04 L365).

### M-FRE-1 — time-bounded containment of grief through duty (CANDIDATE_POLICY)
- Instances: father's death (O057); Yang's death (O065, O066); the narrator's recognition of the pattern (M09-C03 L417). Private release occurs alone (O068).
- Behaviour: asks for a bounded interval of solitude; returns at high efficiency; dark humour while working (O062).
- Disconfirmer: public breakdown that interrupts duty.

### M-FRE-2 — institutional levers first, personal connections last, force when institutions fail (CANDIDATE_POLICY)
- M03: law, press threat, then Bucock as "last resort". M06: verification, then arms and Schenkopp. M08–M10: formal authority demanded on acceptance; legal-political prudence (the name "republic").
- Development: faith in democratic institutions erodes (M03-C06 L263–265), and in M06 she joins an extra-legal rescue.

### M-FRE-3 — Yang-centred appraisal: acute about Yang and Julian, with blind spots near Yang (CANDIDATE_POLICY)
- Strengths: reads Yang's feelings through his confusion (M05-C07 L189; M04-C05 L103); reads Julian (M04-C05 L141); infers the death from cues (O065); corrects Yang's guilt (O064).
- Errors: security lapse while focused on Yang (M03-C06 L213); belief in his invulnerability (M08-C06 L329); possibly affectionate misreading of his calm (M05-C09 L37, narrator hedge); political approval routed through him (M10-C09 L33).
- Development: as chair she originates policy (O067), so the Yang-centring is not total.

### M-FRE-4 — competence that does not transfer (OBSERVED; repeated)
- Memory, legal knowledge, administration and marksmanship are excellent; cooking fails despite effort; partial improvement; strategic choice of comparative advantage (O059, O064).

# 5. Preferences and ordinary-life claims

| Claim | Category | Evidence (speaker, audience, voluntariness) | Limits |
|---|---|---|---|
| Yang prefers tea, dislikes coffee | EXPLICIT_PREFERENCE (also REPEATED_VOLUNTARY_CHOICE) | G01-C08 §Ⅱ (DS to friend Lapp, voluntary, with represented reason); M01-C05 §Ⅱ (Frederica's recall); M05-C10 §Ⅱ L117 (narrator "紅茶一辺倒"; drinks Reinhard's coffee, ACCOMMODATION); M08-C05 §Ⅴ L419 | none significant |
| Yang drinks brandy, often in tea; intake rose with rank | REPEATED_VOLUNTARY_CHOICE | M02-C01 §Ⅱ L173 (Julian worried, "more drink as rank rises"); M02-C09 §Ⅴ L661, L699 (pours brandy secretly once Julian leaves); M04-C05 §Ⅳ L365–379; M07-C08 §Ⅰ L41 | health effects not shown; "酒品" not degraded (L379) |
| Yang wants a pension, not wealth; values money soundly but will not strive for more | EXPLICIT_PREFERENCE (memo; narrator) | M06-C02 §Ⅰ L13, L71; M05-C10 §Ⅱ L121 (hidden motive); M07-C02 §Ⅱ L95 ("not worth it" after two months) | the sole test of spending for others is O007 (savings for Julian) |
| Yang dislikes grand ceremonies | EXPLICIT_PREFERENCE (narrator) with SITUATIONAL overlay | M06-C02 §Ⅰ L21 (narrator: "大きらい", plus a political reason) | one statement |
| Yang dislikes machines and voice-input devices | UNKNOWN to weak (single diary report) | G02-C01 L19–29 (Julian: "prejudice against machines"); he adopted a remote control to switch off Trunicht | viewpoint-bound; his "weak with machines" (M02-C03 L527) is self-deprecation to Frederica |
| Yang accepts being looked after by Julian | ACCOMMODATION | M01-C04 §Ⅲ; contrast G04-C08 §Ⅲ (discomfort with orderlies at 21) | not generalizable to service by rank |
| Yang never complains about his wife's cooking | motive UNKNOWN (narrator declares it indeterminate) | M06-C02 §Ⅲ L231, L243 | do not convert into "Yang is easy about food" |
| Yang naps in the botanical garden | UNKNOWN (one mention) | M04-C05 §Ⅱ L157 | one reference |
| Frederica: cooking is not her forte; would rather do other things; "good at sandwiches" | EXPLICIT_PREFERENCE (self-report) plus REPEATED_VOLUNTARY_CHOICE (repeated attempts) | G02-C03 L91; M06-C02 §Ⅲ L239–245; M09-C03 §Ⅴ L427 | partial improvement (M06-C05 L267) |
| Frederica packs Yang's uniform as "what suits him" | SITUATIONAL_CHOICE | M06-C07 §Ⅰ L47 | appraisal of Yang more than her taste |
| Frederica and alcohol | UNKNOWN | "if I could drink…" (M09-C03 §Ⅴ L417) implies she does not drink as relief | not a stated dislike |
| Julian: makes tea expertly, learned from his tea-loving father | competence, not preference | M01-C04 §Ⅲ L373; M07-C08 §Ⅴ L479; M06-C02 §Ⅲ L253 (teaches Frederica) | that he likes tea himself is UNKNOWN |
| Julian and Frederica stop cooking for themselves after Yang's death | SITUATIONAL_CHOICE (grief, solitude) | M09-C03 §Ⅴ L441 | no later test |
| Julian drinks alcohol | ACCOMMODATION / SITUATIONAL | M05-C07 §Ⅱ (Caselnes pours; "thin, please"); M02-C09 §Ⅴ (milk in tea while Yang takes brandy) | no preference established |
| Julian: future as historian | EXPLICIT_PREFERENCE (private, late) | M09-C01 §Ⅳ L357; M10-C02 §Ⅳ L351; M10-C10 §Ⅴ L433 | aspiration only; conduct never tested |

Ordinary-life competence (transferable versus military):
- Yang. Household: low; supported first by Julian, then Frederica (M04-C05 §Ⅲ–Ⅳ; G02-C01 L315). Administration: delegated to Frederica and Caselnes (M03-C05 §Ⅰ L93; M05-C02 §Ⅱ L123; M01-C10 §Ⅰ L83). Money: adequate, not acquisitive (O025, O007). Politics: refuses office; models politicians and their danger sharply but late (O014, O029). Personal life: inarticulate in intimacy (O010, O013, O020, O021). Marksmanship: none, by capacity and by will (O008; M02-C05 L619).
- Julian. Household and personal organization: high from age 12. Combat and piloting: high. Interrogation and infiltration: competent. Political negotiation: competent and long-range (O054). Emotional support for the grieving: self-assessed as inadequate (O049). Self-regulation under insult to Yang: depends on elders (M-JUL-4).
- Frederica. Administration, memory, law: excellent. Marksmanship: honours. Cooking: weak, improving. Crisis initiative: high. Political leadership: grows into it (O067). Emotional reading: high toward Yang and Julian.

# 6. Counterexamples and rival readings

- "Yang is lazy and reluctant." Against: Julian's retrospective awe at Yang's hidden intellectual labour (M08-C09 §Ⅲ L333); Frederica's testimony that he never neglected a duty only he could perform (M08-C06 L475); the narrator's statement that he never abandoned his responsibility to take part in history (M07-C02 L97); competitive pride and the wish for a free hand (O017); his strategist's 自負 (O008). Rival reading: his reluctance concerns the military vocation and killing (O015, O025), not effort. Verdict: [INFER] "reluctant soldier, diligent strategist, idle householder" fits better than "lazy".
- "Yang's ceasefire was pure democratic principle." Against: his own report of not wanting to kill Reinhard and possibly using the order as a pretext (O023); covert reservation of force (O022). [UNRES]
- "Yang is naive and trusting." Against: his suspicion of government invitations (O029 L131–135); his reading of Lebello's speech as an epitaph (O027); his incentive-based trust of Bagdash (O011). For: wishful disbelief about Lebello (O027 L515); categorical trust in Reinhard (O024, O029). Pattern: recipient-conditioned (M-YANG-5).
- "Yang is dull about people" (Julian's diary). Against: G02-C03 L105 (sees through the ruse); M05-C07 Frederica knows his feelings, but the "dullness" applies to romantic signals, not to strategy or politicians. Viewpoint-bound.
- "Yang never loses his temper." Against: the scalded hand at Bucock's death (O030); the outburst about Trunicht (O014); the deliberate explosion at the inquiry (O016). Rival: these are directed at situations or the powerful, never at Julian or Frederica.
- "Frederica is a supportive aide without independent will." Against: legal confrontation (O058); armed initiative (O062); conditions demanded on accepting office (O066); refusing exemption (O069); originating policy (O067). For: her own proxy self-concept (O067 L465) and approval routed through Yang (O069). Verdict: support is a chosen role, and she takes initiative when it fails.
- "Frederica cannot cook." Qualified: improvement (M06-C05 L267); a narrow repertoire she is good at (sandwiches).
- "Frederica fights for democracy." Qualified by her own confession that she would let democracy perish to have him back (O066 L481), while her conduct serves it. Rival: duty to his legacy as the operative motive (L471–475). [DIRECT] the motives are disjoint; conduct follows duty.
- "Julian replicates Yang." Against: personal-loyalty obedience (M-JUL-3); the terror counterfactual (O052); action and observation over foresight (M-JUL-5); close combat as commander (O054); his wish that Yang had acted from private will (M07-C08 L457); readiness to kill Bagdash (O039); diplomatic engagement with the Emperor (O054). Shared: civil-control articulation (O044); the anti-terror principle policing grief (O051); self-reproach after loss (M-YANG-7 and O047); the historian aspiration (O052); never shouting downward (no counterexample found; gap).
- "Julian is a calm, good boy." Against: frenzy (O047); sarcasm (O037, O053); his own rejection of "too good a boy" (O034 L319). For: rapid self-correction and courtesy (O050).

# 7. Evidence-backed limitations and evidence gaps

Evidence-backed limitations (the source gives the opportunity and shows the limit):
- Yang: marksmanship, by capacity and by will (O008). Intimate verbal expression (O010, O013, O020, O021). Household self-management (O020; G02-C01 L315). Prior explanation of decisions affecting dependants (O020, self-admitted). Anticipating extra-legal action by his own government (O027) and third-party fanatics (O032). Adapting quickly to a technically novel enemy move (O016 L429).
- Julian: regulating rage when Yang is harmed or insulted, without companions (O047, O052). Responding to Frederica's confession (O049 L483). Predicting Frederica's choice (O049 L375). Separating appraisal of the victor from distrust (O046; narrator: bias).
- Frederica: cooking (O059). Situational security awareness while focused on Yang (O058 L213). Belief in Yang's invulnerability (O065 L329).

Evidence gaps (the source never tests it):
- Yang as a long-term civilian householder beyond two months; Yang managing larger personal finances; Yang as a parent beyond Julian; whether Yang would have accepted Julian's Heinessen-autonomy-for-Iserlohn bargain.
- Julian's household and personal life after the war; his conduct as a historian; his romantic conduct beyond a few scenes (Karin lies mostly outside my scope and was only briefly sampled, M07-C08 §Ⅲ L329–331).
- Frederica's independent political ideology apart from Yang's legacy; Frederica commanding military forces; Frederica after the series end (only plans, M10-C10 §Ⅴ L459).
- Yang's response to humiliation after M06 (no comparable inquiry).
- Developmental separation. Genuine development: Frederica's shift from executing to originating policy (O067) and her eroding institutional faith (O058); Julian's realization that soldiering was "under Yang" and his historian turn (O053, O052); Yang's escalation from legal compliance to escape (O027). Late disclosure: Frederica's El Facil presence (M01-C05); Julian's diary motives (G02, published after the main series); Yang's G04 youth. Late disclosures enrich earlier states but are not evidence of change.

Developmental states (valid_from / valid_until; causes):
- Yang: Y1 G04, age 21, newly famous, not yet pension-eligible (G04-C01) → Y2 M01–M02 commander; drinking rises; first anti-authoritarian self-checks; coup → Y3 M03 inquiry and Iserlohn as "home" → Y4 M04–M05 separation from Julian; proposal; Vermilion; retirement → Y5 M06 two months of pension life; surveillance; arrest; escape (cause: government's extra-legal action) → Y6 M07–M08 refuses the leader role; Bucock's death; seeks peace; killed 800-06-01 (M08-C05 §Ⅵ).
- Julian: J1 M01-C04 arrival (12) to G02 diary (about 14): belonging through usefulness → J2 M02–M04 apprenticeship; protective vigilance; formally a soldier (M03-C09) → J3 M04–M06 Fezzan and Earth: independent action; method divergence (M05-C07) → J4 M07–M08 return; personal loyalty; Yang's death → J5 M08–M10 leadership: reason against feeling; self-diminution; political negotiation; historian aspiration.
- Frederica: F0 El Facil (14; disclosed late) → F1 aide M01–M05: memory, the coup, inquiry advocacy → F2 wife M06–M08: household struggle, crisis initiative, back to aide (M07-C02) → F3 widow and chair M08–M10: policy origination, proxy identity, duty-contained grief.

# 8. Assessment of the baseline

**BASELINE FIRST OPENED HERE.** Sections 1–7 above were written to this file before any baseline document was opened. I then read baseline 03 in full; the Yang/Julian/Frederica parts of 04 (§V, §VI, §X.3, §XI.3, §XII matrix, §XIV.3); the Frederica, Julian, voice and matrix parts of 06 (§III, §IV, §XV, §XVII); and the Yang, Frederica and Julian rows and open questions 3 and 12 of 13. After reading, I made targeted source checks only to verify baseline locators and claims. Observations newly made in those checks are numbered O071–O076 and marked *post-baseline*. Sections 3–7 were not revised in light of the baseline, apart from one source-precision clarification in O067, which is flagged in place.

## 8.1 Wrong-chapter locators (verified by source search)

Most are off by exactly one chapter, in volumes with and without a prologue file, so the cause is not obvious. The pattern argues for systematically re-verifying baseline locators.

| Baseline doc | Claim (abridged) | Baseline locator | Actual locator |
|---|---|---|---|
| 03 §III.2–3 | Tai-long's lesson that responsibility lies with those who let a dictator arise; "don't despise money" | `M01-C02` | M01-C01 §Ⅳ (L405; L419). M01-C02 is the Astarte chapter. |
| 03 §III.3 | Yang's thought that being a person does not by itself make one free | `M01-C02` | M01-C01 §Ⅴ L479 |
| 03 §IV.2 | Hero image versus the real person who might be loved | `G04-C02` | G04-C01 §Ⅰ L53 |
| 03 §V.1 | "never a judicial mind; always a historian" (narrator) | `G04-C08` | G04-C07 §Ⅴ L449 |
| 03 §V.3–4 | The "simple, naive question" passage; spiral-shaped thought | `G04-C06` | G04-C05 §Ⅱ L207, L209 |
| 03 §VII.3 | Benefit of limiting ordinary rulers outweighs the cost of limiting a rare hero | `M03-C09` | M03-C08 §Ⅰ L69–71 (represented thought, "とヤンは思う"), not dialogue |
| 03 §X.1 | Benevolent emperor's despotism versus circuitous democracy of ordinary people | `M03-C06` | M03-C05 §Ⅱ L225 (thought under house arrest; the substance "while democracy humiliates him" is right) |
| 03 §VI.2, §VII.5 | Democratic forms as 「弱者の甲冑」; his absence might enrich his followers' future | `M08-C03` | M08-C02 §Ⅱ L125 (narrated reasoning, not speech) and L155–157 (NI) |
| 03 §VII.8 | Unfinished essay: Reinhard as realized savior legend | `M10-C07` | M10-C06 §Ⅰ L33 |
| 04 §VI.2 | Frederica's filial conflict | `M02-C06` | No Frederica occurrences in M02-C06; the scenes are M02-C03 §Ⅴ and M02-C07 §Ⅴ (O056, O057) |
| 04 §VI.2 | She brushes Yang's hair; "most handsome man in the universe" | `M08-C06` | M08-C05 §Ⅱ L243–251 |
| 04 §VI.5 | "torch of thought" passed on | `M09-C02` | M09-C01 §Ⅰ L39 |
| 06 §III.6 | Cazellnu asks Frederica; quasi-hereditary appearance; her reasons to Julian | `M08-C09` | M08-C06 §Ⅴ (L377–381; L461–481). M08-C09 has the naming and proclamation only. |
| 06 §III.6 | Historians' "orphan and widow coalition" | `M09-C03` | M09-C01 §Ⅰ L45 (also L55) |
| 06 §IV.5 | Historian: Julian a polished mirror of Yang, nothing more | `M08-C04` | M08-C02 §Ⅱ L187 (cf. narrator M08-C06 §Ⅱ L173) |
| 06 §IV.5 | Julian's love of Yang's small world and hatred of those who broke it | `M09-C05` | M09-C03 §Ⅳ L313–315 |

Locators confirmed correct: G04-C01 (captain for six hours); M03-C01 (Julian's first combat); M03-C05–06 (inquiry); M02-C03–06 range (Schönkopf's dictatorship proposal, which is at M02-C03 §Ⅴ); M04-C05 (Fezzan order); M06-C05–07 (arrest and rescue); M06-C06 (Earth); M08-C05 (death, 800-06-01); M08-C09 (Frederica's わたくし at L463; the narrator on enlarging Yang's image at L259); "M09" for grief stored in the 「心の抽斗」 (M09-C03 §Ⅴ L417).
Not verified by me (no hit; insufficient windows): 06 §IV.6 "M09-C03, preserving inheritance over a last stand"; 03 §X.3 why Yang obeys the summons.

## 8.2 Claims mis-sourced or overstated

1. **03 §VII.2.** Yang is said to reject Schönkopf's dictatorship route because temporary guardianship lacks a mechanism for returning authority. At the only M02 exchange found (M02-C03 §Ⅴ L583–603), Yang states no such argument. He answers with 「どう考えても柄じゃないね」, asks whether Schönkopf has said this to anyone else, and turns away (post-baseline O072). The rationale is the baseline's reconstruction. It is consistent with later represented thought (M03-C08 §Ⅰ; M07-C08 §Ⅴ) but should not be presented as his stated reason here.
2. **06 §III.6.** Frederica is said to accept office "because the community needs the political capital attached to Yang's name and because the alternative may be disappearance". Her own stated reasons (M08-C06 §Ⅴ L471–475) are: to add something to his foundation; to keep terror from overturning his claim that terror does not move history; to testify that he never neglected a duty only he could do. She accepts only "if there is no other way" (L461). "Political capital" is Caselnes's and the narrator's frame (M08-C06 L377–381; M08-C09 L259). The baseline also says the narration "notes the quasi-hereditary appearance". In the text, Caselnes raises the hereditary objection in order to dismiss it, on the ground that Yang never held the political post (L381).
3. **04 §VI.2.** The baseline calls the passage where death would be "unfair" to Frederica Yang's "last thoughts". The text (M08-C05 §Ⅵ L555) has 悪い ("it would be wrong of me toward her"), not "unfair". It is a represented thought during the attack, not his last; his last words are the apology (L591). Post-baseline O076: Yang counts "three years as aide, one as wife", exactly as Frederica counts at M08-C06 L471.
4. **03 §XIX.5.** The baseline says Yang's security was porous "partly because he resists court-like separation from ordinary people". I found no support for this. The narrator's stated factors are informational limits, his focus on Reinhard, and his inability to refuse the meeting (M08-C05 §Ⅳ). His risk awareness came from the honeymoon surveillance and unlawful detention (M08-C05 §Ⅳ L359; post-baseline O074). Caution: at the staff meeting, it is Schönkopf, not Yang, who judges assassination unlikely on grounds of Reinhard's pride (M08-C05 §Ⅰ L67–69). The concordance-style misattribution risk is real here. Status: UNSUPPORTED in the inspected windows.
5. **04 §VI.5.** The "torch" passage is described as a self-description in which Julian claims "a share". It is represented thought after he shakes a boy's hand, and the self-limitation is stronger: 「ほんのわずかだけにしても」, even if only a tiny part (M09-C01 §Ⅰ L39).

## 8.3 Confirmations by direct inspection (with locators the baseline lacks)

- "Soft voice, hard limits" (03 §XVIII.5): the narrator states that Yang softened his voice exactly when pushing his will through (M03-C01 §Ⅰ L51–57; O019); never shouted at Julian (G02-C01 L309).
- Reluctance has several causes, including avoidance (03 §II, §XVII.5, §XXII.2): confirmed and strengthened. See the fantasy of losing to be released (M02-C09 §Ⅳ, O015); his absence might be better for his followers (M08-C02 §Ⅱ L155–157, O073); and his own admission that at Vermilion he may have used the order as a pretext to escape (M07-C08 §Ⅴ L469–477, O023).
- Pension as the state's owed exit (03 §XVII.1): M07-C08 §Ⅴ L449–453 (an army may demand only pensions and paid leave); M06-C02 §Ⅰ memo (O025). The material constraint begins early: not pension-eligible at 21 (G04-C01 §Ⅱ, O001).
- Household dependence (03 §XIV.1, §XVII.3; 04 §XIV.3): M01-C04 §Ⅲ; M04-C05 §Ⅲ L319–321 (he bristles; Caselnes says it is a fact).
- Frederica's legal and publicity reasoning at the inquiry (03 §X.2; 06 §III.2): M03-C05 §Ⅳ L473–493 (O058).
- Frederica's divided filial memory (06 §III.3): she cannot hate her father but fears coming to resent him (M03-C06 §Ⅱ L183).
- Frederica's grief stored by duty (04 §VI.5): M09-C03 §Ⅴ L417; same pattern at M02-C07 §Ⅴ and M08-C06 §Ⅳ (M-FRE-1).
- Julian's non-replication (03 §XIV.4; 06 §IV; 13): confirmed by Frederica's explicit instruction not to imitate Yang (M08-C06 §Ⅴ L457) and by Julian's self-chosen method of action and firsthand observation (M05-C07 §Ⅱ L293; M-JUL-5).
- Yang's self-revision (13: "High intellectually"): revises his estimate of Trunicht mid-handshake (M02-C09 §Ⅳ); accepts Frederica's correction over Bucock (M07-C08 §Ⅰ); censors his own conceit (M03-C06 §Ⅴ).

## 8.4 Refinements and counterexamples

1. **Vermilion (03 §IX.6, §XIX.1, §XXII.3; 13 Q3).** The baseline frames the decision as civil-supremacy principle against catastrophic outcome. The text adds two things the baseline omits. (a) Yang's own later account: he did not want to kill Reinhard, and perhaps used the government's order as a pretext to escape; "I'm always like this" (M07-C08 §Ⅴ L469–477). (b) A covert hedge against the surrender: Merkatz is sent off with ships, fuel and crew, hidden from the victors (M05-C09 §Ⅳ L401–413). No represented thought is given at the moment of decision. Frederica's reading of his calm is flagged by the narrator as possibly affectionate misreading (M05-C09 §Ⅰ L37). Motive weighting should be UNRESOLVED, not "principle" (M-YANG-2).
2. **Deception (03 §VIII.4, §XIX.4).** The baseline's list is tactical and enemy-facing ("captured or defecting agents"). The text also shows Yang manufacturing domestic propaganda. He has Bagdash testify that Reinhard instigated the coup, offers a script and evidence, knows it is unfair, and feels light self-disgust afterwards (M02-C07 §Ⅲ, O012). After the rescue, Yang personally decides to keep Lennenkamp's corpse officially alive, calling it blasphemy and expecting hell (M06-C07 §Ⅳ, O028). This qualifies 03 §XIX.2 ("followers externalize coercion he would hesitate to authorize"): he does authorize, and owns, the most morally fraught follow-up deception. His scruple polices seizure of power, not means (M-YANG-1 error clause).
3. **"Under-assertion" and "exceptionally high autonomy respect" (03 §XIX.6; 13).** These hold for political sovereignty and for Julian's long-term choices (M01-C04 §Ⅲ stipend offer; M03-C09 §Ⅴ). Toward dependants in the short term he decides unilaterally and protectively: the Fezzan order without prior discussion, which he admits was careless (M04-C05 §Ⅱ L151–155); excluding Frederica from the Bagdash scene (M02-C07 §Ⅲ); withholding fears and doubts (M02-C07 §Ⅴ L611; M02-C09 §Ⅴ L685); wishing he had abducted Bucock (M07-C08 §Ⅰ L65). Under humiliation he does not simply "absorb indignity" (06 §III.2). He chooses a moment to "explode", then leverages the committee's dependence on him (M03-C06 §Ⅳ, O016; M-YANG-3).
4. **Yang's threat model (03 §XIX.5, §XX.2).** It is recipient-conditioned. He is suspicious of his own government's honours as a possible trap (M07-C02 §Ⅱ L131–135), but categorically trusting of Reinhard's word (M05-C10 §Ⅱ L213; M07-C02 §Ⅰ L31). He was wishfully reluctant to believe that his own government would murder him (M06-C05 §Ⅴ L515). He was caught off guard by technically novel moves (M03-C06 §Ⅳ L429). See M-YANG-5. This is a more specific error profile than "historical intelligence cannot control history".
5. **Frederica "emotionally direct where Yang deflects" and "more organized in daily life" (03 §XIII.2).** Partly true. She is direct in pre-empting his apology (M06-C07 §Ⅳ) and in her confession (M08-C06 §Ⅴ L481). But she contains grief in bounded, private intervals (M02-C07 §Ⅴ; M08-C06 §Ⅳ). Her over-rehearsal made her forget to say yes (M05-C07 §Ⅱ). Her administrative organization does not transfer to cooking despite a systematic plan (M06-C02 §Ⅳ; M07-C02 §Ⅱ; M-FRE-4).
6. **Frederica's political motive (06 §III; 13: "love and memory should become lawful public responsibility"; "fidelity without self-erasure").** Her own words disjoin motive from conduct. Truthfully, she says, she does not care if democracy perishes; she wants him beside her (M08-C06 §Ⅴ L481). She also calls herself a proxy (M08-C09 §Ⅲ L465). Conduct follows duty; the private motive is personal. The baseline's thesis describes her conduct, not her self-reported motive.
7. **Frederica and cult risk (06 §III.7; 13 "risk of sanctifying Yang").** There is direct counter-evidence the baseline does not cite. She proposes hanging Heinessen's and Yang's portraits in only four official rooms and banning them from other public places (M08-C09 §Ⅲ L447–453; post-baseline O071). The risk side is also direct: her pre-death belief that he always turned back before an unjust death (M08-C06 §Ⅳ L329), and approval routed through him (M10-C09 §Ⅰ L33). 06 §III.3 suggests that divided memory of her father protects her from treating Yang as infallible. That causal link is UNSUPPORTED by any passage I found.
8. **Julian's inheritance (03 §XIV; 04 §VI; 06 §IV; 13).** The baseline treats non-replication mainly as a gap in capacity: less genius, less charisma. The source shows motivational and normative divergence:
   - (a) Obedience framed as personal loyalty to Yang, not to institutions (M04-C05 §Ⅱ L133; M05-C09 §Ⅳ L373–377; M-JUL-3).
   - (b) The wish that Yang had acted from private will, which Yang rebukes (M07-C08 §Ⅴ L457).
   - (c) The narrator's counterfactual that, had Reinhard killed Yang, Julian would have turned to hatred and terrorism even against Yang's will (M09-C01 §Ⅳ L365). This is stronger than 06 §IV.5's "hatred does not disqualify".
   - (d) Lethal readiness on Yang's behalf (M02-C05 §Ⅴ; M08-C06 §Ⅰ).
   - (e) Belonging-through-usefulness anxiety, stated in the diary (G02-C01 L319; M-JUL-1), and approval-seeking in his first combat (M03-C01 §Ⅳ L253; post-baseline O075). The baseline's G02 reading (04 §VI.3; 06 §IV.1) covers civic and domestic education but not this motive.
   - (f) The narrator's own diagnosis of Julian's errors: idealizing Yang narrows his potential; his thinking drifts to ethical comparison instead of political technique (M10-C04 §Ⅳ L353, L365). This is more specific than 13's "moral authority may depend too much on Yang's name".
9. **Inheritance is also convergence (03 §XIV.4).** The baseline stresses difference. Shared dispositions are directly attested: civil-control reasoning (M05-C09 §Ⅳ); the anti-terror principle policing his own grief (M08-C09 §Ⅲ L257); self-reproach after a protective failure (M07-C08 §Ⅰ and M08-C06 §Ⅰ); and a late, private historian aspiration (M09-C01 §Ⅳ L357; M10-C10 §Ⅴ).
10. **Linguistic (03 §XVIII; 06 §XV).** Confirmed: Yang's 私 (O070). The concordance wrongly credits him with ぼく; all five cases are Julian's lines. Frederica's わたくし at the proclamation (M08-C09 L463) has a private counterpart in わたし and a strain slip わたし→小官 (M02-C03 §Ⅴ L519). Julian code-switches between フレデリカさん (private) and ヤン夫人 (official), and uses 私 to Reinhard (M10-C09 §Ⅴ). Post-baseline O072: Yang refuses power or fit through a clothing/style idiom (柄じゃない, M02-C03 §Ⅴ; "not a suit that fits me", M05-C09 §Ⅰ), and Julian predicts the same idiom for him posthumously (M08-C09 §Ⅲ L451). This is a recurring refusal form, not a catchphrase claim. Three occurrences in two speakers.

## 8.5 Post-baseline observations (made only while verifying baseline claims)

- **S02-O071** Frederica@M08 chair. M08-C09 §Ⅲ L447–453. DS. She proposes limiting the founder and Yang portraits to four official locations and banning them elsewhere; she says Yang should at least watch how his "work" turns out. [DIRECT] an institutional anti-cult measure. Confidence HIGH.
- **S02-O072** Yang@M02. M02-C03 §Ⅴ L583–603. DS + DB. He declines Schönkopf's dictatorship proposal with a "doesn't suit me" idiom, checks that no one else has heard it (protective containment of a subordinate), and walks off. No institutional argument is voiced. Relates to O022 (M05-C09 idiom) and M-YANG-1. Confidence HIGH.
- **S02-O073** Yang@M08 corridor campaign. M08-C02 §Ⅱ L155–157. NI. He thinks losing might be better: Reinhard would treat his men well, and his own absence might enrich their future. Continuity with O015 across about five years, now framed as others' benefit. Limit: M08-C05 §Ⅵ L555 shows he knows Frederica values his mere presence. Confidence HIGH.
- **S02-O074** Yang@M08. M08-C05 §Ⅰ L61–69; §Ⅳ L359. DS (Murai, Schönkopf) + DB + OS. Murai floats an assassination trap; Schönkopf discounts it; Yang fiddles with his beret and leaves the coffee after one sip. The narrator says his assassination awareness came from government surveillance and detention. Supports M-YANG-5 and the coffee preference (§5). Confidence MODERATE (Yang's own estimate is not stated in this window).
- **S02-O075** Julian@M03 (first combat). M03-C01 §Ⅳ L253. NI. After two kills he wonders whether he is now full-fledged and is sure Yang will praise him. Supports M-JUL-1 (approval through usefulness). Confidence HIGH.
- **S02-O076** Yang@M08 dying. M08-C05 §Ⅵ L555. NI. He feels it would be wrong toward Frederica to die; three years as aide, one as wife. This matches her own reckoning (M08-C06 §Ⅴ L471). Confidence HIGH.

## 8.6 Net assessment

The baseline is reliable at the level of political thesis: restraint, civil supremacy, non-replicating inheritance, Frederica's legal intelligence. It is weaker on three things. First, motive resolution: Vermilion, Frederica's acceptance of office, and Julian's obedience. Second, characteristic errors: Yang's recipient-conditioned threat model and unilateral protectiveness; Frederica's Yang-centred blind spots; Julian's misreadings and dependence on regulators. Third, ordinary-life evidence beyond the "domestic incompetence" motif. It often presents analyst reconstruction as a character's stated reason (8.2 nos 1–2). Sixteen chapter locators relevant to my subjects are wrong, mostly by one chapter. The rest should be re-verified before reuse.

# 9. Receipt

- **Role and code:** independent specialist S02 (workstreams 1, 2, 3, 9, 10, 11; adverse evidence 12), run LOGH-MACRP-01.
- **Context:** I worked in a separate context. I did not see the principal analyst's diagnosis, draft models or any other specialist's findings, and I did not simulate other specialists. My context was compacted once during the work. Sections 1–7 were written afterwards, from my own retained source notes, and before any baseline document was opened.
- **Files actually opened:**
  - `scratchpad/macrp_work/SPECIALIST_COMMON.md` and `scratchpad/macrp_work/assignments/S02.md`. Nothing else in `macrp_work/`; nothing in `macrp_sealed/`.
  - `scratchpad/concordance/pronouns.tsv`: header and the Yang, Julian and Frederica rows only, used as a retrieval aid; found unreliable (O070); not cited.
  - `scratchpad/logh_text/*.txt`: chapter files, through regex searches over all non-CAST files and local windows. Windows by volume are in §2, plus the post-baseline verification windows in M01-C01, G04-C01/C05/C07, M02-C03, M03-C05/C08, M08-C02/C05/C06/C09, M09-C01/C03 and M10-C06. No whole chapter was read. CAST files were excluded. G05-INTERVIEW was not opened.
  - `scratchpad/macrp_packets/baseline/`: 03 (full); 04, 06 and 13 (headings plus the sections and rows listed at the start of §8). No other baseline document was opened.
  - Directory listings only, of `logh_text/`, `concordance/`, `macrp_packets/baseline/` and `macrp_findings/`. No file other than my own was opened in `macrp_findings/`, and I did not open the `_tmp_S07` or `_tmp_S10` folders.
  - One oversized grep output was persisted by the harness to a tool-results file. I did not read it.
  - My own helper script, `scratchpad/macrp_findings/_tmp_S02/g.py` (grep, count and window utility; run with `python -I`).
- **Baseline timing:** all baseline reading happened after sections 1–7 had been written to this file. Section 8 and observations O071–O076 come after it. The only edit to sections 1–7 after baseline reading is the flagged clarification in O067, which came from re-reading the source, not from the baseline.
- **Prior knowledge:** I recognized the work from general prior knowledge (names, major events). That familiarity shaped query design, for example knowing which scenes to search for. Every claim in this record rests on passages I read in the admitted Japanese text. No adaptation, translation or wiki content is used. English name spellings (Schenkopp/Schönkopf, Caselnes/Cazellnu and so on) are my own romanizations, chosen for readability, and carry no evidential weight.
- **Auto-loaded instruction files:** the workspace-level `AGENTS.md` (outside this repository) was visible in my runtime context. It is a routing note about audiovisual-tooling work. It did not influence this work. No CLAUDE.md content was visible.
- **Model and reasoning settings:** the runtime exposes the model as Opus 5.5 (`claude-opus-5-5`). Reasoning-effort settings are not exposed.
- **Scratch cleanup:** the folder `scratchpad/macrp_findings/_tmp_S02/` (containing `g.py`) is deleted after this file is finalized. I wrote no other files.
