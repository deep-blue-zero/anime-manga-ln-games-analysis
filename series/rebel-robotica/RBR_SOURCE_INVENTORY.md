---
title: "RE:BEL ROBOTICA — source inventory"
series: rebel-robotica
artifact_id: RBR_SOURCE_INVENTORY
artifact_type: source_inventory
generation: RBR-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese light-novel main volume and zero volume (RE:BEL ROBOTICA, RE:BEL ROBOTICA 0) metadata verified; no narrative admission or inspection"
canonical_home: series/rebel-robotica/RBR_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2027-01-02 bootstrap read the 2026-12-09 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its `Main Series` subfolder. No EPUB was opened. The propagation manifest reports that source and local SHA-256 values matched and that unique filenames and byte sizes were verified in the expected Drive folders; the import manifest reports a passed CRC check and no warnings for each package. Those are import claims, not a narrative inspection rerun here. The live listing showed the two EPUBs in the subfolder with byte sizes matching the manifests. No audit manifest or audit report is present in the folder.

Two lanes are present, one Japanese EPUB each, with language `ja` and publisher 新潮社 in the package metadata (metadata strings as recorded; no normalization applied):

- **Main lane** — package title RE:BEL ROBOTICA―レベルロボチカ―（新潮文庫nex）, creators 三雲岳斗 and Mika Pikazo/ARCH. The title carries no volume number.
- **ZR lane** — package title RE:BEL ROBOTICA 0―レベルロボチカ 0―（新潮文庫nex）, creators 吉上亮 and Mika Pikazo/ARCH. The Drive file name labels it "Volume 0".

The 新潮文庫nex label appears only inside the package titles, not as a separate imprint field. The manifests do not label the medium or report image counts; the project's `LIGHT_NOVEL` descriptor value is a routing classification from the label and the illustrated-paperback packaging, not a verified fact about layout or content. The package metadata carries no publication dates and no creator roles. That 三雲岳斗 and 吉上亮 each wrote one volume's prose, and that the shared Mika Pikazo/ARCH credit covers illustration, character design or a project credit, are general bibliographic expectations, not verified facts; the colophon or credits must confirm them. Layout, image classes, chapter structure and completeness are unverified. Genre and premise are unknown at bootstrap; the title's wording suggests robots and rebellion but is not evidence of either.

The Drive file names write the title as "RE-BEL ROBOTICA", replacing the colon; the package title's "RE:BEL" is used here. The Calibre library paths render the two author names in a romanization that follows Chinese rather than Japanese readings; the package creator fields are used here and no name reading is recorded from the library. The Drive subfolder is named `Main Series` and holds both volumes; that folder name does not establish that RE:BEL ROBOTICA 0 belongs to the main lane's continuity.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| RBR-JP-V01-W01 | Main | V01 (unnumbered title) | Japanese light-novel EPUB | LISTED | NONE / NONE |
| RBR-ZR-JP-V00-W01 | ZR | ZR V00 (title numeral 0) | Japanese light-novel EPUB | LISTED | NONE / NONE |

V01 is a project locator label only; the main volume's title has no number. Whether either lane continues in later volumes, whether other RE:BEL ROBOTICA prose volumes exist, and the two volumes' publication order were not checked. The supplied volumes are not a claim of series completion.

## Excluded and related material

Any adaptation or companion work in another medium (anime, manga, game, music, audio or other; whether any exists was not checked), any English or other translation, web or magazine serialization, store-exclusive bonus material not in these packages, reviews and web synopses are not supplied and are excluded. Both authors' other works, and the illustrator's other work, are excluded as evidence; expectations carried from them, or from robot-fiction genre convention, are a named contamination risk. Each excluded item would need a new witness row and an explicit comparison scope.

The ZR lane is a separate lane, not a supplement. It has a different author credit and an unassessed story relationship to the main lane. It cannot supply missing main-lane scenes or establish a main-lane character's state, or the reverse, without an explicit cross-lane claim (see the architecture).

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| RBR-SRC-01 | Two packages listed, content unreviewed | No narrative or completeness claim |
| RBR-SRC-02 | Immutable witness binding, spine order and chapter maps pending | Bind each alias, actual spine order and chapter/section crosswalk |
| RBR-SRC-03 | Reflowable-prose layout and image counts unverified | Verify layout and classify images before any page or illustration claim; locator grammar adjusts if fixed-layout sections exist |
| RBR-SRC-04 | Images and apparatus unclassified | Separate cover, colour inserts, interior illustrations, introductions, glossaries, afterword, commentary and previews, with spoiler horizons and placement |
| RBR-SRC-05 | Creator roles, publication dates and publication order unverified | Confirm from colophon or credits; do not attribute prose or illustration from general knowledge |
| RBR-SRC-06 | Story relationship between the two lanes unassessed; "0" is a title numeral, not a verified prequel | Owner records lane order before first admission; no cross-lane fill without an accepted CONTINUITY claim |
| RBR-SRC-07 | Adaptations, companion works, translations, summaries and other works excluded | New witness and comparison scope required; contamination check at every checkpoint |
| RBR-SRC-08 | Japanese TEXT and STILL_IMAGE inspection capability unprobed | Verify adequate prose, ruby, Latin-letter and illustration inspection |
| RBR-SRC-09 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher/label, immutable private binding, integrity/transport, ordered spine map with chapter labels, layout verification, image map and classes, apparatus, authorization and actual inspection (prose and illustrations separately). Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| RBR-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-09 import record, import manifest, propagation manifest and live folder listings |

No source lock, spine map or reading exists.
