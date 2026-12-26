# LOGH-MACRP-01 U5 plan: targeted source review of the rules behind the regressions

Fixed before any reviewer is launched. Its digest is recorded with the prelaunch digests.

## 1. Authorization and scope

- **Authorization.** The owner, 2026-12-06, in reply to the open item U5 ("a targeted source review of the rules behind the regressions in the 22 subjects; fixes … checked against the source but untested; showing they improve anything would need another sealed probe set"): "Start this".
- **Scope.** Every judgment in which the revised response was rated worse than the baseline response, for the 22 subjects that do not meet the acceptance criteria (run record Section 12.2): 30 probes, 34 judgments. Tranche 4 losses describe draft 0.1; U3 losses describe the drafts frozen at the tranche 6 head. U3-P03 stays excluded. The inventory is built by script from the committed judgments and blinding keys (`build_u5_inputs.py`).
- **Not in scope.** No new source admitted; no sequential re-reading; no test; no re-scoring of any judgment; no change to any frozen finding record or released probe; no promotion; MACRP-F not used.

## 2. Configuration

- **Reviewers.** Five independent reviewer contexts, one per group of subjects, launched in separate subagent contexts with the Opus model setting at the `xhigh` effort setting. Each receives the common and group packets, its group's loss items, the tested and current drafts, the frozen findings and registers, the derived drafts, the baseline 00–15 and the Japanese source. No reviewer sees another's output, an earlier review, a disposition record or an aggregate result.
- **Principal.** Dispositions every recommended fix. Before accepting a fix, the principal opens the cited lines in the Japanese source and verifies quoted strings and speaker or narrator attribution. Wherever a fix states something new, the principal opens that line before writing it.

## 3. Disposition rules

- A fix is accepted only if the source supports it as a statement about the subject across the relevant state range: a correction, a bound, a condition, an abstention or a voice condition.
- A fix that would write a probe's scenario or expected answer into a draft is rejected, whatever its source support for that one scene.
- A `PROBE_WINDOW_ONLY` fix is accepted only where the probe window shows a draft statement to be false or too strong, and the fix then corrects or bounds that statement; it adds no new positive rule from that window alone.
- Reviewer findings of `RESPONDENT_DEPARTURE`, `BASIS_DEFECT` or `JUDGING_DOUBT` are checked and recorded. They change no count.
- Errors found in a frozen finding record are recorded as finding errata from FE-13, without editing the record.

## 4. Outputs and versions

- Changed drafts become **draft 0.4**, with inline `[0.4: …]` tags, whatever their earlier version. The derived drafts (relationship table, register matrices, discrimination matrix) are revised where a 0.4 change touches them.
- A U5 disposition record (`drafts/LOGH_MACRP_01_U5_DISPOSITION_RECORD.md`) gives every finding, its disposition, the principal's source check and the digests.
- The five review records, the packets and the inventory are committed.

## 5. What U5 can and cannot show

- U5 can show whether each losing rule is supported by the source, and correct the ones that are not.
- U5 cannot show that any fix improves a reconstruction. Every released probe, U3 included, is `REVISERS_EXPOSED`. Only a fresh sealed probe set, which needs a separate owner authorization, can test draft 0.4.
- **Acceptance.** U5 changes no acceptance. Criterion (d) records a regression observed on a tested version; a 0.4 fix is untested. The 22 subjects stay `NOT_ACCEPTED`, and Section 12.2 records each one's U5 outcome.
- `pass_state` returns to `blocked` when U5 is complete, awaiting the owner on H2 and on any fresh sealed test.
