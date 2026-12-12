---
title: "LOGH MACRP-01 run record, Appendix B — occurrence register"
artifact_id: "LOGH-MACRP-01-OCC"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# Occurrence register

## Status and method

This appendix is part of the run record (`../LOGH_MACRP_01_RUN_RECORD.md`). It is operational provenance, not character evidence. Protocol Section 7.1 requires it: corroboration counts distinct occurrences, never observations, specialists, documents or re-presentations.

**Inputs.** The thirteen frozen finding records under `../findings/`, which hold 884 specialist-local observation IDs. Baseline citations are mapped only in Section A and in the erratum register draft (`../drafts/LOGH_MACRP_01_LOCATOR_AND_ATTRIBUTION_ERRATUM_REGISTER.md`).

**Two layers.**

1. **Section A, principal-adjudicated occurrences.** These are the load-bearing happenings: those that resolve a conflict between records, carry a baseline erratum, or support a mechanism in a draft model. Each was checked against the Japanese chapter text, by grep at the stated line or by reading the window. Here one row is one depicted happening. A section that holds several happenings is split with letter suffixes (`-a`, `-b`). Retellings, recaps and recollections are marked as re-presentations of the original occurrence, and they add no support.
2. **Sections B–D, the locator-grouped index.** A deterministic script generates these sections from observation headers (`LOCATOR_GROUPED`, the protocol's default). The script takes the first header line that contains a locator as the primary locator. Locators on later header lines count as cross-references and are ignored. An observation whose primary locators span four or more groups is classed as aggregate.

**Limits of the generated index.**

- A group is one chapter section, so it can merge distinct happenings. For example, M02-C03 §Ⅴ holds both Yang's keeping Frederica on as aide and Schönkopf's dictatorship proposal (Section A, A-05 and A-06). M08-C05 §Ⅰ, with seventeen observations from six specialists, moves between the Imperial and Iserlohn sides and is known to be heterogeneous.
- Observations that cite a recollection are filed under the scene where the recollection occurs, not under the remembered event.
- A specialist count of two or more shows that several specialists interpreted the same group. It is not independent support (Section 7.1).

**Rule for models.** A draft model's support and adverse counts cite Section A occurrences where one exists. Otherwise they cite Section B groups, and the model's support count is then at most the number of distinct groups. If a model's claim depends on a split that Section A has not made, the model marks the claim's corroboration `LOCATOR_GROUPED` and does not count two observations in one group as two occurrences.

## A. Principal-adjudicated occurrences

| ID | Occurrence | Depicted happening | Observations mapped | Re-presentations (no added support) | Baseline citations and errata | Check |
|---|---|---|---|---|---|---|
| A-01 | OCC-M02-C06-Ⅵ-a | Braunschweig orders the thermonuclear attack on Westerland | S10-O085 | — | 10 (Westerland) at M02-C07 → LE-45 | PRINC-GREP (order at the section's line 569) |
| A-02 | OCC-M02-C06-Ⅶ-a | Oberstein advises letting the strike happen and recording it; Reinhard consents (「わかった」) | S01-O035, S04-O032 | — | 02 §XI; 04 §III.4; 05 §IV.4 at M02-C07 → LE-06 | PRINC-GREP (consent at line 615) |
| A-03 | OCC-M02-C06-Ⅶ-b | Kircheis hears the rumour of Reinhard's foreknowledge, defends him and imposes a gag order; he cannot answer what he would do if it were true | S01-O036 | — | — | record-level (S01); same section as A-02, a distinct happening |
| A-04 | OCC-M02-C08-Ⅰ-a | Private confrontation over Westerland. Reinhard welcomes Kircheis, then asserts rank. Kircheis answers with the formal-title rupture formula. Reinhard cannot apologize | S01-O037, S11-O020, S13-O003 | S03-O027 (Reinhard recalls Annerose's correction style: re-presents a childhood occurrence, G01-C05 §Ⅱ); S13-O075 (narrator recalls the childhood bully: re-presents an occurrence of the G05-SILVER period) | 02 §XI; 04 §III.4; 05 §IV.4 at M02-C07 → LE-06. キルヒアイス does not occur in M02-C07 | PRINC-GREP |
| A-05 | OCC-M02-C03-Ⅴ-a | After her father's coup, Frederica expects dismissal; Yang keeps her on as aide | S02-O010, S02-O056 | — | 04 §VI.2 at M02-C06 → LE-19 | record-level (S02) |
| A-06 | OCC-M02-C03-Ⅴ-b | In a private corridor, Schönkopf proposes that Yang let the junta purge the government and then take power. Yang says the role does not suit him (柄じゃない), asks only whether Schönkopf has told anyone else, and walks away | S02-O072, S07-O006, S13-O058 | M06-C07 §Ⅲ (the proposal recalled; S13-O058) | 03 §VII.2 rationale → AE-06 | PRINC-WINDOW (line 589) |
| A-07 | OCC-M05-C09-Ⅲ-a | Mittermeyer, bowing, praises Hilda: her intelligence outweighs a fleet's force. Hilda answers modestly | none (found by S01 and S06 in their baseline checks, §8) | OCC-M06-C01-Ⅰ (narrator recap, line 35) | 04 §IV.1 at M06-C02, framed as a joke → LE-08, AE-05 | PRINC-WINDOW (line 259) |
| A-08 | OCC-M09-C09-Ⅱ-a | Franz von Mariendorf tells Hilda he intends to resign | S06-O047 (multi-state; this occurrence only), S13-O070 | — | Conflict C2 (S05 and S13) resolved | PRINC-GREP (line 119) |
| A-09 | OCC-M10-C01-Ⅰ-a | Franz formally tenders his resignation to Reinhard on 3 January, recommending Mittermeyer. Reinhard defers his answer | S05-O114 | — | Conflict C2 resolved: A-08 and A-09 are two steps | PRINC-GREP (line 43) |
| A-10 | OCC-M10-C01-Ⅰ-b | At home, Mittermeyer asks Evangeline whether he could be a politician; she answers that his fairness is a virtue outside the military too | S05-O133, S13-O040 (this occurrence only) | — | 05 §VIII.3 at M10-C02 → LE-27 | SPEC-2 (S04, S05, S13) |
| A-11 | OCC-M01-C04-Ⅰ-a | Trunicht's Astarte memorial speech to a mass audience (Jessica's challenge) | S10-O002 | — | BL5 and S10 conflict C4 resolved: distinct from A-12 | PRINC-GREP (21 Trunicht hits in M01-C04) |
| A-12 | OCC-M07-C02-Ⅲ-a | Trunicht's inauguration ceremony with four young people, told in retrospect | S10-O017 (this occurrence only) | — | 08 §IV.4 at M07-C04 → LE-44 | PRINC-GREP (lines 239–243; 0 hits in M07-C04) |
| A-13 | OCC-M08-C05-Ⅱ-a | Frederica brushes Yang's hair before his departure; the "most handsome man in the universe" exchange | S03-O039 (this occurrence only), S12-O063 (this occurrence only) | — | 04 §VI.2 at M08-C06 → LE-20 | PRINC-GREP (ブラシ; none in M08-C06) |
| A-14 | OCC-M08-C05-Ⅱ-b | Yang refuses a proxy for the meeting with Reinhard and leaves Julian behind; Julian wants to be chosen | S02-O031, S02-O046 | — | — | record-level (S02) |
| A-15 | OCC-M08-C05-Ⅵ-a | Yang, wounded in the attack, thinks it would be wrong (悪い) toward Frederica to die; his last words are an apology | S02-O033, S02-O076, S13-O050 | — | 04 §VI.2 ("unfair"; "last thoughts") → AE-08 | SPEC-1 (S02) for the wording |
| A-16 | OCC-M08-C06-Ⅴ-a | Cazellnu argues to Julian that Frederica should lead the government, crediting Attenborough with the idea | S07-O052, S07-O026 (this occurrence only), S02-O049 | — | 06 §III.6 at M08-C09 → LE-22; 06 §VII.3 → AE-03 | PRINC-GREP (section); split per S02 and S07 |
| A-17 | OCC-M08-C06-Ⅴ-b | Julian consults Frederica; on Mrs Cazellnu's advice she accepts and gives her own reasons | S02-O066, S12-O049 (forms only) | — | 06 §III.6 "political capital" → AE-07 | PRINC-GREP (section); SPEC-2 |
| A-18 | OCC-M09-C08-Ⅳ-a | Reuenthal, dying, shoots Trunicht for smearing the Emperor's dignity; the narrator calls it an outburst of private feeling | S10-O020 | OCC-M09-C09-Ⅱ (the death reported) | 06 §XII.5 at M09-C09 → LE-43; rationale → AE-09 | PRINC-GREP (私的感情の奔出) |
| A-19 | OCC-M10-C09-Ⅳ-a | Rubinsky's "fire festival" | S10-O021 (this occurrence only); S10-O041 is aggregate (Section C) | OCC-M10-C10-Ⅰ (referred back to) | 07 §III.7 at M10-C10 → LE-47 | PRINC-GREP (first at M10-C09 §Ⅳ) |
| A-20 | OCC-M09-C02-Ⅲ-a | Reinhard calls Hilda his "straw" in the night scene | S01-O062, S13-O019 (spans A-20 and A-21) | — | 04 §IV.3–4 at M09-C03 → LE-07 | PRINC-GREP (藁; none in M09-C03) |
| A-21 | OCC-M09-C02-Ⅳ-a | Reinhard's first proposal to Hilda | S01-O063, S13-O019, S13-O020 | — | 04 §IV.3–4 at M09-C03 → LE-07 | PRINC-GREP |
| A-22 | OCC-M10-C07-Ⅳ-a | Mittermeyer addresses the dead Reuenthal: watching from heaven with a drink | S06-O016 (this occurrence only) | — | 04 §VII.4 at M10-C08 → LE-34 | PRINC-GREP (美酒の杯) |

Further splits, notably M08-C05 §Ⅰ, M10-C10 §Ⅰ and M06-C01 §Ⅰ, are made in later revisions of this appendix only where a model claim depends on them.

## B. Locator-grouped occurrences (generated)

One row per locator group. `Scene observations` are the specialist observations whose primary locator falls in the group. `Specialists` counts the distinct specialists among them; it measures interpretive coverage, not support. `Aggregate` counts distributional observations that pool four or more groups and touch this one (Section C).

| Occurrence group | Scene observations | Specialists | Aggregate |
|---|---|---|---|
| OCC-G05-DISHONOR | S01-O023, S01-O024, S01-O025 | 1 | 1 |
| OCC-G05-GOLDEN | S01-O005, S01-O006, S05-O010, S06-O048, S10-O097, S11-O001 | 5 | 0 |
| OCC-G05-MORNING | S03-O001 | 1 | 0 |
| OCC-G05-MORNING-Ⅰ | S01-O007, S06-O038 | 2 | 0 |
| OCC-G05-MORNING-Ⅳ | S01-O008, S03-O001, S11-O022 | 3 | 0 |
| OCC-G05-MORNING-Ⅵ | S01-O009, S01-O078 | 1 | 0 |
| OCC-G05-SILVER | S01-O001, S01-O002, S01-O003, S01-O004, S01-O077, S03-O007, S03-O020, S10-O097, S11-O002, S13-O076 | 5 | 2 |
| OCC-G01-C01-Ⅰ | S01-O081, S11-O002 | 2 | 0 |
| OCC-G01-C01-Ⅱ | S08-O001 | 1 | 1 |
| OCC-G01-C01-Ⅲ | S08-O001 | 1 | 0 |
| OCC-G01-C01-Ⅳ | S01-O015, S08-O001 | 2 | 0 |
| OCC-G01-C02-Ⅰ | S10-O095 | 1 | 0 |
| OCC-G01-C02-Ⅲ | — | 0 | 1 |
| OCC-G01-C02-Ⅳ | S03-O018 | 1 | 0 |
| OCC-G01-C02-Ⅴ | S01-O016 | 1 | 0 |
| OCC-G01-C03-Ⅰ | S03-O015, S03-O022 | 1 | 1 |
| OCC-G01-C03-Ⅱ | S01-O017 | 1 | 1 |
| OCC-G01-C03-Ⅲ | S05-O060 | 1 | 1 |
| OCC-G01-C03-Ⅳ | — | 0 | 1 |
| OCC-G01-C03-Ⅴ | S03-O016, S03-O025, S03-O029, S11-O010 | 2 | 1 |
| OCC-G01-C03-Ⅵ | S06-O035 | 1 | 0 |
| OCC-G01-C04-Ⅰ | S04-O007, S04-O017 | 1 | 0 |
| OCC-G01-C04-Ⅱ | S04-O001, S04-O002, S04-O017, S06-O017, S10-O081, S13-O026 | 4 | 0 |
| OCC-G01-C04-Ⅲ | S04-O017, S13-O026 | 2 | 0 |
| OCC-G01-C04-Ⅳ | S06-O001 | 1 | 0 |
| OCC-G01-C05-Ⅰ | S10-O081 | 1 | 0 |
| OCC-G01-C05-Ⅱ | S03-O001, S03-O019, S03-O020, S03-O027, S11-O002 | 2 | 1 |
| OCC-G01-C05-Ⅲ | S01-O018, S04-O018 | 2 | 0 |
| OCC-G01-C05-Ⅳ | — | 0 | 1 |
| OCC-G01-C05-Ⅴ | S01-O019, S11-O010 | 2 | 0 |
| OCC-G01-C06-Ⅰ | S05-O120 | 1 | 1 |
| OCC-G01-C06-Ⅱ | S01-O020, S05-O120, S11-O010 | 3 | 1 |
| OCC-G01-C06-Ⅲ | S05-O120, S10-O082 | 2 | 1 |
| OCC-G01-C06-Ⅳ | S03-O008 | 1 | 0 |
| OCC-G01-C07-Ⅱ | S01-O022 | 1 | 0 |
| OCC-G01-C07-Ⅳ | S04-O003 | 1 | 0 |
| OCC-G01-C08-Ⅰ | S03-O020 | 1 | 2 |
| OCC-G01-C08-Ⅱ | S02-O005, S10-O001 | 2 | 1 |
| OCC-G01-C09-Ⅰ | S01-O021, S05-O061 | 2 | 0 |
| OCC-G01-C09-Ⅱ | S05-O061 | 1 | 0 |
| OCC-G01-C09-Ⅲ | S05-O061 | 1 | 0 |
| OCC-G02-C01 | S02-O009, S02-O034, S02-O035, S02-O036, S09-O001, S09-O002, S09-O019, S09-O035, S12-O040, S12-O041 | 3 | 4 |
| OCC-G02-C02 | S03-O042, S08-O039, S09-O023, S09-O030 | 3 | 4 |
| OCC-G02-C03 | S02-O036, S03-O035, S03-O043, S03-O044, S09-O003, S09-O020, S09-O021, S09-O059 | 3 | 2 |
| OCC-G02-C04 | S07-O053, S09-O004, S09-O022, S09-O052, S10-O010 | 3 | 0 |
| OCC-G02-C05 | S08-O039, S09-O005, S09-O023 | 2 | 2 |
| OCC-G02-C06 | S02-O037, S08-O039, S12-O041 | 3 | 1 |
| OCC-G02-C07 | S07-O029 | 1 | 0 |
| OCC-G02-C08 | S02-O037, S09-O023, S09-O024 | 2 | 0 |
| OCC-G02-C09 | S03-O058, S09-O035, S12-O040 | 3 | 2 |
| OCC-G03-C01-Ⅱ | S01-O010, S03-O009 | 2 | 0 |
| OCC-G03-C01-Ⅲ | S01-O075 | 1 | 0 |
| OCC-G03-C01-Ⅳ | S01-O012 | 1 | 0 |
| OCC-G03-C02-Ⅰ | — | 0 | 1 |
| OCC-G03-C02-Ⅲ | S07-O001 | 1 | 0 |
| OCC-G03-C02-Ⅳ | S01-O013, S03-O016, S13-O009 | 3 | 0 |
| OCC-G03-C02-Ⅴ | S07-O002 | 1 | 0 |
| OCC-G03-C03-Ⅱ | S07-O003, S09-O006, S09-O018 | 2 | 1 |
| OCC-G03-C04-Ⅰ | — | 0 | 1 |
| OCC-G03-C04-Ⅱ | — | 0 | 1 |
| OCC-G03-C04-Ⅲ | S09-O007 | 1 | 0 |
| OCC-G03-C05-Ⅰ | S01-O026, S11-O022, S13-O009 | 3 | 0 |
| OCC-G03-C05-Ⅱ | S03-O003, S03-O005, S03-O025 | 1 | 0 |
| OCC-G03-C05-Ⅴ | S01-O027, S03-O004, S03-O021 | 2 | 0 |
| OCC-G03-C06-Ⅱ | S01-O065, S03-O006, S03-O033 | 2 | 0 |
| OCC-G03-C06-Ⅲ | S05-O040, S11-O015, S11-O042 | 2 | 0 |
| OCC-G03-C07-Ⅰ | S01-O011 | 1 | 0 |
| OCC-G03-C07-Ⅱ | S08-O057 | 1 | 3 |
| OCC-G03-C07-Ⅲ | — | 0 | 1 |
| OCC-G03-C07-Ⅳ | S01-O076 | 1 | 1 |
| OCC-G03-C08-Ⅰ | S01-O014, S05-O041 | 2 | 0 |
| OCC-G03-C08-Ⅱ | S05-O001, S07-O050 | 2 | 1 |
| OCC-G03-C08-Ⅴ | S09-O008 | 1 | 0 |
| OCC-G04-C01-Ⅰ | — | 0 | 1 |
| OCC-G04-C01-Ⅱ | S02-O001, S07-O036, S13-O056 | 3 | 0 |
| OCC-G04-C02-Ⅲ | — | 0 | 1 |
| OCC-G04-C02-Ⅳ | S07-O036, S09-O043 | 2 | 1 |
| OCC-G04-C04-Ⅰ | — | 0 | 2 |
| OCC-G04-C04-Ⅱ | S02-O002, S07-O020, S12-O015 | 3 | 3 |
| OCC-G04-C04-Ⅳ | S08-O018, S09-O073, S12-O191 | 3 | 1 |
| OCC-G04-C05-Ⅰ | S08-O033 | 1 | 0 |
| OCC-G04-C05-Ⅲ | S09-O062 | 1 | 2 |
| OCC-G04-C06-Ⅰ | S02-O003, S08-O033 | 2 | 1 |
| OCC-G04-C06-Ⅱ | S08-O033, S09-O062 | 2 | 0 |
| OCC-G04-C07-Ⅰ | — | 0 | 1 |
| OCC-G04-C07-Ⅱ | S12-O006 | 1 | 0 |
| OCC-G04-C07-Ⅲ | S08-O023, S09-O058 | 2 | 0 |
| OCC-G04-C07-Ⅳ | S08-O023, S09-O058 | 2 | 1 |
| OCC-G04-C07-Ⅴ | S08-O023 | 1 | 0 |
| OCC-G04-C08-Ⅱ | — | 0 | 2 |
| OCC-G04-C08-Ⅲ | S02-O004, S09-O062 | 2 | 1 |
| OCC-G04-C09-Ⅰ | — | 0 | 2 |
| OCC-G04-C09-Ⅱ | S09-O033, S09-O044 | 1 | 1 |
| OCC-G04-C09-Ⅳ | S07-O020 | 1 | 1 |
| OCC-G04-C09-Ⅴ | S07-O020, S09-O034, S12-O015 | 3 | 1 |
| OCC-M01-C01 | S03-O052 | 1 | 0 |
| OCC-M01-C01-Ⅰ | S01-O028, S05-O080, S05-O100, S06-O045 | 3 | 0 |
| OCC-M01-C01-Ⅱ | S01-O006, S03-O023, S05-O080, S11-O001, S11-O019 | 4 | 1 |
| OCC-M01-C02-Ⅰ | S05-O080 | 1 | 0 |
| OCC-M01-C02-Ⅲ | S05-O100 | 1 | 0 |
| OCC-M01-C02-Ⅳ | S05-O100 | 1 | 0 |
| OCC-M01-C02-Ⅶ | S01-O029 | 1 | 0 |
| OCC-M01-C03-Ⅰ | S10-O030, S10-O060 | 1 | 0 |
| OCC-M01-C03-Ⅲ | S01-O030, S03-O024, S03-O028, S11-O022, S11-O023, S13-O008 | 4 | 2 |
| OCC-M01-C04-Ⅰ | S08-O019, S10-O002, S10-O003, S12-O033, S12-O200, S12-O201 | 3 | 1 |
| OCC-M01-C04-Ⅱ | S08-O020, S09-O072, S12-O033, S12-O191 | 3 | 0 |
| OCC-M01-C04-Ⅲ | S02-O007, S02-O038, S03-O041, S03-O058, S10-O004 | 3 | 3 |
| OCC-M01-C04-Ⅳ | S10-O004, S12-O019, S12-O230 | 2 | 0 |
| OCC-M01-C05-Ⅰ | S09-O056, S13-O060 | 2 | 4 |
| OCC-M01-C05-Ⅱ | S02-O006, S02-O055, S03-O039, S07-O004, S08-O029, S09-O018, S09-O061, S12-O011 | 6 | 4 |
| OCC-M01-C05-Ⅳ | S04-O030 | 1 | 2 |
| OCC-M01-C06-Ⅰ | S05-O110 | 1 | 0 |
| OCC-M01-C06-Ⅱ | S04-O031, S11-O021, S11-O034, S11-O035 | 2 | 0 |
| OCC-M01-C06-Ⅲ | S11-O017 | 1 | 0 |
| OCC-M01-C06-Ⅳ | S01-O031, S11-O019, S13-O001, S13-O022 | 3 | 0 |
| OCC-M01-C06-Ⅵ | S08-O052 | 1 | 0 |
| OCC-M01-C06-Ⅶ | S08-O052, S10-O005 | 2 | 1 |
| OCC-M01-C06-Ⅷ | S03-O039, S07-O005, S08-O014, S09-O075 | 4 | 3 |
| OCC-M01-C06-Ⅸ | S08-O021 | 1 | 1 |
| OCC-M01-C07-Ⅰ | S10-O031, S11-O048 | 2 | 0 |
| OCC-M01-C07-Ⅲ | S08-O002, S08-O015, S08-O058 | 1 | 1 |
| OCC-M01-C07-Ⅳ | S08-O058 | 1 | 0 |
| OCC-M01-C08-Ⅰ | S07-O037, S08-O059, S12-O234 | 3 | 1 |
| OCC-M01-C08-Ⅱ | S10-O005 | 1 | 0 |
| OCC-M01-C08-Ⅲ | S08-O003, S08-O015, S09-O077 | 2 | 0 |
| OCC-M01-C08-Ⅵ | S05-O002 | 1 | 0 |
| OCC-M01-C09-Ⅰ | S05-O070 | 1 | 1 |
| OCC-M01-C09-Ⅱ | S03-O038, S05-O070, S11-O018, S13-O002 | 4 | 1 |
| OCC-M01-C10-Ⅰ | S10-O006 | 1 | 0 |
| OCC-M01-C10-Ⅱ | S01-O032, S05-O121 | 2 | 0 |
| OCC-M01-C10-Ⅲ | S10-O032 | 1 | 0 |
| OCC-M01-C10-Ⅴ | S02-O008 | 1 | 0 |
| OCC-M02-C01-Ⅱ | — | 0 | 3 |
| OCC-M02-C01-Ⅴ | S08-O021, S09-O073, S12-O191, S13-O062 | 4 | 0 |
| OCC-M02-C02-Ⅱ | S06-O024, S11-O037 | 2 | 0 |
| OCC-M02-C02-Ⅲ | S01-O033, S11-O024, S13-O045 | 3 | 0 |
| OCC-M02-C02-Ⅳ | S01-O033, S05-O111, S11-O011, S13-O015 | 4 | 0 |
| OCC-M02-C02-Ⅵ | S05-O101, S10-O083, S10-O090 | 2 | 2 |
| OCC-M02-C02-Ⅶ | S10-O083 | 1 | 0 |
| OCC-M02-C03-Ⅰ | S08-O004, S08-O005, S08-O060, S13-O060 | 2 | 2 |
| OCC-M02-C03-Ⅲ | — | 0 | 1 |
| OCC-M02-C03-Ⅳ | S08-O016 | 1 | 1 |
| OCC-M02-C03-Ⅴ | S02-O010, S02-O056, S02-O072, S07-O006, S08-O016, S13-O058 | 4 | 3 |
| OCC-M02-C04-Ⅰ | S05-O102, S10-O084, S10-O090, S11-O046 | 3 | 0 |
| OCC-M02-C04-Ⅱ | S05-O102 | 1 | 0 |
| OCC-M02-C04-Ⅲ | S08-O041, S09-O070 | 2 | 0 |
| OCC-M02-C05-Ⅰ | S07-O007, S08-O036, S09-O009, S12-O034 | 4 | 1 |
| OCC-M02-C05-Ⅲ | S07-O008, S08-O029, S09-O025 | 3 | 0 |
| OCC-M02-C05-Ⅳ | S08-O022 | 1 | 2 |
| OCC-M02-C05-Ⅴ | S02-O011, S02-O039, S08-O025, S09-O076, S09-O078 | 3 | 1 |
| OCC-M02-C06 | S01-O034 | 1 | 0 |
| OCC-M02-C06-Ⅰ | S05-O030, S10-O091 | 2 | 0 |
| OCC-M02-C06-Ⅱ | S10-O091 | 1 | 0 |
| OCC-M02-C06-Ⅵ | S10-O085 | 1 | 0 |
| OCC-M02-C06-Ⅶ | S01-O035, S01-O036, S04-O032 | 2 | 0 |
| OCC-M02-C07-Ⅰ | S08-O041, S09-O070, S10-O033 | 3 | 0 |
| OCC-M02-C07-Ⅱ | — | 0 | 1 |
| OCC-M02-C07-Ⅲ | S02-O012, S08-O017, S08-O037, S12-O034 | 3 | 2 |
| OCC-M02-C07-Ⅴ | S02-O013, S02-O057, S08-O025, S12-O018 | 3 | 7 |
| OCC-M02-C08-Ⅰ | S01-O037, S03-O027, S11-O019, S11-O020, S13-O003, S13-O075 | 4 | 1 |
| OCC-M02-C08-Ⅱ | S01-O038, S04-O005, S04-O033, S05-O081, S05-O103, S05-O122, S06-O004, S10-O086, S11-O028, S13-O004 | 7 | 1 |
| OCC-M02-C08-Ⅳ | — | 0 | 1 |
| OCC-M02-C09 | S08-O021 | 1 | 0 |
| OCC-M02-C09-Ⅰ | S01-O039, S05-O082, S11-O044, S13-O005, S13-O006 | 4 | 0 |
| OCC-M02-C09-Ⅱ | S01-O040, S04-O004, S04-O020, S04-O033, S05-O122, S06-O023 | 4 | 0 |
| OCC-M02-C09-Ⅲ | S01-O040, S01-O041, S04-O020, S04-O033, S05-O122, S11-O023, S11-O035, S13-O010, S13-O023, S13-O027 | 5 | 0 |
| OCC-M02-C09-Ⅳ | S02-O014, S02-O015, S10-O008, S12-O004, S13-O062 | 4 | 2 |
| OCC-M02-C09-Ⅴ | S02-O014, S13-O048, S13-O062 | 2 | 1 |
| OCC-M02-C09-Ⅵ | S05-O104, S07-O038, S07-O044, S10-O009, S13-O061 | 4 | 2 |
| OCC-M02-C09-Ⅶ | — | 0 | 1 |
| OCC-M03-C01-Ⅰ | S02-O019 | 1 | 0 |
| OCC-M03-C01-Ⅱ | S07-O021 | 1 | 1 |
| OCC-M03-C01-Ⅲ | S07-O045, S12-O017, S13-O061 | 3 | 1 |
| OCC-M03-C01-Ⅳ | S02-O075 | 1 | 0 |
| OCC-M03-C02 | S04-O005 | 1 | 0 |
| OCC-M03-C02-Ⅲ | S04-O005, S04-O034, S05-O003 | 2 | 0 |
| OCC-M03-C02-Ⅳ | S04-O006, S04-O007, S04-O019, S05-O130, S06-O002, S06-O003, S06-O021, S11-O029, S13-O034 | 5 | 1 |
| OCC-M03-C02-Ⅴ | S04-O035, S06-O025 | 2 | 2 |
| OCC-M03-C03-Ⅱ | S03-O045, S03-O054, S03-O058, S09-O045, S12-O003, S13-O048, S13-O056 | 4 | 7 |
| OCC-M03-C03-Ⅲ | S10-O034 | 1 | 0 |
| OCC-M03-C03-Ⅳ | S10-O033, S10-O034, S10-O050, S11-O049 | 2 | 0 |
| OCC-M03-C04 | — | 0 | 1 |
| OCC-M03-C04-Ⅰ | S10-O051 | 1 | 0 |
| OCC-M03-C04-Ⅱ | S01-O042, S06-O035, S10-O100 | 3 | 1 |
| OCC-M03-C04-Ⅲ | S01-O042, S03-O034 | 2 | 0 |
| OCC-M03-C04-Ⅳ | S06-O044 | 1 | 0 |
| OCC-M03-C04-Ⅴ | S01-O043, S13-O027 | 2 | 2 |
| OCC-M03-C05-Ⅰ | S08-O049, S09-O018, S09-O064 | 2 | 2 |
| OCC-M03-C05-Ⅱ | — | 0 | 2 |
| OCC-M03-C05-Ⅲ | — | 0 | 1 |
| OCC-M03-C05-Ⅳ | S02-O016, S02-O058, S12-O006, S12-O011 | 2 | 0 |
| OCC-M03-C06-Ⅰ | — | 0 | 3 |
| OCC-M03-C06-Ⅱ | S02-O016, S02-O058, S09-O057, S09-O064 | 2 | 1 |
| OCC-M03-C06-Ⅲ | S08-O053, S09-O057, S09-O064 | 2 | 1 |
| OCC-M03-C06-Ⅳ | S12-O006 | 1 | 1 |
| OCC-M03-C06-Ⅴ | S02-O017, S09-O074, S12-O022, S12-O210 | 3 | 4 |
| OCC-M03-C07-Ⅰ | S05-O004, S07-O045 | 2 | 1 |
| OCC-M03-C07-Ⅱ | S09-O078 | 1 | 2 |
| OCC-M03-C07-Ⅲ | — | 0 | 2 |
| OCC-M03-C07-Ⅳ | S04-O040, S05-O005 | 2 | 0 |
| OCC-M03-C07-Ⅴ | S04-O040, S05-O005, S05-O006 | 2 | 0 |
| OCC-M03-C07-Ⅵ | S10-O052 | 1 | 0 |
| OCC-M03-C08-Ⅰ | S12-O121 | 1 | 0 |
| OCC-M03-C08-Ⅱ | S05-O007 | 1 | 1 |
| OCC-M03-C08-Ⅲ | S05-O008 | 1 | 1 |
| OCC-M03-C08-Ⅳ | S05-O008 | 1 | 0 |
| OCC-M03-C08-Ⅴ | S05-O009 | 1 | 0 |
| OCC-M03-C08-Ⅵ | S04-O041, S05-O009 | 2 | 0 |
| OCC-M03-C09-Ⅰ | S09-O054 | 1 | 3 |
| OCC-M03-C09-Ⅱ | S10-O035, S10-O052 | 1 | 0 |
| OCC-M03-C09-Ⅲ | S01-O044, S04-O041, S11-O038 | 3 | 1 |
| OCC-M03-C09-Ⅳ | S03-O008, S10-O100 | 2 | 1 |
| OCC-M03-C09-Ⅴ | S02-O018, S02-O040 | 1 | 2 |
| OCC-M03-C09-Ⅵ | — | 0 | 1 |
| OCC-M04-C01-Ⅰ | S13-O011 | 1 | 1 |
| OCC-M04-C01-Ⅱ | S01-O045, S13-O011, S13-O012, S13-O047 | 2 | 0 |
| OCC-M04-C01-Ⅲ | S10-O061, S11-O051 | 2 | 0 |
| OCC-M04-C02-Ⅰ | S10-O061 | 1 | 0 |
| OCC-M04-C02-Ⅳ | S01-O046, S06-O026 | 2 | 0 |
| OCC-M04-C02-Ⅵ | S05-O042, S10-O062, S10-O105 | 2 | 0 |
| OCC-M04-C03-Ⅰ | S05-O042 | 1 | 0 |
| OCC-M04-C03-Ⅱ | S06-O005 | 1 | 0 |
| OCC-M04-C03-Ⅲ | S10-O036, S10-O053, S10-O070 | 1 | 0 |
| OCC-M04-C03-Ⅳ | S10-O105 | 1 | 0 |
| OCC-M04-C04-Ⅰ | S09-O010 | 1 | 0 |
| OCC-M04-C04-Ⅱ | S07-O046, S10-O012, S12-O081, S12-O090, S12-O200 | 3 | 2 |
| OCC-M04-C04-Ⅲ | S09-O053 | 1 | 1 |
| OCC-M04-C04-Ⅴ | S07-O009, S12-O026 | 2 | 5 |
| OCC-M04-C05-Ⅰ | S08-O053, S09-O074, S10-O012, S10-O105 | 3 | 0 |
| OCC-M04-C05-Ⅱ | S02-O020, S02-O041, S02-O060, S03-O057, S12-O001, S12-O011, S13-O049, S13-O054 | 4 | 5 |
| OCC-M04-C05-Ⅲ | S08-O049, S12-O003 | 2 | 2 |
| OCC-M04-C05-Ⅳ | S02-O042 | 1 | 4 |
| OCC-M04-C06-Ⅰ | S06-O019, S06-O036, S11-O029, S13-O035 | 3 | 1 |
| OCC-M04-C06-Ⅱ | — | 0 | 1 |
| OCC-M04-C06-Ⅲ | — | 0 | 1 |
| OCC-M04-C06-Ⅳ | S04-O010, S04-O016, S04-O021, S04-O043, S05-O055, S06-O010, S06-O027, S11-O052 | 4 | 1 |
| OCC-M04-C06-Ⅴ | S10-O036 | 1 | 0 |
| OCC-M04-C07-Ⅰ | S03-O048 | 1 | 2 |
| OCC-M04-C07-Ⅲ | S03-O043 | 1 | 3 |
| OCC-M04-C07-Ⅳ | S10-O054 | 1 | 0 |
| OCC-M04-C07-Ⅴ | S10-O054, S11-O050 | 2 | 0 |
| OCC-M04-C08 | S04-O021 | 1 | 0 |
| OCC-M04-C08-Ⅰ | S12-O121 | 1 | 1 |
| OCC-M04-C08-Ⅲ | S04-O021 | 1 | 0 |
| OCC-M04-C08-Ⅳ | S04-O022, S07-O010, S12-O030 | 3 | 0 |
| OCC-M04-C08-Ⅴ | S07-O010, S12-O026 | 2 | 2 |
| OCC-M04-C09-Ⅱ | S10-O037, S10-O055 | 1 | 0 |
| OCC-M04-C09-Ⅳ | S08-O049 | 1 | 2 |
| OCC-M05-C01-Ⅰ | S04-O016, S04-O043 | 1 | 0 |
| OCC-M05-C01-Ⅱ | S10-O013 | 1 | 1 |
| OCC-M05-C02-Ⅰ | — | 0 | 3 |
| OCC-M05-C02-Ⅱ | — | 0 | 2 |
| OCC-M05-C02-Ⅲ | S05-O011, S05-O031, S08-O040, S11-O041 | 3 | 0 |
| OCC-M05-C02-Ⅳ | S05-O012, S13-O054, S13-O059 | 2 | 0 |
| OCC-M05-C02-Ⅴ | S05-O012, S12-O025 | 2 | 0 |
| OCC-M05-C02-Ⅵ | S05-O012, S09-O011 | 2 | 0 |
| OCC-M05-C03-Ⅰ | S08-O050 | 1 | 0 |
| OCC-M05-C03-Ⅱ | — | 0 | 1 |
| OCC-M05-C03-Ⅳ | S10-O038, S10-O071 | 1 | 2 |
| OCC-M05-C04-Ⅰ | — | 0 | 1 |
| OCC-M05-C04-Ⅱ | S08-O012 | 1 | 1 |
| OCC-M05-C04-Ⅲ | S08-O012 | 1 | 0 |
| OCC-M05-C04-Ⅳ | S05-O071, S08-O006 | 2 | 0 |
| OCC-M05-C04-Ⅴ | S08-O030 | 1 | 0 |
| OCC-M05-C05-Ⅰ | S12-O029 | 1 | 1 |
| OCC-M05-C05-Ⅱ | S12-O009, S12-O043, S12-O049 | 1 | 3 |
| OCC-M05-C05-Ⅲ | — | 0 | 2 |
| OCC-M05-C05-Ⅳ | S01-O074, S11-O009 | 2 | 2 |
| OCC-M05-C06-Ⅱ | — | 0 | 2 |
| OCC-M05-C06-Ⅲ | S04-O008, S05-O020, S06-O006 | 3 | 0 |
| OCC-M05-C06-Ⅳ | S05-O020 | 1 | 0 |
| OCC-M05-C06-Ⅴ | S01-O047, S11-O012, S11-O014 | 2 | 1 |
| OCC-M05-C07-Ⅰ | — | 0 | 4 |
| OCC-M05-C07-Ⅱ | S02-O021, S02-O043, S02-O061, S12-O001, S12-O002, S12-O012, S12-O062, S12-O080, S12-O090, S13-O052, S13-O066 | 3 | 3 |
| OCC-M05-C07-Ⅲ | S12-O025 | 1 | 4 |
| OCC-M05-C08-Ⅱ | S07-O030, S08-O040, S09-O026, S12-O082, S13-O066 | 5 | 1 |
| OCC-M05-C08-Ⅲ | S01-O048, S01-O079 | 1 | 2 |
| OCC-M05-C08-Ⅳ | S01-O048, S04-O042 | 2 | 0 |
| OCC-M05-C09 | S02-O072 | 1 | 0 |
| OCC-M05-C09-Ⅰ | S01-O049, S02-O022, S07-O011, S07-O022, S09-O041, S12-O026 | 5 | 4 |
| OCC-M05-C09-Ⅱ | S01-O049, S04-O008, S04-O023 | 2 | 0 |
| OCC-M05-C09-Ⅲ | S04-O009, S10-O014, S12-O121 | 3 | 1 |
| OCC-M05-C09-Ⅳ | S02-O044, S07-O012, S07-O040, S07-O047, S12-O017, S12-O062 | 3 | 1 |
| OCC-M05-C10-Ⅱ | S01-O050, S02-O024, S08-O007, S11-O014, S12-O020, S12-O021, S13-O032, S13-O063 | 6 | 3 |
| OCC-M05-C10-Ⅲ | S01-O051, S04-O034, S08-O050, S10-O015 | 4 | 0 |
| OCC-M06-C01-Ⅰ | S01-O052, S03-O030 | 2 | 3 |
| OCC-M06-C01-Ⅱ | S04-O034, S05-O112, S06-O028 | 3 | 3 |
| OCC-M06-C01-Ⅲ | S01-O053 | 1 | 2 |
| OCC-M06-C01-Ⅳ | S01-O053, S05-O043, S10-O016 | 3 | 4 |
| OCC-M06-C01-Ⅴ | S01-O053, S05-O043 | 2 | 0 |
| OCC-M06-C02-Ⅰ | S02-O025 | 1 | 2 |
| OCC-M06-C02-Ⅱ | S05-O013, S05-O014, S05-O062, S06-O048 | 2 | 0 |
| OCC-M06-C02-Ⅲ | S02-O026, S03-O036 | 2 | 1 |
| OCC-M06-C02-Ⅳ | S03-O036, S07-O041, S09-O046 | 3 | 0 |
| OCC-M06-C02-Ⅴ | S03-O038, S12-O013 | 2 | 1 |
| OCC-M06-C03-Ⅰ | S02-O045 | 1 | 0 |
| OCC-M06-C03-Ⅱ | S07-O031, S08-O044 | 2 | 3 |
| OCC-M06-C03-Ⅲ | S08-O042, S09-O029 | 2 | 2 |
| OCC-M06-C04 | S04-O020 | 1 | 0 |
| OCC-M06-C04-Ⅰ | S01-O054, S03-O032, S13-O024 | 3 | 0 |
| OCC-M06-C04-Ⅱ | S04-O006, S04-O024, S05-O131, S06-O007, S06-O018, S06-O023, S10-O017, S13-O036 | 5 | 2 |
| OCC-M06-C04-Ⅲ | S04-O024, S13-O037 | 2 | 0 |
| OCC-M06-C05-Ⅰ | S01-O051, S05-O062 | 2 | 0 |
| OCC-M06-C05-Ⅱ | S02-O063, S05-O015, S12-O232 | 3 | 0 |
| OCC-M06-C05-Ⅲ | S02-O027, S02-O062, S03-O037, S03-O047, S03-O054, S08-O054 | 3 | 4 |
| OCC-M06-C05-Ⅳ | S07-O013, S07-O014, S07-O023 | 1 | 1 |
| OCC-M06-C05-Ⅴ | S12-O022, S12-O210 | 1 | 1 |
| OCC-M06-C06-Ⅰ | S02-O045 | 1 | 0 |
| OCC-M06-C06-Ⅱ | S05-O021, S05-O022, S11-O040 | 2 | 1 |
| OCC-M06-C06-Ⅲ | S07-O031 | 1 | 0 |
| OCC-M06-C06-Ⅳ | S07-O031 | 1 | 1 |
| OCC-M06-C07-Ⅰ | S02-O062, S08-O055 | 2 | 1 |
| OCC-M06-C07-Ⅱ | S05-O016, S06-O048, S08-O055 | 3 | 0 |
| OCC-M06-C07-Ⅲ | S03-O040, S05-O016, S07-O015, S07-O023, S08-O055, S12-O022, S12-O233, S13-O053, S13-O058 | 6 | 5 |
| OCC-M06-C07-Ⅳ | S02-O028, S05-O016, S12-O063, S13-O053 | 4 | 2 |
| OCC-M06-C08-Ⅰ | S05-O023 | 1 | 2 |
| OCC-M06-C08-Ⅱ | S05-O044, S05-O056, S05-O063, S05-O075 | 1 | 0 |
| OCC-M06-C08-Ⅲ | S03-O010 | 1 | 1 |
| OCC-M06-C08-Ⅳ | S07-O016, S07-O041, S13-O059 | 2 | 3 |
| OCC-M07-C01-Ⅰ | S04-O016, S04-O025, S13-O041 | 2 | 1 |
| OCC-M07-C01-Ⅱ | S13-O028 | 1 | 0 |
| OCC-M07-C01-Ⅲ | S03-O032 | 1 | 0 |
| OCC-M07-C01-Ⅴ | S05-O090, S06-O022, S06-O032 | 2 | 1 |
| OCC-M07-C02-Ⅰ | S02-O029, S07-O024 | 2 | 0 |
| OCC-M07-C02-Ⅱ | S02-O029, S02-O064, S09-O036 | 2 | 4 |
| OCC-M07-C02-Ⅲ | S10-O017 | 1 | 0 |
| OCC-M07-C02-Ⅴ | S03-O054, S08-O008 | 2 | 1 |
| OCC-M07-C03 | — | 0 | 1 |
| OCC-M07-C03-Ⅰ | S05-O072 | 1 | 1 |
| OCC-M07-C03-Ⅱ | S05-O072, S08-O011, S08-O026, S08-O031, S12-O160 | 3 | 3 |
| OCC-M07-C03-Ⅲ | S05-O091 | 1 | 1 |
| OCC-M07-C04-Ⅲ | S12-O064, S13-O054, S13-O060, S13-O061 | 2 | 3 |
| OCC-M07-C04-Ⅳ | S08-O043, S09-O071 | 2 | 2 |
| OCC-M07-C05-Ⅰ | S09-O012, S09-O027, S09-O030, S09-O066 | 1 | 1 |
| OCC-M07-C05-Ⅱ | S05-O032 | 1 | 1 |
| OCC-M07-C05-Ⅲ | S09-O055 | 1 | 1 |
| OCC-M07-C05-Ⅳ | S05-O033 | 1 | 0 |
| OCC-M07-C06 | — | 0 | 1 |
| OCC-M07-C06-Ⅰ | S01-O055 | 1 | 2 |
| OCC-M07-C06-Ⅱ | S08-O009, S08-O026, S08-O032, S12-O231 | 2 | 2 |
| OCC-M07-C06-Ⅴ | S08-O010, S12-O122 | 2 | 0 |
| OCC-M07-C07-Ⅰ | S01-O056, S05-O033 | 2 | 0 |
| OCC-M07-C07-Ⅱ | S08-O056, S11-O012, S11-O039 | 2 | 1 |
| OCC-M07-C07-Ⅳ | S11-O033 | 1 | 0 |
| OCC-M07-C08-Ⅰ | S02-O030, S02-O064, S03-O040, S07-O032, S07-O042, S09-O047, S12-O063 | 5 | 2 |
| OCC-M07-C08-Ⅱ | S08-O045, S09-O013, S09-O068, S12-O074, S13-O064 | 4 | 1 |
| OCC-M07-C08-Ⅲ | S07-O016, S08-O045, S09-O014, S09-O026, S09-O027, S12-O082, S13-O065 | 5 | 1 |
| OCC-M07-C08-Ⅳ | S12-O002 | 1 | 0 |
| OCC-M07-C08-Ⅴ | S02-O023 | 1 | 1 |
| OCC-M07-C09-Ⅰ | S04-O007, S04-O010, S04-O026, S04-O044, S13-O029 | 2 | 4 |
| OCC-M07-C09-Ⅱ | S04-O026, S04-O044, S11-O033, S13-O029 | 3 | 0 |
| OCC-M07-C09-Ⅳ | S06-O036, S06-O039, S10-O017 | 2 | 1 |
| OCC-M07-C09-Ⅴ | S01-O057 | 1 | 1 |
| OCC-M07-C09-Ⅵ | S10-O039, S10-O072 | 1 | 1 |
| OCC-M08-C01-Ⅰ | S01-O058 | 1 | 1 |
| OCC-M08-C01-Ⅱ | S01-O058, S10-O064 | 2 | 1 |
| OCC-M08-C01-Ⅲ | S04-O014, S13-O042 | 2 | 0 |
| OCC-M08-C02-Ⅰ | S07-O025 | 1 | 1 |
| OCC-M08-C02-Ⅱ | S02-O073 | 1 | 0 |
| OCC-M08-C02-Ⅲ | S03-O046, S08-O046, S09-O037, S09-O048, S09-O068, S09-O078, S12-O112, S12-O232, S13-O067 | 5 | 2 |
| OCC-M08-C02-Ⅳ | S07-O048, S09-O048, S12-O017 | 3 | 2 |
| OCC-M08-C02-Ⅴ | — | 0 | 3 |
| OCC-M08-C02-Ⅵ | S08-O060 | 1 | 0 |
| OCC-M08-C03-Ⅱ | S05-O064, S05-O073, S05-O074, S05-O083 | 1 | 0 |
| OCC-M08-C03-Ⅲ | S07-O025 | 1 | 0 |
| OCC-M08-C03-Ⅳ | S05-O084, S08-O046, S12-O182, S13-O064 | 4 | 1 |
| OCC-M08-C03-Ⅴ | S05-O084, S06-O045, S11-O012, S11-O039 | 3 | 0 |
| OCC-M08-C04 | S03-O052 | 1 | 0 |
| OCC-M08-C04-Ⅰ | S09-O059 | 1 | 2 |
| OCC-M08-C04-Ⅲ | S11-O033 | 1 | 0 |
| OCC-M08-C04-Ⅳ | S12-O030 | 1 | 1 |
| OCC-M08-C04-Ⅴ | S05-O092, S08-O032 | 2 | 0 |
| OCC-M08-C05-Ⅰ | S01-O059, S02-O074, S04-O014, S04-O037, S13-O017, S13-O025, S13-O043, S13-O072 | 4 | 6 |
| OCC-M08-C05-Ⅱ | S02-O031, S02-O046, S03-O039, S09-O041, S12-O001, S12-O063 | 4 | 2 |
| OCC-M08-C05-Ⅲ | S08-O060 | 1 | 0 |
| OCC-M08-C05-Ⅳ | S02-O032 | 1 | 0 |
| OCC-M08-C05-Ⅴ | S08-O035, S09-O063, S12-O007, S12-O233 | 3 | 3 |
| OCC-M08-C05-Ⅵ | S02-O033, S02-O073, S02-O076, S12-O025, S13-O050 | 3 | 1 |
| OCC-M08-C06-Ⅰ | S02-O047, S09-O067 | 2 | 3 |
| OCC-M08-C06-Ⅲ | S02-O048, S07-O017, S09-O017, S13-O055 | 4 | 2 |
| OCC-M08-C06-Ⅳ | S02-O065, S07-O033, S07-O042, S09-O028, S09-O049, S13-O055, S13-O057, S13-O066 | 4 | 2 |
| OCC-M08-C06-Ⅴ | S02-O049, S02-O066, S02-O076, S07-O026, S07-O042, S07-O052, S12-O049, S13-O055 | 4 | 4 |
| OCC-M08-C06-Ⅵ | S02-O050, S07-O048, S08-O027, S09-O038, S09-O060, S12-O044 | 5 | 3 |
| OCC-M08-C07-Ⅰ | S11-O026, S13-O018 | 2 | 1 |
| OCC-M08-C07-Ⅱ | S06-O008 | 1 | 0 |
| OCC-M08-C07-Ⅲ | S06-O009 | 1 | 0 |
| OCC-M08-C07-Ⅳ | S01-O060, S03-O009, S13-O073 | 3 | 1 |
| OCC-M08-C08-Ⅰ | S05-O024, S05-O034, S05-O057, S05-O062, S05-O075, S06-O041, S10-O040 | 3 | 3 |
| OCC-M08-C08-Ⅱ | S05-O035, S05-O057, S10-O040, S10-O064, S10-O072 | 2 | 1 |
| OCC-M08-C08-Ⅲ | S10-O018 | 1 | 0 |
| OCC-M08-C09-Ⅰ | S04-O045, S13-O063 | 2 | 3 |
| OCC-M08-C09-Ⅱ | — | 0 | 1 |
| OCC-M08-C09-Ⅲ | S02-O051, S02-O067, S02-O071, S07-O051, S12-O067 | 3 | 6 |
| OCC-M09-C01-Ⅰ | S08-O047 | 1 | 2 |
| OCC-M09-C01-Ⅱ | S02-O068, S07-O026, S07-O033, S09-O028, S09-O039, S12-O083 | 4 | 3 |
| OCC-M09-C01-Ⅲ | S02-O052, S07-O018, S07-O043, S13-O051 | 3 | 1 |
| OCC-M09-C01-Ⅳ | — | 0 | 1 |
| OCC-M09-C01-Ⅴ | S10-O019 | 1 | 1 |
| OCC-M09-C02-Ⅰ | S04-O006, S04-O013, S06-O011, S13-O030, S13-O040 | 3 | 1 |
| OCC-M09-C02-Ⅱ | S01-O061, S04-O048, S05-O045 | 3 | 0 |
| OCC-M09-C02-Ⅲ | S01-O062, S13-O019 | 2 | 1 |
| OCC-M09-C02-Ⅳ | S01-O063, S03-O012, S05-O113, S11-O024, S13-O019, S13-O020, S13-O045 | 5 | 1 |
| OCC-M09-C02-Ⅴ | S01-O063, S13-O019 | 2 | 0 |
| OCC-M09-C03-Ⅱ | S13-O068 | 1 | 1 |
| OCC-M09-C03-Ⅲ | S10-O019 | 1 | 1 |
| OCC-M09-C03-Ⅳ | — | 0 | 1 |
| OCC-M09-C03-Ⅴ | S02-O068, S07-O018, S09-O015, S09-O050, S09-O069, S12-O074 | 4 | 4 |
| OCC-M09-C04-Ⅰ | S01-O064, S03-O014, S06-O015, S06-O033, S06-O041, S13-O069 | 4 | 3 |
| OCC-M09-C04-Ⅱ | S05-O058 | 1 | 3 |
| OCC-M09-C04-Ⅳ | S04-O012, S06-O030 | 2 | 0 |
| OCC-M09-C04-Ⅴ | S04-O027 | 1 | 0 |
| OCC-M09-C05-Ⅰ | S07-O034, S09-O029, S09-O031, S09-O040 | 2 | 0 |
| OCC-M09-C05-Ⅱ | S04-O046, S05-O036, S06-O030, S06-O041 | 3 | 1 |
| OCC-M09-C05-Ⅲ | S04-O046, S05-O036 | 2 | 0 |
| OCC-M09-C05-Ⅳ | S06-O018, S10-O019 | 2 | 1 |
| OCC-M09-C05-Ⅴ | — | 0 | 1 |
| OCC-M09-C06-Ⅰ | S01-O066, S04-O011 | 2 | 0 |
| OCC-M09-C06-Ⅱ | S04-O011, S05-O046, S06-O014 | 3 | 1 |
| OCC-M09-C06-Ⅴ | S05-O132, S06-O012 | 2 | 0 |
| OCC-M09-C07-Ⅰ | S01-O066 | 1 | 1 |
| OCC-M09-C07-Ⅱ | S04-O012, S04-O027, S13-O027, S13-O038 | 2 | 0 |
| OCC-M09-C07-Ⅲ | — | 0 | 1 |
| OCC-M09-C07-Ⅴ | — | 0 | 1 |
| OCC-M09-C07-Ⅵ | S08-O028, S09-O032, S09-O038, S09-O060 | 2 | 5 |
| OCC-M09-C08-Ⅰ | S05-O065 | 1 | 1 |
| OCC-M09-C08-Ⅲ | S05-O066, S13-O039 | 2 | 0 |
| OCC-M09-C08-Ⅳ | S10-O020 | 1 | 1 |
| OCC-M09-C08-Ⅴ | S04-O028 | 1 | 1 |
| OCC-M09-C09-Ⅰ | S04-O013, S04-O028, S13-O039 | 2 | 0 |
| OCC-M09-C09-Ⅱ | S11-O024, S13-O031, S13-O070 | 2 | 3 |
| OCC-M09-C09-Ⅲ | S05-O047, S05-O059, S06-O039 | 2 | 2 |
| OCC-M09-C09-Ⅳ | S06-O013, S13-O030, S13-O040 | 2 | 0 |
| OCC-M09-C09-Ⅴ | S01-O067, S03-O013, S03-O034, S13-O013 | 3 | 1 |
| OCC-M09-C09-Ⅵ | — | 0 | 2 |
| OCC-M10-C01 | — | 0 | 1 |
| OCC-M10-C01-Ⅰ | S04-O013, S05-O114, S05-O133, S06-O014, S13-O040, S13-O044 | 4 | 0 |
| OCC-M10-C01-Ⅱ | S01-O068, S03-O029, S03-O034, S11-O027, S13-O013, S13-O021 | 4 | 0 |
| OCC-M10-C01-Ⅲ | — | 0 | 1 |
| OCC-M10-C01-Ⅳ | S10-O106 | 1 | 0 |
| OCC-M10-C01-Ⅴ | S05-O048, S13-O071 | 2 | 0 |
| OCC-M10-C02-Ⅰ | S08-O048, S13-O067 | 2 | 2 |
| OCC-M10-C02-Ⅱ | S07-O027 | 1 | 3 |
| OCC-M10-C02-Ⅲ | S05-O025 | 1 | 0 |
| OCC-M10-C02-Ⅳ | S02-O053, S05-O025, S08-O032 | 3 | 2 |
| OCC-M10-C03-Ⅰ | S05-O093 | 1 | 1 |
| OCC-M10-C03-Ⅱ | S01-O069, S03-O029 | 2 | 0 |
| OCC-M10-C03-Ⅲ | S09-O051, S10-O073, S12-O112, S12-O182 | 3 | 2 |
| OCC-M10-C03-Ⅳ | S04-O038, S05-O026, S05-O076, S11-O036 | 3 | 1 |
| OCC-M10-C04-Ⅰ | S01-O070, S03-O009, S13-O025 | 3 | 0 |
| OCC-M10-C04-Ⅱ | S04-O038, S05-O026, S05-O077, S06-O031 | 3 | 2 |
| OCC-M10-C04-Ⅳ | S02-O053 | 1 | 2 |
| OCC-M10-C05-Ⅰ | S02-O069, S07-O043, S09-O042 | 3 | 4 |
| OCC-M10-C05-Ⅱ | S04-O038, S08-O028 | 2 | 0 |
| OCC-M10-C05-Ⅲ | — | 0 | 2 |
| OCC-M10-C05-Ⅳ | — | 0 | 3 |
| OCC-M10-C06-Ⅰ | S06-O039 | 1 | 2 |
| OCC-M10-C06-Ⅱ | S01-O071 | 1 | 2 |
| OCC-M10-C06-Ⅲ | S01-O071 | 1 | 1 |
| OCC-M10-C06-Ⅳ | S05-O059 | 1 | 1 |
| OCC-M10-C06-Ⅴ | S01-O080, S06-O032 | 2 | 1 |
| OCC-M10-C07-Ⅰ | S02-O053 | 1 | 1 |
| OCC-M10-C07-Ⅱ | S05-O078 | 1 | 1 |
| OCC-M10-C07-Ⅳ | S05-O067, S05-O093, S06-O016, S06-O032, S11-O043, S13-O044 | 4 | 1 |
| OCC-M10-C07-Ⅴ | S07-O026, S08-O048, S09-O016 | 3 | 7 |
| OCC-M10-C08-Ⅰ | — | 0 | 1 |
| OCC-M10-C08-Ⅱ | S05-O078, S05-O093, S13-O074 | 2 | 1 |
| OCC-M10-C08-Ⅲ | S02-O054, S07-O049, S12-O074 | 3 | 3 |
| OCC-M10-C08-Ⅳ | — | 0 | 2 |
| OCC-M10-C08-Ⅴ | S12-O045 | 1 | 1 |
| OCC-M10-C09-Ⅰ | S02-O054, S02-O069, S07-O043 | 2 | 3 |
| OCC-M10-C09-Ⅱ | S06-O016, S08-O048, S13-O074 | 3 | 4 |
| OCC-M10-C09-Ⅲ | S08-O028, S09-O060 | 2 | 0 |
| OCC-M10-C09-Ⅳ | S06-O033, S10-O021, S10-O073 | 2 | 1 |
| OCC-M10-C09-Ⅴ | S12-O045 | 1 | 1 |
| OCC-M10-C10-Ⅰ | S03-O011, S07-O028, S07-O035, S10-O021, S10-O106 | 3 | 1 |
| OCC-M10-C10-Ⅱ | S01-O072, S05-O027, S05-O050, S05-O079, S05-O094, S11-O007, S13-O014 | 4 | 5 |
| OCC-M10-C10-Ⅲ | S04-O035, S04-O039, S06-O029, S12-O047 | 3 | 2 |
| OCC-M10-C10-Ⅳ | S01-O073 | 1 | 0 |
| OCC-M10-C10-Ⅴ | S12-O045 | 1 | 2 |

## C. Aggregate (distributional) observations (generated)

These observations pool many scenes, usually to establish a register, address form or habit. They are evidence of distribution, so a model cites them for frequency and range claims and cites the scene groups in Section B (or Section A) for conduct claims.

| Observation | Groups pooled |
|---|---|
| S02-O059 | 7 |
| S02-O070 | 6 |
| S03-O002 | 5 |
| S03-O017 | 8 |
| S03-O026 | 8 |
| S03-O031 | 6 |
| S03-O050 | 6 |
| S03-O051 | 7 |
| S03-O053 | 4 |
| S03-O055 | 5 |
| S03-O056 | 4 |
| S04-O015 | 5 |
| S04-O029 | 4 |
| S04-O036 | 4 |
| S04-O047 | 5 |
| S05-O049 | 4 |
| S06-O020 | 5 |
| S06-O034 | 4 |
| S06-O037 | 4 |
| S06-O040 | 6 |
| S06-O042 | 7 |
| S06-O043 | 5 |
| S06-O046 | 5 |
| S06-O047 | 5 |
| S06-O049 | 4 |
| S07-O019 | 4 |
| S07-O039 | 4 |
| S08-O013 | 4 |
| S08-O024 | 4 |
| S08-O034 | 4 |
| S08-O038 | 6 |
| S08-O051 | 4 |
| S09-O065 | 4 |
| S10-O007 | 4 |
| S10-O011 | 4 |
| S10-O041 | 5 |
| S10-O063 | 5 |
| S10-O080 | 4 |
| S10-O096 | 4 |
| S10-O101 | 4 |
| S11-O008 | 4 |
| S11-O016 | 4 |
| S11-O053 | 4 |
| S12-O005 | 4 |
| S12-O008 | 6 |
| S12-O010 | 9 |
| S12-O014 | 6 |
| S12-O016 | 8 |
| S12-O023 | 4 |
| S12-O024 | 5 |
| S12-O027 | 10 |
| S12-O028 | 7 |
| S12-O031 | 7 |
| S12-O032 | 4 |
| S12-O042 | 9 |
| S12-O046 | 4 |
| S12-O048 | 6 |
| S12-O050 | 5 |
| S12-O051 | 6 |
| S12-O060 | 7 |
| S12-O061 | 4 |
| S12-O065 | 5 |
| S12-O066 | 8 |
| S12-O070 | 11 |
| S12-O071 | 6 |
| S12-O072 | 4 |
| S12-O073 | 4 |
| S12-O075 | 4 |
| S12-O084 | 11 |
| S12-O091 | 5 |
| S12-O100 | 7 |
| S12-O101 | 11 |
| S12-O110 | 5 |
| S12-O111 | 8 |
| S12-O120 | 10 |
| S12-O130 | 9 |
| S12-O140 | 12 |
| S12-O150 | 7 |
| S12-O170 | 5 |
| S12-O180 | 4 |
| S12-O181 | 13 |
| S12-O190 | 4 |
| S12-O202 | 5 |
| S12-O203 | 4 |
| S12-O220 | 5 |
| S13-O007 | 7 |
| S13-O016 | 6 |
| S13-O033 | 4 |
| S13-O046 | 4 |

## D. Observations without a parseable locator in the header (generated)

Each is a pattern statement whose locators sit in its body. They are treated as aggregate observations.

S03-O049, S11-O003, S11-O004, S11-O005, S11-O006, S11-O013, S11-O025, S11-O030, S11-O031, S11-O032, S11-O045, S11-O047.

**Totals.** 884 observations: 783 scene, 89 aggregate, 12 without a header locator. 479 locator groups, of which 430 have at least one scene observation and 248 have scene observations from two or more specialists.

