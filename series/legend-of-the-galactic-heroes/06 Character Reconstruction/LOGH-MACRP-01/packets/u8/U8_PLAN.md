# LOGH-MACRP-01 U8 plan: targeted source review of the rules behind the U6 losses

Fixed before any reviewer or designer is launched. Its digest is recorded with the prelaunch digests.

## 1. Authorization and scope

- **Authorization.** The owner, 2026-12-06, in reply to the open item U8 ("For the 14 not accepted, you can authorize a targeted review plus a new sealed test, switch to the outcome-only reading, or leave them as drafts. Which do you want?"): "Review and retest". This authorizes this review (U8) and a fresh sealed test of its result (U9, `packets/u9/U9_TEST_PLAN.md`).
- **Scope.** Every U6 judgment in which the revised response was rated worse than the baseline response, for the 14 subjects not accepted after U6 (run record Section 12.2): 15 probes, 22 judgments. No U6 probe was excluded. The inventory is built by script from the committed U6 judgments, results data and blinding keys (`build_u8_inputs.py`).
- **Not in scope.** No new source admitted; no sequential re-reading; no re-scoring of any judgment; no change to any frozen finding record or released probe; no change to the eight subjects accepted after U6, or to any subject outside the 14 except where a derived draft row for one of the 14 names them; no promotion; MACRP-F not used.

## 2. Configuration

- **Reviewers.** Three independent reviewer contexts, one per group of subjects, launched in separate subagent contexts with the Opus model setting at the `xhigh` effort setting. Each receives the common and group packets, its group's loss items, the tested drafts (draft 0.4, unchanged since the U6 freeze), the frozen findings and registers, the derived drafts, the respondent and judge common packets, the baseline 00–15 and the Japanese source. No reviewer sees another's output, an earlier review, a disposition record or an aggregate result.
- **Groups.** 1: Reinhard, Kircheis, Annerose, Hilda, Mittermeyer, Evangeline Mittermeyer, Bittenfeld (5 items, all U6-1). 2: Oberstein, Trunicht, Rubinsky, Frederica (4 items). 3: Schönkopf, Littenheim, Ivan Konev (6 items). Each multi-subject probe falls inside one group.
- **Principal.** Dispositions every recommended fix. Before accepting a fix, the principal opens the cited lines in the Japanese source and verifies quoted strings and speaker or narrator attribution. Wherever a fix states something new, the principal opens that line before writing it.

## 3. Disposition rules

As in U5 (`packets/u5/U5_PLAN.md`, Section 3), unchanged:
- A fix is accepted only if the source supports it as a statement about the subject across the relevant state range: a correction, a bound, a condition, an abstention or a voice condition.
- A fix that would write a probe's scenario or expected answer into a draft is rejected, whatever its source support for that one scene.
- A `PROBE_WINDOW_ONLY` fix is accepted only where the probe window shows a draft statement to be false or too strong, and the fix then corrects or bounds that statement; it adds no new positive rule from that window alone.
- Reviewer findings of `RESPONDENT_DEPARTURE`, `BASIS_DEFECT` or `JUDGING_DOUBT` are checked and recorded. They change no count.
- Errors found in a frozen finding record are recorded as finding errata, continuing the FE numbering, without editing the record.

Added for U8:
- Where a loss traces to a statement introduced at draft 0.4 (an inline `[0.4: …]` tag), the statement is corrected or bounded, never silently reverted; the U8 record names the 0.4 change it amends.
- A fix that would remove a statement the source supports is not accepted merely because a respondent misused it; the narrowest change the text supports (a condition, a bound, a placement or wording change) is preferred.

## 4. Outputs and versions

- Changed drafts become **draft 0.5**, with inline `[0.5: …]` tags. Only the 14 subjects' drafts change; a subject whose draft U8 does not change stays at draft 0.4. The derived drafts (relationship table, register matrices, discrimination matrix) are revised where a 0.5 change touches them.
- A U8 disposition record (`drafts/LOGH_MACRP_01_U8_DISPOSITION_RECORD.md`) gives every finding, its disposition, the principal's source check and the digests.
- The three review records, the packets and the inventory are committed.

## 5. Order with respect to U9 (protocol Section 10.4)

- The two U9 designers are launched at the same time as the reviewers. They never see a draft, a review or a loss item, and the principal opens no sealed U9 file before the U9 freeze.
- **No draft is changed until the U9 seal is published.** The principal records the U9 digests in the run record and pushes them in a tranche before the first 0.5 change, so that the set is sealed before revision begins, as protocol Section 10.4 requires.

## 6. What U8 can and cannot show

- U8 can show whether each losing rule is supported by the source, and correct the ones that are not.
- U8 cannot show that any fix improves a reconstruction. Every U6 probe is released and `REVISERS_EXPOSED`. Only U9 can test draft 0.5.
- **Acceptance.** U8 changes no acceptance. The 14 subjects stay `NOT_ACCEPTED` until U9 is read under its plan, and Section 12.2 records each one's U8 outcome.
