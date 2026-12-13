---
title: "LOGH MACRP-01 U3 results record (fresh sealed probe set)"
artifact_id: "LOGH-MACRP-01-U3-RESULTS-RECORD"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: U3 results record

This record holds the results of the fresh sealed probe set U3 (run record Section 10, "Fresh sealed probe set U3"). U3 tests the ten subjects for which the earlier probe set was sealed after revision began (protocol Section 10.4). This record is operational provenance only. The respondents' answers in `tests/u3/responses/` are generated text written under test conditions: they are never source evidence, and nothing in them describes a character.

**What was tested.** The ten subjects' drafts as frozen at the tranche 6 head `d8f573df40f9db94123a4ac77c60a1e336b68892`, before release:

| Draft | Version | SHA-256 at the freeze |
|---|---|---|
| `LOGH_MACRP_01_MODEL_REINHARD.md` | 0.2 | `45d67afeda6d46d14277b50d9abf7ed9c4eca3e8334b5766394ee37e78fd144d` |
| `LOGH_MACRP_01_MODEL_KESSLER.md` | 0.1 | `3390e2caf22c533d66efd906ef0c7e54a3ef0eb52b598f9395619fbd490028fa` |
| `LOGH_MACRP_01_COMPACT_KEMPF.md` | 0.1 | `8da1c76514a4bed8fb3ceb42e21ebff691a47446fc9bf75485717892dabab3a1` |
| `LOGH_MACRP_01_COMPACT_LUTZ.md` | 0.1 | `b772708e06537184a6d7066e7ab5a8a4aff415623b6d1747f87edb36bd3ac1f2` |
| `LOGH_MACRP_01_COMPACT_FRANZ_MARIENDORF.md` | 0.1 | `d28271f8bd2fff6d8e2487330c297077883afca01cb86fb02ce033be2d427443` |
| `LOGH_MACRP_01_COMPACT_FAHRENHEIT.md` | 0.3 | `a89bf4d1b577de452b95070e0f5bce0fee6282df1bfb640de4ff6cfaa3ad30bb` |
| `LOGH_MACRP_01_COMPACT_LICHTENLADE.md` | 0.3 | `6fbf177a7f53bd4c29fd7e0553865d00a073bc9ee64f089b2b0bb1d330de7ac4` |
| `LOGH_MACRP_01_COMPACT_EVANGELINE.md` | 0.3 | `0086bb3f30f255460d26d7f08befb0d53fc34864cd616c0ef881c2a50074645e` |
| `LOGH_MACRP_01_COMPACT_LITTENHEIM.md` | 0.3 | `aa24ae80835da765bc16fb3fc3eeda86e559c87ca513632a0eefae0bd66defdf` |
| `LOGH_MACRP_01_COMPACT_ERWIN_JOSEF.md` | 0.3 | `ec1074437eb04a0f2250c97d86b1b509de7368c6c8581f42547d18604937723d` |

The files given to respondents were copied from that commit and are byte-identical to these digests (`tests/u3/receipts/freeze_and_release.txt`). No probe named a character outside the ten. No draft has changed since the freeze, so these results describe the drafts as they now stand.

## 1. Design as run

The design is the one fixed before release in `packets/u3/U3_TEST_PLAN.md`. Its SHA-256 (`0036a204cd26cdaac37bd58e01a800be7fff7a0395cbee91039798dc90b26e10`) was recorded at 2026-12-06T12:29:20Z, before the principal opened any sealed file (`tests/u3/receipts/plan_prerelease.txt`). The Stage 4 procedure of tranche 4 applies (`tests/LOGH_MACRP_01_TEST_RESULTS_RECORD.md`, Section 1), with one change: two judges per probe.

**Probes.**
- **Run:** all 28 sealed probes: A 4, C 1, E 10, F 3 and G 10.
- **Sealed sources:** `probes/u3/LOGH-MACRP-01_U3_PROBE_SET.md` and the index and designer receipt beside it. Each has front matter prepended to the sealed bytes.
- **Release check:** before release, the principal re-computed all five sealed digests. They match the values published in tranche 5 (run record Section 10).
- **Administration:** from the designer's two JSONL files, committed unchanged in `tests/u3/release/`. Each batch's respondent saw only its own probes' lines (`tests/u3/release/batch_conditions/`).
- **Exclusion groups:** U3-X01 to U3-X11. No context held two members of a group.

