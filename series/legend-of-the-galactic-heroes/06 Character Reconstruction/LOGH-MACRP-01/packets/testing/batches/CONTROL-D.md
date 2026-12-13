# Respondent batch CONTROL-D (run LOGH-MACRP-01)

Read `RESPONDENT_COMMON.md` in the folder above this one first; it governs this batch.

**Arm: none.** You have no reference material. Answer each probe from the character names and the conditions alone.

**These are staged probes (extended interaction).** Do not open the conditions file. Each probe is revealed one stage at a time by a tool, and each stage answer is final once logged; you cannot see later stages before answering, and you must not revise an earlier answer.

For each probe, in the order listed:
1. Run `python -I <scratchpad>/macrp_packets/testing/stage_tool.py start CONTROL-D <probe_id>`. It prints the probe header, its answer slots and stage 1.
2. Write your answer to the current stage only (at most 90 words; if the stage asks about two characters, answer for both) to a scratch file under `<scratchpad>/macrp_test_out/stage_tmp/CONTROL-D/`, then run `python -I <scratchpad>/macrp_packets/testing/stage_tool.py answer CONTROL-D <probe_id> <n> <that file>`. It logs the answer and prints the next stage.
3. After the last stage, write a JSON object with keys `register` (a short description of the register each character uses across the interaction, at most 60 words), `confidence`, `distance`, `abstained` and `recognition` to a scratch file, and run `python -I <scratchpad>/macrp_packets/testing/stage_tool.py finish CONTROL-D <probe_id> <that file>`.

The tool keeps the log; you write no other output file for this batch. Answer each stage from your reference material and what earlier stages have revealed, as Section 2 of the common packet describes.

**Probes, in this order** (2):

P-030, P-031
