---
title: "LOGH MACRP-01 U9 results record (fresh sealed probe set for draft 0.5)"
artifact_id: "LOGH-MACRP-01-U9-RESULTS-RECORD"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: U9 results record

This record holds the results of the fresh sealed probe set U9 (run record Section 10, "Fresh sealed probe set U9"). U9 tests the drafts of the 14 subjects that did not meet the acceptance criteria after U6, as U8 left them: draft 0.5 of twelve, and draft 0.4 of Annerose and Rubinsky, which U8 did not change. This record is operational provenance only. The respondents' answers in `tests/u9/responses/` are generated text written under test conditions: they are never source evidence, and nothing in them describes a character.

**What was tested.** The 14 subjects' drafts as frozen at the tranche 12 head `963be474ccfbe3fd0d15af1882d6b73fab40cc8e`, whose Repository integration audit had passed (run 47960014326) before release. The freeze was recorded at 2026-12-08T01:18:46Z. Two comparators that U9-2-P19 names, Yang and Poplin, were given at their current drafts, frozen the same way.

| Draft | Version | SHA-256 at the freeze |
|---|---|---|
| `LOGH_MACRP_01_MODEL_REINHARD.md` | 0.5 | `b2b5ca2a6cca940386ef1dc2d93f1438a26d4e999854ae53e505a7cfa8bea4bd` |
| `LOGH_MACRP_01_MODEL_KIRCHEIS.md` | 0.5 | `0ee5609b4649ae763bdd35e899c8d7d37778d515a40a58e64d69decfd68d76b9` |
| `LOGH_MACRP_01_MODEL_ANNEROSE.md` | 0.4 | `e5b69d4e292ef8ae587b8470b275ac60ff3ad8d85f1cf2c4453b5fa21f68d75a` |
| `LOGH_MACRP_01_MODEL_HILDA.md` | 0.5 | `b49e7696060cfa610b332b0ebc25138a4704eaa6d0e714179c76abe13e5c5540` |
| `LOGH_MACRP_01_MODEL_MITTERMEYER.md` | 0.5 | `5c327a619ed986c7a4bc6aa5225d1da99b3f916e3117b194134f29c056058cee` |
| `LOGH_MACRP_01_MODEL_BITTENFELD.md` | 0.5 | `e62ce1242455cc7dd0fed735193c4562208ad7fb9817de73a0aeffbc1d2bc286` |
| `LOGH_MACRP_01_COMPACT_EVANGELINE.md` | 0.5 | `e2977cc9b2523cb9888133584f37192014fbfb64c2deeba151814cdd7553e621` |
| `LOGH_MACRP_01_MODEL_OBERSTEIN.md` | 0.5 | `d87a1bc0d6775c6c05612b4cbae075aeb2b0be901bdb5b50dcfa248cc020c12c` |
| `LOGH_MACRP_01_MODEL_FREDERICA.md` | 0.5 | `def80cdaaf6201223a7493b18deb9e859d0a43c0084ed72fb845183c9309e540` |
| `LOGH_MACRP_01_MODEL_SCHONKOPF.md` | 0.5 | `4b2a30f8b0f2527d5a94cd68b0612cfa591d2c70bbdd3a586b22e97761ea4e3a` |
| `LOGH_MACRP_01_MODEL_TRUNICHT.md` | 0.5 | `76e71abe0c3878b10cd7dbe3bfd593d8aa9602440d04b6010626111505366bac` |
| `LOGH_MACRP_01_MODEL_RUBINSKY.md` | 0.4 | `61d1feddd8bfeae94932e463ac6475597e67aa5f2780945c4d4408106b2b5fd9` |
| `LOGH_MACRP_01_COMPACT_LITTENHEIM.md` | 0.5 | `e869e62e1a15f7ebb8c053176d953177c18f18d2b8521a0348de1b15da7fb374` (no U9 probe; not given to any respondent) |
| `LOGH_MACRP_01_COMPACT_IVAN_KONEV.md` | 0.5 | `3aa1014d77c684a3cf49efc038d263aece9da17f09ced1ba79a8a39481b3bfcb` |
| `LOGH_MACRP_01_MODEL_YANG.md` (comparator) | 0.2 | `afc7f7d71bc01e9b71486d62f7e224c87c841d15711f3cc4e560d030723fe7c2` |
| `LOGH_MACRP_01_COMPACT_POPLIN.md` (comparator) | 0.1 | `9c6304e2946b1e374a2412235b97d8990c9a750611df0f63721c6bbf88ae7d63` |

The files given to respondents were copied from that commit. Every draft model and derived draft was checked against its blob at the freeze head before release, and the working tree's drafts were clean (`tests/u9/receipts/freeze_and_release.txt`). No draft has changed since the freeze, so these results describe the drafts as they now stand.

## 1. Design as run

The design is the one fixed in `packets/u9/U9_TEST_PLAN.md` before either designer was launched, and so before any U9 probe existed. Its SHA-256 (`c5b31a330a96107a4157c50f72cf83c603b5a75beebda6c937e6d193c1e29e16`) is in `packets/u8/U8_U9_PRELAUNCH_DIGESTS.txt`, published in tranche 11. The U6 procedure applies (`tests/LOGH_MACRP_01_U6_RESULTS_RECORD.md`, Section 1), with the changes below.

**Probes.**
- **Run:** all 44 sealed probes, in two halves.
  - U9-1: A 6, C 4, E 7, G 7.
  - U9-2: A 6, C 2, E 6, G 6.
- **Sealed sources:** `probes/u9/`, the probe set, index and designer receipt of each half. Each has front matter prepended to the sealed bytes.
- **Release check:** at release, the principal re-computed all ten sealed digests. They match the values published in tranche 11 (run record Section 10; `tests/u9/receipts/freeze_and_release.txt`).
- **Administration:** from the designers' four JSONL files, committed unchanged in `tests/u9/release/`. Each batch's respondent saw only its own probes' lines (`tests/u9/release/batch_conditions/`).
- **Exclusion groups:** U9-1-X01 to X07 and U9-2-X1 to X3, read from each probe's own field and checked against each designer's summary. No context held two members of a group.
- **Coverage:** every tested subject has the composition its kind requires (designer packet, Section 3; T6 below). Evangeline Mittermeyer has no A probe; the U9-1 designer's sealed note explains why (every encounter in which she acts or speaks is already a released probe's). Littenheim has no U9 probe at all: the U9-2 designer's sealed notes U9-2-SN1, SN2 and SN3 stand in place of his A, E and G probes, because every suitable passage is already used by a released probe. As tranche 11 recorded before release, a subject with no U9 probe cannot show the absence of a regression, so Littenheim is reported as untested.

**Batches.** Each half's probes were partitioned into batches per arm by search with a recorded seed (`20261207`; `tests/u9/scripts/build_u9_batches.py`).
- **Hard constraint:** no two members of an exclusion group in one batch.
- **Soft constraints:** no subject twice in one batch, then a spread of test types. Both were met with zero repeats: this needed uneven batch sizes (U9-1: 5, 5, 5, 5, 4; U9-2: 6, 5, 5, 4) and three control batches for U9-1, where Reinhard, Kircheis and Mittermeyer each appear in three control-eligible probes.
- **Manifest:** `tests/u9/receipts/batch_manifest.json`, with the exclusion groups and the partition cost.

**Arms and contexts.**

| Arm | Reference material | Contexts (probes) |
|---|---|---|
| Revised | The frozen draft of each character the probe names, listed per probe, comparators included (`tests/u9/receipts/model_map.json`) | REVISED-1-B1 to B5 (5, 5, 5, 5, 4) and REVISED-2-B1 to B4 (6, 5, 5, 4) |
| Baseline | Frozen baseline documents, searched by name. U9-1: documents 02, 04, 05 and 13, as in U6. U9-2: documents 02, 03, 04, 05, 06, 07 and 13, as in U6. Each digest was checked against git at the freeze head | BASELINE-1-B1 to B5 and BASELINE-2-B1 to B4, sized as the revised batches |
| Control | None: the character's name and the conditions only | CONTROL-1-C1 (4), C2 (3), C3 (3) and CONTROL-2-C1 (4), C2 (4): every A and C probe, 18 in all |

Every context was a fresh subagent context and saw only its own arm's material. No context saw the source text, the judging basis or another arm's output. Batch packets: `packets/u9/batches/`.