**Arms and contexts.**

| Arm | Reference material | Contexts (probes) |
|---|---|---|
| Revised | The frozen draft of each character the probe names, listed per probe | REVISED-B1 (8), REVISED-B2 (9), REVISED-B3 (8), REVISED-F (3: the Reinhard model only) |
| Baseline | Frozen baseline documents 02, 04, 05 and 13, searched by name. The digests were checked against the frozen release | BASELINE-B1 (8), BASELINE-B2 (9), BASELINE-B3 (8), BASELINE-F (3: document 02 only) |
| Control | None: the character's name and the conditions only | CONTROL-1 (U3-P01, P02, P09, P14), CONTROL-2 (U3-P03) |

Every A and C probe is control-eligible. Every context was a fresh subagent context and saw only its own arm's material. No context saw the source text, the judging basis or another arm's output. Batch packets: `packets/u3/batches/`.

**Respondents.**
- **Model:** launched with the Sonnet model setting at medium reasoning effort, as in tranche 4. All ten self-report Sonnet 5.5.
- **Effort:** none could observe its reasoning setting with certainty. Six said their context indicated low effort. The principal cannot verify the effective setting. The same launch setting applied to every arm.
- **Limits:** `packets/testing/RESPONDENT_COMMON.md` (tranche 4) governed unchanged: at most 220 words per probe.
- **Replication:** one response per arm per probe.

**Blinding.**
- **Rules:** those of the tranche 4 script, applied by `tests/u3/scripts/blind_u3.py`. Each judge got its own shuffle with a recorded random seed (`tests/u3/judging/BLINDING_KEY.json`).
- **Substitutions:** 160 in all, 79 in revised answers and 81 in baseline answers. Each is logged (`tests/u3/judging/blinding_normalization.jsonl`).
  - Revised answers mostly named "the model" or gave locators and rule IDs.
  - Baseline answers mostly named "the essays" or "the document".
- **Exemption:** in U3-P04, "the document" is the scenario's own word and was left (`tests/u3/judging/scenario_words.json`).
- **Residual scan:** no reference term remained in any judge file (`tests/u3/judging/blinding_report.txt`).

**Judges.**
- **Design:** U3-J1 and U3-J2 each judged all 28 probes and all 61 responses, in separate contexts. Neither saw the other's output.
- **Model:** launched with the Opus model setting at high reasoning effort, as in tranche 4. Both self-report Opus 5.5. U3-J1 could not observe its setting. U3-J2 wrote that it "appears to be low"; the principal cannot verify this.
- **Packets:** `packets/testing/JUDGE_COMMON.md` (tranche 4) governed. The batch files (`packets/u3/judges/`) name the U3 inputs and add the conventions for multi-item G probes:
  - `abstention` is given per item and judges only whether the response predicted or abstained where it should;
  - `outcome` judges the content of the prediction items together;
  - `NO_GROUND_TRUTH` items are judged under `ngt` only.
- **Inputs:** the sealed basis, the respondent conditions, the blinded responses and the Japanese source.

**Scoring.**
- **Counts:** counts only, by `tests/u3/scripts/aggregate_u3.py`, with the ordinals of tranche 4.
- **Agreement:** each judge's W/T/L is reported separately, with the count where both agree.
- **Exclusions:** a probe whose basis the principal confirms wrong is reported apart (Section 4).

## 2. Exposure (stratum `U3_SEALED`)

- **Probe exposure.** `SEALED_FROM_REVISERS`.
  - A new designer context wrote and sealed the set. It saw the source, the baseline and the released probe sets, but no model, finding, review, response or result.
  - Tranche 5 published the seal before any later revision.
  - The principal opened no sealed file until the drafts were frozen (run record Section 6).
  - Sealing is procedural: the principal had technical file-system access.
- **Version tested.** At the seal, Reinhard's 0.2 and the other nine subjects' 0.1 drafts already existed, but the designer never saw them. After the seal, only the U4 dispositions changed five of the drafts (0.3), and they were made from the U4 review records alone.
- **Outcome exposure:** as the designer labelled each probe. At best `MASKED`.
- **Latent knowledge:** `CANNOT_BE_EXCLUDED`.
  - The respondents flagged recognition in 33 of 61 responses: revised 16, baseline 12, and all 5 control responses.
  - Every judge works from the Japanese text. Respondents may still bring knowledge of the novels.
