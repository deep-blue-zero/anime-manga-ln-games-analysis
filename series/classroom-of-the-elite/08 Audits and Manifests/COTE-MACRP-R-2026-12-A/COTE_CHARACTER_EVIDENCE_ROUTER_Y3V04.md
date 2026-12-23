---
title: "Character evidence router through Y3V04"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: macrp_review_record
status: draft_noncurrent
authority_state: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
run_id: COTE-MACRP-R-2026-12-A
source_boundary: Y3V05
created_at: '2026-12-22'
---

# F — Evidence router for qualified characters (boundary Y3V04)

For each of the 42 `QUALIFIED_PENDING` characters: where the best passages are, which source locators are already recorded, and what is missing. Companion file: `F_ELIGIBILITY_REVIEW_Y3V04.md`.

## How to use this

- `ALIAS:123` means line 123 of the file in the alias table. A script looked up every line in the repository on 2026-12-22, and the headings are copied from the files. Line numbers will move if the files are edited, so search for the heading if a line does not match.
- **Heading** rows quote a section heading. **Passage** rows quote the start of a paragraph or table row that has no heading of its own. **Row** entries are evidence-table rows with their ID.
- **Locators** are the first few already recorded inside that section, not a ranking. "none inline" means that the section argues without inline locators; use the volume's evidence table instead.
- **Evidence rows** are picked by a script: rows whose description opens with the character's name, spread across volumes. They are starting points, not my selection of the best scenes.
- Year-1 locators read `Y1V08|spine:15|p:0333-0380` (the xhtml part is dropped to save space). Year 2 and Year 3 read `COTE:Y2V07:spine18:para0015`.
- Rows from `Y2_V08` to `Y2_V12_5` are not listed one by one, because one description is repeated across many rows. They appear as **scene spans** instead.
- **Passage-index rows** come from the readings' own passage tables and are usually the most precise Year-2 locators.
- **Scene spans** cover the lowest to the highest paragraph in a group of rows that share a description. In `Y2_V10` to `Y2_V12_5` many of those rows sit at even paragraph intervals, so use the span to find the scene and then locate the exact line at source.

## File aliases

Series root: `series/classroom-of-the-elite/` in the working clone (`repo/`).

| Alias | File |
|---|---|
| `Y1_V01` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V01_DEEP_READING.md` |
| `Y1_V02` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V02_DEEP_READING.md` |
| `Y1_V03` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V03_DEEP_READING.md` |
| `Y1_V04` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V04_DEEP_READING.md` |
| `Y1_V04_5` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V04_5_DEEP_READING.md` |
| `Y1_V05` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V05_DEEP_READING.md` |
| `Y1_V06` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V06_DEEP_READING.md` |
| `Y1_V07` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V07_DEEP_READING.md` |
| `Y1_V07_5` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V07_5_DEEP_READING.md` |
| `Y1_V08` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V08_DEEP_READING.md` |
| `Y1_V09` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V09_DEEP_READING.md` |
| `Y1_V10` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V10_DEEP_READING.md` |
| `Y1_V11` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V11_DEEP_READING.md` |
| `Y1_V11_5` | `02 Year 1 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y1_V11_5_DEEP_READING.md` |
| `Y2_V01` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V01_DEEP_READING.md` |
| `Y2_V02` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V02_DEEP_READING.md` |
| `Y2_V03` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V03_DEEP_READING.md` |
| `Y2_V04` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V04_DEEP_READING.md` |
| `Y2_V04_5` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V04_5_DEEP_READING.md` |
| `Y2_V05` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V05_DEEP_READING.md` |
| `Y2_V06` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V06_DEEP_READING.md` |
| `Y2_V07` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V07_DEEP_READING.md` |
| `Y2_V08` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V08_DEEP_READING.md` |
| `Y2_V09` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V09_DEEP_READING.md` |
| `Y2_V09_5` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V09_5_DEEP_READING.md` |
| `Y2_V10` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V10_DEEP_READING.md` |
| `Y2_V11` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V11_DEEP_READING.md` |
| `Y2_V12` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V12_DEEP_READING.md` |
| `Y2_V12_5` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_Y2_V12_5_DEEP_READING.md` |
| `V00` | `03 Year 2 Definitive Second Pass/01 Canonical Volume Deep Readings/COTE_V00_RETROSPECTIVE_DEEP_READING.md` |
| `Y3E1` | `04 Year 3 Rolling Second Pass/04 Source Maps and Support/COTE_Y3_V01_EVIDENCE_AND_LOCATOR_LEDGER.md` |
| `CC3_1` | `04 Year 3 Rolling Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_CLASS_CORE_THROUGH_Y3V01.md` |
| `RL3_1` | `04 Year 3 Rolling Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_RIVALS_LEADERS_THROUGH_Y3V01.md` |
| `AD3_1` | `04 Year 3 Rolling Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_ADULTS_INSTITUTIONS_THROUGH_Y3V01.md` |
| `AI3_1` | `04 Year 3 Rolling Second Pass/03 Rolling Ledgers/COTE_ACTOR_IDENTITY_ALLEGIANCE_LEDGER_THROUGH_Y3V01.md` |
| `Y3E2` | `04 Year 3 Rolling Second Pass/04 Source Maps and Support/COTE_Y3_V02_EVIDENCE_AND_LOCATOR_LEDGER.md` |
| `CC3_2` | `04 Year 3 Rolling Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_CLASS_CORE_THROUGH_Y3V02.md` |
| `AI3_2` | `04 Year 3 Rolling Second Pass/03 Rolling Ledgers/COTE_ACTOR_IDENTITY_ALLEGIANCE_LEDGER_THROUGH_Y3V02.md` |
| `Y3_V03` | `04 Year 3 Rolling Second Pass/01 Canonical Volume Deep Readings/COTE_Y3_V03_DEEP_READING.md` |
| `Y3E3` | `04 Year 3 Rolling Second Pass/04 Source Maps and Support/COTE_Y3_V03_EVIDENCE_AND_LOCATOR_LEDGER.md` |
| `CC3_3` | `04 Year 3 Rolling Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_CLASS_CORE_THROUGH_Y3V03.md` |
| `RL3_3` | `04 Year 3 Rolling Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_RIVALS_LEADERS_THROUGH_Y3V03.md` |
| `Y3_V04` | `04 Year 3 Rolling Second Pass/01 Canonical Volume Deep Readings/COTE_Y3_V04_DEEP_READING.md` |
| `Y3E4` | `04 Year 3 Rolling Second Pass/04 Source Maps and Support/COTE_Y3_V04_EVIDENCE_AND_LOCATOR_LEDGER.md` |
| `CC3_4` | `04 Year 3 Rolling Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_CLASS_CORE_THROUGH_Y3V04.md` |
| `CORE` | `03 Year 2 Definitive Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_CLASS_RELATIONAL_CORE_THROUGH_Y2.md` |
| `RIV` | `03 Year 2 Definitive Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_RIVALS_LEADERS_THROUGH_Y2.md` |
| `INST` | `03 Year 2 Definitive Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_INSTITUTIONAL_ACTORS_THROUGH_Y2.md` |
| `HORI2` | `03 Year 2 Definitive Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_HORIKITA_THROUGH_Y2.md` |
| `AYA2` | `03 Year 2 Definitive Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_AYANOKOJI_THROUGH_Y2.md` |
| `VOICE2` | `03 Year 2 Definitive Second Pass/03 Rolling Ledgers/COTE_JAPANESE_VOICE_LEDGER_THROUGH_Y2.md` |
| `REL2` | `03 Year 2 Definitive Second Pass/03 Rolling Ledgers/COTE_RELATIONSHIP_LEDGER_THROUGH_Y2.md` |
| `ORD2` | `03 Year 2 Definitive Second Pass/03 Rolling Ledgers/COTE_ORDINARY_LIFE_COUNTERCURRICULUM_LEDGER_THROUGH_Y2.md` |
| `Y1_S04` | `02 Year 1 Definitive Second Pass/05 Year-Level Synthesis/COTE_Y1_04_RELATIONSHIPS_DEPENDENCY_FRIENDSHIP_ROMANCE_AND_RECOGNITION.md` |
| `Y1_S07` | `02 Year 1 Definitive Second Pass/05 Year-Level Synthesis/COTE_Y1_07_INSTITUTIONS_SURVEILLANCE_ADULT_POWER_AND_WHITE_ROOM.md` |
| `Y1_S09` | `02 Year 1 Definitive Second Pass/05 Year-Level Synthesis/COTE_Y1_09_JAPANESE_NARRATION_VOICE_GENRE_HUMOR_AND_VISUAL_PARATEXT.md` |
| `Y2_S09` | `03 Year 2 Definitive Second Pass/05 Year-Level Synthesis/COTE_Y2_09_JAPANESE_NARRATION_VOICE_GENRE_HUMOR_AND_VISUAL_PARATEXT.md` |
| `Y1_S10` | `02 Year 1 Definitive Second Pass/05 Year-Level Synthesis/COTE_Y1_10_RETROSPECTIVE_PARATEXT_AND_REVISION.md` |
| `FF` | `02 Year 1 Definitive Second Pass/01A Guidebook Paratext Audits/COTE_Y1_FIRST_FILE_PARATEXT_AUDIT.md` |
| `SL` | `03 Year 2 Definitive Second Pass/01A Guidebook Paratext Audits/COTE_Y2_SECOND_LIST_PARATEXT_AUDIT.md` |

## AYANOKOJI_KIYOTAKA — 綾小路清隆 / Ayanokōji Kiyotaka

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `AYA2:45` | Heading: 1. Canonical Year-2 boundary state | none inline |
| History | `V00:534` | Heading: 11. Yuki and Shirō — common curriculum, divergent desire, and the failure of total environmental authorship | `COTE:V00:spine33:para0012–0022`<br>`COTE:V00:spine33:para0023–0046`<br>`COTE:V00:spine33:para0047–0064` |
| Turning point | `Y1_V11_5:933` | Heading: 17. Manabu's final lesson to Ayanokōji: freedom must leave a trace | none inline |
| Turning point | `Y2_V12_5:335` | Heading: 13. Ishizaki and Hiyori — the ordinary future Ayanokōji does not choose | `COTE:Y2V12.5:spine20:para0107-para0187` |
| Ordinary life | `ORD2:963` | Heading: 5.1 Ayanokōji Kiyotaka — from ordinary life as escape to ordinary life as desired uncertainty | none inline |
| Ordinary life | `Y1_V04_5:556` | Passage: Ayanokōji joins Ike, Yamauchi, and Sudō to buy a birthday gift. He explicitly notes that meeting male classmates for pure leisure, rather than school … | none inline |
| Voice | `VOICE2:224` | Heading: 4. Ayanokōji Kiyotaka — `オレ`, register plurality, and the narrator who can sound ordinary and terrifying without changing speakers | none inline |
| Voice | `Y1_S09:384` | Heading: 4. Ayanokōji’s Year 1 voice: one `オレ`, several operative modes | `Y1V01-E003 = Y1V01\|spine:11\|p:0043–0074`<br>`Y1V01-E031 = Y1V01\|spine:37–39\|p:0004–0046`<br>`Y1V02-E004 = Y1V02\|spine:13\|p:0065` |
| Relationships | `AYA2:206` | Heading: RELATIONSHIP_SPECIFIC_EXPRESSION | none inline |
| Relationships | `AYA2:285` | Heading: 5. Current relationship-state matrix | none inline |
| Counterexample | `AYA2:315` | Heading: Common modeling errors to avoid | none inline |
| Counterexample | `AYA2:236` | Heading: UNRESOLVED_CONTRADICTION | none inline |
| Y3 state | `Y3E4:70` | Row E010: Kiyotaka repeatedly watches Hiyori, enjoys inefficient attention and considers both closeness and loss as experiences. | `COTE:Y3V04:spine12:para0287–para0312` |
| Y3 state | `Y3E4:86` | Row E026: Yoshida challenges Kiyotaka's behavior and discusses Tokyo/hometown university; Kiyotaka privately treats university research as cover. | `COTE:Y3V04:spine13:para0501–para0553` |
| Y3 state | `Y3E4:142` | Row E082: Kiyotaka reaches Hiyori before the deadline and says no other person would have brought him there; she had no assured rescue and feels class responsibility. | `COTE:Y3V04:spine20:para0189–para0223` |

Also useful: `AYA2:167` (turning point); `V00:230` (history); `Y3E2:69` (counterexample, E009); `Y3E4:146` (y3 state, E086); `AYA2:245` (boundary state); `Y3_V04:90` (y3 state).

Year-3 ledger rows naming this character: `AI3_1:90`.

Every Year-3 evidence row naming this character: `Y3E1` E002, E005, E012, E014, E020, E025, E026, E030, E031, E032, E033, E036, E037, E038, E039, E040, E041, E042, E048, E051, E052, E054; `Y3E2` E003, E005, E007, E009, E010, E012, E013, E015, E022, E023, E027, E028, E029, E030, E031, E032, E034, E035, E037, E038, E039, E040, E042, E043, E045, E046, E047, E048, E049, E050, E054, E055, E058, E059, E063; `Y3E3` E001, E008, E009, E010, E011, E012, E013, E014, E015, E016, E017, E019, E020, E023, E024, E027, E028, E029, E030, E031, E032, E034, E036, E037, E038, E040, E041, E042, E043, E045, E046, E047, E048, E049, E050, E052, E057, E059, E060, E061, E062, E063, E064, E065, E066, E067; `Y3E4` E003, E008, E009, E010, E013, E018, E021, E022, E026, E027, E028, E033, E034, E036, E040, E041, E042, E043, E044, E047, E048, E052, E053, E058, E060, E062, E064, E066, E067, E068, E077, E078, E079, E081, E082, E083, E084, E086, E087.

Evidence rows:

- `Y1V01-E003` at `Y1_V01:1304`, `Y1V01|spine:11|p:0043–0074`: Ayanokōji desperately wants friends and cannot initiate naturally
- `Y1V04-E005` at `Y1_V04:2591`, `Y1V04|spine:12|p:0004-0007`: Ayanokōji's narration openly expresses adolescent sexual/romantic expectation and loneliness.
- `Y1V07-E005` at `Y1_V07:2002`, `Y1V07|spine:12|p:0004-0006`: Ayanokōji anticipates seeing ordinary snowfall for the first time, while the friendship group meets two or three times weekly without …
- `Y1V10-E008` at `Y1_V10:1390`, `Y1V10|spine:12|p:0080-0104`: Ayanokōji observes the class’s widening study infrastructure and social maturation before the expulsion crisis begins.
- `Y2V01-E006` at `Y2_V01:1626`, `COTE:Y2V01:spine12:para0022`: Ayanokōji feels awkward but pleased when Akito frames him as a friend who would be missed.
- `Y2V04_5-E001` at `Y2_V04_5:1264`, `COTE:Y2V04.5:spine10:para0002–0016`: Ayanokōji contrasts this summer with the previous one through the new existence of friends, a girlfriend, and many more named social …

Passage-index rows:

- `Y2_V02:1751`, `COTE:Y2V02:spine13:para0511–1118`: Cross-class recruitment / Ayanokōji risk management
- `Y2_V07:1763`, `COTE:Y2V07:spine15:para0400–0534`: Amasawa-Kushida-Ayanokōji confrontation
- `Y2_V08:1413`, `COTE:Y2V08:spine15:para0500–0527`: Horikita inquiry into Ayanokōji / curated disclosure
- `Y2_V10:1414`, `COTE:Y2V10:spine14:para0350–0357`: Horikita's potential can exceed Ayanokōji's expectations within ANHS
- `Y2_V10:1429`, `COTE:Y2V10:spine17:para0389–0413`: Hashimoto says betrayal is a warning intended to force Ayanokōji recruitment
- `Y2_V11:1176`, `COTE:Y2V11:spine18:para0273`: Ayanokōji's message: Amasawa still has value

Scene spans:

- from `Y2_V08:1244`, `COTE:Y2V08:spine12:para0001–0065` (6 rows): Kei/Ayanokōji relationship combines strong psychological dependence with intentionally distributed academic support.
- from `Y2_V08:1356`, `COTE:Y2V08:spine16:para0320–0345` (4 rows): Ayanokōji/Sakayanagi infer that the school combines positive, negative, and middle relational evaluations.
- from `Y2_V09_5:609`, `COTE:Y2V09.5:spine12:para0455–0538` (8 rows): Shiranami love is treated without gender hierarchy; Ayanokoji gives constructive advice while still curating information about Ichinose and refusing …
- from `Y2_V09_5:713`, `COTE:Y2V09.5:spine16:para0013–0040` (8 rows): Ayanokoji distinguishes romantic behaviors from felt love, admits he used Kei to learn romance, and treats future reluctance to release her as a …
- from `Y2_V10:1389`, `COTE:Y2V10:spine18:para0095–0191` (5 rows): Sakayanagi grief recognition, friendship revelation, Ayanokoji cross-class development project, and memory end-state

**Counterexample to keep in view:** He admits envying Yoshida's capacity for love (Y3V02-E009) and helps others with no strategic yield, which blocks the pure-calculator portrait.

**Missing:** His reason for the transfer-era project is only partly disclosed. The strict tests in Y1H-004, Y1H-016 and Y1H-035 (disclosure, witnessed failure, protective vulnerability) stay open. Maternal history is limited to the V00 contract facts.

## HORIKITA_SUZUNE — 堀北鈴音 / Horikita Suzune

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `HORI2:44` | Heading: 1. Canonical Year-2 boundary state | none inline |
| History | `Y1_V02:838` | Heading: 8.3 Manabu exposes the difference between competence and autonomy | none inline |
| Turning point | `Y1_V11_5:971` | Heading: 18. Suzune and Manabu: succession without imitation | none inline |
| Turning point | `Y2_V05:492` | Heading: 7.3 Her Kushida choice is genuine independent authorship | `COTE:Y2V05:spine17:para0727–0755` |
| Ordinary life | `ORD2:1019` | Heading: 5.2 Horikita Suzune — leadership learns the value of non-centralized life | none inline |
| Ordinary life | `Y2_V04:536` | Heading: 8. Horikita Suzune and Ibuki Mio — explicit cooperation as developmental countermodel | none inline |
| Voice | `VOICE2:421` | Heading: 5. Horikita Suzune — stable polished femininity, expanding corrigibility | none inline |
| Voice | `Y1_S09:732` | Heading: 10. Horikita Suzune: polished judgment becoming corrigible speech | `Y1V01-E009 = Y1V01\|spine:20\|p:0177–0183`<br>`Y1V01-E014 = Y1V01\|spine:27\|p:0153–0190`<br>`Y1V02-E040 = Y1V02\|spine:39\|p:0481-0493` |
| Relationships | `HORI2:366` | Heading: 6. Current relationship-state matrix | none inline |
| Relationships | `REL2:193` | Heading: 5. Ayanokōji – Horikita Suzune | none inline |
| Counterexample | `HORI2:397` | Heading: Common modeling errors to avoid | none inline |
| Counterexample | `Y2_V05:528` | Heading: 7.6 The deeper negative case — preserving Kushida transfers danger to Airi | none inline |
| Y3 state | `Y3E4:125` | Row E065: Ichinose accepts broadcasting a known victim floor; Horikita hears and wants to challenge the proposal. | `COTE:Y3V04:spine19:para0066–para0112` |
| Y3 state | `Y3E4:129` | Row E069: Horikita's warning leads Shinohara to inspect Ibuki's real fifty; Kushida demands thirty-four owed tokens while a nominal five could switch the apparent victim. | `COTE:Y3V04:spine19:para0184–para0275` |
| Y3 state | `Y3_V04:116` | Heading: Horikita: victory, independent reasoning and failed protection | none inline |

Also useful: `Y1_V10:604` (turning point); `Y1_V05:1138` (history); `Y2_V10:227` (counterexample); `REL2:343` (relationships); `HORI2:303` (boundary state); `REL2:371` (relationships).

Every Year-3 evidence row naming this character: `Y3E1` E001, E002, E004, E006, E013, E021, E023, E028, E037, E044, E045, E046, E047, E056; `Y3E2` E016, E017, E018, E019, E020, E021, E022, E025, E026, E027, E059, E060, E061, E062, E063, E065; `Y3E3` E025, E047, E048, E051, E052, E054; `Y3E4` E003, E011, E012, E052, E065, E069, E077.

Evidence rows:

- `Y1V01-E009` at `Y1_V01:1310`, `Y1V01|spine:20|p:0177–0183`: Horikita argues coerced friendship cannot create trust
- `Y1V04.5-E029` at `Y1_V04_5:1585`, `Y1V04.5|spine:21|p:0073-0104`: Horikita indirectly asks Ayanokōji for help after exhausting her attempts to free her hand from a bottle, revealing the practical cost of …
- `Y1V07.5-E044` at `Y1_V07_5:2428`, `Y1V07.5|spine:13|p:0433-0505`: Horikita invites Kushida to a public café and insists class matters should not be hidden from her, continuing an integration strategy under …
- `Y1V10-E007` at `Y1_V10:1389`, `Y1V10|spine:12|p:0052-0072`: Horikita credits Sudō’s improvement to his own effort and describes a patient weakness-remediation method rather than claiming authorship …
- `Y2V02-E007` at `Y2_V02:1621`, `COTE:Y2V02:spine11:para0241–0312`: Horikita constructs a public account in which she asked Ayanokōji to conceal academics as a class trump card.
- `Y2V04_5-E071` at `Y2_V04_5:1334`, `COTE:Y2V04.5:spine14:para0750–0810`: Horikita independently calls Ibuki into an investigation of Amasawa and the anonymous paper.

Passage-index rows:

- `Y2_V02:1745`, `COTE:Y2V02:spine11:para0025–0415`: Class response to math 100 / Horikita cover story
- `Y2_V07:1748`, `COTE:Y2V07:spine11:para0340–0450`: Chabashira visible adult change / Horikita relational reflection
- `Y2_V08:1410`, `COTE:Y2V08:spine14:para0700–0830`: Sudō confession / Horikita refusal / self-owned motive
- `Y2_V10:1414`, `COTE:Y2V10:spine14:para0350–0357`: Horikita's potential can exceed Ayanokōji's expectations within ANHS
- `Y2_V10:1418`, `COTE:Y2V10:spine16:para0525–0533`: Sakayanagi recognizes Horikita has developed beyond direct Ayanokōji control
- `Y2_V10:1426`, `COTE:Y2V10:spine17:para0193–0211`: Ichinose reveals repeated Kei targeting was also a signal/assistance route to Horikita

Scene spans:

- from `Y2_V08:1334`, `COTE:Y2V08:spine15:para0500–0535` (6 rows): Horikita seeks Ayanokōji’s identity; he supplies curated truthful data for an eventual confrontation.
- from `Y2_V09:1207`, `COTE:Y2V09:spine13:para0500–0640` (8 rows): Sudō’s study motivation survives Horikita’s romantic rejection and becomes self-owned enough that he can credibly help academically weaker peers.
- from `Y2_V10:1273`, `COTE:Y2V10:spine14:para0138–0170` (4 rows): Ike strategy and Horikita correction of her low-status competence model
- from `Y2_V11:1051`, `COTE:Y2V11:spine14:para0021–0301` (8 rows): Horikita/Ibuki request, consent boundary, training, two-on-one realism, and observation task
- from `Y2_V12:1082`, `COTE:Y2V12:spine17:para0001–0477` (13 rows): Horikita versus Kanzaki/Ichinose: Kanzaki despair, Horikita advance, Ichinose relational inference, class knowledge, and 10-0 domination

**Counterexample to keep in view:** Preserving Kushida moved the danger onto Airi, so "Horikita grew into the correct leader" is not available.

**Missing:** Parents and home life outside the Manabu relation are thin. Her post-ANHS purpose has little direct evidence.

## KARUIZAWA_KEI — 軽井沢恵 / Karuizawa Kei

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `CORE:125` | Heading: 2. Karuizawa Kei | none inline |
| History | `Y1_V04:970` | Heading: 9. Karuizawa Kei | none inline |
| Turning point | `Y1_V07:889` | Heading: 15. Kei Karuizawa — the parasite chooses a self | none inline |
| Turning point | `Y1_V11_5:1268` | Heading: 24. Kei: reciprocal confession inside a concealed developmental curriculum | none inline |
| Ordinary life | `ORD2:1044` | Heading: 5.3 Kei Karuizawa — horizontal ordinary life as defense against monopolized dependence | none inline |
| Ordinary life | `Y2_V01:926` | Heading: 11.1 Ayanokōji and Kei — domesticity, teaching, partial disclosure | none inline |
| Voice | `VOICE2:535` | Heading: 6. Karuizawa Kei — `あたし`, social competence, intimacy, and stress fracture | none inline |
| Voice | `Y1_S09:786` | Heading: 11. Karuizawa Kei: social fluency, fractured fear, and the private `あたし` | `Y1V04-E001 = Y1V04\|spine:10\|p:0002-0011`<br>`Y1V04.5-E039 = Y1V04.5\|spine:26\|p:0234-0238`<br>`Y1V07-E055 = Y1V07\|spine:28\|p:0241-0278` |
| Relationships | `REL2:153` | Heading: 4. Ayanokōji – Karuizawa Kei | none inline |
| Relationships | `REL2:387` | Heading: 17. Karuizawa Kei – Satō Maya | none inline |
| Counterexample | `CORE:1662` | Heading: 15.1 Kei | none inline |
| Counterexample | `Y1_V07_5:414` | Heading: 3.3 What Kei now sees in him | `Y1V07.5-E006 = Y1V07.5\|spine:11\|p:0063-0084` |
| Y3 state | `Y3E1:114` | Row E033: Kei continues attending while grief persists. Ichinose knowingly asks why Kei ended a relationship she knows Ayanokōji ended. | `COTE:Y3V01:spine18:para0002–para0123` |
| Y3 state | `Y3E1:126` | Row E045: Kei offers practical help, avoids the injured hand, cleans the uniform and disputes Horikita’s sole responsibility; Horikita recognizes that Kei also suffers. | `COTE:Y3V01:spine19:para0086–para0159` |
| Y3 state | `Y3E1:128` | Row E047: Kei chooses to tell Horikita her history, including the engineered rescue and rooftop events. They exchange smiles, tears, touch and a shared future commitment. | `COTE:Y3V01:spine19:para0186–para0246` |

Also useful: `Y2_V12_5:201` (turning point); `Y1_V07_5:1476` (history); `Y2_V12_5:217` (counterexample); `Y1_V04:1954` (relationships); `CORE:142` (boundary state); `Y2_V07:647` (relationships); `CORE:208` (boundary state).

Year-3 ledger rows naming this character: `CC3_1:90`, `CC3_2:67`, `CC3_3:68`.

Every Year-3 evidence row naming this character: `Y3E1` E033, E034, E035, E037, E045, E046, E047; `Y3E2` E009, E021, E058, E059; `Y3E3` E048; `Y3E4` E087.

Evidence rows:

- `Y1V03-E049` at `Y1_V03:1884`, `Y1V03|spine:42|p:0124-0149`: Kei apologizes; Hirata credits Horikita with rival-leader identification; the class treats Horikita as the victory's principal author.
- `Y1V04.5-E040` at `Y1_V04_5:1596`, `Y1V04.5|spine:27|p:0069-0096`: Kei describes how school, aggressors, and even she herself denied the bullying, allowing her to enter ANHS without a public victim identity …
- `Y1V07-E037` at `Y1_V07:2034`, `Y1V07|spine:20|p:0143-0190`: Kei accurately says Ayanokōji has no real interest in meaningless small talk and asks why he conceals ability; he says he acted only …
- `Y1V09-E052` at `Y1_V09:1355`, `Y1V09|spine:15|p:0220-0246`: Kei gives Ayanokōji Valentine chocolate under playful cover and probes whether he anticipated the gift; he had not arranged the meeting for …
- `Y1V11.5-E129` at `Y1_V11_5:2128`, `Y1V11.5|spine:17|p:0143-0179`: Kei reacts with jealousy toward Hiyori, providing the emotional evidence Ayanokōji deliberately sought.
- `Y2V05-E123` at `Y2_V05:1726`, `COTE:Y2V05:spine17:para0300–0330`: Kei openly places Ayanokōji’s safety above preservation of the class’s B/D-class position.

