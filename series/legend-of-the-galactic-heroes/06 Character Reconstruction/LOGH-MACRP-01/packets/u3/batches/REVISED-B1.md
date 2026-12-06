# Respondent batch REVISED-B1 (run LOGH-MACRP-01, fresh sealed set U3)

Read `RESPONDENT_COMMON.md` (`<scratchpad>/macrp_packets/testing/RESPONDENT_COMMON.md`) first; it governs this batch. Where it names a conditions file, use the one named below.

**Arm: model.** Your reference material is a set of draft character models, one file per character. For each probe, use only the model file or files listed against it below, and read each in full.

**Reference material, per probe** (open nothing else):

- U3-P01: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_MODEL_REINHARD.md`
- U3-P02: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_MODEL_REINHARD.md`
- U3-P04: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_MODEL_REINHARD.md`
- U3-P05: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_MODEL_REINHARD.md`
- U3-P09: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_MODEL_KESSLER.md`
- U3-P12: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_KEMPF.md`
- U3-P14: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_LUTZ.md`
- U3-P17: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_FAHRENHEIT.md`

**Probe conditions:** `<scratchpad>/u3/macrp_admin/CONDITIONS_REVISED-B1.jsonl`. It holds exactly your probes. Each line gives `conditions` and `answer_slots`; give an answer for every slot, using the slot names as the keys of `answers`.

**Probes to answer, in this order** (8):

U3-P01, U3-P02, U3-P04, U3-P05, U3-P09, U3-P12, U3-P14, U3-P17

**Output file:** `<scratchpad>/u3/macrp_test_out/REVISED-B1.jsonl`
