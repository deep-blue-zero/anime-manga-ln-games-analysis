---
title: "IDOL x IDOL STORY! — source inventory"
series: idol-x-idol-story
artifact_id: IXIS_SOURCE_INVENTORY
artifact_type: source_inventory
generation: IXIS-G1
version: "2.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Run IXIS-RUN-20261228-V01-V12: Japanese collected volumes V01-V12; each volume admitted at its own frontier; see the entrypoint for the committed high-water mark"
canonical_home: series/idol-x-idol-story/IXIS_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-12-10 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The manifests report that the local source SHA-256 values matched and that the Drive listing verified a unique filename, parent and size for each file; those are import claims, not a narrative inspection rerun here. The live listing shows the same twelve filenames under the main-series subfolder with byte sizes equal to the recorded ones, and no other narrative files or subfolders.

One lane is present: twelve Japanese EPUBs, ＩＤＯＬ×ＩＤＯＬ ＳＴＯＲＹ！ volumes 1–12 (package titles in full-width characters with a 巻 volume number), creator metadata 得能正太郎, publisher metadata 芳文社 (Houbunsha), language metadata `ja`. The manifest records no packaging warnings for any package. It reports 217 package images for volume 2 and 203 for each of the other eleven volumes.

The package metadata carries no publication dates. Reading order and image occurrences are bound for all twelve volumes (IXIS-SRC-E02). Page completeness, apparatus, colour pages and format are verified for V01 to V09, which are continuous-page manga without four-panel strips, and remain unverified for V10–V12. The title makes idol work the declared subject; nothing else about the story was checked.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| IXIS-JP-V01-W01 | Main | V01 | Japanese tankobon EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE (i0001–i0203) |
| IXIS-JP-V02-W01 | Main | V02 | Japanese tankobon EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE (i0001–i0217) |
| IXIS-JP-V03-W01 | Main | V03 | Japanese tankobon EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE (i0001–i0203) |
| IXIS-JP-V04-W01 | Main | V04 | Japanese tankobon EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE (i0001–i0203) |
| IXIS-JP-V05-W01 | Main | V05 | Japanese tankobon EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE (i0001–i0203) |
| IXIS-JP-V06-W01 | Main | V06 | Japanese tankobon EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE (i0001–i0203) |
| IXIS-JP-V07-W01 | Main | V07 | Japanese tankobon EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE (i0001–i0203) |
| IXIS-JP-V08-W01 | Main | V08 | Japanese tankobon EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE (i0001–i0203) |
| IXIS-JP-V09-W01 | Main | V09 | Japanese tankobon EPUB | IDENTITY_BOUND | ADMITTED / INSPECTED_FOR_DECLARED_SCOPE (i0001–i0203) |
| IXIS-JP-V10-W01 | Main | V10 | Japanese tankobon EPUB | IDENTITY_BOUND | ADMITTED / NONE |
| IXIS-JP-V11-W01 | Main | V11 | Japanese tankobon EPUB | IDENTITY_BOUND | NONE / NONE |
| IXIS-JP-V12-W01 | Main | V12 | Japanese tankobon EPUB | IDENTITY_BOUND | NONE / NONE |

Volume 12 is the latest supplied volume, not a claim that the series is complete. Whether later volumes exist or are forthcoming, and whether any spin-off or anthology exists, was not checked.

## Excluded and related material

Whether this work has an anime, game, stage, voice-drama or music adaptation was not checked. Any such adaptation, recording or tie-in is excluded; remembered staging, voice acting, song audio or lyrics from a recording cannot fill or "correct" manga evidence. English or other translations, magazine serialization, anthology or guest material and the creator's other works are also excluded. Each would need a new witness row and an explicit comparison scope.

