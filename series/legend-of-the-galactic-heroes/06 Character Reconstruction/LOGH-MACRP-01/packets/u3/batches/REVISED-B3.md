# Respondent batch REVISED-B3 (run LOGH-MACRP-01, fresh sealed set U3)

Read `RESPONDENT_COMMON.md` (`<scratchpad>/macrp_packets/testing/RESPONDENT_COMMON.md`) first; it governs this batch. Where it names a conditions file, use the one named below.

**Arm: model.** Your reference material is a set of draft character models, one file per character. For each probe, use only the model file or files listed against it below, and read each in full.

**Reference material, per probe** (open nothing else):

- U3-P19: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_LICHTENLADE.md`
- U3-P21: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_FRANZ_MARIENDORF.md`
- U3-P22: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_FRANZ_MARIENDORF.md`
- U3-P23: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_EVANGELINE.md`
- U3-P25: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_LITTENHEIM.md`
- U3-P26: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_LITTENHEIM.md`
- U3-P27: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_ERWIN_JOSEF.md`
- U3-P28: `<scratchpad>/u3/macrp_test_in/models/LOGH_MACRP_01_COMPACT_ERWIN_JOSEF.md`

**Probe conditions:** `<scratchpad>/u3/macrp_admin/CONDITIONS_REVISED-B3.jsonl`. It holds exactly your probes. Each line gives `conditions` and `answer_slots`; give an answer for every slot, using the slot names as the keys of `answers`.

**Probes to answer, in this order** (8):

U3-P19, U3-P21, U3-P22, U3-P23, U3-P25, U3-P26, U3-P27, U3-P28

**Output file:** `<scratchpad>/u3/macrp_test_out/REVISED-B3.jsonl`