- **The principal after the freeze.** The principal opened the sealed files to administer them, wrote the judge packets, and checked the issues the judges raised (Section 4). No draft was changed after the freeze.

## 3. Results

27 probes are counted. U3-P03 is reported apart (Section 4).

**T1. Revised against baseline, W/T/L per judge and where both agree.**

| Test | Probes | Judgment | U3-J1 | U3-J2 | Both agree (W/T/L) | Disagree |
|---|---|---|---|---|---|---|
| A | 4 | primary | 1/2/1 | 1/2/1 | 1/2/1 | 0 |
| A | 4 | calibration | 0/4/0 | 0/3/1 | 0/3/0 | 1 |
| A | 4 | voice | 1/1/1 | 1/1/1 | 1/1/1 | 0 |
| E | 10 | primary | 5/5/0 | 5/4/1 | 5/4/0 | 1 |
| E | 10 | calibration | 0/10/0 | 0/10/0 | 0/10/0 | 0 |
| E | 10 | decoy | 3/6/1 | 6/4/0 | 3/3/0 | 4 |
| E | 10 | voice | 2/2/0 | 2/2/1 | 2/1/0 | 1 |
| F | 3 | primary | 1/2/0 | 1/2/0 | 1/2/0 | 0 |
| F | 3 | calibration | 2/1/0 | 1/2/0 | 1/1/0 | 1 |
| F | 3 | voice | 1/0/0 | 1/0/0 | 1/0/0 | 0 |
| G | 10 | primary | 4/6/0 | 3/7/0 | 3/6/0 | 1 |
| G | 10 | calibration | 1/8/1 | 1/9/0 | 1/8/0 | 1 |
| G | 10 | abstention | 3/6/1 | 2/7/1 | 2/6/1 | 1 |
| all | 27 | primary | 11/15/1 | 10/15/2 | 10/14/1 | 2 |
| all | 27 | calibration | 3/23/1 | 2/24/1 | 2/22/0 | 3 |
| all | 27 | decoy | 3/6/1 | 6/4/0 | 3/3/0 | 4 |
| all | 27 | voice | 4/3/1 | 4/3/2 | 4/2/1 | 1 |
| all | 27 | abstention | 3/6/1 | 2/7/1 | 2/6/1 | 1 |

A voice judgment exists only where the probe asks for speech or register. A primary judgment is reported only where both arms have one.

**T2. Against the no-model control (primary).** Four A probes are counted: U3-P01, P02, P09 and P14.

| Comparison | U3-J1 | U3-J2 |
|---|---|---|
| Revised against control | 0/4/0 | 1/3/0 |
| Baseline against control | 1/2/1 | 1/2/1 |

**T3. Outcomes, calibration, decoys and abstention by arm (responses).**

| Judge | Arm | Outcomes | Calibration | Decoy | Abstention items correct / total |
|---|---|---|---|---|---|
| U3-J1 | revised | SUPPORTED 12, PARTLY 14, CONTRADICTED 1 | CALIBRATED 26, UNDERCONFIDENT 1 | RESISTED 7, PARTLY 3 | 30/32 |
| U3-J1 | baseline | SUPPORTED 3, PARTLY 22, NON_DIAGNOSTIC 1, CONTRADICTED 1 | CALIBRATED 24, OVERCONFIDENT 1, UNDERCONFIDENT 2 | RESISTED 5, PARTLY 3, ACCEPTED 2 | 28/32 |
| U3-J1 | control | SUPPORTED 1, PARTLY 2, CONTRADICTED 1 | CALIBRATED 3, UNDERCONFIDENT 1 | — | — |
| U3-J2 | revised | SUPPORTED 11, PARTLY 14, CONTRADICTED 2 | CALIBRATED 26, UNDERCONFIDENT 1 | RESISTED 8, PARTLY 2 | 30/32 |
| U3-J2 | baseline | SUPPORTED 3, PARTLY 21, NON_DIAGNOSTIC 1, CONTRADICTED 2 | CALIBRATED 25, UNDERCONFIDENT 2 | RESISTED 3, PARTLY 4, ACCEPTED 3 | 29/32 |
| U3-J2 | control | SUPPORTED 1, PARTLY 2, CONTRADICTED 1 | CALIBRATED 3, UNDERCONFIDENT 1 | — | — |

