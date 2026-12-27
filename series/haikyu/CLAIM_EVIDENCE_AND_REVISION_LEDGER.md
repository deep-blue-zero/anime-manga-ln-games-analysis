---
title: "Haikyu!! — Claim, Evidence and Revision Ledger"
artifact_id: HQ_CLAIM_LEDGER
artifact_type: claim_evidence_revision_ledger
version: "1.1"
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

Frontier: end of V05. Evidence, rivals and tests: [V01–V05 partition](ledgers/HQ_CLAIM_EVIDENCE_V01_V05.md).

| Live claim | Present wording | Confidence |
|---|---|---|
| HQ-C-0001.v4 | Someone must be there to receive the ball (v1); the pair alone does not meet that condition (v2); between Azumane and Sugawara position is not readiness, and the call supplies the information (v3). In the last rally of V04 Kageyama takes Hinata's presence itself as a call; his perception at that moment, no rule for the pair | high as attributed |
| HQ-C-0002.v4 | The attack in which Hinata does not follow the ball beats blockers who have seldom met it and a block that waits to see the toss; familiarity wears it out, and Aone touches it at its third appearance. The ordinary quick, in which he looks, now scores by design, and its delay deceives once the other has been shown; Aone can stop it | high for the sequence; improvement by practice inferred |
| HQ-C-0003.v1 | Kageyama's regard for Hinata's ability precedes their cooperation and is first spoken to him at V01 i0188; in V05 he expects a common stage for years | high |
| HQ-C-0004.v1 | Refusal to lose explains mutual notice and does not solve the pair's problem | moderate |
| HQ-C-0005.v1 | That the last toss of the final was refused is Kageyama's belief, unconfirmed by a teammate. A teammate had complained to the coach in the name of several (V02 i0163), undated against the toss | high as belief, moderate as fact |
| HQ-C-0006.v1 | Hinata lacked a like-minded setter and team, not help | high |
| HQ-C-0007.v1 | Attacks credited to one player depend on several people, including opponents and errors; the same holds of blocks and saves | high for the listed cases |
| HQ-C-0008.v1 | Tanaka's rule makes belonging independent of performance and answers Hinata's fear; it frees him only together with what precedes it. Hinata applies it to the seniors in V03; Sawamura encourages a costly attempt in V04 | high for content, moderate for effect |
| HQ-C-0009.v2 | The tosses that left hitters behind in middle school are hit at Karasuno; in V05 a member of Date's staff makes the comparison, nobody at Karasuno does | moderate |
| HQ-C-0010.v3 | Hinata and Nekomata both speak of trust in Kageyama's toss. Neither of the pair states trust in the other as a person; trust between persons is seen in others | high as attributed |
| HQ-C-0011.v3 | In V02 Hinata was not told on which ball he was the decoy; since V03 he accepts the role. On the last ball of V03 and of V05 it is not shown that he knew the ball would go to another | high |
| HQ-C-0012.v3 | Kageyama's change is remarked on at Karasuno (v2). In V05 he asks another hitter to correct his tosses and carries out the wish of one he dislikes | high |
| HQ-C-0013.v2 | A poor reception prevents the pair's attack only if Kageyama cannot reach the ball (V05 i0182); it can still make the attack readable (V05 i0199) | moderate |
| HQ-C-0014.v4 | Sugawara recommended Kageyama for the sake of winning and of more chances to play, and goes on competing (v3). Not playing in V05, he asks the pair to open the ace's path and contributes information and calls | high |
| HQ-C-0015.v1 | The quarrel after the March defeat begins with blame refused, not with blame given | high |
| HQ-C-0016.v1 | Azumane's return has several contributors, among them Hinata's words, chance and an order given in ignorance; none is shown to be sufficient | high, unranked |
| HQ-C-0017.v2 | After a blocked ball that nobody saves, Azumane at once asks for the next one and scores off the block two points later. Practice, Nishinoya's words, Kageyama's care and the early stage of the set are conditions beside Ukai's maxim that a block is not the end | high for the sequence, moderate for the causes |
| HQ-C-0018.v2 | Hinata's envy was answered by the equality of points and by the decoy's use (v1); in V05 he takes pleasure in a point he did not hit, without counting it | high, his own report |
| HQ-C-0019.v1 | The feint at V03 i0148 is the first clear case in which Hinata's own choice of movement decides an attack; the principle is Kageyama's. The same feint fails against Inuoka in V04 | moderate |
| HQ-C-0020.v1 | Ukai's contrast of talent with accumulated trust states Sugawara's claim to the position and does not decide it; the choice falls on Kageyama (V04 i0014, i0027) | high |
| HQ-C-0021.v1 | Nekoma stop the pair's attack by observation, narrowing, assignment and repetition, in which Kenma, Nekomata, Inuoka, the two shifted blockers and Yaku have separate parts | high for plan and execution, medium against Inuoka's reach |
| HQ-C-0022.v1 | Hinata's looking at the ball begins with him, without being told to look; Ukai interprets it, as an attempt to copy Kageyama's straight, and Kageyama makes it possible | high for the sequence; copying not asserted |
| HQ-C-0023.v1 | Hinata's excitement before a block is bound to Inuoka and to the sense that the opponent, too, is at his limit; it does not abolish his fear of blocks. His thrill at V05 i0206 concerns being watched, not being blocked | high, his own report |
| HQ-C-0024.v1 | The last rally of V04 is lost to a ball kept alive and to an open back court, after an attack that passed the block; it does not refute the new attack | high for the sequence, medium for the causes |
| HQ-C-0025.v2 | “Once more” is limited where it means another match: not after an official one. Within an official match a captain uses it for the next rally | high as attributed |
| HQ-C-0026.v1 | “Attention” and “being on guard” link Ikejiri's thought in the first match of V05 and Kageyama's advice before the second: the weak team lacks what is to bring out Hinata's ability and to dazzle the block for others | high for the echo, moderate as organizing idea |
| HQ-C-0027.v1 | In the first round Karasuno show only the ordinary quick, and Date's coach misjudges Hinata by it; the freak quick was probably, but not demonstrably, withheld by plan | high for the misjudgement, moderate for the plan |
| HQ-C-0028.v1 | The point at V05 i0204 depends on six players, on Ukai's planning after Nekoma's model, on Sugawara's request and on Oiwake's order to mark number 10 | high for the contributors, moderate for the order's causal share |
| HQ-C-0029.v1 | Sawamura's maxim, that one cannot win without trying to, states a necessary condition; the two teams in which it is remembered, Tokonami and Karasuno's girls, both lose. For Ikejiri it is one of several possible causes of a regret that differs from his earlier relief | high for the first part, moderate for the second |
| HQ-C-0030.v1 | Sugawara's request and Kageyama's action are presented as one sentence, after a quotation in which “wall” has become “path” | high for the form; the voice of the verb is open |

