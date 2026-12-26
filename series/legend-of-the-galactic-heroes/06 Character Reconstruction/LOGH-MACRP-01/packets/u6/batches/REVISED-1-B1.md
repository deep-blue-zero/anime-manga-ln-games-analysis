# Respondent batch REVISED-1-B1 (run LOGH-MACRP-01, fresh sealed set U6, half U6-1)

Read `RESPONDENT_COMMON.md` (`<scratchpad>/macrp_packets/testing/RESPONDENT_COMMON.md`) first; it governs this batch. Where it names a conditions file, use the one named below.

**Arm: model.** Your reference material is a set of draft character models, one file per character. For each probe, use only the model file or files listed against it below, and read each in full.

**Reference material, per probe** (open nothing else):

- U6-1-P01: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_REINHARD.md`
- U6-1-P10: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_HILDA.md`
- U6-1-P12: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_MITTERMEYER.md`
- U6-1-P17: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_REUENTHAL.md`
- U6-1-P18: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_BITTENFELD.md`
- U6-1-P22: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_KESSLER.md`
- U6-1-P25: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_KEMPF.md`

**Probe conditions:** `<scratchpad>/u6/macrp_test_in/conditions/CONDITIONS_REVISED-1-B1.jsonl`. It holds exactly your probes. Each line gives `conditions` and `answer_slots`; give an answer for every slot, using the slot names as the keys of `answers`.

**Probes to answer, in this order** (7):

U6-1-P01, U6-1-P10, U6-1-P12, U6-1-P17, U6-1-P18, U6-1-P22, U6-1-P25

**Output file:** `<scratchpad>/u6/macrp_test_out/REVISED-1-B1.jsonl`