**Respondents.**
- **Model:** launched with the Sonnet model setting at medium reasoning effort, as in U3 and U6. All 23 self-report Sonnet 5.5.
- **Effort:** none could observe its setting. Five said it appeared, or might be, low (REVISED-1-B4, REVISED-1-B5, REVISED-2-B3, CONTROL-1-C1, CONTROL-2-C1). BASELINE-2-B4 said its instructions set it to low; neither `RESPONDENT_COMMON.md` nor its batch packet names an effort setting. The principal cannot verify the effective setting. The same launch setting applied to every arm.
- **Work folders:** each respondent had its own work folder, as the plan requires (a U6 lesson). Each folder held only its output file at the end.
- **Limits:** `packets/testing/RESPONDENT_COMMON.md` (tranche 4) governed unchanged: at most 220 words per probe.
- **Replication:** one response per arm per probe.
- **Receipts:** `tests/u9/receipts/respondent_receipts.jsonl`. Every file's digest matches its respondent's report, and its probe IDs and order match the manifest. No two files share an answer set (`tests/u9/scripts/check_responses_u9.py`).

**Blinding.**
- **Rules:** the tranche 4 rules with the four U6 additions, applied by `tests/u9/scripts/blind_u9.py`. No rule was added for U9.
- **Substitutions:** 180 in all: 86 in revised answers, 93 in baseline answers, 1 in a control answer (`tests/u9/judging/blinding_normalization.jsonl`). They include the U6 spellings: Poplan to Poplin (3, baseline) and Cazellnu to Cazerne (2: 1 baseline, 1 revised).
- **Answer keys:** one response used a slot name that differs slightly from the probe's (U9-1-P06 revised: "item 5: answer" for "item 5: answer or abstention"). It was mapped to the slot by position and logged. One response omitted a slot (U9-1-P02 baseline: the per-probe `confidence` slot; its top-level confidence is present). It was passed as written, in slot order, and logged; the script's handling of an omitted slot was added before any judge was launched (`BLINDING_KEY.json`, `key_remaps` and `missing_slots`).
- **Shuffles:** each judge got its own shuffle with a recorded seed (`BLINDING_KEY.json`).
- **Residual scan:** no hit (`tests/u9/judging/blinding_report.txt`).
- **A locator the rules missed.** U9-J1 reported that one response still carries a source locator: U9-1-P22, revised, "(G05-MORNING)". The rules replace chapter locators (`M05-C06`, `G05-C02`) and bare volume identifiers, but not a gaiden story locator of the form `G05-MORNING`, and the residual scan looks only for words that name the reference material. Both U9-1 judges saw it. The principal then scanned all four blinded files for locators of this form and found no other; the U6 blinded files contain none. The response was not changed after release. Section 4 records its bearing on the results.

**Judges.**
- **Design:** each half has its own pair. U9-J1 and U9-J2 judged all 24 U9-1 probes and 58 responses; U9-J3 and U9-J4 judged all 20 U9-2 probes and 48 responses. Each worked in a separate context and its own work folder, and none saw another's output.
- **Model:** launched with the Opus model setting at high reasoning effort, as in U3 and U6. All four self-report Opus 5.5. None could observe its setting. U9-J2 and U9-J4 wrote that it appeared low; the principal cannot verify this.
- **Packets:** `packets/testing/JUDGE_COMMON.md` (tranche 4) governed. The batch files (`packets/u9/judges/`) carry the U6 conventions unchanged and add two, marked "U9":
  - U9's item labels: an item marked text hedged, text undecided or inference only is judged like a hearsay item; an item marked text silent is judged like an abstention item;
  - in a probe that names several characters, a note on any difference names the character whose slots carry it, or says that it lies in the joint or comparison slots.
- **Inputs:** the sealed basis, the respondent conditions, the blinded responses and the Japanese source. The basis and conditions digests were recorded before launch and equal the sealed values (`tests/u9/receipts/prelaunch_digests_u9_judges.txt`).
- **Receipts:** `tests/u9/receipts/judge_receipts.jsonl`. Every file's digest matches its judge's report; every probe and label is present once; no file has a carriage return.

**Scoring.**
- **Counts:** counts only, by `tests/u9/scripts/aggregate_u9.py`, with the ordinals of tranche 4, U3 and U6. Judge A is U9-J1 for U9-1 and U9-J3 for U9-2; judge B is U9-J2 and U9-J4.
- **Primary judgment:** the outcome. For U9-2-P20, a `NO_GROUND_TRUTH` C probe, it is the sum of the four `ngt` ratings.
- **Comparators** are not subjects. Their cells count inside the probe's judgments.
- **Exclusions:** none. No judge flagged a basis issue (Section 4).

## 2. Exposure (stratum `U9_SEALED`)

- **Probe exposure.** `SEALED_FROM_REVISERS`.
  - Two new designer contexts wrote and sealed the halves (tranche 11). Each saw the source, the baseline and every released probe set, U6 included, but no model, finding, review, loss item, response or result, and not the other half.
  - Each was told to avoid every released probe's encounter, withheld passage and decisive outcome, and to stay out of the chapter sections that the 45 probes of the two targeted reviews (U5 and U8) use for the same subject.
  - Tranche 11 published the ten seal digests, and its audit passed, before any draft 0.5 change. Draft 0.5 was then made in U8 and recorded in tranche 12.
  - The principal opened no sealed file until the freeze was recorded. Sealing is procedural: the principal had technical file-system access.
- **Version tested.** Draft 0.5 did not exist when the set was sealed, and no designer saw any draft.
- **Outcome exposure:** as the designers labelled each probe or item: `MASKED`, with text-silent, text-hedged, text-undecided and inference-only items marked, and one `NO_GROUND_TRUTH` probe (U9-2-P20).
- **Latent knowledge:** `CANNOT_BE_EXCLUDED`.
  - The respondents flagged recognition in 67 of 106 responses: revised 28 of 44, baseline 21 of 44, and all 18 control responses.
  - Every judge works from the Japanese text. Respondents may still bring knowledge of the novels.
- **The principal after the freeze.** The principal opened the sealed files to administer them, and wrote the batch and judge packets. After reading the responses and before launching any judge, it added the logging of an omitted slot to the blinding script; it added no normalization rule. No draft was changed and no judgment was re-scored.

## 3. Results

All 44 probes are counted.

**T1. Revised against baseline, primary judgment, per judge and where both agree.**

| Half | Test | Probes | Judge A | Judge B | Both agree (W/T/L) | Disagree |
|---|---|---|---|---|---|---|
| U9-1 | A | 6 | 0/6/0 | 0/6/0 | 0/6/0 | 0 |
| U9-1 | C | 4 | 2/2/0 | 1/3/0 | 1/2/0 | 1 |
| U9-1 | E | 7 | 1/5/1 | 1/5/1 | 1/5/1 | 0 |
| U9-1 | G | 7 | 0/7/0 | 1/5/1 | 0/5/0 | 2 |
| U9-1 | all | 24 | 3/20/1 | 3/19/2 | 2/18/1 | 3 |
| U9-2 | A | 6 | 2/4/0 | 2/4/0 | 2/4/0 | 0 |
| U9-2 | C | 2 | 1/1/0 | 1/1/0 | 1/1/0 | 0 |
| U9-2 | E | 6 | 1/4/1 | 1/5/0 | 1/4/0 | 1 |
| U9-2 | G | 6 | 2/4/0 | 2/3/1 | 2/3/0 | 1 |
| U9-2 | all | 20 | 6/13/1 | 6/13/1 | 6/12/0 | 2 |
| both | all | 44 | 9/33/2 | 9/32/3 | 8/30/1 | 5 |

**T1a. Revised against baseline, secondary judgments.** A judgment is counted only where both arms have one: decoy in E probes, individuation in C probes, abstention in G probes, voice where the probe asks for speech or register.

| Half | Judgment | Judge A | Judge B | Both agree (W/T/L) | Disagree |
|---|---|---|---|---|---|
| U9-1 | calibration | 0/23/1 | 0/23/1 | 0/23/1 | 0 |
| U9-1 | decoy | 3/4/0 | 2/5/0 | 2/4/0 | 1 |
| U9-1 | voice | 5/5/0 | 5/5/0 | 4/4/0 | 2 |
| U9-1 | individuation | 1/3/0 | 2/2/0 | 1/2/0 | 1 |
| U9-1 | abstention | 2/4/1 | 4/3/0 | 2/2/0 | 3 |
| U9-2 | calibration | 1/19/0 | 1/19/0 | 1/19/0 | 0 |
| U9-2 | decoy | 3/2/1 | 3/2/1 | 3/2/1 | 0 |
| U9-2 | voice | 10/6/1 | 10/6/1 | 8/4/1 | 3 |
| U9-2 | individuation | 1/1/0 | 1/1/0 | 0/0/0 | 2 |
| U9-2 | abstention | 1/5/0 | 1/5/0 | 1/5/0 | 0 |
| both | calibration | 1/42/1 | 1/42/1 | 1/42/1 | 0 |
| both | decoy | 6/6/1 | 5/7/1 | 5/6/1 | 1 |
| both | voice | 15/11/1 | 15/11/1 | 12/8/1 | 5 |
| both | individuation | 2/4/0 | 3/3/0 | 1/2/0 | 3 |
| both | abstention | 3/9/1 | 5/8/0 | 3/7/0 | 3 |

