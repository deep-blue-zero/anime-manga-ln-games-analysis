---
title: "Haikyu!! — Claim, Evidence and Revision Ledger"
artifact_id: HQ_CLAIM_LEDGER
artifact_type: claim_evidence_revision_ledger
version: "1.3"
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

Frontier: end of V10; V01 to V05 reconciled in [checkpoint 01](checkpoints/HQ_CP01.md), V06 to V10 in [checkpoint 02](checkpoints/HQ_CP02.md). Evidence, rivals, tests and settled claims: [V01–V05](ledgers/HQ_CLAIM_EVIDENCE_V01_V05.md) and [V06–V10](ledgers/HQ_CLAIM_EVIDENCE_V06_V10.md) partitions.

| Live claim | Present wording | Confidence |
|---|---|---|
| HQ-C-0002.v9 | The freak quick, in which Hinata does not follow the ball, beat many of the blocks drawn and lost its certainty in two ways: opponents knew it and prepared for it (V04, V08), and one tall blocker reached it although he started late (V09 i0177–i0178); Ukai names both reasons there (V09 i0179). To know of it was not always enough (V06 i0174). Ukai and Hinata themselves say that it wears out (V06 i0079; V09 i0153). Last found played in V09; opponents still warn of it (V10 i0092). Rival: a tall enough blocker could always stop it | high for the cases |
| HQ-C-0005.v1 | That the last toss of his middle-school final was refused is Kageyama's belief, unconfirmed by a teammate | high as belief, moderate as fact |
| HQ-C-0007.v2 | Most attacks credited to one player depend on several people, opponents included. A question to ask of each point, no law; serves are the clearest exceptions | high for the cases |
| HQ-C-0008.v5 | Tanaka's rule makes everyone on this side of the net an ally and says nothing about selection. After an error the responses are divided: Kageyama abuses Hinata, others check him, limit regret or renew a demand (V06 i0039; V08 i0041; V09 i0188–i0189), and his own error is met with laughter (V10 i0093). No error was found that costs a teammate his place for good; Kageyama is taken off for a time (V06 i0187). The last ball of the lost match is denied the name of an error (V08 i0132), so that the hardest case is untested | high for the cases, moderate for the effect |
| HQ-C-0010.v6 | Hinata believes in the toss from V02 on and once denies distrusting it (V04 i0106); Nekomata infers absolute trust in it (V04 i0067), and Oikawa and Iwaizumi use the word of Kageyama (V08 i0131, i0137). In V10 Hinata tells Yachi that he had felt Kageyama to be a partner (i0040), and the elder Ukai that he is an amazing player who will surely manage (i0064). Trust in the other as a person is still not stated by either, and neither sentence reaches Kageyama | high for the words |
| HQ-C-0011.v5 | Hinata was not told when he was the decoy in V02, accepted the role in V03 and offered himself for it in V06. In V07 the decoy works while he calls for the ball in earnest, and his own setter is nearly drawn (i0179–i0184). In V09 his jump draws Lev, who recovers (V09 i0181). That he knew in advance to whom a ball would go is not shown. Rival: an agreed run | high for the page, moderate for “in earnest” |
| HQ-C-0012.v10 | A hitter's wish counts for Kageyama when he expects it to win the point: he asks Azumane what to correct (V05 i0036), grants Tsukishima a trial (V07 i0115), refuses Hinata a toss that he could by then hit (V04 i0138) and later his new wish and a trial of it (V10 i0008–i0020), and works at the toss once Oikawa has turned the wish into a demand on his skill (V10 i0052, i0071, i0084). His stated standard, those needed for winning, is that of V01 (V10 i0037). No page of V08 to V10 was found on which he asks a hitter for his wish. Rivals: the nearness of the qualifiers; or he serves the attack throughout | high for the sequence, moderate for the condition |
| HQ-C-0014.v9 | Sugawara accepts Kageyama as first setter and uses every opening left to him: he plays when sent in, advises, stays although his place is weak, and sets for the reserves and the synchronised attack. Rival: loyalty to his friends keeps him, more than the wish to play | high |
| HQ-C-0018.v5 | Hitting is Hinata's ordinary measure, and one point that he did not hit gave him pleasure (V05 i0206), without a second case in V06 to V10. In V10 the measure becomes deciding for himself at the top of the jump, and he ties his place on the court to it (i0019, i0035); at i0136 he nevertheless leaves a ball to another. Rival: frustration after a defeat | high for the words, moderate for the change |
| HQ-C-0022.v4 | The decision to look at the ball is Hinata's own, in V04 for a slower attack and in V09 for the fast quick (V09 i0153, i0191). He names occasion and motive (V09 i0153; V10 i0018–i0019); what suggested open eyes as the means is not said. Rival: Ukai's design is the more decisive step | high |
| HQ-C-0032.v5 | A call for the ball informs both sides of the net. It may be answered, blocked, used as cover for another hitter, agreed as a sign, or draw one of the caller's own side. Rival: shouting is normal in play | high for the cases |
| HQ-C-0033.v1 | Membership does not depend on success, playing time does; the club holds both principles unreconciled. V10 adds Akiteru, who never got a place (i0154–i0158), and Ukai's warning about Tsukishima's (i0132) | high as attributed; strengthened at checkpoint 02 |
| HQ-C-0035.v5 | Ukai, Oikawa and Ennoshita measure a setter by what he draws from his hitters; for Oikawa this has a history in Iwaizumi's “six” (V07 i0135–i0137). Ushijima has a second measure, whether the setter serves the ace (V09 i0114, i0116). In V10 Kageyama uses the first against the hitter's will (i0020), and Oikawa turns it to the hitter's wish (i0052). Two advisers independently say that the hitter leads in the quick (i0049, i0053). Rival: they mean different things, the timing of the run and the setter's attitude | high for the statements, moderate for the history |
| HQ-C-0038.v2 | A place outside the court is also a source of knowledge that is used on it, and this knowledge has limits: Sugawara sides against the change that Ukai soon adopts (V10 i0018–i0028). He is not thereby shown to be wrong about the attack. Rival: surprise explains the effect of substitutes | high for the statement and cases, moderate as a generalization |
| HQ-C-0039.v2 | The careers of Oikawa and Kageyama have the same elements: each tries to manage by himself, loses touch with his hitters, is taken off, and hears from teammates in the pause. The same omission by Kunimi is met by them in two ways (V08 i0099–i0102), and each is read through a ball to his closest partner (V07 i0141–i0144; V08 i0120–i0123). Rival: fear in the one, haste in the other | high for the cases, moderate for a deliberate arrangement |
| HQ-C-0041.v1 | Oikawa explains his forecast of the last toss by Kageyama's growing trust (V08 i0131, i0137). Kageyama's own thought names only position, timing and angle (i0120). Rival: fatigue, a slightly disturbed pass, or the best attack is predictable in itself | high for the statement and the prior instruction, moderate to low that trust was the cause |
| HQ-C-0042.v1 | The work keeps the result of a match apart from what it proves about the losers, and lets strict statements of the result stand beside this (V08 i0136 untailed, i0140–i0141 Takeda, i0174 probably Oikawa, i0183 Ukai). In V09 the same defeat is a sign of strength to a rival's coach (V09 i0074–i0075), a reason for change to Nekomata (V09 i0165) and a reason not to listen to Ushijima (V09 i0118); in V10 Takeda grants weakness and reads it as room to grow (i0011). Rival: Takeda's speech is meant as the answer | moderate |
| HQ-C-0043.v1 | The school's objection to further years in the club is given real weight, and the club's own teacher states the cost without a promise (V08 i0176–i0181). Test: the cost is later shown, or never mentioned again | high |
| HQ-C-0044.v2 | “Ace” has at least five definitions in V09: whom a setter must serve, a pride that rouses the others (Saeko, i0145), a wing spiker, one who can also defend, whoever takes most points (i0114, i0163). In V10 Azumane answers Hinata's growth in words and on court, credits him with having set others on fire, and is called the ace, very probably by an outsider, for having restored order (i0130–i0131, i0136–i0138). Saeko's definition comes nearest to that scene | high for the words, moderate for the effect |
| HQ-C-0045.v1 | No single invitation, taunt, reproach or story is shown to be enough for Tsukishima's return to the evening practice; it follows several and a question of his own (V10 i0109–i0177). Rivals: Yamaguchi's cry alone was enough, since the question follows directly upon it (i0163–i0170); one taunt was enough for one session. Test: a later statement by him | moderate |
| HQ-C-0046.v1 | Tsukishima connects devotion to a club with his brother's lie, for which he blames himself, and with later suffering (V10 i0119–i0120, i0159). Rival: a sober estimate of talent and of the end of every career (i0117, i0161). Test: a scene with the brother in the present | high that he connects them, moderate that this explains his reserve in general |
| HQ-C-0047.v1 | In place of the freak quick the pair work at an attack in which Hinata keeps his eyes open and the toss is meant to stop at his highest point. Drawn in matches: too short, too long and hit left-handed, probably once beyond the arm (V10 i0092–i0095, i0121). No page shows it working as designed. Rival: the left-handed ball is already a success of its principle. Test: it scores as designed, or is dropped | high |
| HQ-C-0048.v1 | A call alone does not settle whose ball it is: calls are not heeded (V09 i0185–i0188), two calls clash (V10 i0132–i0133), and when Hinata stops he has also looked aside and seen Azumane (V10 i0134–i0136). Rival: he stops because the call names Azumane | high for the cases, open for the cause |
| HQ-C-0049.v1 | Kageyama makes the same demand on a decoy at Karasuno as in middle school (V08 i0099; V10 i0131). Kunimi argued and was not understood; Tsukishima concedes with irony. Rival: a practice set, and another person | high for the words, low to moderate for a changed relation |

