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
last_updated: 2026-12-26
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

Frontier: end of V07; V01 to V05 reconciled in [checkpoint 01](checkpoints/HQ_CP01.md). Evidence, rivals, tests and settled claims: [V01–V05](ledgers/HQ_CLAIM_EVIDENCE_V01_V05.md) and [V06–V10](ledgers/HQ_CLAIM_EVIDENCE_V06_V10.md) partitions.

| Live claim | Present wording | Confidence |
|---|---|---|
| HQ-C-0002.v5 | The freak quick, in which Hinata does not follow the ball, beats blockers who have seldom met it and a block that waits to see the toss. Familiarity wears it out: Nekoma stopped it in V04 by plan and repetition (HQ-C-0021), and two of Date's blockers touch it in V06. But to know that it is coming is not enough: Iwaizumi, who knows call, runner and task, is late (V06 i0174), and a changed sign after several ordinary quicks makes it hard to time again (V07 i0097–i0099). The ordinary quick scores by design and by delay, and can be stopped | high for the cases |
| HQ-C-0003.v1 | Kageyama's regard for Hinata's ability precedes their cooperation | high |
| HQ-C-0005.v1 | That the last toss of his middle-school final was refused is Kageyama's belief, unconfirmed by a teammate | high as belief, moderate as fact |
| HQ-C-0007.v2 | Most attacks credited to one player depend on several people, opponents included. A question to ask of each point, no law; serves are the clearest exceptions | high for the cases |
| HQ-C-0008.v3 | Tanaka's rule makes everyone on this side of the net an ally and help the purpose of a team, and says nothing about selection. Errors that cost points in official matches are met with help and a limit on regret. A set has been lost, but no error has yet cost a match | high for content and cases, moderate for effect |
| HQ-C-0010.v4 | Hinata believes in the toss from V02 on and once denies distrusting it (V04 i0106); Nekomata infers absolute trust in it (V04 i0067). Neither of the pair states trust in the other as a person | high as attributed |
| HQ-C-0011.v5 | Hinata was not told when he was the decoy in V02, accepted the role in V03 and offered himself for it in V06. In V07 the decoy works while he calls for the ball in earnest, and his own setter is nearly drawn (i0179–i0184). That he knew in advance to whom a ball would go is not shown. Rival: an agreed run | high for the page, moderate for “in earnest” |
| HQ-C-0012.v6 | A hitter's wish counts in Kageyama's judgement of a toss. He followed it at match point against Date, forgot it under pressure in V06, and in V07 asks two hitters and changes the toss for one of them on trial, a set down (i0108–i0116). Asking is not obeying: the loudest call nearly takes the last ball, and he keeps to another plan. Tone and command persist. Rival: he was told to ask, and one trial is no habit | high |
| HQ-C-0013.v3 | A poor reception makes the pair's attack riskier and easier to read, and removes it when Kageyama cannot play the second ball; from balls that he reaches it has usually succeeded and has failed once (V02 i0104) | moderate |
| HQ-C-0014.v7 | Sugawara accepts Kageyama as first setter and seeks chances to play. He has played the end of one set and most of the next, is replaced by Ukai, judges that only Kageyama can take the further step, and is glad of “next time”. His work continues off court | high |
| HQ-C-0017.v3 | After a blocked ball Azumane asks for the next one: once in V05, several times and late in a set in V06, first unprompted, then after the shout of three others. In V07 he asks after another's ball has been blocked (i0079), a neighbouring case | high for the sequence; no lasting change claimed |
| HQ-C-0018.v3 | Hinata is surprised by pleasure in a point that he did not hit; hitting remains his ordinary measure | high, his own report |
| HQ-C-0021.v1 | Nekoma stop the quick by observation, narrowing, assignment and repetition, each supplied by different people. Compare Date, who follow the man by order and leave another hitter free | high for the plan, moderate against the rival that Inuoka's reach suffices |
| HQ-C-0022.v1 | Hinata's looking at the ball begins with him; Ukai interprets it and Kageyama makes it possible | high for the sequence |
| HQ-C-0026.v2 | “Attention” and “being on guard” link Ikejiri's thought and Kageyama's advice. The echo explains the second match only in part: Date single Hinata out after the first round, and follow him without the ball only after two freak quicks | high for the echo, low to moderate as explanation |
| HQ-C-0028.v1 | The point at V05 i0204 depends on six players, on Ukai's plan, on Sugawara's request and on Oiwake's order to mark number 10 | high for the contributors, moderate for the weight of the order |
| HQ-C-0031.v3 | Tosses that left hitters behind in middle school are hit at Karasuno once Kageyama fits them, but the fitting is no completed change. A hitter's own account now confirms that a toss was unwelcome: it is not constant, and it gives him orders (V07 i0113–i0114). He does not mention speed | high for the words; that the toss prescribes a direction is Ukai's supposition |
| HQ-C-0032.v3 | A call for the ball informs both sides of the net. The spoken sign that some of Hinata's calls carried in V05 and V06 is given up once Oikawa has read it, and its absence confuses twice. A later call in the old wording goes with a run that takes two blockers along, and does not get the ball (V07 i0179–i0184) | high for the cases, open for the reason of the last |
| HQ-C-0033.v1 | Membership does not depend on success, playing time does; the club holds both principles unreconciled | high as attributed |
| HQ-C-0034.v1 | Sawamura's two remedies for the March defeat, attack that does not lean on the ace and cover for him (V03 i0101), are both seen in V05, by means that he did not foresee; no page shows that his programme caused them. Rival: talent and coaching suffice | high for the correspondence, low for the cause |
| HQ-C-0035.v2 | Ukai, Oikawa and Ennoshita measure a setter by what he draws from his hitters, and Sugawara shares the idea without the number. For Oikawa it has a history in Iwaizumi's “six” and in the prize (V07 i0135–i0137) | high for the statements, moderate for the history |
| HQ-C-0036.v2 | Oikawa chooses some targets for their effect on others, Tanaka in V06; the serves of V07 go to gaps, short or to the line, where the spot explains itself | moderate, for some serves only |
| HQ-C-0037.v1 | For Tanaka the fault lies in not having called, not in having been blocked. A call does not make the point (V06 i0145) | high for his words |
| HQ-C-0038.v1 | A place outside the court is also a source of knowledge that is used on it: Sugawara says so and acts on it, Kageyama and Ennoshita see things from the bench, and two former reserves said the like in V04. Rival: surprise | high for the statement and cases, moderate as a generalization |
| HQ-C-0039.v1 | The careers of Oikawa and Kageyama have the same elements: each tries to manage by himself, loses touch with his hitters, is taken off, and hears from teammates in the pause. Rival: fear in the one, haste in the other | high for the likeness, moderate for a deliberate arrangement |
| HQ-C-0040.v1 | Karasuno's own people reckon its strength in two steps: with everyone's strength drawn out they can properly fight a stronger opponent, and only the pair with its decoy can take them beyond. Rival: width, or fatigue | high as their view |

