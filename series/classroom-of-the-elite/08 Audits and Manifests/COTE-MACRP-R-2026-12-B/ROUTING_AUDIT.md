---
title: Evidence routing and sample design
series: Classroom of the Elite
artifact_type: macrp_review_record
status: draft_noncurrent
authority_state: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
run_id: COTE-MACRP-R-2026-12-B
source_boundary: Y3V05
created_at: '2026-12-27'
artifact_id: COTE-MACRP-R-2026-12-B-ROUTES
---

# Evidence routing and sample design

## RT01 · Address systems and denominators

The [baseline register](BASELINE.md) identifies the editions and analytical artifacts. Each Japanese book was matched in full by hash, opened as an EPUB, checked against the ZIP directory and indexed in package order. The private index retains the surface form, ruby on request and the identity of the member. Small inline image glyphs were checked visually. The inspected excerpts can be retrieved from the admitted copies by character-pass address. No novel or extraction is included here.

`CODE:spine:start-end` uses the volume's own first spine ID (zero or one, listed in the baseline), then one-based addressable paragraphs. The index includes headings and some visual placeholders. For historical Y1 pipe locators, first restore escaped pipes. Add one to the printed spine in Y1V01, V02, V03 and V04. Subtract one in Y1V05. Keep the other spines unchanged. Match the XHTML member. The Y1V10 source map counts nine additional image-only members on spines 1–7, 20 and 23. The 4,597-address character pass agrees with the narrative spines in the adopted reading. The source map's 4,606 and a naive count of 4,606 using inline plates have different positions. The latter would wrongly add nine inline illustration rows on 11, 13, 14, 16, 17 and 18, the exclusion described in the baseline. All 23 members were checked individually. There is no nine-paragraph displacement along the story. Y1V05, Y1V11 and Y1V11.5 have whole-package counts 3,605, 4,501 and 4,691 against 3,603, 4,490 and 4,659 in the older comparison. The member counts control. The other 34 novel projections were checked without this Y1V10 exception. The two guides require a separate still-image lane. Y1FF uses 246–247 and Y2SL 242–243 for stories. Container and documentary matter retain separate status.

**4,579 ledger IDs** in this test. This denominator is for selected evidence ledgers. It excludes implicit source allusions in the repository.

- Y1. All 1,419 scene ledger IDs. 1,269 text, 147 specifically identified visual rows, two pooled sets and one mixed entry. The mixed Y1V01-E031 crosses a plate at 39 between text addresses 38:4-54 and 40:1-46. Explicit image names resolve to members. The pooled Y1V02-E047–048 require human interpretation. [P01](PRINCIPAL_WITNESS_TESTS.md) relates specific inspected stills to them. This does not certify every asset covered by the pooled labels.
- Y2 including V00 and Second List. All 2,697 indexed entries land on their IDs at the archived analysis line. Every listed target resource exists, and every encoded text or fiction range is in bounds. The 114 Y2SL entries include container and resource records. An entry can have several targets. The index supplies no guarantee that the passage states the row description.
- Y3. The five evidence ledgers contain 59, 66, 70, 89 and 179 anchored IDs. Their source columns resolve in bounds, including multiple spans in the last ledger. These checks concern routing, separate from the fidelity tests.

## RT02 · Locator exceptions

A scan of 511 Markdown, JSON and JSONL files in the 541-object COTE inventory recognized 37,540 interval mentions including historic and noncurrent matter. It recognizes full and compressed character addresses, historical pipe and fiction forms, dot and underscore half volumes and repeated endpoints in the same spine. The parser coalesces fully spelled same-spine ranges and counts duplicates between files. A table entry without a full start, inherited abbreviations, paraphrases, loose chapter references, some image-only references and implied continuations can escape this scan. It screens for retrieval risk without measuring unique claims or certifying every syntax.

| Exceptions | Disposition |
|---|---|
| Four example addresses, Y1 method 329, Y2 method 232 and 238, Y3 method 207 | Illustrate notation. Exclude from substantive support. |
| One `text_prefix` excerpt in the historical Y1 final delivery JSON at 690 | A truncated display of a table. Reroute via Y1V04.5-E001. No package change. |
| One abbreviated member in Y1V04.5 at 1530 | Restore `text/part0025.html` from line 415 and E043. See P04 for the separate attribution error. |
| Four out-of-bounds review occurrences across three spans | Clip the historical audit routes for Sudō and Horikita by reference using P02. Do not change source or historical audit. |

