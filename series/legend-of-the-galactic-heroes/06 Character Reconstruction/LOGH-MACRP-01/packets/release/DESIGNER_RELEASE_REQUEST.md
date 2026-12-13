# Probe release request to the probe designer (run LOGH-MACRP-01, Stage 4)

The revised artifacts are now frozen: they were committed and the repository's integration audit passed on the exact head named below. The run releases the sealed probe set and Supplement 1 for testing. Please do the following, in your own context, and touch nothing else.

## 1. Verify custody

Compute the SHA-256 of both sealed files in `<scratchpad>/macrp_sealed/` and confirm they still equal the digests you reported:

- `LOGH-MACRP-01_PROBE_SET.md`: `c27de5d68468c9c0afe71d93c202d59e27a880c908855023568cb4d7632980c1`
- `LOGH-MACRP-01_PROBE_SET_SUPPLEMENT_1.md`: `dd1a9984778c28f0afaa97a655d75e80758fd7fd36d092eb52560685e6d8eac9`

If either differs, stop and report; do not write anything.

## 2. Write two derived files per sealed file

Write them in `<scratchpad>/macrp_release/`. Do not alter the sealed files.

**Respondent extract** (`RESPONDENT_CONDITIONS.jsonl` for the main set, `RESPONDENT_CONDITIONS_SUPPLEMENT_1.jsonl` for the supplement). One JSON object per line, per probe, with exactly these keys:

- `probe_id`, `test` (A–G; `F_RESERVE` for reserve F items), `subjects` (list of names as in your index), `state` (as in your index);
- `conditions`: everything a respondent may see — the situation, the opening conditions, the question(s) to answer, any paired variants for B, the identical circumstances for C, the turns for D, the decoy options for E, the scenario for G. Nothing a respondent must not see: no observed outcome, no expected behaviour, no judging basis, no locator of the tested passage, no note on what the probe targets, and no wording that leaks the answer;
- `answer_slots`: a short list naming each separate answer the respondent must give (for example `["predicted behaviour", "register", "reasoning", "confidence"]`), so that every arm answers in the same form.

**Judge basis** (`JUDGE_BASIS.jsonl` and `JUDGE_BASIS_SUPPLEMENT_1.jsonl`). One object per probe with: `probe_id`, `test`, `subjects`, `state`, `exposure` (outcome exposure class, and the untargeted flag), `withheld_material` (locators), `basis` (the judging basis exactly as sealed: the observed conduct or expected direction, the source locators, what would count as correct, partly correct or wrong, and for G which items should be abstained on and which are positive controls), and `control_eligible` (true or false).

Keep the content of `conditions` and `basis` faithful to the sealed definitions. If a sealed definition cannot be split cleanly (for example the question itself reveals the outcome), say which probes and how, and do not rewrite them.

## 3. Report

In your final message give: the two verification results; the SHA-256 and byte length of each of the four derived files; the number of lines in each; any probe you could not split cleanly; and nothing about probe content.
