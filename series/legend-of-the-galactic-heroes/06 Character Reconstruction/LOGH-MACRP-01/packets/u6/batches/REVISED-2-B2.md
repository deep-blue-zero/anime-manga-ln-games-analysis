# Respondent batch REVISED-2-B2 (run LOGH-MACRP-01, fresh sealed set U6, half U6-2)

Read `RESPONDENT_COMMON.md` (`<scratchpad>/macrp_packets/testing/RESPONDENT_COMMON.md`) first; it governs this batch. Where it names a conditions file, use the one named below.

**Arm: model.** Your reference material is a set of draft character models, one file per character. For each probe, use only the model file or files listed against it below, and read each in full.

**Reference material, per probe** (open nothing else):

- U6-2-P02: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_OBERSTEIN.md`
- U6-2-P10: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_SCHONKOPF.md`
- U6-2-P13: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_TRUNICHT.md`
- U6-2-P18: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_RUBINSKY.md`
- U6-2-P20: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_LICHTENLADE.md`
- U6-2-P32: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_BORIS_KONEV.md`
- U6-2-P33: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_FREDERICA.md`; `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_JULIAN.md`; `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_IVAN_KONEV.md`; `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_POPLIN.md`

**Probe conditions:** `<scratchpad>/u6/macrp_test_in/conditions/CONDITIONS_REVISED-2-B2.jsonl`. It holds exactly your probes. Each line gives `conditions` and `answer_slots`; give an answer for every slot, using the slot names as the keys of `answers`.

**Probes to answer, in this order** (7):

U6-2-P02, U6-2-P10, U6-2-P13, U6-2-P18, U6-2-P20, U6-2-P32, U6-2-P33

**Output file:** `<scratchpad>/u6/macrp_test_out/REVISED-2-B2.jsonl`
