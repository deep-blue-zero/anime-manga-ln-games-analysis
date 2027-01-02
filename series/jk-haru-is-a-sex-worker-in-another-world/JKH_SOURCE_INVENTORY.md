---
title: "JK Haru Is a Sex Worker in Another World — source inventory"
series: jk-haru-is-a-sex-worker-in-another-world
artifact_id: JKH_SOURCE_INVENTORY
artifact_type: source_inventory
generation: JKH-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese complete-edition novel volumes (unmarked, summer, autumn) metadata verified; no narrative admission or inspection"
canonical_home: series/jk-haru-is-a-sex-worker-in-another-world/JKH_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2027-01-02 bootstrap read, in the series' primary-source folder, the 2026-12-09 Calibre import record, the Calibre import manifest and the Drive propagation manifest, and the live listings of the folder and its one subfolder (main series). No audit manifest or audit report is present. No EPUB was opened. The import manifest reports, for each package, Japanese language metadata, a passed ZIP CRC test and no packaging warnings, with digests taken from the source bytes; unlike some other imports, it records no spine image counts. The propagation manifest states that source and local SHA-256 values matched and that Drive filenames and byte sizes were verified in the expected folders. Those are import claims, not a narrative inspection rerun here. The live listings show the same three EPUB filenames in the main-series subfolder and the three records in the folder root, with byte sizes matching the manifests.

## Novel lane

Three Japanese EPUBs, language metadata `ja`, every package with a UUID identifier, no ISBN and no publication date, creator metadata 平鳥コウ with no role stated, and publisher metadata 新潮社:

- **Unmarked volume (main strand).** Package title 〈完全版〉ＪＫハルは異世界で娼婦になった（新潮文庫nex）.
- **Summer volume.** Package title 〈完全版〉ＪＫハルは異世界で娼婦になった　summer（新潮文庫nex）.
- **Autumn volume.** Package title 〈完全版〉ＪＫハルは異世界で娼婦になった　autumn（新潮文庫nex）.

In the package metadata the season word follows a full-width space; the import record's own title field for the same packages uses a half-width space. ＪＫ is full-width and the season words are lower-case half-width Latin. No package carries a volume numeral, a subtitle, an illustrator, an imprint field or a date. The label 新潮文庫nex appears only inside the title strings; it is recorded as the label the titles name, not as separately verified imprint metadata. The Drive filenames add "Complete Edition" and capitalized season words; those are import labels, not source titles.

The 〈完全版〉 (complete edition) label implies at least one earlier or shorter form of the text. Which form, when, and how the texts differ were not checked. Whether the supplied files reproduce a print edition (pagination, chapter breaks, illustrations, apparatus or revisions), whether any prose is rendered as images, and what apparatus each package holds are **not** verified.

The titles are paratext and are recorded as metadata only: ＪＫ (a common abbreviation for a female high-school student), ハル (a name), 異世界 (another world) and 娼婦 (prostitute; sex worker in the English routing title). No plot, person, age or event expectation is recorded from general knowledge or from the title. The title's school-status label makes the content gate in the [method](JKH_ANALYTICAL_METHOD.md#content-gate) binding from the first inspection.

## Witness rows

| Source alias | Lane / strand | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| JKH-JP-V01-W01 | LN / MAIN | MAIN | Japanese complete-edition light-novel EPUB; title without season word | LISTED | NONE / NONE |
| JKH-JP-SUM-W01 | LN / SUM | SUM | Japanese complete-edition light-novel EPUB; title adds summer | LISTED | NONE / NONE |
| JKH-JP-AUT-W01 | LN / AUT | AUT | Japanese complete-edition light-novel EPUB; title adds autumn | LISTED | NONE / NONE |

The alias V01 marks the volume whose title carries no season word; it is a routing label, not a verified volume number. Routing order MAIN → SUM → AUT follows the title words only. Publication order, story chronology and whether the season volumes continue, accompany or run parallel to the main strand were not checked, nor whether further volumes, other seasons, short pieces or extras exist outside the supplied set.

## Excluded and related material

Any adaptation, the earlier or shorter form of the text the complete-edition label implies, web versions, English or other translations, the creator's other works, and outside synopses, reviews, wikis and reference sites with their character lists, summaries and terminology are not supplied and are excluded. An outside synopsis or remembered adaptation is the most likely source of contamination: it cannot fill or "correct" the supplied text. Each excluded source would need a new witness row and an explicit comparison scope. That risk is disclosed and tested at each unit and checkpoint.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| JKH-SRC-01 | Three packages listed, content unreviewed | No narrative or completeness claim |
| JKH-SRC-02 | Immutable witness binding, spine order and chapter maps pending | Bind each alias, actual spine order and chapter/interlude crosswalk |
| JKH-SRC-03 | Creator role, illustrator, imprint and dates absent from package records; label known only from title strings | Record roles, imprint, dates and illustration credit only from inspected apparatus or a separately admitted bibliographic source |
| JKH-SRC-04 | No volume numerals; routing order provisional | Confirm each unit's position from its own apparatus at first inspection |
| JKH-SRC-05 | Season volumes' relation to the main strand unknown | Season-strand placement gate per volume before any merged claim; separate horizons and quarantine |
| JKH-SRC-06 | Complete-edition status known only from the label | EDITION claims from supplied apparatus only; no other edition assumed or imported |
| JKH-SRC-07 | Spine image counts not recorded; image-rendered prose and illustration extent unknown | Classify every spine member; route illustrations and any image-rendered text to STILL_IMAGE inspection |
| JKH-SRC-08 | Ruby and typography handling unverified | Verify that the inspection route preserves ruby base and reading layers, emphasis marks and bracket types before any wording or gloss claim |
| JKH-SRC-09 | Apparatus unclassified | Separate covers, colour inserts, illustrations, character pages, afterwords, bonus and publisher material, with spoiler horizons |
| JKH-SRC-10 | Content gate binding; every character's age UNVERIFIED | Ages only as the text states them; age concern resolved by the owner alone; framing-level recording and owner flag for gated material; no explicit material in Git |
| JKH-SRC-11 | Adaptations, other editions, translations and synopses excluded | New witness and comparison scope required; contamination check at every checkpoint |
| JKH-SRC-12 | Text, ruby, image and Japanese inspection capability unprobed | Verify adequate Japanese TEXT with ruby and STILL_IMAGE for illustrations and any image-rendered text |
| JKH-SRC-13 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane and strand, unit, language/edition/publisher/label, immutable private binding, integrity/transport, ordered spine map with chapter labels and member classes (prose, illustration, image-rendered text, apparatus, bonus), ruby preservation, layout verification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| JKH-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-09 import record, Calibre import manifest, propagation manifest and live folder listings |

No source lock, spine map or reading exists.