Passage-index rows:

- `Y2_V02:1749`, `COTE:Y2V02:spine12:para0275–0620`: Kei ordinary intimacy / Amasawa intrusion
- `Y2_V07:1774`, `COTE:Y2V07:spine18:para0226–0250`: Tsubaki-Satō pressure reconstruction / Kei-Satō friendship
- `Y2_V10:1408`, `COTE:Y2V10:spine12:para0301–0322`: Kei wishes for unconditional Ayanokōji protection
- `Y2_V10:1422`, `COTE:Y2V10:spine16:para1001–1018`: Ichinose considers targeting Kei personally, then rejects the tactic and returns to class strategy
- `Y2_V10:1426`, `COTE:Y2V10:spine17:para0193–0211`: Ichinose reveals repeated Kei targeting was also a signal/assistance route to Horikita

Scene spans:

- from `Y2_V08:1244`, `COTE:Y2V08:spine12:para0001–0065` (6 rows): Kei/Ayanokōji relationship combines strong psychological dependence with intentionally distributed academic support.
- from `Y2_V09:1301`, `COTE:Y2V09:spine18:para0007–0170` (8 rows): Kei’s internal distress coexists with sustained study, repeated reconciliation attempts, and recourse to Satō; vertical dependency and horizontal …
- from `Y2_V09_5:721`, `COTE:Y2V09.5:spine16:para0080–0157` (8 rows): The reconciliation gives Kei real reassurance while internally confirming peak dependency, planned near-term continuity, and explicit …
- from `Y2_V10:1338`, `COTE:Y2V10:spine16:para0931–1021` (8 rows): Ichinose-Ryuen bargain, Kei temptation, restraint, and signaling strategy
- from `Y2_V12:1021`, `COTE:Y2V12:spine12:para0165–0235` (6 rows): Kei relationship: permission language, desire for greater intimacy, perceived trust, concealed separation timetable, and preparation to extinguish …

**Counterexample to keep in view:** She performs independence because she thinks he expects it (Y2V12.5), so visible recovery is not proof of recovery.

**Missing:** Family is almost absent. Y3V02-V04 give little independent interior after the Y3V01 breakup aftermath. Preferences beyond fashion and social leisure are thin.

## KUSHIDA_KIKYO — 櫛田桔梗 / Kushida Kikyō

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `CORE:269` | Heading: 3. Kushida Kikyō | none inline |
| History | `Y1_V01:760` | Heading: 9.4 The private Kushida does not erase the public one | none inline |
| Turning point | `Y2_V05:556` | Heading: 8. Kushida Kikyō — exposure changes the integration problem | `COTE:Y2V05:spine12:para0584–0657`<br>`COTE:Y2V05:spine17:para0400–0726` |
| Turning point | `Y2_V06:345` | Heading: 6. Kushida Kikyō — from exposed contradiction to self-authored adversarial cooperation | `COTE:Y2V06:spine16:para0390–0525`<br>`COTE:Y2V06:spine14:para0470–0525`<br>`COTE:Y2V06:spine14:para1015–1055` |
| Ordinary life | `ORD2:1177` | Heading: 5.9 Kushida Kikyō — social skill remains real after the role collapses | none inline |
| Ordinary life | `Y1_V04_5:564` | Heading: 6.2 Kushida's social database is a form of extraordinary ability | none inline |
| Voice | `VOICE2:632` | Heading: 7. Kushida Kikyō — public cushioning survives the collapse of secrecy | none inline |
| Voice | `Y1_S09:864` | Heading: 12. Kushida Kikyō: cushioning as power and register as evidence control | `Y1V01-E015 = Y1V01\|spine:29\|p:0001–0011`<br>`Y1V02-E017 = Y1V02\|spine:29\|p:0024`<br>`Y1V06-E001 = Y1V06\|spine:10\|p:0002-0018` |
| Relationships | `REL2:343` | Heading: 13. Horikita Suzune – Kushida Kikyō | none inline |
| Relationships | `Y2_V04_5:580` | Heading: 11. Kushida Kikyō — knowledge as latent coercive jurisdiction | none inline |
| Counterexample | `CORE:1678` | Heading: 15.2 Kushida | none inline |
| Counterexample | `Y1_V05:1041` | Heading: 13.3 Kushida's social value is not fake merely because loyalty is false | none inline |
| Y3 state | `Y3E4:109` | Row E049: Shinohara uses delayed earned tokens and persona threats to force Kushida to bow; Ike objects but fails to stop the coercion. | `COTE:Y3V04:spine17:para0069–para0190` |
| Y3 state | `Y3E4:115` | Row E055: Kushida wants A graduation and adult respect; Ibuki feels lighter yet remains detached from school with one unfinished wish. | `COTE:Y3V04:spine18:para0066–para0097` |
| Y3 state | `Y3E4:129` | Row E069: Horikita's warning leads Shinohara to inspect Ibuki's real fifty; Kushida demands thirty-four owed tokens while a nominal five could switch the apparent victim. | `COTE:Y3V04:spine19:para0184–para0275` |

Also useful: `Y2_V06:386` (turning point); `Y1_V06:268` (history); `Y2_V06:875` (counterexample); `Y3E4:138` (y3 state, E078); `Y2_V09:211` (relationships); `CORE:294` (boundary state); `Y3E1:109` (y3 state, E028); `CORE:364` (boundary state).

Year-3 ledger rows naming this character: `CC3_1:91`, `CC3_2:68`, `CC3_3:69`, `CC3_4:66`.

Every Year-3 evidence row naming this character: `Y3E1` E028, E049, E050; `Y3E2` E022, E023, E024; `Y3E3` E054; `Y3E4` E009, E017, E023, E024, E027, E028, E030, E031, E032, E043, E046, E049, E050, E052, E053, E054, E055, E069, E071, E076, E078, E079, E080.

Evidence rows:

- `Y1V01-E015` at `Y1_V01:1316`, `Y1V01|spine:29|p:0001–0011`: Kushida’s recognition need and dislike of Ayanokōji coexist with social competence
- `Y1V04-E024` at `Y1_V04:2610`, `Y1V04|spine:20|p:0265-0299`: Kushida's solitude, scent, embrace, and bodily warmth cause relief, attraction, panic, and lingering sensation.
- `Y1V06-E001` at `Y1_V06:988`, `Y1V06|spine:10|p:0002-0018`: Kushida presents herself as broadly above average but not a genius and describes severe distress whenever nearby people surpass her.
- `Y1V09-E080` at `Y1_V09:1383`, `Y1V09|spine:17|p:0126-0154`: Kushida initially resists betraying confidences and asks for Horikita’s and then Ayanokōji’s expulsion; he refuses both terms.
- `Y2V03-E061` at `Y2_V03:1196`, `COTE:Y2V03:spine20:para0435`: Kushida tails Ayanokōji/Nanase using transceiver and GPS support to capture expulsion evidence.
- `Y2V05-E122` at `Y2_V05:1725`, `COTE:Y2V05:spine17:para0260–0345`: Kushida performs grief and redirects responsibility toward Horikita and Ayanokōji before her hidden identity is exposed.

Passage-index rows:

- `Y2_V07:1760`, `COTE:Y2V07:spine14:para0420–0515`: Kushida terminates the Yagami relationship
- `Y2_V07:1762`, `COTE:Y2V07:spine15:para0360–0405`: Kushida queue-management social technique
- `Y2_V07:1763`, `COTE:Y2V07:spine15:para0400–0534`: Amasawa-Kushida-Ayanokōji confrontation
- `Y2_V08:1412`, `COTE:Y2V08:spine15:para0390–0467`: Kushida protection / indispensable role

Scene spans:

- from `Y2_V08:1328`, `COTE:Y2V08:spine15:para0390–0467` (6 rows): Kushida’s post-exposure role is politically protected and treated as indispensable without restoring a false pure-friendly self.
- from `Y2_V09:1185`, `COTE:Y2V09:spine13:para0001–0310` (16 rows): Horikita seeks Kushida’s willing participation in the new council, distinguishing useful integration from compelled obedience and treating results as …
- from `Y2_V10:1230`, `COTE:Y2V10:spine11:para0300–0412` (5 rows): Horikita-Ibuki-Kushida abrasive social integration and emergent friendship

**Counterexample to keep in view:** Her social skill stays real and useful after the mask collapses, and she can defend someone out of self-interest.

**Missing:** Family and childhood evidence is confined to self-report on the middle-school incident; Yagami supplied a fabricated school story (Y3 V02 actor ledger), so provenance must be checked. Private leisure without an audience is thin.

## HIRATA_YOSUKE — 平田洋介 / Hirata Yōsuke

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `CORE:411` | Heading: 4. Hirata Yōsuke | none inline |
| History | `Y1_V04:1383` | Heading: 11. Hirata Yōsuke | none inline |
| History | `Y1_V11:698` | Heading: 14.2 Hirata's past explains both his virtue and his failure | none inline |
| Turning point | `Y1_V10:616` | Heading: 8. Hirata Yōsuke: care, coercion, and the collapse of anti-ranking leadership | none inline |
| Turning point | `Y1_V11:680` | Heading: 14. Hirata Yōsuke: coercive repair and the ethical limit of developmental authorship | none inline |
| Turning point | `Y1_V11_5:623` | Heading: 10. Hirata: care learns that truth can preserve agency better than delay | none inline |
| Ordinary life | `Y1_V07_5:1387` | Heading: 19. Hirata and Ayanokōji — two protection models | none inline |
| Voice | `VOICE2:720` | Heading: 8. Hirata Yōsuke — `僕`, inclusive care, and the ability to name a limit | none inline |
| Voice | `Y1_S09:918` | Heading: 13. Hirata Yōsuke: `僕`, nonexclusive care, and register collapse | `Y1V01-E025 = Y1V01\|spine:35\|p:0003–0044`<br>`Y1V03-E014 = Y1V03\|spine:18\|p:0153-0168`<br>`Y1V04-E014 = Y1V04\|spine:12\|p:0468-0478` |
| Relationships | `REL2:278` | Heading: 8. Ayanokōji – Hirata Yōsuke | none inline |
| Relationships | `Y1_V04:1954` | Heading: 18.2 Kei–Hirata | none inline |
| Counterexample | `CORE:1693` | Heading: 15.3 Hirata | none inline |
| Counterexample | `Y2_V05:704` | Heading: 10.1 Hirata no longer makes universal preservation everyone else’s burden | `COTE:Y2V05:spine17:para0178–0245` |
| Y3 state | `Y3E4:122` | Row E062: Hirata restrains Kaneda while criticizing the method and wanting to see Kiyotaka's answer; Kaneda exposes outsider partiality. | `COTE:Y3V04:spine18:para0240–para0286` |
| Y3 state | `Y3_V04:124` | Heading: Ryūen, Hiyori, Kaneda and Hirata: protection under challenge | none inline |

Also useful: `Y2_V12_5:129` (counterexample); `Y1_V07_5:1749` (relationships); `Y1_V04:2506` (counterexample); `CORE:434` (boundary state); `CORE:492` (boundary state).

Year-3 ledger rows naming this character: `CC3_1:92`, `CC3_3:71`.

Every Year-3 evidence row naming this character: `Y3E1` E003, E014, E023, E037; `Y3E2` E016; `Y3E3` E025, E057, E058; `Y3E4` E014, E057, E062, E063.

Evidence rows:

- `Y1V03-E014` at `Y1_V03:1849`, `Y1V03|spine:18|p:0153-0168`: Hirata establishes a 120-point floor and rhetorically reframes the target so incremental effort feels achievable.
- `Y1V05-E008` at `Y1_V05:1655`, `Y1V05|spine:19|p:0011-0015`: Hirata formalizes volunteer-preference versus ability-optimized allocation.
- `Y1V07.5-E057` at `Y1_V07_5:2441`, `Y1V07.5|spine:14|p:0542-0559`: Hirata says Kei was the first classmate he believed he had to save and feels relief that she can now walk without him; his protective model …
- `Y1V10-E001` at `Y1_V10:1383`, `Y1V10|spine:11|p:0002-0010`: Hirata corrects “friends” into “class” as the object he most needs to protect, making collective preservation the organizing premise of his …
- `Y1V11.5-E044` at `Y1_V11_5:2043`, `Y1V11.5|spine:12|p:1177-1207`: Hirata confirms that his relationship with Kei was protective and never romantically mutual from his side.
- `Y2V05-E053` at `Y2_V05:1656`, `COTE:Y2V05:spine13:para0178–0192`: Hirata and Kei publicly reinforce Horikita’s opponent recommendation, helping convert leader judgment into class consensus.

Scene spans:

- from `Y2_V12:1062`, `COTE:Y2V12:spine15:para0001–0242` (10 rows): opening representative battle: Hirata/Hamaguchi, care leadership, consensus competence, and limits of hidden-role inference

**Counterexample to keep in view:** He can accept loss and separation and no longer makes universal preservation everybody's burden (Y2V05).

**Missing:** Ordinary leisure and soccer are thin compared with his protective role. Whether he can form a particular attachment (Y1H-034) stays open.

## SUDO_KEN — 須藤健 / Sudō Ken

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `CORE:549` | Heading: 5. Sudō Ken | none inline |
| History | `Y1_V05:307` | Heading: 4.1 Sudō's monologue: talent without stable self-worth | `Y1V05\|spine:11\|p:0015` |
| Turning point | `Y1_V02:362` | Heading: 5. The Sudō case: event truth, reputation, and institutional reality | none inline |
| Turning point | `Y1_V05:507` | Heading: 7. Sudō Ken — from visible talent to accountable contribution | `Y1V05\|spine:21\|p:0115`<br>`Y1V05\|spine:37\|p:0162-0166`<br>`Y1V05\|spine:41\|p:0034` |
| Ordinary life | `ORD2:1075` | Heading: 5.4 Sudō Ken — development moves from imposed improvement to lived practice | none inline |
| Ordinary life | `Y1_V04_5:360` | Heading: 3.7 `池寛治と山内春樹と須藤健の夏休み（番外編）` | none inline |
| Voice | `VOICE2:784` | Heading: 9. Sudō Ken — blunt `俺`, reduced impulsive violence, increased metacognition | none inline |
| Voice | `Y1_S09:969` | Heading: 14.1 Sudō’s `俺` | `Y1V05-E001 = Y1V05\|spine:11\|p:0002-0017` |
| Relationships | `REL2:360` | Heading: 14. Horikita Suzune – Sudō Ken | none inline |
| Relationships | `Y2_V06:511` | Heading: 10. Sudō Ken and Onodera Kayano — self-owned development becomes generative | `COTE:Y2V06:spine13:para0400–0508`<br>`COTE:Y2V06:spine16:para0640–0756` |
| Counterexample | `CORE:1705` | Heading: 15.4 Sudō | none inline |
| Counterexample | `Y1_V05:1591` | Heading: 27.4 Sudō's improvement is still dependent on romantic motivation | none inline |
| Y3 state | `Y3E2:85` | Row E025: Cleaning Ibuki’s spills prompts Horikita’s own conduct-test hypothesis; Sudō and Onodera already study voluntarily and weigh the risk. | `COTE:Y3V02:spine14:para0770–para0878` |
| Y3 state | `Y3E2:87` | Row E027: Sudō promises continued alliance without pretending to replace Kiyotaka; Horikita privately feels deep gratitude. | `COTE:Y3V02:spine14:para0945–para0965` |
| Y3 state | `Y3E3:115` | Row E055: Ibuki pressures protesting Ishizaki into shielding her; Sudō eliminates at least seven B students in this sequence, aided by Yukimura's loaded magazines, and rescues Satō. | `COTE:Y3V03:spine20:para0239–para0301` |

Also useful: `Y2_V08:244` (turning point); `Y1_V05:971` (history); `Y2_V09:505` (counterexample); `Y3E3:116` (y3 state, E056); `CORE:580` (boundary state); `CORE:663` (boundary state); `CORE:716` (boundary state).

Year-3 ledger rows naming this character: `CC3_1:93`, `CC3_2:69`, `CC3_3:70`.

Every Year-3 evidence row naming this character: `Y3E2` E013, E016, E025, E027; `Y3E3` E048, E052, E055, E056.

Evidence rows:

- `Y1V02-E040` at `Y1_V02:2025`, `Y1V02|spine:39|p:0481-0493`: Sudō recognizes that his ordinary conduct can endanger the whole class and that individual behavior has collective consequences.
- `Y1V04.5-E046` at `Y1_V04_5:1602`, `Y1V04.5|spine:27|p:0313-0322`: Sudō reports receiving roughly 3,000 private points for club contribution; Ayanokōji and Horikita recognize his growing value while noting …
- `Y1V07-E012` at `Y1_V07:2009`, `Y1V07|spine:14|p:0003-0031`: Sudō reports provocation but obeys Horikita’s instruction not to retaliate, converting relational trust into durable self-restraint.
- `Y1V11-E062` at `Y1_V11:1428`, `Y1V11|spine:15|p:0290-0335`: Sudō is asked to evaluate basketball personnel and construct a team, turning his athletic expertise into class-planning authority.
- `Y2V02-E006` at `Y2_V02:1620`, `COTE:Y2V02:spine11:para0100`: Sudō rejects accusations of cheating against Ayanokōji because there is no evidence.
- `Y2V06-E052` at `Y2_V06:1095`, `COTE:Y2V06:spine13:para0400–0455`: Sudō notices the Ike–Shinohara fracture and asks for limited advice rather than ignoring the social problem.

Passage-index rows:

- `Y2_V02:1747`, `COTE:Y2V02:spine11:para0548–0655`: Sudō self-owned development
- `Y2_V07:1746`, `COTE:Y2V07:spine11:para0090–0125`: Sudō academic visibility and Ayanokōji self-suppression
- `Y2_V08:1410`, `COTE:Y2V08:spine14:para0700–0830`: Sudō confession / Horikita refusal / self-owned motive
- `Y2_V10:1404`, `COTE:Y2V10:spine11:para0052–0057`: Sudō needs sustainable pacing rather than endless acceleration

Scene spans:

- from `Y2_V08:1310`, `COTE:Y2V08:spine14:para0700–0830` (12 rows): Sudō confession/rejection converts externally motivated effort into self-owned development; Horikita refuses romantic debt.
- from `Y2_V09:1207`, `COTE:Y2V09:spine13:para0500–0640` (8 rows): Sudō’s study motivation survives Horikita’s romantic rejection and becomes self-owned enough that he can credibly help academically weaker peers.
- from `Y2_V10:1224`, `COTE:Y2V10:spine11:para0052–0083` (6 rows): Sudo pacing, career constraints, and the boundary of self-chosen future

**Counterexample to keep in view:** His early improvement depended on romantic motivation, and he remains blunt and competitive.

**Missing:** No row names him in Y3V04. Basketball career planning and family contact are mostly reported, not shown.

## KOENJI_ROKUSUKE — 高円寺六助 / Kōenji Rokusuke

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `RIV:607` | Heading: 5. Kōenji Rokusuke | none inline |
| History | `Y2_V12_5:299` | Heading: 11.3 Kōenji's father and Atsuomi — freedom as a conditional reward | `COTE:Y2V12.5:spine18:para0460-para0554` |
| Turning point | `Y2_V02:570` | Heading: 6.4 The Kōenji contract is her strongest V02 political act | none inline |
| Turning point | `Y2_V03:579` | Heading: 12. Kōenji Rokusuke - possessed ability becomes socially available by choice | none inline |
| Ordinary life | `Y1_V07:744` | Heading: 12. Kōenji Rokusuke — `非常識` as radical autonomy | none inline |
| Ordinary life | `Y2_V12_5:287` | Heading: 11.2 Kōenji — generative ignorance as a competing theory of intelligence | `COTE:Y2V12.5:spine18:para0313-para0350`<br>`COTE:Y2V12.5:spine18:para0364-para0372` |
| Voice | `VOICE2:1018` | Heading: 13. Kōenji Rokusuke — theatrical self-mythology, noncompliance, and own-answer rhetoric | none inline |
| Voice | `Y1_S09:1132` | Heading: 18.2 Kōenji Rokusuke | `Y1V07-E097 = Y1V07\|spine:39\|p:0048-0079`<br>`Y1V11-E072 = Y1V11\|spine:16\|p:0061-0120` |
| Relationships | `Y2_V10:405` | Heading: 7. Kōenji Rokusuke — obligation without purchase | none inline |
| Relationships | `Y1_V08:769` | Heading: 10. Kōenji Rokusuke: autonomy under contractual pressure | none inline |
| Counterexample | `RIV:731` | Heading: 5.5 Measurement and downstream modeling constraints | none inline |
| Counterexample | `Y2_V10:435` | Heading: 7.3 Kōenji is not integrated by becoming normal | none inline |
| Y3 state | `Y3E2:77` | Row E017: Kōenji rejects required meeting attendance under his contract and threatens opposition; Horikita withdraws. | `COTE:Y3V02:spine14:para0059–para0152` |
| Y3 state | `Y3E2:86` | Row E026: Horikita negotiates from 200,000 to Kōenji’s 500,000 private-point price for one week’s conduct, payable on compliance despite a wrong test guess. | `COTE:Y3V02:spine14:para0879–para0938` |
| Y3 state | `Y3E4:132` | Row E072: Kōenji gives Wang a large unspecified transfer, prohibits onward transfer and escorts her immediately into the goal. | `COTE:Y3V04:spine19:para0336–para0368` |

Also useful: `Y2_V10:199` (turning point); `Y2_V05:482` (counterexample); `Y2_S09:1264` (voice); `RIV:617` (boundary state); `RIV:674` (boundary state).

Year-3 ledger rows naming this character: `RL3_3:73`.

Every Year-3 evidence row naming this character: `Y3E2` E017, E026; `Y3E3` E014, E025, E032, E033, E036; `Y3E4` E072.

Evidence rows:

- `Y1V03-E016` at `Y1_V03:1851`, `Y1V03|spine:18|p:0287-0292`: Kōenji retires and imposes a thirty-point loss on Class D.
- `Y1V05-E026` at `Y1_V05:1673`, `Y1V05|spine:27|p:0086-0094`: Koenji displays overwhelming physical confidence despite withholding sustained collective contribution.
- `Y1V08-E048` at `Y1_V08:1404`, `Y1V08|spine:11|p:0751-0790`: Kōenji refuses normal participation and recognizes no diffuse obligation to the class.
- `Y1V11-E060` at `Y1_V11:1426`, `Y1V11|spine:15|p:0239-0259`: Kōenji states that possession of exceptional talent does not give Horikita authority to decide whether he will use it for her.
- `Y2V03-E012` at `Y2_V03:1147`, `COTE:Y2V03:spine14:para0066`: Kōenji promise has no mechanical coercive force.
- `Y2V04_5-E004` at `Y2_V04_5:1267`, `COTE:Y2V04.5:spine11:para0030–0055`: Kōenji’s 300-point island reward materially changes Horikita-class strategic distance from the lower-class cluster.

Passage-index rows:

- `Y2_V02:1756`, `COTE:Y2V02:spine16:para0055–0096`: Horikita–Kōenji contract
- `Y2_V10:1409`, `COTE:Y2V10:spine13:para0418–0425`: Kōenji is Mii-chan's anonymous benefactor
- `Y2_V10:1410`, `COTE:Y2V10:spine13:para0426–0444`: Kōenji grounds repayment in genuine benevolence / `義`
- `Y2_V10:1411`, `COTE:Y2V10:spine13:para0462–0477`: strategic kindness cannot purchase Kōenji's future obedience
- `Y2_V10:1417`, `COTE:Y2V10:spine16:para0345–0356`: Horikita interprets Kōenji contract without automatically spending permanent protection

Scene spans:

- from `Y2_V10:1261`, `COTE:Y2V10:spine13:para0418–0494` (12 rows): Koenji revealed as benefactor; genuine obligation, reciprocity, autonomy, and anti-purchase principle
- from `Y2_V10:1315`, `COTE:Y2V10:spine16:para0341–0535` (8 rows): Horikita-Koenji contract interpretation and Sakayanagi recognition of Horikita independence
- from `Y2_V11:1043`, `COTE:Y2V11:spine13:para0832–0991` (8 rows): Koenji autonomy, departure inference, developmental-jurisdiction dispute, future obstruction calculus

**Counterexample to keep in view:** He pays a real cost for a particular person without accepting class ownership.

**Missing:** Motive stays self-reported and theatrical. The paternal condition is known from one Y2V12.5 disclosure. No interior focalization.

## ICHINOSE_HONAMI — 一之瀬帆波 / Ichinose Honami

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `RIV:253` | Heading: 3. Ichinose Honami | none inline |
| History | `Y1_V09:389` | Heading: 5. Ichinose Honami: guilt, wrongdoing, and moral identity | none inline |
| Turning point | `Y1_V10:799` | Heading: 12. Ichinose and Nagumo: when solidarity threatens to consume the self | none inline |
| Turning point | `Y2_V09:529` | Heading: 11. Ichinose — desire stops functioning only as vulnerability | none inline |
| Ordinary life | `Y1_V04_5:854` | Heading: 10.3 Ichinose's frugality is political, not merely personal | none inline |
| Ordinary life | `Y2_V09_5:250` | Heading: 11. Ichinose and Shiranami - desire, camouflage, and boundaries | none inline |
| Voice | `VOICE2:890` | Heading: 11. Ichinose Honami — inclusive warmth acquires declarative and adversarial force | none inline |
| Voice | `Y1_S09:1047` | Heading: 16. Ichinose Honami: inclusive warmth, apology, and the recovery of declarative force | `Y1V02-E012 = Y1V02\|spine:23\|p:0116`<br>`Y1V03-E021 = Y1V03\|spine:24\|p:0033`<br>`Y1V04-E014 = Y1V04\|spine:12\|p:0468-0478` |
| Relationships | `REL2:223` | Heading: 6. Ayanokōji – Ichinose Honami | none inline |
| Relationships | `REL2:407` | Heading: 19. Ichinose Honami – Kanzaki Ryūji and the reform coalition | none inline |
| Counterexample | `RIV:401` | Heading: 3.5 Measurement and downstream modeling constraints | none inline |
| Counterexample | `Y2_V05:766` | Heading: 11.2 Ichinose’s answer is constitutive, not merely emotional | none inline |
| Y3 state | `Y3E1:100` | Row E019: Amasawa probes Ichinose through insinuation and disposability; Ichinose recognizes the attack and articulates a scarcity-based relationship model. | `COTE:Y3V01:spine15:para0241–para0334` |
| Y3 state | `Y3E1:116` | Row E035: Ichinose reveals her meeting and uses the difference between dating and private intimacy to wound Kei, who hides her physical distress. | `COTE:Y3V01:spine18:para0170–para0181` |
| Y3 state | `Y3E4:71` | Row E011: Horikita and Ichinose agree to protect their own classmates; Ichinose explicitly accepts rival losses if necessary. | `COTE:Y3V04:spine12:para0333–para0378` |

Also useful: `Y2_V12:347` (turning point); `Y2_V10:877` (counterexample); `Y3E4:125` (y3 state, E065); `Y2_V04:828` (relationships); `ORD2:1118` (ordinary life); `Y2_V12_5:387` (turning point); `RIV:263` (boundary state); `Y3E4:147` (y3 state, E087); `RIV:335` (boundary state).

Year-3 ledger rows naming this character: `RL3_3:70`.

Every Year-3 evidence row naming this character: `Y3E1` E010, E012, E019, E020, E023, E033, E034, E035, E038, E039, E042, E050; `Y3E2` E053, E054; `Y3E3` E021, E032, E038, E039, E040, E041, E042; `Y3E4` E003, E011, E012, E065, E066.

Evidence rows:

- `Y1V02-E014` at `Y1_V02:1999`, `Y1V02|spine:23|p:0322`: Ichinose says class affiliation is secondary to the systemic problem of allowing a lie to win.
- `Y1V04-E019` at `Y1_V04:2605`, `Y1V04|spine:18|p:0125-0230`: Ichinose waits for legitimate space, proposes Result 1, and begins building voluntary Rabbit cooperation.
- `Y1V08-E076` at `Y1_V08:1432`, `Y1V08|spine:14|p:0004-0015`: Ichinose resolves to treat all temporary group members equally despite prioritizing her own class in ordinary politics.
- `Y1V11-E042` at `Y1_V11:1408`, `Y1V11|spine:14|p:0036-0078`: Ichinose’s prior debt to Ayanokōji reduces the likelihood that B class will choose C class as its opponent.
- `Y2V02-E010` at `Y2_V02:1624`, `COTE:Y2V02:spine11:para0450`: Ichinose says Ayanokōji is not an enemy even after the class alliance ended.
- `Y2V04_5-E082` at `Y2_V04_5:1345`, `COTE:Y2V04.5:spine14:para1060–1120`: Ichinose asks Ayanokōji to forget her confession and leaves while visibly struggling with tears.

Passage-index rows:

- `Y2_V02:1746`, `COTE:Y2V02:spine11:para0487–0509`: Ichinose developmental framing
- `Y2_V02:1752`, `COTE:Y2V02:spine13:para1165–1305`: Sakayanagi–Ichinose alliance
- `Y2_V08:1420`, `COTE:Y2V08:spine17:para0090–0135`: Ichinose White Room question / disclosure deficit
- `Y2_V10:1420`, `COTE:Y2V10:spine16:para0930–0937`: Ichinose accepts possible rival-class casualties while protecting her own class
- `Y2_V10:1421`, `COTE:Y2V10:spine16:para0942–0999`: Ichinose negotiates zero-dropout coordination with Ryūen
- `Y2_V10:1425`, `COTE:Y2V10:spine17:para0181–0188`: final score: Ryūen 69, Ichinose 62, Horikita 59, Sakayanagi 53

Scene spans:

- from `Y2_V08:1370`, `COTE:Y2V08:spine17:para0090–0220` (16 rows): Ichinose seeks truth, diagnoses political failure, and receives genuine support inside Ayanokōji’s hidden timing jurisdiction.
- from `Y2_V09:1241`, `COTE:Y2V09:spine15:para0200–0484` (8 rows): The outing with Ichinose operates simultaneously as ordinary social experience, class-reform information gathering, and evidence that her social …
- from `Y2_V09_5:633`, `COTE:Y2V09.5:spine13:para0500–0614` (8 rows): Ichinose constructs broad social camouflage around a personally owned wish for a photograph with Ayanokoji, mixing social intelligence with romantic …
- from `Y2_V10:1338`, `COTE:Y2V10:spine16:para0931–1021` (8 rows): Ichinose-Ryuen bargain, Kei temptation, restraint, and signaling strategy
- from `Y2_V12:1107`, `COTE:Y2V12:spine18:para0036–0258` (17 rows): Ayanokoji versus Ichinose opening: traitor bargain, reciprocal selection, Maezono identification, denial trap, disproportionate expulsion, and tool …

**Counterexample to keep in view:** She keeps moral limits while hardening, so neither "saint" nor "dark Ichinose" fits.

**Missing:** Her post-V12.5 private purpose is under active development. Family outside the shoplifting history is thin.

## RYUEN_KAKERU — 龍園翔 / Ryūen Kakeru

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `RIV:83` | Heading: 2. Ryūen Kakeru | none inline |
| History | `Y1_V07:297` | Heading: 3. Ryūen Kakeru — fear as sovereignty | none inline |
| Turning point | `Y1_V07:1236` | Heading: 20.4 Ryūen’s first fear | none inline |
| Turning point | `Y1_V07_5:1588` | Heading: 23. Ryūen after defeat — from visible ruler to suspended strategic possibility | `Y1V07.5-E036 = Y1V07.5\|spine:13\|p:0018-0065`<br>`Y1V07.5-E037 = Y1V07.5\|spine:13\|p:0066-0115`<br>`Y1V07.5-E038 = Y1V07.5\|spine:13\|p:0116-0145` |
| Ordinary life | `ORD2:1157` | Heading: 5.8 Ryūen Kakeru — ordinary loyalty exceeds fear without erasing coercion | none inline |
| Ordinary life | `Y2_V08:598` | Heading: 12. Ryūen — authority meets jurisdictional limits | `COTE:Y2V08:spine14:para0436–0480` |
| Voice | `VOICE2:816` | Heading: 10. Ryūen Kakeru — roughness, amusement, coercion, and increasingly sophisticated contract language | none inline |
| Voice | `Y1_S09:1003` | Heading: 15. Ryūen Kakeru: proprietary roughness and totalizing political rhetoric | `Y1V07-E001 = Y1V07\|spine:10\|p:0002-0018`<br>`Y1V11-E109 = Y1V11\|spine:18\|p:0055-0085` |
| Relationships | `REL2:304` | Heading: 10. Ayanokōji – Ryūen Kakeru | none inline |
| Relationships | `REL2:422` | Heading: 20. Ryūen Kakeru – followers | none inline |
| Counterexample | `RIV:222` | Heading: 2.5 Measurement and downstream modeling constraints | none inline |
| Counterexample | `Y2_V05:846` | Heading: 12.4 Preserving Tokitō is the important result | `COTE:Y2V05:spine15:para0382–0419` |
| Y3 state | `Y3E4:118` | Row E058: Ryūen holds 110 front tokens and estimates Kiyotaka at 130–140; a four-person B finish boycott cannot block a sixteen-person majority. | `COTE:Y3V04:spine18:para0133–para0177` |
| Y3 state | `Y3E4:120` | Row E060: Ryūen calls Kiyotaka with Hiyori's position and conditions; Kiyotaka publicly prioritizes his class and refuses. | `COTE:Y3V04:spine18:para0205–para0239` |
| Y3 state | `Y3E4:123` | Row E063: A protection-point zero cannot cancel lowest-at-end expulsion; Hirata suggests the OAA tie route will fail but admits he does not remember the scores. | `COTE:Y3V04:spine18:para0267–para0286` |

Also useful: `Y1_V11:763` (turning point); `Y1_V07:1688` (history); `Y2_V11:231` (counterexample); `Y3_V04:124` (y3 state); `Y1_V10:898` (relationships); `Y2_V12_5:147` (turning point); `RIV:100` (boundary state); `Y2_V03:637` (relationships); `RIV:156` (boundary state).

Year-3 ledger rows naming this character: `RL3_3:68`.

Every Year-3 evidence row naming this character: `Y3E1` E027, E029, E036, E040, E043; `Y3E2` E040; `Y3E3` E018, E023, E025, E031, E043, E044, E061, E062, E063, E064, E066; `Y3E4` E003, E013, E014, E057, E058, E059, E060, E061, E073.

Evidence rows:

- `Y1V03-E019` at `Y1_V03:1854`, `Y1V03|spine:22|p:0005`: Ryūen explicitly rejects the possibility of trust and says only the self is reliable.
- `Y1V05-E030` at `Y1_V05:1677`, `Y1V05|spine:29|p:0294-0317`: Ryuen accepts a local tug-of-war loss through sudden release to destabilize opponents.
- `Y1V07.5-E040` at `Y1_V07_5:2424`, `Y1V07.5|spine:13|p:0201-0231`: Ryūen proposes directing his class away from immediate conflict with Ayanokōji’s class; their relation is framed as hostile mutual interest …
- `Y1V11.5-E061` at `Y1_V11_5:2060`, `Y1V11.5|spine:14|p:0180-0300`: Ryūen’s class used covert health-disrupting tactics; Ichinose refuses to report despite Horikita’s willingness to help.
- `Y2V03-E051` at `Y2_V03:1186`, `COTE:Y2V03:spine18:para0060`: Ryūen and Ayanokōji coordinate around preserving injured second-year classmates.
- `Y2V05-E078` at `Y2_V05:1681`, `COTE:Y2V05:spine15:para0001–0050`: Ryūen’s class begins the final question with a much more divided 14 YES / 26 NO result.

Passage-index rows:

- `Y2_V07:1749`, `COTE:Y2V07:spine11:para0480–0545`: Ryūen’s public festival challenge
- `Y2_V07:1772`, `COTE:Y2V07:spine18:para0084–0125`: disclosure of staged Horikita-Ryūen rivalry
- `Y2_V10:1419`, `COTE:Y2V10:spine16:para0841–0862`: Ryūen accepts defeat as an intermediate state on route to eventual victory
- `Y2_V10:1421`, `COTE:Y2V10:spine16:para0942–0999`: Ichinose negotiates zero-dropout coordination with Ryūen
- `Y2_V10:1427`, `COTE:Y2V10:spine17:para0237–0268`: Hiyori argues Ryūen's victory did not create enough class-level developmental accumulation
- `Y2_V10:1430`, `COTE:Y2V10:spine17:para0426–0437`: Sakayanagi admits Class-A graduation is not her or Ryūen's intrinsic highest priority

Scene spans:

- from `Y2_V08:1322`, `COTE:Y2V08:spine15:para0001–0120` (6 rows): Travel-group collective choice limits Ryūen’s ability to export class sovereignty into a temporary mixed polity.
- from `Y2_V09_5:681`, `COTE:Y2V09.5:spine15:para0058–0416` (8 rows): Katsuragi supplies Ryuen with tutoring, caution, analytic dissent, and anti-escalation friction while Ryuen remains the dominant predatory …
- from `Y2_V10:1338`, `COTE:Y2V10:spine16:para0931–1021` (8 rows): Ichinose-Ryuen bargain, Kei temptation, restraint, and signaling strategy
- from `Y2_V11:1147`, `COTE:Y2V11:spine20:para0147–0234` (8 rows): Hashimoto betrayal history, Ryuen solicitation, inferred transfer guarantee, survival optionality
- from `Y2_V12:1153`, `COTE:Y2V12:spine19:para0316–0436` (8 rows): Ryuen-Sakayanagi merit contest: remaining lives, direct comparative performance, and Ryuen explicit acknowledgment of defeat

**Counterexample to keep in view:** He preserves a dissenter (Y2V05) and later beats him (Y2V11), so growth in leadership is not moral reform.

**Missing:** Family and childhood are almost wholly absent. Ordinary preferences are thin and usually seen through followers.

## SAKAYANAGI_ARISU — 坂柳有栖 / Sakayanagi Arisu

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `RIV:431` | Heading: 4. Sakayanagi Arisu | none inline |
| History | `V00:617` | Heading: 12. Mika, Narumori, Arisu, and the unequal distribution of protected childhood | `COTE:V00:spine26:para0027–0063`<br>`COTE:V00:spine27:para0003–0047`<br>`COTE:V00:spine29:para0029–0043` |
| Turning point | `Y2_V10:616` | Heading: 10.5 Sakayanagi's awakening is revelation of a relationship already formed | `COTE:Y2V10:spine18:para0157–0169` |
| Turning point | `Y2_V11:378` | Heading: 7. Sakayanagi Arisu — grief becomes legible only after control fails | none inline |
| Turning point | `Y2_V12_5:239` | Heading: 10. `卒業後も` — Sakayanagi exits the institution without surrendering futurity | `COTE:Y2V12.5:spine17:para0016-para0019`<br>`COTE:Y2V12.5:spine17:para0069-para0081`<br>`COTE:Y2V12.5:spine17:para0097-para0118` |
| Ordinary life | `ORD2:1139` | Heading: 5.7 Sakayanagi Arisu — optimization discovers irreplaceability too late | none inline |
| Ordinary life | `Y2_V04_5:618` | Heading: 12. Sakayanagi Arisu — literature, protective exploitation, and epistemic intrusion | none inline |
| Voice | `VOICE2:958` | Heading: 12. Sakayanagi Arisu — refined politeness remains predatory even when vulnerability becomes real | none inline |
| Voice | `Y1_S09:1086` | Heading: 17. Sakayanagi Arisu: refined politeness as predatory force | `Y1V09-E026 = Y1V09\|spine:12\|p:0446-0487`<br>`Y1V10-E053 = Y1V10\|spine:15\|p:0383-0457`<br>`Y1V11-E001 = Y1V11\|spine:11\|p:0002-0008` |
| Relationships | `REL2:289` | Heading: 9. Ayanokōji – Sakayanagi Arisu | none inline |
| Relationships | `REL2:435` | Heading: 21. Sakayanagi Arisu – Kamuro Masumi, Yamamura Miki, Hashimoto Masayoshi | none inline |
| Counterexample | `RIV:577` | Heading: 4.5 Measurement and downstream modeling constraints | none inline |
| Counterexample | `Y2_V09_5:218` | Heading: 9. Sakayanagi - love becomes deliberate counter-authorship | none inline |
| Institutional conduct | `Y1_V10:752` | Heading: 11. Sakayanagi: sovereign pruning and rule through informational asymmetry | none inline |
| Institutional conduct | `Y2_V05:864` | Heading: 13. Sakayanagi Arisu — consensus by agenda control | none inline |

Also useful: `Y1_V11:275` (history); `Y2_V10:586` (counterexample); `Y1_V11:975` (relationships); `RIV:445` (boundary state); `RIV:513` (boundary state).

Every Year-3 evidence row naming this character: `Y3E1` E002, E043, E052; `Y3E2` E028.

Evidence rows:

- `Y1V05-E006` at `Y1_V05:1653`, `Y1V05|spine:15|p:0013-0024`: Sakayanagi cannot participate physically, is not blamed by classmates, and nonetheless commands a large faction.
- `Y1V07.5-E016` at `Y1_V07_5:2400`, `Y1V07.5|spine:12|p:0060-0110`: Sakayanagi explicitly frames the White Room as a facility for 持たざる者 / those without innate genius and says defeating Ayanokōji will prove …
- `Y1V10-E076` at `Y1_V10:1458`, `Y1V10|spine:17|p:0325-0373`: Sakayanagi publicly names Katsuragi as A class’s sacrifice; the overwhelming factional majority immediately ratifies the announcement while …
- `V00-E022` at `V00:1331`, `COTE:V00:spine14:para0128–0140`: Sakayanagi is promised broad access to observe the future facility.
- `Y2V03-E052` at `Y2_V03:1187`, `COTE:Y2V03:spine18:para0281`: Sakayanagi accepts reciprocal cooperation rather than free assistance.
- `Y2V05-E098` at `Y2_V05:1701`, `COTE:Y2V05:spine16:para0001–0012`: Sakayanagi’s class begins Q5 with a deliberately controlled small split rather than an accidental immediate unanimity.

Passage-index rows:

- `Y2_V02:1752`, `COTE:Y2V02:spine13:para1165–1305`: Sakayanagi–Ichinose alliance
- `Y2_V10:1425`, `COTE:Y2V10:spine17:para0181–0188`: final score: Ryūen 69, Ichinose 62, Horikita 59, Sakayanagi 53
- `Y2_V10:1430`, `COTE:Y2V10:spine17:para0426–0437`: Sakayanagi admits Class-A graduation is not her or Ryūen's intrinsic highest priority
- `Y2_V10:1433`, `COTE:Y2V10:spine18:para0053–0064`: Kamuro still physically cares for Sakayanagi at departure
- `Y2_V10:1435`, `COTE:Y2V10:spine18:para0123–0137`: Ayanokōji identifies Sakayanagi's lottery as a false-self-knowledge decision
- `Y2_V11:1177`, `COTE:Y2V11:spine19:para0196`: Sakayanagi is explicitly free to become closer, more distant, or separate from Yamamura

Scene spans:

- from `Y2_V08:1356`, `COTE:Y2V08:spine16:para0320–0345` (4 rows): Ayanokōji/Sakayanagi infer that the school combines positive, negative, and middle relational evaluations.
- from `Y2_V10:1293`, `COTE:Y2V10:spine15:para0001–0479` (12 rows): Hashimoto, Sakayanagi, Ichinose, and reform-side interpersonal setup before the exam
- from `Y2_V10:1370`, `COTE:Y2V10:spine17:para0277–0462` (14 rows): Sakayanagi-Hashimoto confrontation: betrayal mechanism, heat, A-class purpose, and civil war
- from `Y2_V11:1155`, `COTE:Y2V11:spine20:para0244–0282` (6 rows): Sakayanagi-Ryuen voluntary-withdrawal pact, teacher witnesses, protect-point irrelevance, class-wide externality
- from `Y2_V12:1153`, `COTE:Y2V12:spine19:para0316–0436` (8 rows): Ryuen-Sakayanagi merit contest: remaining lives, direct comparative performance, and Ryuen explicit acknowledgment of defeat

**Counterexample to keep in view:** She recognises friendship only after her own procedure has removed the friend.

**Missing:** No on-page conduct after leaving ANHS: Y3 evidence concerns only the effects of her departure. Post-departure state must stay unmodelled.

## SHIINA_HIYORI — 椎名ひより / Shiina Hiyori

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `CORE:729` | Heading: 6. Shiina Hiyori | none inline |
| Turning point | `Y1_V11_5:700` | Heading: 12. Hiyori and Ryūen: quiet friendship becomes corrective political agency | none inline |
| Turning point | `Y1_V11_5:661` | Heading: 11. Hiyori, books, Ike and Shinohara: reciprocal development without a designer | none inline |
| Turning point | `Y2_V12:499` | Passage: Hiyori's intervention with Tokitō is one of the volume's clearest demonstrations of quiet agency. | none inline |
| Ordinary life | `ORD2:1102` | Heading: 5.5 Hiyori Shiina — hobbies as a low-pressure relation technology | none inline |
| Ordinary life | `Y1_V08:835` | Heading: 12. Hiyori and Mii-chan: quiet agency | none inline |
| Voice | `VOICE2:1063` | Heading: 14. Shiina Hiyori — quiet pressure, cultural vocabulary, and direct preference without command | none inline |
| Voice | `Y1_S09:1124` | Heading: 18.1 Shiina Hiyori | `Y1V07.5-E016 = Y1V07.5\|spine:12\|p:0060-0110`<br>`Y1V11.5-E059 = Y1V11.5\|spine:14\|p:0001-0070` |
| Relationships | `REL2:261` | Heading: 7. Ayanokōji – Shiina Hiyori | none inline |
| Relationships | `REL2:396` | Heading: 18. Shiina Hiyori – Ryūen Kakeru | none inline |
| Counterexample | `CORE:1721` | Heading: 15.5 Hiyori | none inline |
| Counterexample | `CORE:1822` | Heading: 17.2 Hiyori's jurisdictional ceiling | none inline |
| Y3 state | `Y3E2:103` | Row E043: Hiyori hides in the library; Kiyotaka sets a pursuit limit, apologizes for delay and sincerely asks to talk; she had planned to end cross-class familiarity. | `COTE:Y3V02:spine17:para0108–para0176` |
| Y3 state | `Y3E2:108` | Row E048: Kiyotaka admires an unpredicted emotion yet calls it an experiment; Hiyori is becoming indispensable and he will continue despite Hashimoto’s warning. | `COTE:Y3V02:spine17:para0422–para0464` |
| Y3 state | `Y3E4:73` | Row E013: Ryūen studies Kiyotaka's apparently idle gaze and identifies Hiyori as its object. | `COTE:Y3V04:spine12:para0411–para0436` |

Also useful: `Y3E4:142` (y3 state, E082); `CORE:754` (boundary state); `Y3E4:146` (y3 state, E086); `CORE:838` (boundary state).

Year-3 ledger rows naming this character: `CC3_1:99`, `RL3_3:72`.

Every Year-3 evidence row naming this character: `Y3E1` E027; `Y3E2` E015, E028, E037, E040, E043, E045, E046, E047, E048, E054; `Y3E3` E001, E044, E067; `Y3E4` E010, E013, E059, E060, E081, E082, E083, E085, E087.

Evidence rows:

- `Y1V07-E017` at `Y1_V07:2014`, `Y1V07|spine:16|p:0002-0030`: Hiyori identifies Chandler, recommends Dorothy L. Sayers, becomes visibly excited, and invites Ayanokōji to lunch.
- `Y1V08-E078` at `Y1_V08:1434`, `Y1V08|spine:14|p:0023-0025`: Hiyori independently approaches Mii-chan and volunteers for responsibility.
- `Y1V09-E031` at `Y1_V09:1334`, `Y1V09|spine:13|p:0159-0191`: Hiyori identifies Ayanokōji as a reading friend and argues that school life need not consist only of enemies, while narration notes that …
- `Y2V04-E072` at `Y2_V04:1600`, `COTE:Y2V04:spine16:para0417–0425`: Hiyori asks first about Ayanokoji’s health rather than score, indicating relationship priority over competition.
- `Y2V04_5-E061` at `Y2_V04_5:1324`, `COTE:Y2V04.5:spine14:para0490–0545`: Hiyori says she originally cared little about class politics but now recognizes that everyone is changing.
- `Y2V05-E092` at `Y2_V05:1695`, `COTE:Y2V05:spine15:para0382–0419`: Hiyori is part of the false-vote structure that helps isolate genuine dissent.

Passage-index rows:

- `Y2_V10:1427`, `COTE:Y2V10:spine17:para0237–0268`: Hiyori argues Ryūen's victory did not create enough class-level developmental accumulation

Scene spans:

- from `Y2_V09_5:729`, `COTE:Y2V09.5:spine16:para0350–0685` (8 rows): Hiyori selects and preserves a personally meaningful literary gift; Ayanokoji increasingly recognizes her as a chosen close relation rather than an …
- from `Y2_V09_5:753`, `COTE:Y2V09.5:spine17:para0321–0450` (8 rows): A-class actors probe and recruit independently while Hiyori self-discloses and articulates a cross-class wish to graduate together despite …
- from `Y2_V11:1019`, `COTE:Y2V11:spine13:para0133–0308` (8 rows): mixed-group formation, Hiyori ordinary friendship, Yamamura inclusion, Hashimoto integration
- from `Y2_V11:1035`, `COTE:Y2V11:spine13:para0577–0804` (8 rows): craft/play/ordinary tasks reveal Hiyori, Morishita, Yamamura, and Ayanokoji capacities
- from `Y2_V11:1077`, `COTE:Y2V11:spine16:para0283–0592` (8 rows): Yamamura being skipped/misnamed, Hiyori inclusion, card-game ordinary competence

**Counterexample to keep in view:** She stops violence and states wants plainly, so quietness is not passivity.

**Missing:** Family history is thin. Her moral influence on Ryūen (Y1H-026) is still open. Y3V04 consequences are recent and need the Y3V05 delta.

## KANZAKI_RYUJI — 神崎隆二 / Kanzaki Ryūji

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `CORE:885` | Heading: 7. Kanzaki Ryūji | none inline |
| Boundary state | `CORE:909` | Heading: 7.2 Canonical Year-2 boundary state | none inline |
| Boundary state | `CORE:985` | Heading: 7.3 Changes since frozen Year-1 boundary | none inline |
| History | `V00:761` | Heading: 14.2 Kanzaki Ryūji — the childhood problem of unused ability | `COTE:V00:spine57:para0008–0018`<br>`COTE:V00:spine59:para0002–0011` |
| Turning point | `Y2_V05:750` | Heading: 11.1 Kanzaki’s diagnosis is not wrong | `COTE:Y2V05:spine14:para0019–0065` |
| Turning point | `Y2_V07:711` | Heading: 10.1 Kanzaki’s problem is constitutional, not personal hatred | `COTE:Y2V07:spine12:para0120–0200`<br>`COTE:Y2V07:spine12:para0200–0250` |
| Turning point | `Y2_V07:739` | Heading: 10.3 Kanzaki becomes loyal opposition | none inline |
| Ordinary life | `Y2_V08:198` | Heading: 4.1 Kanzaki’s monologue — power creates a duty to enter the field | `COTE:Y2V08:spine11:para0001–0044` |
| Voice | `VOICE2:1319` | Heading: 20. Kanzaki Ryūji — earnest dissent becoming constitutional speech | none inline |
| Relationships | `REL2:407` | Heading: 19. Ichinose Honami – Kanzaki Ryūji and the reform coalition | none inline |
| Relationships | `Y1_V02:1032` | Heading: 10.3 Kanzaki makes the norm explicit | none inline |
| Relationships | `Y2_V08:671` | Heading: 14.1 Kanzaki’s family world links him to Atsuomi | `COTE:Y2V08:spine16:para0390–0445` |
| Counterexample | `CORE:1734` | Heading: 15.6 Kanzaki | none inline |
| Counterexample | `Y2_V02:845` | Heading: 9.5 Kanzaki begins becoming loyal opposition | none inline |
| Counterexample | `Y2_V12_5:129` | Heading: 5. `それぞれの答え合わせ` — accountability after Maezono | `COTE:Y2V12.5:spine12:para0021-para0035`<br>`COTE:Y2V12.5:spine12:para0070-para0150` |

Year-3 ledger rows naming this character: `CC3_1:100`, `RL3_3:71`.

Every Year-3 evidence row naming this character: `Y3E3` E039, E041, E042, E046, E060.

Evidence rows:

- `Y1V02-E017` at `Y1_V02:2002`, `Y1V02|spine:29|p:0024`: Kanzaki welcomes competition under rules but objects to action outside the rules.
- `Y1V09-E024` at `Y1_V09:1327`, `Y1V09|spine:12|p:0361-0390`: Kanzaki traces rumor circulation toward A class and confronts Hashimoto, who disclaims authorship by presenting himself as merely passing …
- `Y1V11.5-E070` at `Y1_V11_5:2069`, `Y1V11.5|spine:14|p:0716-0760`: Kanzaki trusts Ichinose while explicitly naming weaknesses in her leadership and class strategy.
- `Y2V02-E071` at `Y2_V02:1685`, `COTE:Y2V02:spine15:para0019–0038`: Kanzaki asks Ayanokōji to tell Ichinose her current way is wrong because she trusts him.
- `Y2V04_5-E121` at `Y2_V04_5:1384`, `COTE:Y2V04.5:spine16:para0480–0535`: Kanzaki describes Ishigami as highly capable, trusted, decisive, and ruthless toward perceived threats.
- `Y2V05-E067` at `Y2_V05:1670`, `COTE:Y2V05:spine14:para0011–0028`: Kanzaki is the lone YES voter and is angered that classmates initially assume the vote must be an accidental input.

Passage-index rows:

- `Y2_V02:1755`, `COTE:Y2V02:spine15:para0001–0255`: Kanzaki reform / Katsuragi transfer / card trade
- `Y2_V07:1754`, `COTE:Y2V07:spine12:para0120–0250`: Kanzaki request / Ichinose constitutional diagnosis
- `Y2_V07:1756`, `COTE:Y2V07:spine12:para0290–0384`: Kanzaki-Himeno reform coalition
- `Y2_V08:1399`, `COTE:Y2V08:spine11:para0001–0050`: Kanzaki intervention ethic
- `Y2_V08:1419`, `COTE:Y2V08:spine16:para0390–0487`: Kanzaki/Atsuomi connection / Ishigami identification

Scene spans:

- from `Y2_V08:1222`, `COTE:Y2V08:spine11:para0002–0050` (6 rows): Kanzaki childhood distance, intervention ethic, and later social commitment.
- from `Y2_V08:1360`, `COTE:Y2V08:spine16:para0390–0487` (10 rows): V08 identifies Ishigami, reveals Kanzaki/Atsuomi social linkage, and separates Atsuomi allegiance from White Room identity.
- from `Y2_V09:1215`, `COTE:Y2V09:spine14:para0001–0520` (16 rows): Kanzaki, Himeno, Watanabe, Amikura, and Hamaguchi begin building an internal second brain for Ichinose’s class: dissent is reframed as loyal …
- from `Y2_V12:1082`, `COTE:Y2V12:spine17:para0001–0477` (13 rows): Horikita versus Kanzaki/Ichinose: Kanzaki despair, Horikita advance, Ichinose relational inference, class knowledge, and 10-0 domination

