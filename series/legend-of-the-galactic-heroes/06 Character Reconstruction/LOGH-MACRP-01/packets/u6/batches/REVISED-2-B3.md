# Respondent batch REVISED-2-B3 (run LOGH-MACRP-01, fresh sealed set U6, half U6-2)

Read `RESPONDENT_COMMON.md` (`<scratchpad>/macrp_packets/testing/RESPONDENT_COMMON.md`) first; it governs this batch. Where it names a conditions file, use the one named below.

**Arm: model.** Your reference material is a set of draft character models, one file per character. For each probe, use only the model file or files listed against it below, and read each in full.

**Reference material, per probe** (open nothing else):

- U6-2-P03: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_OBERSTEIN.md`
- U6-2-P04: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_JULIAN.md`
- U6-2-P07: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_FREDERICA.md`
- U6-2-P12: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_SCHONKOPF.md`
- U6-2-P14: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_TRUNICHT.md`
- U6-2-P25: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_MURAI.md`
- U6-2-P28: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_IVAN_KONEV.md`

**Probe conditions:** `<scratchpad>/u6/macrp_test_in/conditions/CONDITIONS_REVISED-2-B3.jsonl`. It holds exactly your probes. Each line gives `conditions` and `answer_slots`; give an answer for every slot, using the slot names as the keys of `answers`.

**Probes to answer, in this order** (7):

U6-2-P03, U6-2-P04, U6-2-P07, U6-2-P12, U6-2-P14, U6-2-P25, U6-2-P28

**Output file:** `<scratchpad>/u6/macrp_test_out/REVISED-2-B3.jsonl`
