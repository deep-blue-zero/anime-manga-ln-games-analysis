---
title: "After the Rain — source inventory"
series: after-the-rain
artifact_id: ATR_SOURCE_INVENTORY
artifact_type: source_inventory
generation: ATR-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls, publisher and extent questions and source gaps only"
source_boundary: "Japanese main-series volumes 01-10 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/after-the-rain/ATR_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2027-01-02 bootstrap read the 2026-12-09 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listing of that folder and its `Main Series` subfolder. No EPUB was opened. The import manifest reports a passed integrity check and no warnings for each package; the propagation manifest reports that source and local SHA-256 values matched and that the Drive listing verified unique filenames and byte sizes. This bootstrap compared the live listing's ten filenames and byte sizes with the propagation manifest and found them matching. Those are import and listing claims, not a narrative inspection rerun here. The folder holds no audit manifest or audit report.

One lane is present:

- **Main series** — 恋は雨上がりのように volumes 1–10, embedded titles 恋は雨上がりのように 1 through 恋は雨上がりのように 10, creator metadata 眉月じゅん, language metadata `ja`, publisher metadata 集英社. The packages are roughly 114–146 MB each, consistent with image-based comic volumes; the manifests record no image, spine or page counts.

The package metadata carries no publication dates, no ISBN, no imprint or label and no edition statement; those remain unverified. The publisher field 集英社 conflicts with the general bibliographic expectation that the series was published in Japan by 小学館 (Shogakukan). Neither is verified here: the field is recorded as metadata, the expectation as outside knowledge, and the colophon of a supplied volume settles the question at the first inspection that reaches it. Until then no claim depends on the publisher. Page completeness, colour pages, apparatus and reading order are unverified. Nothing about genre, setting or people is recorded; the title's romance and after-the-rain cues are hypotheses for the [method](ATR_ANALYTICAL_METHOD.md) to test.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| ATR-JP-V01-W01 | Main | V01 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| ATR-JP-V02-W01 | Main | V02 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| ATR-JP-V03-W01 | Main | V03 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| ATR-JP-V04-W01 | Main | V04 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| ATR-JP-V05-W01 | Main | V05 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| ATR-JP-V06-W01 | Main | V06 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| ATR-JP-V07-W01 | Main | V07 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| ATR-JP-V08-W01 | Main | V08 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| ATR-JP-V09-W01 | Main | V09 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| ATR-JP-V10-W01 | Main | V10 | Japanese tankobon EPUB | LISTED | NONE / NONE |

Volume 10 is the latest supplied volume. General bibliographic knowledge holds that the serialization concluded in ten collected volumes; that expectation is unverified and is not a completion claim. The series-extent gate in the [architecture](ATR_SYNTHESIS_ARCHITECTURE.md) settles it from the pages or a separately verified bibliographic record.

## Excluded and related material

An anime adaptation and a live-action film are understood from general knowledge to exist; neither was checked or supplied, and both are excluded. Because they are widely known, adaptation memory is the most likely contamination route: remembered scenes, scene order, staging, voice acting, music or added material cannot fill or "correct" manga evidence. English or other translations (the project's English label may echo a translated edition; none was checked), magazine serialization, retailer or publisher descriptions, cover blurbs and web synopses are also excluded. Romance-genre convention and a symbolic reading of rain drawn from the title are the other named contamination routes. Each excluded class would need a new witness row and an explicit comparison scope.

A preview of a later volume, if a package contains one, is later-horizon apparatus. It cannot supply evidence for the volume that carries it or establish a later state before the run reaches that volume.

Private source IDs, hashes, package identifiers, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| ATR-SRC-01 | Ten packages listed, content unreviewed | No narrative or completeness claim |
| ATR-SRC-02 | Immutable witness binding, image order and chapter maps pending | Bind each alias, actual spine order and chapter crosswalk |
| ATR-SRC-03 | Publisher metadata 集英社 conflicts with the outside expectation 小学館; no ISBN, label or date recorded | Inspect a colophon and record the verified publisher; no claim depends on it meanwhile |
| ATR-SRC-04 | Layout and colour unverified | Verify pages, spreads and colour inserts before any form claim |
| ATR-SRC-05 | Apparatus unclassified | Separate covers, inserts, introductions, afterwords, notices and previews, with spoiler horizons |
| ATR-SRC-06 | Series extent: ten volumes supplied; conclusion at volume 10 is an unverified expectation | Series-extent gate before any whole-series or ending claim |
| ATR-SRC-07 | Adaptations, translations, serialization and synopses excluded | New witness and comparison scope required; contamination check at every checkpoint |
| ATR-SRC-08 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page and lettering inspection |
| ATR-SRC-09 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, layout/colour verification, apparatus, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| ATR-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-09 import record, import manifest, propagation manifest and live folder listing |

No source lock, page map or reading exists.