**Rules learned at the checkpoint.** A case that changes the subject of a claim opens a new claim. A negative names the words or pages searched.

**Open disputes.** HQ-D-0001, voice of lettering without balloon or tail (last at V07 i0076, i0141, i0151, i0185). HQ-D-0002, motive of the first toss. HQ-D-0003, whether the refusal in the V01 final was agreed; Oikawa and Iwaizumi watched a match of that year and do not say (V06 i0177); Kindaichi and Kunimi are again silent (V07 i0096). HQ-D-0005, Hinata as partner or as instrument: for the instrument, V03 i0145 and V04 i0069; against it, Hinata's own looking (V04 i0104), his unprompted return and his pleasure in the decoy's work (V05 i0200–i0207), his offer (V06 i0014) and Sugawara's thought that Kageyama too is the strongest with Hinata (V07 i0102–i0103). HQ-D-0006, whose memory V02 i0163 is. HQ-D-0008, Ukai's 非情 (“heartless”).

**Forecasts.** HQ-F-0001 to HQ-F-0030 are closed and none is open. Their high rate deserves little credit because of prior familiarity.

**Questions for V08.** Does Kageyama go on asking his hitters, and does he say what he has learned? Did Hinata know that the last ball would go elsewhere, and how does he take it? How does a side answer a decoy that draws its own setter too? Do Yamaguchi and Sugawara get on court? How does the club treat an error, or a decision, that ends a tournament? Longer questions are in section 9 of the checkpoint.

## Administrative gaps

| Administrative obligation | Current state | Closure criterion |
|---|---|---|
| HQ-EA-001 Literary evidence and claims admitted for V01 to V07 only | CLOSED for each volume on acceptance of `HQ-TX-0001` to `HQ-TX-0007`; OPEN beyond | Actual authorized inspection and accepted full reading with retrieval routes |
| HQ-EA-002 Colour/companion source layers can be conflated | OPEN | Every claim names exact witness/source class and admitted boundary |
| HQ-EA-003 Forecasts frozen and graded for V02 to V07 by the participants; no independent test exists | IN_PROGRESS | Genuine prospective freeze/evaluation or explicit retrospective label |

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
