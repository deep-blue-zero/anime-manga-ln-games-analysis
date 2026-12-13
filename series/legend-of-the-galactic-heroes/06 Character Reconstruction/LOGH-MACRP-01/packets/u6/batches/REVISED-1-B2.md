# Respondent batch REVISED-1-B2 (run LOGH-MACRP-01, fresh sealed set U6, half U6-1)

Read `RESPONDENT_COMMON.md` (`<scratchpad>/macrp_packets/testing/RESPONDENT_COMMON.md`) first; it governs this batch. Where it names a conditions file, use the one named below.

**Arm: model.** Your reference material is a set of draft character models, one file per character. For each probe, use only the model file or files listed against it below, and read each in full.

**Reference material, per probe** (open nothing else):

- U6-1-P02: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_REINHARD.md`
- U6-1-P06: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_KIRCHEIS.md`; `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_ANNEROSE.md`
- U6-1-P11: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_HILDA.md`
- U6-1-P21: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_KESSLER.md`
- U6-1-P28: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_LUTZ.md`
- U6-1-P30: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_EVANGELINE.md`
- U6-1-P33: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_BITTENFELD.md`; `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_MITTERMEYER.md`

**Probe conditions:** `<scratchpad>/u6/macrp_test_in/conditions/CONDITIONS_REVISED-1-B2.jsonl`. It holds exactly your probes. Each line gives `conditions` and `answer_slots`; give an answer for every slot, using the slot names as the keys of `answers`.

**Probes to answer, in this order** (7):

U6-1-P02, U6-1-P06, U6-1-P11, U6-1-P21, U6-1-P28, U6-1-P30, U6-1-P33

**Output file:** `<scratchpad>/u6/macrp_test_out/REVISED-1-B2.jsonl`
