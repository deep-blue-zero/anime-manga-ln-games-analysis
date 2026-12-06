# Respondent batch REVISED-B2 (run LOGH-MACRP-01, fresh sealed set U3)

Read `RESPONDENT_COMMON.md` (`<scratchpad>/macrp_packets/testing/RESPONDENT_COMMON.md`) first; it governs this batch. Where it names a conditions file, use the one named below.

**Arm: model.** Your reference material is a set of draft character models, one file per character. For each probe, use only the model file or files listed against it below, and read each in full.

**Reference material, per probe** (open nothing else):

- U3-P03: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_MODEL_REINHARD.md`; `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_LICHTENLADE.md`
- U3-P10: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_MODEL_KESSLER.md`
- U3-P11: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_MODEL_KESSLER.md`
- U3-P13: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_KEMPF.md`
- U3-P15: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_LUTZ.md`
- U3-P16: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_LUTZ.md`
- U3-P18: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_FAHRENHEIT.md`
- U3-P20: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_LICHTENLADE.md`
- U3-P24: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_EVANGELINE.md`

**Probe conditions:** `<scratchpad>/u3/macrp_admin/CONDITIONS_REVISED-B2.jsonl`. It holds exactly your probes. Each line gives `conditions` and `answer_slots`; give an answer for every slot, using the slot names as the keys of `answers`.

**Probes to answer, in this order** (9):

U3-P03, U3-P10, U3-P11, U3-P13, U3-P15, U3-P16, U3-P18, U3-P20, U3-P24

**Output file:** `<scratchpad>/u3/macrp_test_out/REVISED-B2.jsonl`
