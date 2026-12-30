---
title: "IDOL x IDOL STORY! — Source-completion audit, V01 to V12"
series: idol-x-idol-story
artifact_id: IXIS_SOURCE_COMPLETION_AUDIT
artifact_type: source_completion_audit
generation: IXIS-G1
version: "1.0"
status: canonical
authority_scope: "Audit, from the records and by script, of whether the supplied corpus V01 to V12 was read completely, in order and with its apparatus kept apart; no literary finding"
run_id: IXIS-RUN-20261228-V01-V12
source_boundary: "Japanese collected volumes V01 to V12 as supplied (IXIS-JP-V01-W01 to IXIS-JP-V12-W01), 2,450 images; later volumes, adaptations, translations and other works excluded"
canonical_home: series/idol-x-idol-story/audits/IXIS_SOURCE_COMPLETION_AUDIT.md
created: 2026-12-29
last_updated: 2026-12-29
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
recommended_reasoning_class: SUBSTANTIVE_ANALYSIS
---

# IDOL x IDOL STORY! — Source-completion audit, V01 to V12

**Result.** The supplied corpus is complete at first pass. All 2,450 images of the twelve volumes were opened at native size by the principal, each volume in page order and each after the record of the volume before it had been accepted. The page notes name every image. No page is recorded as missing, damaged or unopened, and no use of apparatus as a narrative fact was found. Eleven defects of record were found (§9). One concerns the correction rule and touches nine ledger rows; none reopens the first pass. §10 adds the page verification that followed and the state of the repairs.

V12 is the end of the supply, not of the work. This audit says nothing about whether the work is finished, how it goes on or how it is designed.

## Contents

