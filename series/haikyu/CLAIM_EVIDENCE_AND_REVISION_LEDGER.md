---
title: "Haikyu!! — Claim, Evidence and Revision Ledger"
artifact_id: HQ_CLAIM_LEDGER
artifact_type: claim_evidence_revision_ledger
version: "1.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: HQ-INITIAL
authority_scope: "INITIAL-generation register rules and current view, plus the rows accepted through the frontier recorded in CURRENT_STATE_AND_CORPUS_MAP.md"
source_boundary: "Japanese colour-edition main V01–V45 in accepted order; the admitted frontier is stated in CURRENT_STATE_AND_CORPUS_MAP.md. 10th Chronicle and Final Guidebook are a separately admitted lane"
created: 2026-11-07
last_updated: 2026-12-27
---

# Claim, evidence and revision ledger

## Responsibility

Route exact evidence to full arguments, retain counterreadings and record changing interpretations. This register began with zero narrative evidence, claims or forecasts. Evidence and claims enter with each accepted volume, and the current view gives their present wording. Source inventory rows are administrative provenance, not literary findings.

## Schemas and revision vocabulary

| Record / prefix | Required fields |
|---|---|
| Evidence `HQ-E-nnnn` | Witness/version/digest route; human chapter/page/panel/balloon; deterministic image/member mapping; crop/spread identity if used; channel and inspection lane; observation/short quote/paraphrase; quotation status; frontier; retrieval result/date; full argument; limits |
| Claim `HQ-C-nnnn.vN` | Proposition; warrant class; source/epistemic boundary; confidence/reason; support; counterevidence; strongest rival; falsifier/discriminator; current analytical home; action/character/visual/specialist/model dependencies |
| Revision `HQ-R-nnnn` | Old/new versions and formulations; PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN; decisive evidence; alternative disposition; propagation status; reviewer/date |
| Dispute `HQ-D-nnnn` | Incompatible claims/routes; witness/edition; suspected cause(s); live explanations; needed evidence; current limit; resolution history |
| Forecast `HQ-F-nnnn` | Prospective prediction/rival; known boundary/exposure; frozen exact input/output; target unexposed source; later evidence/outcome; independent evaluator; diagnostic opportunity and confounds |

Warrant classes: OBSERVATION, SELF_REPORT, NARRATOR_PRESENTATION, INFERENCE, HYPOTHESIS, CONTRADICTION, EXTERNAL_REFERENCE, EVALUATION, UNRESOLVED. Confidence: high/moderate/low/unresolved with reason. Quote states: EXACT_VERIFIED, WORKING_TRANSCRIPTION, PARAPHRASE; OCR alone cannot earn EXACT_VERIFIED.

Dispute types distinguish witness/edition, page mapping, chronology/timing, knowledge asymmetry, report reliability, role/audience, rendering convention, interpretation, missing evidence and possible textual inconsistency. Keep unresolved alternatives rather than harmonize them.

## Update and preservation

Write the developed source-facing argument first, including causal links, ordinary contexts, Japanese ambiguity and serious alternatives. The ledger records its route; it never replaces the argument. Test retrieval for central evidence in the locked witness.

Append claim versions and revisions, preserving former formulations and full routes. A meaningful change reviews every named downstream dependency, not just the current summary. Correcting a locator preserves old/new mapping and tests equivalence; changed evidence requires substantive revision.

Freeze prospective forecasts before exposure; otherwise label RETROSPECTIVE_CONSISTENCY_TEST. Synthetic outputs stay separate and never count as primary observations or independent support. Current-view pointers can move after acceptance; frozen readings and predictions cannot be silently edited.

## Current view

Frontier: end of V10; V01 to V05 reconciled in [checkpoint 01](checkpoints/HQ_CP01.md). Evidence, rivals, tests and settled claims: [V01–V05](ledgers/HQ_CLAIM_EVIDENCE_V01_V05.md) and [V06–V10](ledgers/HQ_CLAIM_EVIDENCE_V06_V10.md) partitions.

