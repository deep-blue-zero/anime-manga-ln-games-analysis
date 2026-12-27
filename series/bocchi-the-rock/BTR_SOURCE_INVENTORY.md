---
title: "Bocchi the Rock! — source inventory"
series: bocchi-the-rock
artifact_id: BTR_SOURCE_INVENTORY
artifact_type: source_inventory
generation: BTR-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese main-series volumes 01-08 and spin-off Kikuri Hiroi diary volumes 01-07 metadata verified; no narrative admission or inspection"
canonical_home: series/bocchi-the-rock/BTR_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-12-10 Calibre import record and Drive propagation manifest in the series' primary-source folder, and the live folder listing. No EPUB was opened. The manifest reports that local source SHA-256 values matched and that the Drive listing verified a unique filename, parent and size for each file; those are import claims, not a narrative inspection rerun here.

Two lanes are present, both Japanese EPUBs published by 芳文社 (Houbunsha) according to the package metadata:

- **Main series** — ぼっち・ざ・ろっく！ volumes 1–8, creator metadata はまじあき. Each package reports 124 images.
- **Spin-off** — ぼっち・ざ・ろっく！外伝 廣井きくりの深酒日記 volumes 1–7, creator metadata はまじあき/くみちょう. Each package reports 185 images.

The package metadata carries no publication dates. The image counts suggest fixed-layout comic volumes, but page completeness, apparatus and reading order are unverified. The main series is understood bibliographically to be a four-panel (yonkoma) strip manga; that format expectation comes from general bibliographic knowledge and has **not** been verified against the supplied pages. The method treats it as a hypothesis to confirm at the first authorized inspection.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| BTR-JP-V01-W01 | Main | V01 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-JP-V02-W01 | Main | V02 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-JP-V03-W01 | Main | V03 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-JP-V04-W01 | Main | V04 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-JP-V05-W01 | Main | V05 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-JP-V06-W01 | Main | V06 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-JP-V07-W01 | Main | V07 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-JP-V08-W01 | Main | V08 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-KD-JP-V01-W01 | Spin-off | KD V01 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-KD-JP-V02-W01 | Spin-off | KD V02 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-KD-JP-V03-W01 | Spin-off | KD V03 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-KD-JP-V04-W01 | Spin-off | KD V04 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-KD-JP-V05-W01 | Spin-off | KD V05 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-KD-JP-V06-W01 | Spin-off | KD V06 | Japanese tankobon EPUB | LISTED | NONE / NONE |
| BTR-KD-JP-V07-W01 | Spin-off | KD V07 | Japanese tankobon EPUB | LISTED | NONE / NONE |

Volume 8 of the main series is the latest supplied volume, not a claim that the series is complete. Whether later volumes exist or are forthcoming was not checked.

## Excluded and related material

The television anime, its films, soundtrack and band albums are not supplied and are excluded. Because the anime is widely known, it is the most likely source of contamination: remembered staging, voice acting, song lyrics or adapted scene order cannot fill or "correct" manga evidence. English or other translations, magazine serialization and anthology or guest material are also excluded. Each would need a new witness row and an explicit comparison scope.

The spin-off is a separate lane, not a supplement. It has a different artist credit and its own continuity relationship to the main series, which is unassessed. Spin-off material cannot supply missing main-series scenes or establish a main-series character's state without an explicit cross-lane claim (see the architecture).

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| BTR-SRC-01 | Fifteen packages listed, content unreviewed | No narrative or completeness claim |
| BTR-SRC-02 | Immutable witness binding, image order and chapter/strip maps pending | Bind each alias, actual spine order and strip/chapter crosswalk |
| BTR-SRC-03 | Yonkoma format is an unverified expectation | Verify panel/strip structure, colour pages and spreads before any form claim |
| BTR-SRC-04 | Apparatus unclassified | Separate covers, colour inserts, afterwords, profiles, bonus strips and previews, with spoiler horizons |
| BTR-SRC-05 | Spin-off continuity relationship unassessed | Separate lane; no cross-lane fill without an explicit claim |
| BTR-SRC-06 | Anime/audio/translation excluded | New witness and comparison scope required; contamination check at every checkpoint |
| BTR-SRC-07 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page and lettering inspection |
| BTR-SRC-08 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with strip/chapter labels, layout/colour verification, apparatus, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| BTR-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-10 import record, propagation manifest and live folder listing |

No source lock, page map or reading exists.
