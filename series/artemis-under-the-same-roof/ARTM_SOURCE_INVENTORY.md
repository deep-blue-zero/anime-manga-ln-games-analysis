---
title: "Artemis Under the Same Roof — source inventory"
series: artemis-under-the-same-roof
artifact_id: ARTM_SOURCE_INVENTORY
artifact_type: source_inventory
generation: ARTM-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls, recorded access scope and source gaps only"
source_boundary: "Japanese main-series volume 01 import-audit and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/artemis-under-the-same-roof/ARTM_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the local-ebook audit manifest (audited 2026-11-16), the Drive propagation manifest (verified 2026-11-17) and the live listing of the series' primary-source folder and its `Main Series` subfolder. No EPUB was opened. The folder holds no Calibre import record or Calibre manifest; this volume came through a separate retailer acquisition route recorded in the audit. The audit reports a ZIP integrity pass, no missing declared resources, Japanese language metadata, Japanese text on three sampled pages and a matching SHA-256 against the acquisition archive; the propagation manifest reports a single listing under the expected name and a matching byte size. Those are import claims, not a narrative inspection rerun here.

One lane is present:

- **Main series** — 屋根の下のアルテミス volume 1, embedded title 屋根の下のアルテミス（1）, creator metadata 裏谷なぎ, language metadata `ja`. The audit cites a 講談社 (Kodansha) publisher record and print ISBN 978-4-06-540477-5. The package reports 203 spine documents and 203 images, and the audit records a catalog page count of 203.

The audit records no publisher field from the package itself, no imprint or label and no publication date; those remain unverified. The image count suggests a fixed-layout comic volume, but page completeness, colour pages, apparatus and reading order are unverified. Nothing about genre, setting or people is recorded; the title's cohabitation and "Artemis" cues are hypotheses for the [method](ARTM_ANALYTICAL_METHOD.md) to test.

## Recorded access scope

The audit records the copy's access scope as a retailer **free-volume** grant, verified on 2026-11-17 with a recorded expiry of 2026-11-18 (end of day, Japan time). The 2026-12-11 bootstrap did not assess what that scope permits after its expiry or whether continued analytical use of the retained copy falls within it. It left that source-domain question to the owner: until the owner confirmed it, the witness could not advance beyond IDENTITY_BOUND and no admission could be requested.

On 2026-12-12 the owner confirmed that the retained copy of volume 1 (ARTM-JP-V01-W01) may be used for a future authorized reading. ARTM-SRC-03 is therefore satisfied (event ARTM-SRC-E02). The 2026-11-18 grant end stays as historical provenance: the confirmation is not a renewal of that grant, covers only this retained copy and says nothing about any other copy. It is not binding, admission, inspection or run authorization. The witness stays LISTED; once an authorized operator binds it, this confirmation supplies the access-scope basis for ACCESS_SCOPE_CONFIRMED, while inspection-route verification, admission and any run still need their own evidence and authorization. No EPUB was opened for this update.

The repository's CI reviewer stated on the bootstrap pull request (PR 871) that the retained EPUB's Drive checksum had been verified against the recorded manifest. That is the reviewer's statement; this update did not re-verify it, and the checksum itself stays in the governed evidence plane.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| ARTM-JP-V01-W01 | Main | V01 | Japanese tankobon EPUB (retailer free-volume access scope, ended 2026-11-18; retained-copy use owner-confirmed 2026-12-12) | LISTED | NONE / NONE |

Volume 1 is the only supplied volume, not a claim about the series' extent, current volume count or completion. Whether later volumes exist was not checked. A later volume would need its own acquisition in the source domain, a new witness row and its own access verification.

## Excluded and related material

Any adaptation, translation, magazine or app serialization, retailer or publisher description, cover blurb and web synopsis is excluded; none was checked for existence or content. The title's genre cue and the mythological figure it names are the most likely contamination routes: genre convention, outside synopses or mythology cannot fill or "correct" manga evidence. Each excluded class would need a new witness row and an explicit comparison scope.

A preview of a later volume, if the package contains one, is unadmitted later-horizon apparatus. It cannot supply volume 1 evidence or establish a later state.

Private source IDs, hashes, paths, retailer identifiers, access records and receipts stay in the governed evidence plane. An authorized operator binds the alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| ARTM-SRC-01 | One package listed, content unreviewed | No narrative or completeness claim |
| ARTM-SRC-02 | Immutable witness binding, image order and chapter map pending | Bind the alias, actual spine order and chapter crosswalk |
| ARTM-SRC-03 | SATISFIED 2026-12-12: owner confirmed the retained copy may be used for a future authorized reading; free-volume grant end (2026-11-18) kept as historical provenance, not renewed | Covers only the retained ARTM-JP-V01-W01 copy; not binding, admission or run authorization; any other copy needs its own access verification |
| ARTM-SRC-04 | Layout and colour unverified | Verify pages, spreads and colour inserts before any form claim |
| ARTM-SRC-05 | Apparatus unclassified | Separate covers, inserts, introductions, afterwords, notices and previews, with spoiler horizons |
| ARTM-SRC-06 | Single supplied volume; series extent unchecked | No series-level trajectory or completion claim; later volumes need new witnesses |
| ARTM-SRC-07 | Adaptation/translation/serialization/synopsis excluded | New witness and comparison scope required; contamination check at every checkpoint |
| ARTM-SRC-08 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page and lettering inspection |
| ARTM-SRC-09 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, access scope and its confirmation, ordered image map with chapter labels, layout/colour verification, apparatus, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → ACCESS_SCOPE_CONFIRMED → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| ARTM-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-16 audit manifest, 2026-11-17 propagation manifest and live folder listing |
| ARTM-SRC-E02 | 2026-12-12 | ARTM-SRC-03: free-volume scope recorded, expiry passed, owner confirmation pending → SATISFIED by owner confirmation of retained-copy use; witness stays LISTED, nothing admitted or inspected | Owner's confirmation of 2026-12-12, recorded 2027-01-02; CI reviewer's PR 871 checksum statement noted, not re-verified; no EPUB opened |

No source lock, page map or reading exists.
