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
