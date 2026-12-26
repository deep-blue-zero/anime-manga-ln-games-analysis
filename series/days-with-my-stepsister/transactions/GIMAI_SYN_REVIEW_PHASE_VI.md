---
title: "Days with My Stepsister — Tests of the operational character models (GIMAI-SYN-01, phase VI)"
artifact_id: GIMAI_SYN_REVIEW_PHASE_VI
artifact_type: transaction_record
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: GIMAI-INITIAL
authority_scope: "Independent retrospective tests of the operational character models, disposition of the findings, rechecks and acceptance; no capability grade; no literary findings of its own"
source_boundary: "Japanese light-novel main volumes V01-V18 and the side volume another days (AD); anime, manga, web and YouTube material, translations and external commentary excluded; the author's essays in AD are a separate creator-statement lane, never evidence about a character"
created: 2026-12-24
last_updated: 2026-12-24
do_not_use_as_literary_evidence: true
---

# Tests of the operational character models

Subject: the models of phase VI of run [GIMAI-SYN-01](GIMAI_SYNTHESIS_RUN_01.md).

Each model was written by an agent that had written nothing else in this run, from the Japanese text and the accepted studies, by the generic reconstruction method of this repository. Each was tested by another agent, who froze situations in writing before opening the model, ran them as a user would who has only the model, and then compared the model with its passages. The author revised, the same tester froze new situations and rechecked, and the coordinator entered the last corrections.

**What these tests are not.** The author of each model had the whole corpus at hand, and some situations are scenes which the model itself cites. The tests show whether a model is faithful to its source and usable. They do not show that it predicts anything. No model is validated, and none carries a capability grade or a readiness state; those belong to the evaluator named in the capability specification.

## Result

| Model | Version | States | Rules | First test: supported / partly / contradicted / undecided | Recheck: supported / partly | Major and minor findings | Result |
|---|---|---:|---:|---|---|---|---|
| [Yuta](../reconstruction/GIMAI_MODEL_YUTA.md) | 1.2 | 14 | 18 | 10 / 4 / 1 / 1 | 6 / 2 | 7 and 13, then 5 and 4 | ACCEPTED |
| [Saki](../reconstruction/GIMAI_MODEL_SAKI.md) | 1.2 | 15 | 17 | 10 / 6 / 0 / 0 | 5 / 3 | 13 and 14, then 5 and 5 | ACCEPTED |
| [Akiko](../reconstruction/GIMAI_MODEL_AKIKO.md) | 1.2 | 5 | 13 | 14 / 2 / 0 / 1 | 4 / 2 | 7 and 13, then 2 and 5 | ACCEPTED |
| [Taichi](../reconstruction/GIMAI_MODEL_TAICHI.md) | 1.2 | 6 | 8 | 6 / 3 / 0 / 1 | 0 / 4 | 11 and 7, then 2 and 4 | ACCEPTED |

The models of Maaya, Maru and Shiori are still to be written. This record is continued with them.

The recheck of Taichi's model is the most telling. Its four situations were scenes which the model does not quote. It gave his manner rightly and missed the turn of the scene each time. A fifth situation had no diagnostic value. In the first test one further check, made after the situations were frozen, contradicted a rule, which has since been narrowed. The recheck of Saki's model went better: in five of its eight situations the model does not quote the deciding passage, and none was contradicted. One of the two answers it allowed to a stranger's remark on her looks, the one with the higher confidence, was wrong; that confidence is now LOW.

## What the tests corrected

