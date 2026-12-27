---
title: "RECIP-KUMIKO-KANADE — reciprocal-configuration audit of the Kumiko (historical) and Kanade (draft v0.2) models"
artifact_id: "RECIP-KUMIKO-KANADE"
artifact_type: macrp_reciprocal_model_audit
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "reciprocal-configuration auditor (stage 4)"
subjects: [Oumae Kumiko, Hisaishi Kanade]
reviewed_artifacts:
  - path: "series/sound-euphonium/04 Character Modeling/HIBIKE_KUMIKO_CHARACTER_MONOGRAPH.md"
    sha256: "6a4333baad1694b96955acb1f6297a98d9b43ab59f11b14d02eec98d5c03af47"
    role: "historical audited model (front matter historical_legacy); read-only; problems recorded as obligations"
  - path: "<working plane>/drafts/KANADE/HIBIKE_KANADE_CHARACTER_MONOGRAPH.md"
    sha256: "2b7a4812a8b71d0c101ddb4958bc63de0b89b5323ecbc7daef76f9fb56aefe20"
    role: "draft v0.2 (draft_noncurrent); problems recorded as required revisions for its author"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# RECIP-KUMIKO-KANADE — reciprocal-configuration audit

Abbreviations used below: **KUM** = the Kumiko monograph (historical, v0.3); **KAN** = the Kanade draft v0.2. "KUM l.NNN" = line number in KUM as frozen (sha256 above). Focalizer codes: K = Kumiko, Ka = Kanade, Ri = Ririka. Labels: [A] direct observation (incl. focalizer's represented thought), [B] self-report, [C] another character's perception, [D] analytical inference, [G] unresolved. Classifications follow COMMON_PACKET §3. "Relative to the models" means relative to KUM and KAN only; I did not open readings or ledgers, so I cannot say whether a finding is recovery of unretained evidence or integration of ledger evidence.

## 1. Receipt

- **Role.** Reciprocal-configuration auditor for the Kumiko–Kanade pair (brief `packets/RECIP-KUMIKO-KANADE.md`). I authored neither model. I edited neither.
- **Context separation.** Independent subagent context. I received no integrator diagnosis beyond the frozen packets.
- **Packet verification.** SHA-256 verified before reading and all matched: COMMON_PACKET_W2 (40eb9593…0c1), COMMON_PACKET (52dc497c…b31), AMENDMENT_A3 (f9b76c8a…642), AMENDMENT_A4 (f4c38a14…14fb8), RECIP-KUMIKO-KANADE (4e53ff10…46dc). Both reviewed artifacts matched the brief's values (front matter).
- **Inputs inspected.**
  - KAN: read in full (lines 1–1289).
  - KUM: lines 1–480, 580–630, 900–1000, 1110–1135, 1290–1700 and 1694–2294, located by name search for 奏/Kanade. The unread KUM lines (480–580, 630–900, 1000–1110, 1135–1290) contain no Kanade matches under that search.
  - No other baseline artifact, reading, ledger, index or audit was opened. AMENDMENT_A1 is cited by COMMON_PACKET_W2 but was not in my brief's read list; I did not open it.
- **Order.** I read both models first, then the source. In this audit the models are the objects under test, so source reading served as verification of their claims.
- **Source ranges actually read** (working-plane text files, via a range-print helper in my private scratch folder):
  - V08/S03/P0694-0712, P0713-0718, P0875-0883
  - V08/S04/P0675-0681, P1059-1065, P1105-1115, P1248-1254, P1255-1270, P1271-1276
  - V10/S12/P0618-0627
  - V11/S03/P1100-1107; V11/S04/P0562-0569
  - V12/S03/P0369-0376, P0459-0468, P0577-0589, P1012-1022, P1220-1236
  - V12/S04/P0405-0413, P0416-0432, P0436-0448, P0863-0871, P1086-1098, P1134-1138
  - V14/S06/P0017-0023, P0044-0053
  - V14/S10/P0038-0044, P0058-0063
  - V14/S12/P0040-0051; V14/S13/P0073-0088
  - V14/S14/P0268-0274, P0535-0545, P0546, P0547-0553, P0554-0568
  - V14/S15/P0076-0092; plus a paragraph count of V14/S15 (92 paragraphs).
  - Grep: 好きになってほしい / 好きになって in V08 (hits V08/S02/P0327 [irrelevant], V08/S04/P1110, P1266).
- **A4 disclosure.** Each window is the located paragraph ±≤5. Several windows are unions of overlapping ±5 windows around multiple locators the models cite within one exchange: V08/S04/P1255-1276; V12/S04/P0416-0432; V12/S03/P1220-1236; V14/S13/P0073-0088; V14/S14/P0535-0568; V14/S15/P0076-0092. These approach scene length. I flag them as a strain on the A4 bound rather than claim strict compliance. I did not read beyond them.
- **Could not check under A4** (recorded as limits, not widened):
  - KUM's "successors solve the problem by a method unlike hers" (V14/S14/P0629-0642);
  - KUM's Natsuki-row claim that Kumiko let "Kanade's theory of Natsuki" substitute for asking Natsuki;
  - KAN's V08/S03/P0887-0894 disclosure (relied on KAN's V check);
  - the story-time order of V14/S13 relative to V14/S12 (inferred [D] from content only);
  - any disclosure to Kumiko of Kanade's interrogation of Mayu.
- **Findings/drafts seen.** Only the two reviewed artifacts. No other `findings/` or `drafts/` file was opened.
- **Probe material seen.** None. I never opened `coordinator/`, `probes_custody/` or `test_admin/`.
- **A3 statement.**
  - (a) I never listed the runtime's shared session scratchpad directory or any subfolder.
  - (b) I never opened, read or ran any file there; in particular no `draw.py` and nothing in a `pd3` folder.
  - My only helper file is `_scratch/RECIP-KUMIKO-KANADE/rng.py`, which I wrote.
- **Auto-loaded instructions observed.**
  - The workspace `AGENTS.md` (workspace organization and version-control rules).
  - A user auto-memory index listing unrelated projects (BOOK☆WALKER, OCR gotchas, Gakuen, Yuru Camp).
  - An automatic git-status snapshot of another title's repository.
  - None was used for this audit. I ran no git.
- **Latent knowledge statement.** I recognize *Sound! Euphonium* and have general background familiarity with the characters from training data, including adaptation material. I did not use recalled events or details as evidence. Every source claim below rests on a paragraph I read, or is marked as a model's claim or as unchecked.
- **Model/effort settings.** The runtime reports model identifier [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]. Effort: UNKNOWN.
- **No web, no git.**

