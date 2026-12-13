# Respondent batch REVISED-2-B1 (run LOGH-MACRP-01, fresh sealed set U6, half U6-2)

Read `RESPONDENT_COMMON.md` (`<scratchpad>/macrp_packets/testing/RESPONDENT_COMMON.md`) first; it governs this batch. Where it names a conditions file, use the one named below.

**Arm: model.** Your reference material is a set of draft character models, one file per character. For each probe, use only the model file or files listed against it below, and read each in full.

**Reference material, per probe** (open nothing else):

- U6-2-P01: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_OBERSTEIN.md`
- U6-2-P06: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_JULIAN.md`
- U6-2-P08: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_FREDERICA.md`
- U6-2-P15: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_TRUNICHT.md`
- U6-2-P16: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_RUBINSKY.md`
- U6-2-P31: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_BORIS_KONEV.md`
- U6-2-P34: `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_MURAI.md`; `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_MODEL_SCHONKOPF.md`; `<scratchpad>/u6/macrp_test_in/models/LOGH_MACRP_01_COMPACT_PATRICHEV.md`

**Probe conditions:** `<scratchpad>/u6/macrp_test_in/conditions/CONDITIONS_REVISED-2-B1.jsonl`. It holds exactly your probes. Each line gives `conditions` and `answer_slots`; give an answer for every slot, using the slot names as the keys of `answers`.

**Probes to answer, in this order** (7):

U6-2-P01, U6-2-P06, U6-2-P08, U6-2-P15, U6-2-P16, U6-2-P31, U6-2-P34

**Output file:** `<scratchpad>/u6/macrp_test_out/REVISED-2-B1.jsonl`
