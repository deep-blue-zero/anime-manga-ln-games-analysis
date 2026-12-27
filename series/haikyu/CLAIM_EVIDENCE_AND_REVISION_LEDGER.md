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

Frontier: end of V03. Evidence, rivals and tests: [V01–V05 partition](ledgers/HQ_CLAIM_EVIDENCE_V01_V05.md).

| Live claim | Present wording | Confidence |
|---|---|---|
| HQ-C-0001.v3 | V01 turns on whether someone is there to receive the ball (v1); in V02 the pair alone no longer meets that condition (v2). In V03, between Azumane and Sugawara, being in position is not taken as readiness, and the call supplies the information; no rule for other players | high for this pair |
| HQ-C-0002.v2 | Being there is necessary and not sufficient; the setter's adjustment succeeds when the spiker jumps and swings without following the ball, and fails when the toss is inaccurate. V03 adds, at moderate confidence, that the runner can change direction on his own | high for the drawn cases |
| HQ-C-0003.v1 | Kageyama's regard for Hinata's ability precedes their cooperation and is first spoken to him at V01 i0188 | high |
| HQ-C-0004.v1 | Refusal to lose explains mutual notice and does not solve the pair's problem | moderate |
| HQ-C-0005.v1 | That the last toss of the final was refused is Kageyama's belief, unconfirmed by a teammate. A teammate had complained to the coach in the name of several (V02 i0163), undated against the toss | high as belief, moderate as fact |
| HQ-C-0006.v1 | Hinata lacked a like-minded setter and team, not help | high |
| HQ-C-0007.v1 | Attacks credited to one player depend on several people, including opponents and errors | high for the listed cases |
| HQ-C-0008.v1 | Tanaka's rule makes belonging independent of performance and answers Hinata's fear; it frees him only together with what precedes it. Hinata applies it to the seniors in V03 | high for content, moderate for effect |
| HQ-C-0009.v1 | For the reader, the terms used against Kageyama in middle school are reversed in Hinata's favour at Karasuno; ordinary idiom, no character compares | low to moderate |
| HQ-C-0010.v2 | Hinata still speaks of the arrival of the ball; trust between persons is seen in others, by Ukai, who thinks it the product of time, and by Hinata, as what a team gives its ace | high as attributed |
| HQ-C-0011.v2 | In V02 Hinata was not told on which ball he was the decoy. In V03 he knows and accepts the role in general; whether he knew that the last ball would not come to him is not shown | high |
| HQ-C-0012.v2 | Kageyama's change no longer passes without comment at Karasuno: Hinata remarks on it in mockery, and Kageyama dates it himself | high |
| HQ-C-0013.v2 | A poor reception prevents the pair's attack only if Kageyama cannot reach the ball; reception remains the team's weakest point in the coach's judgement | moderate |
| HQ-C-0014.v2 | Sugawara regarded his displacement as a loss and also as a relief, out of fear of the block; having said so, he competes in earnest | high |
| HQ-C-0015.v1 | The quarrel after the March defeat begins with blame refused, not with blame given | high |
| HQ-C-0016.v1 | Azumane's return has several contributors, among them Hinata's words, chance and an order given in ignorance; none is shown to be sufficient | high, unranked |
| HQ-C-0017.v1 | Ukai's formulation, that a hitter must know a block is not the end, explains part of what restores the call, beside the save itself and Azumane's sense of his neglected work | moderate |
| HQ-C-0018.v1 | Hinata's envy is answered by the equality of points and by deriving the decoy's use from his scoring; he takes on the role by his own word | high for the sequence, moderate for the effect |
| HQ-C-0019.v1 | The feint at V03 i0148 is the first clear case in which Hinata's own choice of movement decides an attack; the principle is Kageyama's | moderate |
| HQ-C-0020.v1 | Ukai's contrast of talent with accumulated trust states Sugawara's claim to the position and does not decide it | high |

**Open disputes.** HQ-D-0001, voice of untailed lettering (V03 i0031 given to Nishinoya; i0095–i0096 open). HQ-D-0002, motive of the first toss. HQ-D-0003, whether the refusal in the V01 final was agreed. HQ-D-0005, the main account against precision alone and against Hinata as an instrument, whose best case is V03 i0144–i0154. HQ-D-0006, whose memory V02 i0163 is and whether Kageyama heard. HQ-D-0007, narrowed: Hinata's open eyes look at the far court, and aim is not shown. HQ-D-0008, what Ukai means by 非情 (“heartless”).

**Forecasts.** Ten were frozen before the volumes concerned were opened (HQ-F-0001 to 0010). For V02 four were supported, one of them with a qualification, and one partly. For V03 all five were supported. Prior familiarity limits their credit, and they are not independent tests.

**Questions for V04.** Who will set in official matches, and how will the other bear it? Does Azumane go on calling when a blocked ball is lost? Does Hinata still want to be an ace, and can a decoy choose? Can the first- and second-years learn to receive in time? What makes Kenma Nekoma's “brain”? Will Ukai stay after the match? Does the reconciliation reach Tsukishima and Yamaguchi?

## Administrative gaps

| Administrative obligation | Current state | Closure criterion |
|---|---|---|
| HQ-EA-001 Literary evidence and claims admitted for V01 to V03 only | CLOSED for each volume on acceptance of `HQ-TX-0001` to `HQ-TX-0003`; OPEN beyond | Actual authorized inspection and accepted full reading with retrieval routes |
| HQ-EA-002 Colour/companion source layers can be conflated | OPEN | Every claim names exact witness/source class and admitted boundary |
| HQ-EA-003 Forecasts frozen and graded for V02 and V03 by the participants; no independent test exists | IN_PROGRESS | Genuine prospective freeze/evaluation or explicit retrospective label |

| History ID | Date | Operation | Result |
|---|---|---|---|
| HQ-EH-001 | 2026-11-07 | Initialized evidence, claims, disputes and forecast schemas | Administrative baseline only; no invented literary argument |
| HQ-EH-002 | 2026-12-26 | Opened for run HQ-RUN-20261226-COL-V01-V45 | Accepted rows go to five-volume partitions `ledgers/HQ_CLAIM_EVIDENCE_Vaa_Vbb.md`; this file keeps schemas, rules and the compact current view |
| HQ-EH-003 | 2026-12-26 | Volume 01 integrated under `HQ-TX-0001` | Eighteen evidence rows, seven claims and four disputes in the V01–V05 partition; no revision or forecast |
| HQ-EH-004 | 2026-12-26 | Volume 02 integrated under `HQ-TX-0002` | Twenty-one evidence rows, seven new claims, two claims revised, five dispositions, three disputes and five graded forecasts in the V01–V05 partition |
| HQ-EH-005 | 2026-12-26 | Volume 03 integrated under `HQ-TX-0003` | Twenty-three evidence rows, six new claims, six claims revised, nine dispositions, one dispute and five graded forecasts in the V01–V05 partition |