| Live claim | Present wording | Confidence |
|---|---|---|
| HQ-C-0002.v8 | The freak quick, in which Hinata does not follow the ball, beat most blocks and wears out with familiarity: stopped by plan in V04 (HQ-C-0021), by a forecast, a call and three timely jumps in V08 (i0119–i0123), and by one tall blocker who started late in V09 (i0175–i0178). No page of V10 was found on which it is played. The pair replace it by one whose toss is meant to stop at the hitter's highest point, and no page of V10 shows that toss working in a match as designed: too short, too long and repaired with the left hand, beyond the arm (V10 i0092–i0095, i0121). Limit: sets whose rallies are not drawn | high for the cases |
| HQ-C-0003.v1 | Kageyama's regard for Hinata's ability precedes their cooperation | high |
| HQ-C-0005.v1 | That the last toss of his middle-school final was refused is Kageyama's belief, unconfirmed by a teammate | high as belief, moderate as fact |
| HQ-C-0007.v2 | Most attacks credited to one player depend on several people, opponents included. A question to ask of each point, no law; serves are the clearest exceptions | high for the cases |
| HQ-C-0008.v4 | Tanaka's rule makes everyone on this side of the net an ally and help the purpose of a team, and says nothing about selection. Errors in official matches are met with help and a limit on regret, an actual error of Yamaguchi's with a renewed demand (V08 i0041). The last ball of the lost match is denied the name of an error (V08 i0132), and no blame by a teammate was found in V08 i0126–i0187. How an error that decides a match is borne stays open | high for content and cases, moderate for effect |
| HQ-C-0010.v6 | Hinata believes in the toss from V02 on and once denies distrusting it (V04 i0106); Nekomata infers absolute trust in it (V04 i0067), and Oikawa and Iwaizumi use the word of Kageyama (V08 i0131, i0137). In V10 Hinata tells Yachi that he had felt Kageyama to be a partner (i0040), and the elder Ukai that he is an amazing player who will surely manage (i0064). Trust in the other as a person is still not stated by either, and neither sentence reaches Kageyama | high for the words |
| HQ-C-0011.v5 | Hinata was not told when he was the decoy in V02, accepted the role in V03 and offered himself for it in V06. In V07 the decoy works while he calls for the ball in earnest, and his own setter is nearly drawn (i0179–i0184). In V09 his jump draws Lev, who recovers (V09 i0181). That he knew in advance to whom a ball would go is not shown. Rival: an agreed run | high for the page, moderate for “in earnest” |
| HQ-C-0012.v9 | A hitter's wish counts in Kageyama's judgement of a toss: he followed it at match point against Date, forgot it under pressure in V06, and asked two hitters in V07 (i0108–i0116). In V10 he first refuses Hinata's stated wish (i0008, i0020), and after Oikawa's question practises the toss that would meet it (i0052, i0071, i0084). No page was found in V08 to V10 on which he asks a hitter's wish. Rival: he works for the attack, not for the wish | high for the sequence and the bounded negative |
| HQ-C-0013.v4 | A poor reception makes the pair's attack riskier, and removes it when Kageyama cannot play the second ball; from balls that he reaches it has usually succeeded, in V08 from a deflected one (i0062–i0065). It failed at V02 i0104; the failure at V08 i0119–i0123 proves little about poor passes, since the block was forewarned and the pass only a little off | moderate |
| HQ-C-0014.v8 | Sugawara accepts Kageyama as first setter and seeks chances to play. He played parts of two sets in V07 and none in V08; in V09 he very probably sets while Kageyama is absent (V09 i0148). He stays for the spring championship although his place is weak and the school advises against it; he had already said that he does not play for a benefit (V08 i0155, i0175–i0176, i0182). In V10 he sets for the reserves, for Hinata among them, and for the synchronised attack, and teaches Nishinoya to toss (V10 i0072–i0077, i0098) | high |
| HQ-C-0017.v3 | After a blocked ball Azumane asks for the next one: once in V05, several times and late in a set in V06, first unprompted, then after the shout of three others. In V07 he asks after another's ball has been blocked (i0079), a neighbouring case | high for the sequence; no lasting change claimed |
| HQ-C-0018.v4 | Hitting is Hinata's ordinary measure, though a point he did not hit once gave him pleasure. In V09 he considers the title of ace on Lev's definition by points, and adds “with my own hand” (V09 i0164, i0168). He does not call himself the ace | moderate |
| HQ-C-0021.v1 | Nekoma stop the quick by observation, narrowing, assignment and repetition, each supplied by different people. Compare Date, who follow the man by order and leave another hitter free, and Lev's stop without a drawn assignment (V09 i0178), which favours the rival that reach suffices | high for the plan of V04, moderate against the rival |
| HQ-C-0022.v3 | Hinata's decision to look at the ball is his own, in V04 for a slower attack and in V09 for the fast quick (V09 i0153, i0191). In V10 it is refused by his setter (i0008, i0020), made a common task by Ukai (i0025, i0028, i0065), and worked at by both, first apart (i0067–i0084). What suggested it to him is still not said. Rival: Ukai's design is the more decisive step | high |
| HQ-C-0026.v2 | “Attention” and “being on guard” link Ikejiri's thought and Kageyama's advice. The echo explains the second match only in part: Date single Hinata out after the first round, and follow him without the ball only after two freak quicks | high for the echo, low to moderate as explanation |
| HQ-C-0028.v1 | The point at V05 i0204 depends on six players, on Ukai's plan, on Sugawara's request and on Oiwake's order to mark number 10 | high for the contributors, moderate for the weight of the order |
| HQ-C-0031.v3 | Tosses that left hitters behind in middle school are hit at Karasuno once Kageyama fits them, but the fitting is no completed change. A hitter's own account now confirms that a toss was unwelcome: it is not constant, and it gives him orders (V07 i0113–i0114). He does not mention speed | high for the words; that the toss prescribes a direction is Ukai's supposition |
| HQ-C-0032.v4 | A call for the ball informs both sides of the net (V05 to V07), and is not enough to settle whose ball it is: in V10 two calls at the same moment do not prevent a clash (i0132–i0133), and Hinata gives way after a call that names Azumane, another for the left, and a look to the side (i0134–i0136), where in V09 he had not heeded such calls (V09 i0185–i0188) | high for the cases, open for the cause |
| HQ-C-0033.v1 | Membership does not depend on success, playing time does; the club holds both principles unreconciled. V10 adds Akiteru, who never got a place (i0154–i0158), and Ukai's warning about Tsukishima's (i0132) | high as attributed |
| HQ-C-0034.v1 | Sawamura's two remedies for the March defeat, attack that does not lean on the ace and cover for him (V03 i0101), are both seen in V05, by means that he did not foresee; no page shows that his programme caused them. Rival: talent and coaching suffice | high for the correspondence, low for the cause |
| HQ-C-0035.v5 | Ukai, Oikawa and Ennoshita measure a setter by what he draws from his hitters; for Oikawa this has a history in Iwaizumi's “six” (V07 i0135–i0137). Ushijima has a second measure, whether the setter serves the ace (V09 i0114, i0116). In V10 Kageyama uses the first against the hitter's will (i0020), and Oikawa turns it to the hitter's wish (i0052). Two advisers independently say that the hitter leads in the quick (i0049, i0053). Rival: they mean different things, the timing of the run and the setter's attitude | high for the statements, moderate for the history |
| HQ-C-0036.v2 | Oikawa chooses some targets for their effect on others, Tanaka in V06; the serves of V07 go to gaps, short or to the line, where the spot explains itself | moderate, for some serves only |
| HQ-C-0037.v1 | For Tanaka the fault lies in not having called, not in having been blocked. A call does not make the point (V06 i0145) | high for his words |
| HQ-C-0038.v1 | A place outside the court is also a source of knowledge that is used on it: Sugawara says so and acts on it, Kageyama and Ennoshita see things from the bench, and two former reserves said the like in V04. Rival: surprise | high for the statement and cases, moderate as a generalization |
| HQ-C-0039.v2 | The careers of Oikawa and Kageyama have the same elements: each tries to manage by himself, loses touch with his hitters, is taken off, and hears from teammates in the pause. The same omission by Kunimi is met by them in two ways (V08 i0099–i0102), and each is read through a ball to his closest partner (V07 i0141–i0144; V08 i0120–i0123). Rival: fear in the one, haste in the other | high for the cases, moderate for a deliberate arrangement |
| HQ-C-0040.v4 | Karasuno's own people reckoned its strength in two steps, everyone's strength first and the pair beyond it. The second step failed once in V08 and was revised in V09. In V10 the pair's attack is neither given up nor trusted again: it is being rebuilt, and Kageyama wants it usable by the next month (i0111). Test: it is used at a decisive point, or left out | high |
| HQ-C-0041.v1 | Oikawa explains his forecast of the last toss by Kageyama's growing trust (V08 i0131, i0137). Kageyama's own thought names only position, timing and angle (i0120). Rival: fatigue, a slightly disturbed pass, or the best attack is predictable in itself | high for the statement and the prior instruction, moderate to low that trust was the cause |
| HQ-C-0042.v1 | The work keeps the result of a match apart from what it proves about the losers, and lets strict statements of the result stand beside this (V08 i0136 untailed, i0140–i0141 Takeda, i0174 probably Oikawa, i0183 Ukai). In V09 the same defeat is a sign of strength to a rival's coach (V09 i0074–i0075), a reason for change to Nekomata (V09 i0165) and a reason not to listen to Ushijima (V09 i0118); in V10 Takeda grants weakness and reads it as room to grow (i0011). Rival: Takeda's speech is meant as the answer | moderate |
| HQ-C-0043.v1 | The school's objection to further years in the club is given real weight, and the club's own teacher states the cost without a promise (V08 i0176–i0181). Test: the cost is later shown, or never mentioned again | high |
| HQ-C-0044.v2 | “Ace” has at least five definitions in V09: whom a setter must serve, a pride that rouses the others (Saeko, i0145), a wing spiker, one who can also defend, whoever takes most points (i0114, i0163). In V10 Azumane answers Hinata's growth in words and on court, credits him with having set others on fire, and is called the ace, very probably by an outsider, for having restored order (i0130–i0131, i0136–i0138). Saeko's definition comes nearest to that scene | high for the words, moderate for the effect |
| HQ-C-0045.v1 | No single invitation, taunt, reproach or story is shown to be enough for Tsukishima's return to the evening practice; it follows several and a question of his own (V10 i0109–i0177). Rivals: Yamaguchi's cry alone was enough, since the question follows directly upon it (i0163–i0170); one taunt was enough for one session. Test: a later statement by him | moderate |
| HQ-C-0046.v1 | Tsukishima connects devotion to a club with his brother's lie, for which he blames himself, and with later suffering (V10 i0119–i0120, i0159). Rival: a sober estimate of talent and of the end of every career (i0117, i0161). Test: a scene with the brother in the present | high that he connects them, moderate that this explains his reserve in general |