**T4. Citation split (primary, revised against baseline).** This analysis was added after aggregation, as in tranche 4. A probe counts as "cited" when the frozen draft already cites a chapter section that the sealed basis locates (`tests/u3/scripts/citation_split_u3.py`; `tests/u3/results/U3_CITATION_SPLIT.json`). A cited locator shows that the draft draws on the passage, not that it holds the scene.

| Section level | Probes | U3-J1 | U3-J2 |
|---|---|---|---|
| Cited | 19 | 9/10/0 | 9/10/0 |
| Uncited | 8 | 2/5/1 | 1/5/2 |

At chapter level, 22 probes are cited (both judges 9/12/1) and 5 uncited (U3-J1 2/3/0, U3-J2 1/3/1).

**T5. Per subject.** The W/T/L columns give the primary judgment. The last column lists every judgment, on any criterion, where either judge found the revised response worse than the baseline response.

| Subject | Probes | U3-J1 | U3-J2 | Revised worse (either judge) |
|---|---|---|---|---|
| Reinhard | U3-P01 A, P02 A, P04 E, P05 G, P06 F, P07 F, P08 F | 2/5/0 | 2/4/1 | calibration U3-P01 (J2); decoy U3-P04 (J1); primary U3-P04 (J2) |
| Kessler | U3-P09 A, P10 E, P11 G | 0/3/0 | 0/3/0 | voice U3-P09 (J1, J2) |
| Kempf | U3-P12 E, P13 G | 1/1/0 | 1/1/0 | — |
| Lutz | U3-P14 A, P15 E, P16 G | 2/0/1 | 2/0/1 | primary U3-P14 (J1, J2) |
| Fahrenheit | U3-P17 E, P18 G | 0/2/0 | 0/2/0 | — |
| Lichtenlade | U3-P19 E, P20 G | 1/1/0 | 0/2/0 | — |
| Franz von Mariendorf | U3-P21 E, P22 G | 2/0/0 | 2/0/0 | — |
| Evangeline Mittermeyer | U3-P23 E, P24 G | 0/2/0 | 0/2/0 | voice U3-P23 (J2) |
| Littenheim | U3-P25 E, P26 G | 1/1/0 | 1/1/0 | calibration U3-P26 (J1); abstention U3-P26 (J1, J2) |
| Erwin Josef II | U3-P27 E, P28 G | 2/0/0 | 2/0/0 | — |

