# Respondent batch REVISED-2-B5 (run LOGH-MACRP-01, fresh sealed set U6, half U6-2)

Read `RESPONDENT_COMMON.md` (`<scratchpad>/macrp_packets/testing/RESPONDENT_COMMON.md`) first; it governs this batch. Where it names a conditions file, use the one named below.

**Arm: model.** Your reference material is a set of draft character models, one file per character. For each probe, use only the model file or files listed against it below, and read each in full.

**Reference material, per probe** (open nothing else):

- U6-2-P11: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_SCHONKOPF.md`
- U6-2-P17: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_RUBINSKY.md`
- U6-2-P21: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_LICHTENLADE.md`
- U6-2-P23: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_LITTENHEIM.md`
- U6-2-P26: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_MURAI.md`
- U6-2-P27: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_IVAN_KONEV.md`
- U6-2-P30: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_BORIS_KONEV.md`

**Probe conditions:** `<scratchpad>/u6/macrp_test_in/conditions/CONDITIONS_REVISED-2-B5.jsonl`. It holds exactly your probes. Each line gives `conditions` and `answer_slots`; give an answer for every slot, using the slot names as the keys of `answers`.

**Probes to answer, in this order** (7):

U6-2-P11, U6-2-P17, U6-2-P21, U6-2-P23, U6-2-P26, U6-2-P27, U6-2-P30

**Output file:** `<scratchpad>/u6/macrp_test_out/REVISED-2-B5.jsonl`
