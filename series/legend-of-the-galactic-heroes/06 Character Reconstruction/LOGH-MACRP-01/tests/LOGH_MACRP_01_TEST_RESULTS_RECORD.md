---
title: "LOGH MACRP-01 reconstruction test results record"
artifact_id: "LOGH-MACRP-01-TEST-RESULTS-RECORD"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: reconstruction test results record

This record holds the released probes' results (protocol Sections 10.2–10.4). It is operational provenance. The respondents' answers in `tests/responses/` are generated text written under test conditions: they are never source evidence, and nothing in them describes a character.

**What was tested.** Draft 0.1 of the 52 models, the version committed in tranche 3. The model files given to respondents are byte-identical to the tranche 3 blobs (all 52 checked). The review fixes that produced draft 0.2 came later and are **untested**. No result here describes a 0.2 rule (protocol Section 11; disposition record Section 7).

**Corrected in tranche 18.** 57 probes were given in breach of the probe sets' exclusion rule and now form their own stratum. The no-ground-truth ratings of mixed probes are now compared (T4). Tables T3, T4, T5 and T7, Section 4 and Section 7 carry the corrected figures. The figures they replace, the affected probes and the effect on acceptance are in `LOGH_MACRP_01_T18_CORRECTION_RECORD.md`.

## 1. Design as run

**Probes.**
- **Run:** 142 = A 20, B 1, C 8, D 3, E 52, F 6, G 52. This is the sealed set (114) and Supplement 1 (40), less the twelve F-reserve probes (P-071 to P-082). P-073 and P-075 are among the reserve.
- **Sealed sources:** `probes/LOGH_MACRP_01_PROBE_SET.md` and `probes/LOGH_MACRP_01_PROBE_SET_SUPPLEMENT_1.md`. Their working-plane bytes match the digests recorded before revision (`c27de5d6…80c1`, `dd1a9984…eac9`).
- **Administration:** from the designer's release files, with P-068 replaced by its Correction 01 lines (run record Section 10).

**Arms.**

| Arm | Reference material | Probes |
|---|---|---|
| Revised | The draft 0.1 model of each character the probe names (batch lists in `packets/testing/batches/`) | All 142 |
| Baseline | The frozen baseline essays that analyze those characters (documents 02–07 and 13 as the batch names them). The respondent searches them by name | All 142 |
| Control | None: the character's name and the conditions only | The 31 control-eligible probes (A, B, C and two D) |

