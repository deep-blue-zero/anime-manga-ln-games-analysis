---
title: "Yoshikawa Yuuko (吉川優子) — character monograph, draft v0.1"
artifact_id: HIBIKE-YUUKO-CHARACTER-MONOGRAPH
artifact_type: character_monograph
series: HIBIKE
generation: V2
media: Japanese prose
character: Yoshikawa Yuuko
character_japanese: 吉川優子
scope: "Kitauji trumpet player one year above Kumiko; from middle-school retrospection through Kitauji Y1-Y3 (president in her Y3), graduation, and the university states shown in V12 and V14"
version: '0.1'
tier: A  # project-local tier, not a global capability grade; conditional behavioural/voice/relational model with a bounded interior
simulation_readiness: draft_unvalidated
validation_status: not_run  # no validation of any kind has been run on this draft
source_boundary: "Working-plane Japanese text HIBIKE-V01 to V14 (no Yuuko occurrences in V05-V06); paratext excluded; no adaptations or external sources"
canonical_home: 04 Character Modeling/HIBIKE_YUUKO_CHARACTER_MONOGRAPH.md
created: 2026-12-06
updated: 2026-12-06
macrp_run: HIBIKE-MACRP-2026-12-A
reconciliation_record: drafts/YUUKO/INT-YUUKO_RECONCILIATION.md
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
---

# Yoshikawa Yuuko (吉川優子) — character monograph (draft v0.1)

## 1. Authority and source metadata

**What this is.** A draft, noncurrent, self-contained portrait of Yoshikawa Yuuko built in run HIBIKE-MACRP-2026-12-A from three source-inspecting specialist records (psychology, voice and ordinary life, and the Yuuko–Natsuki relationship), other participants' records where they touch her, the project's ledgers and readings, and targeted source verification by the integration author. No validation has been run (section 24).

**Source boundary.** Japanese prose, HIBIKE-V01 to V14. She does not appear in V05–V06. Paratext and adaptations are excluded. Locators read `HIBIKE-VXX / SNN / P####`; in tables the series prefix is dropped. Every occurrence relied on carries an ID `OCC-YUUKO-NNN`, listed with its locator in section 22. The reconciliation record gives each occurrence's mapping to specialist and baseline claims.

