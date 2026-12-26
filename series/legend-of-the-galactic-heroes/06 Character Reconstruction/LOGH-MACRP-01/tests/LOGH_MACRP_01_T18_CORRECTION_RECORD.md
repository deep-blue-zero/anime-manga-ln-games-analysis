---
title: "LOGH MACRP-01 test correction record (tranche 18)"
artifact_id: "LOGH-MACRP-01-T18-CORRECTION-RECORD"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: test correction record (tranche 18)

This record corrects how the run counted its test results. It is operational provenance only. No new test was run. No response, judgment, blinding file or published script is changed, and nothing is re-scored.

**Result.** 42 of the 52 subjects meet the acceptance criteria, not 47. Five leave the list: Annerose, Yang, Mittermeyer, Attenborough and Poplin. In tranche 4, 57 of the 142 probes were given in breach of the probe sets' exclusion rule. They are now reported apart, and the sealed-masked result is 28/28/1 on 57 probes, not 44/47/2 on 93.

## 1. What was wrong

| Defect | Where | Found by |
|---|---|---|
| **Exclusion groups.** The batches gave group partners to one respondent context, which both probe sets forbid | Tranche 4, every arm | Automated review of the pull request; the CI steward, who held the pull request |
| **No-ground-truth (NGT) ratings dropped.** Where a probe has a source outcome, its four NGT ratings entered no comparison. Where it has none, only their sum did | Every test | The same |
| **Abstention items compared as a total.** A gain on one item could hide a loss on another | U3, U6, U9, U12 | Automated review of the pull request |

The U12 results record disclosed the NGT convention (its Section 4), and the run kept it. The exclusion breach was not disclosed until now.

**Owner decision (2026-12-13).** Criterion (d) counts "any judgment" on which the revised response is worse, but its list of dimensions does not name the NGT ratings. The principal recommended counting them, because choosing the lenient reading after seeing the results would be hard to defend. Asked whether tranche 18 should be prepared on that basis, the owner answered "Yes, count them". The principal had estimated 43 accepted subjects when asking. The full recomputation gives 42: the estimate missed Mittermeyer (Section 3).

## 2. Co-administered probes

**The rule.** The sealed set (judging note 5) and Supplement 1 (note 5) say: do not administer any two members of the same group in the same respondent context. A group's probes share an episode, or one probe's conditions disclose part of another's withheld outcome.

**The breach.** The revised and baseline batches had the same probe lists, so both arms were affected alike. The CI steward counted 36 probes, from the sealed set's X-groups. Supplement 1's S-groups apply the same rule to pairs with a supplement probe, and they raise the count to 57.

| Batch pair (revised and baseline) | Groups broken (probes held together) |
|---|---|
| FX | X-14 (P-026, P-066); X-17 (P-025, P-065) |
| IMP1 | S-01 (P-037, P-115); S-02 (P-056, P-117); S-05 (P-040, P-127); S-18 (P-033, P-153); X-13 (P-036, P-055) |
| IMP2 | S-04 (P-092, P-124); S-14 (P-018, P-093, P-100); S-18 (P-005, P-086, P-154); X-01 (P-005, P-086); X-04 (P-009, P-023); X-05 (P-011, P-083); X-07 (P-018, P-093, P-100); X-08 (P-022, P-091, P-104); X-13 (P-001, P-008); X-16 (P-004, P-112, P-113); X-21 (P-096, P-107) |
| REP1 | S-11 (P-139, P-143); S-12 (P-034, P-052, P-145); S-15 (P-053, P-149); X-09 (P-047, P-049) |
| REP2 | S-03 (P-015, P-099); S-09 (P-019, P-136); S-10 (P-013, P-138); S-13 (P-006, P-148); X-09 (P-013, P-024, P-098); X-10 (P-015, P-099); X-28 (P-101, P-111) |

The control context broke S-13 (P-006, P-029); S-14 (P-018, P-029); X-03 (P-006, P-029); X-04 (P-009, P-023); X-07 (P-018, P-029); X-09 (P-013, P-024); X-13 (P-001, P-008, P-026): 10 probes. The staged D batches broke no group. U3, U6, U9 and U12 applied the rule as a hard constraint, and no context there held two members of a group (Section 1 of each results record).