All 9,138 active list citations resolve structurally as reported in the [prior audit](PRIOR_VALIDATION_AUDIT.md). The [earlier character router](../COTE-MACRP-R-2026-12-A/COTE_CHARACTER_EVIDENCE_ROUTER_Y3V04.md) covers 42 subjects at Y3V04 with 60 file aliases. All aliases are present. The 1,181 alias-line pointers comprise 596 main table, 325 index, 102 span and 158 other references. All are in bounds. In 1,022 a normalized title, key or fragment matches at the target line. This test removes diacritics, non-Latin characters, punctuation and case. It does not verify the Japanese. One condensed paraphrase, line 1804, warranted direct review and survives in P05. The 158 remaining references were checked for bounds only. The 202 additional short Y1 paragraph routes also resolve numerically. **363 of the 596** table pointers are marked without inline citations. They can still lead to useful argument and further anchors. See P06 for a positive case.

## RT03 · A prior weakness, independently counted

Run A [T07](../COTE-MACRP-R-2026-12-A/COTE_MACRP_T_TARGETED_EVIDENCE_RECORD.md) expressly identified and deferred the seven late Year 2 tables. It advised direct citation. This is a pre-existing finding. With exterior table markup and the numbered micro-route suffix removed, exact English description strings give 141 distinct descriptions summed within volume, one fewer than T07's 142. Y2V08 has 20 by this definition. Confidence and ID do not enter the comparison. 1,228 of 1,232 rows belong to repeated groups. Y2V01 through Y2V07, including 4.5, and V00 have no repeated descriptions under this test. Distinct wording is no guarantee of accuracy.

| Volume | Rows | Descriptions | Largest group | Singletons | IDs cited elsewhere |
|---|---|---|---|---|---|
| Y2V08 | 168 | 20 | 18 | 0 | 3 |
| Y2V09 | 168 | 19 | 16 | 0 | 98 |
| Y2V09.5 | 176 | 22 | 8 | 0 | 27 |
| Y2V10 | 180 | 24 | 14 | 0 | 58 |
| Y2V11 | 180 | 22 | 10 | 0 | 94 |
| Y2V12 | 180 | 21 | 17 | 3 | 139 |
| Y2V12.5 | 180 | 13 | 30 | 1 | 29 |

The following scan identified **448 distinct IDs** in 15 other documents. It expanded same-volume ranges with explicit volume prefixes and three-digit evidence numbers, ignoring a file's own volume and the mechanical Y2 evidence index. A range offered for further reading counts once as a reference and may contain dozens of IDs. Implied prefixes and purely verbal reuse remain outside the denominator. This is a map of possible dependencies. No inference of reliance on a faulty caption follows from an ID hit. P06 tests the relation between a five-entry cluster, the reading's prose, the route and the model. The safer repair is to give precise source anchors for each affected claim without rewriting the seven locked tables.

| Analytical file | Explicit references | Distinct IDs in file |
|---|---|---|
| COTE_ABILITY_MEASUREMENT_LEDGER_THROUGH_Y2.md | 1 | 12 |
| COTE_CHARACTER_EVIDENCE_ROUTER_Y3V04.md | 1 | 1 |
| COTE_CHAR_LEDGER_AYANOKOJI_THROUGH_Y2.md | 1 | 8 |
| COTE_CHAR_LEDGER_CLASS_RELATIONAL_CORE_THROUGH_Y2.md | 1 | 8 |
| COTE_CHAR_LEDGER_HORIKITA_THROUGH_Y2.md | 2 | 13 |
| COTE_CHAR_LEDGER_INSTITUTIONAL_ACTORS_THROUGH_Y2.md | 1 | 10 |
| COTE_CHAR_LEDGER_RIVALS_LEADERS_THROUGH_Y2.md | 5 | 34 |
| COTE_Y2_03_HORIKITA_LEADERSHIP_SELF_AUTHORSHIP_AND_CLASS_FORMATION.md | 7 | 49 |
| COTE_Y2_04_RELATIONSHIPS_DEPENDENCY_FRIENDSHIP_ROMANCE_AND_RECOGNITION.md | 3 | 9 |
| COTE_Y2_06_ABILITY_MERITOCRACY_MEASUREMENT_POINTS_AND_EXAMS.md | 1 | 12 |
| COTE_Y2_07_INSTITUTIONS_SURVEILLANCE_ADULT_POWER_AND_WHITE_ROOM.md | 13 | 78 |
| COTE_Y2_08_ETHICS_AUTONOMY_PROTECTION_EXPULSION_AND_VIOLENCE.md | 2 | 17 |
| COTE_Y2_13_JAPANESE_TERMINOLOGY_AND_PASSAGE_INDEX.md | 8 | 8 |
| COTE_Y2_FULL_SYNTHESIS.md | 2 | 2 |
| COTE_Y2_Y1_HANDOFF_QUESTION_TRACKER.md | 58 | 317 |

## RT04 · Independent selection before exposure