The corpus holds other idol projects (for example Gakuen Idolmaster, IDOLY PRIDE and the Cinderella Girls roots). They are separate works with separate roots. Because their industry models, unit structures and performance conventions are familiar inside this corpus, they and general idol-genre templates are the most likely sources of contamination here, alongside web summaries and the creator's other works.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| IXIS-SRC-01 | Twelve packages bound; content reviewed volume by volume | No claim beyond the inspected volumes; no completeness claim |
| IXIS-SRC-02 | Digest, spine order, facing pages and image occurrences bound for all twelve; chapter maps made at each volume's inspection; V01 to V09 mapped | Chapter crosswalk recorded in each reading ([V01](readings/IXIS_V01_DEEP_READING.md#s1), [V02](readings/IXIS_V02_DEEP_READING.md#s1), [V03](readings/IXIS_V03_DEEP_READING.md#s1), [V04](readings/IXIS_V04_DEEP_READING.md#s1), [V05](readings/IXIS_V05_DEEP_READING.md#s1), [V06](readings/IXIS_V06_DEEP_READING.md#s1), [V07](readings/IXIS_V07_DEEP_READING.md#s1), [V08](readings/IXIS_V08_DEEP_READING.md#s1), [V09](readings/IXIS_V09_DEEP_READING.md#s1)) |
| IXIS-SRC-03 | V01 settled: continuous pages of one to ten panels, no strips, two verified spreads, colour pages listed in the form ledger. V02 settled: continuous pages of one to thirteen panels, no strips, no two-page spread recorded, colour on i0001, i0003–i0004, the jacket and the character sheets. V03 settled: continuous pages of one to seven panels, no strips, no two-page spread recorded, colour on i0001, i0003–i0006 and the jacket, one blue on the case cover. V04 settled: continuous pages of one to nine panels, no strips, one picture that runs across the gutter (i0152 P3–i0153), colour on i0001, i0003–i0006 and the jacket, one yellow on the case cover. V05 settled: continuous pages of one to eight panels, no strips (the four wide strips a page of the extra chapter i0195–i0197 are panels of one continuous scene), no two-page spread recorded, colour on i0001, i0003–i0006 and the jacket, one light green on the case cover. V06 settled: continuous pages of one to eight panels, no strips, one table across two facing pages (i0058–i0059) and one picture that runs across the gutter (i0188 P3–i0189), colour on i0001, i0003–i0006 and the jacket, one light yellow-green on the case cover. V07 settled: continuous pages of one to nine panels, no strips, one picture that runs across the gutter in the upper halves of two matched pages (i0048 P1–i0049 P1), colour on i0001, i0003–i0006 and the jacket, one turquoise-green on the case cover. V08 settled: continuous pages of one to eight panels, no strips, no two-page spread recorded, colour on i0001, i0003–i0006 and the jacket, one pale yellow on the case cover. V09 settled: continuous pages of one to nine panels, no strips (the four wide strips a page of the extra chapter i0029–i0031 are panels of one continuous scene), one double-page picture (i0074–i0075), colour on i0001, i0003–i0006 and the jacket, one salmon on the case cover. V10–V12 unverified | Verify panel/strip structure, full-page sequences, colour pages and spreads before any form claim |
| IXIS-SRC-04 | RESOLVED by class: V02 adds seventeen digital-only bonus images (i0196–i0212) and has two body pages and one filler fewer than V01, a net difference of fourteen. No edition variant is indicated. SETTLED natively at V02's inspection: i0196 is a logo page, and i0197–i0212 are sixteen character sheets exclusive to the digital edition, one for each contestant | The sheets are paratext and evidence for no story event. They disclose dispositions that later volumes may dramatise; the limits on credit are in the [entering freezes](checkpoints/IXIS_ENTERING_FREEZES.md) |
| IXIS-SRC-05 | V01 classified: covers, contents page, fillers, first-publication note, colophon, jacket and boards; no afterword, preview, bonus strip or guest page. V02 classified: cover (i0001), blank (i0002), colour title art (i0003), contents page (i0004), logo pages (i0036, i0070, i0196), author's afterword (i0192–i0195), digital-only character sheets (i0197–i0212), colophon (i0213), jacket (i0214–i0215), case cover (i0216–i0217); four posts of the programme's official account between episodes (i0092, i0116, i0144, i0166) are in-story text. V03 classified: cover (i0001), filler leaves (i0002, i0199), colour title art (i0003), colour charts of the four teams (i0004–i0005), contents page (i0006), colophon (i0198), jacket (i0200–i0201), case cover (i0202–i0203); eight official posts (i0032, i0054, i0076, i0098, i0120, i0142, i0168, i0196) are in-story text, and i0197 joins a belated post of V02 to the author's note and the publication list; no afterword, character sheet or preview. V04 classified: cover (i0001), filler leaves (i0002, i0199), colour title art (i0003), colour charts of the four teams (i0004–i0005), contents page (i0006), author's afterword with the publication list (i0195–i0197), colophon (i0198), jacket (i0200–i0201), case cover (i0202–i0203); ten official posts (i0030, i0052–i0054, i0076, i0098, i0120, i0144, i0170, i0194) are in-story text; no character sheet or preview. V05 classified: cover (i0001), filler leaves (i0002, i0199), colour title art (i0003), colour charts of the two groups (i0004–i0005), contents page (i0006), a page with the series logo (i0124), colophon (i0198), jacket (i0200–i0201), case cover (i0202–i0203); eight official posts (i0028, i0052, i0074, i0096, i0123, i0148, i0170, i0194) are in-story text, i0195–i0197 are a short extra chapter of the story, and the publication list stands at the foot of i0197; no afterword, character sheet or preview. V06 classified: cover (i0001), filler leaves (i0002, i0199), colour title art (i0003), colour charts of the two groups (i0004–i0005), contents page (i0006), a page with the series logo (i0030), colophon (i0198), jacket (i0200–i0201), case cover (i0202–i0203); nine official posts (i0028, i0029, i0056, i0078, i0100, i0122, i0146, i0174, i0197) are in-story text, and the publication list stands at the foot of i0197; no afterword, character sheet or preview. V07 classified: cover (i0001), filler leaves (i0002, i0199), colour title art (i0003), colour charts of the two groups (i0004–i0005), contents page (i0006), a page with the series logo (i0126), colophon (i0198), jacket (i0200–i0201), case cover (i0202–i0203); nine official posts (i0030, i0054, i0078, i0100, i0124, i0125, i0148, i0172, i0197) are in-story text, and the publication list stands at the foot of i0197; no afterword, character sheet or preview. V08 classified: cover (i0001), filler leaves (i0002, i0199), colour title art (i0003), colour charts of the five teams (i0004–i0005), contents page (i0006), colophon (i0198), jacket (i0200–i0201), case cover (i0202–i0203); eight official posts (i0028, i0052, i0076, i0100, i0124, i0146, i0170, i0197) are in-story text, and the publication list stands at the foot of i0197; no afterword, character sheet or preview. V09 classified: cover (i0001), filler leaves (i0002, i0199), colour title art (i0003), colour charts of the five teams (i0004–i0005), contents page (i0006), pages with the programme's mark (i0032, i0168), author's afterword with the publication list (i0194–i0197), colophon (i0198), jacket (i0200–i0201), case cover (i0202–i0203); nine official posts (i0028, i0056, i0078, i0098, i0120, i0142, i0166, i0167, i0193) are in-story text, and i0029–i0031 are a short extra chapter of the story; no character sheet or preview. V10–V12 unclassified | Separate covers, colour inserts, character or unit profiles, afterwords, bonus strips, guest pages and previews, with spoiler horizons |
| IXIS-SRC-06 | Adaptations, recordings, translations and other idol works excluded | New witness and comparison scope required; contamination check at every checkpoint |
| IXIS-SRC-07 | Principal and foundation reviewer each read lettering and furigana on the probe pages; for V01 to V09, two specialists and two reviewers each confirmed the route by their own transcriptions | Verify adequate STILL_IMAGE page, lettering and lyric inspection |
| IXIS-SRC-08 | Owner run IXIS-RUN-20261228-V01-V12 active | Scope V01–V12 only |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with strip/chapter labels, layout/colour verification, apparatus, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| IXIS-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-10 import record, Calibre import manifest, propagation manifest and live folder listings |
| IXIS-SRC-E02 | 2026-12-28 | V01–V12 LISTED → IDENTITY_BOUND | Principal bound each EPUB to a private SHA-256 and archive check; right-to-left progression; ordered spine equals image occurrences (203 per volume, 217 for V02; 2,450 total); all pages 1350×1920; facing-page properties read from the package. Package modified dates are not publication dates |
| IXIS-SRC-E03 | 2026-12-28 | STILL_IMAGE + Japanese TEXT route verified for principal and foundation reviewer | Probe pages V01 i0001–i0003 and i0010–i0011, read independently in separate contexts |
| IXIS-SRC-E04 | 2026-12-28 | V01 IDENTITY_BOUND → ADMITTED | Owner run IXIS-RUN-20261228-V01-V12; independent foundation review completed; lock OPEN |
| IXIS-SRC-E05 | 2026-12-28 | V01 ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 203 images read at native size by the principal in page order; diagnostic pages read independently by S1, S2, RV1 and RV2; [V01 checkpoint](checkpoints/IXIS_V01_CHECKPOINT.md) |
| IXIS-SRC-E06 | 2026-12-28 | IXIS-SRC-04 OPEN → RESOLVED (class level) | A separate context opened nine V02 apparatus images and returned classes and image numbers only; the principal has seen no V02 page |
| IXIS-SRC-E07 | 2026-12-28 | V02 IDENTITY_BOUND → ADMITTED | V01 accepted and first-volume gate passed; owner run IXIS-RUN-20261228-V01-V12 |
| IXIS-SRC-E08 | 2026-12-28 | V02 ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 217 images read at native size by the principal in page order, 56 of them twice; diagnostic pages read independently by S1, S2, RV1 and RV2; [V02 checkpoint](checkpoints/IXIS_V02_CHECKPOINT.md) |
| IXIS-SRC-E09 | 2026-12-28 | IXIS-SRC-04 RESOLVED (class level) → SETTLED (native inspection) | The additional images of V02 were opened after the last story page and after the forecasts for V03 had been written: one logo page and sixteen digital-only character sheets, held as paratext |
| IXIS-SRC-E10 | 2026-12-28 | V03 IDENTITY_BOUND → ADMITTED | V02 accepted; owner run IXIS-RUN-20261228-V01-V12; no V03 page opened |
| IXIS-SRC-E11 | 2026-12-28 | V03 ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 203 images read at native size by the principal in page order, nine of them twice; diagnostic pages read independently by S1, S2, RV1 and RV2; [V03 checkpoint](checkpoints/IXIS_V03_CHECKPOINT.md) |
| IXIS-SRC-E12 | 2026-12-28 | V04 IDENTITY_BOUND → ADMITTED | V03 accepted; owner run IXIS-RUN-20261228-V01-V12; no V04 page opened |
| IXIS-SRC-E13 | 2026-12-28 | V04 ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 203 images read at native size by the principal in page order, nine of them twice; diagnostic pages read independently by S1, S2, RV1 and RV2; [V04 checkpoint](checkpoints/IXIS_V04_CHECKPOINT.md) |
| IXIS-SRC-E14 | 2026-12-28 | V05 IDENTITY_BOUND → ADMITTED | V04 accepted; owner run IXIS-RUN-20261228-V01-V12; no V05 page opened |
| IXIS-SRC-E15 | 2026-12-28 | V05 ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 203 images read at native size by the principal in page order, nine of them twice; diagnostic pages read independently by S1, S2, RV1 and RV2; [V05 checkpoint](checkpoints/IXIS_V05_CHECKPOINT.md) |
| IXIS-SRC-E16 | 2026-12-28 | V06 IDENTITY_BOUND → ADMITTED | V05 accepted; owner run IXIS-RUN-20261228-V01-V12; no V06 page opened |
| IXIS-SRC-E17 | 2026-12-28 | V06 ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 203 images read at native size by the principal in page order, nine of them twice; diagnostic pages read independently by S1, S2, RV1 and RV2, and by RC for the repairs; [V06 checkpoint](checkpoints/IXIS_V06_CHECKPOINT.md) |
| IXIS-SRC-E18 | 2026-12-28 | V07 IDENTITY_BOUND → ADMITTED | V06 accepted; owner run IXIS-RUN-20261228-V01-V12; no V07 page opened |
| IXIS-SRC-E19 | 2026-12-28 | V07 ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 203 images read at native size by the principal in page order, nine of them twice; diagnostic pages read independently by S1, S2, RV1 and RV2, and by RC for the repairs; [V07 checkpoint](checkpoints/IXIS_V07_CHECKPOINT.md) |
| IXIS-SRC-E20 | 2026-12-28 | V08 IDENTITY_BOUND → ADMITTED | V07 accepted; owner run IXIS-RUN-20261228-V01-V12; no V08 page opened |
| IXIS-SRC-E21 | 2026-12-28 | V08 ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 203 images read at native size by the principal in page order, nine of them twice; diagnostic pages read independently by S1, S2, RV1 and RV2, and by RC for the repairs; [V08 checkpoint](checkpoints/IXIS_V08_CHECKPOINT.md) |
| IXIS-SRC-E22 | 2026-12-28 | V09 IDENTITY_BOUND → ADMITTED | V08 accepted; owner run IXIS-RUN-20261228-V01-V12; no V09 page opened |
| IXIS-SRC-E23 | 2026-12-29 | V09 ADMITTED → INSPECTED_FOR_DECLARED_SCOPE | All 203 images read at native size by the principal in page order, nine of them twice; diagnostic pages read independently by S1, S2, RV1 and RV2, and by RC for the repairs; [V09 checkpoint](checkpoints/IXIS_V09_CHECKPOINT.md) |
| IXIS-SRC-E24 | 2026-12-29 | V10 IDENTITY_BOUND → ADMITTED | V09 accepted; owner run IXIS-RUN-20261228-V01-V12; no V10 page opened |

Private digests, renders and paths remain in the evidence plane.
