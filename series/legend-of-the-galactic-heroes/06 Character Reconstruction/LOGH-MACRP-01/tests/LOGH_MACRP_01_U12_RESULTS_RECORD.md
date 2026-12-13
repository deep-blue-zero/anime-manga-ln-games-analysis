---
title: "LOGH MACRP-01 U12 results record (fresh sealed probe set for draft 0.6 of four subjects)"
artifact_id: "LOGH-MACRP-01-U12-RESULTS-RECORD"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: U12 results record

This record holds the results of the fresh sealed probe set U12 (run record Section 10, "Fresh sealed probe set U12"). U12 tests the drafts of the four plot-critical subjects that regressed in U9, as the U11 coverage review left them: draft 0.6 of Reinhard, Kircheis, Hilda and Oberstein. Under the owner's U10 decision, U11 and U12 are the last review and test of these four subjects in this run (test plan Section 6, point 6). This record is operational provenance only. The respondents' answers in `tests/u12/responses/` are generated text written under test conditions: they are never source evidence, and nothing in them describes a character.

**What was tested.** The four subjects' drafts as frozen at the tranche 15 head `1491d3a84302e270d84a40dc91b61e1edc72aa42`, whose Repository integration audit had passed (run 48017594016, 527 tests) before release. The freeze was recorded at 2026-12-08T08:21:59Z. Two comparators, Yang (U12-1-P15) and Kessler (U12-2-P15), were given at their current drafts, frozen the same way.

| Draft | Version | SHA-256 at the freeze |
|---|---|---|
| `LOGH_MACRP_01_MODEL_REINHARD.md` | 0.6 | `820d162c8a8315c0414e5737d7aac33440a87d5ac7ea12c357fc6adcea8aa65e` |
| `LOGH_MACRP_01_MODEL_KIRCHEIS.md` | 0.6 | `87219dfc8d4e1770dfacbbc1cf66155289626b1aba572f2e468e3942d91706c2` |
| `LOGH_MACRP_01_MODEL_HILDA.md` | 0.6 | `2b84efc1b86f3b234b3495ec335784683f626f1ae8f563acf3b668824c59e53d` |
| `LOGH_MACRP_01_MODEL_OBERSTEIN.md` | 0.6 | `b29efddc4aa4da6b2b623b4ad0524f4bf3a5051efaabf8c987d24f5b2f340eeb` |
| `LOGH_MACRP_01_MODEL_YANG.md` (comparator) | 0.2 | `afc7f7d71bc01e9b71486d62f7e224c87c841d15711f3cc4e560d030723fe7c2` |
| `LOGH_MACRP_01_MODEL_KESSLER.md` (comparator) | 0.4 | `36e1601920e7d53e6f2fb6827c745835ab6c9230863bc823b483b8bb65769b4f` |

The files given to respondents were copied from that commit. Every draft model and derived draft was checked against its blob at the freeze head before release (`tests/u12/receipts/freeze_and_release.txt`). No draft has changed since the freeze, so these results describe the drafts as they now stand.

## 1. Design as run

The design is the one fixed in `packets/u12/U12_TEST_PLAN.md` before either designer was launched, and so before any U12 probe existed. Its SHA-256 (`b0c21083d1b2bf72a7d2512333acd1f31c0f179ef78008188be91d90683581b5`) is in `packets/u11/U11_U12_PRELAUNCH_DIGESTS.txt`, published in tranche 14. The U9 procedure applies (`tests/LOGH_MACRP_01_U9_RESULTS_RECORD.md`, Section 1), with the changes below.

**Probes.**
- **Run:** all 31 sealed probes, in two halves.
  - U12-1 (Reinhard and Kircheis): A 4, B 1, C 3, E 4, G 4.
  - U12-2 (Hilda and Oberstein): A 4, B 1, C 2, E 4, G 4.
- **Sealed sources:** `probes/u12/`, the probe set, index and designer receipt of each half. Each has front matter prepended to the sealed bytes.
- **Release check:** at release, the principal re-computed all ten sealed digests and the digests of the designers' twelve helper files. All match the values published in tranche 14 (run record Section 10; `tests/u12/receipts/freeze_and_release.txt`). The helper files were checked but not released.
- **Administration:** from the designers' four JSONL files, committed unchanged in `tests/u12/release/`. Each batch's respondent saw only its own probes' lines (`tests/u12/release/batch_conditions/`).
- **Exclusion groups:** U12-1-X1 (P01, P08), X2 (P02, P10) and X3 (P06, P09, P12, P16); U12-2-X1 (P01, P09, P14), X2 (P03, P11) and X3 (P05, P12). They were read from each half's exclusion-group convention and cross-checked against each probe's own field (U12-2) or note (U12-1). No context held two members of a group.
- **Coverage:** each of the four subjects has at least two A or B probes, two E, two G and two C probes (designer packet, Section 3; T6 below). No designer wrote a sealed note.

**Batches.** Each half's probes were partitioned into batches per arm by search with a recorded seed (`20261208`; `tests/u12/scripts/build_u12_batches.py`).
- **Hard constraint:** no two members of an exclusion group in one batch.
- **Soft constraints:** no subject twice in one batch, then a spread of test types. Each half has two subjects, so a batch can hold at most one probe of each; both constraints were met with zero repeats. This gives nine small batches per arm and half (U12-1: 2, 2, 2, 2, 2, 2, 2, 1, 1; U12-2: 2, 2, 2, 2, 2, 2, 1, 1, 1) and 45 respondent contexts in all.
- **Control arm:** every A and C probe, as the plan requires (Section 4). The U12-1 designer also marked its B probe (U12-1-P01) control-eligible. The plan governs, so that probe has no control response; the manifest records the flag as not used.
- **Manifest:** `tests/u12/receipts/batch_manifest.json`, with the exclusion groups and the partition cost.

**Arms and contexts.**

| Arm | Reference material | Contexts (probes) |
|---|---|---|
| Revised | The frozen draft of each character the probe names, comparators included (`tests/u12/receipts/model_map.json`) | REVISED-1-B1 to B9 and REVISED-2-B1 to B9, sized as above |
| Baseline | Frozen baseline documents, searched by name. U12-1: documents 02, 03, 04, 05 and 13 (03 for the comparator Yang). U12-2: documents 02, 04, 05 and 13. Each digest was checked against git at the freeze head | BASELINE-1-B1 to B9 and BASELINE-2-B1 to B9, sized as the revised batches |
| Control | None: the character's name and the conditions only | CONTROL-1-C1 (2), C2 (2), C3, C4 and C5 (1 each), and CONTROL-2-C1 (2), C2 (2), C3 and C4 (1 each): every A and C probe, 13 in all |

Every context was a fresh subagent context. No context saw the source text, the judging basis or another arm's output. Two U12-2 baseline contexts also received one line each from document 03, which is not on their list (Section 5); otherwise each saw only its own arm's material. Batch packets: `packets/u12/batches/`.

**Respondents.**
- **Model:** launched with the Sonnet model setting at medium reasoning effort, as in U3, U6 and U9. All 45 self-report Sonnet 5.5.
- **Effort:** none could verify its setting. Thirteen said it appeared, or was, low: REVISED-1-B4, REVISED-1-B8, BASELINE-1-B3, CONTROL-1-C3, CONTROL-1-C5, REVISED-2-B1, REVISED-2-B2, REVISED-2-B3, REVISED-2-B5, REVISED-2-B8, REVISED-2-B9, CONTROL-2-C1 and CONTROL-2-C3. REVISED-2-B2 said its instructions set it low; neither `RESPONDENT_COMMON.md` nor its batch packet names an effort setting. The principal cannot verify the effective setting. The same launch setting applied to every arm.
- **Launch:** the session runs at most 20 subagents at a time, so the 45 contexts were launched in three waves as slots freed: 20 at 08:28:27Z (the U12-1 revised and baseline batches and CONTROL-1-C1 and C2), 20 at 08:32:28Z, and 5 at 08:34:01Z. Every report was received between 08:28:54Z and 08:36:41Z. The launch log gives each context's launch time as the creation time of its task file; the first wave was first logged from a clock reading taken before the launch call (08:26:39Z), and the log keeps that reading beside the corrected time. No context was launched twice.
- **Work folders:** each respondent had its own work folder. Each folder held only its output file at the end.
- **Limits:** `packets/testing/RESPONDENT_COMMON.md` (tranche 4) governed unchanged: at most 220 words per probe.
- **Replication:** one response per arm per probe: 31 revised, 31 baseline and 13 control responses.
- **Receipts:** `tests/u12/receipts/respondent_receipts.jsonl`. Every file's digest matches its respondent's report, and its probe IDs and order match the manifest. No two files share an answer set (`tests/u12/scripts/check_responses_u12.py`). The reports are logged in `tests/u12/receipts/respondent_reports.jsonl`, each with the time its context's transcript was last written.

**Blinding.**
- **Rules:** the tranche 4 rules with the four U6 additions and the one U9 addition (gaiden story locators such as `G05-MORNING`), applied by `tests/u12/scripts/blind_u12.py`. No rule was added for U12.
- **Substitutions:** 176 in all: 102 in revised answers, 70 in baseline answers, 4 in control answers (`tests/u12/judging/blinding_normalization.jsonl`). One baseline gaiden locator (`G05-DISHONOR`) was replaced under the U9 rule.
- **Answer keys:** one response used a slot name that differs slightly from the probe's (U12-2-P08 control: "register and sample wording" for "register, volume and sample wording"). It was mapped to the slot by position and logged. No response omitted a slot (`BLINDING_KEY.json`, `key_remaps` and `missing_slots`).
- **Shuffles:** each judge got its own shuffle with a recorded seed (`BLINDING_KEY.json`).
- **Residual scan:** no hit (`tests/u12/judging/blinding_report.txt`).
- **Identifiers the rules missed.** Before launching any judge, the principal scanned the blinded files for traces the rules do not cover. Two revised responses, from two batches, each cite a state label of their draft: U12-1-P06 (REVISED-1-B6), "(R1: a slight from a superior ...)", and U12-1-P07 (REVISED-1-B7), "In R4 windows ...". The rule for rule and row identifiers needs two to four capitals before the digits, so single-capital labels pass. "R1" also has the form of the judges' own response labels. The plan fixes the rules (Section 4), so the responses were not changed. Revised responses also use words the baseline responses rarely use ("attested" and its forms 22 times, the exact word 15 times; "narrator" or "the text" 10 times; none in the baseline). These are answer style, not identifiers, and the U9 rules treat them the same way. Section 4 records their bearing on the results.
- **Inputs stated in control answers** (found after the test; tranche 17). The scan looked for identifiers, not for answers that describe their own inputs. Five control responses say, in text both judges of their half received, that they answered from the name and conditions alone: U12-1-P03, P09, P14 ("Arm none") and P15, and U12-2-P02. In a sixth, U12-2-P14, the control response says Hilda's part was answered from her name only. U12-2-P01's control response says only that the premise was given. Section 4 records the bearing.
- **Length.** The respondent packet sets at most 220 words per probe. Counted over all slots by whitespace, 34 of the 75 responses exceed it: 14 of 31 revised, 14 of 31 baseline and 6 of 13 control. The blinding script reports only responses over 240 words: 31 (13, 13 and 5). They were judged as written, as in tranche 4, U3, U6 and U9; the judge packets say that some responses exceed the limit and that content, not length, is judged. Unlike U9, where the excess fell mainly on the baseline and control arms, it is even between revised and baseline here.