1. [Object, method and separation](#s1)
2. [The images against the bound map](#s2)
3. [The page notes](#s3)
4. [Order of the volumes, acceptances and freezes](#s4)
5. [What happened to accepted records](#s5)
6. [Participation and independent coverage](#s6)
7. [The image limit and its erratum](#s7)
8. [Apparatus](#s8)
9. [Findings and repair owners](#s9)
10. [Page verification before the synthesis](#s10)
11. [What could not be tested](#s11)

<a id="s1"></a>

## 1. Object, method and separation

The audit was made by a context that had taken no part in reading, drafting, reviewing or recording any volume. It is no rereading. It compares five kinds of record with one another:

- the supplied packages, the page images taken from them and the private record that binds both;
- the principal's private page notes;
- the tracked readings, checkpoints, ledgers, entering freezes and [source inventory](../IXIS_SOURCE_INVENTORY.md);
- the commit history of the branch;
- the log of tool calls that the working environment kept for the contexts of this run. Only the names of pages and files, the times and the marks of compaction were taken from it.

The tracked files were tested as they stood when V12 was accepted (2026-12-29, 09:49 UTC). Corrections that the integration of the closeout made after that time are not covered.

Eight pages were opened at native size to test doubtful classes or dates: V01 i0176, V03 i0197, V09 i0168, V10 i0197, V11 i0197 and i0198, V12 i0197 and i0198. In all eight the page agrees with the principal's note and with the class in the inventory. Every other statement about a page rests on script or on a record. The auditing context was compacted once, after the tests had been run and before this text was written. The tests on which the figures of §2, §5 and §6 rest were run again or read again afterwards.

<a id="s2"></a>

## 2. The images against the bound map

| Test | Result |
|---|---|
| Number of page images | PASS. 217 in V02, 203 in each other volume, 2,450 in all; numbered from i0001 without a gap. The figures equal those of the inventory (IXIS-SRC-E02) |
| Identity of the page images | PASS. All 2,450 files agree with the digests in the private binding record |
| Identity of the packages | PASS. All twelve supplied packages agree with the binding record, pass the archive test and contain no image that is not bound |
| Order | PASS. Image number and position in the spine agree throughout; the binding record gives right-to-left progression and one page side for every page after the cover |
| Size | PASS. 1350×1920 for every page |
| Pages without content | Only filler leaves, white or black divider leaves and near-empty paratext. No blank page falls inside an episode |
| Repeated pages | The filler leaves are the same file in all volumes; a white leaf with the series logo recurs (V01 i0106, V06 i0030). No story page occurs twice |

The package text layer is empty. All text in the project comes from the pages as images.

<a id="s3"></a>

## 3. The page notes

The principal's reading is a relay of contexts, each with its own note file: fifteen for each volume, sixteen for V02, and four second readings in V02 (segments 06, 07, 08 and 10), 185 files in all.

**Naming.** A script searched the notes for every image number. All 2,450 are named: PASS. A few pages share an entry with their neighbour, mostly the two halves of a chart or a double page. The median length of an entry lies between about 840 characters (V01) and 1,700 (V03). The shortest entries belong to filler leaves, logo leaves, colophons and case covers.

**Sample.** Thirty-six pages, three from each volume, were drawn at random and their notes read:

V01 i0065, i0177, i0182; V02 i0055, i0099, i0177; V03 i0056, i0129, i0182; V04 i0039, i0152, i0170; V05 i0015, i0142, i0189; V06 i0053, i0133, i0154; V07 i0021, i0027, i0180; V08 i0102, i0126, i0164; V09 i0054, i0104, i0180; V10 i0080, i0116, i0145; V11 i0030, i0153, i0172; V12 i0027, i0097, i0163.

All thirty-six are page notes in the full sense. They go through the page panel by panel, name the persons and, where it is not plain, the ground for naming them, give balloons in exact Japanese with a translation, describe faces, acts and setting, and grade what is doubtful. None is a summary of an episode distributed over page numbers: PASS. The sample shows that the notes face the page. It cannot show that they are right; the independent readers test that (§6, §10).

**The call log.** The principal's reading contexts opened every image of every volume at native size, 203 of 203 and 217 of 217, and the first opening of each page follows the page order within every volume. In each segment notes were written between the first page call and the last, and not only at the end. The pages that the checkpoints name as opened again by the last context of a volume are exactly those in the log.

**Gaps in inspection.** None is open. The one gap that arose was closed at the time: four contexts of V02 were compacted while they were writing, and fresh contexts read their fifty-six pages (i0072–i0113, i0128–i0141) a second time in full ([V02 checkpoint](../checkpoints/IXIS_V02_CHECKPOINT.md), §1.1). No other reading context was compacted.

<a id="s4"></a>

## 4. Order of the volumes, acceptances and freezes

Times are UTC. "Entering freeze" is the time at which the forecasts and open questions for the volume were committed.

| Volume | Entering freeze committed | First page of the volume opened | Volume accepted |
|---|---|---|---|
| V01 | 28 Dec 03:19 | 28 Dec 04:06 | 28 Dec 05:34:07 |
| V02 | 28 Dec 05:34:07 | 28 Dec 05:34:58 (principal); 05:07 (class check, see below) | 28 Dec 07:56 |
| V03 | 28 Dec 07:56 | 28 Dec 07:58 | 28 Dec 10:35 |
| V04 | 28 Dec 10:35 | 28 Dec 10:38 | 28 Dec 12:50 |
| V05 | 28 Dec 12:50 | 28 Dec 12:53 | 28 Dec 14:55 |
| V06 | 28 Dec 14:55 | 28 Dec 14:57 | 28 Dec 17:20 |
| V07 | 28 Dec 17:20 | 28 Dec 17:22 | 28 Dec 19:57 |
| V08 | 28 Dec 19:57 | 28 Dec 20:00 | 28 Dec 22:37 |
| V09 | 28 Dec 22:37 | 28 Dec 22:40 | 29 Dec 01:19 |
| V10 | 29 Dec 01:19 | 29 Dec 01:22 | 29 Dec 04:03 |
| V11 | 29 Dec 04:03 | 29 Dec 04:06 | 29 Dec 07:01 |
| V12 | 29 Dec 07:01 | 29 Dec 07:04 | 29 Dec 09:49 |

- **Order: PASS.** No context of the run, the principal's or an independent one, opened a page of a volume before the volume before it had been accepted. The one exception is recorded: shortly before V01 was accepted, a separate context looked at images of V02 to settle why that volume has fourteen images more than the others (IXIS-SRC-E06). It returned classes and image numbers only. What it saw is described more exactly in §7.
- **Freezes: PASS.** Each [entering freeze](../checkpoints/IXIS_ENTERING_FREEZES.md) was committed before a page of its volume was opened, and no freeze has been changed since. No freeze follows V12, since no further volume is supplied.
- **Segments within a volume.** Each reading context began after its predecessor had written its last notes, except in V02, where contexts 07, 08 and 09 each began two to four minutes too early. The V02 checkpoint records only that 08 closed before 07. The second readings of 07 and 08 repair the effect for those two. Context 09 (i0114–i0127) was not compacted and was not read again; it began two minutes before context 08 had written its last notes (finding 10).

<a id="s5"></a>

## 5. What happened to accepted records

**Checkpoints.** None of the twelve has been changed since its volume was accepted.

**Readings.** V01, V02, V03, V05, V06, V10 and V12 are unchanged since acceptance. V04, V07, V08, V09 and V11 were corrected in single passages when later contexts had read pages again; the checkpoints of V10, V11 and V12 name the places. The corrected readings themselves carry no sign of it: all stand at version 1.0 without a note of correction (finding 9).

**Ledgers.** Every identified row of the three ledgers and of the event table of the inventory was followed through all thirteen states from the opening of the lock to V12. Tables that are meant to be rewritten at each volume, such as the index of claims, the index of patterns and the table of present states in the inventory, were set apart.

- No row was ever deleted: PASS.
- Twenty-one rows were changed in place after they had been accepted, one of them twice. For twelve of them a revision row names the change: IXIS-C0095, IXIS-C0104, IXIS-CR-0178, IXIS-CR-0209, IXIS-SE-0121, IXIS-SE-0149, IXIS-SE-0163, IXIS-KE-0155, IXIS-PP-0023, IXIS-W-0086, IXIS-W-0089 and IXIS-W-0110 (IXIS-CR-0268 to IXIS-CR-0270, IXIS-CR-0302, IXIS-CR-0310, IXIS-CR-0311, IXIS-CR-0337).
- For nine rows no revision row names the change, although the ledgers prescribe that a correction be recorded with its old and new wording. The checkpoints mention some of these changes, but by number only.

| Row | Changed at | Accepted wording | Present wording |
|---|---|---|---|
| IXIS-KE-0124 | V10 | "is not shown (INFERENCE, MODERATE)" | "is INFERENCE, MODERATE, and no page shows it" |
| IXIS-RE-0186 | V10 | "Asked by whom she wants to be joined" | "Wondering in thought with whom she will be teamed" |
| IXIS-RE-0205 | V10 | "a team-mate since the draw" | "a team-mate since Aria's allotment" |
| IXIS-L-0088 | V10 | "only Aria and the reader" | "only Anon, Aria and the reader" |
| IXIS-FP-0023, table for V09 | V10 | "since she cannot mean it" | "since it galls her and she cannot mean it" |
| IXIS-SE-0199 | V12 | "Sent out"; "choose their leader laughing" | "Told to leave"; "choose their leader smiling" |
| IXIS-SE-0200 | V12 | "a group that she says she trusts" | "a group that she trusts, by the temple woman's report (i0134 P5)" |
| IXIS-RE-0282 | V12 | "Ritsu's condition of silence" | "Ritsu's condition that nothing seen or heard there be told outside (口外禁止, i0129 P6)" (口外禁止, "not to be told outside") |
| IXIS-XS-0096 | V12 | "We were playing with mud"; "a sweet voice" | "I was playing in the mud"; "a smiling face" |

Most of these are repairs of wording. Three change what is said to have happened or who knows it: IXIS-RE-0186 turns a question put to a person into her own thought, IXIS-L-0088 adds Anon to those who know, and IXIS-SE-0200 takes a statement away from Aria and gives it to another speaker. IXIS-SE-0200 still carries the label "SELF_REPORT, HIGH" for the whole, which fits Aria's own disclosures and no longer fits this part of it.

<a id="s6"></a>

## 6. Participation and independent coverage

**Agreement of the records.** For every volume the pages listed in the checkpoint for each participant were compared with the call log: the principal's reading, drafting, adjudicating and closing contexts, the specialists S1 and S2, the reviewers RV1 and RV2, and from V06 on the recheck RC. The lists agree, apart from enlargements and composite sheets that the checkpoints describe as such and the case in finding 6.

**Source first.** In all volumes both critical reviewers had written down their own observations before they first opened the draft: PASS. In V09 each review was carried by two contexts in succession, as its checkpoint says, and the first of the two never opened the draft.

**Separation.** No specialist, reviewer or additional reader named the principal's page notes in a call that opened them. Where the names occur, they occur in statements that the notes were not opened. The V02 checkpoint records one breach in the other direction: a reading context of the principal saw single lines of a specialist's file and of the class check through a search that was too broad. The log agrees with that account.

**Coverage.** "Story pages" are the images that remain when covers, contents, charts, sheets, afterwords, lists, colophons, divider leaves and fillers are taken off. Posts of the programme's official account count as story pages, because they are text within the fiction. A mixed page counts as a story page.

| Volume | Images | Story pages | Seen by at least one independent reader at native size | Seen by one only at half size |
|---|---:|---:|---:|---:|
| V01 | 203 | 190 | 48 | 0 |
| V02 | 217 | 185 | 49 | 0 |
| V03 | 203 | 191 | 45 | 0 |
| V04 | 203 | 188 | 51 | 0 |
| V05 | 203 | 190 | 45 | 0 |
| V06 | 203 | 190 | 52 | 1 |
| V07 | 203 | 190 | 78 | 0 |
| V08 | 203 | 191 | 57 | 13 |
| V09 | 203 | 185 | 72 | 26 |
| V10 | 203 | 191 | 55 | 0 |
| V11 | 203 | 189 | 68 | 0 |
| V12 | 203 | 190 | 55 | 0 |
| All | 2,450 | 2,270 | 675 | 40 |

A recount from the log confirms the 675 of 2,270 story pages of the project's own account. Two limits follow. At the time of this audit 1,555 of the 2,270 story pages, more than two thirds, rest on one reader, the principal; what the verification round adds is stated in §10. In V01 to V05 no second reader checked the wording that the adjudication had repaired, because the recheck was introduced only with V06, where it found errors in repaired wording as it has in each volume since.

**Compactions.** The checkpoints and the log agree for all contexts except these: in V01 the context that drafted the reading and the context that adjudicated and closed it were each compacted twice, and neither the checkpoint nor the reading of V01 says so. In V03 the context that wrote the person and form ledgers was compacted twice; its checkpoint says that this context's history was not recorded. In neither volume was a page-reading context affected (finding 4).

<a id="s7"></a>

## 7. The image limit and its erratum

The [V10 checkpoint](../checkpoints/IXIS_V10_CHECKPOINT.md) (§1.2) corrects the records of V08 and V09: five contexts had counted composite sheets as single images and had seen between about twenty and about seventy pages where fifteen were allowed. The log bears out that account and its figures. From V10 on every context kept to the rule as restated there, at most fifteen pages and ten megabytes; the largest load of native pages was 8.5 megabytes.

**One earlier case is missing from the erratum.** The class check of V02 (IXIS-SRC-E06) speaks of nine images. It opened five pages at native size (i0195, i0196, i0197, i0212, i0214), two montages with parts of fourteen character sheets (i0198–i0211), and two overview sheets, one of which shows i0141–i0210 as thumbnails and therefore story pages also. In pages the count is above the limit. The reading is not affected: the principal received only classes and numbers, and later opened all these pages at native size.

**One wording is too strong.** The V11 checkpoint lists five pages of the adjudication as opened "native" (V11 i0165, i0193; V07 i0137, i0177; V09 i0163). They were opened as enlargements or parts at native scale, not as whole pages.

<a id="s8"></a>

## 8. Apparatus

**Classes.** The apparatus of all volumes was checked against IXIS-SRC-05, by the notes, by measuring colour and emptiness, and by the eight opened pages. Common to V03 to V12 are cover (i0001), filler leaves (i0002, i0199), colour title art (i0003), charts of teams or groups (i0004–i0005), contents page (i0006), colophon (i0198), jacket (i0200–i0201) and case cover (i0202–i0203). The rest differs:

| Volume | Divider leaves | Afterword or author's note | Character sheets | First-publication list | Official posts (within the fiction) |
|---|---|---|---|---|---|
| V01 | i0007 (black), i0106, i0142 | None | None | i0176 | None |
| V02 | i0036, i0070, i0196 | i0192–i0195 | i0197–i0212 | i0195 | 4 |
| V03 | None | Note on i0197 | None | i0197 | 8, and a belated one on i0197 |
| V04 | None | i0195–i0197 | None | i0197 | 10 |
| V05 | i0124 | None | None | i0197, foot | 8 |
| V06 | i0030 | None | None | i0197, foot | 9 |
| V07 | i0126 | None | None | i0197, foot | 9 |
| V08 | None | None | None | i0197, foot | 8 |
| V09 | i0032, i0168 | i0194–i0197 | None | i0197 | 9 |
| V10 | None | None | None | i0197, foot | 8 |
| V11 | i0102 | i0197 | None | i0197 | 9 |
| V12 | i0082 | None | None | None recorded | 9 |

V01 and V02 differ at the front and the back. In V01 the pages i0003–i0005 are colour pages of the story, i0006 is the contents page, and i0198 is the colophon. In V02 the contents page is i0004 and the colophon i0213, with jacket and case cover at i0214–i0217.

**One classification is wrong.** IXIS-SRC-05 and the [V09 reading](../readings/IXIS_V09_DEEP_READING.md) (§1) call both V09 i0032 and V09 i0168 pages with the programme's mark. Compared picture against picture, i0032 is the white leaf with the series logo, the same as V01 i0106, and only i0168 is the leaf with the programme's mark, the same as V01 i0142. The form ledger (IXIS-FH-010) has it right.

**Use of the apparatus.** Every citation of a cover, chart, sheet, afterword or colophon in the readings and ledgers was located by script (242 places by line, 339 by sentence) and tested for a word that names the class. The places without one, 24 and 74, were all read. They are pages of another volume with the same number, or they stand inside a paragraph that is headed as apparatus, or they are story pages in colour. No case was found in which apparatus serves as a narrative fact without a label: PASS.

**Colophon dates, as printed.**

| Volume | Date of the electronic edition | Volume | Date of the electronic edition |
|---|---|---|---|
| V01 | 15 May 2023 | V07 | 15 May 2025 |
| V02 | 15 July 2023 | V08 | 15 September 2025 |
| V03 | 15 December 2023 | V09 | 15 January 2026 |
| V04 | 15 May 2024 | V10 | 15 May 2026 |
| V05 | 15 September 2024 | V11 | 15 September 2026 |
| V06 | 15 January 2025 | V12 | 15 January 2027 |

V11 and V12 were read from the page for this audit, 「電子版発行日：2026 年 9 月 15 日」 ("Date of issue of the electronic edition: 15 September 2026") and 「電子版発行日：2027 年 1 月 15 日」 ("Date of issue of the electronic edition: 15 January 2027"); the others follow the readings and the page notes. The date of V12 lies after the day of the reading and of this audit, 29 December 2026 by the clock of the machine. It is recorded as printed. The package itself was already present when the import of 10 December 2026 was recorded (IXIS-SRC-E01). V12 is no exception in the series: in all twelve packages the date of last modification lies before the printed date, by eighteen to forty-five days, and in V12 by forty-five. The records do not say why, and nothing in the readings depends on it.

<a id="s9"></a>

## 9. Findings and repair owners

None of the findings changes a result about the story. "Integration" means the principal's integrator who closes the verification round.

| No. | Finding | Weight | Repair | Owner |
|---|---|---|---|---|
| 1 | Nine accepted ledger rows were reworded without a revision row (§5) | Moderate: rule of correction | Append one or more revision rows that name the nine rows with old and new wording and the deciding page | Integration |
| 2 | IXIS-SE-0200 grades the temple woman's report of Aria's trust as Aria's own statement (V11 i0134 P5) | Moderate: attribution | Separate the label: SELF_REPORT for Aria's disclosures; OBSERVATION only for the fact that the woman says so, the trust itself being her account ([method](../IXIS_ANALYTICAL_METHOD.md), evidence labels) | Integration |
| 3 | V09 i0032 is misclassified in IXIS-SRC-05 and in the V09 reading, §1 (§8) | Low | "White leaf with the series logo (i0032); white leaf with the programme's mark (i0168)" | Integration |
| 4 | Compactions of the drafting and the adjudicating context of V01 (twice each) and of the ledger context of V03 (twice) are not in the checkpoints (§6) | Low: process record | This audit is the record; an event row in the inventory may point here. The accepted checkpoints stay as they are | Integration |
| 5 | The class check of V02 counted files and not pages, and its overview showed story pages (§7) | Low: process record | As for finding 4 | Integration |
| 6 | The V11 checkpoint calls five enlargements or parts of pages "native" pages (§7) | Low: process record | As for finding 4 | Integration |
| 7 | IXIS-SRC-05 gives no image numbers for V01, and IXIS-SRC-03 omits V02 i0196 and i0216–i0217 among the pages in colour | Low | Add the numbers from §8 | Integration |
| 8 | The inventory records no colophon dates, and the date of V11 stands in no tracked file but this one | Low | Point the inventory to §8 | Integration |
| 9 | The corrected readings V04, V07, V08, V09 and V11 carry neither a raised version nor a note of correction; V08 also keeps the date of its first acceptance as its last change | Low | Decide one form for all readings in the closeout, since the verification round changes further ones | Integration, and the final closeout |
| 10 | In V02 context 09 began before its predecessor had finished, which the checkpoint does not say; i0114–i0127 were read once, with an incomplete record of the pages before | Low | No repair of the record. The span is a natural choice if single-reader pages are sampled again | Verification |
| 11 | The rows of the pattern tables in the form ledger give image numbers without the volume, which only the heading of the table supplies | Observation | When a pattern row is quoted in a synthesis, add the volume | Authors of the specialist studies |

<a id="s10"></a>

## 10. Page verification before the synthesis

This section was written by the principal's integrator after the audit proper. It gives the result of the round and the state of the repairs from §9.

**Design.** Eighteen independent readers opened fourteen pages each at native size: two units a volume for V01 to V06, one for V07 to V12. All 252 were story pages that no independent reader had yet seen at that size. They were chosen for the claims that hung on them, first the seven of whose supporting pages none had been seen by a second reader. Each reader wrote down what the pages show before opening any record, and only then tested the reading, the ledger rows and the claims. Three integrators of the principal (V01 to V04, V05 to V08, V09 to V12) adjudicated the results and opened doubtful pages themselves. The contexts of the integrators were compacted once, once and twice; what was in hand was read again each time. Seventeen readers report no compaction, and one (V05, first unit) says nothing about it. The integrators' own corrections have had no further reader.

| Volume | Pages | Claims found sound / in need of a limit | Revision rows | Story pages seen by an independent reader, before / after |
|---|---:|---:|---|---:|
| V01 | 28 | 20 / 10 | IXIS-CR-0340 to 0348 | 48 / 76 |
| V02 | 28 | 18 / 9 | IXIS-CR-0349 to 0357 | 49 / 77 |
| V03 | 28 | 11 / 9 | IXIS-CR-0358 to 0367 | 45 / 73 |
| V04 | 28 | 12 / 5 | IXIS-CR-0368 to 0374 | 51 / 79 |
| V05 | 28 | 11 / 7 | IXIS-CR-0375 to 0383 | 45 / 73 |
| V06 | 28 | 13 / 2 | IXIS-CR-0384 to 0387 | 52 / 80 |
| V07 | 14 | 7 / 3 | IXIS-CR-0388 to 0392 | 78 / 92 |
| V08 | 14 | 13 / 4 | IXIS-CR-0393 to 0397 | 57 / 71 |
| V09 | 14 | 10 / 4 | IXIS-CR-0398 to 0402 | 72 / 86 |
| V10 | 14 | 4 / 3 | IXIS-CR-0403 to 0406 | 55 / 69 |
| V11 | 14 | 6 / 2 | IXIS-CR-0407, 0408 | 68 / 82 |
| V12 | 14 | 12 / 5 | IXIS-CR-0409 to 0413 | 55 / 69 |
| All | 252 | 137 / 63 | 74 | 675 / 927 |

**Verdicts.** Of 200 verdicts on claims, some of them on one claim in two units, 137 were SOUND, 63 asked for a limit and none was CONTRADICTED. The claims held better than the sentences around them. The readers proposed about 290 numbered corrections. None was rejected, some were adopted in a changed form, and a few trifles of wording were left. Besides the 74 revision rows, 71 entries in the person ledger and 60 in the form ledger keep the old wording of rows that were corrected in place; nine of them record the changes of finding 1.

**What changed most.**

- *Causes and motives stated too simply.* Hitoe wants the centre changed in V03 because she finds Anon selfish, and gives a ground of craft (IXIS-CR-0363). Karin's voice has two hindrances, the thought that her mother watches and the wish to be acknowledged (IXIS-CR-0394, IXIS-CR-0395). Ritsu trusts Ibuki on a third ground, by report (IXIS-CR-0391). Aria wins her father by a vow, and he names her resolve and not the money (IXIS-CR-0405).
- *Faults misnamed.* What Urara accepts as her own in V10 is her wavering at other people's words, which she had known, and not envy (IXIS-CR-0403).
- *Knowledge given to the wrong person or too early.* Karasu never tells Tsubasa outright who Aria's father is; he hints at it and takes the hint back (IXIS-CR-0411, IXIS-CR-0412). That Michiru likes singing Aria had said before her (IXIS-CR-0407).
- *Order of reasons.* Koyuki puts trust first for its own sake and only then for a place among the five (IXIS-CR-0409).
- *Page turns.* An even image is the right page and the next odd image faces it, so that a page turn follows an odd image only. Sixteen form rows of V02 to V12 had put a turn inside an opening; in V01 every such place is right.

**Limits.** Of the 2,270 story pages 1,313 still rest on one reader, and thirty more a second reader has seen at half size only (V08 twelve, V09 eighteen). By the count of the [V12 checkpoint](../checkpoints/IXIS_V12_CHECKPOINT.md#closeout-list) (§11.3) no claim is left without a supporting page that a second reader has seen; one has one of four (IXIS-C0024), seventeen less than half, seventy-seven half and more, fifty-two all. A page seen is not a claim proved. The sample was drawn for weight and not at random, so that its rate of error cannot be carried over to the unread rest. It does show that descriptions of faces, tails, order of panels and grounds in one reader's record need the page before a study leans on them. Open are the figure with cat's ears at V01 i0149 P2, the speaker of V06 i0127 P1, against whom Karin's "I won't lose!" is meant (V05 i0100), and a tail at V09 i0191 P4.

**Repairs of §9.** Findings 1, 2, 3, 7 and 8 are repaired in the ledgers, the V09 reading and the inventory. Findings 4, 5 and 6 are recorded by IXIS-SRC-E30. For finding 9 all twelve readings now stand at version 1.1 and name the page check in their record of ledger updates. Findings 10 and 11 stay as notes for later authors. The accepted checkpoints are unchanged; where a page check limits one of them, the revision row says so (IXIS-CR-0411).

<a id="s11"></a>

## 11. What could not be tested

- **Attention.** A call shows that a page was put before a reader, and a note shows that something was written about it. Neither shows how carefully the page was looked at.
- **Truth of the notes.** Apart from the eight opened pages the audit did not compare notes with pages. The sample in §3 tests the kind of note, not its correctness.
- **Work before the log.** The earlier, failed attempt at V01 i0001–i0067 and the opening of the probe pages (V01 i0001–i0003, i0010–i0011) lie before the calls that were available. For them the audit has only the statements in the V01 checkpoint and the inventory.
- **Searches with patterns.** The test of separation in §6 finds file names in calls. A search over a whole directory that returned lines of a closed file would escape it. The breach in V02 was found by the context itself and not by such a test.
- **Models and settings.** The checkpoints name the model of the run. Neither the model nor the settings of the single contexts could be confirmed.
- **What a reader saw on a composite.** For sheets of reduced pages the number of pages is known, but not which of them could be read at that size.
- **The packages as editions.** Agreement with the binding record proves that the files are those that were bound, not that they reproduce the printed volumes without loss. No printed copy and no second digital edition was available for comparison.
- **Completeness of the work.** Whether volumes after V12 exist or are planned lies outside the supply, and no source was consulted about it.