**Rules learned at the checkpoint.** A case that changes the subject of a claim opens a new claim. A negative names the words or pages searched.

**Open disputes.** HQ-D-0001, voice of lettering without balloon or tail (last at V09 i0190–i0191 and V10 i0009, i0136 and i0137–i0138). HQ-D-0002, motive of the first toss. HQ-D-0003, whether the refusal in the V01 final was agreed; Oikawa and Iwaizumi watched a match of that year and do not say (V06 i0177); Kindaichi and Kunimi are again silent (V07 i0096); Kunimi gives a reason for not running in vain, not for the refusal (V08 i0099). HQ-D-0005, Hinata as partner or as instrument: for the instrument, V03 i0145, V04 i0069 and most strongly V10 i0020; against it, Hinata's own looking (V04 i0104), his unprompted return and his pleasure in the decoy's work (V05 i0200–i0207), his offer (V06 i0014) and Sugawara's thought that Kageyama too is the strongest with Hinata (V07 i0102–i0103), his correction of a mistimed toss (V08 i0077–i0079), his claim to a share in the last choice (V08 i0139), his request and announcement (V09 i0083, i0191), Ukai's change of mind (V10 i0028) and the two advisers (V10 i0049, i0053); strangers again credit the setter alone (V09 i0176). HQ-D-0006, whose memory V02 i0163 is. HQ-D-0008, Ukai's 非情 (“heartless”).