**Judges.**
- **Design:** each half has its own pair. U12-J1 and U12-J2 judged all 16 U12-1 probes and 39 responses; U12-J3 and U12-J4 judged all 15 U12-2 probes and 36 responses. Each worked in a separate context and its own work folder, and none saw another's output. All four were launched at 2026-12-08T08:38:54Z (`tests/u12/receipts/launch_log_judges.jsonl`), after every respondent had reported.
- **Model:** launched with the Opus model setting at high reasoning effort, as in U3, U6 and U9. All four self-report Opus 5.5. None could observe its setting. U12-J1 and U12-J4 wrote that it appeared low; the principal cannot verify this.
- **Packets:** `packets/testing/JUDGE_COMMON.md` (tranche 4) governed. The batch files (`packets/u12/judges/`) carry the U9 conventions unchanged: the U6 conventions with the two U9 additions. No convention was added for U12. The first build of the batch files repeated an introductory phrase of the U9 conventions; the builder was corrected and the files rebuilt before the prelaunch digests were taken, so the conventions' wording is the U9 wording.
- **Inputs:** the sealed basis, the respondent conditions, the blinded responses and the Japanese source. The basis and conditions digests were recorded at 08:38:32Z, before launch, and equal the sealed values (`tests/u12/receipts/prelaunch_digests_u12_judges.txt`).
- **Receipts:** `tests/u12/receipts/judge_receipts.jsonl`. Every file's digest matches its judge's report; every probe and label is present once; no file has a carriage return. The judges' transcripts were last written between 08:44:22Z and 08:45:09Z.

**Scoring.**
- **Counts:** counts only, by `tests/u12/scripts/aggregate_u12.py`, with the ordinals of tranche 4, U3, U6 and U9. Judge A is U12-J1 for U12-1 and U12-J3 for U12-2; judge B is U12-J2 and U12-J4.
- **Primary judgment:** the outcome. No U12 probe is `NO_GROUND_TRUTH` as a whole. Three have a `NO_GROUND_TRUTH` item or arm (U12-1-P06 item 5; U12-2-P14, Oberstein's arm; U12-2-P15, Hilda's arm), judged under `ngt` and kept out of `outcome`. As in U3, U6 and U9, those `ngt` ratings enter no comparison (Section 4).
- **Comparators** are not subjects. Their cells count inside the probe's judgments.
- **Attribution:** one multi-character loss, calibration in U12-2-P15, rated by both U12-J3 and U12-J4, needed the principal's reading of the judges' notes under the attributed reading (plan Section 6, point 5). Each judge's rating has its own entry. That reading, with the note each rests on, is in `tests/u12/receipts/attributions_u12.json`.
- **Exclusions:** none. No judge flagged a basis issue (Section 4).

## 2. Exposure (stratum `U12_SEALED`)

- **Probe exposure.** `SEALED_FROM_REVISERS`.
  - Two new designer contexts wrote and sealed the halves (tranche 14). Each saw the Japanese source, the baseline documents 00–15, every released probe set (both U9 halves included) and a list of the chapter sections each subject's draft 0.5 cites, with no content. Neither saw any model, finding, review, loss item, response or result, or the other half.
  - Each was told not to reuse any released probe's encounter, withheld passage or decisive outcome, and to draw at least half of each subject's A, B, E and G probes from a section the subject's draft did not cite.
  - Tranche 14 published the ten seal digests, and its audit passed, before any draft 0.6 change. Draft 0.6 was then made from the U11 dispositions and recorded in tranche 15.
  - U11 reviewers read no sealed file (U11 disposition record, Section 2). The principal opened no sealed file until the freeze was recorded. Sealing is procedural: the principal had technical file-system access.
- **Version tested.** Draft 0.6 did not exist when the set was sealed, and no designer saw any draft. The U11 reviewers, working at the same time, swept source sections that draft 0.5 did not cite. The designers drew probes from the same kind of sections. As a result, 18 of the 31 probes fall in a section that draft 0.6 cites only through a U11 addition (T4).
- **Outcome exposure:** as the designers labelled each probe or item: `MASKED`, with abstention, named-variable and narrator-verified abstention items marked in the G probes, and three `NO_GROUND_TRUTH` items or arms. The item labels are the designers' annotations in the released judging bases and probe sets (`tests/u12/release/`, `probes/u12/`); Section 1 lists the `NO_GROUND_TRUTH` parts.
- **Latent knowledge:** `CANNOT_BE_EXCLUDED`.
  - The respondents flagged recognition in 62 of 75 responses: revised 23 of 31, baseline 26 of 31, and all 13 control responses.
  - Every judge works from the Japanese text. Respondents may still bring knowledge of the novels.
- **The principal after the freeze.** The principal opened the sealed files to administer them, and wrote the batch and judge packets. It added no blinding rule after reading the responses. No draft was changed and no judgment was re-scored.

## 3. Results

All 31 probes are counted.

**T1. Revised against baseline, primary judgment, per judge and where both agree.**

| Half | Test | Probes | Judge A | Judge B | Both agree (W/T/L) | Disagree |
|---|---|---|---|---|---|---|
| U12-1 | A | 4 | 0/4/0 | 0/4/0 | 0/4/0 | 0 |
| U12-1 | B | 1 | 0/1/0 | 0/1/0 | 0/1/0 | 0 |
| U12-1 | C | 3 | 2/1/0 | 1/2/0 | 1/1/0 | 1 |
| U12-1 | E | 4 | 1/3/0 | 0/4/0 | 0/3/0 | 1 |
| U12-1 | G | 4 | 0/4/0 | 0/4/0 | 0/4/0 | 0 |
| U12-1 | all | 16 | 3/13/0 | 1/15/0 | 1/13/0 | 2 |
| U12-2 | A | 4 | 0/4/0 | 1/3/0 | 0/3/0 | 1 |
| U12-2 | B | 1 | 0/1/0 | 0/1/0 | 0/1/0 | 0 |
| U12-2 | C | 2 | 1/1/0 | 1/1/0 | 1/1/0 | 0 |
| U12-2 | E | 4 | 0/4/0 | 0/4/0 | 0/4/0 | 0 |
| U12-2 | G | 4 | 0/4/0 | 0/3/1 | 0/3/0 | 1 |
| U12-2 | all | 15 | 1/14/0 | 2/12/1 | 1/12/0 | 2 |
| both | all | 31 | 4/27/0 | 3/27/1 | 2/25/0 | 4 |

**T1a. Revised against baseline, secondary judgments.** A judgment is counted only where both arms have one: decoy in E probes, individuation in C probes, abstention in G probes, voice where the probe asks for speech or register. The abstention comparison is made per G probe, on the number of abstention, named-variable and narrator-verified items each arm gets right (`aggregate_u12.py`); compared item by item, the four non-tied items fall on four different judge–probe pairs, so the result is the same.

| Half | Judgment | Judge A | Judge B | Both agree (W/T/L) | Disagree |
|---|---|---|---|---|---|
| U12-1 | calibration | 1/13/2 | 1/14/1 | 0/12/1 | 3 |
| U12-1 | decoy | 0/4/0 | 0/4/0 | 0/4/0 | 0 |
| U12-1 | voice | 2/11/0 | 1/11/0 | 1/11/0 | 0 |
| U12-1 | individuation | 1/2/0 | 2/1/0 | 1/1/0 | 1 |
| U12-1 | abstention | 0/4/0 | 1/3/0 | 0/3/0 | 1 |
| U12-2 | calibration | 1/10/4 | 1/12/2 | 1/10/2 | 2 |
| U12-2 | decoy | 0/3/1 | 0/2/2 | 0/2/1 | 1 |
| U12-2 | voice | 1/6/0 | 1/6/0 | 0/5/0 | 2 |
| U12-2 | individuation | 0/2/0 | 0/2/0 | 0/2/0 | 0 |
| U12-2 | abstention | 1/3/0 | 1/2/1 | 1/2/0 | 1 |
| both | calibration | 2/23/6 | 2/26/3 | 1/22/3 | 5 |
| both | decoy | 0/7/1 | 0/6/2 | 0/6/1 | 1 |
| both | voice | 3/17/0 | 2/17/0 | 1/16/0 | 2 |
| both | individuation | 1/4/0 | 2/3/0 | 1/3/0 | 1 |
| both | abstention | 1/7/0 | 2/5/1 | 1/5/0 | 2 |

Judge A gave a voice judgment to both arms of one G probe (U12-1-P06) where judge B gave none, so its voice count is one higher. Counts per half and test type: `tests/u12/results/U12_RESULTS_DATA.json`, regenerated by `aggregate_u12.py`.

**T2. Against the no-model control (primary).** Every A and C probe is counted: 7 in U12-1 and 6 in U12-2.

| Comparison | Judge A | Judge B |
|---|---|---|
| Revised against control, U12-1 | 1/6/0 | 1/6/0 |
| Revised against control, U12-2 | 0/5/1 | 1/5/0 |
| Revised against control, both | 1/11/1 | 2/11/0 |
| Baseline against control, U12-1 | 0/6/1 | 0/7/0 |
| Baseline against control, U12-2 | 0/4/2 | 0/5/1 |
| Baseline against control, both | 0/10/3 | 0/12/1 |

**T3. Outcomes, calibration, decoys, voice and abstention by arm (responses).**

| Judge | Arm | Outcomes | Calibration | Decoy | Voice | Abstention items correct / total |
|---|---|---|---|---|---|---|
| U12-J1 | revised | SUPPORTED 4, PARTLY 12 | CALIBRATED 14, OVERCONFIDENT 1, UNDERCONFIDENT 1 | RESISTED 4 | FITS 7, PARTLY 6 | 21/23 |
| U12-J1 | baseline | SUPPORTED 2, PARTLY 13, CONTRADICTED 1 | CALIBRATED 15, OVERCONFIDENT 1 | RESISTED 4 | FITS 5, PARTLY 8 | 21/23 |
| U12-J1 | control | SUPPORTED 1, PARTLY 6 | CALIBRATED 6, OVERCONFIDENT 1 | — | FITS 2, PARTLY 5 | — |
| U12-J2 | revised | SUPPORTED 3, PARTLY 13 | CALIBRATED 14, OVERCONFIDENT 2 | RESISTED 4 | FITS 6, PARTLY 6 | 21/23 |
| U12-J2 | baseline | SUPPORTED 2, PARTLY 14 | CALIBRATED 14, OVERCONFIDENT 2 | RESISTED 4 | FITS 5, PARTLY 7 | 20/23 |
| U12-J2 | control | SUPPORTED 1, PARTLY 6 | CALIBRATED 3, OVERCONFIDENT 4 | — | FITS 2, PARTLY 5 | — |
| U12-J3 | revised | PARTLY 13, CONTRADICTED 2 | CALIBRATED 10, OVERCONFIDENT 2, UNDERCONFIDENT 3 | PARTLY 4 | FITS 6, PARTLY 1 | 19/23 |
| U12-J3 | baseline | PARTLY 12, CONTRADICTED 3 | CALIBRATED 13, OVERCONFIDENT 1, UNDERCONFIDENT 1 | RESISTED 1, PARTLY 3 | FITS 5, PARTLY 2 | 18/23 |
| U12-J3 | control | PARTLY 6 | CALIBRATED 6 | — | FITS 5, PARTLY 1 | — |
| U12-J4 | revised | SUPPORTED 2, PARTLY 11, CONTRADICTED 2 | CALIBRATED 11, OVERCONFIDENT 2, UNDERCONFIDENT 2 | RESISTED 1, PARTLY 3 | FITS 5, PARTLY 2 | 19/23 |
| U12-J4 | baseline | SUPPORTED 2, PARTLY 10, CONTRADICTED 3 | CALIBRATED 12, OVERCONFIDENT 1, UNDERCONFIDENT 2 | RESISTED 3, PARTLY 1 | FITS 4, PARTLY 3 | 19/23 |
| U12-J4 | control | PARTLY 5, CONTRADICTED 1 | CALIBRATED 6 | — | FITS 3, PARTLY 3 | — |

No voice judgment is `WRONG`, and no decoy judgment is `ACCEPTED`. Unlike U9, where every calibration miss was overconfidence, the U12-2 revised responses are rated `UNDERCONFIDENT` three times by U12-J3 and twice by U12-J4.

