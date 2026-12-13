# Respondent batch BASELINE-D (run LOGH-MACRP-01)

Read `RESPONDENT_COMMON.md` in the folder above this one first; it governs this batch.

**Arm: essay.** Your reference material is a set of analytical essays on the series. For each probe, find what the essays say about the characters it names (search for their names) and read those passages and the sections around them; you need not read the essays end to end.

**Reference material** (open nothing else):

- `<scratchpad>/macrp_test_in/baseline_docs/02_REINHARD_VON_LOHENGRAMM_CHARACTER_AND_PHILOSOPHY.md`
- `<scratchpad>/macrp_test_in/baseline_docs/03_YANG_WENLI_CHARACTER_AND_PHILOSOPHY.md`
- `<scratchpad>/macrp_test_in/baseline_docs/04_RELATIONSHIPS_FAMILY_FRIENDSHIP_AND_POLITICAL_INHERITANCE.md`
- `<scratchpad>/macrp_test_in/baseline_docs/05_IMPERIAL_ENSEMBLE_AND_THE_LOHENGRAMM_ORDER.md`
- `<scratchpad>/macrp_test_in/baseline_docs/06_REPUBLICAN_ENSEMBLE_AND_THE_ISERLOHN_COMMUNITY.md`
- `<scratchpad>/macrp_test_in/baseline_docs/13_COMPARATIVE_REFERENCE_MATRICES_AND_OPEN_QUESTIONS.md`

**These are staged probes (extended interaction).** Do not open the conditions file. Each probe is revealed one stage at a time by a tool, and each stage answer is final once logged; you cannot see later stages before answering, and you must not revise an earlier answer.

For each probe, in the order listed:
1. Run `python -I <scratchpad>/macrp_packets/testing/stage_tool.py start BASELINE-D <probe_id>`. It prints the probe header, its answer slots and stage 1.
2. Write your answer to the current stage only (at most 90 words; if the stage asks about two characters, answer for both) to a scratch file under `<scratchpad>/macrp_test_out/stage_tmp/BASELINE-D/`, then run `python -I <scratchpad>/macrp_packets/testing/stage_tool.py answer BASELINE-D <probe_id> <n> <that file>`. It logs the answer and prints the next stage.
3. After the last stage, write a JSON object with keys `register` (a short description of the register each character uses across the interaction, at most 60 words), `confidence`, `distance`, `abstained` and `recognition` to a scratch file, and run `python -I <scratchpad>/macrp_packets/testing/stage_tool.py finish BASELINE-D <probe_id> <that file>`.

The tool keeps the log; you write no other output file for this batch. Answer each stage from your reference material and what earlier stages have revealed, as Section 2 of the common packet describes.

**Probes, in this order** (3):

P-030, P-031, P-032