| Model | Defect | Evidence | Outcome |
|---|---|---|---|
| Yuta | A confession to Fujinami of the failed examinations | He only thinks of them 〔V10-013-P244–P255〕 | Corrected |
| Yuta | The abstention rules did not stop invented facts; their first correction then stopped ordinary scenes | Questions without a passage; what he had for supper 〔V16-007-P10–P11〕 | Rewritten twice; the last wording has not been tested again |
| Yuta | Two rules that excluded no conduct | R-08, R-10 | One withdrawn, one given an exclusion |
| Saki | What her "it's all right" of May 2021 hides was told wrongly | She has just wondered whether Yuta still loves her 〔V08-010-P42–P51〕 | Corrected |
| Saki | Two judgments that she only thinks were given as speech | 〔V18-009-P306、V18-009-P328–P331〕 | Corrected |
| Saki | Of April 30, 2022 nothing of her own was said to exist | A memo on her telephone and her section on the next morning 〔V14-019-P5–P8、V15-004-P3–P12〕 | Entered |
| Saki | She was said not to complain to him before the talk with Kudo | In April 2021 she tells him that they have hardly talked 〔V08-006-P107–P114〕 | Corrected |
| Akiko | A thought of Yuta's given as her belief; her notice of Saki's watching denied | 〔V17-006-P42〕 | Corrected |
| Akiko | The rule that she announces and does not ask | Before the marriage she offered to live apart or to wait 〔V08-012-P26〕 | Limited to 2021 to 2023 |
| Taichi | Five of ten rules claimed more than their scenes give | R2, R3, R5, R6, R7 | Three narrowed, one made a tendency, one reduced to a remark on a word |
| Taichi | His own reason for laughing in the car was missing | He is reminded of his student days 〔V16-005-P181–P182〕 | Entered |
| Taichi | That he was told of the couple and agreed was graded HIGH | Only Akiko's condition and the move are given 〔V18-009-P474、V18-010-P8–P9〕 | MODERATE, and only that he did not stand in the way |

## Corrections to accepted portraits

The work on the models showed three sentences in accepted monographs to be wrong or too wide. They are corrected in place.

- Saki: one line of hers with the ending わよ exists 〔V07-017-P44〕.
- Akiko: she does speak Yuta's bare name, where she repeats how Saki or Taichi calls him 〔V18-009-P141、V18-009-P224、V18-009-P227〕.
- Taichi: the half year is his practice at the stove, not half a year of breakfasts, and from December 20, 2021 Akiko is on leave in order to cook 〔V13-003-P13–P21、V13-004-P29–P36〕.

## Ledgers

The authors and testers propose changes in several rows, among them a lower grade for the inference that Taichi agreed (GQ-060). They are entered at the end of the phase, after a second reader's test.

## Limits

- Authors and testers are contexts of one model, Claude Opus 5.6 as they observe it. No other model family and no human reader has taken part, and no native reader has judged the Japanese lines.
- The unified reconstruction format proposed in pull request 1059 is not merged. The models follow the method on main; each names in a short note what a conversion would need.
- Every model refuses intimate use, in all states and settings.

## Decision

The models of Yuta, Saki, Akiko and Taichi are accepted in version 1.2 on December 24, 2026, as faithful guides to their sources with stated limits. The decision on the other three follows.

## Cross-model review of the four incoming models