The coordinator knew earlier findings. The A readers received neutral book order, approved character names, witness access and the seven draws per volume. No previous conclusion, test question, roster outcome or claim label was needed to choose these samples. Three strata use the first, middle and final thirds of eligible paragraphs. Four more use an ordinary-activity lexicon, school and institutional terms, negation or refusal markers, and a direct speech opener. Lexical triggers are noisy. In the novels an eligible member has at least 35 text paragraphs and no afterword marker in its opening line. For guides only the two fiction members qualify. The pool excludes first and last positions, strings of four or fewer characters, and certain heading markers. Each window extends five paragraphs either side, within member. A context around a center can contain many already cited paragraphs.

Within each stratum in order, prefer a point at least 12 positions from earlier choices in that member. Next prefer the lowest tier below, then neither neighbor in the mask, then ascending SHA-256 of `baseline_commit:CODE:stratum:spine:position` in UTF-8. Strata use `early`, `middle`, `late`, `ordinary`, `role`, `negative` and `dialogue` in that order. The mask combines normalized explicit intervals across the baseline, including earlier reviews, historical versions and the two text spans of Y1V01-E031. This criterion can miss abbreviated routes. “Uncited” here means outside the parsed intervals. It does not mean unread or previously undiscovered.

| Center tier | Count | Meaning |
|---|---|---|
| 0 | 245 | Outside every masked interval. Each volume has at least one such center. |
| 1 | 5 | Inside the mask, outside explicit intervals in the volume analyses, portraits and models, and off recorded endpoints. |
| 2 | 9 | Inside the mask, outside the model intervals and off recorded endpoints. |

The last two tiers are **excluded** from the uncited numerator. The centers below use `spine:paragraph` with a suffix `/1` or `/2` for fallback. The first numeric columns count indexed text paragraphs, positions inside the mask, ledger IDs and the separate V specialist windows selected from three chronological slices of the ledger and, where available, knowledge, adverse, ability, speech, ordinary or relational model anchors. The V windows omit the prior claims and are shuffled before use. They test routing by other means than the uncited draws. Neither assignments nor masked counts establish that anyone inspected a passage. Inspection requires a separate receipt. All three routes are purposive and unsuitable for an estimated corpus error rate.