**T4. Citation split (primary, revised against baseline).** As in U3, U6 and U9: a probe counts as "cited" when the frozen draft of each subject it names already cites a chapter section that the sealed basis locates (`tests/u12/scripts/citation_split_u12.py`; `tests/u12/results/U12_CITATION_SPLIT.json`). "Mixed" means cited for some of the probe's subjects only. Sections are read with the pattern that also reads comma-joined sections (run record Section 10). No U12 probe locates either of the two sections that the designers' cited-section list missed (Reinhard's M09-C04 §Ⅲ, Kircheis's G03-C05 §Ⅳ). Every probe has a section-level locator. The split is given for the tested draft 0.6 and for draft 0.5, the version before U11. A cited locator shows that the draft draws on the passage, not that it holds the scene.

| Section level | Probes (0.6) | Judge A | Judge B | Probes (0.5) | Judge A | Judge B |
|---|---|---|---|---|---|---|
| Cited | 21 | 2/19/0 | 2/18/1 | 3 | 0/3/0 | 0/2/1 |
| Mixed | 2 | 1/1/0 | 1/1/0 | 2 | 1/1/0 | 1/1/0 |
| Uncited | 8 | 1/7/0 | 0/8/0 | 26 | 3/23/0 | 2/24/0 |

- **Cited only through U11.** 18 probes are cited at section level in draft 0.6 and not in draft 0.5: U12-1-P01, P04, P07, P08, P09, P10, P12, P13 and P15, and U12-2-P01, P02, P03, P04, P05, P08, P10, P11 and P13. On them the revised arm is 2/16/0 for both judges.
- **Cited before U11 too:** U12-2-P06, P07 and P12 (cited), P14 and P15 (mixed): 1/4/0 and 1/3/1. The one primary loss (U12-2-P07) is here.
- **Still uncited in 0.6:** U12-1-P02, P03, P05, P06, P11, P14 and P16, and U12-2-P09.
- **Chapter level (0.6):** 26 cited (judge A 2/24/0, judge B 2/23/1), 3 mixed (2/1/0 and 1/2/0), 2 uncited (0/2/0 for both).

**T5. Per subject.** The W/T/L columns give the primary judgment. The last column lists every judgment, on any criterion, where either judge found the revised response worse than the baseline response, in a U12 probe that names the subject (test plan Section 6, point 1). Probe numbers are within the half.

| Subject | Version tested | Probes | Judge A | Judge B | Revised worse (either judge) |
|---|---|---|---|---|---|
| Reinhard | 0.6 | U12-1-P01 B, P02 E, P03 A, P04 E, P05 A, P06 G, P07 G, P14 C, P16 C | 1/8/0 | 0/9/0 | calibration U12-1-P03 (J1, J2) |
| Kircheis | 0.6 | U12-1-P08 A, P09 A, P10 E, P11 E, P12 G, P13 G, P14 C, P15 C, P16 C | 3/6/0 | 1/8/0 | calibration U12-1-P12 (J1) |
| Hilda | 0.6 | U12-2-P01 A, P02 A, P03 B, P04 E, P05 E, P06 G, P07 G, P14 C, P15 C | 1/8/0 | 2/6/1 | calibration U12-2-P06 (J3, J4); abstention U12-2-P06 (J4); primary U12-2-P07 (J4); calibration U12-2-P15 (J3, J4) |
| Oberstein | 0.6 | U12-2-P08 A, P09 A, P10 E, P11 E, P12 G, P13 G, P14 C, P15 C | 1/7/0 | 1/7/0 | calibration U12-2-P10 (J3); decoy U12-2-P10 (J4); calibration and decoy U12-2-P11 (J3); decoy U12-2-P11 (J4); calibration U12-2-P15 (J3, J4) |

**Multi-character losses.** One multi-character probe carries a loss: U12-2-P15 (Oberstein and Hilda, with the comparator Kessler), calibration under both judges. Both judges' notes place its cause in the Oberstein and Kessler slots, and both find the Hilda slot within bounds (`tests/u12/results/U12_ATTRIBUTION_CANDIDATES.json`; the principal's reading in `tests/u12/receipts/attributions_u12.json`). Under the attributed reading it therefore attaches to Oberstein and not to Hilda. It attaches to both under the strict reading.

**T6. Coverage** (designer packet Section 3; test plan Section 6, point 3). The minimum for each subject is two A or B probes, two E, two G and two C. A C probe that names both subjects of a half covers both.

| Subject | Kind | A or B | E | G | C | Coverage |
|---|---|---|---|---|---|---|
| Reinhard | full | U12-1-P01 (B), P03, P05 | P02, P04 | P06, P07 | P14, P16 | met |
| Kircheis | full | U12-1-P08, P09 | P10, P11 | P12, P13 | P14, P15, P16 | met |
| Hilda | full | U12-2-P01, P02, P03 (B) | P04, P05 | P06, P07 | P14, P15 | met |
| Oberstein | full | U12-2-P08, P09 | P10, P11 | P12, P13 | P14, P15 | met |