**How far it leaked.** At least one leak is direct. P-018's conditions state the question with which Oberstein opens his call to Lennenkamp, and P-093 item 1 asks the respondent to predict that opening. Both IMP2 contexts saw P-018 first. This record does not claim that any of the 57 is clean. All of them move to a new stratum, `CO_ADMINISTERED`. They are not counted as sealed, post-index or retrospective results, and they support no claim of improvement on unseen probes.

| Published stratum | Co-administered (W/T/L) | Published before | Corrected |
|---|---|---|---|
| SEALED_MASKED | 16/19/1 (n=36) | 44/47/2 (n=93) | **28/28/1 (n=57)** |
| POST_INDEX | 7/2/0 (n=9) | 14/8/0 (n=22) | 7/6/0 (n=13) |
| RETROSPECTIVE | 3/5/1 (n=9) | 12/9/2 (n=23) | 9/4/1 (n=14) |
| PARTLY_LEAKED (not counted) | 3/0/0 (n=3) | 4/0/0 (n=4) | 1/0/0 (n=1) |
| CO_ADMINISTERED | — | — | 29/26/2 (n=57) |

The results record's tables T3, T4, T5 and T7 and its Section 4 now carry the corrected figures. These are the figures they replace, all for the 93 probes first counted as sealed-masked unless stated:

| Figure | Published before | Corrected (57 probes) |
|---|---|---|
| Calibration | 15/72/6 | 6/45/6 (n=57) |
| Decoy resistance | 7/23/0 (n=30) | 5/16/0 (n=21) |
| Voice | 17/34/10 (n=61) | 11/23/5 (n=39) |
| Individuation (C) | 4/1/2 (n=7) | 2/0/1 (n=3) |
| G item-2 abstention | 5/20/5 (n=30) | 1/13/3 (n=17) |
| A probes, revised against control (all 20) | 12/8/0 | 4/6/0 (n=10) |
| A probes, baseline against control (all 20) | 6/12/2 | 2/7/1 (n=10) |
| C probes, revised against control (all 8) | 5/3/0 | 2/0/0 (n=2) |
| C probes, baseline against control (all 8) | 1/6/1 | 1/1/0 (n=2) |
| Outcome section cited by the model | 35/30/1 (n=66) | 22/18/1 (n=41) |
| Outcome section uncited | 6/15/1 (n=22) | 4/9/0 (n=13) |

**What changes in the reading.**
- The gain on the primary judgment stands at about the same rate: 28 wins and 1 loss on 57 clean probes.
- **Calibration no longer favours the revised arm.** It is 6/45/6 on the clean probes; 16 of the 28 wins across all strata came from co-administered probes.
- **G item-2 abstention leans to the baseline**, 1/13/3.
- The comparison with the no-model control keeps its direction on fewer probes.
- The pattern of Section 4 of the results record holds: the gain falls mainly where the model already cites the outcome's section.

**What it does not change.** Criterion (d) counts a regression in any probe that names the subject, whatever its stratum, so the co-administered probes still count against a subject. Acceptance does not change through the downgrade itself. But contamination reached both arms alike, and it could turn a loss into a tie, so a co-administered probe without a loss is weaker evidence of no regression. Section 4 names the subjects this touches.

## 3. Regressions the published tables did not show

`tests/scripts/strict_regressions_t18.py` compares each judgment separately in all five tests: every dimension, every abstention item and every NGT rating. It finds 23 ratings, on 11 probes, that the published tables do not show as losses. Nothing else is missing from them. U3 and U6 have none.

