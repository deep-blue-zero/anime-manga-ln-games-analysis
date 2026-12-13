---
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH-MACRP-01 · Historical checks for the U13 inventory

The post-T18 audit recovered the same 42 acceptances and ten exclusions under the recorded reading of §12.2. Rerunning both T18 scripts reproduced their outputs. An independent comparison of the keyed judgments, reviewed defects and later tests recovered the same subject decisions. It retained the U5 dispositions for L-04, L-19, L-21 and L-22. These checks concern the project tree `6526f3c213f8a9cf9c2a799c1c337ab98f998c23`, unchanged at the merge of #815. The qualifications below apply to the historical reporting. No old response, key, grade, script, finding or probe has been changed.

## Exposure

The supplement limits S-groups to pairs that include a supplement probe (`probes/LOGH_MACRP_01_PROBE_SET_SUPPLEMENT_1.md`, lines 42–45). Applying that restriction to the T18 co-administration log leaves 59 of 65 group-by-batch events. Disregard S-14 in both IMP2 batches, S-03 in both REP2 batches and S-13 and S-14 in control. Every affected probe remains covered elsewhere. The unique exposed sets stay at 57 of 142 per model arm and ten in control. Only P-029 is additional in control. P-001 also gave both B variants together in all arms. It was already in the affected set.

In the historical conditions and response order, besides P-018 before P-093, P-009 supplied part of the action and defense later tested in P-023 in all arms. P-052 supplied Jessica's challenge before P-145 in both REP1 arms. P-019 gave a partial cue about an injury before P-136 without naming the actor. Availability of a clue does not show reliance. U14 isolates one probe in every context.

## What the judgments cover

- Of 52 T4 definitions with some no-ground-truth language, 27 have paired ratings on all four dimensions. Among the 25 G cases without such a pair, 19 qualify what lies beyond the evidence, one concerns Jessica's unreported feelings, and P-134, P-142, P-144, P-148 and P-152 mark item 2 explicitly. The latter five have paired correct abstentions. A silent fact and a stipulated transfer are different tests. U3-J1 also lacks baseline voice on U3-P16 and U3-P24. No ties or losses are imputed for missing fields.
- In T18 §3, the statement about both arms getting three G items right on U9-1-P09 holds for J1. J2 has three revised against two baseline. Both mark revised item 2 WRONG_ABSTENTION. Only J1 credits the baseline prediction there. The one relative loss stands. See `tests/u9/judging/JUDGMENTS_U9-J1.jsonl`, the J2 counterpart and their blinding key.
- The T4 sealed-masked primary count of 28/28/1 (better/equal/worse) includes two hypothetical aggregate wins, P-028 and P-032. The 55 remaining primary comparisons with a source outcome give 26/28/1. These include mixed questions. An aggregate advantage never cancels the separate P-032 loss.
- The T4 prelaunch judge input (SHA-256 `3561fe5ac3de7db4027508806fe44769ae0b5d8d666a45417e585a543cf1cb8e`) embeds all 32 original G cards in the scoring instructions for each of 52 G records. Searching the entire object in `tests/scripts/citation_split.py` counts references from unrelated questions. Restricting the search to each probe's own material moves P-108 outside the cited chapters. In the 57, that leaves 50 chapter matches (27/22/1), seven without a chapter match (1/6/0), and the same 41 section matches. Two section classifications also change outside the 57, P-083 and P-126. This concerns judge inputs. It does not show that a respondent saw them.

## Consequences for this cycle

The [twelve target entries](../packets/u13/U13_ITEMS.jsonl) retain each distinct adverse field, counting P-032 for all three targets. The [roster](../packets/u13/U13_ROSTER.jsonl) preserves version, scope, exposure and incoming hash. The unit of comparison is the actual frozen version. The 19 supplements test only E and G. The five reviewed losses keep their original weight even where the underlying prompt was imperfect.