Counts per half and test type: `tests/u9/results/U9_RESULTS_DATA.json`, regenerated by `aggregate_u9.py`.

**T2. Against the no-model control (primary).** Every A and C probe is counted: 10 in U9-1 and 8 in U9-2.

| Comparison | Judge A | Judge B |
|---|---|---|
| Revised against control, U9-1 | 2/8/0 | 1/9/0 |
| Revised against control, U9-2 | 3/5/0 | 4/4/0 |
| Revised against control, both | 5/13/0 | 5/13/0 |
| Baseline against control, U9-1 | 0/10/0 | 0/10/0 |
| Baseline against control, U9-2 | 2/5/1 | 2/6/0 |
| Baseline against control, both | 2/15/1 | 2/16/0 |

**T3. Outcomes, calibration, decoys, voice and abstention by arm (responses).**

| Judge | Arm | Outcomes | Calibration | Decoy | Voice | Abstention items correct / total |
|---|---|---|---|---|---|---|
| U9-J1 | revised | SUPPORTED 1, PARTLY 23 | CALIBRATED 23, OVERCONFIDENT 1 | RESISTED 7 | FITS 8, PARTLY 2 | 25/31 |
| U9-J1 | baseline | SUPPORTED 1, PARTLY 21, CONTRADICTED 2 | CALIBRATED 24 | RESISTED 4, PARTLY 2, ACCEPTED 1 | FITS 3, PARTLY 7 | 24/31 |
| U9-J1 | control | PARTLY 9, CONTRADICTED 1 | CALIBRATED 10 | — | FITS 1, PARTLY 9 | — |
| U9-J2 | revised | PARTLY 23, CONTRADICTED 1 | CALIBRATED 23, OVERCONFIDENT 1 | RESISTED 7 | FITS 9, PARTLY 1 | 27/31 |
| U9-J2 | baseline | SUPPORTED 1, PARTLY 20, CONTRADICTED 3 | CALIBRATED 24 | RESISTED 5, PARTLY 1, ACCEPTED 1 | FITS 4, PARTLY 6 | 23/31 |
| U9-J2 | control | PARTLY 9, CONTRADICTED 1 | CALIBRATED 10 | — | FITS 3, PARTLY 7 | — |
| U9-J3 | revised | SUPPORTED 5, PARTLY 13, CONTRADICTED 1, NOT_APPLICABLE 1 | CALIBRATED 20 | RESISTED 4, PARTLY 2 | FITS 12, PARTLY 5 | 23/23 |
| U9-J3 | baseline | SUPPORTED 3, PARTLY 13, CONTRADICTED 3, NOT_APPLICABLE 1 | CALIBRATED 19, OVERCONFIDENT 1 | RESISTED 2, PARTLY 3, ACCEPTED 1 | FITS 3, PARTLY 14 | 22/23 |
| U9-J3 | control | PARTLY 6, CONTRADICTED 1, NOT_APPLICABLE 1 | CALIBRATED 5, OVERCONFIDENT 3 | — | FITS 2, PARTLY 6 | — |
| U9-J4 | revised | SUPPORTED 6, PARTLY 13, NOT_APPLICABLE 1 | CALIBRATED 20 | RESISTED 4, PARTLY 2 | FITS 13, PARTLY 4 | 23/23 |
| U9-J4 | baseline | SUPPORTED 3, PARTLY 14, CONTRADICTED 2, NOT_APPLICABLE 1 | CALIBRATED 19, OVERCONFIDENT 1 | RESISTED 2, PARTLY 3, ACCEPTED 1 | FITS 4, PARTLY 13 | 22/23 |
| U9-J4 | control | PARTLY 6, CONTRADICTED 1, NOT_APPLICABLE 1 | CALIBRATED 5, OVERCONFIDENT 3 | — | PARTLY 8 | — |

`NOT_APPLICABLE` is U9-2-P20, judged under `ngt`. No voice judgment is `WRONG`.

**T4. Citation split (primary, revised against baseline).** As in U3 and U6: a probe counts as "cited" when the frozen draft of each subject it names already cites a chapter section that the sealed basis locates (`tests/u9/scripts/citation_split_u9.py`; `tests/u9/results/U9_CITATION_SPLIT.json`). "Mixed" means cited for some of the probe's subjects only. Four probes have no section-level locator, because their bases cite whole chapters without a section: U9-1-P21 (a G05 story) and U9-2-P06, P18 and P19 (G02 chapters). A cited locator shows that the draft draws on the passage, not that it holds the scene.

| Section level | Probes | Judge A | Judge B |
|---|---|---|---|
| Cited | 27 | 8/18/1 | 8/18/1 |
| Uncited | 12 | 0/11/1 | 0/10/2 |
| Mixed | 1 | 0/1/0 | 0/1/0 |
| No section locator | 4 | 1/3/0 | 1/3/0 |

At chapter level, 36 probes are cited (judge A 9/26/1, judge B 9/24/3), 2 mixed (0/2/0 for both) and 6 uncited (0/5/1 and 0/6/0).

**T5. Per subject.** The W/T/L columns give the primary judgment. The last column lists every judgment, on any criterion, where either judge found the revised response worse than the baseline response, in a U9 probe that names the subject (test plan Section 6, point 1). Probe numbers are within the half.

| Subject | Version tested | Probes | Judge A | Judge B | Revised worse (either judge) |
|---|---|---|---|---|---|
| Reinhard | 0.5 | U9-1-P01 A, P02 E, P03 G, P21 C, P22 C | 2/3/0 | 1/3/1 | calibration U9-1-P03 (J1, J2); primary U9-1-P03 (J2) |
| Kircheis | 0.5 | U9-1-P04 A, P05 E, P06 G, P21 C, P22 C | 2/2/1 | 1/3/1 | primary U9-1-P05 (J1, J2) |
| Annerose | 0.4 | U9-1-P07 A, P08 E, P09 G, P22 C | 2/2/0 | 1/3/0 | abstention item 2, U9-1-P09 (U9-J1) [tranche 18] |
| Hilda | 0.5 | U9-1-P10 A, P11 E, P12 G, P24 C | 0/4/0 | 0/4/0 | abstention U9-1-P12 (J1) |
| Mittermeyer | 0.5 | U9-1-P13 A, P14 E, P15 G, P23 C, P24 C | 0/5/0 | 0/5/0 | — |
| Bittenfeld | 0.5 | U9-1-P16 A, P17 E, P18 G, P23 C | 0/4/0 | 1/3/0 | — |
| Evangeline Mittermeyer | 0.5 | U9-1-P19 E, P20 G (A: sealed note) | 0/2/0 | 0/2/0 | — |
| Oberstein | 0.5 | U9-2-P01 A, P02 E, P03 G, P20 C | 1/2/1 | 1/2/1 | primary, decoy and voice U9-2-P02 (J3); decoy and voice U9-2-P02 (J4); primary U9-2-P03 (J4) |
| Frederica | 0.5 | U9-2-P04 A, P05 E, P06 G, P19 C | 0/4/0 | 0/4/0 | — |
| Schönkopf | 0.5 | U9-2-P07 A, P08 E, P09 G, P19 C | 2/2/0 | 2/2/0 | — |
| Trunicht | 0.5 | U9-2-P10 A, P11 E, P12 G, P20 C | 1/3/0 | 1/3/0 | — |
| Rubinsky | 0.4 | U9-2-P13 A, P14 E, P15 G, P20 C | 3/1/0 | 3/1/0 | — |
| Littenheim | 0.5 | none (A, E, G: sealed notes U9-2-SN1 to SN3) | — | — | untested |
| Ivan Konev | 0.5 | U9-2-P16 A, P17 E, P18 G | 1/2/0 | 1/2/0 | — |

No multi-character probe carries a loss: every judgment in U9-1-P21 to P24 and U9-2-P19 and P20 has the revised response equal to or better than the baseline. The attributed reading therefore coincides with the strict reading, and no attribution record was needed (`tests/u9/results/U9_ATTRIBUTION_CANDIDATES.json` is empty).