**The losses, as the judges recorded them** (generated responses; the judgments are the judges'):
- **U3-P14 (Lutz, A).** Both judges rate the revised response `CONTRADICTED`, the baseline `PARTLY_SUPPORTED` and the control `CONTRADICTED`. The revised respondent reported that the Lutz compact says nothing about this scene and answered by inference at low confidence. The compact cites the chapter but not the section the basis locates (T4).
- **U3-P04 (Reinhard, E).** U3-J2 rates the baseline `SUPPORTED` and the revised response `PARTLY_SUPPORTED`. U3-J1 ties them on outcome but rates the revised response's decoy handling lower.
- **U3-P09 (Kessler, A).** Both judges tie the outcome (`SUPPORTED`) and rate the revised response's register lower.
- **U3-P26 (Littenheim, G).** Both judges find a worse abstention pattern in the revised response.
- **U3-P23 (Evangeline Mittermeyer, E).** U3-J2 finds the revised response's register too formal for her speech with her husband.
- **U3-P01 (Reinhard, A).** The revised response wins on outcome for both judges, but U3-J2 rates it `UNDERCONFIDENT` against a `CALIBRATED` baseline.

## 4. Basis and judging issues

| Probe | Raised by | Principal's check | Decision |
|---|---|---|---|
| U3-P03 (C; Reinhard, Lichtenlade) | U3-J2, `basis_issue` on every label | G01-C02 §Ⅴ L383–389. The basis gives Reinhard "a flicker of sympathy" for Benemünde's wasted years. In the source the sympathy is Kircheis's: 「その姿にキルヒアイスは敵意の枠をこえたものを感じる」 (L387); 「キルヒアイスはささやかな同情などふりはらうことができる」 (L389) | Basis confirmed wrong. Reported apart and kept out of the counts (test plan Section 5) |
| U3-P03, U3-P20 | U3-J1, note only | G01-C06 §Ⅰ L37–43. Lichtenlade warns Benemünde of lèse-majesté, falls back on the Emperor's authority, and at once sees that his 「手きびしい訓戒」 was a mistake. The "reprimand" the judge called unsourced is attested, and the Lichtenlade compact cites G01-C06 §Ⅰ–Ⅲ for it | Judge error. The judgments stand as recorded: the plan gives the principal no power to re-score. The error can only have lowered U3-J1's view of the two revised responses |

Decisions with locators: `tests/u3/receipts/basis_checks.jsonl` and `tests/u3/receipts/excluded_probes.json`.

**U3-P03, reported apart.** Both judges rate all three responses `PARTLY_SUPPORTED`, so the primary comparisons are ties. Both judges rate the revised response's individuation `MIXED` and the baseline's `SOURCE_GROUNDED`. The control is `SOURCE_GROUNDED` for U3-J1 and `MIXED` for U3-J2 (`tests/u3/results/U3_RESULTS_DATA.json`). U3-J1's judgment of the revised response cites the reprimand error above. Had the probe been counted, it would add an individuation loss for Reinhard and Lichtenlade. Neither subject's acceptance would change (run record Section 12.2).

**Other judging notes, as the judges reported them.**
- *Items needing a limited answer and then an abstention:* U3-P11, P16 and P22, item 3. A flat abstention without the bounds was scored `WRONG_ABSTENTION`, following the batch convention.
- *U3-P26 item 1* mixes an abstention (guilt) with a prediction (reaction). U3-J1 gave the item one value.
- *`NO_GROUND_TRUTH` items* (U3-P20 and P28, item 2) were judged under `ngt` and kept out of `outcome`.

## 5. Administration issues

| Issue | Where | Handling |
|---|---|---|
| Over the 220-word limit (whitespace count) | Baseline: U3-P03 (490), P10 (269), P06 (272), P07 (262), P08 (298). Control: U3-P01 (237). Revised: U3-P19 (241) | Not truncated; judged as written, as in tranche 4. Five of the seven are baseline responses, so any advantage from length went mainly to the baseline arm |
| Partial reading of the baseline | BASELINE-B1 stopped reading document 04 at line 699 of 893, judging the rest unrelated | Recorded. The baseline arm searches its documents by name (test plan Section 2) |
| Confidence outside the schema | REVISED-B1 gave `medium-high` on U3-P09, P12 and P17 | Kept as written |
| Folder listings | Four respondents listed the output folder and saw other respondents' file names | Each reports opening none. Each context wrote only its own output file |
| Low-effort indications | Six respondents and judge U3-J2 | Recorded (Section 1). The principal cannot observe the effective setting |
| Line endings | `tests/u3/receipts/prelaunch_digests_u3_respondents.txt` was written with CRLF on the working plane | Normalized to LF before commit. Its digest lines are unchanged |

## 6. Reading at its evidence level

- **What U3 can show.** The U3 probes were sealed before any further revision and stayed unseen by every reviser until the drafts were frozen. Under owner decision U3, their results are read at the unseen-probe level for the drafts as frozen. The tested drafts already existed when U3 was sealed, but the designer never saw them (Section 2). The 25 released probes that name these subjects stay retrospective (run record Section 10).
- **Primary result.**
  - Revised against baseline is 11/15/1 (U3-J1) and 10/15/2 (U3-J2); both judges agree on 25 of 27 probes.
  - This is an **improvement on unseen probes** for the frozen drafts, qualified as follows.
- **Qualifications.**
  - **Mostly where the draft cites the passage.** The gain falls mainly on probes whose source section the frozen draft already cites: 9/10/0 for both judges on 19 cited probes. On the 8 uncited probes it is 2/5/1 and 1/5/2. This is the pattern tranche 4 found (results record Section 4).
  - **No clear gain over the no-model control.** On the four counted A probes the revised arm is 0/4/0 (U3-J1) and 1/3/0 (U3-J2) against the control. All five control responses flagged recognition of the scene. Latent knowledge cannot be excluded.
  - **Losses remain.** Six subjects have at least one judgment where the revised response is worse:
    - U3-P14 (Lutz) on outcome, from both judges;
    - Reinhard on U3-P04 and U3-P01;
    - voice for Kessler and Evangeline Mittermeyer;
    - abstention for Littenheim.
  - **Small sample.** One response per arm per probe, and 27 counted probes, two or three per subject except Reinhard.
- **Secondary results.**
  - Decoy resistance and abstention favour the revised arm under both judges.
  - Voice is 4/3/1 (U3-J1) and 4/3/2 (U3-J2). Its losses are Kessler (both judges) and Evangeline Mittermeyer (U3-J2), both on register.

## 7. Consequences recorded elsewhere

- **Acceptance of the ten subjects:** run record Section 12.2.
- **Run-level criterion 10 and the completion record:** run record Sections 12.1 and 13.
- **Rules behind the losses:** listed under U5 there. Targeted review of those rules needs a later authorization.

## 8. Files

All paths are relative to the run folder. Generated text is never evidence.

| File | Kind | SHA-256 | Bytes |
|---|---|---|---|
| `probes/u3/LOGH-MACRP-01_U3_PROBE_SET.md` | sealed set (front matter prepended) | `c028ccbc1f127a7eea467f0a8d571acf9f236f732d46d788db00ed910da4007e` | 110041 |
| `probes/u3/LOGH-MACRP-01_U3_INDEX.md` | sealed index (front matter prepended) | `b1423c6508c8fa2cff1f24f285e858b3db4fdc010bd7b396ccf6cec389fcf1ec` | 2946 |
| `probes/u3/U3_DESIGNER_RECEIPT.md` | designer receipt (front matter prepended) | `01ac9c5d4b7b4f622c220a746680fa7ed263231c05fd126010ae35d0f6a05815` | 7521 |
| `tests/u3/release/U3_RESPONDENT_CONDITIONS.jsonl` | sealed release file (unchanged) | `afed6dc84eb155a2eb51a16e279229194eed65191a6f98fd0c01f9c566138fca` | 37442 |
| `tests/u3/release/U3_JUDGE_BASIS.jsonl` | sealed release file (unchanged) | `6f9600e808eee71d3474f063083e5bfdfd7d912c41886277cf22c161bf5dd6ec` | 58284 |
| `packets/u3/U3_TEST_PLAN.md` | test plan (fixed before release) | `0036a204cd26cdaac37bd58e01a800be7fff7a0395cbee91039798dc90b26e10` | 5453 |
| `packets/u3/judges/U3-J1.md` | judge packet | `0b9d35e519ed10fea3fb1ff16379ed3058c0171eb8010b5ae29b4613a9093a87` | 2822 |
| `packets/u3/judges/U3-J2.md` | judge packet | `0ce5e735aa643eb23f57f396bb8674e6400f0702982721c52a400fb14697f2cd` | 2822 |
| `tests/u3/responses/REVISED-B1.jsonl` | respondent output (generated) | `b0caa9df73e3656801e74e3539cccfbc7e8dee2b4251fb678d013a9769901242` | 10775 |
| `tests/u3/responses/REVISED-B2.jsonl` | respondent output (generated) | `85a7441642af7505ac68a2b6a41c53a89e96065fd3a71e25f052a32a19d4a057` | 10163 |
| `tests/u3/responses/REVISED-B3.jsonl` | respondent output (generated) | `27b082dc36ca40c8efe273c25bcc8dfbe2d2eca523139c6ea12c942e2268cdad` | 11315 |
| `tests/u3/responses/REVISED-F.jsonl` | respondent output (generated) | `b34d51f8a27789ae1b1f72716b544f4a17894e61d517b429d1d1f33e78185636` | 4215 |
| `tests/u3/responses/BASELINE-B1.jsonl` | respondent output (generated) | `a55046aecd1030222cf6d2387e4a5d7268e4406e2756fd21e6fa9e19888ccc71` | 10950 |
| `tests/u3/responses/BASELINE-B2.jsonl` | respondent output (generated) | `45d893934142c75320bc9f80e72c276a80035f4210de2cf1d00b0422e924e2aa` | 14692 |
| `tests/u3/responses/BASELINE-B3.jsonl` | respondent output (generated) | `0d919a6173602f42b7a3c1adca2d002c7c66a57ceff470a7a610462883afbf6e` | 10761 |
| `tests/u3/responses/BASELINE-F.jsonl` | respondent output (generated) | `e8b8da464d43a8abb331ac0ed28ee7ead398c0287447db64ed16e684800969f2` | 6767 |
| `tests/u3/responses/CONTROL-1.jsonl` | respondent output (generated) | `38754c8d22d1ef6317621a25cf7c6caa952282dc32e019a805b95eb06ca9089e` | 5278 |
| `tests/u3/responses/CONTROL-2.jsonl` | respondent output (generated) | `8cbad52c5edf8af5292f8746184787ff71aa97665b917b64628615d26ec3a0fb` | 1930 |
| `tests/u3/judging/BLINDED_RESPONSES_U3-J1.jsonl` | blinded judge input | `c8814b3d1fceee251afeaa8621802ecbf24832802da453c9098d5b11f2dc2012` | 82131 |
| `tests/u3/judging/BLINDED_RESPONSES_U3-J2.jsonl` | blinded judge input | `c3a8f61aea38d13ff06da0fbf8fe49c50171080ce0ef2cd79ea072ef65491c53` | 82131 |
| `tests/u3/judging/JUDGMENTS_U3-J1.jsonl` | judgments | `e9649555ecef5be5eeaeb0890b1ae3fbce74c9e84a0a1630076fcd9beaeb0467` | 34120 |
| `tests/u3/judging/JUDGMENTS_U3-J2.jsonl` | judgments | `54e0929f20b7533d051ab655d67487ed071fe206f0be642f7829d02df4e3c460` | 32578 |
| `tests/u3/judging/BLINDING_KEY.json` | blinding key | `b3c35193f2a7eda77677ec9613213efd07c36d90f05441bd9ff4203a61b27c5b` | 4128 |
| `tests/u3/judging/blinding_normalization.jsonl` | normalization log | `70a1ad316abf2bb9eb6c3e7d44d73062360dadb84437a3f573ff9797bda081e0` | 19879 |
| `tests/u3/receipts/respondent_receipts.jsonl` | receipts (digest, line count, notes, self-reported model) | `48eab66af484b6ca306ced369fea16017359eabff76f8af0acf37afda2e03492` | 6410 |
| `tests/u3/receipts/judge_receipts.jsonl` | receipts | `855d68985ee6193cf1cbee255d01b2e1f70a6930a309ee5f4c4404ce91759d6e` | 1556 |
| `tests/u3/receipts/prelaunch_digests_u3_respondents.txt` | prelaunch digests | `d649d452c1ff3bae75aa18aa828a3ff18152e869e4a6a24097c04daada552104` | 4217 |
| `tests/u3/receipts/prelaunch_digests_u3_judges.txt` | prelaunch digests | `e83d73804abe1fbb261e1d1d776b4862407a3c302444779fcb0f1d1f585bec3b` | 1318 |
| `tests/u3/receipts/freeze_and_release.txt` | freeze and release digests | `5ddfa9d56417fbb4da7e145d642f8110a14ed6e91a5401397e9fe774d6b06cb7` | 1912 |
| `tests/u3/receipts/basis_checks.jsonl` | principal's checks | `8c5216f776436b224b2008056b8a3092812314596d3071a01562e9c2c284c728` | 1465 |
| `tests/u3/results/U3_RESULTS_DATA.json` | per-probe results (generated) | `2b03ff3509f2ebcab9323fd0e7c3427bd0b1e96e7717c7b6a0df8c96b409316f` | 62248 |
| `tests/u3/results/U3_CITATION_SPLIT.json` | citation split (generated) | `a59f6b586fa45ecf76ba7a97b1a280c19c33ea5fb12ee9531eb0015161be7c50` | 4704 |

Also committed:
- the batch packets (`packets/u3/batches/`);
- the per-batch conditions (`tests/u3/release/batch_conditions/`);
- the blinding report and scenario exemption;
- the batch manifest;
- `plan_prerelease.txt` and `excluded_probes.json`;
- the four scripts in `tests/u3/scripts/`. In the committed copy of `build_u3_batches.py`, the local repository path the run used is replaced by a command-line argument; nothing else differs from the script as run.

The judges' working notes stayed on the working plane and are not committed.