**Forecasts.** HQ-F-0001 to HQ-F-0045 are closed and none is open. Their high rate deserves little credit because of prior familiarity.

**Questions for V11.** Will the toss that stops arrive in a match, and will Hinata then decide at the top what to do? Do he and Kageyama speak of the quarrel? Does Tsukishima find a reason, or go on without one, and is his brother seen in the present? Can the synchronised attack mesh, and who tosses it? How far does Ukai's warning about places go? Does Kageyama learn why he was read in V08? Does Yamaguchi get his next serve? Are the costs that Takeda named felt by the third-years? Longer questions are in section 9 of the checkpoint.

## Administrative gaps

| Administrative obligation | Current state | Closure criterion |
|---|---|---|
| HQ-EA-001 Literary evidence and claims admitted for V01 to V10 only | CLOSED for each volume on acceptance of `HQ-TX-0001` to `HQ-TX-0010`; OPEN beyond | Actual authorized inspection and accepted full reading with retrieval routes |
| HQ-EA-002 Colour/companion source layers can be conflated | OPEN | Every claim names exact witness/source class and admitted boundary |
| HQ-EA-003 Forecasts frozen and graded for V02 to V10 by the participants; no independent test exists | IN_PROGRESS | Genuine prospective freeze/evaluation or explicit retrospective label |

