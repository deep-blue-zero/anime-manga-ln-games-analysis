---
title: "Kamikakushi no Eden — source inventory"
series: kamikakushi-no-eden
artifact_id: KKSE_SOURCE_INVENTORY
artifact_type: source_inventory
generation: KKSE-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese volumes 01-10 (volume 02 a digital-bonus edition) metadata verified; no narrative admission or inspection"
canonical_home: series/kamikakushi-no-eden/KKSE_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-17 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The manifests report that the local source SHA-256 values matched and that the Drive listing verified a unique filename, parent and size for each file; those are import claims, not a narrative inspection rerun here. The live listing shows the same ten filenames under the main-series subfolder with byte sizes equal to the recorded ones. The folder holds no separate audit manifest or audit report.

One lane is present: ten Japanese EPUBs, 神隠しの楽園 1–10, creator metadata 佐原　玄清 (recorded with an ideographic space; written 佐原玄清 elsewhere in this project), publisher metadata 株式会社ＫＡＤＯＫＡＷＡ, language metadata `ja`, import medium `manga`. The manifest reports passed ZIP CRC and manifest-resource checks and no packaging warnings for each package, and these spine image counts:

| Volume | Embedded title | Spine images |
|---|---|---|
| V01 | 神隠しの楽園　1 | 179 |
| V02 | 神隠しの楽園　2 【電子特典付き】 | 173 |
| V03 | 神隠しの楽園　3 | 187 |
| V04 | 神隠しの楽園　4 | 179 |
| V05 | 神隠しの楽園　5 | 179 |
| V06 | 神隠しの楽園　6 | 195 |
| V07 | 神隠しの楽園　7 | 187 |
| V08 | 神隠しの楽園　8 | 187 |
| V09 | 神隠しの楽園　9 | 171 |
| V10 | 神隠しの楽園　10 | 187 |

The package metadata carries no publication dates. The image counts suggest fixed-layout comic volumes, but page completeness, apparatus, colour pages, chapter structure and reading order are unverified. Volume 2's embedded title carries the label 【電子特典付き】, a digital edition with bonus material; the other nine titles carry no such label. What the bonus is, how many images it occupies and where it sits are unverified, and whether other volumes contain any bonus material was not checked. The Drive labels romanize the title as "Kamikakushi no Eden"; whether "Eden" is the work's own ruby reading of 楽園 is unverified. Genre was not checked against any source; the title's premise is recorded in the method as an expectation only.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| KKSE-JP-V01-W01 | Main | V01 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| KKSE-JP-V02-W01 | Main | V02 | Japanese collected-volume EPUB, digital-bonus edition | LISTED | NONE / NONE |
| KKSE-JP-V03-W01 | Main | V03 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| KKSE-JP-V04-W01 | Main | V04 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| KKSE-JP-V05-W01 | Main | V05 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| KKSE-JP-V06-W01 | Main | V06 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| KKSE-JP-V07-W01 | Main | V07 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| KKSE-JP-V08-W01 | Main | V08 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| KKSE-JP-V09-W01 | Main | V09 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| KKSE-JP-V10-W01 | Main | V10 | Japanese collected-volume EPUB | LISTED | NONE / NONE |

Volume 10 is the latest supplied volume, not a claim that the series is complete. Whether later volumes exist or are forthcoming was not checked.

## Excluded and related material

No adaptation, translation, magazine serialization, print edition, drama CD, guidebook, anthology, interview or outside synopsis is supplied; all are excluded, and whether an anime or other adaptation exists was not checked. Volume 2's non-bonus edition is not supplied, so no comparison between editions is possible. The ordinary folklore meaning of 神隠し, religious or regional customs it may call to mind, and genre conventions are outside knowledge that may frame a question but never supply a rule of the work's world or a missing event. Each excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| KKSE-SRC-01 | Ten packages listed, content unreviewed | No narrative or completeness claim |
| KKSE-SRC-02 | Immutable witness binding, image order and chapter maps pending | Bind each alias, actual spine order and chapter crosswalk |
| KKSE-SRC-03 | Volume 2 digital bonus unclassified | Record its content class, image span, spine position and horizon before any use; story content only under a run that names it, with an edition qualification |
| KKSE-SRC-04 | Genre and the title's disappearance premise are unverified expectations | First-volume architecture review confirms, revises or retires the premise-dependent homes |
| KKSE-SRC-05 | Title reading unverified | Verify any ruby on 楽園 from inspected pages before treating "Eden" as the work's reading |
| KKSE-SRC-06 | Apparatus unclassified | Separate covers, colour inserts, tables of contents, character introductions, author's notes, afterwords, bonus pages and previews, with spoiler horizons |
| KKSE-SRC-07 | Colour pages, spreads and reading order unverified | Verify layout, facing pages and colour before any page-turn, spread or colour claim |
| KKSE-SRC-08 | Adaptations, translations, serialization, outside summaries and folklore excluded | New witness and comparison scope required; contamination check at every checkpoint |
| KKSE-SRC-09 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page, lettering, ruby and handwritten-text inspection |
| KKSE-SRC-10 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, layout/colour verification, apparatus and bonus classification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| KKSE-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-17 import record, import manifest, propagation manifest and live folder listings |

No source lock, page map or reading exists.