**Rules learned at the checkpoints.** A case that changes the subject of a claim opens a new claim. A negative names the words or pages searched. A claim whose own test has been met is changed, or the test is withdrawn with reasons. A fact is reported in one claim only.

**Open disputes.** HQ-D-0001, voice of lettering without balloon or tail (last at V09 i0190–i0191 and V10 i0009, i0136 and i0137–i0138). HQ-D-0002, motive of the first toss. HQ-D-0003, whether the refusal in the V01 final was agreed; Oikawa and Iwaizumi watched a match of that year and do not say (V06 i0177); Kindaichi and Kunimi are again silent (V07 i0096); Kunimi gives a reason for not running in vain, not for the refusal (V08 i0099). HQ-D-0005, Hinata as partner or as instrument (checkpoint 02: instrument where the attack is at issue, equal where blame is): for the instrument, V03 i0145, V04 i0069 and most strongly V10 i0020; against it, Hinata's own looking (V04 i0104), his unprompted return and his pleasure in the decoy's work (V05 i0200–i0207), his offer (V06 i0014) and Sugawara's thought that Kageyama too is the strongest with Hinata (V07 i0102–i0103), his correction of a mistimed toss (V08 i0077–i0079), his claim to a share in the last choice (V08 i0139), his request and announcement (V09 i0083, i0191), Ukai's change of mind (V10 i0028) and the two advisers (V10 i0049, i0053); strangers again credit the setter alone (V09 i0176). HQ-D-0006, whose memory V02 i0163 is. HQ-D-0008, Ukai's 非情 (“heartless”).

**Forecasts.** HQ-F-0001 to HQ-F-0045 are closed and none is open. Their high rate deserves little credit because of prior familiarity.

**Questions for V11.** Does the toss that is meant to stop work in a match, and does Hinata then decide something that Kageyama had not foreseen? Do the two speak of the quarrel? When several hitters attack at once, who tosses and who decides? Does Tsukishima give a reason of his own? Does a statement made to a third person reach its subject? The ten questions of the block are in [section 9 of the checkpoint](checkpoints/HQ_CP02.md#9-open-debts-and-questions).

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
| HQ-EH-014 | 2026-12-27 | Checkpoint 02 (`HQ-CP-02`) | Fifteen evidence rows; thirty-two live claims judged: nine revised, one downgraded, one strengthened, one open, twenty preserved; three new and one not admitted; three errata without change of a reading; settled claims removed from the current view; disposition in the transaction partition |