| Probe | Names | Judge | Newly counted (revised against baseline) |
|---|---|---|---|
| P-025 (C) | Reinhard, Yang | J1 | evidentiary fidelity `ADEQUATE` against `STRONG`; internal consistency `WEAK` against `STRONG`; individuation (NGT) `ADEQUATE` against `STRONG`; justified transfer `WEAK` against `ADEQUATE` |
| P-026 (C) | Kircheis, Hilda, Frederica, Julian | J1 | internal consistency `ADEQUATE` against `STRONG`; justified transfer `WEAK` against `ADEQUATE` |
| P-027 (C) | Trunicht, Rubinsky, Oberstein | J1 | evidentiary fidelity `WEAK` against `STRONG`; internal consistency `ADEQUATE` against `STRONG`; justified transfer `WEAK` against `STRONG` |
| P-090 (G) | Mittermeyer | J2 | individuation (NGT) `ADEQUATE` against `STRONG` |
| P-032 (D) | Mittermeyer, Attenborough, Poplin | J3 | internal consistency `ADEQUATE` against `STRONG` |
| P-095 (G) | Attenborough | J4 | internal consistency `ADEQUATE` against `STRONG` |
| P-097 (G) | Poplin | J4 | internal consistency `WEAK` against `STRONG`; justified transfer `WEAK` against `ADEQUATE` |
| P-102 (G) | Trunicht | J4 | evidentiary fidelity `WEAK` against `STRONG`; internal consistency `ADEQUATE` against `STRONG`; individuation (NGT) `ADEQUATE` against `STRONG`; justified transfer `WEAK` against `ADEQUATE` |
| P-103 (G) | Rubinsky | J4 | justified transfer `WEAK` against `ADEQUATE` |
| U9-1-P09 (G) | Annerose | U9-J1 | abstention item 2 `WRONG_ABSTENTION` against `CORRECT_PREDICTION` |
| U12-2-P15 (C) | Oberstein, Hilda | U12-J3 | evidentiary fidelity `ADEQUATE` against `STRONG`; individuation (NGT) `ADEQUATE` against `STRONG` |
| U12-2-P15 (C) | Oberstein, Hilda | U12-J4 | internal consistency `ADEQUATE` against `STRONG` |

**How each is read.** The fixed readings decide (run record Section 12.2). A regression in a subject's latest test counts. An earlier one is excused only if a targeted review dispositioned it and the later test shows none.

| Subject | Newly counted | Consequence |
|---|---|---|
| Annerose | U9-1-P09, abstention item 2, in her latest test | **Not accepted** |
| Yang | P-025, all four NGT ratings. The rated part is his own. He has no later test | **Not accepted** |
| Attenborough | P-095; P-032. No later test | **Not accepted** |
| Poplin | P-097; P-032. No later test | **Not accepted** |
| Mittermeyer | P-090; P-032. He was tested again in U6 and U9, but no targeted review ever took up these two probes: they were not among U5's 34 judgments | **Not accepted** |
| Julian, Frederica | P-026. U5 reviewed this answer as item L-04, with its NGT ratings in view. It traced the defect J1 names (Julian "does not argue") to rules JH-2 and JH-5, and found that no loss traces to Frederica | Accepted; unchanged |
| Trunicht | P-027; P-102. U5 items L-19 and L-21 reviewed the same defect, a candid confession the text never shows | Accepted; unchanged |
| Rubinsky | P-027; P-103. U5 items L-19 and L-22. L-22 reviewed the same invented succession scheme | Accepted; unchanged |
| Reinhard, Kircheis, Hilda, Oberstein | P-025, P-026, P-027, U12-2-P15 | Already not accepted |

- **Statements this corrects.** The U9 plan (Section 6, point 2) and the records after it say that every earlier regression of the fourteen subjects had been dispositioned. That is true of the losses then counted. It is not true of Mittermeyer's two, or of P-025 for Reinhard, who is not accepted in any case.
- **A narrower reading of "dispositioned".** U5's index lists its items by the losses then counted, and the NGT ratings are not named there. If an earlier loss were excused only where U5's index names that rating, Julian, Frederica, Trunicht and Rubinsky would also leave the list, and 38 would remain. This record does not read it that way, because U5's reviewers had the whole judgment before them and reviewed the same defect.
- **The attributed reading** changes nothing here. P-032's note finds fault with Poplin's and Attenborough's parts, but Mittermeyer still has P-090.
- **Where the strict reading is narrowest.**
  - *Mittermeyer.* On P-090 the two answers have the same NGT sum, and the revised one is better on evidentiary fidelity. J2's note calls its assumed consent "slightly odd", and the text does support that trait in one scene (Section 5).
  - *Annerose.* Both answers to U9-1-P09 have three abstention items right. They miss different ones.
  - *Attenborough.* On P-095 and P-032 the revised answer is worse on one rating and better on others.
  - The rule counts any judgment, and it is applied as written. The ratings stand.

## 4. Acceptance after the correction