26 December 2026 · GPT/Codex · [review at ba6383257](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1080#issuecomment-8046463829) and [review at e7745be9c](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1080#issuecomment-8047075299). The preceding decision is preserved at its own date. This analytical decision applies to amendments in GIMAI-SYN-01. The [audit](../audits/GIMAI_GPT_CROSS_MODEL_AUDIT.md) gives the X findings, the source references and the limits of the independent recheck.

| Work | Original version | Amended version |
|---|---|---|
| [Akiko](../reconstruction/GIMAI_MODEL_AKIKO.md) | 1.2 | 1.3 |
| [Saki](../reconstruction/GIMAI_MODEL_SAKI.md) | 1.2 | 1.3 |
| [Taichi](../reconstruction/GIMAI_MODEL_TAICHI.md) | 1.2 | 1.3 |
| [Yuta](../reconstruction/GIMAI_MODEL_YUTA.md) | 1.2 | 1.3 |

Version 1.3 supersedes version 1.2 at each of the four stable model paths. The earlier versions are preserved together at e7745be9c07ceffdfc7fc6ef7a25d7b8dec6bb68. No separate duplicate current files or assessment actions. Each new header distinguishes the original reading basis from the exact incoming evidence commit for this review. The two curated novel subjects are identified by existing subject IDs. The exclusion from literary evidence now applies in all four outer headers as well as to the hypothetical material. Keep the conversion discussions as historical notes on a proposal.

**Original test record.** The [case register](GIMAI_SYN_MODEL_CASES.md) recovers the situation, applicable state or time, reasoning and response, comparison and source from the earlier reviewers’ reports to the extent recorded. There are 59 first cases and 27 further cases, including tests that did not discriminate. A count attached to 1.2 above summarizes the route to acceptance. It cannot establish a test of the final model. No missing answers were invented. Retain the limitations there, including Saki’s hesitant answer in RS2 and the premise defect for Akiko.

**New tests.** A GPT reader selected the 20 parent cases from the Japanese before seeing any parent publication. Another chose the 20 couple cases after independent readings of the two portraits and direct work on the Japanese, before either model. The [publication review](../audits/GIMAI_GPT_PUBLICATION_REVIEW.md) records these cases, outcomes and overlap with the model authors’ citations. A further reviewer checked all forty after repair against the Japanese. The decisions below summarize the reapplication of the new cases. These are qualitative limits on the instructions at the revised version. New citations often make a successful answer retrieval.

| Cases | Result on return |
|---|---|
| YA–YE | Retain abstention outside the interval even where Shiori sees him apologize. Keep candour about study apart from guesses about Saki. The rebound does not generate a rule for basketball. His polite demurral before Akiko and response to a private question can diverge. Saki's judgment arrests a denial that would otherwise fit his habits. |
| YF and SF | Corrected. Register can change again, including a repair, and Saki makes a reciprocal check. Distinguish her wish and question, his reaction and each party’s later account. No standing permission, no settled anniversary in the morning exchange. |
| YG–YI | The first assignment takes him to the end of the shift. Thanks and self-criticism have different audiences. The birthday hint takes time and a later willingness to help is limited to what he could do then. The model distinguishes leaving from sharing a home. It cannot tell in general what choice he would consider joint. |
| SA–SC | Cooking, apology, teaching, offering tea and answering a joke are usable with setting and relation fixed. His mother's role in his response is her guess. Preserve the intervention by Sato and the limits on what Yuta knows. |
| SD–SE | A professional comparison, a joke with Shiori and the wish for quicker repartee put pressure on a general rule about deference. The untagged retort to a senior has strong local attribution. Do not confuse it with the tentative answer on work. |
| SG–SI | Distinguish the working name and requested address. The lighter commitment is Arai's offer. Another student's polite deferral cannot predict Saki's. In the chocolate exercise the missing buyer and scale motivate the question, not a general inability to follow instructions. |
| SJ–SK | Retain gratitude and a formal refusal to Maaya. A later picture proves no delivery. The model can keep Saki’s protest in thought, report voiced hurt and allow practical participation without access to a later parental negotiation. |
| A1, A4, T6 | Partial. Compliment, joking reply, offer of help or thanks are plausible. The details of smell, drink, food and timing are poorly determined by the rules. |
| A2–A3, T2 | The demand on the bar and the second proposal have separate grounds. His delight is observable. Her professional aim and Saki’s rejected suggestion cannot settle what she would do after contact. |
| A5–A6, T7 | Two parents can respond differently. The son's interpretation, the costs of help and the absence of a reported answer to Ito all matter. An announcement can also seek acceptance. |
| A7–A8, T9 | One can model discretion, practical help and insistence on ordinary treatment. Separate the wish for leave from the actual duration and a remembered pregnancy from the present one. No independent judgment on the satisfaction of either spouse. |
| A9–A10, T10 | Keep the mistaken age, withdrawal of tone without withdrawal of concern, conditional terms, consolation and reading a baby's immediate need. Taichi’s understanding, consent and conversation remain separate unknowns. |
| T1, T3–T5 | Teasing cannot identify a partner from a message. Correction, continued belonging and a safer route are defensible. A vigil, bitter memory and ethical breach cannot be derived from a joke or a sales anecdote. |
| T8 | Distinguish supervised practice, cost, refusal of a new car and use of the old one. The Atami remark is a question. He can ask if Yuta is sleepy without access to Yuta’s thoughts. |

**Disposition of the two model reviews on the draft.** Adopt the date and ambiguity corrections with X01–04, X07, X37–42 and X58. Yuta can suspect a hint before Saki reports the interrupted confession. He hears the report after midnight. August 27 alone cannot classify his attraction unconditionally. The untagged March exchange has two readings. His access to Akiko’s comparison of her certainty with Taichi’s and the agreed audience for disclosure has separate gates. The mother's winter sign and prior suspicion are compatible with more than one onset of belief. A recipient and a purpose remain part of any answer about her.

Saki can support Yuta before she knows his result. Bind her own admission, his result and her later resolve separately. Her conclusion about Akiko remains her inference. The model gives low confidence for transfer to a stranger judging her appearance, distinguishes an objection on behalf of Ruka and retains the professional limits. Prior inconsistent version fields were fixed by the incoming tip. Saki's description of the tested drafts, and the common defect concerning literary authority, are repaired in this round.

**Ledger adjudication after a second reading.**

* Accept Akiko’s GP-003 addition on leave as Yuta's retrospective link 〔V17-008-P105〕. Retain the single ending in Saki’s line to Maaya 〔V07-017-P44〕 in the portrait and model. There was no operative ledger rule of categorical absence to remove. Her plan to leave and the earlier knowledge of it retain rival readings in GK-150. The distinction between August 5 in the car and August 7 with her mother remains in GK-220. Her absence from the two AD stories cannot be extended to the creator statements.
* Preserve the age question in GP-004 with a route from GQ-033. The missing reaction in GQ-031 belongs to the June repair of address 〔V15-005-P169–P171〕. GQ-060 now allows consultation without effective objection at MODERATE and leaves disclosure, speaker, terms and assent open. P4 of V18-010 describes the easing of the circles beneath his eyes. It records no conversation. Carry the qualification through GK-169/220, GQ-015/040, the household and models. The Yuta author requested no separate ledger entry. The GPT review supplies further corrections with the X identifiers and prior cells.
* The earlier corrections to Saki’s ending, Akiko’s repetition of a bare name and the duration of Taichi’s cooking practice stand. Retrospective use does not confer a capability grade. An agreed scope for operational use does not suppress literary analysis of difficult intimacy, autonomy or risk.

**Decision.** Accept the four amended guides within their declared states and limits. No held-out result, outside assessment, validation or native judgment. This decision concerns four models only.

### Editorial sample of the amendment

Contract §15.6, including identity, agency, translation, voice and the limits of access. The [editorial return](../audits/GIMAI_GPT_CROSS_MODEL_AUDIT.md#editorial-scope-and-residual-limits) and X58 give the dispositions. The following are physical comparison lines in the revised text before insertion of the original basis line in the model header. Add one after line 29. Ranges include samples within long tables and sections. They are retrieval aids for this review only.

* Akiko model 58, selected 163–173, 182, 283–289, 321, 367–373, 389, 476, 520.
* Taichi model 56, 114, 150, 198–203, 262, 320, 328–334, 350, 429, 469.
* Saki model 63, 87, 115–129, 248, 287, 299–327, 406–420, 432, 463, 478, 508–514, 539–549, 572, 610, 679, 702, 762.
* Yuta model 56, 100–115, 175, 240, parts of 253–266, 296–301, 392–408, selections from 449–483, 542–554, 594, 698, 765, 770.