| Unit | Text | Masked | IDs | V windows | A centers in stratum order |
|---|---|---|---|---|---|
| Y1V01 | 3922 | 1699 | 35 | 12 | 20:31 · 22:138 · 33:308 · 22:235 · 33:171 · 28:252 · 15:165 |
| Y1V02 | 3967 | 1026 | 48 | 12 | 24:113 · 26:29 · 38:196 · 14:60 · 14:161 · 38:56 · 24:148 |
| Y1V03 | 3790 | 1671 | 56 | 12 | 17:178 · 31:45 · 37:96 · 19:277 · 33:491 · 33:266 · 35:106 |
| Y1V04 | 3409 | 2123 | 68 | 12 | 13:376 · 25:155 · 39:171 · 13:147 · 27:181 · 19:296 · 13:190 |
| Y1V04.5 | 3681 | 2049 | 68 | 12 | 12:158 · 21:114 · 29:80 · 17:377 · 14:451 · 23:10 · 26:129 |
| Y1V05 | 3605 | 1532 | 77 | 12 | 20:22 · 28:168 · 36:181 · 44:173 · 24:23 · 14:63 · 32:11 |
| Y1V06 | 3620 | 2285 | 73 | 12 | 12:425 · 14:151 · 16:81 · 14:623 · 12:559 · 14:522 · 11:149 |
| Y1V07 | 4031 | 2889 | 116 | 12 | 14:86 · 28:186 · 36:82 · 26:37 · 12:32 · 26:70 · 34:330 |
| Y1V07.5 | 3820 | 3209 | 111 | 12 | 11:458 · 13:8 · 14:713 · 14:659 · 12:376 · 14:309 · 11:432 |
| Y1V08 | 3683 | 2760 | 152 | 12 | 11:29 · 15:121 · 16:114 · 12:378 · 16:155 · 15:60 · 12:105 |
| Y1V09 | 3554 | 2772 | 110 | 12 | 12:101 · 16:459 · 16:488 · 13:44 · 16:503 · 16:544 · 15:26 |
| Y1V10 | 4597 | 4498 | 123 | 12 | 13:26 · 15:196/2 · 18:841 · 15:309/2 · 13:6 · 12:75 · 13:43 |
| Y1V11 | 4501 | 4434 | 149 | 12 | 13:169/2 · 17:434 · 20:664 · 16:821/2 · 19:265/2 · 17:8/2 · 14:90/2 |
| Y1V11.5 | 4691 | 4391 | 151 | 12 | 12:388 · 14:1114 · 15:513 · 12:588 · 12:620 · 12:635 · 12:601 |
| Y1FF | 240 | 139 | 82 | 8 | 246:4 · 246:133 · 247:12 · 246:38 · 246:171/2 · 246:20 · 246:62 |
| Y2V01 | 4206 | 2152 | 69 | 12 | 13:130 · 14:227 · 16:66 · 13:929 · 11:27 · 19:31 · 15:256 |
| Y2V02 | 4166 | 3435 | 98 | 12 | 11:422 · 13:377 · 15:393 · 12:270 · 13:439 · 13:225 · 16:7 |
| Y2V03 | 4207 | 2340 | 104 | 12 | 13:155 · 18:183 · 20:26 · 13:194 · 15:341 · 16:43 · 17:572 |
| Y2V04 | 4412 | 3952 | 214 | 11 | 13:7 · 16:396 · 19:12 · 13:370 · 19:99 · 18:215 · 13:337 |
| Y2V04.5 | 4490 | 3975 | 182 | 12 | 12:10 · 14:1023 · 15:798 · 15:635 · 14:5 · 16:376 · 12:319 |
| Y2V05 | 3825 | 3597 | 160 | 12 | 12:104 · 13:337 · 17:14/2 · 12:58 · 12:72 · 12:133 · 12:120 |
| Y2V06 | 4281 | 3774 | 180 | 12 | 12:314 · 14:885 · 15:382 · 14:1078 · 14:1096 · 13:294 · 13:389 |
| Y2V07 | 4425 | 3371 | 168 | 12 | 11:782 · 13:83 · 18:149 · 18:135 · 16:49 · 12:105 · 15:93 |
| Y2V08 | 4239 | 2976 | 168 | 12 | 13:428 · 14:494 · 16:216 · 14:389 · 16:496 · 12:161 · 13:394 |
| V00 | 4292 | 3079 | 176 | 12 | 14:30 · 25:6 · 62:20 · 39:15 · 13:96 · 38:3 · 13:23 |
| Y2V09 | 4319 | 3190 | 168 | 12 | 12:636 · 14:629 · 18:203 · 13:493 · 12:698 · 12:208 · 12:253 |
| Y2V09.5 | 4167 | 3014 | 176 | 12 | 13:69 · 14:582 · 16:267 · 16:238 · 14:952 · 12:556 · 12:412 |
| Y2V10 | 4132 | 3121 | 180 | 12 | 11:126 · 16:7 · 16:700 · 16:676 · 17:218 · 16:201 · 14:273 |
| Y2V11 | 4108 | 3574 | 180 | 12 | 13:63 · 16:9 · 18:175 · 20:30 · 20:47 · 17:13 · 19:120 |
| Y2V12 | 3911 | 3488 | 180 | 12 | 13:63 · 16:132/1 · 19:164 · 13:23 · 13:77 · 18:34 · 20:89 |
| Y2V12.5 | 3991 | 3477 | 180 | 12 | 12:45 · 17:229 · 19:92 · 20:200 · 12:240 · 17:24 · 12:208 |
| Y2SL | 260 | 133 | 114 | 8 | 242:21 · 243:29 · 243:94 · 242:8 · 243:43 · 242:42 · 243:117 |
| Y3V01 | 3998 | 3718 | 59 | 12 | 12:46 · 16:313 · 18:334 · 16:282 · 13:36 · 14:182 · 17:127 |
| Y3V02 | 3756 | 3358 | 66 | 12 | 12:350 · 16:10 · 17:378 · 13:139 · 15:136 · 12:369 · 14:218 |
| Y3V03 | 3547 | 3447 | 70 | 12 | 15:76 · 16:155/1 · 20:327/1 · 14:432/1 · 15:59 · 15:13 · 15:45 |
| Y3V04 | 3674 | 3463 | 89 | 12 | 12:264 · 16:74 · 17:302/1 · 12:136 · 12:322 · 12:184 · 16:131 |
| Y3V05 | 3793 | 3517 | 179 | 12 | 12:454 · 15:423 · 18:44 · 15:502 · 12:844 · 12:351 · 12:366 |

| Record | SHA-256 of private selection manifest |
|---|---|
| Mask | f71b237e2ff413b9700303715cfbb2a12d04a6c99d1fcc1cd158fa76e64c26a3 |
| A centers, windows, population and tier | a37aaa403ee3545ad2c4450a37a460126aaaf812c8a47e4ace5bbb34f75bd504 |
| V strata and windows | a41be2daa5027e0da47ffa9b3ecbf4e91295bbdec7bce91f23dc7e91ec31e643 |

Each source-facing specialist was also asked to search independently, identify the speaker and extend the scene as required. The exact addresses, disagreements and limits belong to their returns. A search hit or a matched name alone is excluded from the count of directly inspected intervals. These are bounded checks within the authorized Japanese corpus. No new sequential run was opened.