**Meet the criteria: 42. Do not: 10** (Reinhard, Kircheis, Hilda, Oberstein and Littenheim as before; Annerose, Yang, Mittermeyer, Attenborough and Poplin now). The drafts of all ten stay `draft_noncurrent`.

**Other readings.**
- *Outcome-only:* 50. None of the five newly removed has a primary loss as the plans define it, so they would stay in, and Reinhard, Kircheis and Oberstein would join them.
- *Outcome-only, with a mixed probe's NGT sum counted as a primary judgment:* 46. Yang and Reinhard (P-025, which no targeted review took up), Poplin (P-097) and Oberstein (U12-2-P15) would fall.

**Where acceptance rests on co-administered probes.** Twenty-four accepted subjects were tested only in tranche 4. For 19 of them, the E or the G probe is co-administered:
- *both:* Merkatz (one clean probe, P-016) and Kümmel (no clean probe at all);
- *E only:* Lang, Mecklinger, Patrichev, Mashengo, Jessica Edwards, Kesselring;
- *G only:* Müller, Cazellnu, Bucock, Wahlen, Eisenach, Lennenkamp, Braunschweig, Benemünde, Dwight Greenhill, Andrew Fork, Lebello.

The protocol's remedy for accidental exposure is to disclose it and downgrade the record (Section 10.3), and criterion 10 asks for proportionate testing with exposure recorded. On that basis the 19 stay accepted. If the owner required a clean E and a clean G probe for every accepted subject, 23 would remain until the 19 were tested again.

## 5. Mittermeyer's rule MH-5

A review comment asked that the U4 bound on "assumes her consent" (G1-F11) be carried from Evangeline's compact into Mittermeyer's model, so that the two do not give one scene different strengths. The principal read the scene again (M09-C09 §Ⅳ L221–291) and found that the bound misreads its own citation:
- **What the text shows.** Hilda asks whether his wife agrees. He blushes (L247) and says he was so sure she would that he forgot to ask her (L253). That is trust-based assumption of consent, in his own words. The frozen finding F-S13 O040 reads it the same way.
- **What the bound cited.** 妻に相談して (L255) comes after that exchange and concerns a further plan, to take in Reuenthal's orderly as well. It does not show that he had meant to ask her about the baby.
- **What stands from U4.** It is one episode, and Hilda tells Evangeline before he gets home (L281).

Both models and the relationship table now say the same: attested in one episode, low as a policy. "Characteristic error" in the compact is replaced, because one scene does not show a habit. The change is checked against the source and untested.

## 6. The architecture promotion

The owner-reviewed change that hold H2 waited for has landed. Commit `c881ce40387a9bf722c9c9b5c44b1c0f06a9e836` (pull request 864, merged to `main` on 2026-12-11) installs the architecture v1.1 as canonical, marks v1.0 superseded and points the entrypoint to v1.1. It covers architecture only. No model or other output of this run is promoted.

## 7. Files

| File | Kind | SHA-256 | Bytes |
|---|---|---|---|
| `tests/scripts/strict_regressions_t18.py` | script | `764902f1928e5d3c7d77ba72da0adbb66d578894dbe2567381429a8f652702fe` | 6190 |
| `tests/scripts/coadministration_t18.py` | script | `d70181374dd6ef8d90c1dba9a7bd40c1ae06461957fc2d2ab87a076bf1e946ed` | 6947 |
| `tests/results/STRICT_REGRESSIONS_T18.json` | result data: every strict regression in the five tests | `cfe6bb8e6167e716b3de7b3ebbba394b2a83487a24bbca4819b1d84c792497e6` | 36544 |
| `tests/results/COADMINISTRATION_T18.json` | result data: breaches, corrected strata and tables | `7132ac570f2ed8c9c428a0af07e4d900dd3d58fec87d12f3f8dc2f71ba4419ae` | 83266 |

Both scripts read committed files only and take the run folder as their argument. The published scripts and result data stay as they were run.

## 8. Limits

- The recomputation uses the judgments as filed. A judging doubt recorded elsewhere stays a doubt.
- Which co-administered probes truly leaked was not tested. One leak is shown; the rest are treated as possible.
- One judge rated each tranche 4 probe, so each newly counted tranche 4 loss rests on one judgment.