| History ID | Date | Operation | Result |
|---|---|---|---|
| HQ-EH-001 | 2026-11-07 | Initialized evidence, claims, disputes and forecast schemas | Administrative baseline only; no invented literary argument |
| HQ-EH-002 | 2026-12-26 | Opened for run HQ-RUN-20261226-COL-V01-V45 | Accepted rows go to five-volume partitions `ledgers/HQ_CLAIM_EVIDENCE_Vaa_Vbb.md`; this file keeps schemas, rules and the compact current view |
| HQ-EH-003 | 2026-12-26 | Volume 01 integrated under `HQ-TX-0001` | Eighteen evidence rows, seven claims and four disputes in the V01–V05 partition; no revision or forecast |
| HQ-EH-004 | 2026-12-26 | Volume 02 integrated under `HQ-TX-0002` | Twenty-one evidence rows, seven new claims, two claims revised, five dispositions, three disputes and five graded forecasts in the V01–V05 partition |
| HQ-EH-005 | 2026-12-26 | Volume 03 integrated under `HQ-TX-0003` | Twenty-three evidence rows, six new claims, six claims revised, nine dispositions, one dispute and five graded forecasts in the V01–V05 partition |
| HQ-EH-006 | 2026-12-26 | Volume 04 integrated under `HQ-TX-0004` | Twenty-five evidence rows, five new claims, four claims revised, eight disposition rows, one dispute closed and two narrowed, and five graded forecasts in the V01–V05 partition |
| HQ-EH-007 | 2026-12-26 | Volume 05 integrated under `HQ-TX-0005` | Twenty evidence rows, five new claims, eight claims revised or extended, eight disposition rows, one dispute narrowed, and five graded forecasts in the V01–V05 partition |
| HQ-EH-008 | 2026-12-26 | Checkpoint 01 (`HQ-CP-01`) | Fourteen evidence rows; ten claims changed, four new, twenty preserved; four errata; settled claims removed from the current view; disposition in the transaction partition |
| HQ-EH-009 | 2026-12-26 | Volume 06 integrated under `HQ-TX-0006` | Twenty-one evidence rows, three new claims, eight claims revised, nine disposition rows, one dispute narrowed, and five graded forecasts in the new V06–V10 partition |
| HQ-EH-010 | 2026-12-26 | Volume 07 integrated under `HQ-TX-0007` | Twenty evidence rows, three new claims, seven claims revised, eight disposition rows, no new dispute, and five graded forecasts in the V06–V10 partition |
| HQ-EH-011 | 2026-12-27 | Volume 08 integrated under `HQ-TX-0008` | Nineteen evidence rows, three new claims, nine claims revised, ten disposition rows, no new dispute, and five graded forecasts in the V06–V10 partition |
| HQ-EH-012 | 2026-12-27 | Volume 09 integrated under `HQ-TX-0009` | Twenty evidence rows, one new claim, six claims revised, ten disposition rows, no new dispute, and five graded forecasts in the V06–V10 partition |
| HQ-EH-013 | 2026-12-27 | Volume 10 integrated under `HQ-TX-0010` | Twenty evidence rows, two new claims, eight claims revised, eleven disposition rows, no new dispute, and five graded forecasts in the V06–V10 partition |