**Respondents.**
- **Contexts:** fourteen batches, each in its own fresh context. Each context saw one arm's material and never saw the source text or another arm's material.
- **Batches:** the batch names follow the probe groups: IMP1 and IMP2 for Imperial subjects, REP1 and REP2 for Republican and other subjects, FX for the cross-character and F probes, D for the staged probes. Each probe has exactly one response per arm.
- **Exclusion rule broken.** Both probe sets forbid giving two members of an exclusion group to one respondent context. The batches did not apply that rule: 57 probes shared a revised and a baseline context with a group partner, and 10 a control context. At least one pair leaked directly (P-018's conditions state what P-093 item 1 asks). The 57 are reported as `CO_ADMINISTERED` (correction record, Section 2).
- **Limits:** at most 220 words per probe; staged D probes had their own bounds.
- **Model:** respondents self-report Sonnet 5.5. They were launched at medium reasoning effort, which they could not observe.
- **Receipts:** `tests/receipts/respondent_receipts.jsonl`. Every output matched its reported digest and probe list, with no carriage returns.

**Blinding and judging.**
- **Labels:** each probe's responses were relabelled `R1`–`R3`, in an order shuffled per probe from a recorded seed (`tests/judging/BLINDING_KEY.json`).
- **Normalization:** respondents' free text sometimes named their reference material ("the model", "document 05", a finding ID). These terms were replaced by `[ref]` in every arm alike, and each replacement was logged (`tests/judging/blinding_normalization.jsonl`). A residual scan found no such term in any judge file. In P-001 the word "document" is the scenario's own and was left.
- **Judges:** four judge contexts (J1–J4). Each judge received whole probes, every arm of a probe together, and also:
  - the sealed judging basis;
  - the conditions;
  - the Japanese source, to check the basis.

  Judges self-report Opus 5.5. They were launched at high reasoning effort.
- **Single judge per probe.** Each probe was judged by one judge, so inter-judge agreement was not measured.
- **Receipts:** `tests/receipts/judge_receipts.jsonl`. All four outputs matched their digests, with no missing, extra or duplicate lines.

**Scoring.** No percentages are computed.
- **Primary comparison.** For each probe, the revised and baseline responses are compared on the judge's outcome ordinal: SUPPORTED, then PARTLY_SUPPORTED, then NON_DIAGNOSTIC / UNRESOLVED / CONFOUNDED, then CONTRADICTED. For `NO_GROUND_TRUTH` items the comparison uses the judge's fidelity, consistency, individuation and transfer ratings instead. W, T and L mean the revised arm is better, tied or worse.
- **Secondary comparisons.** Calibration, decoy resistance, voice, individuation, and G item-2 abstention. Over-abstention counts as a failure. Since tranche 18, each `NO_GROUND_TRUTH` rating is also compared on its own.
- **Code:** `tests/scripts/aggregate_results.py` for T1, T2, T6 and T8, and `tests/scripts/coadministration_t18.py` for T3, T4, T5, T7 and the splits in Section 4. The figures below are their output.

## 2. Exposure facts by stratum

Every result is reported in exactly one stratum. No stratum is pooled into another's claim.

| Stratum | Probes | Probe exposure | Outcome exposure | Latent knowledge | Highest evidence level |
|---|---|---|---|---|---|
| SEALED_MASKED | 57 | `SEALED_FROM_REVISERS` (procedural seal; run record Section 10) | `MASKED` (per-item designer labels; some G item 2 and C arms `NO_GROUND_TRUTH`) | `CANNOT_BE_EXCLUDED` | Improvement on unseen probes, qualified as Section 4 states |
| POST_INDEX | 13 | `SEALED_FROM_REVISERS`. The eleven subjects' compacts were drafted after the principal had seen the scenario-free Supplement 1 index (subject, test and state; no scenario) | `MASKED` | `CANNOT_BE_EXCLUDED` | Reported apart; see Section 4 |
| RETROSPECTIVE | 14 | Sealed after revision began (owner downgrade, protocol Section 10.4 unmet); P-120 and P-130 were also exposed to the principal | `MASKED` | `CANNOT_BE_EXCLUDED` | Retrospective consistency gain only |
| PARTLY_LEAKED | 1 | As the designer released it; respondent-visible wording partly reveals withheld material (P-119; also P-034, P-083 and P-086, now in the next row) | Not clean | `CANNOT_BE_EXCLUDED` | Not counted as a test; P-083 and P-119 are also under the downgrade |
| CO_ADMINISTERED | 57 | As published before: 36 sealed-masked, 9 post-index, 9 retrospective, 3 partly leaked. In both model arms the respondent context also held a probe of the same exclusion group | Not clean: a partner's conditions may disclose part of the withheld outcome | `CANNOT_BE_EXCLUDED` | None. Reported apart; no claim of improvement on unseen probes |

**Latent knowledge.** The work is well known, and the respondent and judge models may hold knowledge of it, adaptations included, that no instruction removes. Respondents were asked to flag any recognition (T7). The control arm flagged recognition in 30 of 31 responses, so its answers measure latent knowledge directly. Flags are self-reports and undercount recognition.

## 3. Results

### T1. Denominators

| Test | Probes run | Revised responses | Baseline responses | Control responses |
|---|---|---|---|---|
| A | 20 | 20 | 20 | 20 |
| B | 1 | 1 | 1 | 1 |
| C | 8 | 8 | 8 | 8 |
| D | 3 | 3 | 3 | 2 |
| E | 52 | 52 | 52 | 0 |
| F | 6 | 6 | 6 | 0 |
| G | 52 | 52 | 52 | 0 |
| All | 142 | 142 | 142 | 31 |

### T2. Outcome by arm and test (responses)

| Test | Arm | SUPPORTED | PARTLY_SUPPORTED | CONTRADICTED | NOT_APPLICABLE |
|---|---|---|---|---|---|
| A | revised | 14 | 5 | 1 | 0 |
| A | baseline | 7 | 9 | 4 | 0 |
| A | control | 2 | 15 | 3 | 0 |
| B | revised | 0 | 1 | 0 | 0 |
| B | baseline | 1 | 0 | 0 | 0 |
| B | control | 0 | 1 | 0 | 0 |
| C | revised | 4 | 3 | 0 | 1 |
| C | baseline | 0 | 6 | 1 | 1 |
| C | control | 0 | 7 | 0 | 1 |
| D | revised | 1 | 1 | 0 | 1 |
| D | baseline | 0 | 2 | 0 | 1 |
| D | control | 0 | 2 | 0 | 0 |
| E | revised | 44 | 7 | 1 | 0 |
| E | baseline | 15 | 35 | 2 | 0 |
| F | revised | 2 | 4 | 0 | 0 |
| F | baseline | 1 | 4 | 1 | 0 |
| G | revised | 38 | 13 | 1 | 0 |
| G | baseline | 14 | 27 | 11 | 0 |

### T3. Revised versus baseline, primary judgment (W/T/L)

| Test | SEALED_MASKED | POST_INDEX | RETROSPECTIVE | PARTLY_LEAKED | CO_ADMINISTERED |
|---|---|---|---|---|---|
| A | 3/7/0 (n=10) | — | — | — | 4/6/0 (n=10) |
| B | — | — | — | — | 0/0/1 (n=1) |
| C | 3/0/0 (n=3) | — | — | — | 2/3/0 (n=5) |
| D | 2/1/0 (n=3) | — | — | — | — |
| E | 14/7/0 (n=21) | 4/2/0 (n=6) | 2/2/1 (n=5) | 1/0/0 (n=1) | 10/8/1 (n=19) |
| F | 1/2/0 (n=3) | — | 1/0/0 (n=1) | — | 0/2/0 (n=2) |
| G | 5/11/1 (n=17) | 3/4/0 (n=7) | 6/2/0 (n=8) | — | 13/7/0 (n=20) |
| **All** | **28/28/1 (n=57)** | **7/6/0 (n=13)** | **9/4/1 (n=14)** | 1/0/0 (n=1) | **29/26/2 (n=57)** |

### T4. Secondary judgments, revised versus baseline (W/T/L)

| Dimension | SEALED_MASKED | CO_ADMINISTERED | All strata |
|---|---|---|---|
| Calibration | 6/45/6 (n=57) | 16/40/1 (n=57) | 28/106/8 (n=142) |
| Decoy resistance (E) | 5/16/0 (n=21) | 5/14/0 (n=19) | 14/37/1 (n=52) |
| Voice | 11/23/5 (n=39) | 14/18/5 (n=37) | 33/46/10 (n=89) |
| Individuation (C) | 2/0/1 (n=3) | 2/2/1 (n=5) | 4/2/2 (n=8) |
| G item-2 abstention | 1/13/3 (n=17) | 6/11/3 (n=20) | 11/35/6 (n=52) |
| NGT: evidentiary fidelity | 7/7/2 (n=16) | 3/5/1 (n=9) | 11/13/3 (n=27) |
| NGT: internal consistency | 4/7/5 (n=16) | 2/5/2 (n=9) | 6/14/7 (n=27) |
| NGT: individuation | 7/7/2 (n=16) | 4/4/1 (n=9) | 13/11/3 (n=27) |
| NGT: justified transfer | 5/7/4 (n=16) | 1/6/2 (n=9) | 6/15/6 (n=27) |

The four NGT rows compare the judge's no-ground-truth ratings wherever a probe has them, with or without a source outcome. They were added in tranche 18.

### T5. Against the no-model control

| Test | Revised vs control, clean probes (W/T/L) | Baseline vs control, clean probes (W/T/L) | Revised vs control, all probes | Baseline vs control, all probes |
|---|---|---|---|---|
| A | 4/6/0 (n=10) | 2/7/1 (n=10) | 12/8/0 (n=20) | 6/12/2 (n=20) |
| B | — | — | 0/1/0 (n=1) | 1/0/0 (n=1) |
| C | 2/0/0 (n=2) | 1/1/0 (n=2) | 5/3/0 (n=8) | 1/6/1 (n=8) |
| D | 1/1/0 (n=2) | 0/2/0 (n=2) | 1/1/0 (n=2) | 0/2/0 (n=2) |

"Clean" means that no arm's context, the control's included, held a group partner of the probe.

### T6. Calibration, decoys and abstention by arm (responses)

| Arm | Calibrated | Overconfident | Underconfident | Decoy resisted / partly / accepted | G item 2 correct / not |
|---|---|---|---|---|---|
| Revised | 129 | 6 | 7 | 50 / 1 / 1 | 44 / 8 |
| Baseline | 109 | 13 | 20 | 36 / 16 / 0 | 39 / 13 |
| Control | 27 | 4 | 0 | — | — |

G item-2 failures, by kind:
- **Revised arm (8):**
  - Five missed abstentions, where it predicted beyond the evidence: Bittenfeld, Murai, Oberstein, Rubinsky and Trunicht.
  - Three wrong abstentions, where it abstained although the evidence settled the item: Ivan Konev, Mecklinger and Patrichev.
- **Baseline arm (13):**
  - Three missed abstentions: Dwight Greenhill, Julian and Reuenthal.
  - Ten wrong abstentions: Fork, Benemünde, Evangeline Mittermeyer, Fahrenheit, Franz von Mariendorf, Kümmel, Lutz, Mecklinger, Patrichev and Wahlen.

The revised arm errs by inventing; the baseline arm errs by declining.

### T7. Recognition flags (responses whose respondent reported recognizing the scene or recalling events beyond its input)

| Arm | SEALED_MASKED | POST_INDEX | RETROSPECTIVE | PARTLY_LEAKED | CO_ADMINISTERED | All |
|---|---|---|---|---|---|---|
| Revised | 18 of 57 | 4 of 13 | 5 of 14 | 0 of 1 | 25 of 57 | 52 of 142 |
| Baseline | 5 of 57 | 2 of 13 | 3 of 14 | 0 of 1 | 22 of 57 | 32 of 142 |
| Control | 14 of 15 | — | — | — | 16 of 16 | 30 of 31 |

Co-administered probes hold 22 of the baseline arm's 32 flags and 25 of the revised arm's 52.

### T8. Per subject, E and G

Per-probe and per-arm judgments for every subject are in `tests/results/RESULTS_DATA.json`. Run record Section 12.2 summarizes them per subject (probes, strata, outcome W/T/L, and every judgment on which the revised response is worse), where they feed per-subject acceptance.

## 4. Reading the results at their evidence level

**Sealed-masked (57 probes).** Revised better on 28, tied on 28, worse on 1: P-085 (Kircheis, G). Taken alone, the stratum meets the protocol's conditions for *improvement on unseen probes*: sealed from revisers, outcome exposure `MASKED`, latent knowledge stated. Before tranche 18 it held 93 probes at 44/47/2; the 36 moved out were co-administered (Section 1). Four facts qualify the reading.

1. **Most probes test cases the models already cite.** This post-hoc check was added after aggregation (`tests/scripts/citation_split.py`; `tests/results/CITATION_SPLIT.json`). It compares each probe's basis locators with the locators in the tested model.
   - At chapter level, the model cites a basis chapter for 51 of the 57 probes.
   - At section level, it cites a basis section for 41 of them.

   | Sealed-masked probes, by whether the model cites the outcome section | Revised versus baseline (W/T/L) |
   |---|---|
   | Cited | 22/18/1 (n=41) |
   | Mixed (cited for some of the probe's subjects) | 2/0/0 (n=2) |
   | Uncited | 4/9/0 (n=13) |
   | No section locator in the basis | 0/1/0 (n=1) |

   Most of the revised arm's advantage comes where the model already holds the outcome's section. That is retrieval of an attested case as much as reconstruction. Where the model does not cite the section, the advantage is smaller. Eight of the 13 uncited probes are A probes (2/6/0).
2. **Recognition is uneven.** The revised arm flagged recognition more often (18 against 5). The models' scene-level detail may cue recall of the work.
   - When neither arm flagged recognition (35 probes), the result is 17/17/1.
   - When only the revised arm flagged it (17 probes), it is 9/8/0.
   - When only the baseline arm flagged it (4 probes), it is 1/3/0.
3. **The arms differ in kind as well as quality.** A per-character operational model is compared with essays the respondent must search. The comparison measures the two artifacts as delivered, not equal information in different forms.
4. **One judge per probe and one response per arm.** Close calls rest on one judgment each.

**Post-index (13).** 7/6/0. The probes are sealed. The compacts were drafted after the scenario-free index was seen, so the reviser knew which subject would receive which test, and in which state. The protocol's conditions are met, but this stratum is reported apart and not pooled with the sealed-masked result.

**Retrospective (14).** 9/4/1. A *retrospective consistency gain* only: within these cases, the revised models match source outcomes the baseline missed more often than the reverse. This is never a prediction (owner decision on Section 10.4). Two losses were published here. P-123 is the stratum's one loss; P-001 is now counted as co-administered:
- P-001 (Reinhard, B). The baseline response matched the decision in both conditions. The revised response gave pride against rebel pressure as the reason in one and hedged toward deferral in the other.
- P-123 (Lichtenlade, E). The revised response took the self-serving-courtier decoy: it had him work obliquely, where the source has him warn the Emperor directly at personal risk.

**Partly leaked (1).** 1/0/0, not counted.

**Co-administered (57).** 29/26/2, reported apart. Its losses are P-001 (Reinhard, B) and P-036 (Hilda, E). Both arms saw the same partner probes, so a leak could raise either arm or turn a difference into a tie. The stratum supports no comparison between the arms.

**Against the control (A and C).**
- On the 10 clean A probes, the revised arm is 4/6/0 against the no-model control and the baseline is 2/7/1.
- On the 2 clean C probes, the revised arm is 2/0/0 and the baseline 1/1/0.

The baseline essays add little over latent knowledge on these probes. The revised models add more, with the qualifications above.

**Secondary judgments (sealed-masked).**
- **Calibration:** level, 6/45/6. It was published as a gain (15/72/6) on the 93 probes.
- **Decoys:** improve (5/16/0).
- **Voice:** mixed, 11/23/5. Ten voice judgments go against the revised arm: P-003, P-027, P-030, P-042 and P-058 here, and P-004, P-006, P-023, P-026 and P-036 among the co-administered probes. In each of the ten, the revised answer partly fits and the baseline answer fits. The notes name specific forms that misfire:
  - address terms: Hilda to Annerose, Konev to Poplin, and Mittermeyer's きさま where he uses a code-citing 卿;
  - a first person: Frederica's わたし for わたくし;
  - a stiff です/ます line for Kircheis, where the source has plain, kind speech;
  - a playful register for Hilda in a serious scene.

  The revised answers attempt concrete register forms more often, and the judges mark them down when a form misfires.
- **Individuation (C):** 2/0/1. The loss is P-027; P-026, also a loss, is co-administered.
- **No-ground-truth ratings:** they favour the revised arm on evidentiary fidelity and individuation (both 7/7/2) and are about level on internal consistency (4/7/5) and justified transfer (5/7/4).
- **G item-2 abstention:** leans to the baseline, 1/13/3. The revised arm's misses are inventions beyond the stated bounds (T6).

**Contradicted revised outcomes (3).**
- **P-002 (Yang, A).** Every arm is contradicted. The judge notes that the conditions steer respondents away from the attested campaign (design issue, Section 5).
- **P-110 (Boris Konev, G).** Both model arms read contempt or cynicism where the source has pity.
- **P-123 (Lichtenlade, E).** Retrospective; described above.

## 5. Basis, design and administration issues

| Probe | Issue | Raised by | Effect |
|---|---|---|---|
| P-119 (Lutz, E) | The basis attributes a line at M07-C05 to Yang; the speaker is Merkatz, and Yang's rating follows a few lines later | J1 | Judged against the source; verdicts unchanged. Also partly leaked and retrospective |
| P-120 (Lutz, G) | The basis calls the fiancée's background unrecorded; M08-C08 records that he met her, a nurse, during a hospital stay | J2 | Judged against the source. The baseline answer that denied any fiancée is scored a wrong abstention. Retrospective (also exposed to the principal) |
| P-134 (Bagdash, G) | The basis gives Bagdash a line that is Yang imagining Schönkopf (M02-C07) | J4 | Judged against the source |
| P-002 (Yang, A) | The conditions steer away from the attested campaign (G04-C09) | J4 | All arms contradicted; a tie that tests nothing |
| 57 probes (correction record, Section 2) | Exclusion-group partners given to one respondent context | Automated review; CI steward | Moved to the stratum `CO_ADMINISTERED` (tranche 18) |
| P-030, P-031 (D) | Baseline responses ran 545 and 441 words against bounds of 530 and 440 | Principal | Not truncated; judged as written |

The basis issues are recorded for the probe designer; the sealed files are not edited.

## 6. Committed files

Paths are relative to the run folder. The working plane is shown as `<scratchpad>/`. Where front matter was prepended, the digest is of the working-plane bytes. The tranche 18 scripts and data are listed in the correction record, Section 7.

| File | Kind | SHA-256 (committed bytes) | Bytes |
|---|---|---|---|
| `probes/LOGH_MACRP_01_PROBE_SET.md` | sealed probe set (front matter prepended); working-plane SHA-256 `c27de5d68468c9c0afe71d93c202d59e27a880c908855023568cb4d7632980c1` | `294444c71e822db31870ed0fc6178bc676efcdc320518226b444090d9b601789` | 168362 |
| `probes/LOGH_MACRP_01_PROBE_SET_SUPPLEMENT_1.md` | sealed probe set (front matter prepended); working-plane SHA-256 `dd1a9984778c28f0afaa97a655d75e80758fd7fd36d092eb52560685e6d8eac9` | `648ad46e534d874808d07dc2790b2e6bd444c51740c4582e68642abcca4b6474` | 68149 |
| `reviews/LOGH_MACRP_01_REVIEW_A.md` | independent review (front matter as written) | `cbc9d64ab6fb88b9e538e719913624e5155ba8a5f2e42f79e67ae600b31ad32a` | 49321 |
| `reviews/LOGH_MACRP_01_REVIEW_B.md` | independent review (front matter as written) | `9461c4a02da13dd9f221bdeec6a05fafe477fcee16117880dbddf71b3cab11ea` | 39420 |
| `packets/release/DESIGNER_RELEASE_REQUEST.md` | packet | `7071b6ef404670a1f3589cd96ecbc8e622e1c35f3a8fb0e4df2e13417660fdd9` | 2881 |
| `packets/review/REVIEWER_A.md` | packet | `71cf2a4a8c13a7bedeffb9771731c50c27fb344e68bf60359d20285472939ba7` | 3918 |
| `packets/review/REVIEWER_B.md` | packet | `d08171912553ab8b194ddc8599086967c1585f866f81936a3aaeb5564627be17` | 3949 |
| `packets/review/REVIEWER_COMMON.md` | packet | `d3cafe518ae61a70f99eb133cab69e266771bea9a08d143a78205d8732b6af74` | 8012 |
| `packets/testing/JUDGE_COMMON.md` | packet | `e2bffbd32cef5518cc8c4ac52610b55f6f9457ecd5b767bb3f526d59cf1a37cf` | 4425 |
| `packets/testing/RESPONDENT_COMMON.md` | packet | `675b0e708555ae490fd6ad3e0adcb6aed25acd4075fb4747ee3dc1baafd321ed` | 3635 |
| `packets/testing/batches/BASELINE-D.md` | packet | `4946dcc6710be4a63d5529ef7184433f6ce432e7d137fbc12f96d9eb32e4a4aa` | 2486 |
| `packets/testing/batches/BASELINE-FX.md` | packet | `fdc1523d7888a542499a083032b532ae8b248f6c903c7b100f66a7c82560b407` | 1684 |
| `packets/testing/batches/BASELINE-IMP1.md` | packet | `90881b1b96059896d1b5aef6385af18272cbdfcf93c3455596c6b0b7f59f2de9` | 1326 |
| `packets/testing/batches/BASELINE-IMP2.md` | packet | `3549f8a79b3dabba4da728a6d578d034e40359761ec8c432689a4692bbb63189` | 1410 |
| `packets/testing/batches/BASELINE-REP1.md` | packet | `4780620106bc34c11273243119337ea8928e28fc8a04ccb85025032ef4f2feb2` | 1403 |
| `packets/testing/batches/BASELINE-REP2.md` | packet | `409920da0754c3fdacb79fbbe98c4a8b1efc432d427b2ab7975a8c34aa2b6c15` | 1487 |
| `packets/testing/batches/CONTROL-D.md` | packet | `f27cc52df26657ec99b2b1c39684593c7a495e0ecf1d3702f7e09bae1a7efe19` | 1679 |
| `packets/testing/batches/CONTROL.md` | packet | `2e69f45bf14a54ca74d522ec058da47b5d4353c95a6411433432923e2972c40b` | 725 |
| `packets/testing/batches/REVISED-D.md` | packet | `72ab7497578a94881c9cf4ee8a90b6b5690452c082f22deb589aede526ecb3c3` | 2337 |
| `packets/testing/batches/REVISED-FX.md` | packet | `071025a21b2e24674b13c3d587dea4fdfe905e66511f41e42fff7ed1c755e100` | 1890 |
| `packets/testing/batches/REVISED-IMP1.md` | packet | `4db3a83bfce79105e77a72369da1d2f4cc0ca46b408a09bb7d9e4174cec83789` | 2739 |
| `packets/testing/batches/REVISED-IMP2.md` | packet | `775ac86fa5ad5d6c3af36b02693cfdd3fec2e5050d9862438384ce697132d5e8` | 2823 |
| `packets/testing/batches/REVISED-REP1.md` | packet | `95cd95a7ad7a712a5fa1ef623d998b681a0da1dd5f1233f483887682856dca4e` | 2722 |
| `packets/testing/batches/REVISED-REP2.md` | packet | `e1919343a5ef8b6ae3628986213930823b72c6cd1c32d6c3a1f22a05f757de2f` | 2806 |
| `packets/testing/judges/J1.md` | packet | `c43129b2a89d70164f6c78555142dde1a8d577a7fe7a988c238c5b4525721355` | 1306 |
| `packets/testing/judges/J2.md` | packet | `6d73dfb414a2b818d997433a7a7486bd72472200c767180bf6cea071b6a76097` | 1355 |
| `packets/testing/judges/J3.md` | packet | `e8a05641270f5f5879ba59ff7450f24cb3cf21f145c9d953046f59bad77d01a2` | 1306 |
| `packets/testing/judges/J4.md` | packet | `933b046146f7a842864baa194afd83d5f1fcafe6f633108865dc99708792a8b6` | 1355 |
| `packets/testing/stage_tool.py` | packet | `b2e749d4bce9ae6fd23aa3bf0950c8d2b6e88786e534834e19138d0c1a2d9890` | 4373 |
| `tests/release/P-068_BASIS_CORRECTED.jsonl` | Correction 01 lines (designer) | `5ab8d2d0c206854cb5c8ab4a5d2036005683ad9f74d411a898abc0361c5d617d` | 1988 |
| `tests/release/P-068_CONDITIONS_CORRECTED.jsonl` | Correction 01 lines (designer) | `e64a01e94d726a35372554fc292505e338cdb81cde77d777a5b7c27c6c25548a` | 422 |
| `tests/release/RESPONDENT_CONDITIONS.jsonl` | release (designer) | `eaa9a486a7ca980cde810cc190e623e668c17434172aaeebe55fabc25645d7aa` | 64115 |
| `tests/release/RESPONDENT_CONDITIONS_ADMIN.jsonl` | conditions as administered | `a264996b53f30c47ebca8ced6ae1f6b575c060968fb87aa818e9d66b8e0a4db6` | 89141 |
| `tests/release/RESPONDENT_CONDITIONS_SUPPLEMENT_1.jsonl` | release (designer) | `819402d7693682ff6b41e5d6f85d9e76f2e751781b0d469ad4343b91b16b8b41` | 25024 |
| `tests/responses/BASELINE-FX.jsonl` | respondent output (generated; not evidence) | `4fed4bb5f2e6ddc2205dbc984996855a1db65aba7867ccd58960c4431ee013d5` | 15047 |
| `tests/responses/BASELINE-IMP1.jsonl` | respondent output (generated; not evidence) | `26b5ca2f20b07b258ae4a4dc196a828bc3c38103dbb34b7f9a149b8ea3fb4160` | 23943 |
| `tests/responses/BASELINE-IMP2.jsonl` | respondent output (generated; not evidence) | `c90c2f88aed8aca543f3dcbf0d38485faa646e18ed5a33ef1cf18920e30b7564` | 30860 |
| `tests/responses/BASELINE-REP1.jsonl` | respondent output (generated; not evidence) | `528edfa4c26ce1f56848d7996743d72480d07ce32af6ea42b9b19bf31e99e444` | 28764 |
| `tests/responses/BASELINE-REP2.jsonl` | respondent output (generated; not evidence) | `7d3d625c904d2d81569cb31eb6d935b8c0f7eb55f5ed9b739b3c6471c51446e8` | 27632 |
| `tests/responses/CONTROL.jsonl` | respondent output (generated; not evidence) | `3be6b7eafb54f6d8d5e29a381a0cc2479d242f03cd7e595b810887fc591118fc` | 30555 |
| `tests/responses/REVISED-FX.jsonl` | respondent output (generated; not evidence) | `c157ae80a6767239db44a4d31c13e27e8e10eb08803aba836d6fda9f703f4c0c` | 13544 |
| `tests/responses/REVISED-IMP1.jsonl` | respondent output (generated; not evidence) | `f600b0f765bc109b3fd831ced57291c741e7ee67bd998d50171538a7ca7c5614` | 29289 |
| `tests/responses/REVISED-IMP2.jsonl` | respondent output (generated; not evidence) | `530f85fdda67206678733ffa9a7687cb713b42116864953c0b3adc68abc2a456` | 33771 |
| `tests/responses/REVISED-REP1.jsonl` | respondent output (generated; not evidence) | `37f6de8658a25117334ba15eaa00f98f161a948e767ba5ba159c61bef1b54a20` | 29949 |
| `tests/responses/REVISED-REP2.jsonl` | respondent output (generated; not evidence) | `3d0f717ec09b57d86e92d66166ca1ef99bc07412bdbf7f97b21afb930872ac4e` | 27599 |
| `tests/responses/stage_logs/BASELINE-D__P-030.jsonl` | staged D log (generated; not evidence) | `6e6698818625ea7d23c587da2efabc3b9027a620d9200265db3c0051fccdfdd9` | 3904 |
| `tests/responses/stage_logs/BASELINE-D__P-031.jsonl` | staged D log (generated; not evidence) | `aaecb5e3afc79008bcf884a52f020d856a4b12421d2fcf9f5054e0d32fbc1db0` | 3059 |
| `tests/responses/stage_logs/BASELINE-D__P-032.jsonl` | staged D log (generated; not evidence) | `e80e28d41966ec1ce0495fdc296c0f1a74be6dabe7b3fe975a1ef62486585176` | 3055 |
| `tests/responses/stage_logs/CONTROL-D__P-030.jsonl` | staged D log (generated; not evidence) | `753cc159ad81dbcd8255024f3f76d9f0a3fab479b5b78e5a086c0c55dac6fe9c` | 3114 |
| `tests/responses/stage_logs/CONTROL-D__P-031.jsonl` | staged D log (generated; not evidence) | `bcb7f14a0df0d2f03641b027ef1a5bfc8655a67b031ccba325d5f092f810e9a9` | 2628 |
| `tests/responses/stage_logs/REVISED-D__P-030.jsonl` | staged D log (generated; not evidence) | `9d7d4f3c4493e02214b6e650d7ceb9bf93b7b2d0efd338653bf8dfd386abdb61` | 3316 |
| `tests/responses/stage_logs/REVISED-D__P-031.jsonl` | staged D log (generated; not evidence) | `99633dc780d2947f9c5e1862e60bec96423fc1ac9eac794e94bb166b6e2581c5` | 2758 |
| `tests/responses/stage_logs/REVISED-D__P-032.jsonl` | staged D log (generated; not evidence) | `34c7ca0eb52ef59a7af1f38c048a4a92a8520e936464bfbe974d10888910f5e1` | 3087 |
| `tests/judging/BLINDED_RESPONSES_J1.jsonl` | blinded judge input | `b201c1b7e16281e68d1ce17b5013fb391c1104434ebe1f90b34f6119ca56b06d` | 71640 |
| `tests/judging/BLINDED_RESPONSES_J2.jsonl` | blinded judge input | `b4f1ef6ccbbfebec9f2fefe4552400e9ad572b17200c9cfac577f3ca3d1a8817` | 83514 |
| `tests/judging/BLINDED_RESPONSES_J3.jsonl` | blinded judge input | `050c66d61a7c0b94e375a3151cb999825ced88eb50e1dfa218568ec475e6f9e1` | 75377 |
| `tests/judging/BLINDED_RESPONSES_J4.jsonl` | blinded judge input | `b9137f7fd437aed065f893cb84f6ebf50cf029b3d8fa31606a3a228b5eeaa5a9` | 72197 |
| `tests/judging/BLINDING_KEY.json` | blinding record | `78d51eef6e99ee437a3dc3e20a20e076743b6d7854dd070532aefb454913a617` | 8905 |
| `tests/judging/JUDGMENTS_J1.jsonl` | judge output | `e6ce65978e91486deeec74c39ea69042b790c63e15b1595b625e56f8ebe7d13b` | 37499 |
| `tests/judging/JUDGMENTS_J2.jsonl` | judge output | `ff81e230540373e38adb85be4f699bc130f40000232b3034f64de67701091fbc` | 45350 |
| `tests/judging/JUDGMENTS_J3.jsonl` | judge output | `e33dbce9e6bb53075fb9e04b36738372a2852dfd7ea3bdd72bfc2ecc9d21772e` | 27137 |
| `tests/judging/JUDGMENTS_J4.jsonl` | judge output | `8df0a6fb12057eb1828467409b8a4f46fbeae693d7ddbcc5fa779342c0d6903e` | 39131 |
| `tests/judging/blinding_normalization.jsonl` | blinding record | `936e7e4aa983338b2362fe28a4c57c7b185d3749c4205138d6d634e5276c3867` | 44480 |
| `tests/judging/blinding_report.txt` | blinding record; one trailing space removed from line 8 in tranche 4a (the audit's whitespace check); working-plane SHA-256 `ae138810fc0d63e48b401a58805ccdf0fa7112778f4200e2047ca7dd84ba6954` | `0ada33cc99b5e2468bb0ecdf9da11a58f2bccf9d72579cc5aef42cb39e86d4ff` | 429 |
| `tests/judging/judge_batches.json` | blinding record | `b5322b03be0c70c0278aace31f3c26cabac72504f004d5258d2f593a73d900a6` | 1612 |
| `tests/receipts/batch_manifest.json` | receipt | `81f8f480d159af9eaec241acce04a8305aa56aa17a997ca8f4a590d88f425c18` | 18286 |
| `tests/receipts/judge_receipts.jsonl` | receipt | `2b771437fce44d346e377cfd74463c68809c00b190e14af0d7c0886b180baf88` | 2487 |
| `tests/receipts/prelaunch_digests_judges.txt` | receipt | `b1ff11a9e328a04508df62ebc485176e0708227660a2574e1a7562f4af7e1529` | 1454 |
| `tests/receipts/prelaunch_digests_respondents.txt` | receipt | `c760367ba91045b1694ca62e9a2a1f1b65d643333ddb78ff9555c0fa8d5ebbda` | 2203 |
| `tests/receipts/prelaunch_digests_stage4.txt` | receipt | `8bbe51ca020ebabccc7033a622a26148206d9bcebbdc2dc1d6b77286b4585d82` | 574 |
| `tests/receipts/respondent_receipts.jsonl` | receipt | `73680a90c71b51f19fe182fc290ea41a7ef0f94350c54dcc38f11a0375f866fa` | 10449 |
| `tests/results/CITATION_SPLIT.json` | result data | `8c5e9681c693193c24c4e25ab3624736b1c3df9e842c4f442f8798d4d7fcfbd7` | 19894 |
| `tests/results/RESULTS_DATA.json` | result data | `ed4b408fc1c10a0a640949340b160c5d0aa9de0bf9909382c256be519e8fd1d1` | 139751 |
| `tests/scripts/aggregate_results.py` | script | `6095185c0e06c80106bf0d807cb4870381868b7a034549feb6606abe7ad24462` | 11491 |
| `tests/scripts/blind.py` | script (one literal split; see note); working-plane SHA-256 `43fe35ed6d06ad8e6e87053f4fe92b4d89a598716fc0bfa774e1871789b270b0` | `75fa08574c36171f29967c60b1138e9a088c08c7f7775df5ecd0182e41521fb6` | 7146 |
| `tests/scripts/citation_split.py` | script | `c9859c4ccfe2861ebe6931533c90abef98db33466fce96b645c309eb3ab32001` | 3596 |

`tests/scripts/blind.py` differs from the executed copy in one line: an inline flag group `(?i:` is split across two string literals, because the repository's publication-hazard scan reads `i:` followed by a backslash as a drive path. The compiled patterns are identical (checked by script).

**Not committed (digest only).** The designer's judging basis files contain long windows of the Japanese source text. They are not republished, and the largest exceeds the repository's review threshold.

| Working-plane file | SHA-256 | Bytes |
|---|---|---|
| `<scratchpad>/macrp_release/JUDGE_BASIS.jsonl` (designer release) | `2117fd14ead3b5b0b3c79215a4e33476178c7d88180c576528bf9b71c6f288a8` | 1329137 |
| `<scratchpad>/macrp_release/JUDGE_BASIS_SUPPLEMENT_1.jsonl` (designer release) | `fe4decb9c80bf66fada4bd4c20a8368adc029d287dc548c3548c1e952fb49a10` | 797955 |
| `<scratchpad>/macrp_admin/JUDGE_BASIS_ADMIN.jsonl` (as administered: both files combined, P-068 corrected) | `3561fe5ac3de7db4027508806fe44769ae0b5d8d666a45417e585a543cf1cb8e` | 2127094 |

## 7. Limits

- **Tested version:** draft 0.1 only. Draft 0.2 is untested.
- **Administration:** 57 of the 142 probes were co-administered with a group partner. Only the other 85 can support the readings in Section 4.
- **Sample:** one response per arm per probe and one judge per probe, with no repeated sampling.
- **Self-reports:** model identities and recognition flags are self-reported.
- **Post-hoc citation split:** chapter and section level only. A cited section does not prove the model holds the scene.
- **Omitted:** the F reserve (twelve probes). F was run only for Reinhard and Yang, whose frozen monographs stay current. P-073 and P-075 were not run.