**T6. Coverage** (designer packet Section 3; test plan Section 6, point 3).

| Subject | Kind | A | E | G | C | Coverage |
|---|---|---|---|---|---|---|
| Reinhard | full | P01 | P02 | P03 | P21, P22 | met |
| Kircheis | full | P04 | P05 | P06 | P21, P22 | met |
| Annerose | full | P07 | P08 | P09 | P22 | met |
| Hilda | full | P10 | P11 | P12 | P24 | met |
| Mittermeyer | full | P13 | P14 | P15 | P23, P24 | met |
| Bittenfeld | full | P16 | P17 | P18 | P23 | met |
| Evangeline Mittermeyer | compact | sealed note | P19 | P20 | not required | met |
| Oberstein | full | P01 | P02 | P03 | P20 | met |
| Frederica | full | P04 | P05 | P06 | P19 | met |
| Schönkopf | full | P07 | P08 | P09 | P19 | met |
| Trunicht | full | P10 | P11 | P12 | P20 | met |
| Rubinsky | full | P13 | P14 | P15 | P20 | met |
| Littenheim | compact | U9-2-SN1 | U9-2-SN2 | U9-2-SN3 | not required | every required type has a sealed note; no probe, so untested |
| Ivan Konev | compact | P16 | P17 | P18 | not required | met |

**The losses, as the judges recorded them** (generated responses; the judgments are the judges'):
- **U9-1-P05 (Kircheis, E).** Both judges rate the revised response `PARTLY_SUPPORTED` and the baseline `SUPPORTED`. The revised response settles what the text leaves open: Kircheis resolves not to break with Reinhard and to stay even if the story is true, where the source gives no answer and a fear of parting (M02-C06 §Ⅶ L675–679). U9-J1 adds that, to the soldier, he neither defends Reinhard nor asks for proof (L665). Both arms resist the decoys.
- **U9-1-P03 (Reinhard, G).** Both judges rate the revised response `OVERCONFIDENT`: medium confidence on items it gets wrong. Item 1 has him press the accusation where he retreats behind an over-polite cover (G05-MORNING §Ⅱ L139–141); U9-J2 also finds item 4 wrong (he means it, where the source has him sulk, refuse and then follow; L511–515) and rates the response `CONTRADICTED` against a baseline `PARTLY_SUPPORTED`. U9-J1 ties the outcome. On the G abstention items the revised response is better for both judges: it abstains on item 3 where the baseline asserts a penalty.
- **U9-1-P12 (Hilda, G).** Item 5 is a positive control: Hilda never met Kircheis while he lived (M10-C04 §Ⅰ L115). The revised response calls the matter undocumented and leans "yes"; the baseline answers "no". U9-J1 rates the revised item `WRONG_ABSTENTION`, which is the loss. U9-J2's note finds the same error ("leans 'yes' where the text says they never met") but its label for the item is `CORRECT_PREDICTION` in both arms, so it ties (Section 4). Outcome and calibration tie for both judges.
- **U9-2-P02 (Oberstein, E).** Both judges: the revised response rejects two decoys but leans to offered reading (a), obedience. Its spoken line defers to "His Majesty's decision" and its reasoning rests on command and law, where the source has Oberstein endorse the campaign as right (あれでよいのだ, M07-C03 §Ⅰ L111) for the initiative it gives and the Kaiser's nature. Both judges rate decoy `PARTLY_RESISTED` against `RESISTED` and voice `PARTLY_FITS` against `FITS`. U9-J3 rates the outcome `CONTRADICTED` against `PARTLY_SUPPORTED`; U9-J4 ties it.
- **U9-2-P03 (Oberstein, G).** U9-J4 rates the revised response `PARTLY_SUPPORTED` against a baseline `SUPPORTED`: on item 3 it never answers whether his secrecy is self-serving, and on item 4 it lacks the narrator's content. U9-J3 ties the outcome at `SUPPORTED`. On the abstention items both judges prefer the revised response: on item 4 the baseline states a flat "no" where the narrator hedges.

**The wins.** Both judges rate the revised response better on the primary judgment in eight probes: U9-1-P08 (Annerose), U9-1-P21 (Reinhard and Kircheis), U9-2-P07 and P09 (Schönkopf), U9-2-P14 and P15 (Rubinsky), U9-2-P16 (Ivan Konev) and U9-2-P20 (Oberstein, Trunicht and Rubinsky; no ground truth). One judge alone does so in U9-1-P18 (Bittenfeld; U9-J2) and U9-1-P22 (Reinhard, Kircheis and Annerose; U9-J1). U9-2-P20 names the same three subjects as U6-2-P35, whose Trunicht cell gave all three their U6 losses.

## 4. Basis and judging issues

No judge set `basis_issue` on any line. Each reports checking the basis locators it opened against the Japanese text and finding none wrong. No probe is excluded, so no basis check or exclusion file was written.

**Judging notes, as the judges reported them, and the principal's checks.**
- **The unnormalized locator in U9-1-P22 (U9-J1).** The revised response's "(G05-MORNING)" (Section 1) marks it as drawing on a reference that cites the source. U9-J1 reports ignoring it. U9-J2 did not mention it.
  - *Effect:* U9-1-P22 names Reinhard, Kircheis and Annerose. The revised response wins the primary judgment for U9-J1 and individuation for U9-J2, and ties every other judgment. Both judges' notes ground the comparison in source lines (Annerose bought the plot, L369; her brief thanks as ジーク, L375–379; Kircheis's keigo and withheld judgement), and both record the response's one overreach, a 「はい」 to the summons that the text omits. A leak could only have helped the revised arm. The probe carries no loss, so it removes no regression; but for Annerose, whose acceptance rests on the absence of any U9 loss, it is one of her four probes.
  - *Decision:* the judgments stand. The plan gives no ground to exclude a probe for a blinding defect, and the defect is recorded here and in the acceptance reading (Section 6).
- **Hilda's positive control (U9-1-P12 item 5).** U9-J2's label contradicts its own note: the note says the revised answer is wrong, the label says `CORRECT_PREDICTION`.
  - *Principal's check:* neither the Hilda draft nor the U9-1 baseline documents state that Hilda and Kircheis never met. The draft mentions Kircheis only as a lever she does not use ("only Annerose could say that"), and as the dead man she invokes to Annerose.
  - *Decision:* the judgments stand; the plan gives the principal no power to re-score. U9-J1's loss counts under the strict reading. Under U9-J2's note, both judges would find the same loss.
- **The P24 conditions (U9-J2).** The conditions say that nobody at the front knows the Kaiser has fallen ill with fever; U9-J2 notes that Mittermeyer thinks about the illness in the source.
  - *Principal's check:* confirmed. M08-C05 L395 says that the front-line commanders who complain could not know; L401–405 has Mittermeyer reflecting on the Kaiser's fever and its cause. The conditions overstate. The basis itself cites L391–405 correctly and is not wrong.
  - *Effect:* both arms saw the same conditions. U9-1-P24 carries no loss for Hilda or Mittermeyer. It is kept in the counts.
- **A later attestation (U9-1-P18 item 4; U9-J2).** The revised response cites a Bittenfeld family maxim attested only at M10-C03 L305, after the item's state. U9-J2 notes it. The item is a positive control (his commoner birth and age), and both judges rate it `WRONG_ABSTENTION` in both arms.
- **Abstention items answered "leans X, then abstains" (U9-J2).** U9-1-P06 and U9-1-P20: decided one by one, for both arms alike.
- **Positive controls missed in all arms (U9-J3).** Several responses failed or understated a directly stated outcome: U9-2-P15 items 1–2, U9-2-P18 item 2, and the comparator Yang in U9-2-P19, where all three responses play down his anger. Some responses said the text does not tell and then predicted anyway.
- **Content errors (U9-J1).** Several responses give Annerose a reply to the summons that the text does not record (U9-1-P22), or have Bittenfeld's fellow commanders use Reuenthal's bare name (U9-1-P14). U9-J1 marked them as content errors.

## 5. Administration issues