**Counterexample to keep in view:** He threatens to leave but organises to save the class, then burns out when it collapses.

**Missing:** Ordinary life is thin. Year-3 evidence after his Y2V12.5 exhaustion is confined to Y3V03. Voice is grade B only.

## HASHIMOTO_MASAYOSHI — 橋本正義 / Hashimoto Masayoshi

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `CORE:1031` | Heading: 8. Hashimoto Masayoshi | none inline |
| Boundary state | `CORE:1053` | Heading: 8.2 Canonical Year-2 boundary state | none inline |
| Turning point | `Y2_V10:558` | Heading: 10.1 Hashimoto's betrayal reveals the constitutional weakness of Class A | `COTE:Y2V10:spine17:para0339–0375`<br>`COTE:Y2V10:spine17:para0389–0462` |
| Turning point | `Y2_V11:497` | Heading: 13. Hashimoto Masayoshi — optionality as a substitute for belonging | none inline |
| Turning point | `Y2_V12:413` | Heading: 12. Hashimoto Masayoshi — betrayal is re-read as survival before it is forgiven | none inline |
| Ordinary life | `Y1_V08:731` | Heading: 9. Hashimoto Masayoshi: integration without loyalty | none inline |
| Voice | `VOICE2:1341` | Heading: 21. Hashimoto Masayoshi — social ease, performed uncertainty, and insurance language | none inline |
| Voice | `Y1_S09:1215` | Heading: 20.3 Hashimoto Masayoshi: insurance without grandeur | `Y1V09-E054 = Y1V09\|spine:16\|p:0001-0035` |
| Relationships | `REL2:435` | Heading: 21. Sakayanagi Arisu – Kamuro Masumi, Yamamura Miki, Hashimoto Masayoshi | none inline |
| Relationships | `Y1_V09:802` | Heading: 17. Hashimoto: insurance politics as a worldview | none inline |
| Counterexample | `CORE:1187` | Heading: 8.4 Negative-control model | none inline |
| Counterexample | `CORE:1747` | Heading: 15.7 Hashimoto | none inline |
| Counterexample | `Y1_V09:1172` | Heading: Hashimoto — portfolio politics | none inline |
| Y3 state | `Y3E1:90` | Row E009: Hashimoto has committed his insurance funds after an ultimatum linking cooperation to financing; no unconditional Class A guarantee is supplied. | `COTE:Y3V01:spine14:para0184–para0237` |
| Y3 state | `Y3E1:121` | Row E040: Ryūen’s group intrudes and physically intimidates classmates; Shimazaki’s apparently angry approach actually precedes recognition of Ayanokōji. | `COTE:Y3V01:spine18:para0406–para0490` |

Also useful: `CORE:1135` (boundary state).

Year-3 ledger rows naming this character: `CC3_1:102`, `CC3_2:73`, `CC3_3:72`.

Every Year-3 evidence row naming this character: `Y3E1` E009, E030; `Y3E2` E028, E029, E036, E039, E047, E048, E049, E066; `Y3E3` E010, E029, E036, E038, E057, E058.

Evidence rows:

- `Y1V08-E054` at `Y1_V08:1410`, `Y1V08|spine:12|p:0049-0059`: Hashimoto prevents the Kōenji–Ishizaki conflict from becoming a physical break.
- `Y1V08-E064` at `Y1_V08:1420`, `Y1V08|spine:13|p:0025-0035`: Hashimoto and Albert contribute practical domestic competence that academic rankings do not capture.
- `Y1V08-E097` at `Y1_V08:1453`, `Y1V08|spine:15|p:0500-0545`: Hashimoto discloses soccer, smoking, regret, and fear of being trapped below Class A.
- `Y1V09-E054` at `Y1_V09:1357`, `Y1V09|spine:16|p:0001-0035`: Hashimoto’s first-person perspective establishes his insurance politics: he avoids exclusive allegiance and builds multiple relationships …
- `Y1V09-E055` at `Y1_V09:1358`, `Y1V09|spine:16|p:0036-0075`: Hashimoto treats even romantic attention as a potential future resource and is interested in Ayanokōji because Nagumo says Manabu values …
- `Y1V11.5-E069` at `Y1_V11_5:2068`, `Y1V11.5|spine:14|p:0667-0715`: Hashimoto treats political allegiance as a portfolio and seeks cross-class escape options rather than singular loyalty.

Passage-index rows:

- `Y2_V10:1402`, `COTE:Y2V10:spine10:para0002–0031`: Hashimoto expects betrayal and prefers betraying first
- `Y2_V10:1428`, `COTE:Y2V10:spine17:para0339–0386`: Sakayanagi identifies Hashimoto through private-point and operational provenance
- `Y2_V10:1429`, `COTE:Y2V10:spine17:para0389–0413`: Hashimoto says betrayal is a warning intended to force Ayanokōji recruitment
- `Y2_V10:1431`, `COTE:Y2V10:spine17:para0450–0462`: Hashimoto threatens continued betrayal / Sakayanagi civil war

Scene spans:

- from `Y2_V09_5:649`, `COTE:Y2V09.5:spine14:para0329–0449` (8 rows): Hashimoto converts overheard class discourse into portable intelligence and evaluates allegiance through the probability of Class-A graduation rather …
- from `Y2_V10:1214`, `COTE:Y2V10:spine10:para0002–0031` (6 rows): Hashimoto prologue: distrust, betrayal-first self-insurance, and Class-A graduation priority
- from `Y2_V10:1370`, `COTE:Y2V10:spine17:para0277–0462` (14 rows): Sakayanagi-Hashimoto confrontation: betrayal mechanism, heat, A-class purpose, and civil war
- from `Y2_V11:997`, `COTE:Y2V11:spine12:para0156–0310` (8 rows): Hashimoto post-betrayal performance, distrust, self-insurance, and Ayanokoji diagnosis
- from `Y2_V12:1167`, `COTE:Y2V12:spine20:para0118–0281` (10 rows): Hashimoto/Sakayanagi finale: recognition of betrayal history, involuntary tears, possible reintegration, inference of Ayanokoji preference, voluntary …

**Counterexample to keep in view:** He cares for an injured group mate and stabilises a group with nothing to gain.

**Missing:** The origin of his betrayal anthropology is self-reported and incomplete. Family history is thin.

## NAGUMO_MIYABI — 南雲雅 / Nagumo Miyabi

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `RIV:760` | Heading: 6. Nagumo Miyabi | none inline |
| Boundary state | `RIV:772` | Heading: 6.2 Canonical Year-2 boundary state | none inline |
| Turning point | `Y1_V08:498` | Heading: 6. Nagumo Miyabi: trust as disposable political capital | none inline |
| Turning point | `Y2_V04:604` | Heading: 9. Nagumo Miyabi and the third-year shadow constitution | none inline |
| Turning point | `Y2_V09:629` | Heading: 13. Nagumo — meritocracy revealed as patronage constitution | none inline |
| Turning point | `Y2_V11:478` | Heading: 12. Nagumo Miyabi — the need to be remembered without forcing remembrance | none inline |
| Interior | `Y2_S09:636` | Heading: 5.3 Nagumo — interiority complicates institutional villainy | none inline |
| Interior | `Y2_S09:1341` | Heading: 19.1 Public dominance versus private self-authentication | none inline |
| Voice | `VOICE2:1124` | Heading: 15. Nagumo Miyabi — casual hierarchy, self-authentication, and bounded rivalry | none inline |
| Voice | `Y1_S09:1160` | Heading: 19.2 Nagumo Miyabi: casualness backed by network power | `Y1V08-E020 = Y1V08\|spine:11\|p:0186-0190`<br>`Y1V10-E079 = Y1V10\|spine:17\|p:0433-0485`<br>`Y1V11.5-E017 = Y1V11.5\|spine:12\|p:0255-0283` |
| Relationships | `REL2:319` | Heading: 11. Ayanokōji – Nagumo Miyabi | none inline |
| Relationships | `Y1_V11_5:573` | Heading: 9. Manabu and Nagumo: two theories of meritocratic political order | none inline |
| Relationships | `Y2_V06:671` | Heading: 17. Nagumo Miyabi — success without a worthy counterparty becomes political exhaustion | `COTE:Y2V06:spine16:para0100–0160` |
| Counterexample | `RIV:896` | Heading: 6.5 Measurement and downstream modeling constraints | none inline |
| Counterexample | `Y2_S09:1349` | Heading: 19.2 Late rivalry becomes more bounded without becoming humility | none inline |

Also useful: `RIV:838` (boundary state).

Every Year-3 evidence row naming this character: none.

Evidence rows:

- `Y1V05-E057` at `Y1_V05:1704`, `Y1V05|spine:45|p:0005-0007`: Nagumo criticizes rescue-oriented tradition and promises an ultimate meritocracy.
- `Y1V07.5-E055` at `Y1_V07_5:2439`, `Y1V07.5|spine:14|p:0434-0510`: Nagumo publicly tests Ayanokōji through physical contact and Manabu-linked curiosity; Hirata and Kei intervene socially, while Satō freezes.
- `Y1V09-E005` at `Y1_V09:1308`, `Y1V09|spine:10|p:0065-0071`: Nagumo falsely tells Ichinose that Manabu rejects her because he values class rank, while narration states that Manabu actually judges …
- `Y1V11.5-E041` at `Y1_V11_5:2040`, `Y1V11.5|spine:12|p:1033-1074`: Nagumo reveals that Manabu’s recognition was a central desired object, not merely clean competitive defeat.
- `Y2V04-E031` at `Y2_V04:1559`, `COTE:Y2V04:spine13:para0425–0479`: Nagumo functions as a parallel rule-maker/patron rather than merely another examination contestant.
- `Y2V06-E116` at `Y2_V06:1159`, `COTE:Y2V06:spine16:para0090–0155`: Nagumo wins but appears unsatisfied, causing Horikita to notice a gap between institutional success and personal fulfillment.

Passage-index rows:

- `Y2_V02:1754`, `COTE:Y2V02:spine14:para0665–0900`: Kiriyama / Kiryūin / Nagumo politics
- `Y2_V07:1750`, `COTE:Y2V07:spine11:para0555–0575`: Nagumo final-festival ordinary-life latitude
- `Y2_V07:1751`, `COTE:Y2V07:spine11:para0610–0765`: Asahina / Nagumo developmental diagnosis
- `Y2_V07:1752`, `COTE:Y2V07:spine11:para0835–1007`: Ayanokōji-initiated Nagumo contest

Scene spans:

- from `Y2_V09:1153`, `COTE:Y2V09:spine11:para0002–0034` (8 rows): Nagumo reveals that uncontested dominance has left his own strength epistemically unverified; Ayanokōji becomes the rival through whom he hopes to …
- from `Y2_V09:1173`, `COTE:Y2V09:spine12:para0300–0430` (6 rows): Nagumo accelerates succession while Horikita enters the presidency as a distinct political actor rather than a continuation of either predecessor.
- from `Y2_V09:1249`, `COTE:Y2V09:spine16:para0320–0400` (10 rows): Nagumo’s mobility regime is revealed as genuine opportunity delivered through centralized patronage: heavy point extraction, obedience, revocable …
- from `Y2_V11:1027`, `COTE:Y2V11:spine13:para0336–0546` (8 rows): Nagumo contest terms, Kiryuin jurisdiction over pooled resources, bounded wagering
- from `Y2_V11:1093`, `COTE:Y2V11:spine17:para0254–0438` (8 rows): archery adaptation, Nagumo result/wager settlement, future university invitation, message handoff

**Counterexample to keep in view:** He accepts a bounded rivalry and grieves without ordering anyone, but does not become humble.

**Missing:** Ordinary preferences, family and post-graduation life are thin. The arc closes at graduation.

## HORIKITA_MANABU — 堀北学 / Horikita Manabu

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `INST:56` | Passage: Horikita Manabu / Inherited model associates competence with restraint and attention to individual development / Year-1 departure is the evidence … | none inline |
| First function | `Y1_V01:1141` | Heading: 14.5 Manabu and Ayanokōji | none inline |
| First function | `Y1_V01:1261` | Heading: 17.5 Manabu’s violence is not adequately challenged | none inline |
| Turning point | `Y1_V08:481` | Heading: 5.4 Saving Tachibana | none inline |
| Turning point | `Y1_V11_5:933` | Heading: 17. Manabu's final lesson to Ayanokōji: freedom must leave a trace | none inline |
| Turning point | `Y1_V11_5:971` | Heading: 18. Suzune and Manabu: succession without imitation | none inline |
| Ordinary life | `Y1_V04_5:874` | Heading: 11.1 Manabu: office does not create ability | none inline |
| Voice | `Y1_S09:1148` | Heading: 19.1 Horikita Manabu: role before relation | `Y1V08-E001 = Y1V08\|spine:10\|p:0002-0005` |
| Relationships | `Y1_V02:838` | Heading: 8.3 Manabu exposes the difference between competence and autonomy | none inline |
| Relationships | `Y1_V05:1115` | Heading: 15. Manabu and Nagumo — two emerging politics of merit | `Y1V05\|spine:45\|p:0006`<br>`Y1V05\|spine:45\|p:0022` |
| Relationships | `Y1_V05:1138` | Heading: 15.3 Manabu sees class change | `Y1V05\|spine:45\|p:0022` |
| Relationships | `Y1_V11_5:573` | Heading: 9. Manabu and Nagumo: two theories of meritocratic political order | none inline |
| Counterexample | `Y1_V11_5:1864` | Heading: 34.4 Manabu's farewell unifies the entire year | none inline |
| Counterexample | `Y1_V10:532` | Heading: 7.1 The Manabu encounter rejects bloodline determinism | none inline |
| Counterexample | `Y1_V08:1103` | Heading: 22.1 Manabu’s monologue | none inline |

Every Year-3 evidence row naming this character: none.

Evidence rows:

- `Y1V02-E021` at `Y1_V02:2006`, `Y1V02|spine:37|p:0165`: Manabu distinguishes evidence that has passed evidentiary capacity (`証拠能力`) from the strength with which it proves the disputed proposition …
- `Y1V04.5-E019` at `Y1_V04_5:1575`, `Y1V04.5|spine:17|p:0214-0219`: Manabu possesses access to confidential exam-result information and says student-council office has no inherent power; power depends on the …
- `Y1V06-E005` at `Y1_V06:992`, `Y1V06|spine:11|p:0007-0026`: Manabu retires from the student council; Nagumo immediately announces structural reforms and promises to make the school a “true …
- `Y1V07.5-E042` at `Y1_V07_5:2426`, `Y1V07.5|spine:13|p:0316-0385`: Manabu explains that the student council can influence school culture and special examinations and associates Nagumo with seventeen …
- `Y1V09-E047` at `Y1_V09:1350`, `Y1V09|spine:14|p:0331-0359`: Manabu reports that Kushida has asked Nagumo for help expelling Horikita and also regards Ayanokōji as an obstacle; Manabu refuses to make …
- `Y1V11-E077` at `Y1_V11:1443`, `Y1V11|spine:16|p:0316-0370`: Manabu recalls that Suzune smiled more as a child and that her imitation of him intensified over time.

**Counterexample to keep in view:** He is violent to Suzune in Y1V01 and spends institutional capital to save Tachibana in Y1V08.

**Missing:** No ledger home of his own. Y2-Y3 evidence is by effect only (letters, remembered model). Life after graduation is absent.

## CHABASHIRA_SAE — 茶柱佐枝 / Chabashira Sae

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `INST:65` | Passage: Chabashira Sae / Earlier institutional wound shapes intervention and desire for class advancement / Teacher office amplifies private history; knowing … | none inline |
| History | `Y2_V05:904` | Heading: 14.2 Chabashira’s trauma is frozen responsibility, not merely romance regret | none inline |
| History | `Y2_V04_5:750` | Heading: 15. Chabashira Sae and Hoshinomiya Chie — adult trauma as inherited curriculum | none inline |
| Turning point | `Y1_V07:550` | Heading: 8. Chabashira Sae — protection distorted into coercion | none inline |
| Turning point | `Y2_V04_5:770` | Heading: 15.3 Chabashira’s opposite failure is paralysis | none inline |
| Turning point | `Y2_V05:931` | Heading: 14.4 Her development is real and present-tense | none inline |
| Ordinary life | `Y2_S09:1751` | Heading: 27.1 Chabashira's maid sequence is the central case | none inline |
| Voice | `VOICE2:1414` | Heading: 24.1 Chabashira Sae | none inline |
| Voice | `Y1_S09:1183` | Heading: 19.4 Chabashira Sae: examiner speech and strategic omission | `Y1V01-E011 = Y1V01\|spine:24\|p:0001–0047`<br>`Y1V03-E001 = Y1V03\|spine:10\|p:0002-0021`<br>`Y1V07-E020 = Y1V07\|spine:16\|p:0096-0120` |
| Relationships | `Y2_V05:892` | Heading: 14. Chabashira Sae and Hoshinomiya Chie — when an old student becomes a present institution | `COTE:Y2V05:spine13:para0001–0135`<br>`COTE:Y2V05:spine18:para0076–0097` |
| Relationships | `Y1_V01:1101` | Heading: 13.7 Chabashira | none inline |
| Counterexample | `Y1_V10:1035` | Heading: 17. Chabashira’s “real world” defense: institutional ideology, not automatic authorial truth | none inline |
| Counterexample | `Y2_V06:717` | Heading: 19. Chabashira Sae — adult authority becomes permission for developmental error | `COTE:Y2V06:spine14:para0055–0095` |
| Y3 state | `Y3E1:84` | Row E003: Peers offer conflicting explanations; Hirata distinguishes voluntary transfer from expulsion, and Chabashira prevents collective blame for a lawful act. | `COTE:Y3V01:spine12:para0217–para0282` |
| Y3 state | `Y3E1:99` | Row E018: Hōsen reports delegating leadership to Nanase; Chabashira learns the transfer decision predates her own Hoshinomiya problem. | `COTE:Y3V01:spine15:para0146–para0238` |

Also useful: `Y2_V12:244` (counterexample); `Y2_S09:1456` (voice).

Year-3 ledger rows naming this character: `AD3_1:83`.

Every Year-3 evidence row naming this character: `Y3E1` E003, E018.

Evidence rows:

- `Y1V01-E028` at `Y1_V01:1329`, `Y1V01|spine:36|p:0121–0126`: Chabashira recognizes his logic; he continues because he chose to help
- `Y1V03-E001` at `Y1_V03:1836`, `Y1V03|spine:10|p:0002-0021`: Chabashira frames freedom through Icarus, rejects the simple comparison to Ayanokōji, admits she is cornered, and deliberately provokes his …
- `Y1V07-E075` at `Y1_V07:2072`, `Y1V07|spine:34|p:0245-0263`: Chabashira explains that the chairman’s original goal was attachment and protection; Ayanokōji tells her to guide the class as a teacher …
- `Y1V10-E013` at `Y1_V10:1395`, `Y1V10|spine:13|p:0045-0088`: Chabashira introduces the Class Vote as an extra special examination after the unprecedented absence of first-year expulsions.
- `Y2V01-E012` at `Y2_V01:1632`, `COTE:Y2V01:spine12:para0163`: Chabashira presents OAA as class-neutral and equally applied to all students.
- `Y2V05-E001` at `Y2_V05:1604`, `COTE:Y2V05:spine10:para0001–0008`: Chabashira repeatedly relives the unanimous-vote examination as a nightmare rather than a settled memory.

Passage-index rows:

- `Y2_V07:1748`, `COTE:Y2V07:spine11:para0340–0450`: Chabashira visible adult change / Horikita relational reflection
- `Y2_V07:1764`, `COTE:Y2V07:spine16:para0539–0667`: Chabashira purchased maid labor
- `Y2_V07:1777`, `COTE:Y2V07:spine18:para0333–0355`: final Horikita/Chabashira care scene

Scene spans:

- from `Y2_V11:989`, `COTE:Y2V11:spine12:para0009–0132` (8 rows): third-term interviews, Chabashira development, Ayanokoji future uncertainty, and Atsuomi scheduling anomaly
- from `Y2_V12:997`, `COTE:Y2V12:spine11:para0001–0037` (10 rows): Hoshinomiya prologue: friendship/rivalry with Chabashira, unresolved romantic grievance, teacher identity, and willingness to subordinate pedagogy to …

**Counterexample to keep in view:** She gives a sincere defence of forced expulsion (Y1V10) and later defends students' right to err (Y2V06).

**Missing:** Private life outside school and the former lover is thin. Voice has no letter grade.

## HOSHINOMIYA_CHIE — 星之宮知恵 / Hoshinomiya Chie

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `INST:66` | Passage: Hoshinomiya Chie / Personal grievance contaminates use of pedagogical office / Willingness to compromise students differs from mere rivalry between … | none inline |
| History | `Y2_V05:892` | Heading: 14. Chabashira Sae and Hoshinomiya Chie — when an old student becomes a present institution | `COTE:Y2V05:spine13:para0001–0135`<br>`COTE:Y2V05:spine18:para0076–0097` |
| History | `Y2_V04_5:758` | Heading: 15.2 Hoshinomiya converts unresolved grievance into professional intention | none inline |
| Turning point | `Y2_V12:121` | Heading: 4.1 Hoshinomiya's monologue — trauma becomes active sabotage | `COTE:Y2V12:spine11:para0010-para0034` |
| Turning point | `Y2_V12:244` | Heading: 6. Chabashira and Hoshinomiya — adult pedagogy splits into service and appropriation | `COTE:Y2V12:spine14:para0397-para0449` |
| Turning point | `Y2_V12_5:129` | Heading: 5. `それぞれの答え合わせ` — accountability after Maezono | `COTE:Y2V12.5:spine12:para0021-para0035`<br>`COTE:Y2V12.5:spine12:para0070-para0150` |
| Voice | `VOICE2:1426` | Heading: 24.2 Hoshinomiya Chie | none inline |
| Voice | `Y2_S09:1462` | Heading: 22.2 Hoshinomiya — social ease can carry unresolved institutional grievance | none inline |
| Early observation | `Y1_V04:1919` | Passage: Ayanokōji overhears Hoshinomiya, Chabashira, and Mashima. The conversation suggests that Ichinose's placement in the Rabbit group was not simply … | none inline |
| Early observation | `Y1_S07:1003` | Passage: Year 1 gives less sustained interior access to Hoshinomiya than to Chabashira or Mashima. The responsible synthesis must therefore remain narrower. | none inline |
| Y3 state | `Y3E2:102` | Row E042: Expanded cameras frame Hoshinomiya’s unauthorized arm-linking and apparent score sabotage; Kiyotaka refuses intervention and urges trust in D’s discipline. | `COTE:Y3V02:spine17:para0050–para0106` |

Year-3 ledger rows naming this character: `AD3_1:86`.

Every Year-3 evidence row naming this character: `Y3E1` E018; `Y3E2` E042.

Evidence rows:

- `Y1V02-E016` at `Y1_V02:2001`, `Y1V02|spine:23|p:0358`: Hoshinomiya states that the teacher of Class A receives a special bonus.
- `Y2V03-E014` at `Y2_V03:1149`, `COTE:Y2V03:spine14:para0252`: Hoshinomiya observes that Ayanokōji appears to change people around him.
- `Y2V04_5-E112` at `Y2_V04_5:1375`, `COTE:Y2V04.5:spine16:para0100–0185`: Hoshinomiya, Chabashira, and Mashima discuss the upcoming exam and the unusually low number of second-year expulsions.
- `Y2V04_5-E114` at `Y2_V04_5:1377`, `COTE:Y2V04.5:spine16:para0200–0270`: Hoshinomiya says the examination was central to the breakdown of her relationship with Chabashira during their student years.
- `Y2V04_5-E115` at `Y2_V04_5:1378`, `COTE:Y2V04.5:spine16:para0230–0295`: Hoshinomiya still blames Chabashira for preventing their former class from reaching A.
- `Y2V05-E047` at `Y2_V05:1650`, `COTE:Y2V05:spine13:para0040–0095`: Hoshinomiya and Chabashira both experienced the same examination structure roughly eleven years earlier.

Scene spans:

- from `Y2_V12:997`, `COTE:Y2V12:spine11:para0001–0037` (10 rows): Hoshinomiya prologue: friendship/rivalry with Chabashira, unresolved romantic grievance, teacher identity, and willingness to subordinate pedagogy to …
- from `Y2_V12_5:920`, `COTE:Y2V12.5:spine15:para0001–0472` (14 rows): Hoshinomiya containment, witness network, evidence/provenance, adult grievance, and deterrence
- from `Y2_V12_5:1042`, `COTE:Y2V12.5:spine22:para0001–0084` (7 rows): Hoshinomiya fair-play re-choice, completed 20m class transfer, collective financing consent, and renewed four-class ecology

**Counterexample to keep in view:** Her students are not her target by dislike; she admits they are too decent to cooperate with her sabotage.

**Missing:** Y1 access is explicitly narrow (Y1_S07 line 1003). Ordinary life is a public surface, not a private record. No evidence yet of restraint she sustains without external pressure.

## AMASAWA_ICHIKA — 天沢一夏 / Amasawa Ichika

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `INST:52` | Passage: Amasawa Ichika / Exceptional trained competence coexists with ordinary-school desire and unusual deference to Kiyotaka / Origin does not imply … | none inline |
| Introduction | `Y2_V01:680` | Heading: 9.3 Amasawa Ichika — playful ordinary competence and deliberate evidentiary engineering | none inline |
| Introduction | `Y2_V02:1023` | Heading: 12.3 Amasawa Ichika | none inline |
| Turning point | `Y2_V04:477` | Heading: 7. Amasawa Ichika — White Room identity without White Room determinism | none inline |
| Turning point | `Y2_V07:925` | Heading: 14. Amasawa — origin, attachment, and refusal of comparative destiny | `COTE:Y2V07:spine15:para0400–0515` |
| Turning point | `Y2_V08:458` | Heading: 9.1 Amasawa’s ordinary future is real | `COTE:Y2V08:spine12:para0418–0438` |
| Ordinary life | `Y2_V04_5:736` | Heading: 14.5 Amasawa represents a different post-White-Room possibility | none inline |
| Ordinary life | `Y2_V12:481` | Heading: 16. Amasawa Ichika — a comparatively legitimate form of authored support | none inline |
| Voice | `VOICE2:1235` | Heading: 17. Amasawa Ichika — playful senior-directed speech and the instability beneath the tease | none inline |
| Voice | `Y2_S09:1402` | Heading: 21.1 Amasawa Ichika — playful surface and abnormal evidentiary competence coexist | none inline |
| History | `V00:771` | Heading: 14.3 Amasawa Ichika — strong inference must remain inference | `COTE:V00:spine55:para0052–0089` |
| Counterexample | `Y2_V11:265` | Heading: 4.10 Amasawa and Nagumo — grief receives a future instead of an order | none inline |
| Y3 state | `Y3E1:100` | Row E019: Amasawa probes Ichinose through insinuation and disposability; Ichinose recognizes the attack and articulates a scarcity-based relationship model. | `COTE:Y3V01:spine15:para0241–para0334` |
| Y3 state | `Y3E4:97` | Row E037: Nanase books a timed private pool, values thrift and waste avoidance; Amasawa enjoys a sweet drink and attention, and probes boundaries. | `COTE:Y3V04:spine15:para0002–para0050` |
| Y3 state | `Y3E4:102` | Row E042: Nanase alleges Amasawa's father and White Room contacts plan an overseas sale, then conditions future protection on changing Kiyotaka; Amasawa asks for time. | `COTE:Y3V04:spine15:para0217–para0243` |

Also useful: `Y2_V11:398` (turning point); `ORD2:1211` (boundary state).

Year-3 ledger rows naming this character: `AD3_1:88`, `AI3_1:91`.

Every Year-3 evidence row naming this character: `Y3E1` E019, E020; `Y3E2` E059; `Y3E4` E037, E038, E041, E042.

Evidence rows:

- `V00-E138` at `V00:1447`, `COTE:V00:spine55:para0021–0055`: Amasawa's father is a major patron who has already placed a daughter in the White Room.
- `Y2V01-E037` at `Y2_V01:1657`, `COTE:Y2V01:spine14:para0332;`: Amasawa steers Ayanokōji toward a specific sheathed petty knife while shopping for cooking tools.
- `Y2V02-E028` at `Y2_V02:1642`, `COTE:Y2V02:spine12:para0530–0557`: Amasawa admits participation in the Hōsen knife plan and claims she is not Ayanokōji’s enemy.
- `Y2V04-E001` at `Y2_V04:1529`, `COTE:Y2V04:spine12:para0003–0006`: Amasawa describes herself as an assisted-reproduction child who never knew her parents.
- `Y2V04_5-E046` at `Y2_V04_5:1309`, `COTE:Y2V04.5:spine13:para0260–0280`: Amasawa immediately infers that Ayanokōji relied on the chairman’s daughter as one person with partial White Room knowledge.
- `Y2V06-E080` at `Y2_V06:1123`, `COTE:Y2V06:spine14:para0920–0955`: Amasawa understands that the White Room side now regards her as failed or unnecessary.

Passage-index rows:

- `Y2_V02:1749`, `COTE:Y2V02:spine12:para0275–0620`: Kei ordinary intimacy / Amasawa intrusion
- `Y2_V07:1763`, `COTE:Y2V07:spine15:para0400–0534`: Amasawa-Kushida-Ayanokōji confrontation
- `Y2_V08:1403`, `COTE:Y2V08:spine12:para0418–0464`: Amasawa ordinary-life future / Ayanokōji deference
- `Y2_V11:1175`, `COTE:Y2V11:spine18:para0239`: Amasawa describes Yagami relation as sibling-like
- `Y2_V11:1176`, `COTE:Y2V11:spine18:para0273`: Ayanokōji's message: Amasawa still has value

Scene spans:

- from `Y2_V08:1266`, `COTE:Y2V08:spine12:para0418–0464` (8 rows): Amasawa begins choosing ordinary school continuation while retaining extreme deference to Ayanokōji.
- from `Y2_V11:1111`, `COTE:Y2V11:spine18:para0206–0280` (8 rows): Amasawa grief, Yagami sibling-like bond, self-worth collapse, Nagumo confrontation, Ayanokoji value message
- from `Y2_V12:1041`, `COTE:Y2V12:spine13:para0328–0352` (3 rows): Amasawa post-Yagami state: decision to remain, Nanase task, tethering intent, legible authorship, and retained ability to refuse

**Counterexample to keep in view:** She refuses to make comparison with Ayanokōji the meaning of her life, unlike Yagami.

**Missing:** White Room childhood is mostly reported. Motives behind her Y3 cooperation remain partial.

## NANASE_TSUBASA — 七瀬翼 / Nanase Tsubasa

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `INST:54` | Passage: Nanase Tsubasa / Grievance-framed antagonism develops into cooperative conduct / Claimed personal history and possible deeper protective role remain … | none inline |
| History | `Y2_V03:433` | Heading: 8. Nanase Tsubasa - grief, justice, performed identity, and revised allegiance | none inline |
| History | `Y2_V03:459` | Heading: 8.3 Matsuo Eiichirō is not a White Room identity clue | none inline |
| Turning point | `Y2_V03:405` | Heading: 7.5 The hand to Nanase - moral difference and structural resemblance | none inline |
| Turning point | `Y2_V03:488` | Passage: Nanase's movement from hostile operative to proposed collaborator is not a hidden-all-along reveal. | none inline |
| Turning point | `Y2_V08:504` | Heading: 9.4 Nanase’s deeper role remains unresolved | `COTE:Y2V08:spine12:para0603–0609` |
| Voice | `VOICE2:1171` | Heading: 16. Nanase Tsubasa — `私` / `ボク` as explicit self-authored psychological technology | none inline |
| Voice | `Y2_S09:1361` | Heading: 20. Nanase Tsubasa — `私 / ボク` as performed identity with behavioral effect | none inline |
| Relationships | `Y2_V01:646` | Heading: 9.2 Nanase Tsubasa — principled vocabulary, class loyalty, and complicity | none inline |
| Relationships | `Y2_V02:1007` | Heading: 12.2 Nanase Tsubasa | none inline |
| Counterexample | `Y2_V04:1066` | Heading: 18.2 Nanase — protection through instrumentalized attachment | none inline |
| Counterexample | `Y2_S09:1392` | Heading: 20.3 Disclosure self-correction restores authorship | none inline |
| Y3 state | `Y3E2:61` | Row E001: Nanase remembers Eiichirō alive with prolonged impaired consciousness and Tsukishiro securing care. | `COTE:Y3V02:spine11:para0002–para0017` |
| Y3 state | `Y3E2:116` | Row E056: Nanase asks for unpredictable early expulsion; Shiraishi declines, identifying an assigned observer role and ordinary three-year student condition. | `COTE:Y3V02:spine18:para0260–para0276` |
| Y3 state | `Y3E2:117` | Row E057: Nanase describes an intermediate affiliation, may seek other helpers, and warns her own early expulsion could oppose Shirogane’s wishes; Shiraishi refuses names. | `COTE:Y3V02:spine18:para0277–para0290` |

Also useful: `Y3E4:97` (y3 state, E037); `Y2_S09:608` (voice); `Y3E4:102` (y3 state, E042).

Year-3 ledger rows naming this character: `AD3_1:87`, `AI3_1:92`, `AI3_2:68`.

Every Year-3 evidence row naming this character: `Y3E1` E018, E056, E057; `Y3E2` E001, E003, E018, E019, E020, E055, E056, E057, E062; `Y3E4` E037, E038, E039, E040, E041, E042.

Evidence rows:

- `Y2V01-E030` at `Y2_V01:1650`, `COTE:Y2V01:spine15:para0387;`: Nanase tests Horikita with the possibility of becoming first-year D's alternative leader.
- `Y2V01-E031` at `Y2_V01:1651`, `COTE:Y2V01:spine15:para0076`: Nanase describes Hōsen's polity as thorough individualism that he coercively imposes.
- `Y2V02-E036` at `Y2_V02:1650`, `COTE:Y2V02:spine13:para0014–0064`: Nanase states that the bounty deadline is the beginning of the second semester and declines to identify other participants.
- `Y2V03-E001` at `Y2_V03:1136`, `COTE:Y2V03:spine12:para0015`: Nanase frames grief as requiring a justice that permits sustained action.
- `Y2V04-E012` at `Y2_V04:1540`, `COTE:Y2V04:spine13:para0038–0051`: Nanase says she followed an observer from the Komiya/Kinoshita scene and identifies Amasawa as having monitored it.
- `Y2V04_5-E099` at `Y2_V04_5:1362`, `COTE:Y2V04.5:spine15:para0400–0470`: Nanase continues checking Ayanokōji after the island out of a protective/observational motive rather than simple hostility.

Passage-index rows:

- `Y2_V02:1757`, `COTE:Y2V02:spine16:para0123–0136`: Tsukishiro–Nanase closing reveal
- `Y2_V08:1404`, `COTE:Y2V08:spine12:para0549–0625`: Tsukishiro/Nanase governing-intent hypothesis

Scene spans:

- from `Y2_V08:1274`, `COTE:Y2V08:spine12:para0549–0625` (18 rows): Ayanokōji explicitly reopens Tsukishiro intent, Nanase function, Matsuo/Eiichirō, and admission provenance as hypotheses.
- from `Y2_V12:1041`, `COTE:Y2V12:spine13:para0328–0352` (3 rows): Amasawa post-Yagami state: decision to remain, Nanase task, tethering intent, legible authorship, and retained ability to refuse

**Counterexample to keep in view:** She asks for Ayanokōji's expulsion in order to help him, so neither ally nor enemy is adequate.

**Missing:** Ordinary life without mission relevance is thin. Her Y3 affiliation is attributed and incompletely disclosed.

## YAGAMI_TAKUYA — 八神 / Yagami Takuya (given-name kanji not recorded in the repo)

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `INST:53` | Passage: Yagami Takuya / Social performance and covert violence culminate in comparative fixation when denied his desired contest / Misreads convergent actors … | none inline |
| Boundary state | `ORD2:1211` | Heading: 5.11 Amasawa and Yagami — common curriculum, divergent desire | none inline |
| Introduction | `Y2_V01:694` | Heading: 9.4 Yagami Takuya — social access is not institutional origin | none inline |
| Introduction | `Y2_V02:1040` | Heading: 12.4 Yagami Takuya | none inline |
| Turning point | `Y2_V04_5:681` | Heading: 14. Yagami Takuya and Amasawa Ichika — one cohort, divergent selves | `COTE:Y2V04.5:spine16:para0654–0748` |
| Turning point | `Y2_V07:844` | Heading: 13. Yagami — exceptional ability without an independent self | `COTE:Y2V07:spine13:para0268–0302`<br>`COTE:Y2V07:spine18:para0208–0215`<br>`COTE:Y2V07:spine18:para0271–0283` |
| Voice | `VOICE2:1257` | Heading: 18. Yagami Takuya — polished public competence and catastrophic register collapse | none inline |
| Relationships | `Y2_V03:713` | Heading: 15.2 Yagami emerges as a covert political operator | none inline |
| Relationships | `Y2_V05:558` | Heading: 8.1 Yagami authors pressure while staying near the rule boundary | `COTE:Y2V05:spine12:para0584–0657` |
| Relationships | `Y2_V04:789` | Heading: 12.4 Yagami’s support is revealed as counter-authorship | none inline |
| Counterexample | `Y2_V07:1119` | Heading: 18.2 Yagami — removal as possible return to prior ownership | none inline |
| Counterexample | `Y2_S09:1772` | Heading: 27.2 Yagami's anti-climax is genre denial, not merely missing payoff | none inline |

Every Year-3 evidence row naming this character: `Y3E2` E023.

Evidence rows:

- `Y2V02-E060` at `Y2_V02:1674`, `COTE:Y2V02:spine14:para0374–0377`: Yagami holds his phone in the left hand and writes his name with the free other hand in highly polished script.
- `Y2V03-E060` at `Y2_V03:1195`, `COTE:Y2V03:spine19:para0163`: Yagami reveals Kushida past and Ayanokōji knowledge under first-year pressure.
- `Y2V04-E089` at `Y2_V04:1617`, `COTE:Y2V04:spine17:para0300–0358`: Yagami offers tablet/penalty strategy that independently overlaps with Tsubaki’s own plan.
- `Y2V04_5-E127` at `Y2_V04_5:1390`, `COTE:Y2V04.5:spine16:para0666–0675`: Yagami tells Amasawa that she is no longer on the White Room side.
- `Y2V05-E042` at `Y2_V05:1645`, `COTE:Y2V05:spine12:para0584–0615`: Yagami predicts from the disclosed rules that a sacrifice-type question may appear despite lacking a new Tsukishiro briefing.
- `Y2V07-E060` at `Y2_V07:1627`, `COTE:Y2V07:spine13:para0265–0285`: Yagami’s student-council minutes are written with unusually immaculate, orderly handwriting.

Passage-index rows:

- `Y2_V02:1753`, `COTE:Y2V02:spine14:para0001–0640`: First-year politics / Yagami testimony
- `Y2_V07:1758`, `COTE:Y2V07:spine13:para0220–0302`: Yagami handwriting suspicion
- `Y2_V07:1760`, `COTE:Y2V07:spine14:para0420–0515`: Kushida terminates the Yagami relationship
- `Y2_V07:1768`, `COTE:Y2V07:spine17:para0040–0488`: Yagami student-council-room convergence
- `Y2_V07:1773`, `COTE:Y2V07:spine18:para0208–0223`: Yagami trap mechanics
- `Y2_V11:1175`, `COTE:Y2V11:spine18:para0239`: Amasawa describes Yagami relation as sibling-like

Scene spans:

- from `Y2_V11:1111`, `COTE:Y2V11:spine18:para0206–0280` (8 rows): Amasawa grief, Yagami sibling-like bond, self-worth collapse, Nagumo confrontation, Ayanokoji value message
- from `Y2_V12:1041`, `COTE:Y2V12:spine13:para0328–0352` (3 rows): Amasawa post-Yagami state: decision to remain, Nanase task, tethering intent, legible authorship, and retained ability to refuse

**Counterexample to keep in view:** His public competence was real, not a mask over nothing.

**Missing:** Closed after Y2V07 withdrawal. Ordinary desire is trace level. Y3V02 shows that his Kushida history was fabricated, so his self-reports are not biography.

## KIRYUIN_FUKA — 鬼龍院 / Kiryūin Fūka (given-name kanji not recorded in the repo)

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Position | `Y2_V02:933` | Heading: 11. Kōenji, Kiryūin, and the refusal of institutional ownership | none inline |
| Position | `Y2_V02:955` | Heading: 11.2 Kiryūin — the institutional prize is not universally valuable | none inline |
| Turning point | `Y2_V04:917` | Heading: 15. Kiryūin Fūka — autonomous excellence as proof against single-author systems | none inline |
| Turning point | `Y2_V09:706` | Passage: The resolution of the Kiryūin case is one of the strongest institutional scenes in Year 2. | none inline |
| Ordinary life | `Y2_V04_5:990` | Heading: 21.1 `COTE:Y2V04.5:ill-08` — Kiryūin and relaxed autonomous presence | none inline |
| Ordinary life | `Y2_V11:892` | Passage: Kiryūin refuses to wager third-year pooled resources because they are not hers to spend. The likely Hashimoto transfer arrangement remains … | none inline |
| Relationships | `Y2_V06:671` | Heading: 17. Nagumo Miyabi — success without a worthy counterparty becomes political exhaustion | `COTE:Y2V06:spine16:para0100–0160` |
| Relationships | `Y2_V09_5:236` | Heading: 10. Kiryuuin - freedom as self-authored inefficiency | none inline |
| Counterexample | `Y2_V04:1701` | Row Y2V04-E173: Kiryuuin frames protecting a junior as a natural senior obligation while also acting from her own curiosity/judgment. | `COTE:Y2V04:spine18:para1128–1160` |
| Counterexample | `Y2_V09:668` | Heading: 14. Kiriyama — counter-authorship from inside dependency | none inline |
| Decisive rows | `Y2_V02:1683` | Row Y2V02-E069: Kiryūin rejects Class A as necessary for her future because she trusts her own ability. | `COTE:Y2V02:spine14:para0803–0813` |
| Decisive rows | `Y2_V02:1684` | Row Y2V02-E070: Kiryūin says other people’s scoring of her has no meaning. | `COTE:Y2V02:spine14:para0814–0816` |
| Decisive rows | `Y2_V04:1700` | Row Y2V04-E172: Kiryuuin arrives after deliberately breaking her watch to become less GPS-visible and chooses to intervene. | `COTE:Y2V04:spine18:para1128–1160` |
| Decisive rows | `Y2_V04:1712` | Row Y2V04-E184: Kiryuuin says she will not disclose Ayanokoji’s hidden situation and does not pry into the family/political context. | `COTE:Y2V04:spine18:para1280–1285` |
| Decisive rows | `Y2_V06:1160` | Row Y2V06-E117: Kiryūin tells Nagumo he has already achieved year-group domination, Class A, and student-council success and should graduate without chasing juniors. | `COTE:Y2V06:spine16:para0120–0145` |

Also useful: `Y2_V04_5:1283` (decisive rows, Y2V04_5-E020).

Every Year-3 evidence row naming this character: none.

Evidence rows:

- `Y2V02-E068` at `Y2_V02:1682`, `COTE:Y2V02:spine14:para0769–0772`: Kiryūin is the only student with A+ in both academics and physical ability in the current OAA data.
- `Y2V04-E052` at `Y2_V04:1580`, `COTE:Y2V04:spine15:para0293–0344`: Kiryuuin is independently maintaining a top-ten solo position.
- `Y2V04-E053` at `Y2_V04:1581`, `COTE:Y2V04:spine15:para0293–0344`: Kiryuuin anticipates a Nagumo-versus-Koenji collision and senses Ayanokoji is hiding greater strength.
- `Y2V04-E174` at `Y2_V04:1702`, `COTE:Y2V04:spine18:para1173–1223`: Kiryuuin occupies Shiba sufficiently for Ayanokoji to fight Tsukishiro one-on-one.
- `Y2V04_5-E018` at `Y2_V04_5:1281`, `COTE:Y2V04.5:spine12:para0050–0085`: Kiryūin tells Ayanokōji that third-year observation of him is deliberate and widespread.
- `Y2V04_5-E172` at `Y2_V04_5:1435`, `COTE:Y2V04.5:ill-08`: Kiryūin is portrayed reclining with relaxed bodily confidence before her discussion of Nagumo’s surveillance network.

Passage-index rows:

- `Y2_V02:1754`, `COTE:Y2V02:spine14:para0665–0900`: Kiriyama / Kiryūin / Nagumo politics

Scene spans:

- from `Y2_V09:1259`, `COTE:Y2V09:spine16:para0401–0550` (8 rows): The attempted Kiryūin framing demonstrates how true reports can produce false attribution when proxy authority is hidden; investigation shifts from …
- from `Y2_V09_5:625`, `COTE:Y2V09.5:spine13:para0271–0451` (8 rows): Kiryuuin chooses freedom over inherited prestige and Class-A optimization; ANHS private-point jurisdiction is shown to have hard institutional …
- from `Y2_V11:1027`, `COTE:Y2V11:spine13:para0336–0546` (8 rows): Nagumo contest terms, Kiryuin jurisdiction over pooled resources, bounded wagering
- from `Y2_V11:1059`, `COTE:Y2V11:spine15:para0020–0289` (8 rows): Sakayanagi post-Kamuro destabilization, Hiyori expression, Kiryuin ordinary-future material

**Counterexample to keep in view:** She calls protecting a junior a natural senior duty, so she is not simply indifferent.

**Missing:** No ledger home at all (two ledger mentions, none in a character ledger). Family and voice are unprofiled. The arc closes at graduation. The Y2V02 position needs recheck for the original wording.

## IBUKI_MIO — 伊吹澪 / Ibuki Mio

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Introduction | `Y1_V03:1061` | Heading: 12. Ryūen Kakeru and Ibuki Mio | none inline |
| Turning point | `Y1_V07:1664` | Heading: 29.7 Ibuki’s partial boundary | none inline |
| Turning point | `Y1_V10:912` | Heading: 14.2 Ishizaki and Ibuki generate the rescue demand | none inline |
| Turning point | `Y2_V04:566` | Heading: 8.3 Ibuki refuses an unearned victory | none inline |
| Ordinary life | `Y1_V04_5:506` | Heading: 5. Ibuki Mio | `Y1V04.5\|spine:14\|p:0205-0230`<br>`Y1V04.5\|spine:14\|p:0385-0405` |
| Ordinary life | `Y1_V07_5:533` | Heading: 5.2 Ibuki cannot stop turning leisure into competition | `Y1V07.5-E023 = Y1V07.5\|spine:12\|p:0341-0360`<br>`Y1V07.5-E024 = Y1V07.5\|spine:12\|p:0397-0416` |
| Voice | `VOICE2:1392` | Heading: 23. Ibuki Mio — blunt antagonism as stable social relation | none inline |
| Voice | `Y1_S09:1211` | Heading: 20.2 Ibuki Mio: roughness with situational manners | `Y1V04.5-E021 = Y1V04.5\|spine:17\|p:0238-0253`<br>`Y1V07.5-E016 = Y1V07.5\|spine:12\|p:0060-0110` |
| Relationships | `REL2:371` | Heading: 15. Horikita Suzune – Ibuki Mio | none inline |
| Relationships | `Y2_V04:536` | Heading: 8. Horikita Suzune and Ibuki Mio — explicit cooperation as developmental countermodel | none inline |
| Counterexample | `Y1_V03:1102` | Heading: 12.4 Ibuki's partial agency | none inline |
| Counterexample | `Y2_V05:1684` | Row Y2V05-E081: Yabu proposes using YES to expel Ibuki, illustrating how the rule can become a personal-grievance weapon. | `COTE:Y2V05:spine15:para0150–0220` |
| Y3 state | `Y3E1:110` | Row E029: Katsuragi teaches and contests cost; Ibuki threatens to leave a discussion that rejects dissent, and Ryūen asks for her reasoning while remaining uncertain. | `COTE:Y3V01:spine16:para0637–para0796` |
| Y3 state | `Y3E4:84` | Row E024: Ibuki refuses the one-token role without repayment assurance; Katsuragi accepts the objection and volunteers, as do other representatives and Kushida. | `COTE:Y3V04:spine13:para0333–para0406` |
| Y3 state | `Y3E4:110` | Row E050: Ibuki independently interrupts the humiliation despite disliking Kushida; Kushida rejects help that threatens her survival tactic. | `COTE:Y3V04:spine17:para0191–para0243` |

Also useful: `Y1_V03:1088` (introduction); `Y3E4:131` (y3 state, E071); `Y2_V04_5:495` (relationships); `Y2_S09:900` (voice); `Y3E4:134` (y3 state, E074); `Y2_V11:221` (relationships).

Year-3 ledger rows naming this character: `RL3_3:74`, `CC3_4:67`.

Every Year-3 evidence row naming this character: `Y3E1` E029, E044; `Y3E2` E022, E025, E065; `Y3E3` E055, E061, E062, E066; `Y3E4` E001, E024, E035, E036, E050, E054, E055, E064, E068, E069, E071, E074, E075, E076, E079.

Evidence rows:

- `Y1V03-E039` at `Y1_V03:1874`, `Y1V03|spine:36|p:0192-0205`: Ibuki retrieves the hidden radio; she explains that the camera's unexpected break forced the riskier card theft and radio contact.
- `Y1V04.5-E008` at `Y1_V04_5:1564`, `Y1V04.5|spine:14|p:0193-0202`: Ibuki participates seriously in the fortune-telling session and thanks the fortune-teller politely.
- `Y1V07.5-E022` at `Y1_V07_5:2406`, `Y1V07.5|spine:12|p:0260-0310`: Ibuki accuses Ayanokōji of inconsistently claiming to want invisibility while repeatedly using ability; he cruelly says she was too …
- `Y2V04-E046` at `Y2_V04:1574`, `COTE:Y2V04:spine15:para0060–0114`: Ibuki’s prolonged solo isolation produces food, sleep, and hydration problems.
- `Y2V04_5-E073` at `Y2_V04_5:1336`, `COTE:Y2V04.5:spine14:para0810–0890`: Ibuki reveals the Year 1 rooftop confrontation and Ayanokōji’s hidden defeat of Ryūen to Horikita.
- `Y2V06-E063` at `Y2_V06:1106`, `COTE:Y2V06:spine14:para0190–0310`: Ibuki becomes an abrasive cross-class bridge who helps Horikita physically reach and confront Kushida.

Passage-index rows:

- `Y2_V10:1413`, `COTE:Y2V10:spine14:para0295–0349`: Ibuki sacrifice thought experiment reveals friendship-generated hesitation

Scene spans:

- from `Y2_V10:1230`, `COTE:Y2V10:spine11:para0300–0412` (5 rows): Horikita-Ibuki-Kushida abrasive social integration and emergent friendship
- from `Y2_V10:1277`, `COTE:Y2V10:spine14:para0295–0357` (8 rows): Ayanokoji advice about external sacrifice, Ibuki friendship, and Horikita leadership style
- from `Y2_V11:1051`, `COTE:Y2V11:spine14:para0021–0301` (8 rows): Horikita/Ibuki request, consent boundary, training, two-on-one realism, and observation task

**Counterexample to keep in view:** She rejects unearned victory and refuses expendable roles, so loyalty to Ryūen is conditional.

**Missing:** No dedicated ledger section at Y2. Family is absent. Direct motive appears mostly through refusals.

## KATSURAGI_KOHEI — 葛城康平 / Katsuragi Kōhei

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| History | `Y1_V04_5:549` | Heading: 6. Katsuragi Kōhei | `Y1V04.5\|spine:15\|p:0040-0059` |
| History | `Y1_V04_5:580` | Heading: 6.3 Katsuragi's sister changes the meaning of rule-breaking | none inline |
| Turning point | `Y1_V03:1201` | Heading: 14.1 Katsuragi's defensive model | none inline |
| Turning point | `Y1_V10:772` | Heading: 11.2 Katsuragi is a decoy; Yahiko is the true target | none inline |
| Turning point | `Y1_V11:659` | Heading: 13. Katsuragi, Keisei, and the limits of factional revenge | none inline |
| Relationships | `Y1_V03:1211` | Heading: 14.2 Yahiko and the cost of subordinate error | none inline |
| Relationships | `Y2_V03:625` | Heading: 13.1 Katsuragi is already changing how Ryūen's polity makes decisions | none inline |
| Relationships | `Y2_V09_5:302` | Heading: 14. Ryuen and Katsuragi - predation acquires internal friction | none inline |
| Counterexample | `Y2_V05:827` | Heading: 12.3 Katsuragi institutionalizes the succession question | `COTE:Y2V05:spine15:para0319–0366` |
| Counterexample | `Y1_V05:1090` | Heading: 14.3 Katsuragi's internal opposition | none inline |
| Counterexample | `Y2_V02:898` | Heading: 10.3 Consent survives formally | none inline |
| Y3 state | `Y3E1:110` | Row E029: Katsuragi teaches and contests cost; Ibuki threatens to leave a discussion that rejects dissent, and Ryūen asks for her reasoning while remaining uncertain. | `COTE:Y3V01:spine16:para0637–para0796` |
| Y3 state | `Y3E2:100` | Row E040: Katsuragi vows to stop rule violations; Ryūen contemplates exploiting Hiyori’s attachment, while she reads Kiyotaka’s absence as indifference. | `COTE:Y3V02:spine16:para0426–para0467` |
| Y3 state | `Y3E3:91` | Row E031: Ryūen recognizes school-created scarcity; Katsuragi questions obsession with Kiyotaka while both weigh defensive supplies and unused rival tactics. | `COTE:Y3V03:spine17:para0002–para0059` |
| Y3 state | `Y3E4:84` | Row E024: Ibuki refuses the one-token role without repayment assurance; Katsuragi accepts the objection and volunteers, as do other representatives and Kushida. | `COTE:Y3V04:spine13:para0333–para0406` |

Also useful: `Y2_V02:861` (turning point); `Y3E4:94` (y3 state, E034).

Year-3 ledger rows naming this character: `RL3_3:69`.

Every Year-3 evidence row naming this character: `Y3E1` E029; `Y3E2` E040; `Y3E3` E023, E031; `Y3E4` E021, E024, E030, E034, E064, E067, E074, E076.

Evidence rows:

- `Y1V03-E023` at `Y1_V03:1858`, `Y1V03|spine:24|p:0110-0137`: Katsuragi defends an informal norm of territorial restraint and uses reciprocal-retaliation logic to stop Horikita's attempted intrusion.
- `Y1V04-E030` at `Y1_V04:2616`, `Y1V04|spine:26|p:0092-0121`: Katsuragi explicitly defines refusal to talk as a thinking-based strategy suited to Class A's position.
- `Y1V10-E077` at `Y1_V10:1459`, `Y1V10|spine:17|p:0374-0430`: Katsuragi accepts the apparent decision because he recognizes the factional power imbalance and even urges Yahiko to survive under …
- `Y2V02-E077` at `Y2_V02:1691`, `COTE:Y2V02:spine15:para0225–0231`: Katsuragi signs the transfer contract and Ryūen allows him to retain and voice distinct strategic opinions.
- `Y2V03-E042` at `Y2_V03:1177`, `COTE:Y2V03:spine18:para0041`: Katsuragi directly stops Ryūen from overextending for a marginal target.
- `Y2V05-E084` at `Y2_V05:1687`, `COTE:Y2V05:spine15:para0300–0305`: Katsuragi insists that anonymity prevents a suspected ballot from becoming absolute proof merely through confident accusation.

Passage-index rows:

- `Y2_V02:1755`, `COTE:Y2V02:spine15:para0001–0255`: Kanzaki reform / Katsuragi transfer / card trade

Scene spans:

- from `Y2_V09_5:681`, `COTE:Y2V09.5:spine15:para0058–0416` (8 rows): Katsuragi supplies Ryuen with tutoring, caution, analytic dissent, and anti-escalation friction while Ryuen remains the dominant predatory …
- from `Y2_V12:1072`, `COTE:Y2V12:spine16:para0001–0310` (10 rows): Katsuragi counterplay and Sakayanagi-class contest: distributed competence, class knowledge, and early examination adaptation

**Counterexample to keep in view:** He agrees to a decoy in Y3V04 while appearing to refuse, so principled does not mean transparent.

**Missing:** No dedicated ledger section. Voice is unprofiled. Interior motive for choosing Ryūen comes from the recruitment scene and must be reread.

## SAKURA_AIRI — 佐倉愛里 / Sakura Airi

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `CORE:1263` | Heading: 9.4 Airi becomes a counter-author from outside the institution | none inline |
| Introduction | `Y1_V02:443` | Heading: 6. Sakura Airi: masks, chosen visibility, and the right to be believed | none inline |
| Introduction | `Y1_V02:491` | Heading: 6.3 Photography gives Sakura authorship over the gaze | none inline |
| Turning point | `Y1_V06:846` | Heading: 22.3 Airi and low-coercion development | none inline |
| Turning point | `Y2_V05:602` | Heading: 9. Sakura Airi and the Ayanokōji Group — friendship meets disposability | `COTE:Y2V05:spine12:para0285–0365`<br>`COTE:Y2V05:spine17:para0850–0910`<br>`COTE:Y2V05:spine17:para0884–0895` |
| Turning point | `Y2_V05:690` | Heading: 9.7 Airi’s final image refuses reduction to the sacrificed file | `COTE:Y2V05:spine17:para1079–1103` |
| Ordinary life | `Y1_V04_5:688` | Heading: 8.3 Airi is given the right to reject | `Y1V04.5\|spine:26\|p:0158-0173` |
| Ordinary life | `Y1_V04_5:669` | Heading: 8. Sakura Airi and Yamauchi Haruki | `Y1V04.5\|spine:26\|p:0158-0173`<br>`Y1V04.5\|spine:26\|p:0220-0234`<br>`Y1V04.5\|spine:26\|p:0235` |
| Voice | `Y1_S09:344` | Heading: 3.1 Sakura before “the witness” | `Y1V02-E003 = Y1V02\|spine:11\|p:0003-0005`<br>`Y1V02-E037 = Y1V02\|spine:39\|p:0340-0341` |
| Voice | `Y1_S09:1205` | Heading: 20.1 Sakura Airi: keigo as defensive distance | `Y1V02-E001 = Y1V02\|spine:09\|p:0009-0010`<br>`Y1V04.5-E021 = Y1V04.5\|spine:17\|p:0238-0253` |
| Relationships | `REL2:444` | Heading: 22. Haruka Hasebe – Airi Sakura – Akito Miyake – Keisei Yukimura | none inline |
| Relationships | `Y2_V04_5:642` | Heading: 13.1 Airi’s desire to change is self-authored | none inline |
| Counterexample | `CORE:1776` | Heading: 15.9 Airi | none inline |
| Counterexample | `FF:276` | Heading: 5.3 Sakura Airi | none inline |
| Afterlife | `CC3_2:71` | Passage: Airi / Reported modest television appearances after expulsion / Outside development is not justification of expulsion or a complete new biography | none inline |

Also useful: `Y2_V07:527` (turning point); `CORE:1226` (boundary state); `CORE:1547` (boundary state).

Year-3 ledger rows naming this character: `CC3_1:97`, `CC3_2:71`.

Every Year-3 evidence row naming this character: `Y3E2` E038.

Evidence rows:

- `Y1V02-E001` at `Y1_V02:1986`, `Y1V02|spine:09|p:0009-0010`: Sakura describes living behind a false mask, yet says that only then can she cease being herself and become herself.
- `Y1V03-E024` at `Y1_V03:1859`, `Y1V03|spine:26|p:0007-0020`: Sakura voluntarily asks to accompany Ayanokōji and insists that being with him is enjoyable despite her anxiety.
- `Y1V05-E027` at `Y1_V05:1674`, `Y1V05|spine:27|p:0110-0125`: Sakura reports avoiding last place and receives straightforward encouragement from Ayanokoji.
- `Y1V07.5-E047` at `Y1_V07_5:2431`, `Y1V07.5|spine:13|p:0633-0692`: Airi gives Ayanokōji his first gloves after noticing his interest; he recognizes the personal attention but withholds how unprecedented the …
- `Y1V10-E025` at `Y1_V10:1407`, `Y1V10|spine:13|p:0381-0416`: Airi’s fear of being useless shows how the vote makes low social visibility feel like existential institutional vulnerability.
- `Y2V05-E140` at `Y2_V05:1743`, `COTE:Y2V05:spine17:para1000–1065`: Airi asks Haruka to vote for her expulsion, the class completes a 38–0 removal vote, and the Ayanokōji Group is left morally fractured.

Passage-index rows:

- `Y2_V07:1766`, `COTE:Y2V07:spine16:para0318–0345`: Airi/Shizuku outside-school restart
- `Y2_V07:1767`, `COTE:Y2V07:spine16:para0350–0390`: Haruka returns in Airi’s maid outfit

Scene spans:

- from `Y2_V12:1037`, `COTE:Y2V12:spine13:para0271–0324` (4 rows): Haruka/Airi aftermath: Haruka recovery, attempted group reintegration, Ayanokoji withdrawal, and deliberate interruption of further intimacy

**Counterexample to keep in view:** Her later success never justifies the expulsion, and she is not the passive victim Haruka imagined.

**Missing:** Off-campus life after Y2V07 is known only through reports. No letter-graded voice.

## HASEBE_HARUKA — 長谷部波瑠加 / Hasebe Haruka

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `CORE:1244` | Heading: 9.3 Haruka — grievance is not pathology | none inline |
| Boundary state | `CORE:1297` | Heading: 9.5 Haruka's return does not require forgiveness | none inline |
| Turning point | `Y2_V05:650` | Heading: 9.4 Haruka’s substitution tests whether self-sacrifice can become an institution | `COTE:Y2V05:spine17:para0960–0990` |
| Turning point | `Y2_V07:229` | Heading: 4.1 `長谷部波瑠加の独白` — grief authors a revenge script | none inline |
| Turning point | `Y2_V07:551` | Heading: 7.3 Haruka’s return is not forgiveness | `COTE:Y2V07:spine18:para0015–0023`<br>`COTE:Y2V07:spine18:para0020–0041` |
| Ordinary life | `Y2_V04_5:669` | Heading: 13.4 Haruka sees the emotional distance | none inline |
| Ordinary life | `Y1_V07:1800` | Heading: 32.5 Haruka and Airi in winter | none inline |
| Relationships | `REL2:444` | Heading: 22. Haruka Hasebe – Airi Sakura – Akito Miyake – Keisei Yukimura | none inline |
| Relationships | `Y2_V07:585` | Passage: Keisei, Akito, and Haruka begin reconnecting after the festival. They look toward Ayanokōji. | none inline |
| Relationships | `Y2_V06:465` | Heading: 8. Haruka, Akito, Keisei, and the Ayanokōji Group — moral disclosure destroys the old low-pressure space | `COTE:Y2V06:spine14:para1190–1285`<br>`COTE:Y2V06:spine14:para1230–1280`<br>`COTE:Y2V06:spine17:para0299–0318` |
| Counterexample | `Y2_V06:467` | Heading: 8.1 Haruka’s anger is not a misunderstanding | `COTE:Y2V06:spine14:para1190–1285` |
| Counterexample | `Y2_V12:469` | Heading: 15. Haruka, Airi, and the refusal to restore the old center | none inline |
| Counterexample | `Y2_V07:507` | Heading: 7.1 Haruka begins from a morally intelligible false totalization | none inline |
| Y3 state | `Y3E4:104` | Row E044: Haruka acknowledges guilt but no regret for advice helping avert Kiyotaka's responsibility expulsion; they renew a nickname and a prospective summer invitation. | `COTE:Y3V04:spine16:para0140–para0168` |

Year-3 ledger rows naming this character: `CC3_1:97`, `CC3_2:70`, `CC3_4:75`.

Every Year-3 evidence row naming this character: `Y3E2` E038; `Y3E4` E044.

Evidence rows:

- `Y1V06-E048` at `Y1_V06:1035`, `Y1V06|spine:15|p:0368-0445`: Haruka gives Ayanokōji the nickname Kiyopon; Airi then personally asks to join and is accepted by the group.
- `Y1V07.5-E035` at `Y1_V07_5:2419`, `Y1V07.5|spine:12|p:0948-0952`: Haruka defines the friendship group through voluntary attendance and absence of coercive obligation; Ayanokōji recognizes a model of …
- `Y2V04_5-E051` at `Y2_V04_5:1314`, `COTE:Y2V04.5:spine14:para0260–0325`: Haruka supports Airi’s presentation changes while Keisei offers academic help.
- `Y2V05-E139` at `Y2_V05:1742`, `COTE:Y2V05:spine17:para0910–1045`: Haruka offers herself instead, but Ayanokōji refuses criterion drift toward voluntary martyrdom; he then uses his model of Airi’s guilt, …
- `Y2V06-E013` at `Y2_V06:1056`, `COTE:Y2V06:spine12:para0090–0105`: Haruka’s silence and absence prevent the group’s digital continuity from functioning as relational repair.
- `Y2V07-E088` at `Y2_V07:1655`, `COTE:Y2V07:spine10:para0001–0029`: Haruka openly blames Horikita and Ayanokōji for sacrificing Airi and begins the volume committed to revenge.

Passage-index rows:

- `Y2_V07:1747`, `COTE:Y2V07:spine11:para0120–0338`: class planning / Haruka uncertainty / maid-café organization
- `Y2_V07:1765`, `COTE:Y2V07:spine16:para0100–0150`: Haruka-Akito sabotage / resignation confrontation
- `Y2_V07:1767`, `COTE:Y2V07:spine16:para0350–0390`: Haruka returns in Airi’s maid outfit
- `Y2_V07:1769`, `COTE:Y2V07:spine18:para0015–0055`: Haruka post-festival non-forgiveness and decision to stay

Scene spans:

- from `Y2_V12:1037`, `COTE:Y2V12:spine13:para0271–0324` (4 rows): Haruka/Airi aftermath: Haruka recovery, attempted group reintegration, Ayanokoji withdrawal, and deliberate interruption of further intimacy

**Counterexample to keep in view:** She admits her belief that all expelled people become unhappy was false, yet still does not forgive.

**Missing:** Voice is unprofiled. Family is thin. Y3 interior is partly reported through Miyake.

## MIYAKE_AKITO — 三宅明人 / Miyake Akito

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `CORE:1313` | Heading: 9.6 Akito — particular loyalty over frictionless reintegration | none inline |
| History | `Y1_V09:1329` | Row Y1V09-E026: Akito discloses his own rough middle-school past and proximity to Ryūen-era violence; the friendship group absorbs the information without redefining him by it. | `Y1V09\|spine:12\|p:0446-0487` |
| Turning point | `Y2_V06:207` | Heading: 4.1 `三宅明人の独白` — particular loyalty refuses class abstraction | `COTE:Y2V06:spine11:para0001–0045` |
| Turning point | `Y2_V06:487` | Heading: 8.4 Akito chooses particular loyalty | `COTE:Y2V06:spine11:para0001–0045`<br>`COTE:Y2V06:spine18:para0001–0029` |
| Role under pressure | `Y1_V08:1397` | Row Y1V08-E041: Akito volunteers to accept Ryūen and bear leader responsibility. | `Y1V08\|spine:11\|p:0586-0595` |
| Role under pressure | `Y1_V11:1498` | Row Y1V11-E132: Akito’s archery performance brings C class to three wins and makes the seventh event decisive. | `Y1V11\|spine:20\|p:0002-0040` |
| Relationships | `REL2:444` | Heading: 22. Haruka Hasebe – Airi Sakura – Akito Miyake – Keisei Yukimura | none inline |
| Relationships | `Y1_V06:682` | Passage: Ayanokōji says these are people around whom he does not need to force himself. Haruka drives nickname play. Akito provides low-pressure stability. … | none inline |
| Counterexample | `Y2_V06:835` | Heading: 21.10 `COTE:Y2V06:ill-18` — Haruka walks ahead; Akito follows | `COTE:Y2V06:spine18:para0020–0029` |
| Counterexample | `CORE:1342` | Heading: 9.8 The group survives only by ceasing to be the Ayanokōji Group | none inline |
| Y3 state | `Y3E1:96` | Row E015: Students respond differently to a proposed return; Miyake explicitly offers continued friendship and consultation across class lines. | `COTE:Y3V01:spine14:para0593–para0611` |

Year-3 ledger rows naming this character: `CC3_1:95`.

Every Year-3 evidence row naming this character: `Y3E1` E015.

Evidence rows:

- `Y2V06-E001` at `Y2_V06:1044`, `COTE:Y2V06:spine11:para0001–0012`: Akito describes himself as having drifted through life until school relationships gave him reasons to choose more deliberately.
- `Y2V06-E002` at `Y2_V06:1045`, `COTE:Y2V06:spine11:para0010–0022`: Akito treats Haruka’s emotional collapse as a relationship-specific obligation rather than merely a class-management problem.
- `Y2V06-E003` at `Y2_V06:1046`, `COTE:Y2V06:spine11:para0020–0035`: Akito recognizes that following Haruka could damage his own school life but cannot emotionally accept leaving her alone.
- `Y2V06-E004` at `Y2_V06:1047`, `COTE:Y2V06:spine11:para0030–0044`: Akito resolves to accompany Haruka if she chooses to leave, despite lacking any earlier self-image of that degree of commitment.
- `Y2V07-E101` at `Y2_V07:1668`, `COTE:Y2V07:spine18:para0027–0031`: Akito admits he intended to leave with Haruka.

Passage-index rows:

- `Y2_V07:1765`, `COTE:Y2V07:spine16:para0100–0150`: Haruka-Akito sabotage / resignation confrontation

**Counterexample to keep in view:** He calls himself passive, then prepares to leave school for a friend.

**Missing:** Voice is unprofiled. Family and later archery life are absent. The Y1V09 past-disclosure scene has only one evidence row and must be reread.

## YUKIMURA_TERUHIKO — 幸村輝彦 (啓誠) / Yukimura Teruhiko (Keisei)

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `CORE:1332` | Heading: 9.7 Keisei — continuity without centrality | none inline |
| Introduction | `Y1_V04:679` | Heading: 7.2 The first layer: Yukimura | none inline |
| Introduction | `Y1_V04:1735` | Heading: 15.2 Yukimura Teruhiko: academic hierarchy in a social-information exam | none inline |
| Turning point | `Y1_V06:376` | Heading: 5. Keisei — from rank consciousness to distributed ability | none inline |
| Turning point | `Y1_V08:710` | Heading: 8.4 Keisei’s identity crisis | none inline |
| Turning point | `Y1_V11:659` | Heading: 13. Katsuragi, Keisei, and the limits of factional revenge | none inline |
| Turning point | `Y2_V05:736` | Heading: 10.4 Keisei’s strategic agreement does not erase moral injury | none inline |
| Voice | `Y1_S09:993` | Heading: 14.3 Keisei’s evaluative register | `Y1V06-E034 = Y1V06\|spine:14\|p:0411-0416`<br>`Y1V11.5-E011 = Y1V11.5\|spine:12\|p:0126-0136` |
| Relationships | `REL2:444` | Heading: 22. Haruka Hasebe – Airi Sakura – Akito Miyake – Keisei Yukimura | none inline |
| Relationships | `Y1_V05:1183` | Heading: 17.1 Yukimura | none inline |
| Counterexample | `Y2_V06:479` | Heading: 8.3 Keisei converts fear into contribution | none inline |
| Counterexample | `Y1_V06:889` | Heading: 24.4 Keisei | none inline |
| Y3 state | `Y3E1:104` | Row E023: Horikita computes a four-student shortfall against Ichinose; Hirata organizes consultation and Yukimura distinguishes subject knowledge from OAA averages. | `COTE:Y3V01:spine16:para0102–para0203` |
| Y3 state | `CC3_3:79` | Passage: Satō / Yukimura / Sacrifice proposal / legal magazine support under VIP limits / Non-shooting roles retain agency; point weight is not human worth | none inline |

Year-3 ledger rows naming this character: `CC3_1:96`, `CC3_3:79`.

Every Year-3 evidence row naming this character: `Y3E1` E023; `Y3E3` E055.

Evidence rows:

- `Y1V04-E057` at `Y1_V04:2643`, `Y1V04|spine:36|p:0064-0120`: Yukimura carries the apparent favored-person phone; Ichinose detects the number/SIM vulnerability and exposes the first deception.
- `Y1V06-E031` at `Y1_V06:1018`, `Y1V06|spine:14|p:0350-0377`: Keisei links his sports-festival uselessness to his earlier contempt for academically weak classmates and rejects a moral distinction …
- `Y1V11-E088` at `Y1_V11:1454`, `Y1V11|spine:16|p:0866-0908`: Keisei pursues an unauthorized attempt to recruit Katsuragi despite Horikita’s rejection of the plan.
- `Y1V11.5-E008` at `Y1_V11_5:2007`, `Y1V11.5|spine:12|p:0075-0098`: Keisei openly owns the failed unilateral Katsuragi recruitment attempt rather than hiding responsibility.
- `Y2V02-E009` at `Y2_V02:1623`, `COTE:Y2V02:spine11:para0339–0415`: Keisei experiences Ayanokōji’s academic concealment as a personal trust breach but remains in the friend group.
- `Y2V05-E057` at `Y2_V05:1660`, `COTE:Y2V05:spine13:para0350–0415`: Keisei argues that Horikita should receive the Protect Point because losing the class leader would impose unusually high collective cost.

**Counterexample to keep in view:** He agrees with a strategic removal and still carries moral injury from it (Y2V05).

**Missing:** The family wound behind his chosen name is briefly treated and must be reread. Little interior in Y2-Y3.

## SATO_MAYA — 佐藤麻耶 / Satō Maya

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `CORE:1422` | Heading: 10.1 Satō Maya — horizontal support and independent moral witness | none inline |
| Turning point | `Y1_V07_5:712` | Heading: 8. Investigating Satō — romantic knowledge becomes personnel evaluation | none inline |
| Turning point | `Y1_V07_5:1034` | Heading: 13. Satō's confession — courage without reward | none inline |
| Turning point | `Y2_V01:950` | Heading: 11.3 Kei and Satō — independent friendship survives painful truth | none inline |
| Turning point | `Y2_V07:651` | Heading: 9.1 Satō becomes a genuine independent attachment | `COTE:Y2V07:spine18:para0233–0244`<br>`COTE:Y2V07:spine18:para0244` |
| Ordinary life | `Y1_V07_5:881` | Heading: 10. The Satō date — ordinary romance offered in transparent form | none inline |
| Ordinary life | `Y1_V07_5:957` | Heading: 10.4 Satō as a person with a future | none inline |
| Voice | `Y1_S09:1221` | Heading: 20.4 Satō Maya: ordinary directness | `Y1V07.5-E063 = Y1V07.5\|spine:14\|p:0738-0771` |
| Relationships | `REL2:387` | Heading: 17. Karuizawa Kei – Satō Maya | none inline |
| Relationships | `Y2_V09_5:180` | Heading: 7. Kei and Satou - horizontal autonomy grows while vertical dependency worsens | none inline |
| Relationships | `Y2_V04_5:1018` | Heading: 21.8 `COTE:Y2V04.5:ill-20` — Satō and Ayanokōji during ordinary cooperative play | none inline |
| Counterexample | `CORE:1784` | Heading: 15.10 Satō | none inline |
| Counterexample | `Y1_V07_5:999` | Heading: 12. Satō's private ugliness and Ayanokōji's proportional judgment | none inline |
| Counterexample | `Y2_V06:819` | Heading: 21.6 `COTE:Y2V06:ill-14` — Satō confronted with a temptation aimed at Kei | `COTE:Y2V06:spine15:para0574–0586` |
| Y3 state | `CC3_3:79` | Passage: Satō / Yukimura / Sacrifice proposal / legal magazine support under VIP limits / Non-shooting roles retain agency; point weight is not human worth | none inline |

Year-3 ledger rows naming this character: `CC3_1:98`.

Every Year-3 evidence row naming this character: `Y3E3` E055, E056.

Evidence rows:

- `Y1V06-E009` at `Y1_V06:996`, `Y1V06|spine:11|p:0070-0110`: Satō directly asks about Ayanokōji’s relationship status, links her interest to the relay, and exchanges contact information with him.
- `Y1V07-E022` at `Y1_V07:2019`, `Y1V07|spine:16|p:0304-0381`: Satō invites Ayanokōji to tea, but Chabashira summons him to the meeting in which his father appears.
- `Y1V07.5-E049` at `Y1_V07_5:2433`, `Y1V07.5|spine:14|p:0046-0125`: Satō arrives early, carefully dressed and carrying a hidden gift; the staged encounter with Hirata and Kei begins the double date.
- `Y2V04_5-E070` at `Y2_V04_5:1333`, `COTE:Y2V04.5:spine14:para0670–0710`: Satō retains some feeling for Ayanokōji but accepts Kei’s disclosure without friendship collapse.
- `Y2V05-E015` at `Y2_V05:1618`, `COTE:Y2V05:spine11:para0160–0247`: Satō, Matsushita, Mii-chan, Maezono and others contribute distinct practical knowledge to the proposed festival project.
- `Y2V06-E176` at `Y2_V06:1219`, `COTE:Y2V06:ill-14`: Satō is visually isolated at the moment a first-year tries to convert Kei’s vulnerability into romantic temptation.

Passage-index rows:

- `Y2_V07:1774`, `COTE:Y2V07:spine18:para0226–0250`: Tsubaki-Satō pressure reconstruction / Kei-Satō friendship

**Counterexample to keep in view:** She has a petty private reaction to losing, and chooses friendship anyway.

**Missing:** No letter-graded voice. Family is absent. Her Y3 willingness to be sacrificed needs direct reading.

## MATSUSHITA_CHIAKI — 松下千秋 / Matsushita Chiaki

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Interior | `Y1_V11_5:1159` | Heading: 22. Matsushita Chiaki: hidden ability is a class-wide epistemic problem, not a protagonist monopoly | none inline |
| Interior | `Y2_V09_5:274` | Passage: Some students want him to contribute more. Matsushita protects a legitimate counterclaim: if he stayed hidden, there may be reasons, and the class … | none inline |
| Turning point | `Y1_V11_5:1877` | Heading: 34.5 Matsushita functions as epistemic correction rather than power-creep reveal | none inline |
| Voice | `Y1_S09:1233` | Heading: 20.6 Matsushita Chiaki: controlled observation from the apparent background | `Y1V11.5-E101 = Y1V11.5\|spine:15\|p:0691-0724` |
| Voice | `Y1_S09:372` | Heading: 3.5 Sakayanagi and Matsushita: Ayanokōji becomes the observed object | `Y1V11-E001 = Y1V11\|spine:11\|p:0002-0008`<br>`Y1V11.5-E106 = Y1V11.5\|spine:16\|p:0001-0070` |
| Relationships | `Y2_V04_5:242` | Passage: Ayanokōji initially approaches the event as an optimization problem. Matsushita effectively tells him to stop overthinking and enjoy it. This is a … | `spine15:para0080–0140` |
| Counterexample | `Y1_S10:1041` | Heading: 16.4 Matsushita — concealment is not unique to Ayanokōji | `Y1V11.5-E106 = Y1V11.5\|spine:16\|p:0001-0070` |
| Decisive rows | `Y1_V11_5:2105` | Row Y1V11.5-E106: Matsushita’s perspective establishes an affluent, careful, achievement-conscious student whose goal includes Class A graduation. | `Y1V11.5\|spine:16\|p:0001-0070` |
| Decisive rows | `Y1_V11_5:2122` | Row Y1V11.5-E123: Matsushita accepts enough of the bounded story to leave while preserving private suspicions and Kei’s privacy. | `Y1V11.5\|spine:16\|p:0675-0680` |
| Decisive rows | `Y2_V02:1662` | Row Y2V02-E048: Matsushita offers to join Ayanokōji despite Trial risk, indicating that his hidden ability now has perceived survival value. | `COTE:Y2V02:spine13:para0872–0885` |
| Y3 state | `Y3E1:86` | Row E005: Ayanokōji reveals Matsushita’s earlier competence and assistance before rival leaders. | `COTE:Y3V01:spine13:para0166–para0183` |

Year-3 ledger rows naming this character: `CC3_1:94`.

Every Year-3 evidence row naming this character: `Y3E1` E005.

Evidence rows:

- `Y1V11.5-E108` at `Y1_V11_5:2107`, `Y1V11.5|spine:16|p:0131-0205`: Matsushita ranks classmates harshly while still caring about them, showing strategic judgment and attachment can coexist.
- `Y1V11.5-E110` at `Y1_V11_5:2109`, `Y1V11.5|spine:16|p:0276-0333`: Matsushita integrates dispersed clues—relay, arithmetic, relationships, Protection Point behavior—and tails Ayanokōji.
- `Y1V11.5-E119` at `Y1_V11_5:2118`, `Y1V11.5|spine:16|p:0551-0602`: Matsushita directly tests his hidden academics, athletics, and role in class events.
- `Y2V04_5-E089` at `Y2_V04_5:1352`, `COTE:Y2V04.5:spine15:para0100–0140`: Matsushita pushes him toward simply enjoying the event rather than treating leisure as another optimization task.

**Counterexample to keep in view:** She ranks classmates harshly while caring about them, and defends others' right not to be used.

**Missing:** Family is known only as affluent (Y1V11.5-E106). Friend-group ordinary life is trace. Her Year-2 role is intermittent.

## WANG_MEIYU — 王美雨 (みーちゃん) / Wang Mei-Yu

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Ordinary life | `Y1_V08:835` | Heading: 12. Hiyori and Mii-chan: quiet agency | none inline |
| Ordinary life | `Y1_V11:1246` | Heading: 28.3 Kōenji carrying Mii-chan | none inline |
| Turning point | `Y1_V11:684` | Heading: 14.1 Mii-chan represents the humane default | none inline |
| Turning point | `Y2_V06:549` | Heading: 12. Mii-chan — repair by trigger rather than capture | `COTE:Y2V06:spine14:para0625–0710`<br>`COTE:Y2V06:spine14:para0760–0855` |
| Turning point | `Y2_V10:199` | Heading: 4.5 Kōenji and Mii-chan — genuine obligation cannot be manufactured into leverage | `COTE:Y2V10:spine13:para0418–0425`<br>`COTE:Y2V10:spine13:para0426–0444`<br>`COTE:Y2V10:spine13:para0462–0477` |
| Voice | `Y1_S09:1227` | Heading: 20.5 Mii-chan: humane directness | `Y1V11-E072 = Y1V11\|spine:16\|p:0061-0120` |
| Relationships | `Y1_V09:1136` | Heading: Mii-chan | none inline |
| Relationships | `Y2_V06:811` | Heading: 21.4 `COTE:Y2V06:ill-12` — Kei and Mii-chan in awkward hallway proximity | `COTE:Y2V06:spine14:para0725–0737` |
| Counterexample | `CC3_4:68` | Passage: Wang / Sound minority-vote reasoning and help despite prior injury; later receives Kōenji's gift / Soft speech is compatible with firm judgment; gift … | none inline |
| Decisive rows | `Y2_V05:1618` | Row Y2V05-E015: Satō, Matsushita, Mii-chan, Maezono and others contribute distinct practical knowledge to the proposed festival project. | `COTE:Y2V05:spine11:para0160–0247` |
| Decisive rows | `Y2_V07:1580` | Row Y2V07-E013: The maid-café planning core includes Satō, Matsushita, Mii-chan, and Maezono, giving multiple non-leader students operational ownership. | `COTE:Y2V07:spine11:para0120–0160` |
| Y3 state | `Y3E4:69` | Row E009: Ike and Shinohara attempt cooperation; Kiyotaka privately credits sincerity, then deliberately rejects them and praises Kushida/Wang. | `COTE:Y3V04:spine12:para0210–para0260` |
| Y3 state | `Y3E4:77` | Row E017: Shinohara secures the office through pressure on Wang, Kushida's persona and Ike's allegiance; Kushida withdraws. | `COTE:Y3V04:spine13:para0043–para0110` |
| Y3 state | `Y3E4:132` | Row E072: Kōenji gives Wang a large unspecified transfer, prohibits onward transfer and escorts her immediately into the goal. | `COTE:Y3V04:spine19:para0336–para0368` |