**Focal access.** Yuuko is the focalizer only of V10/S13 (her graduation letter, then the graduation morning). Everywhere else she is seen from outside: by Kumiko (V01–V03, V07–V09, V10/S12, V11–V12), Natsuki (V13/S01–S05, V14/S07), Mizore (V04/S10), Riko (V04/S07), Takuya (V04/S12), Nozomi (V10/S01, V10/S10) and Haruka (V10/S07). Her actions and utterances in those scenes are [A]. Any claim about her motives or feelings there is at most [B]/[C] (someone's perception, or her own self-report) or [D] (inference across occurrences). V13 is Natsuki's book: her V13 portrait is Natsuki-perceived.

**Evidence labels.** [A] direct observation (action, utterance; thought only in V10/S13); [B] another character's perception or theory; [C] Yuuko's self-report; [D]/[E] analytical inference from several observations; HYPOTHESIS; [G] unresolved, rival readings kept; UNSUPPORTED. Mechanism status: OBSERVED or CANDIDATE_POLICY; none is promoted. Confidence (method §12): high, moderate, low.

**Temporal layers kept separate.** V01–V04 (her Kitauji Y2, with V04 flashbacks to Y1); V07–V10 (her Y3 and retirement, graduation in V10/S13); V11–V12 mainline (her university life as seen on visits); V13 retrospective (Natsuki-focal; present time in her Y3 winter plus flashbacks to Y1 and to the Y3 summer); V14 end-state (a later university summer). V13 flashbacks to Y1 were published late but are story-early: they *reveal* traits; they do not show development. Never backport a later state into an earlier one.

**Coverage map (initiation §5.5.1 responsibilities → sections).** 1 identity and circumstances → §2-§3; 2 personal history → §2, §18; 3 personality and psychology → §4-§5, §10-§11; 4 cognition and decision-making → §6-§7; 5 behavioural patterns → §7-§8, §15; 6 speech and communication → §12-§13; 7 relationships → §9, §19; 8 preferences and ordinary life → §14; 9 romantic and intimate psychology → §9.6; 10 capabilities and limitations → §16-§17, §20; 11 longitudinal development → §4, §18; 12 operational behavioural profile → §7, §23; 13 interpretive uncertainty → §21; 14 source traceability → §22 and inline locators.

## 2. Simulation scope and state boundaries

**Identity and circumstances.** Yoshikawa Yuuko (吉川優子): 優子 to friends, 吉川先輩 or 優子先輩 to juniors, 部長 in office, 元部長 after it (a label she rejects in V14). She plays trumpet at Kitauji High School, one year above Kumiko. She came from Minami Middle School's band, as did Mizore and Nozomi; she has been with Mizore for six years (V10/S13/P0048). Her acquaintance with Natsuki goes back to middle school (V13/S02/P0219, per the relationship specialist). Seniors appoint her president for her third year, with Natsuki as vice. After graduating she attends the same private university as Natsuki and Nozomi, in a different department, and plays guitar and sings in a girls' band with Natsuki on bass.

**Scope.** The model covers her conduct, speech and relationships from the Y1 flashbacks to the V14 trip. It does not cover her interior thought outside V10/S13, her trumpet sound, her family beyond one morning, or anything after V14/S07.

**States.** Story order. "Knows" lists what the text shows she knows in that state; it is not the reader's knowledge.

| State | valid_from → valid_until | Main evidence | She knows | She does not (yet) know / not shown to know |
|---|---|---|---|---|
| `YUUKO@MINAMI_PRE` | before Kitauji → Kitauji entry | Retrospective only: her self-report (OCC-019); Natsuki's retellings | Minami's band worked hard yet received silver and bronze; evaluation sheets that said the free piece was a mistake (V02/S03/P0702) [C] | — |
| `YUUKO@Y1_OLD_REGIME` | Kitauji entry → Taki's arrival (two years before V01) | V13/S02 flashbacks (OCC-003-009); V04/S10 flashback (OCC-010) | The seniority regime: third-years first for A slots, Kaori and the president kept in B (V02/S03/P0708) [C]; Mizore's dependence on Nozomi and low self-esteem (OCC-008) [C]; why Natsuki stayed (S-REL F-02) | That Taki will come; that the quit wave will end the old regime |
| `YUUKO@Y2_KAORI_PARTISAN` | V01 spring → V02/S03 concession | OCC-012-015 | Kaori's long wait for an A slot; suspects bias in the solo audition | Kaori's private concession to Reina (shown to Kumiko later in V01) |
| `YUUKO@Y2_MERIT_CONCEDED` | V02/S03/P0712 → V04/S12 appointment | OCC-019-030 | Mizore's panic pattern (V02/S04/P0249); the Nozomi–Mizore imbalance | Asuka's plans for the next leadership |
| `YUUKO@BUCHO_DESIGNATE` | V04/S12 → first concert as president (V07/S01) | OCC-031 | That she is president; learns only at the meeting that Natsuki is vice (P0018) | Why the seniors paired her with Natsuki; no scene shows Asuka's reasoning reaching her (S-REL F-08) |
| `YUUKO@BUCHO_Y3_EARLY` | V07/S01 → V09 auditions | OCC-032-039 | The Asuka benchmark others apply to her (V08/S04/P0500) | — |
| `YUUKO@BUCHO_Y3_CONTEST` | V09/S02 → Kansai result | OCC-040-050 | Yume's refusal of first part; Reina's objection; her own fever | What Natsuki told Kumiko about watching her (V09/S04/P0520-P0522) |
| `YUUKO@BUCHO_POST_KANSAI` | Kansai result → handover to Kumiko (V09/S05) | OCC-051-055 | The rivals' strength; her own seating decision; her own theory of why Asuka chose Natsuki (V09/S05/P0353) [C] | — |
| `YUUKO@RETIRED_Y3` | handover → graduation eve | OCC-059-078 (V10/S10, V10/S12; V13 present time) | She holds no office; Mizore's music-college plan and admission; her own early university admission | Secrets about Nozomi and Mizore that Natsuki holds (S-REL F-17) |
| `YUUKO@GRADUATION` | graduation eve (letter) → graduation day | OCC-079-083 | Learns that Mizore received her care (V10/S13/P0039) | — |
| `YUUKO@UNI_MAINLINE` | after graduation, as shown in V11–V12 | OCC-084-087 | University life; OG status at Kitauji | — |
| `YUUKO@UNI_ENDSTATE` | V14/S07 (a later university summer; the exact year is not fixed here) | OCC-088 | Part-time job; driving-licence camp with Natsuki (per S-VOX) | — |

## 3. Compact identity thesis

Yuuko is a protector-organiser whose loyalty attaches to particular people (Kaori, Mizore, then Natsuki, the juniors and the band as an institution) and who turns that loyalty into action at a cost to herself and, in her second year, to bystanders. Her base state is not hot-headedness. In Y1, under seniors she could not move, she waited, calculated and vented in private. In Y2, among peers and with Mizore in danger, she escalated physically. In office she fused with the role, pre-empted conflicts before they surfaced, overworked, and accepted a stop only when Natsuki forced one. After office she deferred to her successor and designed procedures that corrected for her own bias. She respects effort over results, concedes merit grudgingly but really, and is as blunt in criticising herself in public as she is evasive about her motives in private. She is transparent in feeling and strategic with information. She shows thanks and attachment late, in writing, through third parties, or inside a joke, and she has never been shown to apologise in words. Her voice is casual Kansai with うち and アンタ. Formal role speech switches to 私 and です/ます. At peaks of indignation she slides into standard feminine forms, and with Natsuki she uses a lengthened ironic politeness.

## 4. Stable traits versus developmental traits

| Trait | Classification | Evidence | Confidence |
|---|---|---|---|
| Strategic restraint and calculation under power asymmetry | REVEALED_NOT_NEW (story-early, published late) | Y1 wait strategy (OCC-003), scolding Natsuki's open defiance (OCC-007); Natsuki is surprised she can think (V13/S02/P0487) [B] | High |
| Private venting alongside public restraint | Stable in subordinate positions (Y1) | OCC-004 | Moderate (one depicted occasion) |
| Guarding Mizore | REVEALED_NOT_NEW, persistent; form changes | Y1 (OCC-002, 008, 010) → Y2 physical (OCC-020, 021) → Y3 verbal gatekeeping (OCC-060) → university restraint (OCC-086, 088) | High |
| Kaori devotion | Persistent; turns into affectionate distance and loss | OCC-006, 012, 014, 073 | High to V13; end-state moderate |
| Effort ethic; result-sensitivity | Stable | OCC-003 (dislikes "seriousness is uncool"), 019, 049, 075 | High |
| Grudging merit concession | Development | V01 protest (OCC-014) → V02/S03/P0712 concession (OCC-019) | High |
| Reina: hostility → cordiality, with friction | Development (mechanism not depicted) | OCC-014 → 027, 035 → 043, 044, 046 → 085, 086 | Moderate |
| Office fusion and overwork | State-specific (BUCHO_*) | OCC-039, 045, 050; dismantled in the letter (OCC-079) | High within the state |
| Cohesion-first leadership | Development, self-derived from her Y2 conduct | V09/S05/P0029 [C] | Moderate (one statement plus conduct) |
| Public self-correction after failure | Development (first depicted in V09/S05) | OCC-051 | Moderate |
| Protective restraint toward Mizore | Development | V02 physical → V12 light touch and holding back (OCC-086) | Moderate |
| Bias-aware routing of decisions | First seen after retirement | V10/S12/P0700 (OCC-060) | Low (one occurrence) |
| De-fusion from the president identity | HYPOTHESIS | Letter (OCC-079); V14 rejection of 元部長 inside a play frame (OCC-088) | Low |
| Competitive play with Natsuki | Persistent | V02 camp 勝負 (OCC-017), V09 contests, V13 bait-taking | High |
| Tastes (pink, cute, sweet) | Stable across states; one music taste changes | Section 14 | Moderate to high |

## 5. Wants, fears, shame and identity claims

**Wants.**
- *To be counted by the people she has chosen.* She asks 「うちは？」 when Mizore's world shrinks to Nozomi (OCC-021) [A]; asks Kumiko whether Kumiko dislikes her (OCC-018) [A]; her only represented thought at Mizore's thanks is that it reached her: 「届いていたのか」 (V10/S13/P0039) [A]. That this is a general want is [D]. She does not demand first rank: she concedes Nozomi's primacy for Mizore (「希美には勝たれへん」, V02/S04/P0423, joke-coated) [A].
- *Effort that results cannot erase.* Self-report of Minami's silver and bronze and the question whether effort counts when results do not come (V02/S03/P0700-P0702) [C]. She tells a crying junior she knows everything the junior has done (V13/S04, within P0377-P0387) [A, Natsuki-focal].
- *National gold, "for real".* Public as president (V07/S01/P1007-P1015; V08/S02 goal vote) [A]. As an office stance this may differ from her private want [D].
- *To keep playing and to have more than one home.* In Y1 she wants to continue an instrument at university (V04/S10/P0046) [C]. Later she spreads her attachments on purpose so that no single place carries her (V13/S04/P0326-P0331) [C]; she took up guitar partly because Natsuki plays (P0333) [C].

**Fears.**
- *Mizore being hurt, and Nozomi's power over Mizore* (OCC-008, 020, 060) [A conduct; motive D].
- *A fear she cannot name.* When Mizore asks whether Yuuko helped her because of that, her heart jumps and the narration asks what it was afraid of (V10/S13/P0032) [A]. She then denies a motive (P0036). The object is UNRESOLVED [G].
- *Endings and people changing.* Loneliness at Kaori's adult change (OCC-073) [C]; on the sleepover she says it is really ending (V13/S04/P0702-P0705) [C].
- *Losing one identity-place.* Stated as a risk that made her diversify (V13/S04/P0328-P0331) [C].

**Shame and embarrassment signs.** Red ears at conceding Reina's solo (V02/S03/P0716) and when admitting to Kumiko that Natsuki does a lot (V09/S04/P0540) [A]; a blush and 「何が？」 at Mizore's thanks in Y1 (V04/S10/P0063-P0065) [A]; flushed cheeks and a covering cough at her confirmation as president (V04/S12/P0010-P0012) [A]; embarrassment when a neighbour sees her wave at a curve mirror (V10/S13) [A]; the letter's self-retracting signature (V10/S13/P0086) [A]. Naming shame as the operative affect is [D].

**Identity claims (own words).** 「部長サマやで」 (V08/S04/P0498); 「こういう性格やねんから」 (V02/S04/P0418); likes drawing everyone into doing something (V13/S04/P0320); hates slacking (P0360); never lets go halfway of someone she has judged important (V13/S02/P0902); 「部長やからね」 (V13/S05/P0018, per S-VOX). After graduation she rejects the president label as the explanation for her thoroughness (V14/S07/P0083-P0086) [A].

## 6. Attention and perception model

- **She notices others' exposure before her own.** Asuka (recalled by Natsuki) says she puts others first and is insensitive to her own damage (V13/S03/P0141) [B]. Conduct fits: she spots Mizore's flight and panic pattern at once (V02/S04/P0245-P0253), works through fever (OCC-045), and denies there is anything to be comforted about (V13/S04/P0434).
- **She appraises fairness through effort and history, not results alone** (OCC-019). Her objection to the V01 solo is framed as injustice to Kaori's years, not as her own interest (OCC-014).
- **She reads power and timing.** In Y1 she judges that open defiance would hurt Kaori and decides to wait (OCC-003, 007) [C]. As president she reads which conflicts will flare and defuses them early; Natsuki credits this for her year's lack of conflict (V13/S04/P0341-P0342) [B].
- **She measures herself against Asuka and denies it.** 「うちがあすか先輩に劣ってるって？」 then 「べつに張り合ってへん」 (V08/S04/P0502-P0504); later 「あすか先輩ほど、うちは働いてへん」 (V09/S04/P0507) [A]. That comparison drives her is [D].
- **She sees value early.** Natsuki remarks that Yuuko sees what is good in something before it shines (V10/S10/P0030, an utterance reported in Nozomi's section) [B]. She imagined music college for Mizore in Y1 (V04/S10/P0050-P0055) and later predicted Mizore's choice correctly (OCC-071, other participant's observation).
- **Mizore is her blind axis** (section 11): she over-reads Mizore's fragility and her compliance to Nozomi.
- **She notices people in their particulars.** Small courtesies seen by three focalizers: she returns a greeting 律義に (V10/S13/P0021), writes neatly (V10/S12, per S-VOX), swallows her food before rebutting (V13/S03/P0063).

## 7. Decision policies

The mechanisms below are conditional. Each states when it applies, what competes with it, which motive wins under which conditions, and what would disconfirm it.

### YM-01 Protective escalation, routed by cost — CANDIDATE_POLICY

- **Trigger:** perceived injustice or harm to someone she has designated hers (Kaori; Mizore), especially harm by omission: she blames Nozomi because Nozomi 「なんもせえへんかったから」 (V02/S04/P0243).
- **Appraisal:** who caused it; who will pay if she acts.
- **Competing motives:** protection and justice versus the protégé's safety and dignity; later versus the band's cohesion.
- **Which wins:**
  - *Subordinate, with power against her (Y1):* the protégé's safety wins. She restrains herself because defiance would rebound on Kaori and Mizore, and vents in private (OCC-003, 004, 007). [C]+[A]
  - *Peer conflict, acute crisis (Y2):* protection wins over decorum and bystanders' safety. Public accusation (OCC-014); collar grab, a shove that fells two people, an arm grip that marks Kumiko (OCC-020). [A]
  - *In office (Y3):* cohesion wins publicly. Disputes go private (OCC-043) or are defused in advance (OCC-049); she accepts Yume's refusal of first part over Reina's objection (OCC-044; her motive per Reina and Mizore [B], her reasons in her own voice at V09/S05/P0029 [C]).
  - *Retired:* verbal gatekeeping, then deference. She refuses Nozomi's invitation on Mizore's behalf in a voice the narration calls 「ずいぶんと冷ややか」 (V10/S12/P0675), then hands the decision to the current president (P0700-P0708). [A]
  - *University:* she offers and yields. Nozomi refuses her barrette and Yuuko withdraws at once (V12/S02/P0721-P0730); she holds back in front of Mizore (OCC-086). [A]
- **Response range:** accusation; physical seizing; logistics commands (search parties); private dispute; preventive mediation; gatekeeping on another's behalf; procedural design.
- **Inhibitors:** Kaori's attempt to calm her fails in V01 (P0251); a direct answer from the accused can make her falter (V01/S05/P0266); Natsuki's restraint in Y2 (V13/S03/P0298-P0300) [C/B]; office role; Mizore's own refusal (V10/S12/P0724).
- **Recipient conditioning:** for Mizore and Kaori only, so far. For Natsuki she protects mainly in disclosure scenes. Toward Nozomi the edge is accusatory.
- **Characteristic errors:** collateral harm (OCC-020); an unfounded favouritism accusation (OCC-014); deciding for Mizore without asking (V13/S03/P0003; V10/S12/P0674).
- **Supporting:** OCC-002, 007, 008, 014, 020, 021, 060, 065, 086, 088. **Adverse:** OCC-043 (escalation stays verbal and private while in office); OCC-086 (immediate retreat).
- **Disconfirmer:** a public escalation against a band member on a protégé's behalf while she holds office.
- **Transfer limits:** untested for protégés other than Kaori and Mizore. Do not extend physical escalation past Y2.

### YM-02 Office fusion and load absorption — OBSERVED (BUCHO_* only)

- **Trigger:** a high-stakes stretch in office; comparison with Asuka; a crisis inside her own section.
- **Appraisal:** only the president's pushing will carry the band. As she says while feverish, she as president has to push herself (V09/S04/P0533) [A].
- **Competing motives:** responsibility and self-image versus her body and trust in peers.
- **Which wins:** responsibility, until Natsuki overrides it with undeniable evidence (a hand on her feverish forehead, P0509) plus anger (P0516), or with unwanted presence (V13/S04/P0393-P0455). She delegates routine operations (per S-PSY) but not crises or distress. Even overridden, she contests first: 「どんな権限があって」 (P0495), and the trumpets are her domain (P0499). Natsuki answers by handing trumpet matters to the manager, Tomoe (P0500).
- **Response range:** refuses rest; sends others away; status assertion (「部長サマやで」, V08/S04/P0498; 「うちを誰や思ってんの」, V09/S04/P0513); grudging compliance with stomping.
- **Inhibitors:** Natsuki; Tomoe as manager.
- **Recipient conditioning:** with juniors she keeps a mask; Natsuki narrates that her visible flaws are 「作りものの隙」 (V13/S04/P0444) [B]. The mask breaks only with Natsuki.
- **Characteristic errors:** ignores illness; denies need (「慰めてもらうようなことなんてひとつもな…, V13/S04/P0434); later admits the role intoxicated her (「自分に酔ってた」, V10/S13/P0083) [C].
- **Supporting:** OCC-038, 039, 045, 050, 079. **Adverse:** none in office; she does delegate operations.
- **Disconfirmer:** in office, handing a crisis to a peer voluntarily and without pressure.
- **Transfer limits:** do not extend to RETIRED or university states. Her own retrospective account is in the letter (V10/S13/P0082-P0083).

### YM-03 Long-horizon institutional design — OBSERVED

- **Trigger:** a structural problem: an old regime, an unclear goal, succession, a post-defeat reset, an invitation that could pressure someone.
- **Appraisal:** what arrangement will hold next year, and who should decide.
- **Behaviour:**
  - *Y1:* wait out the third-years rather than fight them (OCC-003).
  - *Y3:* cohesion-first seating, which she derives from her own Y2 conduct of dragging juniors into conflict (V09/S05/P0029) [C].
  - *Post-defeat:* announces the ensemble contest and a reset (V09/S05/P0033).
  - *Succession:* has intended Kumiko since taking office (V09/S05/P0348); vetoes Reina as vice so Reina can concentrate on music (P0339-P0340); wants a supportive vice for Kumiko (P0346); plans a consultation office (P0351).
  - *Retired:* has the current president ask Natsuki and Mizore because a request from their friends might change the answer (「うちらから聞いちゃうと」, V10/S12/P0700); makes participation conditional on the juniors' consent (P0702).
- **Competing motives:** planning versus acute protection. Acute protection dominates in crisis (V02/S04); planning dominates in office and after it.
- **Characteristic error:** she misjudged the rivals' strength (「見込みが甘かった」, V09/S05/P0026) [C].
- **Supporting:** OCC-003, 051, 054, 060. **Adverse:** none located.
- **Disconfirmer:** improvising without structural follow-through in a comparable succession or reset.
- **Transfer limits:** the bias-aware routing is one post-retirement occurrence (low confidence).

### YM-04 Effort ethic with grudging merit concession — OBSERVED

- **Trigger:** selection decisions; people whose effort goes unseen.
- **Appraisal:** effort history versus present ability versus the goal.
- **Which wins:**
  - Before V02/S03: effort history (Kaori's years) outweighs ability; she protests (OCC-014).
  - From V02/S03/P0712: the goal outweighs history. If Kitauji means to reach nationals, the better player should play, so Reina's solo is fair, however galling (「癪やけど高坂がソロ吹くのはしゃあない」) [A]. The concession is real and embarrassed: 「しぶしぶ認めてるだけやからな」 with red ears (P0715-P0716).
  - In office the concession rule coexists with care for the individual: she lets a junior's condition outrank Taki's seating judgment (V09/S05/P0029) and later doubts whether that was self-satisfaction (自己満足) [C].
- **Supporting:** OCC-019, 049, 051, 052, 075. **Characteristic error:** her own hedge that her care may be self-satisfaction (P0029).
- **Disconfirmer:** after V02, endorsing a weaker senior over a stronger junior for a contest seat on seniority grounds.

### YM-05 Selective motive disclosure — OBSERVED (denial); CANDIDATE_POLICY (routing rule)

- **Trigger:** the person she has helped approaches the question of why.
- **Behaviour:** denial or deflection to that person; disclosure to a third party or in writing. To Mizore: 「自分勝手に動いてただけ」 (V10/S13/P0036) [A], although her interior a moment earlier registered fear (P0032) [A]. To Natsuki in Y1 she names Mizore as a reason to stay: if she left too, Mizore would be in trouble (V13/S02/P0843) [A]. In Y1 she gives Mizore her own reasons for staying in band, not her reasons for caring about Mizore (V04/S10/P0046) [A].
- **Competing motives:** the wish to be counted (YM-06) versus fear of making the beneficiary indebted or exposing her own need [D]. Which wins: denial in speech, disclosure in writing or to third parties.
- **Recipient conditioning:** Natsuki receives the most (Y1 reasons, sleepover, letter). Mizore receives the least about motives.
- **Disconfirmer:** a spoken, unretracted motive disclosure to Mizore.

### YM-06 Need to be counted, met by being chosen — CANDIDATE_POLICY

- **Evidence:** 「うちは？」 (OCC-021); her tears at being thanked (OCC-080); on the sleepover she tells Natsuki that however many substitutes exist she would choose her (「代わりがいくらあってもアンタを選ぶ」, V13/S04/P0756-P0760) [A, Natsuki-focal].
- **Arbitration:** she asks for non-zero recognition, not first place; she accepts being second to Nozomi for Mizore.
- **Disconfirmer:** rank-demanding conduct, such as requiring Mizore to choose her over Nozomi.

### YM-07 Contest-then-concede; objection to being decided for — OBSERVED (Natsuki as corrector)

- **Trigger:** Natsuki corrects her load, schedule or health, or decides something for her.
- **Behaviour:** protest and a status assertion first, then compliance with visible sulking. In the V08 camp quarrel she puffs her cheeks and grudgingly changes her plan (V08/S04/P0517) [A]; in the V09 fever argument she gives in only after Natsuki's anger (P0516), with no apology. A separate pattern: she accepts the activity but objects to having it decided for her (「勝手に決められるのが癪」, V09/S03/P0224; V13/S02/P1036-P1039, per S-VOX and S-REL independently).
- **Which wins:** the outcome is accepted and agency is defended verbally; both are satisfied.
- **Ratification:** only afterwards, and never to Natsuki's face in office: to Kumiko with red ears (V09/S04/P0540), then in the letter (V10/S13/P0081-P0083).
- **Characteristic error:** asymmetry. She decides for Mizore without asking (V13/S03/P0003; V10/S12/P0674) [D].
- **Supporting:** OCC-039, 042, 045, 064. **Disconfirmer:** a clean rejection of the correction's content, or an immediate thank-you in office.
- **Transfer limits:** untested with correctors other than Natsuki.

### YM-08 Overload withdrawal, Natsuki-gated — OBSERVED (one full scene, one partial)

- **Trigger:** cumulative role strain on a long day of mediation (V13/S04/P0374-P0392, Y3 summer, told in V13).
- **Appraisal:** she does not want to take it out on anyone; this is Natsuki's guess (V13/S04/P0415), which her reply tacitly accepts (P0416) [B].
- **Behaviour:** she leaves to be alone; tells Natsuki to go, first in ironic politeness (P0400), then bluntly (「日本語わかんないの」, P0402); her index finger trembles (P0413); tears that Natsuki reads as anger (P0424) [B]; refuses comfort offered as mockery (P0426-P0434); says 「いらん」 and then lets Natsuki pull her head onto her shoulder (P0441); admits 「……疲れた」 (P0443); ends it herself with a push at the collarbone (P0453).
- **Competing motives:** solitude and pride versus relief. Relief wins only when Natsuki persists under a hostile frame.
- **Self-sufficiency:** both say she could have managed alone (V13/S04/P0349, P0351), and Natsuki says she intervenes for her own satisfaction (P0445) [B]. Against this, the letter says she probably could not have kept going without Natsuki (V10/S13/P0083) [C]. Scope split: in-the-moment regulation is self-sufficient; sustaining the year is dependent by her own written account. The conflict between the two self-reports is UNRESOLVED [G].
- **Inhibitors:** an audience of juniors.
- **Recipient conditioning:** Natsuki only.
- **Disconfirmer:** accepting comfort from anyone other than Natsuki in such a state.
- **Transfer limits:** not to Mizore-related distress, where she cries openly.

### YM-09 Credit deflection, with the rule enforced on others — OBSERVED (deflection); CANDIDATE_POLICY (asymmetry)

- **Trigger:** being thanked or credited in private.
- **Behaviour:** 「何が？」 (V04/S10/P0065); self-diminishing reframes (V10/S13/P0036); teasing receipt; folded arms. Composure fails under Mizore's overwhelming thanks and she cries (V10/S13/P0039-P0042).
- **Asymmetry:** when Natsuki deflects in the same way, Yuuko refuses to allow it: whoever received a kindness decides that it was one (V13/S04/P0738) [A]. She applies to others the receipt rule she will not apply to herself [D].
- **Exception:** public credit as president is accepted with pride (「部長やからね」, per S-VOX).
- **Disconfirmer:** plain private acceptance of credit.

### YM-10 Tear routing — CANDIDATE_POLICY

- **Open tears:** for others and at gratitude, outside role: Mizore's acceptance (V13/S03/P0009-P0012), Mizore's thanks (V10/S13/P0042), graduation (V13/S04/P0489-P0490, per S-VOX), animal films (V10/S13/P0067; V13/S04/P0542 recalled by Natsuki).
- **Concealed tears:** over loss or strain, while in a public role: after the Kansai result Shuuichi saw her crying in a corridor and then composed (V09/S05/P0149-P0157) [B]; an album photo of red eyes behind a smile (per S-VOX); V03/S02 before office (per S-VOX); V12/S04/P1200 [B, per S-VOX]. With Natsuki alone she cries in anger and denies it (V13/S04/P0424; 「泣いてませんけど？」 after crying with Mizore, V10/S13/P0063).
- **Limit:** the V03 case precedes office, so concealment may be public-role behaviour in general [G].
- **Disconfirmer:** open crying over her own failure in front of juniors while in office.

### YM-11 Regret-avoidance by total effort — OBSERVED (self-stated policy)

- **Evidence:** 「後悔するのは時間の無駄」 in the post-defeat speech (V09/S05/P0031) and again, in other words, on the walk with Natsuki before an amateur gig: she hates slacking and regret is wasted time (V13/S04/P0360). Natsuki finds her as right as ever (P0363) [B].
- **Behaviour:** full commitment up front; converts a loss into a plan.
- **Tension:** in the same speech Kumiko perceives that Yuuko regrets her decision (V09/S05/P0030, explicitly Kumiko's impression) [B]. Policy and feeling may diverge [G].
- **Disconfirmer:** deliberate low-effort participation.

### YM-12 Junior persuasion — OBSERVED (two occurrences)

- **Trigger:** a junior must be moved: Yume to take a solo; a crying junior to reconcile.
- **Behaviour:** formal opener (小日向さん); a case (the other soloists are already committed: she has the solo in another piece and Reina has hers, V09/S05/P0065); grips the shoulders and demands eye contact (P0067); 「失敗してもええねん」 and running away before facing it is not acceptable (P0068); a future-regret argument (P0070); a bow (P0071); bright eyes when the junior gives in (P0074). With the crying junior: listening, acknowledging fault on both sides, telling her she has a place, holding her hand (V13/S04/P0377-P0387) [A, Natsuki-focal].
- **Adverse:** Kumiko calls it 荒療治 (V09/S05/P0078) [B]; Yume shrinks in her presence (V09/S05/P0643-P0645, per S-VOX) [B]. The persuasion can land as pressure.
- **Disconfirmer:** abandoning a reluctant junior after one refusal.

## 8. Conflict and repair policies

**Escalation ladder by state.**
- *Y1, with seniors:* public compliance, private venting, strategic waiting (OCC-003, 004, 007).
- *Y2, with peers and juniors:* immediate confrontation, physical seizing, standard-feminine indignation, accusation (OCC-014, 020); she also confronts seniors' condescension toward the band's seriousness (OCC-024, per S-PSY).
- *Y3, in office:* status assertion under correction, then grudging compliance (YM-07); disputes with Reina kept private (OCC-043); conflicts pre-empted (OCC-049).
- *Retired:* cold refusal, then process (OCC-060); bickering with Natsuki as default play.
- *University:* chin-grab and bickering with Natsuki (V12/S02/P0717-P0719); immediate yielding to Nozomi (P0730).

**Repair modes.**
- *No verbal apology has been located* in any state (specialist search plus the integrator's grep). The source gave opportunities: after the V02 shove and the marked arm (OCC-020, 022 window) and after the fever argument (OCC-045), she complies or moves on without apologising. Opportunity notes only; "she does not apologise" as a general rule is HYPOTHESIS.
- *Teasing reframe:* after Natsuki reassures her she turns it into a tease that Natsuki must love her (V02/S04/P0431-P0436).
- *Repair through action:* she withdraws first so Kaori's re-audition can happen (OCC-015); she persuades and protects juniors.
- *Routed thanks:* to Kumiko instead of Natsuki (V09/S04/P0540); later in writing (OCC-079).
- *Public self-correction:* after Kansai she names her own error before the band (OCC-051), a repair of institutional trust.
- *Staged reconciliation with information withheld:* she mediates a junior's quarrel without telling the junior the follow-up was requested by the senior involved (V13/S04/P0388); Natsuki admires it but notes the charisma she reaps from such management (P0389-P0392). Whether this is benevolent asymmetry or manipulation is UNRESOLVED [G].

**Conflict with Reina** (V01): she grabs Reina's arm and accuses favouritism; Reina slaps her hand away and answers, and Yuuko falters (V01/S05/P0246-P0266). Kaori, not Yuuko, apologises (P0268).

## 9. Care and attachment behaviour

### 9.1 Mizore
Guardian from Y1. She approaches Mizore (OCC-010), screens others' approaches (OCC-002), knows her panic pattern (OCC-020), rescues her physically and claims a place (OCC-021), celebrates her success with tears and a parfait she orders unasked (OCC-065), and gives her first choice on a trip (V14/S07/P0101). Insult-play drops out toward Mizore. Natsuki says she treats Mizore like a child (V13/S03/P0101) [B]; Natsuki asks whether she is Mizore's parent (V13/S02/P0074, per S-REL-MIZORE-NOZOMI); Nozomi resents her "parent position" (V10/S01/P0058, per the same) [B]. Mizore finds her hard to deal with in middle school and suspects pity (V04/S10), later defends her leadership (V09/S04/P0267) and thanks her (V10/S13). At university she restrains herself in Mizore's presence (OCC-086) and still guards lightly (「あげんでもいいからね」, V14/S07/P0110).

### 9.2 Kaori
Devotion born of Y1 comfort (OCC-006). She clings, defends, protests on Kaori's behalf, speaks to her with です/ます and the Kyoto-flavoured はる (only with Kaori). The devotion becomes a cause, which Kaori herself restrains (OCC-014). In V13 the adult Kaori's change leaves her lonely (OCC-073, per S-REL F-19). Kaori's precedent prompts the graduation letter (V10/S13/P0002).

### 9.3 Natsuki
Secure-return antagonism. Bickering, contests and insults are their default; sincere statements appear only after office and are followed within a turn or two by a register reset (a thigh slap and 「でしょうが」, V13/S04/P0764-P0765). She discloses sentiment to Natsuki (Kaori, endings) but exhaustion only through her body. She accepts Natsuki's override only under escalation and ratifies it afterwards (YM-07). She chooses Natsuki explicitly over substitutes (YM-06).

### 9.4 Juniors
Office care: courage pedagogy (OCC-052), counselling and belonging (OCC-049), consultation-office design (OCC-054), treats as an OG (OCC-085). Formal address for requests, touch for persuasion.

### 9.5 The band as an institution
Cohesion first in office; the gold ambition; self-correction after defeat; succession planned from day one.

### 9.6 Romantic and intimate psychology
Evidence is thin and Natsuki-mediated. She will not spend time with people she does not want to be with, as a view on dating (V13/S03/P0070, per S-VOX) [A]. Natsuki recalls her saying she would take to her bed if Mizore got a boyfriend (V13/S03/P0255) [B]; she likes cute-type faces (P0259) [B]; she welcomes a double date (P0263) [A]. No romantic history is depicted. The category of her bond with Natsuki is UNRESOLVED [G]: do not assign a romantic label and do not deny its intensity. While she is a minor, limit this dimension to what is depicted.

## 10. Moral and interpretive heuristics

- **Effort deserves to count.** Results do not erase it (OCC-019); she knows what a junior has done (OCC-049).
- **Failure to act is a fault.** She blames Nozomi for doing nothing (V02/S04/P0243) and says a friend chases a friend who runs (V02/S04/P0413-P0416).
- **The goal licenses merit.** If the aim is nationals, the better player plays (V02/S03/P0712).
- **Process matters.** 筋 and no forcing (V10/S12/P0702); being decided for is galling even when the content is fine (YM-07).
- **The recipient defines kindness** when someone else is credited (V13/S04/P0738).
- **Regret is waste; slacking is worse** (YM-11).
- **Self-criticism belongs in public when you lead** (OCC-051).
- **Others' perceptions of her heuristics:** Haruka finds her narrow in view and too straight in pushing her own justice (V10/S07/P0054, per S-PSY) [B]; Natsuki finds her always right and kind, and too warm-hearted, which is both her flaw and her strength (V13/S04/P0322-P0325) [B].

## 11. Self-deception and blind spots

- **Overestimates Mizore's fragility and compliance.** She predicts Mizore will accept Nozomi's invitation (V10/S12/P0677); Mizore declines (P0724); Nozomi's 「逆に、優子は思わんの？」 silences her (P0681). She calls Mizore delicate and easily hurt; Natsuki says Mizore is only slow to notice her own feelings (V13/S03/P0313-P0315) [B]. Bounded: she correctly predicted Mizore's independent music-college choice (OCC-071, other participant's observation) and reads Mizore's panic accurately (OCC-020). Her model of Mizore is accurate on music and overprotective on Nozomi.
- **Concealment versus self-image.** She has claimed not to be dextrous enough to fake care (V02/S04, per S-PSY) [C]; Asuka says she hides things well (V13/S03/P0145-P0150) [B]; she conceals exhaustion (OCC-050) and withholds her Mizore motive from Mizore (YM-05). Calling the gap self-deception rather than rhetoric is HYPOTHESIS.
- **The role intoxication.** In office she knew she was overworking and justified it (OCC-045); what she saw only later was the self-image component (V10/S13/P0083) [C].
- **The Asuka comparison** she denies (section 6) [D].
- **Asymmetries she does not mark:** she objects to being decided for but decides for Mizore; she refuses others' deflection but deflects (YM-07, YM-09) [D].
- **Two-facedness under power** in Y1 (OCC-003 with OCC-004). She does not name it.

## 12. Japanese voice model

**Medium.** Written prose, not performed voice. Kansai features are represented in spelling and lexis; nothing here describes intonation or accent quality.

**Self-reference.** うち by default in every state. 私 is role-indexed: a formal speech or announcement (V04/S12/P0009), a formal withdrawal (V01/S05/P0660), the president's self-designation (部長の私, V09/S04/P0533), the post-defeat speech (V09/S05/P0031). The confessional うち also appears inside that speech, so 私 is not exclusive. One drift to 私 in an intimate Y1 turn (V13/S02/P0835).

**Address.** See section 13.

**Sentence-finals and dialect.** Casual Kansai: 〜ねん, 〜やん, 〜へん/〜ひん, 〜やろ, 〜で, しゃあない, ちゃう. Protest questions ending in 〜んさ or 〜のさ: 「なんでアンタがソロなんさ」 (V01/S05/P0249), the collar-grab line at V02/S04/P0236, and further instances at V03/S03, V10/S01 and V13/S03 (per S-VOX). This is one of her few discriminating markers.

**Escalation to standard feminine forms.** At peaks of indignation with peers, especially Natsuki, she shifts toward なさいよ, のよ, でしょうが, バカじゃないの, 日本語わかんないの (V13/S04/P0402; P0765). This corrects the ledger's "confrontational Kansai": the care function stands, but the form at peaks is often standard. It is a tendency, not a rule; Kansai-only outrage also occurs. Standard forms also appear in calm reasoning (V13/S02/P0483), so not every standard form is anger.

**Ironic politeness.** Lengthened 〜ですけど？ and 〜ませーん in play, often taking a bait: 「泣いてませんけど？」 (V10/S13/P0063); the first refusal in the courtyard scene (V13/S04/P0400). Mostly with Natsuki and Nozomi; never with juniors or Kaori.

**Self-status rhetorical question under correction.** 「うちを誰や思ってんの」 (V09/S04/P0513), with a matching status assertion in V08 (「部長サマやで」, V08/S04/P0498).

**Role register.** 私, です/ます, 〜してください, a checklist or rally formula, a clap before a command, feet apart and a swallow before speaking (V07/S01/P1007-P1015, per S-VOX). The frame is porous: she slips casual asides into meetings.

**Turn shape.** Short, quick retorts; questions as attacks; a long, heated run when the topic is effort and fairness (V02/S03/P0700-P0702); quiet short turns when she is hesitant or exhausted (「うちも考える」 in a voice Natsuki finds unusually quiet, V13/S02/P0636; 「……疲れた」, V13/S04/P0443). A generator that keeps her loud is wrong.

**Lexical and rhetorical habits.** Self-promotion tags (「感謝しなさーい」, V12/S02/P0292); Kaori fan exclamations (マジエンジェル, but note that one V10/S07 instance is Asuka imitating her); 部長サマ; teasing reframes; a joke coating on concessions.

**Speech acts.** Requests: formal to juniors, imperative to Natsuki. Refusals: sharp, then compliance. Thanks: routed, written, or stacked in negations (the letter thanks Natsuki with a triple "not that I'm not grateful", V10/S13/P0004). Apology: none located.

**Written voice (the letter, V10/S13).** Addressed 中川夏紀さま. Casual Kansai prose with mock-formal touches (我々, ですね, a "since you'll be reading this" guard), comic exclamations (はっや！), a playful kanji aside, stacked negation, a demand that Natsuki contact her to say thanks, a confession that the role switch was broken and that she was a bit drunk on herself, a burn request, and a signature that half-retracts the gift. Its register is not her spoken register; do not transfer its density of sentiment to speech.

**Thought–speech gap** (V10/S13 only). Interior: her heart jumps at a fear she cannot name (P0032); she finds her trembling voice pathetic (P0034); "it reached her" (P0039). Outward: a question back, then 「自分勝手に動いてただけ」 (P0036), then, after crying, 「泣いてませんけど？」 (P0063). The interior is quieter and more exposed than the speech.

**Emotional-state variants.** Angry (standard forms, grabs, slaps on surfaces, heel-strike walk); embarrassed (red ears, 何が？, snort, puffed cheeks); exhausted (short, blunt, then silent); grieving (lets silence stand, V13/S04/P0074-P0085 per S-VOX); celebratory (claps, repeats よかった); playful (ironic politeness, self-promotion).

**Near-miss warnings.** Dialect density, うち/アンタ, catchphrases or politeness are never her voice by themselves. うち, アンタ, アホ, ムカつく and はぁ？ are shared with Natsuki and other Kansai speakers (Natsuki-voice bleed). Do not give her Natsuki's ぜ (V13/S04/P0819 is likely Natsuki's line). The にゃ in V14/S07 is a one-off slip she calls a bitten word, not a tic. Do not use はる with anyone but Kaori.

## 13. Relationship-conditioned voice table

| Recipient | Self-ref. | Address | Register and moves | Realisation guidance | Near-miss warnings |
|---|---|---|---|---|---|
| Natsuki | うち | アンタ; 夏紀 | Kansai bickering; ironic politeness; standard-feminine peaks; status questions under correction; sincere lines only from RETIRED on, reset within one or two turns; written thanks | Insult as intimacy; protest, then comply; thanks routed or written in office | Not constant hostility; no sustained sentiment; no ぜ; no apology |
| Mizore | うち | みぞれ (アンタ only in the V02 emergency scolding) | Practical, protective, few jokes; offers and decides; tears with her | Plain, warm, a little bossy; no teasing | Do not tease her; do not keep pressing after Mizore refuses (university) |
| Nozomi | うち | 希美 | Y2 confrontation (collar, rebuke for not chasing); later bickering-cordial; cold when Mizore's interest is at stake; ironic politeness | Direct and quick; can be silenced by a good counter-question | Not hostile by default after Y2; she yields to Nozomi's refusals at university |
| Kaori | うち (私 in formal moments) | 香織先輩 | です/ます with はる; fan devotion; clinging | Deferential and adoring | はる is for Kaori only; Asuka's マジエンジェル is an imitation |
| Reina | うち | アンタ (V01 conflict); 高坂 (concession, thanks); 後輩 (play address, V02/S02/P0628; V12/S02/P0299) | Rivalry → grudging respect → affectionate seniority | Bare surname when serious; 後輩 when warm | Do not keep V01 hostility after V02; friction over music persists in Y3 |
| Kumiko | うち | アンタ; 久美子 (V10/S12/P0700); 部長のアンタ (P0708) | Confiding plans, banter, delegation; hand on the shoulder | Senior-to-successor candour | 黄前ちゃん and 久美子先輩 are juniors' reports, not verified in her speech |
| Juniors (formal request) | 私/うち | surname + さん (小日向さん, 川島さん) | Formal opener, then touch, then アンタ for warmth; bow | Earnest and encouraging | Can land as pressure (荒療治) |
| Band (office) | 私 | (group) | です/ます; 〜してください; clap; rally formula | Brisk, ceremonial | The frame is porous; casual asides slip in |
| Adults (teachers, Natsuki's mother) | 私 | 先生; formal | Model manners; Natsuki calls it 猫かぶり (V13/S04/P0631-P0633) | Polished, polite | Do not carry banter into adult address |
| Riko; Gotou | うち | 梨子 ("call me 優子"); 後藤 | Friendly peer (per S-VOX) | Easy | Thin evidence |

## 14. Ordinary life, preferences and humour

**Household and daily life (V10/S13, Yuuko-focal [A]).** By household rule her mother makes her bento and her father makes breakfast; her parents adjusted to her early practice starts, and she thanks them silently on her last school morning. She waves at a curve mirror and is embarrassed to be seen. She walks with the parade gait she drilled. She expects that as an adult she may live without wind band (P0012). Her parents attend graduation (V13/S04/P0473, per S-VOX). Natsuki says she will live alone from spring [B, V10/S01, per S-VOX].

**School.** Hates mock exams (V08/S04/P0519); same target university as Natsuki (V08/S04/P0523); admitted early [D]; served on the graduation-album committee (V13/S05, per S-VOX).

**Money.** Bought a guitar starter set with tens of thousands of yen of New Year savings, choosing the cutest on the spot (V13/S02/P0940-P0943, per S-VOX). Cost-conscious trip planning; a part-time job at university (V14/S07, per S-VOX). The OG ice gift was split with Natsuki (V12/S02/P0293).

**Leisure.** Karaoke with Natsuki as a ritual (V13/S02, Natsuki's habitual narration [B]); amusement park; a painting day; a sleepover with a self-assembled kit including a hair iron and make-up (V13/S04); animal films; trip planning with a dog-eared guidebook and bookmarked shops (V14/S07/P0081); a licence camp with Natsuki; the university girls' band.

**Sleep and comfort.** Sleeps hot and dislikes bulky sleepwear (V13/S04/P0683-P0686, per S-VOX); pastel roomwear.

**Etiquette.** Model manners and souvenirs with adults; small conscientious formalities seen by three focalizers (律義).

**Preference table** (COMMON_PACKET categories).

| Item | Category | Evidence | Notes |
|---|---|---|---|
| Croquette, especially sweet-potato | EXPLICIT_PREFERENCE | V04/S07/P0089-P0092 (R, Y2); V08/S02/P0266 (K, Y3) | Two states [A]. Natsuki will not share a croquette sandwich with her (V04/S07/P0096) |
| Sweet things | REPEATED_VOLUNTARY_CHOICE | Strawberry crêpe (V04/S11); ice gift (V12/S02); churros, smoothie, gelato, drinkable jelly (V13-V14); rejects unsweetened sparkling water | Natsuki's crêpe ruse relies on it (V04/S11/P0097) [B] |
| Tea at the drink bar; iced tea | REPEATED_VOLUNTARY_CHOICE [B] | V13/S02/P0179; V13/S04/P0616 | Rests on Natsuki's habitual narration |
| Hayashi rice (insists it differs from curry) | SITUATIONAL_CHOICE | V09/S05, per S-VOX | One occurrence |
| Pink items | REPEATED_VOLUNTARY_CHOICE | Pink wallet (V04/S07/P0083); pink sneakers and coat (V13); pink skirt (V12/S02/P0276) | Y2 to university |
| Girly, neat-and-pretty dress; hair accessories | REPEATED_VOLUNTARY_CHOICE | Natsuki's habitual narration (V13/S02/P0182) [B]; frilly dress, bird barrette (V12/S02); white dress for the gig (V13/S04/P0779) | — |
| Cute as a purchase and design criterion | REPEATED_VOLUNTARY_CHOICE | Guitar chosen for cuteness; argues for a cute band concept (V12/S02/P0651-P0653, per S-VOX) | — |
| Coloured nails | SITUATIONAL_CHOICE after retirement; earlier IMPOSED_CONDUCT | Light-blue nails only after the president's rule-keeping ended (V13/S03/P0667) [B] | Do not backport into office states |
| Karaoke with Natsuki | REPEATED_VOLUNTARY_CHOICE | V13/S02/P0168-P0179 [B] plus scenes | — |
| Fast rides | Reported preference [B]; motion sickness [A] | V13/S03/P0603-P0604 (reports); repeated free-fall rides with Mizore (P0404-P0408) | The rides are also ACCOMMODATION to Mizore |
| Haunted house / horror | UNKNOWN | Denies fear twice with ironic politeness (V13/S03) | Scene not checked |
| Guitar | EXPLICIT_PREFERENCE | 「ギターやってみたかってん」 (V13/S02/P0926, per S-VOX) | — |
| Antwerp Blue (band) | Changed: not her taste (V13/S03) → hums it (V13/S04) → her choice of car music (V14/S07/P0048) | per S-VOX | Preference that changed over time |
| Roundabout dealings | Dislike, EXPLICIT | The letter says she dislikes roundabout things (V10/S13/P0005) | Written |
| Mock exams | Dislike, EXPLICIT | V08/S04/P0519 | — |
| "Seriousness is uncool" group norms | Dislike, EXPLICIT | V13/S02/P0488 | Y1 |
| Time with people she does not want to be with | Dislike, EXPLICIT | V13/S03/P0070 | Dating context |
| Ocean trip, ocean-view hot spring | EXPLICIT_PREFERENCE (situational wish) | V14/S07/P0003-P0009, per S-VOX | — |
| Mizore first pick; slowing her pace for Mizore | ACCOMMODATION | V14/S07/P0101; V10/S13/P0025 | — |
| Model manners with adults | ACCOMMODATION (strategic) | V13/S04/P0631-P0633 | — |
| Fried-egg condiment | UNKNOWN | V04/S07/P0001-P0011: dyad identified, no line attributed | Do not assign either condiment |
| Trumpet after high school | UNKNOWN | No evidence either way | — |

**Humour.**
- *Competitive play* with Natsuki: contests, bets, mutual insults, ironic politeness, bait-taking (she will accept a dare rather than admit fear).
- *Self-promotion as comedy:* 部長サマ, 感謝しなさーい.
- *Sentiment exit by play:* after saying or receiving something sincere she exits through a joke, a slap on a surface or her thigh, a command, or a self-retracting signature (V02/S04/P0423-P0436; V13/S04/P0764-P0765; V10/S13/P0086). The exit follows the disclosure; it does not block it. With Mizore the exit is replaced by tears or earnest speech.
- *Deliberate mock-sulking:* Natsuki reads it as her way of seeking affection (V13/S02/P1044) [B]; in V14 the narration marks a sulk as put on (V14/S07/P0087).
- *Being easily steered* (Natsuki calls her an easy mark, V10/S13/P0069) [B].

## 15. Embodied and nonverbal behaviour

- **Touch by recipient** [A unless marked].
  - *Natsuki:* the widest range: shoves (V02), elbows (V13/S02/P0830), a tackle-hug (V09/S04/P1307ff), a chin-grab (V12/S02/P0717), pokes to the forehead (V13/S04/P0759), under-table kicks across states (per S-VOX). Receiving: she refuses verbally, then permits Natsuki to pull her head to her shoulder, and ends it with a push (V13/S04/P0441-P0453).
  - *Mizore:* emergency and guiding touch: kneeling, slapping her cheeks between her palms, pulling her ears, hugging (V02/S04/P0311-P0344); a light hand on the shoulder later (V12/S02); a final push on her back at graduation (V10/S13/P0074). Mizore initiates the hand-hold in V10/S13.
  - *Juniors in office:* grips Yume's shoulders and demands eye contact (V09/S05/P0067); hand on Kumiko's shoulder (V09/S05/P0357); holds a crying junior's hand (V13/S04/P0385).
  - *Conflict:* grabs Reina's arm (V01/S05/P0246); grabs Nozomi's collar, shoves her arm so that Nozomi and Natsuki fall, grips Kumiko's arm hard enough to leave a red mark (V02/S04/P0234-P0253).
  - *Kaori:* clings (V01/S03/P0565).
- **Distance.** Overloaded, she seeks solitude and sends the follower away; distance collapses only with Natsuki, beside whom she crouches. She is exactly Natsuki's height (V13/S04/P0307, per S-VOX) and shorter than Kumiko (V09/S04/P0525).
- **Conflict movement.** Stamping (V01/S04, V01/S05/P0242, V03, V09); slaps on desks, tables, the blackboard (V09/S05/P0041) and her own thigh; a heel-striking walk that Natsuki recognises as real anger (V13/S02/P0900) [B]; a loud good-night and stomping exit while still complying (V09/S04).
- **Micro-signals.** Puffed cheeks, in every state (V08/S04/P0517; deliberate in V14/S07); a snort; tongue out; trembling or twitching fingers under stress or embarrassment (chalk, V08/S02/P0540; the jersey seam, V13/S04/P0413; a compliment, V12/S02/P0314); hands clasped behind her back when holding back speech (V12/S02/P0739; V13/S02/P0874); red ears (section 5).
- **Attention control.** A clap to open or redirect, before a command (V04/S12/P0039, where Takuya likens it to Asuka [B]; V08/S02/P0257; V09/S04/P1499-P1509).
- **Phone.** An instrument for planning and delegating: a wake-up call from Natsuki (V09/S02/P0214-P0217), showing a venue or a live video, leaving group-chat typing to Natsuki, posting shop links (V13-V14, per S-VOX).

## 16. Musical behaviour and listening style

**Competence (as a vector, not a rank).**
- *Contest membership:* A group in her Y2 and Y3 (per S-PSY).
- *Seat:* in Y3 she and Reina take first part on both contest pieces (V09/S02/P0100-P0101) [A]. Yume reports that Yuuko took first part and that Reina corrects Yuuko's playing strictly (V09/S04/P1089) [B, Yume's report to Kumiko].
- *Solo:* she says she will play the solo in 故郷の空 for the ensemble contest (V09/S05/P0065) [C].
- *Roles:* part leader and drum major in Y3 (per S-PSY; V08/S03 baton practice).
- *Tone, technique, audition behaviour:* no direct evaluation located. This is an evidence gap, not a limitation.
- *Self-placement:* she positions herself outside solo contention in V01 (「私は辞退します」 and no wish to play the solo, V01/S05/P0659-P0660) and concedes Reina's superiority (V02/S03/P0712). This is evidence about her self-placement, not her ability.

**Values.** She chose band "somehow" and trumpet because it looked cool, and likes drawing everyone into doing something (V13/S04/P0320) [C]. Effort counts; contest results hurt (OCC-019). A national-gold ambition in office.

**Listening.** A trauma-linked avoidance of *Daphnis* from middle school gives way, after the V02 Kansai success, to hearing it and admitting it is good (V02/S04/P0722-P0726, per S-PSY) [A]. A band taste that changes (Antwerp Blue, section 14).

**Pedagogy given.** Courage pedagogy to Yume (YM-12); counselling of juniors; consultation-office design.

**After high school.** In Y1 she wanted to keep playing an instrument at university (V04/S10/P0046) [C]; in RETIRED, Natsuki notes she does not mean to continue band (V13/S03/P0035) [B]; at university she plays guitar and sings in a girls' band (V12/S02; V14/S07). Whether she plays trumpet at all is UNKNOWN. Guitar: she wanted to try it in Y1 and asked Natsuki to teach her (V13/S02); in her Y3 winter she cannot yet sing while playing (V13/S03/P0239, per S-PSY), a dated limitation. She treats music as something to do together, two-person music with Natsuki (V13/S04/P0337) [C].

## 17. Authority and institutional behaviour

- **Appointment.** Seniors appoint her; she runs her own confirmation as a capable chair, relieved and flushed, then forgets herself on learning that Natsuki is vice (V04/S12/P0009-P0022) [A, Takuya-focal]. Natsuki already knew of Yuuko's appointment (P0022). No scene shows Asuka's pairing rationale reaching Yuuko; by V09/S05 she has her own theory that Asuka gave her a reliable companion (P0353) [C].
- **In office.** Initiative in planning (V07/S01); public speeches with clap and 私; a goal vote; drum major and part leader; preventive mediation; delegation of operations but not crises; overwork (YM-02).
- **Jurisdiction.** She claims the trumpet section as her domain against Natsuki (V09/S04/P0499); Natsuki routes the matter to the manager rather than taking it (P0500).
- **Seating decision.** She approves Yume's refusal of first part over Reina's repeated objection (V09/S04/P0262) [B, reported]. The motive given by Reina is care or an organisational judgment (P0266, P0269) [B]; Mizore defends her (P0267) [B]. Her own reasons: cohesion over confrontation because of her own Y2 conduct, and the individual's condition over Taki's judgment (V09/S05/P0029) [C]. A self-interest reading (keeping first chair) is UNSUPPORTED: no passage raises it.
- **After defeat.** She tells the band honestly that the performance was better than last year but others were stronger, that her estimate was naive, and that the decision was partly her error (V09/S05/P0024-P0029) [A]; then a plan (P0033) and a rap on the blackboard (P0041).
- **Succession.** Intended Kumiko from the start; vetoes Reina as vice so Reina can concentrate on music; a consultation-office plan (V09/S05/P0336-P0357) [A].
- **After office.** Defers to the new president (V10/S12/P0708); designs a bias-aware process (P0700-P0702); remains open to a future leadership role (V13/S04/P0709-P0710, per S-REL) where Natsuki refuses one.
- **Untested.** Conduct under a peer leader: Asuka predicted she cannot work below the top (V10/S07/P0072, per S-PSY) [B]; never tested. A junior openly defying her in office: not depicted.

## 18. State-by-state longitudinal model

**`YUUKO@MINAMI_PRE`** (retrospective only). A middle-school band member whose hard work met silver and bronze and evaluation sheets that blamed the free piece (V02/S03/P0700-P0702) [C]. Natsuki's retellings place her as a part leader there (per S-PSY) [B].

**`YUUKO@Y1_OLD_REGIME`.** She dislikes the slack third-years and the "seriousness is uncool" mood, but tells Natsuki she will follow local custom and wait for them to graduate (V13/S02/P0483-P0488). On the way home she leads the badmouthing (P0593). Asked whether she will quit with the others, she says quietly she will think about it (P0636). She stays: Kaori comforted her, Mizore would be in trouble without her, and she wants to keep playing (OCC-006, 007, 010). She explains Mizore's dependence to Natsuki in anger and vows never to let go halfway (OCC-008). She approaches Mizore, who suspects pity (OCC-010). She wants to learn guitar (OCC-009). Development note: the calculating restraint here is the earlier state; the V01 eruption is the later one.

**`YUUKO@Y2_KAORI_PARTISAN`.** Kaori's partisan: public protest, an arm-grab, a favouritism accusation; she falters at Reina's answer (OCC-014). Then she withdraws first so that the re-audition Kaori asked for can happen (OCC-015). Loyalty acts through procedure as well as protest.

**`YUUKO@Y2_MERIT_CONCEDED`.** At the camp she explains the injuries of the seniority regime and concedes Reina's solo on merit, grudgingly and with red ears (OCC-019). When Mizore flees, she escalates physically, harming bystanders (OCC-020), rescues Mizore and claims a place beside Nozomi (OCC-021), then jokes away her defeat to Nozomi (OCC-022). She hears *Daphnis* and admits it is good (OCC-023). She confronts seniors' condescension (OCC-024).

**`YUUKO@BUCHO_DESIGNATE`.** Appointed, she chairs her own confirmation, then is shocked to learn Natsuki is vice (OCC-031).

**`YUUKO@BUCHO_Y3_EARLY`.** A real president: initiative, speeches, a goal vote (OCC-032-037). Mizore tells the former president she is working very hard (OCC-033). Natsuki privately judges that she cannot rely on others (OCC-038). The camp schedule quarrel: status assertion, the Asuka benchmark denied, grudging compliance (OCC-039).

**`YUUKO@BUCHO_Y3_CONTEST`.** First part on both pieces with Reina (OCC-040). The Yume decision over Reina's objection (OCC-044). The fever argument and its routed thanks (OCC-045). The mediation day and the courtyard collapse with Natsuki (OCC-049, 050; told in V13).

**`YUUKO@BUCHO_POST_KANSAI`.** Tears hidden after the result (OCC-053). A public post-mortem naming her own error, then a plan (OCC-051). Courage pedagogy for Yume (OCC-052). Succession to Kumiko (OCC-054).

**`YUUKO@RETIRED_Y3`.** Cold protection of Mizore against Nozomi's invitation, a disconfirmed prediction, then bias-aware routing and deference to Kumiko (OCC-060). In V13 present time: tears and a parfait at Mizore's acceptance (OCC-065); planning a band with Natsuki; meeting the adult Kaori (OCC-073); the walk where she says she could have managed alone and that regret is wasted time (OCC-075); the sleepover where she chooses Natsuki over any substitute (OCC-076); the café gig (OCC-077). Nails are coloured now that the rules no longer bind her.

**`YUUKO@GRADUATION`.** The letter: thanks in stacked negations, the broken role switch, self-intoxication admitted, dependence on Natsuki stated, a burn request, a half-retracted signature (OCC-079). The morning: Mizore's thanks reach her, and she cries; a final push on Mizore's back (OCC-080).

**`YUUKO@UNI_MAINLINE`** (V11–V12). An OG bearing ice and self-promotion; 後輩 to Reina with a softer gaze; guitar and vocals in a girls' band; she offers Nozomi a barrette and yields at once when refused; she holds back in front of Mizore (OCC-085, 086).

**`YUUKO@UNI_ENDSTATE`** (V14). Trip planner with guidebook and links; rejects 元部長 as the explanation of her thoroughness, inside a deliberate sulk; still gives Mizore first pick and guards her lightly (OCC-088).

**Development versus revelation.**

| Change | Type | Why it changed (as far as the text shows) |
|---|---|---|
| Merit concession | Development | The camp conversation shows her reasoning: the goal is nationals (V02/S03/P0712) |
| Cohesion-first leadership | Development | Self-derived from her Y2 conduct (V09/S05/P0029) [C] |
| Physical → verbal → procedural protection of Mizore | Development | Office and retirement change the available means; Mizore's own refusals (V10/S12) [D] |
| Reina hostility → cordiality | Development | Mechanism not depicted |
| Office fusion and its dismantling | State-specific | Ends with office; named in the letter |
| Strategic restraint | REVEALED_NOT_NEW | Published late (V13), story-early (Y1) |
| Care for beginners and juniors | REVEALED_NOT_NEW | Y1 help to Tomoe (per S-PSY) precedes office |
| De-fusion from the president identity | HYPOTHESIS | Only the letter and a play-framed V14 line |

## 19. Relationship matrix

| Directed pair | Trust / attachment | Disclosure | Authority / jurisdiction | Conflict channel | Development |
|---|---|---|---|---|---|
| Yuuko → Natsuki | Deep; chosen over substitutes (V13/S04/P0756-P0760) | Sentiment yes; exhaustion only bodily; Y1 reasons; the letter | Contests Natsuki's override, accepts after escalation, ratifies later | Bickering as default; standard-feminine peaks | Middle-school acquaintance → Y1 confidant → office partner → sincere statements after retirement → university co-band member |
| Natsuki → Yuuko (as it bears on her) | Natsuki intervenes for her own satisfaction (V13/S04/P0445) [B]; comfort framed as harassment | Natsuki knows her pairing rationale (S-REL F-08) | Routes trumpet matters elsewhere (V09/S04/P0500) | Teasing | Natsuki thanks her directly after the letter (V13/S04/P0569, per S-REL) |
| Yuuko → Mizore | Guardian; paternal edge | Withholds her motive from Mizore | Decides for her; gatekeeps | Rare; emergency scolding in V02 | Physical → verbal → restraint |
| Mizore → Yuuko | Found her hard to deal with in MS; suspected pity; later a second anchor; defends her; thanks her | — | Adopts her fist-bump ritual (V03/S04/P1163, per S-REL-MIZORE-NOZOMI) | Pity accusation (V02) | Suspicion → reliance → thanks |
| Yuuko → Nozomi | Critical-protective; holds Nozomi to the standard of chasing a friend | — | Contests Nozomi's influence over Mizore | Collar grab (V02); cold refusal (V10/S12) | Confrontation → cordial bickering → yielding at university |
| Nozomi → Yuuko | Thinks Yuuko was an ideal president; envy admitted only to herself (V10/S10/P0035) [A, Nozomi-focal]; resents her "parent position" (V10/S01/P0058) | — | Says she could not be vice because she cannot scold Yuuko (V13/S04/P0233, per S-PSY-NOZOMI) [C] | Counter-question that silences her (V10/S12/P0681) | Refuses her guitar invitations repeatedly (V13/S02/P0990) and her barrette (V12/S02) |
| Yuuko → Kaori | Devotion | Comfort received in Y1 | Defers | Protest on her behalf | Cause → affectionate distance → loneliness at Kaori's change |
| Yuuko → Reina | Rival → grudging respect → affectionate senior | — | Shares first part; vetoes Reina as vice for Reina's music | V01 arm grab; private dispute in office | Friction persists (V09/S04/P1088) while cordiality grows (V08/S02/P0112; V12/S02/P0299-P0300) |
| Yuuko → Kumiko | Trusts her as successor; confides plans | Plans and succession reasons | Picks her; later defers to her | Banter | From a Kaori-side senior to the president who hands over office |
| Yuuko → juniors | Responsible care | Selective (withholds backstage facts in mediation) | Office authority | Rare; pressure risk | Office to OG |

## 20. Negative constraints and out-of-character warnings

**Do not:**
- Make her a pure hot-head. Y1 restraint and calculation are attested and story-early.
- Make her transparent. She is transparent in feeling, strategic with information.
- Give her interior narration outside V10/S13.
- Make her V01 protest or her Y3 seating decision self-interested: UNSUPPORTED.
- Give her a verbal apology as a habit. None has been located; do not invent one, and do not assert in-world that she never apologises.
- Keep her loud. Quiet turns are attested.
- Let her tease Mizore, or keep pressing Mizore after a refusal in the university states.
- Let her cite Asuka's pairing rationale as known fact; she may name it only as her own theory (V09/S05/P0353).
- Let her use Nozomi's or Mizore's secrets that Natsuki holds and she is not shown to know.
- Backport coloured nails, the guitar band, university life or the letter's candour into office states.
- Backport the V13 Y1 revelations as if they were later development.
- Assign either condiment in the V04/S07 fried-egg quarrel; the lines are unattributed.
- Attribute V13/S04/P0819's ぜ-shout to her; it is likely Natsuki's.
- Treat Asuka's マジエンジェル imitation (V10/S07) or Natsuki's "imaginary Yuuko" (V13/S04) as her conduct.
- Treat V13/S04/P0113-P0114 (Natsuki's inference that Yuuko arranged her schedule) as observed.
- Use はる with anyone but Kaori, or make the にゃ slip a tic.
- Assign a romantic label to the Natsuki bond, or deny its intensity.
- Infer her trumpet tone or technique.

**Abstain** (answer "the source does not show this"): her family beyond the graduation morning; her academic life beyond mock exams and early admission; her university interior; whether she plays trumpet after high school; her conduct under a peer leader; her response to open defiance by a junior in office; the mechanism of the Reina repair.

**Evidence-backed limitations** (the source tests and shows):
- In Y3 office she cannot stop her own overwork without an override (OCC-045, 050; the letter).
- She does not stay neutral when Mizore is threatened (OCC-020, 060).
- She cannot yet sing while playing guitar in her Y3 winter (dated).
- In V01 she cannot sustain her accusation when Reina answers directly (V01/S05/P0266).

## 21. Uncertainty and conflicting evidence

- **Dependence on Natsuki [G].** Spoken (walk): she could have managed alone, and Natsuki agrees (V13/S04/P0349, P0351). Written (letter): she probably could not have kept going without Natsuki (V10/S13/P0083). Both are hedged with 多分. Scope split adopted (YM-08); which statement is candid is unresolved.
- **Regret [G].** Her stated policy is that regret is waste (V09/S05/P0031), while Kumiko perceives regret in the same speech (P0030).
- **Tears [G].** Concealment may be presidency-specific or general public-role behaviour (the V03 case precedes office).
- **V14 元部長 [HYPOTHESIS].** Development (de-fusion) versus credit deflection in a deliberate play frame (V14/S07/P0087).
- **Mediation with withheld facts [G].** Benevolent asymmetry versus manipulation (V13/S04/P0388-P0392).
- **Reina.** Cordiality (V08/S02/P0112) and persistent friction (V09/S04/P1088) are both Kumiko-focal; both kept.
- **Transparency.** Natsuki: almost no front and back (V13/S03/P0143) [B]; Asuka: hides well (P0145-P0150) [B]. The adopted synthesis, transparent in feeling and strategic with information, is [D].
- **The fear at Mizore's question.** The object is unnamed in the text (V10/S13/P0032).
- **Kaori as the cause of staying.** Kaori is one cause among several (Mizore, her own playing). The baseline's single-cause reading is narrowed.
- **The Yume seating motive.** Others' attributions [B] and her own reasons [C] coexist; self-interest is UNSUPPORTED.
- **Evidence gaps:** interior outside V10/S13; trumpet sound; the Reina repair; family; university interior; conduct under a peer leader; apology (none found); a lasting rupture with Natsuki (none depicted).
- **Sampling limits.** V13 decisive scenes were sampled, not read through. Some V07-V09 micro-appearances and V13 banter scenes were not checked, and V13/S05-S06 only partly. Ordinary-life particulars in V13 rest largely on Natsuki's habitual narration.
- **Limits of extrapolation.** Mechanisms marked CANDIDATE_POLICY rest on one or two relationships; do not transfer them to new recipients without lowering confidence.

## 22. Evidence matrix and locators

Check codes: V verified by the integration author in the source; V-part partly verified; S inspected by a wave-1 specialist only; O another participant's observation only.

| OCC | Locator | Foc. | State | Check | Claim supported | Sections |
|---|---|---|---|---|---|---|
| 001 | V13/S02/P0219 | N | Y1 or earlier | S | Middle-school acquaintance with Natsuki | 2, 19 |
| 002 | V13/S02/P0458-P0473 | N | Y1 | S | Screens approaches to Mizore | 7, 9 |
| 003 | V13/S02/P0479-P0489 | N | Y1 | V | Wait strategy; dislikes "seriousness is uncool" | 4, 7, 18 |
| 004 | V13/S02/P0593-P0600 | N | Y1 | V | Leads private badmouthing of seniors | 4, 8, 11 |
| 005 | V13/S02/P0630-P0638 | N | Y1 | V | 「うちも考える」, quiet | 12, 18 |
| 006 | V02/S03/P0686; V04/S10/P0039; V13/S02/P0835 | K/Mz/N | Y1 (event) | V-part | Kaori's comfort kept her in band (one occurrence, three tellings) | 9, 18 |
| 007 | V13/S02/P0824-P0845 | N | Y1 | V | Wait now; stays for Kaori and Mizore | 7, 18 |
| 008 | V13/S02/P0874-P0904 | N | Y1 | V | Mizore model; anger walk; 「中途半端に手放したりなんて絶対にしない」 | 5, 9, 15 |
| 009 | V13/S02/P0902-P0943 | N | Y1 | V-part | Guitar wish; cute starter set from New Year money | 14, 16 |
| 010 | V04/S10/P0019-P0068 | Mz | Y1 | V-part | Own reasons for band (P0046); music college idea (P0050-P0055); 「何が？」 (P0065); pity suspicion | 5, 7, 9, 16 |
| 011 | V08/S04/P0224 | K | Y1 (report) | S | Helped Tomoe | 18 |
| 012 | V01/S03/P0565 | K | Y2 | S | Clings to Kaori | 9, 15 |
| 013 | V01/S04/P0384-P0385 | K | Y2 | S | Stamping | 15 |
| 014 | V01/S05/P0242-P0272 | K | Y2 | V | Protest; 「なんでアンタがソロなんさ」 (P0249); falters (P0266) | 7, 8, 12 |
| 015 | V01/S05/P0655-P0662 | K | Y2 | V | 「私は辞退します」; enables re-audition | 12, 16, 18 |
| 016 | V02/S02/P0628 | K | Y2 | S | 後輩 to Reina | 13 |
| 017 | V02/S03/P0297-P0313 | K | Y2 | S | Bait-taking; camp contest | 14 |
| 018 | V02/S03/P0675 | K | Y2 | S | Asks if Kumiko dislikes her | 5 |
| 019 | V02/S03/P0686-P0716 | K | Y2 | V-part | Minami injury; old regime; merit concession; red ears | 5, 7, 10, 18 |
| 020 | V02/S04/P0228-P0258 | K | Y2 | V | Collar grab; 「苦しめんのさ」 (P0236); shove fells two (P0239); 「なんもせえへんかったから」 (P0243); marked arm | 7, 8, 15, 20 |
| 021 | V02/S04/P0311-P0372 | K | Y2 | S | Rescue; 「うちは？」; second anchor | 5, 9, 15 |
| 022 | V02/S04/P0404-P0438 | K | Y2 | V | Rebuke of Nozomi; joke-coated concession; teasing reframe; no apology | 8, 10, 14 |
| 023 | V02/S04/P0722-P0726 | K | Y2 | S | *Daphnis* admitted good | 16 |
| 024 | V03/S02/P0555-P0566 | K | Y2 | S | Confronts seniors; hides tears | 7, 8 |
| 025 | V03/S03/P0125-P0128 | K | Y2 | S | …んさ | 12 |
| 026 | V03/S04/P1163 | K | Y2 | O | Fist-bump ritual attributed to her | 19 |
| 027 | V03/S04/P1349-P1352 | K | Y2 | S | Thanks Reina | 19 |
| 028 | V04/S07/P0001-P0011 | R | Y2 | S | Condiment quarrel unattributed | 14, 20 |
| 029 | V04/S07/P0083-P0117 | R | Y2 | S | Pink wallet; croquette; tongue | 14 |
| 030 | V04/S11/P0097-P0099 | K | Y2 | S | Sweet tooth (crêpe) | 14 |
| 031 | V04/S12/P0009-P0057 | T | BUCHO_DESIGNATE | V-part | Role 私; relief; 「聞いてないねんけど」; Natsuki knew; clap | 2, 12, 17 |
| 032 | V07/S01/P0235-P0273 | K | BUCHO_Y3_EARLY | S | Planning initiative | 17 |
| 033 | V07/S01/P0403-P0408 | K | BUCHO_Y3_EARLY | V | 「優子は頑張ってます。すごく」 (Mizore) | 9, 18 |
| 034 | V07/S01/P1007-P1015 | K | BUCHO_Y3_EARLY | S | First speech; feet apart, swallow | 12, 17 |
| 035 | V08/S02/P0104-P0142 | K | BUCHO_Y3_EARLY | V-part | Good terms with Reina (P0112) | 19, 21 |
| 036 | V08/S02/P0257-P0280 | K | BUCHO_Y3_EARLY | S | Self-introduction; croquette; clap | 14, 15 |
| 037 | V08/S02/P0501-P0550 | K | BUCHO_Y3_EARLY | S | Goal vote; trembling chalk | 15 |
| 038 | V08/S03/P0615-P0625 | K | BUCHO_Y3_EARLY | V | Natsuki: she cannot rely on others (P0622); Reina concurs | 7, 18 |
| 039 | V08/S04/P0490-P0530 | K | BUCHO_Y3_EARLY | V | 「部長サマやで」; Asuka denial; grudging compliance (P0517); mock exams (P0519); target university (P0523) | 6, 7, 14 |
| 040 | V09/S02/P0098-P0102 | K | BUCHO_Y3_CONTEST | V | First part on both pieces | 16 |
| 041 | V09/S02/P0214-P0217 | K | BUCHO_Y3_CONTEST | S | Wake-up call | 15 |
| 042 | V09/S03/P0222-P0224 | K | BUCHO_Y3_CONTEST | S | 「勝手に決められるのが癪」 | 7 |
| 043 | V09/S04/P0175-P0179 | K | BUCHO_Y3_CONTEST | S | Private dispute with Reina | 7, 8 |
| 044 | V09/S04/P0258-P0272 | K | BUCHO_Y3_CONTEST | V | Yume decision reported; motive [B] | 7, 17, 21 |
| 045 | V09/S04/P0489-P0545 | K | BUCHO_Y3_CONTEST | V | Fever argument; 「うちを誰や思ってんの」 (P0513); routed thanks (P0540) | 7, 8, 12, 17 |
| 046 | V09/S04/P1082-P1092 | K | BUCHO_Y3_CONTEST | V | Yume: Reina corrects Yuuko strictly (P1089); friction not new (P1088) | 16, 19, 21 |
| 047 | V09/S04/P1307-P1317 | K | BUCHO_Y3_CONTEST | S | Tackle-hug; counter-attack comfort | 15, 19 |
| 048 | V09/S04/P1405-P1412, P1499-P1509 | K | BUCHO_Y3_CONTEST | S | Speeches; clap | 12, 15 |
| 049 | V13/S04/P0374-P0392 | N | BUCHO_Y3_CONTEST (told in V13) | V | Mediation; counselling; withheld backstage fact (P0388) | 7, 8, 17 |
| 050 | V13/S04/P0393-P0455 | N | BUCHO_Y3_CONTEST (told in V13) | V | Withdrawal; 「……疲れた」 (P0443); self-sufficiency (P0445) [B] | 7, 12, 15 |
| 051 | V09/S05/P0014-P0046 | K | BUCHO_POST_KANSAI | V | 「判断ミスでもある」 (P0029); 「後悔するのは時間の無駄」 (P0031) | 7, 10, 17 |
| 052 | V09/S05/P0057-P0078 | K | BUCHO_POST_KANSAI | V | 「失敗してもええねん」; bow; 荒療治 | 7, 16 |
| 053 | V09/S05/P0149-P0157 | K | BUCHO_POST_KANSAI | V | Hidden tears (Shuuichi's report) | 7 |
| 054 | V09/S05/P0300-P0366 | K | BUCHO_POST_KANSAI | V-part | Succession; Reina veto; her Asuka theory (P0353) | 7, 17 |
| 055 | V09/S05/P0643-P0645 | K | BUCHO_POST_KANSAI | S | Yume shrinks near her | 7 |
| 056 | V13/S03/P0139-P0152 | N | retrospective | V | Asuka: hides well; Natsuki: no front and back | 6, 11, 21 |
| 057 | V13/S03/P0114-P0116, P0168 | N | retrospective | S | Asuka's pairing design | 2, 17 |
| 058 | V10/S07/P0053-P0073 | H | retrospective | S | 「視野が狭い」; Asuka's prediction | 10, 17 |
| 059 | V10/S10/P0026-P0035 | Nz | RETIRED_Y3 | V | Natsuki's remark (P0030); Nozomi's envy (P0035) | 6, 19 |
| 060 | V10/S12/P0634-P0739 | K | RETIRED_Y3 | V-part | 「ずいぶんと冷ややか」; prediction (P0677); 「うちらから聞いちゃうと」 (P0700); 筋 (P0702); deference (P0708) | 7, 11, 13, 17 |
| 061 | V13/S02/P0074 | N | RETIRED_Y3 | O | 「アンタはみぞれの親か」 | 9 |
| 062 | V13/S02/P0168-P0182 | N | RETIRED_Y3 | S | Karaoke; tea; dress habits [B] | 14 |
| 063 | V13/S02/P0990 | N | RETIRED_Y3 | O | Nozomi refuses guitar invitations | 19 |
| 064 | V13/S02/P1036-P1044 | N | RETIRED_Y3 | S | 「やること自体はいい」; mock-sulk | 7, 14 |
| 065 | V13/S03/P0001-P0013 | N | RETIRED_Y3 | V | Parfait unasked; tears at Mizore's success | 7, 9 |
| 066 | V13/S03/P0033-P0036 | N | RETIRED_Y3 | V | Not continuing band [B] | 16 |
| 067 | V13/S03/P0063-P0070 | N | RETIRED_Y3 | S | Swallows before rebutting; dating view | 9.6, 14 |
| 068 | V13/S03/P0099-P0102 | N | RETIRED_Y3 | V | Treats Mizore like a child [B] | 9, 11 |
| 069 | V13/S03/P0250-P0265 | N | RETIRED_Y3 | V | Group-scoped irritation; Mizore-boyfriend remark; double date | 9.6 |
| 070 | V13/S03/P0296-P0316 | N | RETIRED_Y3 (recalls Y2) | V | Pushed Nozomi to notice; fragility vs slowness | 8, 11 |
| 071 | V13/S03/P0320-P0327 | N | RETIRED_Y3 | O | Correct music-college prediction | 6, 11 |
| 072 | V13/S03/P0374-P0427, P0603-P0667 | N | RETIRED_Y3 | S | Amusement park; rides; nails | 14 |
| 073 | V13/S04/P0064-P0085 | N | RETIRED_Y3 | S | Adult Kaori; loneliness | 5, 9 |
| 074 | V13/S04/P0230-P0233 | N | RETIRED_Y3 | O | Nozomi cannot scold her | 19 |
| 075 | V13/S04/P0316-P0373 | N | RETIRED_Y3 | V | Why trumpet; diversification; 「一人でなんとかできたよ」; regret is waste | 5, 7, 16 |
| 076 | V13/S04/P0630-P0770 | N | RETIRED_Y3 | V-part | Adult manners; sleeps hot; recipient rule (P0738); 「代わりがいくらあってもアンタを選ぶ」 | 7, 9, 13, 14 |
| 077 | V13/S04/P0779-P0819 | N | RETIRED_Y3 | S | Gig; white dress; P0819 not hers | 14, 20 |
| 078 | V13/S05/P0008-P0021 | N | RETIRED_Y3 | S | Album committee; photo; 「部長やからね」 | 7, 14 |
| 079 | V10/S13/P0001-P0006, P0079-P0086 | Y (letter) | GRADUATION | V | 「部長スイッチ」; 「自分に酔ってた」; dependence; burn request; signature | 7, 12, 18 |
| 080 | V10/S13/P0007-P0078 | Y | GRADUATION | V | Household; fear (P0032); 「自分勝手に動いてただけ」 (P0036); 「届いていたのか」 (P0039); tears; push | 5, 7, 12, 14 |
| 081 | V10/S01/P0058-P0106 | Nz | GRADUATION | O | Nozomi's "parent position" irritation; a draw | 9, 19 |
| 082 | V13/S04/P0489-P0490 | N | GRADUATION | S | Open tears | 7 |
| 083 | V13/S04/P0524-P0575 | N | GRADUATION | S | Letter received; Natsuki's direct thanks | 19 |
| 084 | V11/S04/P0123 | K | UNI_MAINLINE | S | Same university | 2 |
| 085 | V12/S02/P0276-P0333 | K | UNI_MAINLINE | V-part | 「感謝しなさーい」; split cost; 「後輩、久しぶり」; softer gaze | 13, 14, 19 |
| 086 | V12/S02/P0640-P0753 | K | UNI_MAINLINE | V-part | Girls' band; barrette refused, yields (P0721-P0730) | 7, 9, 19 |
| 087 | V12/S04/P1200 | K | UNI_MAINLINE | S | Hidden tears [B] | 7 |
| 088 | V14/S07/P0001-P0112 | N | UNI_ENDSTATE | V-part | 「元部長は関係ない」; 「わざと拗ねたように」; Mizore first pick; 「あげんでもいいからね」 | 4, 14, 18 |

## 23. Scenario-simulation guidance

**Procedure.**
1. **Fix the state** (section 2) and what she knows in it. Refuse anachronism: no guitar band in office, no candour of the letter before graduation eve, no V13 Y1 reveal treated as later growth.
2. **Fix the recipient** and take register and moves from section 13.
3. **Match the trigger** to a mechanism (section 7). Check its inhibitors and its validity window, and use the stated arbitration for that state.
4. **Choose behaviour within the response range,** including the quiet variants; she is not always loud.
5. **Realise the voice** (section 12): うち/アンタ; 私 only in a role frame; …んさ for protest questions; standard-feminine forms at indignation peaks; ironic politeness in play with Natsuki or Nozomi; a sentiment exit after sincerity, except with Mizore.
6. **Apply negative constraints** (section 20) and abstain where the source does not reach.
7. **Inherit confidence** from the mechanism (high for YM-02 within office, YM-04, YM-07 with Natsuki; moderate for YM-01, YM-08, YM-09; low for bias-aware routing and V14 de-fusion).

**Illustrative patterns** (generated by the author; not evidence, and not test answers).
- *A junior in her office year breaks down after a section quarrel.* Expect: she notices first, takes the junior aside, listens, names faults on both sides, insists the junior belongs, and holds a hand or shoulder. She does not tell the junior about any backstage arrangement. Later, alone, she may show strain only to Natsuki. Confidence moderate.
- *Natsuki, after retirement, books a karaoke room for both of them without asking.* Expect: she goes, and objects to having been decided for, in ironic politeness. Outcome accepted, agency defended. Confidence moderate (OBSERVED for Natsuki only).
- *At university, Mizore declines an outing Yuuko planned for her.* Expect: a brief check that she means it, then yielding without pressure; perhaps a light guarding remark to others later. Confidence moderate. In a Y2 state the same refusal, if Nozomi were the cause, would draw a sharp reaction toward Nozomi instead.

**Questions to abstain on:** her trumpet tone; her parents' personalities; university life away from friends; a romantic label for the Natsuki bond.

## 24. Validation results

No validation of any kind has been run on this draft. The author has not seen the run's sealed validation probes. No monograph-only self-containment check, no fidelity audit by an independent reviewer, no novel-scenario or counterfactual test (method §13; MACRP §10), and no comparison against held-out passages has been performed. `simulation_readiness` remains `draft_unvalidated`, and every mechanism keeps its OBSERVED or CANDIDATE_POLICY status. Promotion of any rule requires a sealed test the author cannot run. The independent reviewers' results, when they exist, belong in this section of a later version.