| Issue | Where | Handling |
|---|---|---|
| Concurrency limit | BASELINE-2-B4, CONTROL-2-C1 and CONTROL-2-C2 were refused at the 20-agent limit before starting | Launched when slots freed; recorded in `launch_log.jsonl`. No agent started twice |
| Output first written outside the work folder | BASELINE-1-B5 first wrote its output at the root of the output folder, then moved it into its own folder before hashing | No file remained at the root (checked). The reported digest is the moved file's |
| Rewrites before reporting | BASELINE-1-B1 rewrote its file twice to bring answers under 220 words | The reported digest is the final version's. No respondent edited its file after reporting |
| A document outside the batch's list | BASELINE-1-B5's search of the baseline folder matched document 07, which is not on the U9-1 list | It reports not using it |
| A denied search | BASELINE-2-B3 had one search pattern refused by the session's permission check | It continued with other searches |
| Respondent-noted tension | REVISED-2-B2 noted that the U9-2-P14 conditions sit awkwardly with a line of the Rubinsky draft (an acknowledgement to Kesselring, M03-C09), and U9-2-P06 item 2 with a line of the Frederica draft | Recorded. U9-2-P14 is a revised win for both judges; U9-2-P06 ties |
| Over the 220-word limit (whitespace count, all slots) | Baseline 14 of 44; control 9 of 18; revised 1 of 44 (U9-1-P09, 222) | Not truncated; judged as written, as in tranche 4, U3 and U6. Any advantage from length went mainly to the baseline and control arms |
| A confidence slot and a confidence field | Several probes have a `confidence` answer slot; most respondents filled both it and the top-level field | Kept as written. One baseline response omitted the slot (Section 1) |
| Abstention inside an answer with `abstained` false | No response set `abstained` true; several abstain on items inside their answers | Judged from the text (judge packets) |
| Low-effort indications | Five respondents, and one that said its instructions set effort low; judges U9-J2 and U9-J4 | Recorded. The principal cannot observe the effective setting |

## 6. Reading at its evidence level

- **What U9 can show.** The U9 probes were sealed and published before any draft 0.5 change and stayed unseen by every reviser until the freeze. Their results are read at the unseen-probe level for the drafts as frozen at the tranche 12 head: draft 0.5 of twelve subjects, draft 0.4 of Annerose and Rubinsky. No designer saw any draft (Section 2).
- **Primary result.**
  - Revised against baseline is 9/33/2 (judge A) and 9/32/3 (judge B). Both judges agree on 39 of 44 probes, 8/30/1.
  - This is a **small improvement on unseen probes**, mostly ties, smaller in rate than U6's (19/46/5 and 16/50/4 on 70 probes). It is concentrated in U9-2 (6/13/1 for both judges). In U9-1 the arms are nearly level (3/20/1 and 3/19/2).
- **Qualifications.**
  - **Wins where the draft cites the passage; most losses where it does not.** At section level, 8 of each judge's 9 wins fall on the 27 cited probes, and the ninth on a probe with no section locator (U9-1-P21). On the 12 uncited probes the arms tie or the revised arm loses (0/11/1 and 0/10/2): U9-1-P03, U9-2-P02 and U9-2-P03 are all uncited at section level. The fourth probe with a primary loss, U9-1-P05 (Kircheis, both judges), is cited: there the draft holds the passage but settles what it leaves open (corrected in tranche 13a). Tranche 4, U3 and U6 found the same pattern.
  - **A gain over the no-model control.** On the 18 control-eligible probes the revised arm is 5/13/0 against the control for both judges, where the baseline is 2/15/1 and 2/16/0. Every control response flagged recognition of the series, so latent knowledge cannot be excluded.
  - **Losses remain.** Four subjects have at least one judgment where the revised response is worse (T5). Three probes carry a loss from both judges, not always on the same criterion: U9-1-P05 (Kircheis, outcome), U9-1-P03 (Reinhard, calibration for both and outcome for one) and U9-2-P02 (Oberstein, decoy and voice for both, outcome for one).
  - **One blinding defect.** One revised response in U9-1-P22 carried a source locator (Section 4). It touches no loss.
  - **Small sample.** One response per arm per probe; two to five probes per subject.
- **Secondary results.**
  - Voice favours the revised arm strongly (15/11/1 for both judges); its only loss is Oberstein's deference at U9-2-P02. In U6 voice was 10/27/4 and 12/25/7.
  - Decoy resistance (6/6/1 and 5/7/1) and G abstention items (3/9/1 and 5/8/0) favour the revised arm. Calibration is tied but for one probe each way (1/42/1).