Year-3 ledger rows naming this character: `CC3_4:68`.

Every Year-3 evidence row naming this character: `Y3E4` E009, E017, E020, E033, E043, E072, E078.

Evidence rows:

- `Y1V08-E065` at `Y1_V08:1421`, `Y1V08|spine:13|p:0040-0054`: Mii-chan’s isolation reveals how unfamiliar-group pressure can reproduce exclusion before solidarity forms.
- `Y1V09-E028` at `Y1_V09:1331`, `Y1V09|spine:13|p:0063-0071`: Mii-chan seeks romantic advice because Hirata described Ayanokōji as especially reliable; Ayanokōji is genuinely pleased by the praise.
- `Y1V09-E029` at `Y1_V09:1332`, `Y1V09|spine:13|p:0091-0123`: Mii-chan explains her attraction to Hirata and her migration/language history, turning a side conversation into concrete social biography …
- `Y1V11-E092` at `Y1_V11:1458`, `Y1V11|spine:17|p:0049-0105`: Mii-chan persists in approaching Hirata because she believes suffering is precisely when a person should be supported.
- `Y2V06-E072` at `Y2_V06:1115`, `COTE:Y2V06:spine14:para0625–0685`: Mii-chan’s withdrawal is tied to guilt, public exposure of her feelings, and inability to face ordinary school life.
- `Y2V06-E074` at `Y2_V06:1117`, `COTE:Y2V06:spine14:para0710–0785`: Mii-chan contacts and visits Ayanokōji herself rather than being forcibly brought to him.

Passage-index rows:

- `Y2_V10:1409`, `COTE:Y2V10:spine13:para0418–0425`: Kōenji is Mii-chan's anonymous benefactor

**Counterexample to keep in view:** She helps Kushida after being hurt by her and refuses to become cruel, so soft speech is not weakness.

**Missing:** Migration and language history rests on one row (Y1V09-E029) and must be reread at source. Sources use both Wang and Mii-chan, so search both names. Voice is unprofiled.

## IKE_KANJI — 池寛治 / Ike Kanji

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Introduction | `Y1_V01:824` | Heading: 10.3 Ike and Yamauchi: immaturity and social belonging | none inline |
| Introduction | `Y1_V02:1121` | Heading: 11.3 Ike and Yamauchi expose the volume’s uncomfortable continuum of looking | none inline |
| Turning point | `Y1_V03:486` | Heading: 7.1 Ike Kanji: usefulness as self-recognition | none inline |
| Turning point | `Y2_V03:542` | Heading: 10. Ike, Shinohara, and Komiya - the right not to be substituted | none inline |
| Turning point | `Y2_V04_5:192` | Heading: 4.2 `池と小宮と` — legitimacy and motivation become relational | `COTE:Y2V04.5:spine11:para0100–0230`<br>`COTE:Y2V04.5:spine11:para0240–0380` |
| Ordinary life | `Y1_V04_5:360` | Heading: 3.7 `池寛治と山内春樹と須藤健の夏休み（番外編）` | none inline |
| Ordinary life | `Y1_V07_5:591` | Heading: 6.1 Ike protects Shinohara | `Y1V07.5-E032 = Y1V07.5\|spine:12\|p:0836-0895`<br>`Y1V07.5-E033 = Y1V07.5\|spine:12\|p:0896-0932` |
| Ordinary life | `Y1_V11_5:661` | Heading: 11. Hiyori, books, Ike and Shinohara: reciprocal development without a designer | none inline |
| Voice | `Y1_S09:985` | Heading: 14.2 Ike’s ordinary social intelligence | `Y1V03-E010 = Y1V03\|spine:18\|p:0097-0112`<br>`Y1V07.5-E031 = Y1V07.5\|spine:12\|p:0752-0835` |
| Relationships | `Y1_V05:1189` | Heading: 17.2 Ike | none inline |
| Relationships | `Y2_V03:884` | Heading: 19.2 Ike and Shinohara - care is made more visible than eloquence | none inline |
| Counterexample | `CC3_4:70` | Passage: Ike / Valid participation objection, complicity alongside protests, distress after expulsion / Concern does not undo failure to stop abuse; his own … | none inline |
| Y3 state | `Y3E4:69` | Row E009: Ike and Shinohara attempt cooperation; Kiyotaka privately credits sincerity, then deliberately rejects them and praises Kushida/Wang. | `COTE:Y3V04:spine12:para0210–para0260` |
| Y3 state | `Y3E4:109` | Row E049: Shinohara uses delayed earned tokens and persona threats to force Kushida to bow; Ike objects but fails to stop the coercion. | `COTE:Y3V04:spine17:para0069–para0190` |
| Y3 state | `Y3E4:140` | Row E080: Shinohara's earlier split with Ike plus the ten-token payment makes her the loser; she is expelled and Ike's distress requires restraint. Kushida preferred Ike to lose. | `COTE:Y3V04:spine20:para0131–para0145` |

Year-3 ledger rows naming this character: `CC3_4:70`.

Every Year-3 evidence row naming this character: `Y3E2` E031; `Y3E4` E009, E017, E022, E049, E051, E075, E080.

Evidence rows:

- `Y1V03-E010` at `Y1_V03:1845`, `Y1V03|spine:18|p:0097-0112`: Ike rapidly solves the fire-starting problem through camping experience; narration recognizes the rarity and value of that experience in …
- `Y1V07.5-E032` at `Y1_V07_5:2416`, `Y1V07.5|spine:12|p:0836-0895`: Ike protects Shinohara during a public dispute by creating a face-saving explanation, invoking witnesses and consequences, and …
- `Y1V11-E073` at `Y1_V11:1439`, `Y1V11|spine:16|p:0150-0185`: Ike’s awkward movement toward Shinohara provides another example of adolescent life continuing beneath the institutional contest.
- `Y1V11.5-E051` at `Y1_V11_5:2050`, `Y1V11.5|spine:13|p:0070-0121`: Ike fears future expulsion after Sudō’s improvement and decides to work on academics and fitness while Shinohara promises to improve too.
- `Y2V03-E021` at `Y2_V03:1156`, `COTE:Y2V03:spine16:para0070`: Ike has made real emotional progress even if it is incomplete.
- `Y2V04_5-E012` at `Y2_V04_5:1275`, `COTE:Y2V04.5:spine11:para0250–0300`: Ike tells Komiya that he confessed to Shinohara and that she accepted him.

Scene spans:

- from `Y2_V10:1273`, `COTE:Y2V10:spine14:para0138–0170` (4 rows): Ike strategy and Horikita correction of her low-status competence model

**Counterexample to keep in view:** He objects to Shinohara's cruelty and still goes along with it.

**Missing:** Interior after Shinohara's expulsion exists only in a late Y3V04 scene and needs the Y3V05 delta.

## SHINOHARA_SATSUKI — 篠原さつき / Shinohara Satsuki

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Introduction | `Y1_V05:607` | Passage: Shinohara's objection is equally rational at the individual level. The weaker student loses chances at private points, academic protection, and the … | none inline |
| Ordinary life | `Y1_V07_5:591` | Heading: 6.1 Ike protects Shinohara | `Y1V07.5-E032 = Y1V07.5\|spine:12\|p:0836-0895`<br>`Y1V07.5-E033 = Y1V07.5\|spine:12\|p:0896-0932` |
| Ordinary life | `Y1_V11_5:661` | Heading: 11. Hiyori, books, Ike and Shinohara: reciprocal development without a designer | none inline |
| Turning point | `Y1_V09:371` | Passage: The novel makes this asymmetry especially clear through negative proof. When Yamauchi demands proof that Shinohara did *not* engage in compensated … | none inline |
| Turning point | `Y2_V03:542` | Heading: 10. Ike, Shinohara, and Komiya - the right not to be substituted | none inline |
| Turning point | `Y2_V04_5:192` | Heading: 4.2 `池と小宮と` — legitimacy and motivation become relational | `COTE:Y2V04.5:spine11:para0100–0230`<br>`COTE:Y2V04.5:spine11:para0240–0380` |
| Relationships | `Y1_V05:1657` | Row Y1V05-E010: Shinohara objects that weaker students lose individual reward and academic-protection opportunities. | `Y1V05\|spine:19\|p:0040-0052` |
| Relationships | `Y2_V06:1083` | Row Y2V06-E040: Kei acknowledges that her group’s comments about Shinohara were hurtful and attempts repair after Kushida exposes them. | `COTE:Y2V06:spine13:para0113–0145` |
| Counterexample | `CC3_4:69` | Passage: Shinohara / Starts with sincere cooperation, later withholds earnings, humiliates and surveils; is expelled / Provocation is causal context, not … | none inline |
| Y3 state | `Y3E4:69` | Row E009: Ike and Shinohara attempt cooperation; Kiyotaka privately credits sincerity, then deliberately rejects them and praises Kushida/Wang. | `COTE:Y3V04:spine12:para0210–para0260` |
| Y3 state | `Y3E4:77` | Row E017: Shinohara secures the office through pressure on Wang, Kushida's persona and Ike's allegiance; Kushida withdraws. | `COTE:Y3V04:spine13:para0043–para0110` |
| Y3 state | `Y3E4:90` | Row E030: Katsuragi separates the popularity label from its incentives; Shinohara turns Kushida's reputation into future rescue insurance. | `COTE:Y3V04:spine13:para0621–para0720` |
| Y3 state | `Y3E4:109` | Row E049: Shinohara uses delayed earned tokens and persona threats to force Kushida to bow; Ike objects but fails to stop the coercion. | `COTE:Y3V04:spine17:para0069–para0190` |
| Y3 state | `Y3E4:129` | Row E069: Horikita's warning leads Shinohara to inspect Ibuki's real fifty; Kushida demands thirty-four owed tokens while a nominal five could switch the apparent victim. | `COTE:Y3V04:spine19:para0184–para0275` |
| Y3 state | `Y3E4:130` | Row E070: Shinohara finally transfers ten of the thirty-four owed, protecting some of the couple's retained pool. | `COTE:Y3V04:spine19:para0276–para0295` |

Also useful: `Y3E4:135` (y3 state, E075); `Y3E4:140` (y3 state, E080).

Year-3 ledger rows naming this character: `CC3_4:69`.

Every Year-3 evidence row naming this character: `Y3E4` E009, E017, E030, E049, E069, E070, E071, E075, E080.

Evidence rows: none outside those listed above.

**Counterexample to keep in view:** She begins Y3V04 in sincere cooperation and pays ten tokens at the end, against a simple villain reading.

**Missing:** Voice is unprofiled. Family is absent. The motive for the V04 escalation is interpreted from conduct. Post-expulsion life is absent.

## YAMAUCHI_HARUKI — 山内春樹 / Yamauchi Haruki

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Introduction | `Y1_V01:824` | Heading: 10.3 Ike and Yamauchi: immaturity and social belonging | none inline |
| Introduction | `Y1_V04:1791` | Heading: 15.7 Yamauchi Haruki: romantic desire as a manipulable incentive | none inline |
| Ordinary life | `Y1_V04_5:360` | Heading: 3.7 `池寛治と山内春樹と須藤健の夏休み（番外編）` | none inline |
| Ordinary life | `Y1_V04_5:669` | Heading: 8. Sakura Airi and Yamauchi Haruki | `Y1V04.5\|spine:26\|p:0158-0173`<br>`Y1V04.5\|spine:26\|p:0220-0234`<br>`Y1V04.5\|spine:26\|p:0235` |
| Turning point | `Y1_V04_5:706` | Heading: 8.4 Yamauchi's rejection produces modest growth | `Y1V04.5\|spine:26\|p:0220-0234` |
| Turning point | `Y1_V09:371` | Passage: The novel makes this asymmetry especially clear through negative proof. When Yamauchi demands proof that Shinohara did *not* engage in compensated … | none inline |
| Turning point | `Y1_V10:723` | Heading: 10. Yamauchi: culpable actor and manipulated experimental subject | none inline |
| Counterexample | `Y1_V10:1086` | Heading: Yamauchi | none inline |
| Counterexample | `Y1_V10:1315` | Heading: 24.1 “Yamauchi is objectively the least valuable human in C class.” | none inline |

Every Year-3 evidence row naming this character: none.

Evidence rows:

- `Y1V04.5-E038` at `Y1_V04_5:1594`, `Y1V04.5|spine:26|p:0220-0233`: Yamauchi accepts rejection, recognizes his attraction was shallow, and says expressing feelings creates responsibility for the person …
- `Y1V09-E059` at `Y1_V09:1362`, `Y1V09|spine:16|p:0625-0649`: Yamauchi demands proof that Shinohara did not engage in compensated dating; the scene makes negative proof impossible and shows how …
- `Y1V10-E055` at `Y1_V10:1437`, `Y1V10|spine:16|p:0071-0150`: Yamauchi’s anti-Ayanokōji coalition has recruited a substantial portion of the class using Sakayanagi’s promised outside praise as …
- `Y1V10-E089` at `Y1_V10:1471`, `Y1V10|spine:18|p:0331-0395`: Yamauchi’s emotional breakdown turns the abstract pruning decision into an embodied irreversible loss; Kōenji repeatedly provokes him …

**Counterexample to keep in view:** He accepts rejection and sees that his love was shallow, which blocks the worthless-student reading.

**Missing:** Closed at Y1V10. Family, voice and any off-campus future are absent. Six deep-reading sections support a short monograph only.

## ISHIZAKI_DAICHI — 石崎大地 / Ishizaki Daichi

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `CORE:1436` | Heading: 10.2 Ishizaki Daichi — rivalry without total antagonism | none inline |
| Turning point | `Y1_V07:1399` | Heading: 24. What Ryūen gains | none inline |
| Turning point | `Y1_V10:912` | Heading: 14.2 Ishizaki and Ibuki generate the rescue demand | none inline |
| Turning point | `Y2_V02:1663` | Row Y2V02-E049: Ishizaki proposes cross-class cooperation and says he rates Ayanokōji at least comparably to Ryūen. | `COTE:Y2V02:spine13:para0593–0664` |
| Ordinary life | `Y2_V12_5:335` | Heading: 13. Ishizaki and Hiyori — the ordinary future Ayanokōji does not choose | `COTE:Y2V12.5:spine20:para0107-para0187` |
| Ordinary life | `Y2_V04_5:1270` | Row Y2V04_5-E007: Ishizaki explicitly says he invites Ayanokōji because he likes him as a friend rather than as a recruitment target. | `COTE:Y2V04.5:spine11:para0100–0145` |
| Ordinary life | `Y2_V06:1151` | Row Y2V06-E108: Ayanokōji observes that Ishizaki increasingly asserts independent will rather than functioning as pure Ryūen extension. | `COTE:Y2V06:spine15:para0490–0535` |
| Relationships | `Y1_S04:1637` | Heading: 15.2 Ishizaki and Albert: followers who choose continuation | `Y1V07-E104 = Y1V07\|spine:41\|p:0101-0134` |
| Relationships | `REL2:422` | Heading: 20. Ryūen Kakeru – followers | none inline |
| Decisive rows | `Y1_V07:2101` | Row Y1V07-E104: Ishizaki and Albert wait for Ryūen and want to follow him, while Ryūen tries to keep them outside the responsibility for the rooftop. | `Y1V07\|spine:41\|p:0101-0134` |
| Decisive rows | `Y1_V07:2102` | Row Y1V07-E105: A Class D student has paid part of the camera repair and Ishizaki/Albert threaten to leave if Ryūen does; Ryūen infers Ayanokōji supplied the idea, but the source does not directly confirm that authorship. | `Y1V07\|spine:41\|p:0135-0174` |
| Decisive rows | `Y1_V08:1446` | Row Y1V08-E090: Ishizaki initially rejects assistance, revealing pride and class mistrust inside the temporary group. | `Y1V08\|spine:15\|p:0245-0333` |
| Counterexample | `REL2:467` | Heading: 23. Secondary but diagnostically important nodes | none inline |
| Y3 state | `Y3E1:108` | Row E027: Morishita challenges the inference from apparent surveillance; Ryūen arrives, restrains Ishizaki physically, and Ishizaki reports Hiyori’s upset. | `COTE:Y3V01:spine16:para0407–para0497` |
| Y3 state | `Y3E3:115` | Row E055: Ibuki pressures protesting Ishizaki into shielding her; Sudō eliminates at least seven B students in this sequence, aided by Yukimura's loaded magazines, and rescues Satō. | `COTE:Y3V03:spine20:para0239–para0301` |

Also useful: `Y1_V08:1461` (decisive rows, Y1V08-E105); `Y2_V02:1693` (decisive rows, Y2V02-E079).

Year-3 ledger rows naming this character: `CC3_1:110`.

Every Year-3 evidence row naming this character: `Y3E1` E027; `Y3E3` E055.

Evidence rows:

- `Y1V10-E069` at `Y1_V10:1451`, `Y1V10|spine:17|p:0059-0122`: Ishizaki and Ibuki discuss whether D class can realistically compete without Ryūen, converting former submission into a voluntary …
- `Y1V10-E093` at `Y1_V10:1475`, `Y1V10|spine:18|p:0526-0575`: Ishizaki and Ibuki ask Ayanokōji to save Ryūen, converting former coerced followers into voluntary agents seeking his preservation.
- `Y2V04_5-E008` at `Y2_V04_5:1271`, `COTE:Y2V04.5:spine11:para0120–0165`: Ishizaki treats his own class problems as matters his class must resolve rather than something Ayanokōji should fix.

**Counterexample to keep in view:** He offers friendship across class lines without betraying his class.

**Missing:** Voice is unprofiled in the reconstruction protocol. How he resolves loyalty to Ryūen against cross-class friendship is not shown.

## KAMURO_MASUMI — 神室真澄 / Kamuro Masumi

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| History | `Y1_V09:982` | Heading: 23. Kamuro as a mirror of coerced development | none inline |
| History | `Y1_V09:314` | Heading: 3.5 `一之瀬の秘密、神室の秘密` | none inline |
| Turning point | `Y2_V10:602` | Heading: 10.4 Kamuro's exit refuses victimhood | `COTE:Y2V10:spine18:para0038–0052`<br>`COTE:Y2V10:spine18:para0053–0064`<br>`COTE:Y2V10:spine18:para0075–0086` |
| Turning point | `Y2_V10:586` | Heading: 10.3 The lottery is "fair" precisely where Sakayanagi's self-knowledge is false | `COTE:Y2V10:spine17:para0103–0131`<br>`COTE:Y2V10:spine17:para0141–0167` |
| Ordinary life | `Y2_V09_5:286` | Heading: 13. Hashimoto, Kamuro, Kito, Morishita - Sakayanagi's class is becoming plural | none inline |
| Relationships | `REL2:435` | Heading: 21. Sakayanagi Arisu – Kamuro Masumi, Yamamura Miki, Hashimoto Masayoshi | none inline |
| Relationships | `Y1_V09:1132` | Heading: Kamuro | none inline |
| Relationships | `Y2_V10:552` | Heading: 10. Sakayanagi Arisu, Kamuro Masumi, and Hashimoto Masayoshi — the optimizer discovers a friend after the model has already killed the choice | `COTE:Y2V10:spine17:para0339–0375`<br>`COTE:Y2V10:spine17:para0389–0462`<br>`COTE:Y2V10:spine17:para0103–0131` |
| Counterexample | `Y1_V07:1782` | Heading: 32.2 Kamuro and mutual leverage | none inline |
| Counterexample | `RIV:481` | Heading: Kamuro exposes relational value omitted by optimization | none inline |
| Afterlife | `Y2_V10:935` | Heading: REJECT — any implication that Kamuro's value is exhausted by her class contribution | none inline |
| Afterlife | `Y2_V12_5:159` | Passage: `また今度`—“next time”—is thus more than a farewell phrase. Sakayanagi's institutional future ends, but her personhood is not exhausted by ANHS … | none inline |

Every Year-3 evidence row naming this character: none.

Evidence rows:

- `Y1V09-E042` at `Y1_V09:1345`, `Y1V09|spine:14|p:0130-0143`: Kamuro asks whether criminality makes someone evil; Ayanokōji rejects equivalence between legal status and moral worth and suspects at …
- `Y1V09-E043` at `Y1_V09:1346`, `Y1V09|spine:14|p:0167-0207`: Kamuro recounts Sakayanagi catching her shoplifting one week after entrance and correctly inferring habitual theft from her practiced …
- `Y1V09-E046` at `Y1_V09:1349`, `Y1V09|spine:14|p:0261-0304`: Kamuro identifies Ichinose’s secret as shoplifting and asks Ayanokōji to stop Sakayanagi, creating a direct moral and strategic mirror …

Passage-index rows:

- `Y2_V10:1424`, `COTE:Y2V10:spine17:para0141–0169`: Kamuro restores Yamamura's equal chance and draws the losing lot
- `Y2_V10:1432`, `COTE:Y2V10:spine18:para0038–0052`: Kamuro plans a post-ANHS educational future
- `Y2_V10:1433`, `COTE:Y2V10:spine18:para0053–0064`: Kamuro still physically cares for Sakayanagi at departure
- `Y2_V10:1434`, `COTE:Y2V10:spine18:para0075–0086`: Kamuro asks Sakayanagi to make the traitor follow the same road
- `Y2_V10:1437`, `COTE:Y2V10:spine18:para0157–0169`: Sakayanagi recognizes Kamuro had become her friend

Scene spans:

- from `Y2_V10:1350`, `COTE:Y2V10:spine17:para0103–0179` (10 rows): Sakayanagi dropout pool, lottery, Kamuro-Yamamura equal-risk draw, and Kamuro expulsion
- from `Y2_V10:1384`, `COTE:Y2V10:spine18:para0002–0093` (5 rows): Kamuro farewell, future after ANHS, ordinary care, and final request to Sakayanagi
- from `Y2_V11:1059`, `COTE:Y2V11:spine15:para0020–0289` (8 rows): Sakayanagi post-Kamuro destabilization, Hiyori expression, Kiryuin ordinary-future material

**Counterexample to keep in view:** She serves under leverage yet becomes the friend Sakayanagi cannot replace.

**Missing:** No dedicated ledger section. Voice is unprofiled. Family is thin. Life after expulsion in Y2V10 is absent.

## YAMAMURA_MIKI — 山村美紀 / Yamamura Miki

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Interior | `Y2_S09:649` | Heading: 5.4 Yamamura — invisibility becomes first-person political evidence | none inline |
| Interior | `Y2_V08:636` | Heading: 13.1 Yamamura: visibility as social correction | `COTE:Y2V08:spine16:para0083–0110` |
| Turning point | `Y2_V09_5:316` | Heading: 15. Yamamura - fear of disposability and the right to remain a person after failure | none inline |
| Turning point | `Y2_V11:247` | Heading: 4.9 Yamamura at the vending machine — value is the right to matter before the result is known | none inline |
| Turning point | `Y2_V11:352` | Heading: 6. Yamamura Miki — from institutional shadow to person whose hesitation should count | none inline |
| Voice | `VOICE2:1369` | Heading: 22. Yamamura Miki — quiet existence becoming self-assertable | none inline |
| Voice | `Y2_S09:1435` | Heading: 21.4 Yamamura Miki — low visibility is not low interior density | none inline |
| Relationships | `REL2:435` | Heading: 21. Sakayanagi Arisu – Kamuro Masumi, Yamamura Miki, Hashimoto Masayoshi | none inline |
| Relationships | `Y2_V11:141` | Heading: 4.1 Yamamura's monologue — existence precedes usefulness | none inline |
| Counterexample | `Y2_S09:2564` | Heading: 40.13 Morishita and Yamamura | none inline |
| Counterexample | `Y2_V11:653` | Heading: 19.2 Strength — Yamamura's grievance is more precise than “I wanted to be saved” | none inline |
| Future | `Y2_V12_5:177` | Passage: Yamamura and Morishita nonetheless demonstrate that the polity is not empty. Yamamura's grief reflects genuine attachment after V11's recognition … | none inline |
| Y3 state | `Y3E1:106` | Row E025: Ayanokōji lets Yamamura develop at her own pace publicly while privately valuing cultivation of a useful information source. | `COTE:Y3V01:spine16:para0284–para0300` |
| Y3 state | `Y3E2:93` | Row E033: Morishita mediates Yamamura’s request through teasing, an obsolete meeting place and reputational embarrassment. | `COTE:Y3V02:spine16:para0032–para0098` |
| Y3 state | `Y3E2:95` | Row E035: Kiyotaka assigns investigation of Shiraishi and accepts uncertain results, privately treating both possible target interpretations as manageable. | `COTE:Y3V02:spine16:para0157–para0175` |

Also useful: `Y3_V03:164` (y3 state).

Year-3 ledger rows naming this character: `CC3_1:104`, `CC3_2:72`, `CC3_3:73`.

Every Year-3 evidence row naming this character: `Y3E1` E025; `Y3E2` E033, E034, E036; `Y3E3` E024, E037, E063.

Evidence rows: none outside those listed above.

Passage-index rows:

- `Y2_V08:1416`, `COTE:Y2V08:spine16:para0083–0110`: Yamamura social visibility
- `Y2_V10:1424`, `COTE:Y2V10:spine17:para0141–0169`: Kamuro restores Yamamura's equal chance and draws the losing lot
- `Y2_V11:1171`, `COTE:Y2V11:spine11:para0015`: Yamamura insists on her existence despite social invisibility
- `Y2_V11:1174`, `COTE:Y2V11:spine18:para0129`: Yamamura explains why effortless discard invalidated the meaning of being called valuable
- `Y2_V11:1177`, `COTE:Y2V11:spine19:para0196`: Sakayanagi is explicitly free to become closer, more distant, or separate from Yamamura

Scene spans:

- from `Y2_V08:1350`, `COTE:Y2V08:spine16:para0083–0110` (6 rows): Sustained cross-class proximity makes Yamamura socially visible and changes her experience of group time.
- from `Y2_V09_5:697`, `COTE:Y2V09.5:spine15:para0633–0658` (8 rows): Yamamura fears disposability after failure, rejects Ryuen private-secret dependency, and self-authors an immediate truthful report that closes her …
- from `Y2_V11:981`, `COTE:Y2V11:spine11:para0002–0021` (8 rows): Yamamura prologue: social invisibility, existence claim, remembered permission to speak, and unnamed new feeling
- from `Y2_V11:1019`, `COTE:Y2V11:spine13:para0133–0308` (8 rows): mixed-group formation, Hiyori ordinary friendship, Yamamura inclusion, Hashimoto integration
- from `Y2_V11:1077`, `COTE:Y2V11:spine16:para0283–0592` (8 rows): Yamamura being skipped/misnamed, Hiyori inclusion, card-game ordinary competence

**Counterexample to keep in view:** She claims a value that does not depend on usefulness, so "useful shadow" is wrong.

**Missing:** No dedicated ledger section despite 247 deep-reading line hits. Family is thin. The protocol restricts portability to near-analogue scenes.