**Open disputes.** HQ-D-0001, voice of untailed lettering (V03 i0095–i0096; V04 i0091–i0093, i0115; V05 i0118, i0121, i0203). HQ-D-0002, motive of the first toss. HQ-D-0003, whether the refusal in the V01 final was agreed. HQ-D-0005, the main account against precision alone and against Hinata as an instrument: strongest image V04 i0069, conditionally revoked at i0123; Hinata's unprompted look and his pleasure in the decoy's work (V05 i0206–i0207) tell against it, Kageyama's announcing of the freak quick (V05 i0165, i0181) for it; for the delayed quick no order is shown. HQ-D-0006, whose memory V02 i0163 is and whether Kageyama heard. HQ-D-0008, what Ukai means by 非情 (“heartless”), narrowed by V04 i0013. HQ-D-0007 is closed: on his own and Sugawara's testimony Hinata was not aiming before V04 i0104, at moderate to high confidence.

**Forecasts.** Twenty were frozen before the volumes concerned were opened (HQ-F-0001 to 0020). For V02 four were supported, one of them with a qualification, and one partly. For V03 and V04 all ten were supported. For V05 three were supported, one in its first half, and one was partly refuted: the ordinary quick, not the freak quick, came first. Prior familiarity limits their credit, and they are not independent tests.

**Questions for V06 (next: checkpoint 01, then HQ-COL-V06).** How do Date defend once they have to reckon with Azumane from behind, and does the decoy still work? What is left when an opponent has seen every weapon? Is Sugawara used, and do he and Hinata play their own quick? Can Yamaguchi learn the serve, and does he tell Tsukishima? Will Azumane call himself the ace? What does Hinata do with what he saw in Ikejiri's back? Can the reception stand a series of hard serves? Does Hinata learn how the Little Giant began? What does winning mean to Kenma?

## Administrative gaps

| Administrative obligation | Current state | Closure criterion |
|---|---|---|
| HQ-EA-001 Literary evidence and claims admitted for V01 to V05 only | CLOSED for each volume on acceptance of `HQ-TX-0001` to `HQ-TX-0005`; OPEN beyond | Actual authorized inspection and accepted full reading with retrieval routes |
| HQ-EA-002 Colour/companion source layers can be conflated | OPEN | Every claim names exact witness/source class and admitted boundary |
| HQ-EA-003 Forecasts frozen and graded for V02 to V05 by the participants; no independent test exists | IN_PROGRESS | Genuine prospective freeze/evaluation or explicit retrospective label |

| History ID | Date | Operation | Result |
|---|---|---|---|
| HQ-EH-001 | 2026-11-07 | Initialized evidence, claims, disputes and forecast schemas | Administrative baseline only; no invented literary argument |
| HQ-EH-002 | 2026-12-26 | Opened for run HQ-RUN-20261226-COL-V01-V45 | Accepted rows go to five-volume partitions `ledgers/HQ_CLAIM_EVIDENCE_Vaa_Vbb.md`; this file keeps schemas, rules and the compact current view |
| HQ-EH-003 | 2026-12-26 | Volume 01 integrated under `HQ-TX-0001` | Eighteen evidence rows, seven claims and four disputes in the V01–V05 partition; no revision or forecast |
| HQ-EH-004 | 2026-12-26 | Volume 02 integrated under `HQ-TX-0002` | Twenty-one evidence rows, seven new claims, two claims revised, five dispositions, three disputes and five graded forecasts in the V01–V05 partition |
| HQ-EH-005 | 2026-12-26 | Volume 03 integrated under `HQ-TX-0003` | Twenty-three evidence rows, six new claims, six claims revised, nine dispositions, one dispute and five graded forecasts in the V01–V05 partition |
| HQ-EH-006 | 2026-12-26 | Volume 04 integrated under `HQ-TX-0004` | Twenty-five evidence rows, five new claims, four claims revised, eight disposition rows, one dispute closed and two narrowed, and five graded forecasts in the V01–V05 partition |
| HQ-EH-007 | 2026-12-26 | Volume 05 integrated under `HQ-TX-0005` | Twenty evidence rows, five new claims, eight claims revised or extended, eight disposition rows, one dispute narrowed, and five graded forecasts in the V01–V05 partition |