## 2. Sampled scope

**Selection rule.**
1. Every occurrence in which the two characters address, perceive or act on each other, where either model makes a load-bearing claim (state boundary, mechanism support, repair or breach, knowledge lock, address form, prediction anchor).
2. Paragraphs on the same occurrences that one model cites and the other omits.
3. Kumiko-focalized interiors that test KAN's claims about what Kanade misreads, and Kanade-focalized interiors that test KUM's claims about what Kumiko conceals or recognizes.

Priority went to passages the models already cite (A4).

**Occurrences sampled (24).**
- V08: proximity test; Mirei aftermath; contempt and Kumiko's appraisal; Kumiko's pre-audition challenge; parfait story and harmony request; Kanade's stated reasons; stairwell intervention; breach.
- V10: Kumiko's technical self-ranking.
- V11: liking routine; Mayu's withdrawal worry with Kanade as proxy.
- V12: short-straw warning; first non-selection; bench advocacy; friction ethic; alliance and "lying"; behind-the-gym exchange; national non-selection; photo note; 百パーセント.
- V14: office wish; projected mood and parity; recollected pre-Nationals interrogation; appointment; Kumiko's private verdict; belated address notice; jurisdiction refusal; handoff.

**What this sample cannot show.**
- Y1 winter (V10) and most V09 dyadic contact, which are thin in both models.
- Kumiko-side interiors in V14/S10 (Kanade-focalized).
- Anything Mayu- or Natsuki-focalized about the pair.
- Frequency claims (KAN's concordance counts were not recounted).
- Whether the ledgers already hold the occurrences KUM omits.

## 3. Directed perception table

Columns: what each model says one character perceives, believes or wants of the other in a given state; what the checked source shows (focalizer); and a disposition. "KUM —" means KUM makes no claim for that state.

| # | State (Kanade / Kumiko) | Direction | Model claim | Source check | Status | Disposition |
|---|---|---|---|---|---|---|
| D1 | Y1_DEFENDED / V08 | Ka→K | KAN E3: tests Kumiko with a forced choice; ends with ironic さすが (P0716). KUM l.1897: "senior recognition is specifically valued and tested". | V08/S03/P0697-0716 (K): staging confirmed; Kumiko asks herself what she is being tested on (P0697). At P0717 Kumiko hears the さすが as わざとらしい. At P0718 Kanade insists she really thinks Kumiko a person she can respect. | [A] conduct; irony is Kumiko's perception [C]; Kanade's sincerity claim is [B] | INDEPENDENT_CONFIRMATION (both). For KAN: NEW_COUNTEREXAMPLE to irony-by-marker at P0716; P0718 is uncited. RR-KANADE-13 |
| D2 | Y1_DEFENDED / V08 | Ka→K | KAN §6: "misjudged Kumiko as a senior who would smooth things over (P0879)". | V08/S03/P0879 (K): Kanade says she had taken Kumiko for a なあなあに処理するタイプ (lax, non-committal handling) and had **deliberately left Mirei with her** (わざわざここに残した), and that this "failed". Mirei was changed by Kumiko's listening. P0880: Kumiko replies with a harmony appeal: isn't it good that Mirei is cheerful? | [A] utterance; Kanade's strategy [B]; harmony appeal [A] | MATERIAL_CORRECTION (KAN): the misjudgment was about Kumiko's *effect*, not her harmony orientation. Also omitted: Kanade's instrumental use of Kumiko. RR-KANADE-02 |
| D3 | Y1_DEFENDED / V08 | K→Ka | KUM l.1569, l.1809: Kumiko "may initially seek harmony before understanding the injury"; "initially approaches Kanade through premature harmony" (no locator). | V08/S04/P1110-1112 (K): Kumiko asks Kanade to like Natsuki and adds "Natsuki is a good person". P1111 interior: she wants everyone to get along and wonders whether it is her own ego. P1114: Kanade, eyes averted: わかってますよ、そんなこと. P1266 interior: Kumiko calls that line the wrong one and herself a fool. | [A] | INDEPENDENT_CONFIRMATION with INCREASED_SPECIFICITY (KUM needs locators). For KAN, P1110-1114 is omitted from E6 and its knowledge column. RR-KANADE-03; RR-KUMIKO-02 |
| D4 | Y1_DEFENDED / V08 | K→Ka | KUM l.1467, l.1569: Kumiko notices strategic politeness and concealed injury. KAN OCC-021: Kumiko's 甘い reading. | V08/S04/P0678 (K): Kanade is immature yet believes she controls her emotions perfectly; Kumiko is *relieved* by this sign that she is a child (年相応の子供). P1061-1065 (K): Kumiko consciously imitates Asuka's probing (あすかの真似, P1064). She tells Kanade she first seemed like the senior who graduated in spring, but is "totally different": 詰めが甘い, and asks whether she plays selfish because it looks cool. | [A] Kumiko interior and speech | KUM: NEW_EVIDENCE relative to the model. It omits Kumiko's condescending-protective appraisal and the deliberate Asuka technique. RR-KUMIKO-09. KAN: ADDED_CONTEXT for the knowledge column (Kanade hears the Asuka comparison). RR-KANADE-03 |
| D5 | Y1_DEFENDED→REPAIRED / V08 | K→Ka | KUM l.1310: "understands the history and wound … spoken response begins with challenge". KAN E8: "this is Kitauji…; …頑張ってるよ". | V08/S04/P1252 (K): Kumiko recognizes the question as Kanade's middle-school bind. Spoken sequence: 甘い (P1257); futility argument: Taki cuts insufficient players regardless, so she merely threw away her chance (P1259); wrist grip and pull (P1260); villain-role reading (P1261); "not your middle school" (P1263); fringe brushed (P1264); nobody wants you to fail, nobody says you don't work hard (P1265); arm taken (P1267); 頑張ってるよ (P1268). | [A] | KUM §17.3: INDEPENDENT_CONFIRMATION. KAN E8: omits the opening futility challenge. RR-KANADE-03. KUM has an internal ordering contradiction. RR-KUMIKO-01 |
| D6 | Y1_REPAIRED→Y1_WINTER / V09-V10 | K→Ka | KUM —. KAN §16: Kumiko privately ranks herself above Kanade technically (V10/S12/P0622 [C]). | V10/S12/P0622 (K) confirmed: Kanade is excellent, but technically Kumiko is surely better. | [A] as Kumiko's appraisal; [C] about Kanade | KAN: INDEPENDENT_CONFIRMATION. KUM: omission (minor). RR-KUMIKO-09 |
| D7 | Y2_SPRING_THREAT / V11 | Ka→K | KAN KM-10: liking declarations are hedged; mock crying is a routine. | V11/S03/P1100-1107 (K): Kanade notes Kumiko has changed since becoming president, then "I like present-you too". Kumiko: お約束 (P1105). | [A] | INDEPENDENT_CONFIRMATION (KAN). KUM —. |
| D8 | Y2_SPRING_THREAT / V11 | Ka→K | KAN KM-7: relays Kumiko's norm to Mayu as Kumiko's view. | V11/S04/P0563-0568 (K): Kumiko sighs inwardly and falls silent (閉口した久美子, P0564). Kanade then speaks for her (P0565). Kumiko states the norm (P0566). Kumiko reads the handshake as Kanade reflecting on her own past (P0568, [C]). | [A] | INDEPENDENT_CONFIRMATION. ADDED_CONTEXT: Kanade acts as Kumiko's proxy when Kumiko is stuck. Neither model names this. RR-KANADE-12 |
| D9 | Y2_SPRING / V11-V12 | Ka→K | KAN §9.1: care as critique (貧乏くじ, specialist-only). | V12/S03/P0373-0375 (K): Kumiko is a person who *wants* to draw the short straw; "I thought you liked charity work". Kumiko denies ever volunteering (P0374). | [A] | KAN: INDEPENDENT_CONFIRMATION of an S-only item. KUM: Kanade's appraisal converges with KUM's overfunctioning mechanism (§17.6), which the model does not cite. RR-KUMIKO-04 |
| D10 | Y2_DEMOTED / V12 | Ka→K | KAN KM-6: わかってましたから. Its cost: "Kumiko cannot help". KUM: dyad row "what Kumiko gives: … senior availability"; Kanade modifier "name the defended effort". | V12/S03/P0462 (K): Kumiko knows this is Kanade's first non-selection and that she must follow up as a senior, but her brain will not work. P0463-0464: Kanade smiles and reassures *Kumiko*: 大丈夫ですよ。わかってましたから. | [A] | Care inversion. KAN: ADDED_CONTEXT (Kumiko-side impairment). KUM: NEW_COUNTEREXAMPLE to its dyad row. RR-KANADE-05; RR-KUMIKO-03 |
| D11 | Y2_DEMOTED / V12 | Ka→K | KAN KM-5: public advocacy beyond private parity; Kumiko pushes back. KUM —. | V12/S03/P0579-0588 (K). Kanade: the soli to Mayu is unthinkable if Taki is contest-first (P0579). Office and service should decide (P0582). Is Taki favouring a third-year? (P0584). Seniors 盲信 Taki (P0588). Kumiko publicly defends Taki (P0581, P0583, P0585), but her interior says she trusts Taki least of all (いちばん滝を信じきれていない, P0586). | [A] | KAN: INDEPENDENT_CONFIRMATION. ADDED_CONTEXT: Kanade voices aloud the doubt Kumiko privately holds. KUM: omission. RR-KUMIKO-03 |
| D12 | Y2_DEMOTED / V12 | Ka→K | KAN §6, §11: "treats Kumiko's concealment as a deliberate lie; Kumiko's interior shows unacknowledged hostility instead (V12/S04/P0441)" (listed as a misread / over-reading). | V12/S03/P1227-1232 (K): Kanade says 私は久美子先輩の味方です. Kumiko: many say so, but 私に敵はいない. Kanade: you've become 嘘が上手 since becoming president. Kumiko: not a lie. Kanade: "I'll let it stand". V12/S04/P0441 (K): triggered by Kanade's statement at P0440, Kumiko meets a sense of crisis she had **pretended not to notice** (気づかないふりをしていた) and her unconscious hostility (無意識の敵対心) toward Mayu. | [A] both | MATERIAL_CORRECTION (KAN): Kanade's detection is substantially accurate. Only the deliberateness is contested; the source's own wording mixes pretence and unconsciousness [G]. RR-KANADE-01 |
| D13 | Y2_DEMOTED / V12 | Ka→K | KAN KM-5: wants Kumiko on the soli; fears Mayu takes Kumiko's place. KUM —. | V12/S04/P0412 (K): Kanade would rather hear what Kumiko wants. P0417: Kumiko is too kind and should be angry. P0419: insult and mockery. P0423: Kanade asks whether Kumiko would push Mayu away if Kanade said yes. P0440: fear that Mayu meant to take over Kumiko's place. P0447: bias admission. | [A] | KAN: INDEPENDENT_CONFIRMATION of P0419, P0440, P0447. P0412, P0417 and P0423 (Kanade's explicit wants of Kumiko) are uncited. RR-KANADE-11 |
| D14 | Y2_DEMOTED / V12 | K→Ka | KAN §21: Kumiko's 同族嫌悪 reading [C]. KUM —. | V12/S04/P0406 (K): déjà vu with Kanade's hostility to Natsuki last summer, "but clearly different". P0407: Kumiko reads 黒江先輩 as wariness. P0409: her first hypothesis is Kanade's own seat. Kanade answers detachedly (P0410-0411). P0427: second hypothesis, that Mayu negates Natsuki's and Kumiko's words. Kanade: 半分正しい (P0431). The other half (P0440) is about Kumiko herself, and Kumiko does not reach it unaided. | [A] | Neither model records Kumiko's diagnostic trajectory with Kanade in Y2. For KUM: NEW_EVIDENCE consistent with its "motivated interpretation when self-implicated" mechanism. RR-KUMIKO-03, -09 |
| D15 | Y2_DEMOTED / V12 | K→Ka | KAN KM-6: Kumiko looks away; "to spare her" is [D]. | V12/S04/P0868 (K): Kumiko reads that Kanade's pride will not allow her agitation to be seen [C], then averts her eyes. | [A] gaze; [C] pride reading | INDEPENDENT_CONFIRMATION (KAN). KUM —. |
| D16 | Y2_DEMOTED / V12 | Ka→K | KAN §0.10, W3, §8: "Kanade gives Kumiko a photo note to carry as an amulet". | V12/S04/P1086-1098 (K): a selfie by Kaho, presented by Kaho to the two performing euphonists (Kumiko asks 私たちに？, P1086). Mayu is in the photo and is pleased (P1093, P1098). On the back are Kaho's message and Kanade's 隣に私がいなくて大丈夫です？ (P1094). Kanade asks Kumiko to keep it in her pocket お守り代わりに (P1096). | [A] | MATERIAL_CORRECTION (attribution and addressee). RR-KANADE-06 |
| D17 | Y2_DEMOTED (camp) / V12 | Ka→K | KAN KM-5, §5.1: parity; sets out to tease Kumiko; assumes Kumiko feels as she does. | V14/S06/P0048 (Ka): 自分と同じく複雑な心境であろう久美子 (projection). P0052 (Ka): Kumiko's skill is real, though juniors tend to look down on her for her soft manner (後輩から舐められがち); the two are hard to tell apart. | [A] Kanade interior | INDEPENDENT_CONFIRMATION. ADDED_CONTEXT: Kanade's appraisal of Kumiko's authority problem (P0052) is uncited. RR-KANADE-11 |
| D18 | Y2_DEMOTED (pre-Nationals) / V12 | Ka→K | KAN §6: she prides herself on noticing first that Kumiko was cornered (V14/S10/P0042). | V14/S10/P0042 (Ka): Mayu's question was too cruel for 部内の調和を求める久美子. Kanade's causal theory is that Kumiko's impassioned music-room speech came from Mayu's stance. Kumiko had recently been cornered, and Kanade noticed it before anyone. P0061-0062: demands Mayu win gold, or Kumiko is too unrewarded. | [A] Kanade interior; her theory of Kumiko [C] | INDEPENDENT_CONFIRMATION. ADDED_CONTEXT: KAN omits Kanade's harmony-seeker model of Kumiko and her causal theory of Kumiko's speech. RR-KANADE-02 |
| D19 | Y2_VP / V14 (pre-graduation) | K→Ka | KAN §17, KM-12: public rationale (support); private verdict unknown to Kanade. KUM —. | V14/S12/P0046-0049 (Ri). Public: they're close, and Kanade would be excellent as support. Kanade: "sounds like you're saying I can't be president". Kumiko: そういうんじゃないけどね. V14/S13/P0076 (K): 明らかに部長には向いていない; she works behind others. P0078-0081: Reina favours Kanade for skill. P0086: only Ririka can hold her 手綱. | [A] | KAN: INDEPENDENT_CONFIRMATION, with one addition: Kanade's probe was accurate and Kumiko's denial is a social edit. KUM: omits the dyad's institutional decision. RR-KANADE-10; RR-KUMIKO-05 |
| D20 | Y2_VP / V14 (retired, pre-graduation) | Ka→K | KAN KM-11: jurisdiction refusal; Kumiko over-carries. KUM §17.9: Kanade rejects inherited dependence; Kumiko apologizes and withdraws. | V14/S14/P0536-0568 (K). Offer (P0536). "Why should you?" (P0537-0540). "You will be gone from now on" (これからいなくなる, P0542). Shock and shame (P0543-0545). ごめん、出すぎた真似だったね (P0546). Kanade: Kumiko dislikes trouble (揉め事を嫌っている) and Ririka resembles her in kindness (P0547). As president Kumiko held too much alone (P0552). Kumiko's interior: she thought she had hidden her immaturity (P0555). Kanade's club view differs from hers; she herself had worked to nip conflict in the bud (争いの芽をつむ, P0561). | [A] | Both: INDEPENDENT_CONFIRMATION, and cross-model convergence. Kanade's view of Kumiko (overfunctioning, conflict-averse) matches KUM §17.6 and Kumiko's own interior. Neither model binds the two. RR-KUMIKO-04; RR-KANADE-02 |
| D21 | Y2_VP / V14 (retired) | K→Ka | KAN §18: "Kumiko does not notice the switch to 真由先輩 (V14/S14/P0271)". KUM §6.1: Kumiko notices "an unusual form of address". | V14/S14/P0270-0274 (K): Kumiko notices only now and asks since when (P0271). Kanade: 前からですよ, you just didn't notice (P0272). P0271 also places Mayu's absence as "until entrance exams end". | [A] | KAN: imprecise; she noticed belatedly. RR-KANADE-08. KUM: NEW_COUNTEREXAMPLE to address salience outside threat context. RR-KUMIKO-07 |
| D22 | Y2_HANDOFF / V14 (post-graduation) | both | KAN §9.1: accepts 北宇治を頼んだよ at equal eye level, unteasing. KUM l.987: "difficult to say: admitting how personally important Kanade's … continuation becomes"; l.1383: "trust behavioral". | V14/S15/P0077-0089 (Ka). Kumiko teases that Kanade will be lonely, and Kanade blushes (P0077-0078). Kumiko says plainly そりゃ寂しいよ, they were together so much (P0080). She is not worried; Kanade is しっかりしてる (P0082). Entrusts Kitauji (P0085). Kanade answers もちろんです, unteasing (P0088-0089). Kanade feels the same loneliness she hears in Kumiko's voice (P0089). Section ends at P0092. | [A] | KAN: INDEPENDENT_CONFIRMATION; valid_until is off by two paragraphs. RR-KANADE-07. KUM: NEW_COUNTEREXAMPLE to l.987 in this state. RR-KUMIKO-08 |

## 4. Reciprocity and asymmetry findings

**R1 — Diagnosis runs both ways, and the direction reverses over time.** (Most material.)
- KUM casts Kumiko as the one who sees behind Kanade's performance (l.1467, l.1569). KAN partly records Kanade seeing through Kumiko.
- The source shows a stable, mostly accurate Kanade reading of Kumiko's concealments from Y2:
  - "no enemies" vs 嘘が上手 (V12/S03/P1228-1232), confirmed in substance by Kumiko's interior (V12/S04/P0441);
  - public defence of Taki vs private distrust (V12/S03/P0583-0586);
  - "can't be president?" vs Kumiko's private verdict (V14/S12/P0048-0049 vs V14/S13/P0076);
  - "you carried too much alone" vs Kumiko's belief that she had hidden it (V14/S14/P0552, P0555);
  - the inferred quarrel with Reina (V12/S03/P1014-1016).
- KUM omits the whole pattern. KAN records the occurrences but misfiles the central one as a misread (D12).
- Kumiko's diagnosis of Kanade, strong in V08, is only half-right in V12, and Kanade grades it (半分正しい, V12/S04/P0431). The missing half implicates Kumiko herself.
- Classification: RIVAL_INTERPRETATION resolved from source against KAN §6/§11. For KUM: NEW_EVIDENCE, consistent with its own self-implication mechanism (§17.7), not yet integrated at dyad level.

**R2 — The V08 repair: agreement on the breach, divergence on sequence.**
- Both models agree the breach is Kumiko's specific recognition of effort.
- KUM contradicts itself on ordering:
  - l.599, l.987, l.2097, l.2113 and Example B (l.2134) prescribe recognition first;
  - l.457, l.1310-1312, l.1461, l.1695 and l.1898 say spoken challenge precedes validation.
- The source supports the second. Kumiko's first substantive move against Kanade's defence is an Asuka-modelled challenge (V08/S04/P1061-1065). Next comes a harmony request (P1110-1112), which she later repudiates (P1266). At the stairwell she again challenges first: 甘い, futility, villain role, "not middle school" (P1257-1263). Recognition comes last (P1265-1268).
- KAN's E8 starts the intervention at P1263 and drops the futility argument (P1259), so KM-2's override list is incomplete.
- Which element broke the defence stays open: futility, reframe and recognition arrive in one turn sequence.

**R3 — Harmony vs friction: a shared axis that neither model binds.**
- Kanade's model of Kumiko as harmony-seeking is stable across states:
  - なあなあ (V08/S03/P0879);
  - 調和を求める (V14/S10/P0042);
  - 揉め事を嫌っている (V14/S14/P0547).
- Kumiko's own interior concurs:
  - みんなで仲良く, perhaps her ego (V08/S04/P1111);
  - 争いの芽をつむ as president (V14/S14/P0561).
- KAN has the friction ethic (KM-11) but not Kanade's model of Kumiko. KUM has "premature harmony" (no locator) but not Kanade as its observer.
- The pair's late-state exchange is exactly this axis: Kanade states the friction ethic and Kumiko recognizes the difference (P0560-0561). Both models should cite it.

**R4 — Care inversion on non-selection.**
- At Kanade's first non-selection, Kanade reassures Kumiko while Kumiko's senior function fails (V12/S03/P0462-0464). At the national roster, Kumiko averts her gaze (V12/S04/P0868).
- KAN puts the cost only on Kanade's containment. KUM's dyad row predicts specific recognition and availability.
- KUM's generic personal-stake rule (§23.2 step 6) would explain the failure, but KUM states no precedence between that rule and the Kanade modifier (§19.3). As written, the two KUM sections predict different things.

**R5 — Partisanship and alliance refusal.**
- Kanade's alliance claim and Kumiko's refusal (V12/S03/P1225-1228) are in KAN and absent from KUM.
- The asymmetry the source shows: Kanade speaks the partisan doubt (P0579, P0584, P0588) that Kumiko holds privately (P0586) and publicly disowns. Kanade functions as Kumiko's unlicensed spokesperson, both here and as proxy to Mayu (V11/S04/P0564-0565).
- Neither model states this role.

**R6 — Kanade's words as the trigger of Kumiko's self-recognition.**
- V12/S04/P0440 → P0441 is a causal link between the two interiors: Kanade's stated fear surfaces Kumiko's hostility toward Mayu.
- KAN's knowledge lock on P0441 is correct that Kanade is never told. But it omits that Kanade suspected the rivalry (P1230) and caused the recognition.
- KUM's §17.7 cites V11/S04 for motivated interpretation and never this occurrence. INTEGRATION gap for KUM (ledger status unknown).

**R7 — Touch is asymmetric and phase-specific.**
- V08: Kumiko initiates grounding touch and Kanade accepts in crisis: wrist and pull (V08/S04/P1260), fringe (P1264), arm (P1267), then Kanade clings (P1271).
- V12: Kanade initiates and Kumiko moderates (V12/S03/P1223-1225; P1235).
- V14/S15: Kumiko's shoulder tap is accepted ceremonially (P0084).
- KUM cites only the V08 grip (§15.3). KAN's KM-9 receiving list omits all Kumiko-initiated touch, which bounds its "being closed upon is unwelcome" claim.

**R8 — Address-form perception.**
- Kumiko reads 黒江先輩 as wariness (V12/S04/P0407), consistent with KAN's KM-4.
- Kumiko misses the 真由先輩 switch for weeks (V14/S14/P0271-0272). KAN records the switch timing correctly. KUM's address-salience claim (§6.1) needs a threat-context condition.

**R9 — Humour direction.**
- KAN records the V14 reversal: Kumiko out-teases, Kanade blushes (V14/S14/P0564-0568; V14/S15/P0077-0078).
- KUM's Kanade voice row lists only soft questions, patient attention and precise recognition. It cannot generate the attested late-state teasing.
- KAN's backport rule forbids "Kumiko's successful counter-teasing before V14/S14". It rests on absence across many banter opportunities. Earlier Kumiko counter-moves exist that do not fluster Kanade: the parfait overload (V08/S04/P1109, Kanade grimaces) and the katakana flat retort (V12/S03/P1022).

**R10 — Legitimate perspective divergence (no fault).**
- Kumiko's [C] readings of Kanade (pride, P0868; 同族嫌悪 and anger at her past self, V12/S04/P0420-0421; reflection, V11/S04/P0568) and Kanade's [C] readings of Kumiko (cornered, V14/S10/P0042; projection, V14/S06/P0048) stay correctly bounded by focalizer in KAN.
- KUM does not record them at all. That is omission, not contradiction.

## 5. Phase table

Story order. "Index" is the state each model assigns. Backport check is per model.

| Phase | valid_from → valid_until | Triggering occurrences (checked) | KUM index | KAN index | Consistency / backport |
|---|---|---|---|---|---|
| PH-1 First contact | V08/S02/P0466 → V08/S03/P0697 | Arrival (KAN-verified; not re-read) | `KUMIKO@V08` (undivided) | `KANADE@Y1_ENTRY` | Consistent. KUM gives no dyad content. |
| PH-2 Testing / defended | V08/S03/P0697 → V08/S04/P1254 | Proximity test (V08/S03/P0697-0718). Mirei aftermath (P0879-0883). Contempt and Kumiko's relief (V08/S04/P0677-0678). Asuka-modelled challenge (P1061-1065). Story, harmony request, わかってますよ (P1105-1114). Stated reasons (P1248-1253). | `KUMIKO@V08` | `KANADE@Y1_DEFENDED` | KAN's knowledge column omits the harmony request and the Asuka comparison. KUM's "premature harmony" has no locator. No backport in either. |
| PH-3 Breach and repair | V08/S04/P1255 → P1284 | P1257-1276 | `KUMIKO@V08` | transition to `Y1_REPAIRED` | Agree on breach. KUM ordering is self-contradictory; KAN omits the futility challenge. |
| PH-4 Attached teasing seniority | V08/S04/P1284 → V11/S02/P0800 | Technical self-rank (V10/S12/P0622). Liking routine already お約束 by V11/S03/P1105. | `V08` → `V09-V10` | `Y1_REPAIRED`, `Y1_WINTER` | Thin in both. No backport. |
| PH-5a Partisan alliance, spring | V11/S02/P0800 → V12/S03/P0403 | Proxy (V11/S04/P0563-0568); liking routine (V11/S03/P1100-1107) | `KUMIKO@V11` | `Y2_SPRING_THREAT` | KUM gives no dyad content for this phase. |
| PH-5b Partisan alliance under demotion | V12/S03/P0403 → V14/S10/P0063 | Care inversion (V12/S03/P0462-0464). Bench (P0577-0588). Friction ethic (P1014-1021). Alliance and "lying" (P1222-1232). Behind the gym (V12/S04/P0405-0447). National roster (P0868). Tokens (P1086-1098, P1134-1138). Kanade-focal interiors (V14/S06/P0048-0052; V14/S10/P0042, P0061-0062). | `KUMIKO@V12` | `Y2_DEMOTED` | KUM absent at dyad level. KAN is consistent except D12 and D16. No intimacy backport in KAN: liking stays hedged until V14. |
| PH-6 Post-scarcity and succession design | V14/S10/P0063 → V14/S12/P0050 (V14/S13 deliberation precedes the ask in story time [D]) | Appointment (V14/S12/P0040-0051); private verdict (V14/S13/P0073-0088) | No KUM state cleanly covers V14 pre-graduation material. KUM's V12 runs "through … graduation", but KUM cites no V14/S12-S13 locators. | `Y2_POST_NATIONALS` → `Y2_VP` | KUM gap. KAN consistent; it correctly locks the verdict from Kanade. |
| PH-7 Post-role, pre-graduation | V14/S14 (winter) | Belated address notice (P0270-0274). Jurisdiction refusal, ごめん, Kanade's diagnosis, friction ethic, Kumiko's teasing, blush (P0536-0568). Time markers: これからいなくなる (P0542), 上履き until she stops coming to school (P0556), 受験 (P0271). | `KUMIKO@V14_POSTGRAD` (defined as post-graduation) | `Y2_VP` ("retired Kumiko") | **State mislabel in KUM.** KAN correct. KUM's validation row (l.2188) and Example E inherit the label. |
| PH-8 Handoff (post-graduation) | V14/S15/P0076 → P0092 | P0077-0092 | `KUMIKO@V14_POSTGRAD` | `Y2_HANDOFF`, valid_until P0090 | KAN off by two paragraphs (section ends at P0092). KUM's locator range is correct. |

**Backporting verdict.**
- KAN: no backport of later intimacy or reconciliation found. Its 真由先輩, office and humour-reversal rules are dated correctly. One rule (R9) is an over-hard absence rule.
- KUM: no explicit backport. But its Kanade rows are un-indexed by state (§13 row, §19.2 row, §19.3 modifier, §20.2 constraints) and will be applied to V11–V12 scenarios they were never built from.

## 6. Joint predictions

Each situation gives what KAN predicts for both characters, what KUM predicts for both, mutual consistency, the attested analogue (if any) and any third-party or institutional dependency. All outputs below are planning statements, not evidence.

**J1 — Ordinary, PH-5b (`Y2_DEMOTED` / `KUMIKO@V12`): Kanade claims to be on Kumiko's side against Mayu.**
- KAN: Kanade makes a hedged alliance claim with touch (KM-5, KM-9). If Kumiko deflects, Kanade reads concealment, says so politely, and lets it stand.
- KUM: Kumiko edits her exterior (§4.1B) and denies or softens. Her private appraisal is sharper. Her motivated interpretation is active (§17.7).
- Consistency: compatible. Both yield Kumiko's denial and Kanade's detection.
- Attested analogue: V12/S03/P1222-1232.
- Divergence in labelling only: KAN calls Kanade's reading a misread; under KUM's own mechanism it is a hit (RR-KANADE-01).
- Third party: Mayu (scarce soli); institution: Taki's audition.

**J2 — High-stakes, PH-5b: both learn on the same day that Kanade is out of A and Kumiko has lost the soli.**
- KAN: Kanade pre-empts with わかってましたから, seeks no comfort, and may later seek Kumiko out to tease (KM-6).
- KUM, two paths:
  - the dyad modifier (§19.3, §23.4) predicts Kumiko names Kanade's defended effort;
  - the personal-stake rule (§23.2 step 6) predicts bodily disturbance and impaired care.
- Consistency: **inconsistent** unless KUM's personal-stake rule is given precedence. KAN plus KUM-step-6 matches the source (V12/S03/P0462-0464; V12/S04/P0868); KAN plus KUM-dyad-row does not.
- Third party: Taki's roster; the tuba-balance change (per KAN §0.4).
- Required: RR-KUMIKO-03.

**J3 — High-stakes, PH-2 (`Y1_DEFENDED` / `KUMIKO@V08`): Kumiko suspects Kanade will hold back in the audition.**
- KAN: Kanade denies with irony and keeps the polite frame. Self-limitation is possible (KM-2).
- KUM: Kumiko probes and challenges, at risk of a premature harmony appeal (§21.5).
- Consistency: compatible, and both are attested (V08/S04/P1061-1065, P1110-1114).
- Neither model alone produces the repair. It needed Natsuki's interruption and refusal and Taki's deferral (per KAN E7/E8; not re-read by me beyond P1248-1276).
- Joint prediction must condition on a third party with standing to refuse the gift, and on an institution that offers a re-audition.

**J4 — Ordinary, PH-7 (`Y2_VP` / retired Kumiko): Kumiko offers to sort out a juniors' dispute.**
- KAN: polite refusal on successor principle, affectionate diagnosis of Kumiko's over-carrying, touch on Kanade's terms; possible blush if Kumiko then expresses liking.
- KUM: help reflex, then on refusal shame, ごめん and withdrawal (Example E).
- Consistency: consistent, and attested (V14/S14/P0536-0568).
- KUM's state tag for this situation is wrong (RR-KUMIKO-06): a simulator using KUM's state table would load post-graduation context (university-age life) into a still-enrolled retiree.

**J5 — Ordinary, PH-7/PH-8: Kumiko teases Kanade about missing her.**
- KAN: Kanade blushes, covers with self-praise or counter-tease, turns her face away (KM-10).
- KUM: the Kanade voice row (soft question, patient attention, recognition) does not generate Kumiko as the teaser. The generic mock-politeness/teasing capacity (§7.1) is not linked to Kanade.
- Consistency: **divergent on Kumiko's side.** KAN's prediction about Kumiko is better supported than KUM's own (V14/S14/P0564-0567; V14/S15/P0077-0080).
- Required: RR-KUMIKO-10.

**J6 — High-stakes, PH-5a (`Y2_SPRING_THREAT` / `KUMIKO@V11`): Mayu, with both present, worries aloud that she may cost one of them a seat.**
- KAN: logistic reassurance and the norm relayed as Kumiko's view, then a pledge and handshake (KM-7, by state).
- KUM: refusal to be made the author of the withdrawal; insistence on honest participation (Example C).
- Consistency: compatible, but KUM over-predicts Kumiko's initiative. In the attested case Kumiko falls silent first and Kanade speaks for her (V11/S04/P0563-0566).
- Joint model: when Mayu repeats the offer, Kanade is the likelier first speaker. Kumiko states the norm when prompted.
- Third party: Mayu; institution: the audition and euphonium seat count.

**Third-party/institution summary.** Every Y2 dyad behaviour sampled is mediated by Mayu and the audition system. The V08 repair depended on Natsuki and Taki. The V14 states depend on the officer-appointment system and Ririka. No sampled dyad conduct in Y2 is free of a third party.

## 7. Required revisions and obligations

### 7.1 Required revisions for the Kanade draft (author: KAN's integrator)

- **RR-KANADE-01 (material).** Remove V12/S03/P1230 from "misses or misreads" (§6) and "over-reading Kumiko" (§11).
  - Recode it as accurate detection of a concealed rivalry, with deliberateness contested [G]. Basis: Kumiko's interior uses both 気づかないふりをしていた and 無意識の敵対心 (V12/S04/P0441), and shows private distrust of Taki behind her public defence (V12/S03/P0583-0586).
  - Record that Kanade's P0440 statement triggered Kumiko's P0441 self-recognition.
  - Requalify the §0.7 lock: Kanade suspects but never receives confirmation.
  - Adjust the KM-5 characteristic errors accordingly.
- **RR-KANADE-02.** Add Kanade's persistent model of Kumiko to §6 and §19.
  - Content: harmony-seeking, conflict-averse, short-straw-drawing, over-carrying. Locators: V08/S03/P0879; V12/S03/P0373-0375; V14/S10/P0042; V14/S14/P0547, P0552.
  - Add the convergent Kumiko interiors (V08/S04/P1111; V14/S14/P0555, P0561).
  - Rewrite "misjudged Kumiko as a senior who would smooth things over". She expected Kumiko to handle Mirei laxly (なあなあ) so that Mirei would stay unchanged, and had left Mirei with her deliberately. The plan "failed" because Kumiko's listening changed Mirei. Record this instrumental use of Kumiko under KM-8 or KM-2.
- **RR-KANADE-03.** Complete the V08 sequence in E6, E8, KM-2 and the `Y1_DEFENDED` knowledge column. Mark which elements are author-verified.
  - Kumiko's Asuka-modelled challenge and her comparison of Kanade to the graduated senior (V08/S04/P1061-1065).
  - Kumiko's harmony request and Kanade's averted わかってますよ (P1110-1114); currently S-only within OCC-022.
  - The stairwell's opening 甘い and futility argument (P1257-1259) and the villain-role line (P1261), before P1263.
  - Add the futility argument to KM-2's overrides. Keep "which element broke the defence" open.
- **RR-KANADE-04.** KM-9 receiving side: add Kumiko-initiated touch accepted in crisis (V08/S04/P1260, P1264, P1267; Kumiko-focalized, Kanade interior absent) and the handoff shoulder tap (V14/S15/P0084). Bound "being closed upon is unwelcome": Kumiko in crisis or ceremony is an observed exception.
- **RR-KANADE-05.** KM-6: add V12/S03/P0462-0464. The pre-emptive acceptance is addressed as reassurance *to Kumiko* while Kumiko's interior shows she cannot produce a senior's follow-up. "Kumiko cannot help" has a Kumiko-side cause too. Record the care inversion.
- **RR-KANADE-06.** Photo and amulet (§0.10, W3, §8, OCC-071): Kaho's selfie, presented by Kaho to the two performing euphonists including Mayu (V12/S04/P1086, P1093, P1098). Kanade wrote one message on the back (P1094) and gave the お守り代わりに instruction (P1096). Do not describe it as Kanade's gift to Kumiko alone.
- **RR-KANADE-07.** `KANADE@Y2_HANDOFF` valid_until and OCC-088 range: V14/S15 runs to P0092 (P0091-0092 Kanade-focalized). Change "P0090 (end of evidence)".
- **RR-KANADE-08.** §18 other-side asymmetries.
  - Kumiko notices the 真由先輩 switch belatedly and asks since when (V14/S14/P0271); Kanade answers 前からですよ (P0272). Replace "does not notice".
  - "Kumiko never learns … the interrogation" is an absence in inspected material. Label it as an evidence gap, not a fact.
- **RR-KANADE-09.** Soften the backport rule "do not use Kumiko's successful counter-teasing before V14/S14" to an observation with an opportunity note. Cite the earlier non-flustering counter-moves (V08/S04/P1109; V12/S03/P1022).
- **RR-KANADE-10.** KM-12 and §17: record that Kanade's probe (V14/S12/P0048) was accurate. Kumiko's denial (P0049) is contradicted by her private verdict (V14/S13/P0076). State the story-order inference (S13 deliberation precedes the S12 ask) as [D].
- **RR-KANADE-11.** KM-5: add Kanade's explicit wants of Kumiko and her appraisal of Kumiko's standing.
  - Hear what Kumiko wants (V12/S04/P0412); Kumiko should be angry (P0417); the conditional push-Mayu-away test (P0423).
  - Kumiko's authority problem with juniors (V14/S06/P0052).
- **RR-KANADE-12.** KM-7 and KM-5: name the proxy pattern. When Kumiko falls silent before Mayu's offers, Kanade speaks for her and relays her norm (V11/S04/P0563-0566). Under-licensed spokesperson role also at V12/S03/P0579-0588.
- **RR-KANADE-13.** E3, §12: the さすが at V08/S03/P0716 is perceived as わざとらしい by Kumiko (P0717 [C]). Kanade immediately claims sincerity: she really thinks Kumiko respectable (P0718 [B]). Mark this instance [G] in the irony-marker table rather than as verified irony.

### 7.2 Obligations for the held historical Kumiko monograph (no edit requested or made)

Recorded for a future run. The monograph stays read-only.

- **RR-KUMIKO-01 (obligation; material).** Resolve the internal ordering contradiction in the Kanade dyad.
  - l.599, l.987, l.2097, l.2113 and Example B l.2134 prescribe recognition before correction.
  - l.457, l.1310-1312, l.1461, l.1695 and l.1898 state that challenge precedes spoken validation.
  - Source: V08/S04/P1061-1065, P1110-1112, P1257-1263, P1265-1268.
  - Add the futility argument (P1259) as a repair-channel element.
- **RR-KUMIKO-02 (obligation).** Give "premature harmony" with Kanade (l.1569, l.1809) its locators. These are V08/S04/P1110-1112 and Kumiko's repudiation at P1266, with the Mirei-side appeal at V08/S03/P0880. Record Kanade's counter-appraisal of Kumiko as なあなあ (P0879).
- **RR-KUMIKO-03 (obligation; material).** Add the Y2 phase to the Kanade dyad row and modifier. KUM's own self-implication mechanisms (§17.7, §23.2 step 6) explain this phase, but its dyad rows contradict it. State the precedence of the personal-stake rule over the Kanade modifier. Occurrences:
  - alliance claim and refusal, with the "no enemies"/嘘が上手 exchange (V12/S03/P1222-1232);
  - public defence of Taki against Kanade's critique while privately distrusting him (P0579-0586);
  - Kumiko's half-right diagnosis of Kanade (V12/S04/P0406-0431);
  - Kanade's words surfacing Kumiko's hostility (P0440-0441);
  - failed follow-up at Kanade's first non-selection (V12/S03/P0462) and averted gaze (V12/S04/P0868);
  - tokens (P1086-1098, P1134-1138).
- **RR-KUMIKO-04 (obligation).** Add Kanade as an observer of Kumiko in "what Kumiko receives". These are source-internal [C] confirmations of KUM's overfunctioning and thought–speech-gap mechanisms (integration):
  - V12/S03/P0373-0375 (short straw);
  - V14/S14/P0547, P0552 (conflict-averse, over-carrying), with Kumiko's P0555 and P0561;
  - V14/S10/P0042 (harmony-seeking, cornered).
- **RR-KUMIKO-05 (obligation).** Add the succession decision: Kumiko's private verdict, Reina's dissent and the reins rationale (V14/S13/P0073-0088); public rationale and denial (V14/S12/P0046-0049). It instantiates the thought–speech gap and architectural leadership in the dyad.
- **RR-KUMIKO-06 (obligation; material).** Correct the state boundary.
  - `KUMIKO@V14_POSTGRAD` is defined as post-graduation, but the successor-jurisdiction correction is pre-graduation and post-retirement: これからいなくなる (V14/S14/P0542); 上履き still in use (P0556); 受験 (P0271).
  - Split it into a retired-student state and a post-graduation state (V14/S15 handoff).
  - Also assign the V14/S12-S13 presidency-era material to a state.
  - Relabel validation row l.2188 and Example E.
- **RR-KUMIKO-07 (obligation).** Condition the address-salience claim (§6.1) on threat context. Kumiko reads 黒江先輩 as wariness (V12/S04/P0407) but misses 真由先輩 until V14/S14/P0271-0272.
- **RR-KUMIKO-08 (obligation).** Index the §13 Kanade row ("difficult to say: admitting how personally important Kanade's … continuation becomes") by state. At V14/S15/P0077-0080 Kumiko raises the loneliness theme herself and says it plainly.
- **RR-KUMIKO-09 (obligation).** Add Kumiko's Kanade-directed appraisals to the dyad row's notice and misread columns:
  - Asuka-likeness, then contrast, and the deliberate Asuka technique (V08/S04/P1064-1065);
  - relief at Kanade's immaturity (P0678);
  - technical self-ranking (V10/S12/P0622);
  - first-hypothesis self-interest reading in Y2 (V12/S04/P0409);
  - [C] readings of Kanade's anger (P0420-0421).
- **RR-KUMIKO-10 (obligation).** Add Kumiko teasing Kanade (V14/S14/P0564-0567; V14/S15/P0077) to the Kanade voice row, by state.
- **RR-KUMIKO-11 (obligation).** In §15.3, add Kumiko moderating Kanade-initiated touch (V12/S03/P1223-1225; P1235) beside the V08 grip.
- **Confirmed in KUM (no obligation).**
  - The V08 wrist grip during challenge (P1260).
  - Kumiko's apology and withdrawal at V14/S14 (ごめん…, P0546; shame P0545).
  - The handoff range V14/S15/P0077-0092.
  - "Kanade's testing increases Kumiko's effort to see behind performance" (V08/S03/P0697; V08/S04/P1064).

No obligation is recorded for the Reina, Shuuichi or Asuka models. KUM's Asuka material is touched only through Kumiko's Asuka-imitation (D4), which is a Kumiko-side gap.

## 8. Verdict

**Configuration verdict: PASS_WITH_REQUIRED_REVISIONS for the Kanade draft; reciprocal consistency PARTIAL. The historical Kumiko model carries recorded obligations.**

- **Y1 (PH-2 to PH-3) and post-role (PH-7 to PH-8): mutually consistent on the shared occurrences.** Every load-bearing locator I checked from either model exists and says what it is cited for. Exceptions: the Kanade draft's misfiled "lying" misread (RR-KANADE-01), the photo attribution (RR-KANADE-06) and the handoff end locator (RR-KANADE-07).
- **Y2 partisan phase (PH-5a/5b) and succession design (PH-6): the Kumiko model has no dyad-level account.** Its un-indexed Kanade rows predict recognition and availability where the source shows care inversion, alliance refusal and Kanade out-reading Kumiko. Joint prediction there is reliable only from the Kanade draft plus the Kumiko model's generic self-implication rules.
- **State indexing conflict.** The Kumiko model's `V14_POSTGRAD` mislabels the pre-graduation jurisdiction scene that both models treat as a key late-state test (RR-KUMIKO-06).
- **Joint predictions:** four of six are consistent. Two diverge (J2 care on non-selection; J5 humour direction), and in both the Kanade draft's prediction about Kumiko fits the source better than the Kumiko model's dyad row.
- **No fabricated locators or personal details were found in either model.**
- **Re-review.** RR-KANADE-01, -03 and -05 change mechanism support and should be re-reviewed. The rest are bounded corrections. The Kumiko model should not be used as the reciprocal counterpart for Y2 Kanade scenarios until RR-KUMIKO-01, -03 and -06 are discharged in a future run.