## MORISHITA_AI — 森下藍 / Morishita Ai

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Introduction | `Y2_V09_5:286` | Heading: 13. Hashimoto, Kamuro, Kito, Morishita - Sakayanagi's class is becoming plural | none inline |
| Introduction | `Y2_V10:189` | Heading: 4.4 Morishita Ai — dormant capacity becomes active under institutional danger | `COTE:Y2V10:spine12:para0323–0368` |
| Turning point | `Y2_V10:676` | Heading: 11.3 Morishita is a warning against leader-centric models of Class A | none inline |
| Turning point | `Y2_V12_5:177` | Passage: Yamamura and Morishita nonetheless demonstrate that the polity is not empty. Yamamura's grief reflects genuine attachment after V11's recognition … | none inline |
| Turning point | `Y2_V12_5:263` | Passage: Immediately afterward, Ayanokōji tells Morishita and Yamamura that Sakayanagi left “important advice” for the former A class. His narration then … | `COTE:Y2V12.5:spine17:para0163-para0178` |
| Voice | `Y2_S09:1427` | Heading: 21.3 Morishita Ai — idiosyncrasy defeats administrative neatness | none inline |
| Counterexample | `CC3_4:73` | Passage: Morishita / Comic names and practical failures coexist with criticism of favoritism and secrecy; limited gift / Jokes are not biography or a binding … | none inline |
| Y3 state | `Y3E1:88` | Row E007: The new class is skeptical; Morishita participates in seating decisions and exposes his unfamiliarity with a children’s song. | `COTE:Y3V01:spine14:para0011–para0093` |
| Y3 state | `Y3E1:113` | Row E032: The class’s inherited study culture works without constant supervision. Shiraishi’s timing signal lets Ayanokōji catch Morishita’s eraser teasing. | `COTE:Y3V01:spine17:para0179–para0276` |
| Y3 state | `Y3E1:135` | Row E054: Morishita initiates observation without Ayanokōji, admits Shiraishi after argument, and warns that uninformed allies are being used as tools. | `COTE:Y3V01:spine20:para0179–para0249` |
| Y3 state | `Y3E1:136` | Row E055: Shiraishi names his voice and danger as attractions; Morishita and Shiraishi turn a romance prompt into a carp pun. | `COTE:Y3V01:spine20:para0250–para0267` |
| Y3 state | `Y3E3:72` | Row E012: Morishita refuses command and is allowed a guard role; Shimazaki volunteers because he prefers thinking to wandering; Kiyotaka retains responsibility. | `COTE:Y3V03:spine14:para0349–para0404` |
| Y3 state | `Y3E3:74` | Row E014: Yoshida's training suggestion gains Morishita's support and Kiyotaka's acceptance; the class tests its communication and locates Kōenji. | `COTE:Y3V03:spine15:para0080–para0163` |
| Y3 state | `Y3E4:141` | Row E081: Kiyotaka tells Yoshida Hiyori is special and invokes Shiraishi; Yoshida then recruits Sanada/Morishita's surplus donations for the rescue. | `COTE:Y3V04:spine20:para0146–para0188` |

Year-3 ledger rows naming this character: `CC3_1:103`, `CC3_3:74`, `CC3_4:73`.

Every Year-3 evidence row naming this character: `Y3E1` E007, E008, E010, E027, E032, E054, E055; `Y3E2` E028, E033, E034, E041, E066; `Y3E3` E009, E010, E012, E014, E020, E035, E037; `Y3E4` E046, E048, E081.

Evidence rows: none outside those listed above.

Scene spans:

- from `Y2_V09_5:737`, `COTE:Y2V09.5:spine16:para0558–0647` (8 rows): OAA provides useful surface orientation while Morishita independent investigation and threat assessment demonstrate bottom-up A-class agency …
- from `Y2_V10:1251`, `COTE:Y2V10:spine12:para0301–0368` (10 rows): Kei protection anxiety and Morishita scrutiny of public persona versus vulnerability
- from `Y2_V11:1005`, `COTE:Y2V11:spine12:para0335–0484` (6 rows): Morishita/Yamamura observation and the widening class-A internal conflict
- from `Y2_V11:1035`, `COTE:Y2V11:spine13:para0577–0804` (8 rows): craft/play/ordinary tasks reveal Hiyori, Morishita, Yamamura, and Ayanokoji capacities
- from `Y2_V11:1085`, `COTE:Y2V11:spine17:para0016–0226` (8 rows): Horikita information work, rooftop disclosure, Morishita play, Ayanokoji changed social self

**Counterexample to keep in view:** She acts on her own judgement and is wrong or clumsy at times, so she is not a hidden mastermind.

**Missing:** No Year-2 ledger section. Personal history is absent; motive is stated as curiosity and judgement, not biography.

## KITO_HAYATO — 鬼頭隼 / Kitō Hayato

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Ordinary life | `Y2_V08:655` | Heading: 13.2 Kitō: ambition makes competition morally specific | none inline |
| Ordinary life | `Y2_V08:1344` | Row Y2V08-E123: Kitō’s fashion ambition makes the personal cost of class rivalry legible. | `COTE:Y2V08:spine15:para0640` |
| Turning point | `Y2_V08:256` | Heading: 4.7 Mixed-group constitutional conflict — Ryūen cannot export sovereignty automatically | `COTE:Y2V08:spine15:para0001–0011` |
| Turning point | `Y2_V12:590` | Row: Kitō’s defeat and anger embodied | `COTE:Y2V12:spine16:para0279` |
| Relationships | `Y2_V08:632` | Heading: 13. Yamamura and Kitō — the rival becomes visible | `COTE:Y2V08:spine16:para0083–0110` |
| Relationships | `Y2_V09_5:286` | Heading: 13. Hashimoto, Kamuro, Kito, Morishita - Sakayanagi's class is becoming plural | none inline |
| Decisive rows | `Y2_V04:1649` | Row Y2V04-E121: Kito attempts to identify the hidden commander and Utomiya intercepts him. | `COTE:Y2V04:spine17:para1032–1094` |
| Decisive rows | `Y3E1:133` | Row E052: Kitō explains that he chose Sakayanagi for the chance of Class A, not personal devotion. Ayanokōji rebukes his failure to protect Sawada. | `COTE:Y3V01:spine20:para0071–para0115` |
| Decisive rows | `Y3E1:134` | Row E053: Kitō demands a force test, resists beyond one expected blow, loses, and accepts a handshake while reserving distrust and future challenge. | `COTE:Y3V01:spine20:para0116–para0177` |
| Decisive rows | `Y3E3:78` | Row E018: Ryūen's blackout ambush strikes a stationary C; Kitō reacts with covering fire and others follow, enabling retreat. | `COTE:Y3V03:spine15:para0346–para0422` |
| Counterexample | `RL3_1:97` | Passage: No new off-campus conduct is shown. Her absence and the consequences of her departure remain active within the original polity. Kitō now explains his … | none inline |
| Counterexample | `CC3_1:108` | Passage: Kitō Hayato / 鬼頭隼, C / Wanted the leader most likely to deliver Class A, resents private sovereign purposes, tests strength and retains distrust / … | none inline |
| Y3 state | `Y3E2:74` | Row E014: Lunch discussion includes Nishikawa’s suspicion, Yoshida’s beginning trust, Kitō’s motive question and Shiraishi’s insistence on private life. | `COTE:Y3V02:spine13:para0269–para0319` |
| Y3 state | `Y3_V03:168` | Passage: Kitō's cover receives unusually strong causal support because both the retreating side and Ryūen identify the time it bought. Sanada, Yoshida, Matoba … | none inline |
| Y3 state | `CC3_3:77` | Passage: Kitō / Independently covers retreat with a cost acknowledged by the opponent / Local initiative is causally substantial | none inline |

Also useful: `Y3E3:83` (decisive rows, E023).

Year-3 ledger rows naming this character: `CC3_1:108`, `CC3_3:77`.

Every Year-3 evidence row naming this character: `Y3E1` E052, E053; `Y3E2` E014; `Y3E3` E018, E023.

Evidence rows: none outside those listed above.

Passage-index rows:

- `Y2_V08:1415`, `COTE:Y2V08:spine15:para0640–0676`: Kitō fashion-design ambition / moral friction

Scene spans:

- from `Y2_V08:1344`, `COTE:Y2V08:spine15:para0640–0676` (6 rows): Kitō’s fashion ambition makes the personal cost of class rivalry legible.

**Counterexample to keep in view:** He says he backed Sakayanagi for Class A, not devotion, and keeps reservations about Ayanokōji after losing.

**Missing:** Voice is unprofiled. Family is absent. Year 1 conduct is almost purely role-bound.

## TSUKISHIRO — 月城 / Tsukishiro (no given name recorded in the repo)

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `INST:69` | Passage: Tsukishiro / Smooth administrative operation and physical coercion exploit infrastructure / Exact highest-purpose interpretation remains open after … | none inline |
| History | `V00:303` | Heading: 6.3 Tsukishiro as broker rather than simple subordinate | `COTE:V00:spine12:para0401–0424`<br>`COTE:V00:spine19:para0012–0068`<br>`COTE:V00:spine19:para0071–0138` |
| Turning point | `Y1_V11:936` | Heading: 21. Tsukishiro: procedural capture and the authorship of institutional reality | none inline |
| Turning point | `Y2_V04:951` | Heading: 16. Tsukishiro and Shiba — administrative power at the limit of private control | none inline |
| Turning point | `Y2_V04_5:817` | Heading: 16. Tsukishiro’s farewell — defeat, ambiguity, and the social remainder of an adversarial relation | `COTE:Y2V04.5:spine16:para0880–0910` |
| Voice | `Y1_S09:1173` | Heading: 19.3 Tsukishiro: polite administration and infrastructural violence | `Y1V10-E109 = Y1V10\|spine:18\|p:0945-0965`<br>`Y1V11-E016 = Y1V11\|spine:12\|p:0002-0019`<br>`Y1V11-E133 = Y1V11\|spine:20\|p:0041-0095` |
| Voice | `Y2_S09:1473` | Heading: 22.3 Tsukishiro — civility can aestheticize administrative violence | none inline |
| Relationships | `Y1_V11_5:1224` | Heading: 23. Tsukishiro and the White Room: exposition becomes an epistemic trap | none inline |
| Relationships | `V00:1080` | Heading: 21.7 Do not close Tsukishiro’s intent | none inline |
| Counterexample | `Y2_V08:486` | Heading: 9.3 V08 explicitly reopens Tsukishiro’s governing intent | `COTE:Y2V08:spine12:para0549–0596`<br>`COTE:Y2V08:spine12:para0576–0578` |
| Counterexample | `Y2_V03:788` | Heading: 17.2 Tsukishiro's restraint is strategic, not rights-based | none inline |
| Y3 state | `Y3E2:61` | Row E001: Nanase remembers Eiichirō alive with prolonged impaired consciousness and Tsukishiro securing care. | `COTE:Y3V02:spine11:para0002–para0017` |

Year-3 ledger rows naming this character: `AD3_1:90`, `AI3_1:94`, `AI3_2:69`.

Every Year-3 evidence row naming this character: `Y3E1` E057; `Y3E2` E001, E002; `Y3E4` E040.

Evidence rows:

- `Y1V10-E109` at `Y1_V10:1491`, `Y1V10|spine:18|p:0945-0965`: Tsukishiro introduces himself as the incoming acting chairman and enters the Ayanokōji–Sakayanagi space as an adult authority rather than a …
- `Y1V11-E018` at `Y1_V11:1384`, `Y1V11|spine:12|p:0034-0047`: Tsukishiro treats the first-year cohort as valuable experimental material for future institutional design.
- `V00-E018` at `V00:1327`, `COTE:V00:spine12:para0401–0424`: Tsukishiro is introduced through Naoe as an operator with unusual freedom and access.
- `Y2V01-E002` at `Y2_V01:1622`, `COTE:Y2V01:spine10:para0006;`: Tsukishiro provides detailed data on Ayanokōji and the 156 other second-years.
- `Y2V03-E007` at `Y2_V03:1142`, `COTE:Y2V03:spine13:para0258`: Tsukishiro defines serious misconduct as prohibited while preserving an ambiguous tolerance for lesser conflict.
- `Y2V04-E130` at `Y2_V04:1658`, `COTE:Y2V04:spine18:para0069–0108`: Tsukishiro had threatened Ichinose’s classmates if she warned Ayanokoji.

Passage-index rows:

- `Y2_V02:1757`, `COTE:Y2V02:spine16:para0123–0136`: Tsukishiro–Nanase closing reveal
- `Y2_V08:1404`, `COTE:Y2V08:spine12:para0549–0625`: Tsukishiro/Nanase governing-intent hypothesis

Scene spans:

- from `Y2_V08:1274`, `COTE:Y2V08:spine12:para0549–0625` (18 rows): Ayanokōji explicitly reopens Tsukishiro intent, Nanase function, Matsuo/Eiichirō, and admission provenance as hypotheses.

**Counterexample to keep in view:** The text itself offers, only as a hypothesis, that he never meant to expel Ayanokōji (Y2V08).

**Missing:** His intent toward Kiyotaka is only a hypothesis in the source (Y2V08). His White Room testimony is unreliable by the text's own warning. Ordinary life is absent.

## AYANOKOJI_ATSUOMI — 綾小路篤臣 / Ayanokōji Atsuomi

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Boundary state | `INST:71` | Passage: Ayanokōji Atsuomi / Political self-advancement and proprietary educational authorship organize fatherhood, sponsorship and future claims / Kiyotaka … | none inline |
| Boundary state | `V00:230` | Heading: 5. Atsuomi Ayanokōji — preference engineering as political and paternal philosophy | `COTE:V00:spine09:para0023–0047`<br>`COTE:V00:spine12:para0253–0268`<br>`COTE:V00:spine11:para0013–0028` |
| History | `V00:166` | Heading: 4.1 Atsuomi's monologue — the have-not turns ambition into identity | `COTE:V00:spine09:para0002–0022`<br>`COTE:V00:spine09:para0023–0051` |
| History | `V00:182` | Heading: 4.3 Atsuomi's operational capture — brand, money, people, and crime | `COTE:V00:spine12:para0383–0389`<br>`COTE:V00:spine14:para0051–0073`<br>`COTE:V00:spine18:para0032–0068` |
| History | `V00:291` | Heading: 6.2 Naoe as initiator, Atsuomi as captor | `COTE:V00:spine13:para0003–0017`<br>`COTE:V00:spine17:para0013–0048`<br>`COTE:V00:spine19:para0064–0087` |
| Images | `V00:986` | Heading: `ill-02` — Atsuomi foreground, Mika receding | none inline |
| Images | `V00:1010` | Heading: `ill-08` — Atsuomi, Kanzaki’s father, and young Kanzaki | none inline |
| Voice | `VOICE2:1434` | Heading: 24.3 Atsuomi Ayanokōji | none inline |
| Voice | `Y2_S09:1481` | Heading: 22.4 Atsuomi — function-first political language gives Volume 0 its scale | none inline |
| Relationships | `REL2:330` | Heading: 12. Ayanokōji – Atsuomi Ayanokōji | none inline |
| Relationships | `V00:621` | Heading: 12.1 Mika — biological parenthood as contract and proof | `COTE:V00:spine26:para0027–0063`<br>`COTE:V00:spine27:para0003–0047`<br>`COTE:V00:spine29:para0029–0043` |
| Counterexample | `V00:1018` | Heading: `ill-10` — Atsuomi and Kiyotaka in the car | none inline |
| Counterexample | `Y1_V07:445` | Heading: 5.3 Matsuo — evidence, threat, and epistemic caution | none inline |
| Late state | `Y2_V12_5:275` | Heading: 11.1 Atsuomi's postgraduation curriculum remains live | `COTE:Y2V12.5:spine18:para0174-para0185`<br>`COTE:Y2V12.5:spine18:para0194-para0205`<br>`COTE:Y2V12.5:spine18:para0211-para0238` |
| Late state | `Y2_V12_5:299` | Heading: 11.3 Kōenji's father and Atsuomi — freedom as a conditional reward | `COTE:Y2V12.5:spine18:para0460-para0554` |

Every Year-3 evidence row naming this character: `Y3E4` E039, E040.

Evidence rows:

- `V00-E001` at `V00:1310`, `COTE:V00:spine09:para0010–0022`: Atsuomi describes himself as poor, undereducated, physically ordinary, and distinguished chiefly by expanding ambition.
- `V00-E005` at `V00:1314`, `COTE:V00:spine09:para0037–0043`: Atsuomi identifies hereditary political privilege as the main obstacle facing a person without inherited power.
- `V00-E007` at `V00:1316`, `COTE:V00:spine12:para0043–0054`: Atsuomi understands himself as Naoe's expendable hidden blade rather than protected successor.
- `V00-E010` at `V00:1319`, `COTE:V00:spine12:para0253–0261`: Atsuomi defines a bad politician as one who ignores desire and a good politician as one who satisfies expressed desire.
- `V00-E017` at `V00:1326`, `COTE:V00:spine12:para0352–0362`: Atsuomi receives dossiers on candidate researchers and operators for the project.
- `V00-E021` at `V00:1330`, `COTE:V00:spine13:para0003–0017`: Atsuomi pursues funding and children through morally unrestricted approaches.

Passage-index rows:

- `Y2_V08:1419`, `COTE:Y2V08:spine16:para0390–0487`: Kanzaki/Atsuomi connection / Ishigami identification

Scene spans:

- from `Y2_V08:1360`, `COTE:Y2V08:spine16:para0390–0487` (10 rows): V08 identifies Ishigami, reveals Kanzaki/Atsuomi social linkage, and separates Atsuomi allegiance from White Room identity.
- from `Y2_V12_5:972`, `COTE:Y2V12.5:spine18:para0001–0587` (22 rows): Atsuomi postgraduation design, White Room coercion, Koonji epistemology, fathers, political leverage, and conditional freedom

**Counterexample to keep in view:** His critique of hereditary politics is partly right, which blocks pure sadism.

**Missing:** Ordinary private life is almost absent and may be a real character feature. Present-day intent toward Kiyotaka is only partly disclosed.

## HIMENO_YUKI — 姫野ユキ / Himeno Yuki

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Interior | `Y2_V04_5:419` | Heading: 7.2 Himeno reveals the cost of enforced harmony | none inline |
| Interior | `Y2_V07:725` | Heading: 10.2 Himeno names `同調圧力` | `COTE:Y2V07:spine12:para0260–0288` |
| Turning point | `Y2_V05:780` | Heading: 11.3 Himeno is the missing constitutional bridge | none inline |
| Turning point | `Y2_V07:739` | Heading: 10.3 Kanzaki becomes loyal opposition | none inline |
| Turning point | `Y2_V09:231` | Heading: 4.5 The Ichinose reform group — solidarity acquires a second brain | none inline |
| Ordinary life | `Y2_V09:957` | Heading: `ill-04` — Himeno (`embed0014_HD.jpg`, spine14 after para0644) | none inline |
| Relationships | `REL2:407` | Heading: 19. Ichinose Honami – Kanzaki Ryūji and the reform coalition | none inline |
| Counterexample | `Y2_V12_5:129` | Heading: 5. `それぞれの答え合わせ` — accountability after Maezono | `COTE:Y2V12.5:spine12:para0021-para0035`<br>`COTE:Y2V12.5:spine12:para0070-para0150` |
| Decisive rows | `Y2_V04_5:1294` | Row Y2V04_5-E031: Himeno privately finds the class’s constant group sociability burdensome and characterizes classmates as excessively good-natured. | `COTE:Y2V04.5:spine12:para0460–0525` |
| Decisive rows | `Y2_V04_5:1297` | Row Y2V04_5-E034: Ayanokōji pressures Himeno beyond her initial preference in order to make her voice private frustration. | `COTE:Y2V04.5:spine12:para0520–0590` |
| Decisive rows | `Y2_V07:1613` | Row Y2V07-E046: Himeno avoids both best-friend intimacy and open hostility in order to protect a stable low-exposure social position. | `COTE:Y2V07:spine12:para0276–0288` |
| Decisive rows | `Y2_V07:1616` | Row Y2V07-E049: Kanzaki and Himeno expose genuine traits to one another that class harmony had previously kept socially dormant. | `COTE:Y2V07:spine12:para0320–0355` |
| Y3 state | `CC3_1:101` | Passage: Himeno Yuki / 姫野ユキ, D / Inherited reform role persists; contributes a winning 69 against Sudō / Concrete task output, `E038` / Distinct from the … | none inline |

Year-3 ledger rows naming this character: `CC3_1:101`.

Every Year-3 evidence row naming this character: none.

Evidence rows:

- `Y2V04_5-E032` at `Y2_V04_5:1295`, `COTE:Y2V04.5:spine12:para0490–0535`: Himeno keeps step with class norms despite personal discomfort, showing conformity pressure inside a gentle culture.
- `Y2V04_5-E035` at `Y2_V04_5:1298`, `COTE:Y2V04.5:spine12:para0560–0605`: Himeno’s OAA profile is ordinary enough that her potential political significance is not visible in formal measurement alone.
- `Y2V04_5-E173` at `Y2_V04_5:1436`, `COTE:Y2V04.5:ill-10`: Himeno is illustrated alone on the night deck with withdrawn, fatigued posture, matching her alienation from compulsory sociability.
- `Y2V05-E074` at `Y2_V05:1677`, `COTE:Y2V05:spine14:para0120–0160`: Himeno tells Kanzaki that she understands his point but predicts his tactic will not create a YES consensus.
- `Y2V07-E044` at `Y2_V07:1611`, `COTE:Y2V07:spine12:para0260–0288`: Himeno explicitly names strong conformity pressure within Ichinose’s class.
- `Y2V07-E045` at `Y2_V07:1612`, `COTE:Y2V07:spine12:para0270–0275`: Himeno says that if she sees white but the majority says black, the socially permitted answer becomes black regardless of correctness.

Passage-index rows:

- `Y2_V07:1755`, `COTE:Y2V07:spine12:para0260–0288`: Himeno and `同調圧力`
- `Y2_V07:1756`, `COTE:Y2V07:spine12:para0290–0384`: Kanzaki-Himeno reform coalition

Scene spans:

- from `Y2_V09:1215`, `COTE:Y2V09:spine14:para0001–0520` (16 rows): Kanzaki, Himeno, Watanabe, Amikura, and Hamaguchi begin building an internal second brain for Ichinose’s class: dissent is reframed as loyal …

**Counterexample to keep in view:** She recognises the conformity pressure at the decisive moment and still cannot intervene (Y2V12.5).

**Missing:** Voice is unprofiled. Family is absent. Almost everything concerns one question (the cost of harmony), so other domains must be marked unknown. Do not confuse her with the White Room girl ユキ.

## TSUBAKI_SAKURAKO — 椿桜子 / Tsubaki Sakurako

| Covers | Where | Heading or content | Locators |
|---|---|---|---|
| Introduction | `Y2_V01:704` | Heading: 9.5 Tsubaki Sakurako and Utomiya Riku — suspicion generated by the reader's prior | none inline |
| Introduction | `Y2_V02:1057` | Heading: 12.5 Tsubaki and Utomiya | none inline |
| Turning point | `Y2_V03:703` | Heading: 15.1 Tsubaki reads concealed action without proving institutional origin | none inline |
| Turning point | `Y2_V04:754` | Heading: 12.1 Tsubaki is a serious political thinker, not merely a decoy | none inline |
| Turning point | `Y2_V07:962` | Heading: 15. Tsubaki, Utomiya, and the unnamed male actor — counter-authorship behind counter-authorship | `COTE:Y2V07:spine18:para0226–0255`<br>`COTE:Y2V07:spine18:para0261–0292` |
| Voice | `Y2_S09:1419` | Heading: 21.2 Tsubaki Sakurako — low-affect teasing can conceal intermediary status | none inline |
| History | `Y2_V11:515` | Heading: 14. Tsubaki Sakurako — the family question remains deliberately incomplete | none inline |
| Decisive rows | `Y2_V04:1608` | Row Y2V04-E080: Tsubaki describes herself as a poor fighter but superior strategist. | `COTE:Y2V04:spine17:para0149–0155` |
| Decisive rows | `Y2_V04:1610` | Row Y2V04-E082: Tsubaki explicitly treats violence as a threshold: if Hosen crosses it first, other first-years may follow once the norm changes. | `COTE:Y2V04:spine17:para0187–0208` |
| Decisive rows | `Y2_V04:1612` | Row Y2V04-E084: Tsubaki offers to bear mastermind responsibility and even expulsion if the coalition is punished. | `COTE:Y2V04:spine17:para0209–0221` |
| Decisive rows | `Y2_V04:1619` | Row Y2V04-E091: Tsubaki explains she had initially considered pairing with Ayanokoji, scoring zero deliberately, taking her own expulsion, and transferring bounty benefit to her class/Utomiya. | `COTE:Y2V04:spine17:para0378–0402` |
| Decisive rows | `Y2_V04:1621` | Row Y2V04-E093: Tsubaki stops Utomiya from taking an unnecessary combat role because she sees him as necessary to the class. | `COTE:Y2V04:spine17:para0397–0410` |
| Counterexample | `Y2_V04:1620` | Row Y2V04-E092: Tsubaki says she has come to like her class more than she expected despite earlier willingness to self-expel. | `COTE:Y2V04:spine17:para0378–0402` |
| Y3 state | `Y3E1:132` | Row E051: Tsubaki triggers memory of Yuki and a desire to see a non-family person; Ayanokōji then predicts that meeting would change little and declines to pursue it. | `COTE:Y3V01:spine20:para0009–para0069` |

Year-3 ledger rows naming this character: `AI3_1:95`.

Every Year-3 evidence row naming this character: `Y3E1` E051.

Evidence rows:

- `Y2V01-E067` at `Y2_V01:1687`, `COTE:Y2V01:ill-17`: Tsubaki and Utomiya receive a paired café illustration that visually establishes them as a coordinated first-year unit.
- `Y2V02-E066` at `Y2_V02:1680`, `COTE:Y2V02:spine14:para0505–0640`: Tsubaki and Utomiya pursue their own first-year political objective against Hōsen rather than fitting a single bounty-origin motive.
- `Y2V03-E057` at `Y2_V03:1192`, `COTE:Y2V03:spine19:para0010`: Tsubaki convenes first-year representatives for coordinated political action.
- `Y2V03-E058` at `Y2_V03:1193`, `COTE:Y2V03:spine19:para0114`: Tsubaki identifies Yagami as secretly targeting Ayanokōji and more dangerous than obvious actors.
- `Y2V04-E078` at `Y2_V04:1606`, `COTE:Y2V04:spine17:para0064–0119`: Tsubaki and Utomiya frame their public objective as rescuing at-risk first-year groups.
- `Y2V07-E138` at `Y2_V07:1705`, `COTE:Y2V07:spine18:para0226–0234`: Tsubaki admits satisfaction that Ayanokōji’s actions led to Yagami’s expulsion.

Passage-index rows:

- `Y2_V07:1774`, `COTE:Y2V07:spine18:para0226–0250`: Tsubaki-Satō pressure reconstruction / Kei-Satō friendship
- `Y2_V07:1775`, `COTE:Y2V07:spine18:para0251–0292`: unnamed actor behind Tsubaki/Utomiya

Scene spans:

- from `Y2_V11:1119`, `COTE:Y2V11:spine19:para0008–0113` (8 rows): Tsubaki hidden-sibling hypothetical, elder-sister disclosure, interrupted statement

**Counterexample to keep in view:** She came to like her class more than expected after planning her own expulsion.

**Missing:** Family motive (elder sister) is interrupted mid-disclosure and must stay open. No ledger section. Voice has no letter grade.

## Homes worth checking for any character

- `REL2` section 23 (line 467) lists secondary relationships, and sections 24-28 audit dependency, protection and refusal across pairs.
- `VOICE2` section 30 (line 1677) is a one-line voice change per character. It also warns what each change must not be mistaken for.
- `CORE` section 15 (line 1658) lists prohibited simplifications.
- The four Japanese passage indexes in `04 Year 3 Rolling Second Pass/04 Source Maps and Support/` hold quoted Year-3 lines for voice work.
