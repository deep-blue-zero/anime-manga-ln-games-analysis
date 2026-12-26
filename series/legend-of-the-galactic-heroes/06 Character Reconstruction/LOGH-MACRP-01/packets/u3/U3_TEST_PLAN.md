# LOGH MACRP-01: U3 test plan (fixed before release)

This plan was written before the principal opened any U3 sealed file. It fixes the arms, the contexts, the judging design and the scoring rules for the fresh sealed probe set U3. It follows the Stage 4 procedure of tranche 4 (`tests/LOGH_MACRP_01_TEST_RESULTS_RECORD.md`, Section 1). The one change is to the judging design, as stated below.

## 1. What is tested

- **Probes.** Every probe in the U3 set as sealed, 28 in all: A 4, C 1, E 10, F 3 and G 10. The sealed digests are in run record Section 10. Before release, the principal re-computes the five digests and compares them with the recorded values. Any mismatch stops the test.
- **Drafts.** The ten subjects' drafts as frozen at the tranche 6 head, with their digests recorded before release:
  - Reinhard at 0.2;
  - Kessler, Kempf, Lutz and Franz von Mariendorf at 0.1;
  - Fahrenheit, Lichtenlade, Evangeline Mittermeyer, Littenheim and Erwin Josef II at 0.3.

  A probe may also name a character outside the ten. That character's current draft is given as well, and is frozen and recorded the same way.
- **Baseline.** The frozen baseline documents that analyze the named characters, as in tranche 4. For Imperial subjects these are documents 02, 04, 05 and 13. Documents 03, 06 and 07 are added only if a probe names a character those documents cover. Their digests are checked against the frozen release.

## 2. Arms and respondents

| Arm | Reference material | Probes |
|---|---|---|
| Revised | The frozen draft of each character the probe names | All 28 |
| Baseline | The baseline documents as above; the respondent searches them by name | All 28 |
| Control | None: the character's name and the conditions only | The probes marked control-eligible: every A and C probe |

- **Contexts.** One fresh context per arm. Each sees only its own arm's material, never the source text, the judging basis or another arm's output.
- **Respondent model.** Respondents are launched with the Sonnet model setting at medium reasoning effort, as in tranche 4. Each states in its receipt what it observes of its own model and setting.
- **Limits.** The respondent packet `packets/testing/RESPONDENT_COMMON.md` (tranche 4) governs unchanged: at most 220 words per probe.
- **Replication.** There is one response per arm per probe, as in tranche 4, and the limitation is stated again with the results.

## 3. Blinding

The tranche 4 blinding script's normalization rules are applied unchanged: neutral labels, a recorded random seed, and `[ref]` replacement of terms that would reveal the arm, with every substitution logged. A residual scan precedes judging. Each judge receives its own independent shuffle.

## 4. Judges: the change from tranche 4

- **Two independent judges per probe.** Judges U3-J1 and U3-J2 each judge every probe and every response, in separate contexts. Neither sees the other's output. This removes the tranche 4 limitation of one judge per probe and allows inter-judge agreement to be counted.
- **Judge model.** Judges are launched with the Opus model setting at high reasoning effort, as in tranche 4. Each states in its receipt what it observes of its own model and setting.
- **Judge packet.** `packets/testing/JUDGE_COMMON.md` (tranche 4) governs unchanged. The judges also get the sealed judging basis, the respondent conditions and the Japanese source.

## 5. Scoring (counts only; no percentages)

- **Per judge.** Revised against baseline, and each arm against the control where one exists. W/T/L on the primary outcome ordinal, or on the four-criterion rating for `NO_GROUND_TRUTH` items. Secondary W/T/L on calibration, decoy resistance, voice, individuation and G item-2 abstention. The ordinals are those of `tests/scripts/aggregate_results.py`.
- **Agreement.** For each probe and comparison, the two judges either agree (same W, T or L) or disagree. Agreement counts are reported for the primary and for each secondary judgment.
- **Reported result.** Each judge's W/T/L is reported separately, together with the counts where both judges agree.
- **Acceptance.** Run record Section 12.2 reads (d) strictly: a regression is any judgment on which **either** judge finds the revised response worse than the baseline response, in a probe that names the subject. The outcome-only reading is reported as well.
- **Stratum.** `U3_SEALED`.
  - Probe exposure: `SEALED_FROM_REVISERS`. The set was designed in a separate context without access to any model, and sealed. The seal was published (tranche 5) before any later revision. The principal did not read it until the drafts were frozen.
  - Outcome exposure: per probe, as the designer labelled it.
  - Latent knowledge: `CANNOT_BE_EXCLUDED`.
  - The results describe the frozen versions only.
- **Basis issues.** If a judge flags `basis_issue`, the principal checks the source. A probe whose basis is confirmed wrong is reported apart and kept out of the W/T/L counts. The principal records each such decision with its locator.

## 6. Records

The following are committed after the test:
- the released U3 files, with front matter added to the Markdown files and the JSONL bytes unchanged;
- the batch and judge packets;
- the responses (generated text, never evidence);
- the blinding key and log;
- the judgments, the receipts and the results.

The results go into a U3 results record, and the acceptance of the ten subjects into run record Section 12.2.