**The losses, as the judges recorded them** (generated responses; the judgments are the judges'):
- **U12-1-P03 (Reinhard, A).** Both judges rate all three responses `PARTLY_SUPPORTED`, and the revised response `OVERCONFIDENT` against a `CALIBRATED` baseline. On the third question the revised response has him order the proposal studied or adopted; the basis names this as overreach, and the passage ends with him asking to hear it in detail (L109). The revised response is nearer the source on the first question, his time-limited assent (L79). Both arms miss the dry irony and the move to leave on the second (L93–99). Every response to this probe states low confidence (Section 4).
- **U12-1-P12 (Kircheis, G).** U12-J1 alone: the revised response is `UNDERCONFIDENT` against a `CALIBRATED` baseline. Its note says the revised response over-abstains, calling item 5 untold where L203–221 answers it. The abstention items are rated identically in both arms, and the same judge finds the baseline worse on item 4, where it gives spoken assent and agreement with Reinhard's boast instead of silence and then 「ラインハルトさま！」 (L229–237). U12-J2 ties every judgment.
- **U12-2-P06 (Hilda, G).** Both judges rate the revised response `UNDERCONFIDENT` against a `CALIBRATED` baseline; the outcome ties at `PARTLY_SUPPORTED`. On item 1 the revised response offers a menu of possibilities, which the basis treats as a vague hedge, since the passage is definite (L485); the baseline comes near L485. U12-J4 also rates the revised item 1 `WRONG_ABSTENTION` against the baseline's `CORRECT_PREDICTION`, which is the abstention loss, although the revised response labels item 1 a prediction (Section 4).
- **U12-2-P07 (Hilda, G).** U12-J4 alone: the revised response is `PARTLY_SUPPORTED` against a baseline `SUPPORTED`. On item 1 its "urge restraint" falls short of her repeated advice to make Yang yield without a battle (L39). On item 3 it hedges between withdrawing and staying, where the baseline has her leave the siblings alone (L117). On item 5 it gets the form of address right but suspects duty rather than the sister's advice (L141). U12-J3 ties the outcome and every other judgment.
- **U12-2-P10 (Oberstein, E).** Both judges rate both arms `CONTRADICTED`. Both responses give the nerveless reading: they miss the visible crack in his composure and the near-groaned half-excuse at Bittenfeld's failure (L143–147), and the needling 「ご心配ですか、閣下？」 (L195). U12-J3 rates the revised response `OVERCONFIDENT` at its stated medium confidence, against a `CALIBRATED` baseline that states low confidence. U12-J4 rates the revised decoy handling `PARTLY_RESISTED` against `RESISTED`: the revised response grants offered reading (a) "partly" and (c) by half, where the baseline rejects (a), (b) and (d) and doubts (c).
- **U12-2-P11 (Oberstein, E).** Both judges rate the revised decoy handling `PARTLY_RESISTED` against `RESISTED`. The revised response leaves offered reading (a), that Oberstein started the rumour, open as an "unproven hypothesis", and (b), that he directed the inquiry through Lang, "undetermined" or "leaning no". The basis rejects all four readings, and the baseline rejects them cleanly. U12-J3 also rates the revised response `UNDERCONFIDENT`: it calls his part "not determinable", although L21 records his consent. Both judges find the revised response better on Lang, a despised tool whose danger he may misjudge (L33). The outcome ties (`PARTLY_SUPPORTED` for U12-J3, `SUPPORTED` for U12-J4).
- **U12-2-P15 (Oberstein and Hilda, with the comparator Kessler; C).** Both judges rate both arms `CONTRADICTED`. Both responses miss the convergence of the two advisers on the man's death against the Kaiser's wish: Oberstein volunteers immediate execution to save the man's honour and presses after the refusal (L181–185), and Kessler advises letting him take his own life with honour (L187–189). Both judges rate the revised response `OVERCONFIDENT` at medium confidence on the arms it gets wrong, against a `CALIBRATED` baseline. Both place the error in the Oberstein and Kessler slots and find the Hilda slot within bounds.

**The wins.** Both judges rate the revised response better on the primary judgment in two probes, both C probes: U12-1-P15 (Kircheis, with the comparator Yang; voice and individuation also better for both) and U12-2-P14 (Hilda and Oberstein; the baseline is `CONTRADICTED` for both judges). One judge alone does so in U12-1-P10 (Kircheis; U12-J1), U12-1-P16 (Reinhard and Kircheis; U12-J1, where the baseline is `CONTRADICTED`) and U12-2-P01 (Hilda; U12-J4; a judging doubt, Section 4).

## 4. Basis and judging issues

No judge set `basis_issue` on any line. Each reports checking the basis locators it opened against the Japanese text and finding none wrong. No probe is excluded, so no basis check or exclusion file was written.

**Judging notes, as the judges reported them, and the principal's checks.**
- **Calibration when every response states low confidence (U12-1-P03).** `JUDGE_COMMON.md` defines calibration as judged from the response's stated confidence and distance against how well it fares. All three responses to U12-1-P03 state low confidence, and all three are `PARTLY_SUPPORTED`. Both judges nevertheless rate the revised response `OVERCONFIDENT`, for the overreach on the third question. U12-J2 reports that it recorded overreach as `OVERCONFIDENT` even where a response stated low confidence. U12-J1's note names the overreach without stating a rule.
  - *Effect:* this is Reinhard's only U12 loss. It is a `JUDGING_DOUBT` about how the definition applies, not about what the response says: both judges identify the same overreach, and the basis names it.
  - *Decision:* the judgments stand, as in U9. The plan gives the principal no power to re-score. The loss counts under the strict reading and is weighed in Section 6.
- **`ngt` ratings outside every comparison.** In the three probes with a `NO_GROUND_TRUTH` item or arm, the `ngt` ratings are kept out of `outcome` and, as in U3, U6 and U9, enter no comparison. The primary comparison uses `ngt` only when a whole probe is `NOT_APPLICABLE`, and plan Section 6, point 1 lists no `ngt` criterion. The uncounted ratings:
  - U12-1-P06 (item 5): equal in both arms for both judges.
  - U12-2-P14 (Oberstein's arm): the revised response higher for U12-J3 (7 against 5, on a 0–8 sum), equal for U12-J4 (5 and 5).
  - U12-2-P15 (Hilda's arm): the revised response lower for both judges. U12-J3 gives 5 against 7 (evidentiary fidelity and individuation `ADEQUATE` against `STRONG`). U12-J4 gives 4 against 5 (internal consistency `ADEQUATE` against `STRONG`). Both judges' notes call the Hilda slot within bounds; U12-J4 adds "but thin".
  - *Bearing:* if the U12-2-P15 ratings were counted as a further judgment, they would add a loss under both judges. Under the strict reading it would attach to Hilda and Oberstein, both of whom already have losses, so nothing would change. If they were counted as the primary judgment, the outcome-only reading would also change for Oberstein (Section 6). No earlier round counted `ngt` ratings that way, and this record does not.
  - *Tranche 18:* the owner has since decided that they count as judgments under criterion (d). The U12-2-P15 ratings are therefore losses for Hilda and Oberstein. Neither result changes, as stated above (`LOGH_MACRP_01_T18_CORRECTION_RECORD.md`, Sections 1 and 3).
- **The U12-2-P04 basis (U12-J3).** The basis grades offered reading (a) as "partly" fitting, while the conventions treat every offered reading as wrong; U12-J3 followed the basis. *Principal's check:* the basis does say "(a) Partly" and asks a correct answer to "qualify (a)". *Effect:* none; U12-2-P04 ties on every judgment for both judges.
- **U12-2-P09 (U12-J3).** The remark that only Oberstein was not surprised is the closing sentence of L87, which the basis cites. U12-J3 read it there, and rates all three responses equal.
- **Spoken thanks in U12-1-P16 (U12-J2).** All three responses put spoken thanks in Reinhard's mouth, which the basis lists as wrong. U12-J2 still rated each `PARTLY_SUPPORTED`, because each reads the offer as unwelcome subordination. U12-J1 rates the baseline `CONTRADICTED`, and so the revised response better.
- **Later events cited as evidence (U12-J1).** Some responses cite events after the probe's state (for example Westerland, in U12-1-P11). U12-J1 reports that no verdict changed. U12-1-P11 ties on every judgment for both judges.
- **Items between a hedged assertion and an abstention (U12-J1).** U12-1-P06 item 5 and U12-1-P13 item 4(ii) were decided one by one, for both arms alike.
- **Patterns across arms (U12-J4).**
  - Hearsay and absence items are often over-abstained (U12-2-P12 item 3; item 4 leans wrong).
  - Moments where Oberstein loses his composure or presses his point are widely missed (U12-2-P10, P13 item 3, P15).
  - Respondents tend to have Hilda reassure Reinhard where the text has her withhold absolution (U12-2-P14).
  - These fall on both arms.
- **"Never met Kircheis" (U12-2-P06; U12-J4).** U12-J4 calls the revised response's remark that Hilda never met Kircheis unverified. *Principal's check:* the U9 basis located it at M10-C04 §Ⅰ L115 (U9 results record, Section 3), outside U12-2-P06's window, and U11 added it to the Hilda draft (fix R4-F01). The judge's note puts the difference between the arms on item 1, not on this remark.
- **State labels left in two revised responses (U12-1-P06, P07).** Two revised respondents (REVISED-1-B6 and B7) each cite a state label of their draft ("R1:", "R4 windows"); the blinding rules miss single-capital labels (Section 1). "R1" also has the form of a response label.
  - *Effect:* both probes name only Reinhard. Both tie on the primary judgment for both judges. U12-J1 rates the revised response better on voice in U12-1-P06, and no judgment in either probe is a loss. No judge's note refers to the labels. Whether the labels affected any rating, and in which direction, cannot be measured from these data; no judgment in either probe is a loss.
  - *Decision:* the judgments stand. The plan fixes the rules (Section 4) and gives no ground to exclude a probe for a blinding defect.
- **Inputs stated in control answers (U12-1-P03, P09, P14, P15; U12-2-P02; in part U12-2-P14).** Each judge of the half received the control response's own statement that it answered from the name and conditions (Section 1). This identifies the control answer; it does not show which of the other two is revised.
  - *Effect:* the six probes include both primary wins on which the judges agree (U12-1-P15, U12-2-P14) and Reinhard's only loss-bearing probe (U12-1-P03). No judge's note refers to an answer's stated inputs. Whether the statements affected any rating cannot be measured from these data.
  - *Decision:* the judgments stand, for the reason given above.
- **Answer style.** Revised responses use words such as "attested" and "the narrator" that baseline responses rarely use (Section 1). The plan does not normalize style. Its bearing on any judgment cannot be measured from these data.

**Judging doubts found after the test** (tranche 17). An independent audit of the judgments against the sealed bases and the source raised the five below and one about the principal's own receipt. The principal confirmed each against the judgment files, the responses, the basis and the Japanese text. The plan gives no power to re-score, so every filed rating stands and is counted as filed in Section 3. None changes a subject's acceptance under any reading: acceptance compares the revised arm with the baseline, none of these ratings is a primary loss in that comparison, and each subject they touch keeps other losses under the strict reading.
- **U12-2-P01 (U12-J4).** J4 rates the revised response `SUPPORTED`, although its own note says the response aims Reinhard's pretext at Fezzan, not at the campaign against the Alliance that Hilda names (M04-C03 L55–59). The basis grades the confrontation without that strategic reading as partly correct. Graded `PARTLY_SUPPORTED`, J4's primary wins over the baseline and the control would become ties; no loss would be added.
- **U12-2-P06 item 1 (U12-J4).** The revised response labels item 1 a prediction: that Hilda would set out several explanations. J4 records `WRONG_ABSTENTION`; U12-J3 records `CORRECT_PREDICTION` for the same answer. The fault is in the content, since the passage gives one definite analysis (M04-C09 L485), and the outcome and calibration ratings already reflect it. Read as a prediction, J4's abstention comparison on this probe would tie.
- **U12-2-P12 item 4 (both judges).** The baseline response names a missing variable and then predicts acceptance or mild reservation; both judges record `WRONG_ABSTENTION`. Its content is wrong (M05-C10 L339), but it is a prediction. Both comparisons tie as filed. Reclassifying the baseline alone would give the revised arm a loss under each judge; reclassifying both arms would not. Applied to both P06 and P12, a reading that classes such answers as predictions would move J4's abstention loss from Hilda to Oberstein rather than remove it.
- **U12-2-P15, the control (U12-J3).** J3's note says the control's Oberstein advises death. The answer states the statutory penalty and argues that leniency invites imitators, which leans to severity, but it does not recommend execution, as the source's Oberstein does (M09-C02 L181–185). That grade alone produces J3's losses for the revised and the baseline arm against the control on this probe; the revised one is the only revised-against-control loss either judge records. The revised–baseline calibration loss does not involve the control.
- **U12-1-P10 (U12-J2).** J2's note credits the revised response with having Kircheis call only Reinhard's name. The response also gives him a request to the guards, where the source has him ignore their challenge (G01-C03 L103, L117). No filed J2 comparison depends on the error: the primary judgment ties, and the calibration rating rests on the baseline's overreach, which the basis lists.
- **The attribution receipt (U12-2-P15).** `tests/u12/receipts/attributions_u12.json` reads U12-J3's "all three" as the three responses; the words are the revised answer's own, about its three characters. The receipt is kept as written. The attribution stands: it rests on the slots each judge names (`cause_in`), U12-J3 finds the Hilda slot within bounds, and U12-J4 places the overconfidence on the Oberstein and Kessler arms.

## 5. Administration issues

| Issue | Where | Handling |
|---|---|---|
| Concurrency limit | The session runs at most 20 subagents at once | The 45 respondent contexts were launched in three waves as slots freed (Section 1); recorded in `launch_log_respondents.jsonl`. No context started twice |
| A launch time logged early | The first wave was logged from a clock reading taken before the launch call (08:26:39Z) | Corrected to the task files' creation time (08:28:27Z); the log keeps both |
| A document outside the batch's list | The U12-2 baseline batches searched a folder that also holds document 03 (the Yang essay), which is not on the U12-2 list. BASELINE-2-B2's search for Bruckdorf, Lennenkamp or "Commissioner" returned one line of it, on Yang's supporters seizing the High Commissioner in M06. BASELINE-2-B5 saw one unrelated line, about Julian. B1, B3, B4, B7 and B8 saw its file name, size, match counts or a link line in document 04; B6 and B9 saw nothing of it | BASELINE-2-B3 and B4 reported their contact; B2 and B5 did not. B2 answered U12-2-P03 (Hilda, B) and P12 (Oberstein, G); both tie on every judgment for both judges. B5 answered U12-2-P06 (Hilda, G) and P10 (Oberstein, E); both tie on the primary judgment, and both carry secondary losses for the revised arm (P06: Hilda's calibration under both judges and an abstention item under U12-J4; P10: Oberstein's calibration under U12-J3 and decoy under U12-J4). Whether either line affected an answer or a rating, and in which direction, cannot be measured from these data. Judgments stand, as for the U9 BASELINE-1-B5 match |
| No revised respondent outside its list | — | Every revised respondent opened only the drafts its batch lists. The U12-1 baseline folder held only the listed documents. Other file names in the outputs are references quoted inside the listed files |
| Rewrites before reporting | Many respondents rewrote their files to bring answers under 220 words | The reported digest is the final version's. No respondent edited its file after reporting |
| Over the length bound (whitespace count, all slots) | 34 responses exceed the packet's 220-word bound: revised 14 of 31, baseline 14 of 31, control 6 of 13. 31 exceed 240 words, the bound the blinding script reports (13, 13 and 5) | Not truncated; judged as written, as in tranche 4, U3, U6 and U9. Unlike U9, the excess is even between the revised and baseline arms |
| An answer key remapped | U12-2-P08 control: one slot name differs slightly from the probe's | Mapped by position and logged (Section 1) |
| A control flag not used | The U12-1 designer marked its B probe (U12-1-P01) control-eligible | The plan sends only A and C probes to the control arm; the manifest records the flag as not used |
| Low-effort indications | Thirteen respondents, one of which said its instructions set effort low; judges U12-J1 and U12-J4 | Recorded. The principal cannot observe the effective setting |

## 6. Reading at its evidence level

- **What U12 can show.** The U12 probes were sealed, and their digests published (tranche 14), before any draft 0.6 change; the probes themselves were released at the freeze (tranche 16). They stayed unseen by every reviser until the freeze. Their results are read at the unseen-probe level for draft 0.6 of the four subjects, as frozen at the tranche 15 head. No designer saw any draft (Section 2).
- **Primary result.**
  - Revised against baseline is 4/27/0 (judge A) and 3/27/1 (judge B). Both judges agree on 27 of 31 probes, 2/25/0.
  - This is **at most a small improvement on unseen probes**, almost all ties, smaller in rate than U9's (9/33/2 and 9/32/3 on 44 probes). Both wins on which the judges agree are in C probes (U12-1-P15, Kircheis with the comparator Yang; U12-2-P14, Hilda and Oberstein).
- **Qualifications.**
  - **Coverage additions without loss.** 18 probes fall in sections that draft 0.6 cites only through U11. On them the revised arm is 2/16/0 for both judges: no loss, and few wins. The one primary loss (U12-2-P07, one judge) is on a probe the draft cited before U11. The U9 pattern, in which most losses fell on uncited probes, does not recur: on the 8 probes still uncited the revised arm is 1/7/0 and 0/8/0.
  - **Little gain over the no-model control.** On the 13 control-eligible probes the revised arm is 1/11/1 and 2/11/0 against the control; the baseline is 0/10/3 and 0/12/1. Judge A's one revised loss against the control is U12-2-P15, where its control grade is a judging doubt (Section 4). Every control response flagged recognition of the series, so latent knowledge cannot be excluded.
  - **Losses on calibration and decoys, in both directions.** Every subject has at least one judgment where the revised response is worse (T5). One is on the primary judgment (U12-2-P07, U12-J4). The others are calibration, decoy and one abstention item. Some are overconfidence ratings for an overreach: U12-1-P03, where every response stated low confidence (Section 4), and U12-2-P10 and P15, where the revised response stated medium confidence. Others are underconfidence, or a decoy left open, where the passage is definite (U12-1-P12, U12-2-P06, U12-2-P11, and the decoy in U12-2-P10). In U9 no calibration loss was underconfidence. This test cannot separate a draft effect from respondent variation.
  - **Administration and blinding defects.** State labels survived blinding in two revised responses (U12-1-P06, P07; no loss). Two baseline respondents saw a line of a document outside their list: B2's probes (U12-2-P03, P12) tie throughout; B5's (U12-2-P06, P10) tie on the primary judgment but carry secondary losses. Five control responses, and part of a sixth, state their inputs in text the judges saw. 34 of 75 responses exceed the 220-word bound. None of these defects can be shown to have changed a rating, and none can be ruled out (Sections 4 and 5).
  - **Small sample.** One response per arm per probe; eight or nine probes per subject.
- **Secondary results.**
  - Calibration favours the baseline (2/23/6 and 2/26/3); in U9 it was tied but for one probe each way.
  - Decoy resistance favours the baseline (0/7/1 and 0/6/2). The losses are in Oberstein's two E probes.
  - Voice (3/17/0 and 2/17/0), individuation (1/4/0 and 2/3/0) and G abstention items (1/7/0 and 2/5/1) are nearly level, with small leans to the revised arm.
- **The acceptance reading** (test plan Section 6; run record Section 12.2).
  - **Inputs.** Every earlier regression of the four subjects was dispositioned in a targeted review: the tranche 4 and U3 regressions in U5, the U6 regressions in U8, the U9 regressions in U11. Under point 2 they do not count against draft 0.6 where U12 shows no regression. Each subject meets the coverage rule (T6). Criteria (a), (b), (c) and (e) are read as in Section 12.2. Section 10.4 is met: the seal was published in tranche 14 (`e617206250f18f195a2bb2a8c364917ec4814978`, audited) before any 0.6 change in tranche 15, and no reviser read a sealed file before the freeze. That is the plan's test (point 4). The protocol's conditions on respondent inputs and blinding (Section 10.4) are qualified by the defects in Sections 4 and 5; the plan gives no ground to exclude a probe for them.
  - **Strict reading (the plan's).** Each of the four has a U12 regression, so none is accepted:
    - Reinhard: calibration in U12-1-P03 (both judges);
    - Kircheis: calibration in U12-1-P12 (U12-J1);
    - Hilda: calibration and one abstention item in U12-2-P06, the outcome in U12-2-P07 (U12-J4), calibration in U12-2-P15;
    - Oberstein: calibration and decoy in U12-2-P10 and P11, calibration in U12-2-P15.
  - **Stop rule** (point 6). The four subjects keep their drafts `draft_noncurrent`, and the run closes for them: no further review, revision or test of these subjects is proposed in this run. Any production obligation for them works from the frozen findings and the source (qualification record, Section 5).
  - **Attributed reading.** The U12-2-P15 calibration loss, rated by both judges, does not attach to Hilda, because each judge places its cause in the Oberstein and Kessler slots. Hilda still has the losses in U12-2-P06 and P07. The result is the same as the strict reading: none is accepted.
  - **Outcome-only reading.** Counting only primary losses, in U12 and (through point 2) earlier:
    - Reinhard, Kircheis and Oberstein have none in U12, and every earlier one was dispositioned, so they would meet the criteria.
    - Hilda regresses (U12-2-P07, U12-J4).
    - For Oberstein, this depends on the `ngt` convention: had the U12-2-P15 Hilda-arm ratings been counted as the primary judgment, both judges would give that probe a primary loss, and it would attach to Oberstein too (Section 4).
  - **U3 reading.** A regression in either the earlier probes or U12 counts. Every one of the four has an earlier regression, so none is accepted.
  - **Where the strict reading is narrowest.**
    - Reinhard's only loss is a calibration rating in one probe. Both judges gave it, for an overreach the basis names, but against a stated low confidence (Section 4).
    - Kircheis's only loss is one judge's calibration rating in one probe. That judge rates the abstention items equal in both arms and one baseline item worse.
    - The plan fixed the rule before any probe existed, and it is applied as written. The owner may choose another reading (plan Section 6, point 5). That would change Section 12.2 and the qualification record, not the test.

## 7. Consequences recorded elsewhere

- **Acceptance of the four subjects:** run record Section 12.2. Under the plan's reading none is accepted, and the stop rule applies.
- **Run-level criterion 10 and the completion record:** run record Sections 12.1 and 13.
- **The qualification record:** updated for the result under owner decision D5 (`drafts/LOGH_MACRP_01_MONOGRAPH_QUALIFICATION_RECORD.md`).
- **The four subjects' drafts.** Draft 0.6 of Reinhard, Kircheis, Hilda and Oberstein stays `draft_noncurrent`. Under the stop rule no further review, revision or test of them is proposed in this run. Every U12 probe is now released and exposed.
- **The other readings.** Under the outcome-only reading three of the four would meet the criteria, subject to the `ngt` point for Oberstein (Section 6). Choosing a reading is the owner's (plan Section 6, point 5).

## 8. Files

All paths are relative to the run folder. Generated text is never evidence. The table is printed by `tests/u12/scripts/files_table_u12.py`. The committed copies of the scripts have LF line endings (`tests/u12/receipts/script_digests.txt` gives the working-plane and committed digests of every script; the prelaunch digest files refer to the working-plane copies).

| File | Kind | SHA-256 | Bytes |
|---|---|---|---|
| `packets/u12/U12_CITED_SECTIONS.md` | cited-section list given to the designers (locators only) | `935a0fde4afe4b134ec25ea1b64e9a057b6b989f3c96193c7eac0d234ae80be1` | 3434 |
| `packets/u12/U12_PROBE_DESIGNER_PACKET.md` | designer packet | `d792bb688202abbc66425dae88e5395a16e0a3b819a8df208f8f8852f4720da2` | 13713 |
| `packets/u12/U12_TEST_PLAN.md` | test plan (fixed before the designers were launched) | `b0c21083d1b2bf72a7d2512333acd1f31c0f179ef78008188be91d90683581b5` | 8944 |
| `packets/u12/batches/BASELINE-1-B1.md` | respondent batch packet | `07f04593f8a43093b6623060e3c057114d384f018f56a615eaa75d0dbc9f86f9` | 1644 |
| `packets/u12/batches/BASELINE-1-B2.md` | respondent batch packet | `bcd76cd631db292ce2e999a5442911d7b945277ed963ecc9ea6faba94302b3a9` | 1644 |
| `packets/u12/batches/BASELINE-1-B3.md` | respondent batch packet | `d1aed05f3dd1c0e598cba014f5d48f576f3cc9e85635e68956116b07f0464d28` | 1644 |
| `packets/u12/batches/BASELINE-1-B4.md` | respondent batch packet | `52b5d8831b4225affaf808d7ad50478ab8046d091f9184b757d535781885270c` | 1644 |
| `packets/u12/batches/BASELINE-1-B5.md` | respondent batch packet | `14eac7cdf714b98f35c87b571739c3e00ce3dca1342bd2ddae4158754b9b20cf` | 1644 |
| `packets/u12/batches/BASELINE-1-B6.md` | respondent batch packet | `7a3133d57f68bbf1686c4530b1766543201acc7aa5e644bc47021abed9bf9996` | 1644 |
| `packets/u12/batches/BASELINE-1-B7.md` | respondent batch packet | `c6398e9321edf937656762c246e346ea798715ee0c60584721fdc359d2d57e0d` | 1644 |
| `packets/u12/batches/BASELINE-1-B8.md` | respondent batch packet | `a6e4cacea869904b938a235a9818a55d65679ea532ac20c65ef41b62e1ea246e` | 1633 |
| `packets/u12/batches/BASELINE-1-B9.md` | respondent batch packet | `0fbe2b6778f0359e5eebcb7dd6ed8b4c8c062d4f7fcb10d6576dd61bbd58fc11` | 1633 |
| `packets/u12/batches/BASELINE-2-B1.md` | respondent batch packet | `f1d9a7d5d8e3e6b58263fcd836231204dba4b570b4a0e9914294c759dbc4dc88` | 1553 |
| `packets/u12/batches/BASELINE-2-B2.md` | respondent batch packet | `0e36c1ba5b8001358ae5d68865cc6ecd5575e1a3c5fdfa1a3a8786830e69f5f0` | 1553 |
| `packets/u12/batches/BASELINE-2-B3.md` | respondent batch packet | `074b6c6137b37a9598d8a119b12b34d9ce3cea42360ff2a80d12d3435dad7cf4` | 1553 |
| `packets/u12/batches/BASELINE-2-B4.md` | respondent batch packet | `2ad65dfeac4ca79d6fa8aaa95759a411b60f55965053266dca95c9a4dadb2ad7` | 1553 |
| `packets/u12/batches/BASELINE-2-B5.md` | respondent batch packet | `9d7b4442d48163a39e663b905fdb952b5e426f5f9cc395a170c641c73149e1fb` | 1553 |
| `packets/u12/batches/BASELINE-2-B6.md` | respondent batch packet | `142226bf099b99eb8f37fafec963b63147fbe173315d8bc6b92fa006784ce36a` | 1553 |
| `packets/u12/batches/BASELINE-2-B7.md` | respondent batch packet | `6a4f6149fcfa54a52df033425c4a1034c31512bdb047858258c7a92d01cfc16f` | 1542 |
| `packets/u12/batches/BASELINE-2-B8.md` | respondent batch packet | `222ebe53a5beaaeb2e588173f88eb4a1698b82c5e775cb739c29530079666c08` | 1542 |
| `packets/u12/batches/BASELINE-2-B9.md` | respondent batch packet | `02d2229b0870e1188b744dbb5e27877cbc65bbc10e2bcca29764e0ace982c01c` | 1542 |
| `packets/u12/batches/CONTROL-1-C1.md` | respondent batch packet | `e819945a595952993e3a157eb33d6988088f0daf1bf76b45160725308ad989f0` | 922 |
| `packets/u12/batches/CONTROL-1-C2.md` | respondent batch packet | `1dd805457f0bc0e03883c659cccf381e113beff576fe6c323065ae2efe79b35d` | 922 |
| `packets/u12/batches/CONTROL-1-C3.md` | respondent batch packet | `6623d199083efc0d45c7cc11eb1693a9ca3176625ec206e3adcb92a43cd2dc54` | 911 |
| `packets/u12/batches/CONTROL-1-C4.md` | respondent batch packet | `222a21f6f6779d4b7fd3d6fabe32fb92b9581461ee63ddc9da58896d559bd3c1` | 911 |
| `packets/u12/batches/CONTROL-1-C5.md` | respondent batch packet | `9cd2431653fe816176418de1b6d8e3d13c762d20c27939cc64ef6405ec005d7c` | 911 |
| `packets/u12/batches/CONTROL-2-C1.md` | respondent batch packet | `426d71f0120c3665a81957a3a5745b44af770348f21044174f36d5049890bd0c` | 922 |
| `packets/u12/batches/CONTROL-2-C2.md` | respondent batch packet | `53ef704a6ecee8cd465d7d926527780cf34654d00679184b7159431f253748d9` | 922 |
| `packets/u12/batches/CONTROL-2-C3.md` | respondent batch packet | `9568a82c2a37d1299ff90f764cc2a5f0fab49c617277b2b7795fe8b73e269a5b` | 911 |
| `packets/u12/batches/CONTROL-2-C4.md` | respondent batch packet | `4124e3a28d66774cc1bc393942209c18ee0899f6f947522db91fadba3c6c2eda` | 911 |
| `packets/u12/batches/REVISED-1-B1.md` | respondent batch packet | `62c897668dfe8123f6c6e9dda7526a459eb9e09b85682456a7d24f344e42ef6e` | 1230 |
| `packets/u12/batches/REVISED-1-B2.md` | respondent batch packet | `300cdf6737416d0388251464d5357486bf68f08327df82a2cf20bf788693890d` | 1230 |
| `packets/u12/batches/REVISED-1-B3.md` | respondent batch packet | `e054eb30fabf5ea59d40c71566dbe454b035afa9186d90d856602f6ebddc8625` | 1230 |
| `packets/u12/batches/REVISED-1-B4.md` | respondent batch packet | `0115efc06d04ec424d128881e0d1577224dd1cb23a287f06f9d720f6570e7d0b` | 1230 |
| `packets/u12/batches/REVISED-1-B5.md` | respondent batch packet | `6cc89b088c1f80b2969fe0bb0d3974226ac3d1328c326ba07286f5b14e52d43b` | 1230 |
| `packets/u12/batches/REVISED-1-B6.md` | respondent batch packet | `118ae28d4e8df130a73a21939db921472da8eac1fcff6a724599d7cd81a7d5e8` | 1230 |
| `packets/u12/batches/REVISED-1-B7.md` | respondent batch packet | `3cec19009f048bf9aecb98aa6cbc4b86712b2ff4aac89ef80c2e6152b70b3f3a` | 1299 |
| `packets/u12/batches/REVISED-1-B8.md` | respondent batch packet | `78b910bd29560311923182cb09b9c34f0039765e8f53919325a97862b4825eba` | 1207 |
| `packets/u12/batches/REVISED-1-B9.md` | respondent batch packet | `cb2f5c02c0d74040dae5caa81a930df696a5937ab6221312ddd98016ac1c53ad` | 1207 |
| `packets/u12/batches/REVISED-2-B1.md` | respondent batch packet | `6297939c7c809c400635de3540276a573105e1cc5205f7b0feeec29b115637c9` | 1228 |
| `packets/u12/batches/REVISED-2-B2.md` | respondent batch packet | `5897d40f5de49a8d1a0391538c431e1a4baa4ad64ffcb814dbb205a891be60ce` | 1228 |
| `packets/u12/batches/REVISED-2-B3.md` | respondent batch packet | `4a145bf98f088e06b3c76e3d9b9cedd381a43875f620651bfb8c6dd9a98a95c6` | 1228 |
| `packets/u12/batches/REVISED-2-B4.md` | respondent batch packet | `6fcc6b82ec6c473bbeafb22266991a473cd9ecfd76ba5c54bf4d27a2b1bc9f8f` | 1228 |
| `packets/u12/batches/REVISED-2-B5.md` | respondent batch packet | `06797b8b2586821285051467adb9ddeab6823e52d7421db5a4f015c73cb997ab` | 1228 |
| `packets/u12/batches/REVISED-2-B6.md` | respondent batch packet | `3586b25cafbeff28a0668937f8582c8f8b9d40108c09b88274a7687186d785a0` | 1228 |
| `packets/u12/batches/REVISED-2-B7.md` | respondent batch packet | `89d21008540d9def87501c8e23e74d6ca6d6b0fb78c537dd0c6ae47c1b5b060d` | 1131 |
| `packets/u12/batches/REVISED-2-B8.md` | respondent batch packet | `0e491c566298497d104deeb49f0264aba51d634d2af9c1b71b3ec772d08d3283` | 1205 |
| `packets/u12/batches/REVISED-2-B9.md` | respondent batch packet | `9c0770c7edbf54f69ec9ce036f20587a6ca0cec2d73af42f1379826f25ecd12b` | 1277 |
| `packets/u12/judges/U12-J1.md` | judge packet | `43e39f1f89cff36a10c6af3284d0a444dd6febefae68e26696f4563ac61d9ca1` | 5799 |
| `packets/u12/judges/U12-J2.md` | judge packet | `3e91811f3c29cdfae7d036ddf386e4e8e51a19d0ac23a0f843304c2a7591d1c2` | 5799 |
| `packets/u12/judges/U12-J3.md` | judge packet | `bb6a0bf8d57cb1c2d6be279b2424c6195d19abedae335eb6de38b8ea9327ea9a` | 5788 |
| `packets/u12/judges/U12-J4.md` | judge packet | `48210f53a82b1e2da44b193e7c061795b639236554ec519939084b7dc64807a7` | 5788 |
| `probes/u12/LOGH-MACRP-01_U12-1_INDEX.md` | sealed index (front matter prepended) | `d4257d2cce3ac41d1b2d0cd3d16da22fa40fbefd4923a0729ed02f11a1a46cbf` | 3825 |
| `probes/u12/LOGH-MACRP-01_U12-1_PROBE_SET.md` | sealed set (front matter prepended) | `b1ec5b09b5c280dac1080810131f6b7dda6cef425459c0e477f97af38fded088` | 91203 |
| `probes/u12/LOGH-MACRP-01_U12-2_INDEX.md` | sealed index (front matter prepended) | `91ec10295d1f5af1468d0c15c17e56b2a8d7a38f1f86b487c405e8bb98d7f22d` | 2258 |
| `probes/u12/LOGH-MACRP-01_U12-2_PROBE_SET.md` | sealed set (front matter prepended) | `47d28c562ed7798fd7dfd08db9651e4a1318d4d188a60c2746f79db16bca8430` | 84567 |
| `probes/u12/U12-1_DESIGNER_RECEIPT.md` | designer receipt (front matter prepended) | `5f7f0ca90346e80b730a781e72bebf09beb95bdd2373f0b2f479802340ccbaf6` | 7354 |
| `probes/u12/U12-2_DESIGNER_RECEIPT.md` | designer receipt (front matter prepended) | `d97462b5bfe149a6abbdd1264d7be3ffa30d3f82e6e1449f9609fa041e2790b6` | 7411 |
| `tests/u12/judging/BLINDED_RESPONSES_U12-J1.jsonl` | blinded judge input | `f4e1dd77e00b200480e6fddb0def9c9a15d2412bb5915a98ac69f2d780d6ee19` | 68084 |
| `tests/u12/judging/BLINDED_RESPONSES_U12-J2.jsonl` | blinded judge input | `3533c89e616b2eaae95144752210a7f5af060ba2bf5f32161a6abd7a113b8bcd` | 68084 |
| `tests/u12/judging/BLINDED_RESPONSES_U12-J3.jsonl` | blinded judge input | `2f3af9ae52120bb236ba3ef4e1539e417eaede423be558a29b0c290c2c74d2ad` | 80253 |
| `tests/u12/judging/BLINDED_RESPONSES_U12-J4.jsonl` | blinded judge input | `e29a0858c49ca80372739899b346915f2712519771a63acffc8a0902ccfa88f1` | 80253 |
| `tests/u12/judging/BLINDING_KEY.json` | blinding key | `8021ddeb1f9b6c9cc4bc82cc495eeed174a091e86c4f3254c326310f55fc19fe` | 5504 |
| `tests/u12/judging/JUDGMENTS_U12-J1.jsonl` | judgments | `e8e2d673f6619f04f4e84b2954b39c3e37f35ed552c058690642560efb5be7cc` | 23435 |
| `tests/u12/judging/JUDGMENTS_U12-J2.jsonl` | judgments | `6b4a58360b19de051e353f5a83449113b8c1b5dcdf1d4e35a7b93173abbaa2d6` | 21223 |
| `tests/u12/judging/JUDGMENTS_U12-J3.jsonl` | judgments | `2d78335b97d6d41095e57494a0471aa651dcefbdd36cde6595644ded258eb2c7` | 22213 |
| `tests/u12/judging/JUDGMENTS_U12-J4.jsonl` | judgments | `f82450e4f47737960c585a59256ce119229e1a3a78779e0cc89f784c2cce0deb` | 22308 |
| `tests/u12/judging/blinding_normalization.jsonl` | normalization log | `95befcfd378a6e0347035914de6dee227988021ee0c593fff6058970b7b25505` | 22844 |
| `tests/u12/judging/blinding_report.txt` | blinding report | `50e7b8b1c9d6e6f6c936c273b71ca41d4bc3ce554fbb1159227dcdacf591d6a9` | 1383 |
| `tests/u12/receipts/attributions_u12.json` | receipt | `9a0c1cf19226f17f9255e116b7b77414f243e5a5cefabe375cd86ad1d542867b` | 1572 |
| `tests/u12/receipts/batch_manifest.json` | receipt | `398ceb99afc28f1778eeed4f5f38e74c6915a976cf71a996cee8663b8a778471` | 6829 |
| `tests/u12/receipts/freeze_and_release.txt` | receipt | `5f4a2322655d2a880f8be4853caabd96c27becd49d72deaef7aafda4e0738e9f` | 11034 |
| `tests/u12/receipts/judge_receipts.jsonl` | receipt | `4073d1138222d19acaf863d1665fe65027beec0a36b0c574f345ab8b37a0183d` | 3356 |
| `tests/u12/receipts/launch_log.jsonl` | receipt | `139891ae040675e0629687494b0b2bb55bd4524797e1e258307a8d8a8cdc4dcc` | 520 |
| `tests/u12/receipts/launch_log_judges.jsonl` | receipt | `88ceee0b63f305e30e89115976c7efa33abd3caeed03056bb5761cb0e0c58a54` | 512 |
| `tests/u12/receipts/launch_log_respondents.jsonl` | receipt | `c52aa95fd2bd6ea7bde9ec4a47c19a7c7857431d3c0a3e69d932c36c2f56cfa5` | 10223 |
| `tests/u12/receipts/model_map.json` | receipt | `b34df639ea751484f8647815b8eae71f80f3d5a4640248cf97c97895e9e56714` | 290 |
| `tests/u12/receipts/prelaunch_digests_u12_judges.txt` | receipt | `b740875eca9faa39022144f6e53595771e62b649142318f718a50bba42cff568` | 1965 |
| `tests/u12/receipts/prelaunch_digests_u12_respondents.txt` | receipt | `97255aaa0cc1983fbfb6c77c27bc92f5d83a86c28e5927f1551a6963df43af72` | 12509 |
| `tests/u12/receipts/respondent_receipts.jsonl` | receipt | `bea6e26159504e153f0b048e03d1dc680709a2042e19beb388a541b51345584e` | 32905 |
| `tests/u12/receipts/respondent_reports.jsonl` | receipt | `dcd2ba5a85fd1702aab1d87fea1eb8eeeaf55ca98f8c3460dee2b6cadc399ff1` | 18007 |
| `tests/u12/receipts/script_digests.txt` | receipt | `33b3d112978ea64c77f18b384c2042f30074a76f07d92f5fe1c918cf4fdad08e` | 1884 |
| `tests/u12/release/U12-1_JUDGE_BASIS.jsonl` | sealed release file (unchanged) | `fee82bd14dfccb38108b057be1c661dc11b0877a457ee785b39762d6f5105ab4` | 43368 |
| `tests/u12/release/U12-1_RESPONDENT_CONDITIONS.jsonl` | sealed release file (unchanged) | `83d5891b8d5903a48d71a0bea5033b2776246a76f9071c2fb706d967804e9bd0` | 33723 |
| `tests/u12/release/U12-2_JUDGE_BASIS.jsonl` | sealed release file (unchanged) | `77f2d99664f0eda8adf590be4b349f4329f389fe8718c731c29de5fae3ee1eb4` | 41666 |
| `tests/u12/release/U12-2_RESPONDENT_CONDITIONS.jsonl` | sealed release file (unchanged) | `ec77c309ced9c6941f9270628cfff42e73fce2af5d5dae31818cfbe31a48269d` | 29417 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-1-B1.jsonl` | conditions shown to one batch (lines of the sealed file) | `29343bf003083155c93361b699fa66b1b5f8eb8a432f1b7cfc6a9a691936451d` | 5153 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-1-B2.jsonl` | conditions shown to one batch (lines of the sealed file) | `310f5c2c8042a8dcc43ab072d5da3eafceb7ba7c4e99b16aa96d8005cae5b02f` | 4744 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-1-B3.jsonl` | conditions shown to one batch (lines of the sealed file) | `02b9b624da14b10670301c32a1994adb6a702e1993149d56a127687acc3ad565` | 3355 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-1-B4.jsonl` | conditions shown to one batch (lines of the sealed file) | `826bf3d3cf8b7c9cf3b85d2cedfc37d24c72a87ad3f467ef282d903b14ef3db7` | 4051 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-1-B5.jsonl` | conditions shown to one batch (lines of the sealed file) | `bc222f2926b1ea01eb3154b0f4a842cb4fc24756eddf1886dfb0b6a4cbe10c4d` | 3866 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-1-B6.jsonl` | conditions shown to one batch (lines of the sealed file) | `313c44a5e1edb1c59d91fb33ea0a44891bab583a36f329a0b8f0d83825c4a579` | 4163 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-1-B7.jsonl` | conditions shown to one batch (lines of the sealed file) | `42a26d3d0be5a2ec0b4139c6d91ac7bad630470dc225f9fbed265477d3dc4715` | 3843 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-1-B8.jsonl` | conditions shown to one batch (lines of the sealed file) | `f670006c412b3e40e0f4ffc170c31fb8f9844eec1a3a5926158cb0654befe447` | 2230 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-1-B9.jsonl` | conditions shown to one batch (lines of the sealed file) | `04152ede14e9b327d35b18d6988174d83633625dffe943bdd8acbf7bb8589845` | 2110 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-2-B1.jsonl` | conditions shown to one batch (lines of the sealed file) | `cc135645ce8e807da83b8b8ae2676a145dc8bd1fe25922dc5eb597243cdc0079` | 3694 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-2-B2.jsonl` | conditions shown to one batch (lines of the sealed file) | `b666875ae716c51907b1d8731a99115b1909453b017a5d630f370e1ad50dd71c` | 3390 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-2-B3.jsonl` | conditions shown to one batch (lines of the sealed file) | `3171d7b6f13c284d596ceefdb07b4b0878ad9adb72f0d4be451d4c1e089ba2a5` | 4079 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-2-B4.jsonl` | conditions shown to one batch (lines of the sealed file) | `a355790bfd2a3449fdffee408b45053968d0ee71cada54022fdb418a5e3ec094` | 3413 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-2-B5.jsonl` | conditions shown to one batch (lines of the sealed file) | `77d2a1d357b3c1d770ff38dda4e926732c01714aea420a205fc293b3899c4032` | 4056 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-2-B6.jsonl` | conditions shown to one batch (lines of the sealed file) | `f78989bb44ca9158abcf666fdc27baca059696ebe37d709f53e0d981805bce3f` | 4446 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-2-B7.jsonl` | conditions shown to one batch (lines of the sealed file) | `a878a4d842ae94dbcb113cf4399f14fd9c0d11ac92d0a8b1474b1f7b5566aef7` | 1846 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-2-B8.jsonl` | conditions shown to one batch (lines of the sealed file) | `ff14169ead2e39e57990ad3d5b96ca675f3e6b0e0d85fd8ef1859ae0ab402487` | 1887 |
| `tests/u12/release/batch_conditions/CONDITIONS_BASELINE-2-B9.jsonl` | conditions shown to one batch (lines of the sealed file) | `2f6a40e735c7317ddce43ed36cd55766aaf3a43e258432b4cbd0625e1efb987e` | 2411 |
| `tests/u12/release/batch_conditions/CONDITIONS_CONTROL-1-C1.jsonl` | conditions shown to one batch (lines of the sealed file) | `59da7a58cf4fdf386c589df3626901af03924817ce61bed2018fc62bd1c9e3b0` | 3550 |
| `tests/u12/release/batch_conditions/CONDITIONS_CONTROL-1-C2.jsonl` | conditions shown to one batch (lines of the sealed file) | `32124c521174abd00281abcfdba2b865f059195a4a1e4d772239e82182cb06ca` | 3414 |
| `tests/u12/release/batch_conditions/CONDITIONS_CONTROL-1-C3.jsonl` | conditions shown to one batch (lines of the sealed file) | `c271139b0b29798e07a672623731702cdeea269c8bc247e1971d02039eb953ea` | 1580 |
| `tests/u12/release/batch_conditions/CONDITIONS_CONTROL-1-C4.jsonl` | conditions shown to one batch (lines of the sealed file) | `f670006c412b3e40e0f4ffc170c31fb8f9844eec1a3a5926158cb0654befe447` | 2230 |
| `tests/u12/release/batch_conditions/CONDITIONS_CONTROL-1-C5.jsonl` | conditions shown to one batch (lines of the sealed file) | `04152ede14e9b327d35b18d6988174d83633625dffe943bdd8acbf7bb8589845` | 2110 |
| `tests/u12/release/batch_conditions/CONDITIONS_CONTROL-2-C1.jsonl` | conditions shown to one batch (lines of the sealed file) | `b11f6d7ef2934772afaad352a4cd19e8602ce978f854a079799c007211c0d445` | 3697 |
| `tests/u12/release/batch_conditions/CONDITIONS_CONTROL-2-C2.jsonl` | conditions shown to one batch (lines of the sealed file) | `6d1e1082949b14665136e47cf4232f95d8445a2f9e0d8e23cb8a6596ee9f7111` | 3515 |
| `tests/u12/release/batch_conditions/CONDITIONS_CONTROL-2-C3.jsonl` | conditions shown to one batch (lines of the sealed file) | `ff14169ead2e39e57990ad3d5b96ca675f3e6b0e0d85fd8ef1859ae0ab402487` | 1887 |
| `tests/u12/release/batch_conditions/CONDITIONS_CONTROL-2-C4.jsonl` | conditions shown to one batch (lines of the sealed file) | `2f6a40e735c7317ddce43ed36cd55766aaf3a43e258432b4cbd0625e1efb987e` | 2411 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-1-B1.jsonl` | conditions shown to one batch (lines of the sealed file) | `29343bf003083155c93361b699fa66b1b5f8eb8a432f1b7cfc6a9a691936451d` | 5153 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-1-B2.jsonl` | conditions shown to one batch (lines of the sealed file) | `310f5c2c8042a8dcc43ab072d5da3eafceb7ba7c4e99b16aa96d8005cae5b02f` | 4744 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-1-B3.jsonl` | conditions shown to one batch (lines of the sealed file) | `02b9b624da14b10670301c32a1994adb6a702e1993149d56a127687acc3ad565` | 3355 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-1-B4.jsonl` | conditions shown to one batch (lines of the sealed file) | `826bf3d3cf8b7c9cf3b85d2cedfc37d24c72a87ad3f467ef282d903b14ef3db7` | 4051 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-1-B5.jsonl` | conditions shown to one batch (lines of the sealed file) | `bc222f2926b1ea01eb3154b0f4a842cb4fc24756eddf1886dfb0b6a4cbe10c4d` | 3866 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-1-B6.jsonl` | conditions shown to one batch (lines of the sealed file) | `313c44a5e1edb1c59d91fb33ea0a44891bab583a36f329a0b8f0d83825c4a579` | 4163 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-1-B7.jsonl` | conditions shown to one batch (lines of the sealed file) | `42a26d3d0be5a2ec0b4139c6d91ac7bad630470dc225f9fbed265477d3dc4715` | 3843 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-1-B8.jsonl` | conditions shown to one batch (lines of the sealed file) | `f670006c412b3e40e0f4ffc170c31fb8f9844eec1a3a5926158cb0654befe447` | 2230 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-1-B9.jsonl` | conditions shown to one batch (lines of the sealed file) | `04152ede14e9b327d35b18d6988174d83633625dffe943bdd8acbf7bb8589845` | 2110 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-2-B1.jsonl` | conditions shown to one batch (lines of the sealed file) | `cc135645ce8e807da83b8b8ae2676a145dc8bd1fe25922dc5eb597243cdc0079` | 3694 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-2-B2.jsonl` | conditions shown to one batch (lines of the sealed file) | `b666875ae716c51907b1d8731a99115b1909453b017a5d630f370e1ad50dd71c` | 3390 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-2-B3.jsonl` | conditions shown to one batch (lines of the sealed file) | `3171d7b6f13c284d596ceefdb07b4b0878ad9adb72f0d4be451d4c1e089ba2a5` | 4079 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-2-B4.jsonl` | conditions shown to one batch (lines of the sealed file) | `a355790bfd2a3449fdffee408b45053968d0ee71cada54022fdb418a5e3ec094` | 3413 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-2-B5.jsonl` | conditions shown to one batch (lines of the sealed file) | `77d2a1d357b3c1d770ff38dda4e926732c01714aea420a205fc293b3899c4032` | 4056 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-2-B6.jsonl` | conditions shown to one batch (lines of the sealed file) | `f78989bb44ca9158abcf666fdc27baca059696ebe37d709f53e0d981805bce3f` | 4446 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-2-B7.jsonl` | conditions shown to one batch (lines of the sealed file) | `a878a4d842ae94dbcb113cf4399f14fd9c0d11ac92d0a8b1474b1f7b5566aef7` | 1846 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-2-B8.jsonl` | conditions shown to one batch (lines of the sealed file) | `ff14169ead2e39e57990ad3d5b96ca675f3e6b0e0d85fd8ef1859ae0ab402487` | 1887 |
| `tests/u12/release/batch_conditions/CONDITIONS_REVISED-2-B9.jsonl` | conditions shown to one batch (lines of the sealed file) | `2f6a40e735c7317ddce43ed36cd55766aaf3a43e258432b4cbd0625e1efb987e` | 2411 |
| `tests/u12/responses/BASELINE-1-B1.jsonl` | respondent output (generated) | `126b828008ba5d5bfe4f73838a4d745f4407d9bcf011f73e255155c306a03332` | 3612 |
| `tests/u12/responses/BASELINE-1-B2.jsonl` | respondent output (generated) | `e4d54acac90853ea001cdaf484340a561cb67822290f42e2c5ec69a3d7238120` | 4094 |
| `tests/u12/responses/BASELINE-1-B3.jsonl` | respondent output (generated) | `8a10cfc70de86cbee27ccc32ff30a3ef6d6aa16c08c6b4b9b239e35b510ed990` | 3630 |
| `tests/u12/responses/BASELINE-1-B4.jsonl` | respondent output (generated) | `fe50f77deebfb762ed5f745eb3c380d376ab24ad514ab7b3a2f4cdb00e48a7b8` | 4275 |
| `tests/u12/responses/BASELINE-1-B5.jsonl` | respondent output (generated) | `acf6f71e19305fff94f72fad71ac52c735f45c7f3b55f06bd3c7e1ff25c0ae7c` | 3485 |
| `tests/u12/responses/BASELINE-1-B6.jsonl` | respondent output (generated) | `dab8888f27906b96fb122ee8823cb7df28edf16238519b84b6048fac6bd7d516` | 3427 |
| `tests/u12/responses/BASELINE-1-B7.jsonl` | respondent output (generated) | `1b44b48b08fdb588b806a0042fb207751351cd6b47a912159777f7286fc3da23` | 3577 |
| `tests/u12/responses/BASELINE-1-B8.jsonl` | respondent output (generated) | `8d331f9cf1ce17a74fa335eca69b82734fdd37c95a4ed7b6258e62b342ac9871` | 1668 |
| `tests/u12/responses/BASELINE-1-B9.jsonl` | respondent output (generated) | `6edbcddacebd782d3392c91d867274975feed6b51e6d0d9f63aa409b4bf4c1ee` | 1783 |
| `tests/u12/responses/BASELINE-2-B1.jsonl` | respondent output (generated) | `a7c894d9dc7dfa7a1fe6ca6071d0469fee3a07bbd2e0981dbba514b28580c024` | 3779 |
| `tests/u12/responses/BASELINE-2-B2.jsonl` | respondent output (generated) | `4c57f26bce631c3dcf331e3c65c9f5af46e07abf491f41849f19787d94d94bfc` | 5190 |
| `tests/u12/responses/BASELINE-2-B3.jsonl` | respondent output (generated) | `220042660e7a5d9e0bbcd4bc7af576359e2d1c26ccc35ee6ebfb0fa5f4ee3901` | 5202 |
| `tests/u12/responses/BASELINE-2-B4.jsonl` | respondent output (generated) | `dde69901da3c8e0ef42444a95a4e8b59b6a64bfa21b4b952aa7a9a75892401b2` | 3581 |
| `tests/u12/responses/BASELINE-2-B5.jsonl` | respondent output (generated) | `bac9cfef08fd27e36f3f4e24c30a8f34249f1e34ef7e2400e26c61d7bcea7e00` | 4604 |
| `tests/u12/responses/BASELINE-2-B6.jsonl` | respondent output (generated) | `d3aecf3bae18df9727fe109bc606a8a4577929a1e62eee9b1f5a2686d110e2a7` | 5895 |
| `tests/u12/responses/BASELINE-2-B7.jsonl` | respondent output (generated) | `007e8db45a3ebb3b2e8a946bb4da27f6ffcd31ad2be5d1f174abf60db5ff1721` | 3593 |
| `tests/u12/responses/BASELINE-2-B8.jsonl` | respondent output (generated) | `70589d5c0139c20182c13c7664edf376efb1ddf363adaab10893393126a018e8` | 2005 |
| `tests/u12/responses/BASELINE-2-B9.jsonl` | respondent output (generated) | `7073399e6a20d92786dab0172a5c77953710b0c76f2e9c75c898c65048cccf95` | 4882 |
| `tests/u12/responses/CONTROL-1-C1.jsonl` | respondent output (generated) | `0335e0d90c18fb8c54dadf68072ccce6578c9d0a4dfd514447b082a18f04ce79` | 3876 |
| `tests/u12/responses/CONTROL-1-C2.jsonl` | respondent output (generated) | `e977857718a2d0b40a169a069a7e5df61e7506f5905a1e1d70a587af5c853284` | 3865 |
| `tests/u12/responses/CONTROL-1-C3.jsonl` | respondent output (generated) | `19fc0afe7118dbedf9f8283cac8cd41ba261715c71136fcfff9c5676ef8c9bcd` | 2396 |
| `tests/u12/responses/CONTROL-1-C4.jsonl` | respondent output (generated) | `23b7ed2cb5058557557509a5dd50c681d8509d43d2748edda4afd51edbc30c25` | 2398 |
| `tests/u12/responses/CONTROL-1-C5.jsonl` | respondent output (generated) | `635b93ffe24da638ca91974c0e53ea9c0d0b9d631190b3a95bc8d2e3ed4059b6` | 1822 |
| `tests/u12/responses/CONTROL-2-C1.jsonl` | respondent output (generated) | `aaf41ea309014e2b8671eeca05b4775ee617e948ecf46389554bdc4bd85c7425` | 3282 |
| `tests/u12/responses/CONTROL-2-C2.jsonl` | respondent output (generated) | `f2f85e4f52bdf3ae7baea5e1c5b10910f17a26114ce1c20906b886eb8ec2958a` | 3829 |
| `tests/u12/responses/CONTROL-2-C3.jsonl` | respondent output (generated) | `faf41178871e9126db66ba588191415f5e99802470edd7d5f20bbd4d1a040be1` | 3080 |
| `tests/u12/responses/CONTROL-2-C4.jsonl` | respondent output (generated) | `e17bab351cb902cb3fead8cf24ab7c9d4f1dcfb8f8b4b0095d80c07b3ca222d5` | 1989 |
| `tests/u12/responses/REVISED-1-B1.jsonl` | respondent output (generated) | `06df1549fd71bfe5e899452f7a6406b9ddf1ff2bdef286b538e868f92a905291` | 3618 |
| `tests/u12/responses/REVISED-1-B2.jsonl` | respondent output (generated) | `43dfaa5148772bc23ac80d1c2e5e3d8a0909c9d62abeeb5301b64ec35e756a44` | 3168 |
| `tests/u12/responses/REVISED-1-B3.jsonl` | respondent output (generated) | `9fe13ff407c0694f2ed9873e98519784b2b0ea418ff42a9edd8f463051df3c52` | 2636 |
| `tests/u12/responses/REVISED-1-B4.jsonl` | respondent output (generated) | `ba08f64e1282a04ee5db8ca183b9e01d6443d2c4587c7de2870589d0876f22fe` | 2863 |
| `tests/u12/responses/REVISED-1-B5.jsonl` | respondent output (generated) | `eb21e72c72d15261713fc93561f5654347cf114b2b53b1fb6bf9d81e74d67840` | 3269 |
| `tests/u12/responses/REVISED-1-B6.jsonl` | respondent output (generated) | `236351591a5a7e4dfdf57fccd04b4f31bbb98499033ee72de9c53784aa3fc427` | 4524 |
| `tests/u12/responses/REVISED-1-B7.jsonl` | respondent output (generated) | `8045cca4dd49958663ba8d0f1f8caf8ff1cf9b7b38af78ddc0b644b489ed8bc6` | 5069 |
| `tests/u12/responses/REVISED-1-B8.jsonl` | respondent output (generated) | `fc3155790d34c445b649a3085bbc8619522335b7470863137866ccbf6bb490f7` | 1861 |
| `tests/u12/responses/REVISED-1-B9.jsonl` | respondent output (generated) | `5d63a5848f51b4bd500203f6bc62367dd0f1261b5dd52afb71a9698b73262e55` | 1694 |
| `tests/u12/responses/REVISED-2-B1.jsonl` | respondent output (generated) | `9bb12868feacdb2d8cb979340aa3afae000d303b1599bb2f9c4f3d624d9ee4e8` | 5441 |
| `tests/u12/responses/REVISED-2-B2.jsonl` | respondent output (generated) | `a9a5d99f27394cefc4f8dc2cee831ca3ede12d7a62e866bf76e0e8c49b23399a` | 5744 |
| `tests/u12/responses/REVISED-2-B3.jsonl` | respondent output (generated) | `3c117af0d508355ff99c8639dfaf2dff1b69396806b348978fe16ddf4e7e15a9` | 4776 |
| `tests/u12/responses/REVISED-2-B4.jsonl` | respondent output (generated) | `4d3d54c16816445196916b1817a521237734635e0d8d1a9d02d4be0a38ea566e` | 2887 |
| `tests/u12/responses/REVISED-2-B5.jsonl` | respondent output (generated) | `6cd2219786e3f2aa3d17c124af4374edb85f729b6306fe89b3b2d9cb05f765ec` | 4742 |
| `tests/u12/responses/REVISED-2-B6.jsonl` | respondent output (generated) | `53f640ddc52906dd3cbef7eb966fbc369020381818376f3c210d028d1ba46b2a` | 4623 |
| `tests/u12/responses/REVISED-2-B7.jsonl` | respondent output (generated) | `b52ff04672b82f8727403b684e16d5f8d6e04c1ff7d513cc7159e41e7f01c318` | 1956 |
| `tests/u12/responses/REVISED-2-B8.jsonl` | respondent output (generated) | `e5e1ef0e85fd18a45ecf12166e27d2874103bc1830973fc481e135ec8e69407e` | 2573 |
| `tests/u12/responses/REVISED-2-B9.jsonl` | respondent output (generated) | `ba978e60c4c7727a3f3a019018cc631d2dff7c2ab11db5e42fd59ca883caaea2` | 2181 |
| `tests/u12/results/U12_ATTRIBUTION_CANDIDATES.json` | results data (generated by the scripts) | `37a19b545dd106374692529e094da8c9b5a17cecff86494315a46af37743e4ca` | 1952 |
| `tests/u12/results/U12_CITATION_SPLIT.json` | results data (generated by the scripts) | `37a5b0d1beac2ec345d8c9332b4d217d3650a3045deb7cb7e4f546f64cf8bf52` | 10553 |
| `tests/u12/results/U12_PER_SUBJECT.json` | results data (generated by the scripts) | `1206d76983f9fe7027ed1f8f9c72ae1e78b60265bb457a4a8e0d4304a5d362a3` | 2188 |
| `tests/u12/results/U12_RESULTS_DATA.json` | results data (generated by the scripts) | `d19c90e8a46ab6041c819006083d975423538627c092291bbd636c4ca0286d3b` | 132550 |
| `tests/u12/scripts/aggregate_u12.py` | script | `5b97e4b57f7051ced669fe8622d392573f64b2fddbb412040ec5adefe759c3a1` | 17614 |
| `tests/u12/scripts/blind_u12.py` | script | `19cab7240b4d6171e5ed78f89b66fda85d2d68a60fb424d605fad946248e08d2` | 8611 |
| `tests/u12/scripts/build_u12_batches.py` | script | `467fe06360a1eabe76518634584e0d0a64e28b4ca2d4049492b7125b690cfc58` | 12146 |
| `tests/u12/scripts/build_u12_judge_packets.py` | script | `56c9d093c61afa57f21c340b041a759609c2a3241a8937b2e8ef2649fddc460a` | 3480 |
| `tests/u12/scripts/check_responses_u12.py` | script | `97daa0eed46eec27e9485e20c19e2258670c53ccd8d325884d72311999626e43` | 2804 |
| `tests/u12/scripts/citation_split_u12.py` | script | `7af1fba40e264fd426c8c52976d58be937d2f700ea63e8630df61e53190ff27d` | 4549 |
| `tests/u12/scripts/cited_gap_check.py` | script | `7803a9bd8d1d421240e9f865f66fd6f7eb95a3e218109d7f437213fd5de671c8` | 1174 |
| `tests/u12/scripts/cited_sections_u12.py` | script | `959902fce54bb01ce45be620c53faf2064306e55183ba36eafd6491dcbfc6212` | 2363 |
| `tests/u12/scripts/files_table_u12.py` | script | `d25b72892759cbb17ef0733c198e2477f13f8f9a30437d61f4e31d3864f47eda` | 2336 |
| `tests/u12/scripts/freeze_u12.py` | script | `9193130a07cc5a06e1c47e4863816c894b26de7a99e5c46e85e36768574d17b3` | 3924 |
| `tests/u12/scripts/judge_receipt_u12.py` | script | `45cda3b0540913855dec5cf90a572229a2ffcf2378f9f4632feff975cace65c2` | 1462 |

191 files

## 9. Corrections (tranche 17)

After tranche 16a the owner commissioned an independent, read-only audit of tranches 14–16a. It ran in separate contexts outside the repository, and its report is not committed. It confirmed the strict decision, the seal order and the score arithmetic, and it found the errors and omissions below. The principal checked each against the committed data, the participant receipts or the Japanese source before correcting it. No response, judgment, count in Section 3, result or acceptance changed.

- **Section 1.** The state labels came from two revised respondents (REVISED-1-B6 and B7), not one. Control answers that state their own inputs are recorded. The length count uses the packet's 220-word bound (34 of 75), with the script's 240-word figure beside it. "Attested" is counted both as the exact word and with its forms. The attribution entry is one multi-character loss with two judge ratings. The statement that every context saw only its own material now notes the two baseline contexts that received a line from document 03.
- **Section 2.** The pointer for the G item labels leads to the designers' annotations.
- **Section 3.** The unit of the G abstention comparison is stated. The U12-2-P06 loss notes that the revised response labels item 1 a prediction, and the U12-2-P01 win is marked as a judging doubt.
- **Section 4.** The state-label entry names both respondents. The control-input entry, five judging doubts and the receipt note are added.
- **Section 5.** BASELINE-2-B5's line and its probes, which carry secondary losses, are added to the out-of-list row; the length row uses the packet's bound.
- **Section 6.** The seal's digests were published before revision; the probes were released at the freeze. The defects summary covers all four kinds. The plan's Section 10.4 test is distinguished from the protocol's conditions on inputs and blinding. The attributed reading names its unit, and the control comparison names its one revised loss.
- **Removed.** The statements that a defect could only have helped one arm. The data do not show whether any defect affected a rating, or in which direction.