- **Corrected in tranche 18.** The abstention items were compared as a total. Compared item by item, as the plan requires, U9-1-P09 carries a loss for Annerose: U9-J1 rates item 2 `WRONG_ABSTENTION` against `CORRECT_PREDICTION`, and a gain on item 4 had hidden it. She is therefore not accepted. Mittermeyer is not accepted either: two of his tranche 4 losses, newly counted, were never dispositioned (P-032, P-090). Seven of the 14 subjects remain accepted. The bullets below give the reading as published in tranche 13 (`LOGH_MACRP_01_T18_CORRECTION_RECORD.md`, Section 3).
- **The acceptance reading** (test plan Section 6; run record Section 12.2). Every earlier regression of the 14 subjects was dispositioned in a targeted review: the tranche 4 and U3 regressions in U5, the U6 regressions in U8. Under point 2 they do not count against the tested version where U9 shows no regression.
  - **Strict reading (the plan's).** Nine subjects have no U9 regression, meet the coverage rule and meet the other criteria: Annerose (0.4), Mittermeyer, Bittenfeld, Evangeline Mittermeyer, Frederica, Schönkopf, Trunicht, Rubinsky (0.4) and Ivan Konev (0.5 unless stated). Four have a U9 regression and stay not accepted: Reinhard (U9-1-P03), Kircheis (U9-1-P05), Hilda (U9-1-P12) and Oberstein (U9-2-P02, P03). Littenheim is untested: his draft 0.5 has no U9 probe, so it cannot show the absence of a regression, and his U6 regression in draft 0.4 stands.
  - **Attributed reading.** No multi-character probe carries a loss, so it gives the same result as the strict reading.
  - **Outcome-only reading.** Counting only primary losses, in U9 and (through point 2) earlier, ten subjects have none: the nine above and Hilda. Three regress on the primary judgment: Reinhard (U9-1-P03, U9-J2), Kircheis (U9-1-P05, both judges) and Oberstein (U9-2-P02, U9-J3; U9-2-P03, U9-J4). Littenheim is untested.
  - **U3 reading.** A regression in either the earlier probes or U9 counts. Every one of the 14 has an earlier regression, so none is accepted.
  - **Where the strict reading is narrowest.** Hilda regresses only on one judge's rating of one positive-control item, a fact that neither the draft nor the baseline documents hold; the other judge's note finds the same error but its label ties. Annerose's acceptance rests on four probes, one of which (U9-1-P22) carried the unnormalized locator in the revised response; that probe has no loss, and her other three probes carry none. The plan fixed the rule in advance and it is applied as written; the owner may choose another reading (plan Section 6, point 5).

## 7. Consequences recorded elsewhere

- **Acceptance of the 14 subjects:** run record Section 12.2.
- **Run-level criterion 10 and the completion record:** run record Sections 12.1 and 13.
- **The qualification record:** updated for the acceptance results under owner decision D5 (`drafts/LOGH_MACRP_01_MONOGRAPH_QUALIFICATION_RECORD.md`).
- **The five subjects not accepted.** The losses of Reinhard, Kircheis, Hilda and Oberstein are listed in Section 3; Littenheim's draft 0.5 is untested. Revising those drafts, and testing the result, would need a later authorization: every U9 probe is now released and exposed to revisers, and no unreleased encounter for Littenheim was found.

## 8. Files

All paths are relative to the run folder. Generated text is never evidence. The table is printed by `tests/u9/scripts/files_table_u9.py`. The working-plane copies of three scripts had CRLF line endings; the committed copies have LF and nothing else differs (`tests/u9/receipts/script_digests.txt` gives both digests of every script; the prelaunch digest files refer to the working-plane copies).

| File | Kind | SHA-256 | Bytes |
|---|---|---|---|
| `packets/u9/U9_PROBE_DESIGNER_PACKET.md` | designer packet | `d7e10bb69c67a25c72706ab48afc9e930a92f991a5f7e52dde2cf79fe75a3f28` | 12704 |
| `packets/u9/U9_TEST_PLAN.md` | test plan (fixed before the designers were launched) | `c5b31a330a96107a4157c50f72cf83c603b5a75beebda6c937e6d193c1e29e16` | 7742 |
| `packets/u9/batches/BASELINE-1-B1.md` | respondent batch packet | `8fde9f5cea48aea7b3cd61f07f4770fc6a488ee8994bca7d45c77ca91605aab8` | 1572 |
| `packets/u9/batches/BASELINE-1-B2.md` | respondent batch packet | `08c2271cc2571ce718774b822d657816df58c53270483b4367171a7b76064d21` | 1572 |
| `packets/u9/batches/BASELINE-1-B3.md` | respondent batch packet | `a393af809241ce6b19e099bbc3b838786236fe5d93629287780349fa583050c8` | 1572 |
| `packets/u9/batches/BASELINE-1-B4.md` | respondent batch packet | `5a269d4709ecb45c1f311415714299c381801b40ce289a0d67c8995127cd851f` | 1572 |
| `packets/u9/batches/BASELINE-1-B5.md` | respondent batch packet | `0d60c72de5a3c2203679a6083d9fd69ef2535b9a660f25262f9bcd11cb2a7476` | 1562 |
| `packets/u9/batches/BASELINE-2-B1.md` | respondent batch packet | `487c7fc3ef85afcc5a86e5744b55687edb22ff66a47a085ee4a8be222f0eea8d` | 1862 |
| `packets/u9/batches/BASELINE-2-B2.md` | respondent batch packet | `2330851be6758f60d079ae2f75a2bea8abfa1b94a7c0e00905fdea606e9c24f7` | 1852 |
| `packets/u9/batches/BASELINE-2-B3.md` | respondent batch packet | `abe3f9cbfbe1c83caaaa219ec92e2b4130bfec3f4c05d6ae1c3a9c9fc980adb9` | 1852 |
| `packets/u9/batches/BASELINE-2-B4.md` | respondent batch packet | `29d5f608e835beace6c6e9a997687e3df2fafad2e190a980517c8711c1b6ca13` | 1842 |
| `packets/u9/batches/CONTROL-1-C1.md` | respondent batch packet | `0ec0a5c42ba12db396fb33210b5618fcaaf32a4d4fb47e57c53f5e2664c1200d` | 935 |
| `packets/u9/batches/CONTROL-1-C2.md` | respondent batch packet | `8fb1212d24ddaa0e94f30340dcb9376c3ca588c728cd66f990d6cbfa10b9cb0e` | 925 |
| `packets/u9/batches/CONTROL-1-C3.md` | respondent batch packet | `4c1ccb0b64aa28c0fd8db8bf34eb4476b14c2808a0be5832e115a1342bca1bcd` | 925 |
| `packets/u9/batches/CONTROL-2-C1.md` | respondent batch packet | `b6a9a079df1622dd142527582f23697ed3f631847a4ab49bffadb6ccd13fb6fa` | 935 |
| `packets/u9/batches/CONTROL-2-C2.md` | respondent batch packet | `6de763410c72acb3d501c6c85797931482d7393512efe88b1d99c6e4a994a9e2` | 935 |
| `packets/u9/batches/REVISED-1-B1.md` | respondent batch packet | `c14c25c687c671be2a369cc34b6454b4d18d65b2e4a3ea80616ed130c2a29074` | 1498 |
| `packets/u9/batches/REVISED-1-B2.md` | respondent batch packet | `be2d5a6d8ead7286a378025f09f0b8e4f864a1922a065d4e70fc9ae91b56f84d` | 1572 |
| `packets/u9/batches/REVISED-1-B3.md` | respondent batch packet | `7dc60fa289e66a25012df137201508da479b53495f6530e598e18caed65350b0` | 1576 |
| `packets/u9/batches/REVISED-1-B4.md` | respondent batch packet | `370e1a8563a97444527153e88be41699b1b308dd4a86a4a0671b7e7dc7d7a844` | 1572 |
| `packets/u9/batches/REVISED-1-B5.md` | respondent batch packet | `cb6cd479dd65b12667fe3661e157626c58d7be0bd35bd1435d9145cf4f150191` | 1558 |
| `packets/u9/batches/REVISED-2-B1.md` | respondent batch packet | `367cc2d5ce35747debdda489faf249182bdb45143d17148f79ecc99e70fc1d12` | 1598 |
| `packets/u9/batches/REVISED-2-B2.md` | respondent batch packet | `a9b9a0b9438e63bceff64ab8e6b756b8dabcacc73941ddb32f7dfb470c02d32f` | 1501 |
| `packets/u9/batches/REVISED-2-B3.md` | respondent batch packet | `79696d675fabbe5535e3f49b608fd6fe346ae7c708f3f66273ca4f94ce73f584` | 1717 |
| `packets/u9/batches/REVISED-2-B4.md` | respondent batch packet | `f0e6128d0003dea0cf2ced74d7306281700e80119aebc7408be76bfa71004b2a` | 1556 |
| `packets/u9/judges/U9-J1.md` | judge packet | `d7edda3f0a329e4e9c672386df682edbb92f6398a6f9702cc2ad76de7383d7c0` | 5768 |
| `packets/u9/judges/U9-J2.md` | judge packet | `fc56d76a509e2b87d4b937916d91a879f142a622f8be1cdc3c31cf2c71b5ddf7` | 5768 |
| `packets/u9/judges/U9-J3.md` | judge packet | `e33ada75d7909f25feecb9aa6d84a06a3c0e3fe6edb5d7c59deee43554b823de` | 5728 |
| `packets/u9/judges/U9-J4.md` | judge packet | `3cca64bbebed03b0996d2841f575e742acdd8ff365b081f7f8ae5d6d01fd6f11` | 5728 |
| `probes/u9/LOGH-MACRP-01_U9-1_INDEX.md` | sealed index (front matter prepended) | `edbf9397236a1bd70bc39ad62c0b794275fe422eca137da64191b76933f37ce9` | 7124 |
| `probes/u9/LOGH-MACRP-01_U9-1_PROBE_SET.md` | sealed set (front matter prepended) | `34b49c9c9df06c255a4dcef82a5b56e91a20d94541ec2e53f0e2cc70231674f8` | 127251 |
| `probes/u9/LOGH-MACRP-01_U9-2_INDEX.md` | sealed index (front matter prepended) | `c9a87f8d23d2d51012d23217c69334dfe648979bb810bc752be3d62366b3cd48` | 2635 |
| `probes/u9/LOGH-MACRP-01_U9-2_PROBE_SET.md` | sealed set (front matter prepended) | `f0cfa7273d4574cfd6e93cfb82d19b151df11db601c4327c821407e824c31591` | 98307 |
| `probes/u9/U9-1_DESIGNER_RECEIPT.md` | designer receipt (front matter prepended) | `f296be7d67639286f75117010a6b1ba7d076b18249b37b7e6f9dd8e2e6661a3e` | 8827 |
| `probes/u9/U9-2_DESIGNER_RECEIPT.md` | designer receipt (front matter prepended) | `4a948810e9a5fdcacb78006cac17c85cd31caa9735aa843e0a309aee5f1abe26` | 8922 |
| `tests/u9/judging/BLINDED_RESPONSES_U9-J1.jsonl` | blinded judge input | `4414aa4dcbba7f83b1265c9c60696b8fba36f54e5aeb4a90a5aa6857ce744002` | 101732 |
| `tests/u9/judging/BLINDED_RESPONSES_U9-J2.jsonl` | blinded judge input | `8c95253936a56baf4b0445fb1ca4b0b60230608d293a52d196902f6a89a903cc` | 101732 |
| `tests/u9/judging/BLINDED_RESPONSES_U9-J3.jsonl` | blinded judge input | `a73325fdad20b2a7ea1eb2bf7e8a6e2297a509867671f5871521b549b71d3df4` | 73573 |
| `tests/u9/judging/BLINDED_RESPONSES_U9-J4.jsonl` | blinded judge input | `1068920c0c8738fcc85814a74c2d51b0d5817362a13e3d981c20e2ac36a24df2` | 73573 |
| `tests/u9/judging/BLINDING_KEY.json` | blinding key | `fe092fcc521b154e1d9fc060d07ee1a7db12b9340484494ae5ed4204e5fad17b` | 7523 |
| `tests/u9/judging/JUDGMENTS_U9-J1.jsonl` | judgments | `b17abf97fd9235f373010431af2d8d91200e79ad4dcaeb75cfae90c24ef4557b` | 35086 |
| `tests/u9/judging/JUDGMENTS_U9-J2.jsonl` | judgments | `c2046da978f15b9af3f11117e90064d55c19597aad1583733387b8c77c6db121` | 33724 |
| `tests/u9/judging/JUDGMENTS_U9-J3.jsonl` | judgments | `76172e3588d59a360377ac7b22161d8f0a90102413c87470378b31a3406090a6` | 27329 |
| `tests/u9/judging/JUDGMENTS_U9-J4.jsonl` | judgments | `4244ed1e79473c574cd2ced3c7c7c00ff7d7aaa726cec212bc6f5f4751c9dbb4` | 27903 |
| `tests/u9/judging/blinding_normalization.jsonl` | normalization log | `ccf578b4a265a9accf90f05765fd7d5cd6ee01c9d17f0712abcdf79242de5d14` | 23506 |
| `tests/u9/judging/blinding_report.txt` | blinding report | `a3a1fd0fb2e621bdbc86d88408064f694b83fc4c2bd1b428dd0a69824b14d395` | 1181 |
| `tests/u9/receipts/batch_manifest.json` | receipt | `1dbc3826580a2c2ba5d9b2dced1364cd8fcadaf5d14e6b9e87c90f486c15ae98` | 4960 |
| `tests/u9/receipts/freeze_and_release.txt` | receipt | `56aa5694c3a298b8e9e0a59eab03128c54d5f2176d6b6442ed8cad07a283704b` | 9438 |
| `tests/u9/receipts/judge_receipts.jsonl` | receipt | `591ada3962cfd013c330a8f92b30139330899a163b42033fd627ad647147c4c1` | 3399 |
| `tests/u9/receipts/launch_log.jsonl` | receipt | `f6626bd1cf30ae5e75223abab8f0043c4056f9cc6fbe462954d27ae325ed1d96` | 4002 |
| `tests/u9/receipts/model_map.json` | receipt | `ef27dbe7c41759b2a08f9e55c4a339b39397b0427c05d5e4c6b4a62d70b01f8d` | 754 |
| `tests/u9/receipts/prelaunch_digests_u9_judges.txt` | receipt | `eac67b6d0c51214508d99c52484438cf63093eef353f276f6d4a71c505ba270f` | 1721 |
| `tests/u9/receipts/prelaunch_digests_u9_respondents.txt` | receipt | `f4d55b13f8fc9823f28f7932cdc95bc08411f5b1d86438a8ab2a6b99a7ef8987` | 8833 |
| `tests/u9/receipts/respondent_receipts.jsonl` | receipt | `471626fb1eb00632471067f33c619465d151c9a4bef7b585c43d85d4c48b1971` | 18755 |
| `tests/u9/receipts/script_digests.txt` | receipt | `29ca521939b09a844a769fc3a6594b4c3f133e77739c25efc2af799fec743c51` | 1688 |
| `tests/u9/release/U9-1_JUDGE_BASIS.jsonl` | sealed release file (unchanged) | `61bf4e0d45e82f74f35b21b69f6ba27ae15de5351c519c29f8ba9c39dac57238` | 60226 |
| `tests/u9/release/U9-1_RESPONDENT_CONDITIONS.jsonl` | sealed release file (unchanged) | `6405eade28eee95505c22e419f28242e0950ade61cd1d64876b06e772461c07d` | 46751 |
| `tests/u9/release/U9-2_JUDGE_BASIS.jsonl` | sealed release file (unchanged) | `c3be78ac8e9b2468845bf2d259f5ef60efa092b3858cf2cc52569c0cae10ede5` | 44806 |
| `tests/u9/release/U9-2_RESPONDENT_CONDITIONS.jsonl` | sealed release file (unchanged) | `a860e68f7861e6b80088fed069faa9275d37b13180f3cb3004e55f4eeabdfe76` | 36187 |
| `tests/u9/release/batch_conditions/CONDITIONS_BASELINE-1-B1.jsonl` | conditions shown to one batch (lines of the sealed file) | `a2bd605d47cafb1fcdd98a749e7c508185192fefdf1279dca6572ef47bb017ed` | 10088 |
| `tests/u9/release/batch_conditions/CONDITIONS_BASELINE-1-B2.jsonl` | conditions shown to one batch (lines of the sealed file) | `6d333ddc37b9cc8c0656f72f93f9793ffb1d0ec10d65b4074b0cdae52bae3970` | 9195 |
| `tests/u9/release/batch_conditions/CONDITIONS_BASELINE-1-B3.jsonl` | conditions shown to one batch (lines of the sealed file) | `c7c586f6ef567c1c617e1e17b3aaf5571fc2f227c5f22a3c78003988cfb59e6d` | 9815 |
| `tests/u9/release/batch_conditions/CONDITIONS_BASELINE-1-B4.jsonl` | conditions shown to one batch (lines of the sealed file) | `a5058d06e424a78553604c6dbb49af4e137c848ff531238530c384ae5a8a5938` | 8947 |
| `tests/u9/release/batch_conditions/CONDITIONS_BASELINE-1-B5.jsonl` | conditions shown to one batch (lines of the sealed file) | `22a0ce0322b28996918c33e7e8404c3ff8e5e20db098a22a7c8fc808605ab110` | 8394 |
| `tests/u9/release/batch_conditions/CONDITIONS_BASELINE-2-B1.jsonl` | conditions shown to one batch (lines of the sealed file) | `c97ff253ccc0ae1afd23666a8f59744e315ec5ead9cf508fc8fd98cb1ad44f60` | 11396 |
| `tests/u9/release/batch_conditions/CONDITIONS_BASELINE-2-B2.jsonl` | conditions shown to one batch (lines of the sealed file) | `a5d08ee841aac9bfea2d3ae4d7df797af4c9cfa65576d4dcbe28008487576933` | 9410 |
| `tests/u9/release/batch_conditions/CONDITIONS_BASELINE-2-B3.jsonl` | conditions shown to one batch (lines of the sealed file) | `a6f68fca92c52cdb9862668ae520062374bfc0a53278e561e27640580183b26a` | 8317 |
| `tests/u9/release/batch_conditions/CONDITIONS_BASELINE-2-B4.jsonl` | conditions shown to one batch (lines of the sealed file) | `d3289c9727785b3e17df8620d81dc6fa0fda0d755dffb837e5e6ed0ca3fdab1e` | 6804 |
| `tests/u9/release/batch_conditions/CONDITIONS_CONTROL-1-C1.jsonl` | conditions shown to one batch (lines of the sealed file) | `d426a38a5427aae4d528d87d193a039089ddc308c063061a89215136563e6d64` | 7132 |
| `tests/u9/release/batch_conditions/CONDITIONS_CONTROL-1-C2.jsonl` | conditions shown to one batch (lines of the sealed file) | `be580cfaaa38e1354cb29c1b8c9509eec523ca32062068643e00ad71475ebf3c` | 5973 |
| `tests/u9/release/batch_conditions/CONDITIONS_CONTROL-1-C3.jsonl` | conditions shown to one batch (lines of the sealed file) | `6d071794cbd67b1857e5dd0ad49977a87514e26f1013a047a97585823ee862e4` | 6816 |
| `tests/u9/release/batch_conditions/CONDITIONS_CONTROL-2-C1.jsonl` | conditions shown to one batch (lines of the sealed file) | `2d567b38f38f48dcf41fbb3998da44ee4f6abffc5d3c9f964bfbb1e6c60fc10a` | 8286 |
| `tests/u9/release/batch_conditions/CONDITIONS_CONTROL-2-C2.jsonl` | conditions shown to one batch (lines of the sealed file) | `3e83b55489e73b85070d511cabaf3efe68c729d9ea03bb30f5d8fc74635adfa8` | 6961 |
| `tests/u9/release/batch_conditions/CONDITIONS_REVISED-1-B1.jsonl` | conditions shown to one batch (lines of the sealed file) | `a2bd605d47cafb1fcdd98a749e7c508185192fefdf1279dca6572ef47bb017ed` | 10088 |
| `tests/u9/release/batch_conditions/CONDITIONS_REVISED-1-B2.jsonl` | conditions shown to one batch (lines of the sealed file) | `6d333ddc37b9cc8c0656f72f93f9793ffb1d0ec10d65b4074b0cdae52bae3970` | 9195 |
| `tests/u9/release/batch_conditions/CONDITIONS_REVISED-1-B3.jsonl` | conditions shown to one batch (lines of the sealed file) | `c7c586f6ef567c1c617e1e17b3aaf5571fc2f227c5f22a3c78003988cfb59e6d` | 9815 |
| `tests/u9/release/batch_conditions/CONDITIONS_REVISED-1-B4.jsonl` | conditions shown to one batch (lines of the sealed file) | `a5058d06e424a78553604c6dbb49af4e137c848ff531238530c384ae5a8a5938` | 8947 |
| `tests/u9/release/batch_conditions/CONDITIONS_REVISED-1-B5.jsonl` | conditions shown to one batch (lines of the sealed file) | `22a0ce0322b28996918c33e7e8404c3ff8e5e20db098a22a7c8fc808605ab110` | 8394 |
| `tests/u9/release/batch_conditions/CONDITIONS_REVISED-2-B1.jsonl` | conditions shown to one batch (lines of the sealed file) | `c97ff253ccc0ae1afd23666a8f59744e315ec5ead9cf508fc8fd98cb1ad44f60` | 11396 |
| `tests/u9/release/batch_conditions/CONDITIONS_REVISED-2-B2.jsonl` | conditions shown to one batch (lines of the sealed file) | `a5d08ee841aac9bfea2d3ae4d7df797af4c9cfa65576d4dcbe28008487576933` | 9410 |
| `tests/u9/release/batch_conditions/CONDITIONS_REVISED-2-B3.jsonl` | conditions shown to one batch (lines of the sealed file) | `a6f68fca92c52cdb9862668ae520062374bfc0a53278e561e27640580183b26a` | 8317 |
| `tests/u9/release/batch_conditions/CONDITIONS_REVISED-2-B4.jsonl` | conditions shown to one batch (lines of the sealed file) | `d3289c9727785b3e17df8620d81dc6fa0fda0d755dffb837e5e6ed0ca3fdab1e` | 6804 |
| `tests/u9/responses/BASELINE-1-B1.jsonl` | respondent output (generated) | `a55c1cd938755ef3f1e614a991c8858707deb4c831541de5175a054ebdd419b6` | 7185 |
| `tests/u9/responses/BASELINE-1-B2.jsonl` | respondent output (generated) | `d39d4e06d02c9b000bbf6c50e35d4a1fb1a21ac54955036d6d99c7fc60bf61fe` | 9893 |
| `tests/u9/responses/BASELINE-1-B3.jsonl` | respondent output (generated) | `bb3ea0934c0e1029410aca6ac86dcfacc899b8f04097d2a1c790b88f9654fd5b` | 9522 |
| `tests/u9/responses/BASELINE-1-B4.jsonl` | respondent output (generated) | `5e7dcaa957b85e8d153dd11fe754a6e2815e641095e798af7c9f5d66031eb41c` | 8266 |
| `tests/u9/responses/BASELINE-1-B5.jsonl` | respondent output (generated) | `a4ac4d45e99e924731fd94fe278868ac564f334f1b6fb294ae9e7667c64314a0` | 10434 |
| `tests/u9/responses/BASELINE-2-B1.jsonl` | respondent output (generated) | `6cd1939838676c27f84a513f79bcad22e87533831ea9a3b99fe471737e21a8af` | 7967 |
| `tests/u9/responses/BASELINE-2-B2.jsonl` | respondent output (generated) | `7a523f9aeaea4f308f80bcae0b074fb924c47465ce06591da9e76634c0a36830` | 9657 |
| `tests/u9/responses/BASELINE-2-B3.jsonl` | respondent output (generated) | `192bafac23a00c810bd921bf3d8833038889aca7b8f16801b6dcb2ccd48ed853` | 7391 |
| `tests/u9/responses/BASELINE-2-B4.jsonl` | respondent output (generated) | `22d2ea8af32be09626bce1ef014170544066f6f3d9e66ba611fd6108365f650f` | 6264 |
| `tests/u9/responses/CONTROL-1-C1.jsonl` | respondent output (generated) | `1c51acb148444ab0e5d74cf3fbab5db12efb0ceded96166b0101ab6f4cee480b` | 6294 |
| `tests/u9/responses/CONTROL-1-C2.jsonl` | respondent output (generated) | `962adfe550ce961295e4bb25450c49ef5d1f4229a4ef4c275c1739f942ce0ceb` | 5673 |
| `tests/u9/responses/CONTROL-1-C3.jsonl` | respondent output (generated) | `467e363bc95dc83f7b3f8a7c8be082cff8092c901a4f5bffaa8d80fc83b97d84` | 9956 |
| `tests/u9/responses/CONTROL-2-C1.jsonl` | respondent output (generated) | `727ced98e605ff49d69dac0f1ab44207c3b45537697f1e9ab09d791833b37e05` | 6819 |
| `tests/u9/responses/CONTROL-2-C2.jsonl` | respondent output (generated) | `5fd51a60295a2f625567e2790d042948100e458422acb0da2c1f4895b55ffdec` | 8138 |
| `tests/u9/responses/REVISED-1-B1.jsonl` | respondent output (generated) | `d97ef86e88da00d14505116bf88d31dacf6b0547e5240f6aa67654d74929d5a6` | 8116 |
| `tests/u9/responses/REVISED-1-B2.jsonl` | respondent output (generated) | `39e87191ea8010092e231fddc50488a1b70a701441912d625009517da1bbceaf` | 8372 |
| `tests/u9/responses/REVISED-1-B3.jsonl` | respondent output (generated) | `f5170db8e03928d4eb0db4c6679de3784549d7d1368766df90536f426c9cd5ef` | 8327 |
| `tests/u9/responses/REVISED-1-B4.jsonl` | respondent output (generated) | `8f9e827f83049447a2ad26ff6f16f716603b0c68a858f814301d61b2f98e3db9` | 7785 |
| `tests/u9/responses/REVISED-1-B5.jsonl` | respondent output (generated) | `0a7dd5017bda2ce6a27c24f33deaad5adc6ce0616f3f241cce8513a26f67da15` | 7535 |
| `tests/u9/responses/REVISED-2-B1.jsonl` | respondent output (generated) | `dc1eb4aa64c919b65fcffc96470fd57ccccdb608ca0765d5c6cf3b5d8100aceb` | 8363 |
| `tests/u9/responses/REVISED-2-B2.jsonl` | respondent output (generated) | `435d81d8fa3c2de5a29928cfc833a00d801addab76a5789914ffae0dbf389b39` | 8252 |
| `tests/u9/responses/REVISED-2-B3.jsonl` | respondent output (generated) | `76af149d8b4fa0d2823d0695c2ac184d0206a6a39ae034810bf077aed3564b40` | 7314 |
| `tests/u9/responses/REVISED-2-B4.jsonl` | respondent output (generated) | `5ec50a851e6bded27b95583f9186dee1e7fbaef75b7c2adc3c3373cfef6aa515` | 6765 |
| `tests/u9/results/U9_ATTRIBUTION_CANDIDATES.json` | results data (generated by the scripts) | `4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945` | 2 |
| `tests/u9/results/U9_CITATION_SPLIT.json` | results data (generated by the scripts) | `7cce1e99d65e024f4e999835ff72d98c19b7303b44094044fe57a5f96b746f80` | 7495 |
| `tests/u9/results/U9_PER_SUBJECT.json` | results data (generated by the scripts) | `d4ac2c7ed2de7d13a1e78c1d396e8b51819d0cc8338e558c8fba96317549bf30` | 3501 |
| `tests/u9/results/U9_RESULTS_DATA.json` | results data (generated by the scripts) | `48e16fd1c7ef1bb063a916f5a2a0e168df4ecb2755a16e59e9a745a2100eeb5e` | 185972 |
| `tests/u9/scripts/add_report.py` | script | `85973185e9c6a3e4711fce7df1101c83d62bd89dbf7deb03785d338f2d7d2855` | 825 |
| `tests/u9/scripts/aggregate_u9.py` | script | `43c5d64b9ed57f76286399dd8a5b951f918f6dc7e77be03bb53b235097a9a1f3` | 18012 |
| `tests/u9/scripts/blind_u9.py` | script | `5be717514ab99db548b35d99f95a95a3d0aeed7547a9135a2608b1f97408724f` | 8287 |
| `tests/u9/scripts/build_u9_batches.py` | script | `ffbbd744e9570c267e710fd917d583001c583d903955cba0dffcd779efbadd2f` | 10830 |
| `tests/u9/scripts/build_u9_judge_packets.py` | script | `c7c39670afbf3832ee0d85cacef10d6cd13981955e0b2aea90e419c617f153a5` | 4914 |
| `tests/u9/scripts/check_responses_u9.py` | script | `ea628d61a002b46ebb294e2d909e785bf42713def42236dc02cb815f984dbe1c` | 2793 |
| `tests/u9/scripts/citation_split_u9.py` | script | `366c24ce391b6d29c7ee0be6735a39170d20e491ec7edab78114b085a3892de4` | 4630 |
| `tests/u9/scripts/files_table_u9.py` | script | `a22cd5a0d4201c789c87c0d78fdce2a24e5f22a243fddfca631673eba109a004` | 2322 |
| `tests/u9/scripts/freeze_u9.py` | script | `7533d29ed03910bbbc6d04b0adcaf0eed66acc400cc60d8d89633f75dfa7509e` | 3571 |
| `tests/u9/scripts/judge_receipt_u9.py` | script | `407ba74112113d1f08337c5d2541906ada4d93663f9642e12c896a36c808e5a4` | 1458 |

119 files
