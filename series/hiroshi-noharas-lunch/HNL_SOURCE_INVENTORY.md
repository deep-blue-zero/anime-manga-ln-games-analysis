---
title: "Style of Hiroshi Nohara's Lunch — source inventory"
series: hiroshi-noharas-lunch
artifact_id: HNL_SOURCE_INVENTORY
artifact_type: source_inventory
generation: HNL-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese volumes 01-15 metadata verified; no narrative admission or inspection"
canonical_home: series/hiroshi-noharas-lunch/HNL_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read the 2026-11-17 Calibre import record, the Calibre import manifest and the Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its main-series subfolder. No EPUB was opened. The manifests report that the local source SHA-256 values matched and that the Drive listing verified a unique filename, parent and size for each file; those are import claims, not a narrative inspection rerun here. The live listing shows the same fifteen filenames under the main-series subfolder with byte sizes equal to the recorded ones. The folder holds no separate audit manifest or audit report.

One lane is present: fifteen Japanese EPUBs, 野原ひろし 昼メシの流儀 1–15, language metadata `ja`, import medium `manga`, edition field empty for every package. The import manifest reports a passed ZIP CRC test and present spine and image resources for each package, and states that interior image text was not audited page by page.

Creator metadata names 塚原洋一 and 臼井儀人 in every package, but the order and separator vary: volumes 1–3 read 塚原洋一：臼井儀人, volume 4 臼井儀人/塚原洋一, volumes 5–8 塚原洋一/臼井儀人, volumes 9–14 塚原洋一;臼井儀人 and volume 15 臼井儀人;塚原洋一. The metadata states no roles; which name is the original-work credit and which the artist is unverified here. The manifest says publisher metadata was checked but does not record its value; the import record's catalog reference points to 双葉社 (Futabasha), so the publisher is recorded as indicated, not verified.

| Volume | Embedded title | Spine images |
|---|---|---|
| V01 | 野原ひろし 昼メシの流儀 ： 1 | 162 |
| V02 | 野原ひろし 昼メシの流儀 ： 2 | 162 |
| V03 | 野原ひろし 昼メシの流儀 ： 3 | 162 |
| V04 | 野原ひろし 昼メシの流儀 ： 4 | 162 |
| V05 | 野原ひろし 昼メシの流儀 ： 5 | 162 |
| V06 | 野原ひろし 昼メシの流儀 ： 6 | 162 |
| V07 | 野原ひろし 昼メシの流儀 ： 7 | 168 |
| V08 | 野原ひろし 昼メシの流儀 ： 8 | 168 |
| V09 | 野原ひろし 昼メシの流儀 ： 9 | 168 |
| V10 | 野原ひろし 昼メシの流儀 ： 10 | 168 |
| V11 | 野原ひろし 昼メシの流儀 ： 11 | 168 |
| V12 | 野原ひろし 昼メシの流儀 ： 12 | 168 |
| V13 | 野原ひろし 昼メシの流儀 ： 13 | 168 |
| V14 | 野原ひろし 昼メシの流儀 ： 14 | 168 |
| V15 | 野原ひろし 昼メシの流儀 ： 15 | 168 |

The package metadata carries no publication dates. The image counts suggest fixed-layout comic volumes, but page completeness, apparatus, colour pages, chapter structure and reading order are unverified. The step from 162 to 168 images at volume 07 is unexplained: it may reflect pagination, apparatus, colour or a different edition design, and is checked before volume 07 is read. No embedded title carries a digital-bonus or special-edition label.

The work is understood bibliographically to be a spin-off of クレヨンしんちゃん, built around lunches eaten out by its title character during the working day. That understanding comes from general bibliographic knowledge and from the title's own words, not from the supplied pages; the episodic one-meal-per-chapter format and the weight of inner monologue are expectations for the first inspection to confirm or revise.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| HNL-JP-V01-W01 | Main | V01 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V02-W01 | Main | V02 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V03-W01 | Main | V03 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V04-W01 | Main | V04 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V05-W01 | Main | V05 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V06-W01 | Main | V06 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V07-W01 | Main | V07 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V08-W01 | Main | V08 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V09-W01 | Main | V09 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V10-W01 | Main | V10 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V11-W01 | Main | V11 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V12-W01 | Main | V12 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V13-W01 | Main | V13 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V14-W01 | Main | V14 | Japanese collected-volume EPUB | LISTED | NONE / NONE |
| HNL-JP-V15-W01 | Main | V15 | Japanese collected-volume EPUB | LISTED | NONE / NONE |

Volume 15 is the latest supplied volume, not a claim that the series is complete. Whether later volumes exist or are forthcoming was not checked.

## Excluded and related material

The parent manga クレヨンしんちゃん, its television anime, its films and other spin-offs are not supplied and are excluded. Because the parent work and its anime are widely known, they are the most likely source of contamination: remembered family members, workplace, finances, habits, catchphrases, voice performance or events cannot fill or "correct" this work's evidence. This repository holds no クレヨンしんちゃん root; if one is created later, it is related context only, never a source for this project. Whether this work has its own adaptation was not checked; any adaptation is excluded. Translations, magazine or web serialization, print editions, guidebooks, interviews and outside synopses are also excluded.

Real restaurants, chains, convenience stores, products and dishes that the pages name or show are page evidence only. Restaurant guides, menus, maps, reviews, price lists, corporate information and general culinary knowledge are outside material that may frame a question but never supply what the work presents; no establishment is looked up or verified. Each excluded source would need a new witness row and an explicit comparison scope.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| HNL-SRC-01 | Fifteen packages listed, content unreviewed | No narrative or completeness claim |
| HNL-SRC-02 | Immutable witness binding, image order and chapter maps pending | Bind each alias, actual spine order and chapter crosswalk |
| HNL-SRC-03 | Episodic one-meal-per-chapter format and the lunch premise are unverified expectations | First-volume architecture review confirms, narrows or retires the meal, venue and stated-principle homes |
| HNL-SRC-04 | Image count changes from 162 (V01–06) to 168 (V07–15) without explanation | Classify the cause before volume 07 is read; no interpretation in advance |
| HNL-SRC-05 | Creator roles and publisher value not recorded in metadata | Verify credits and imprint from inspected apparatus before citing either as a role or imprint fact |
| HNL-SRC-06 | Apparatus unclassified | Separate covers, colour inserts, tables of contents, character introductions, printed menus or maps, author's notes, afterwords, bonus pages and previews, with spoiler horizons |
| HNL-SRC-07 | Colour pages, spreads and reading order unverified | Verify layout, facing pages and colour before any page-turn, spread or colour claim |
| HNL-SRC-08 | Parent work, adaptations, translations, serialization and outside restaurant information excluded | New witness and comparison scope required; contamination check at every checkpoint |
| HNL-SRC-09 | Image and Japanese inspection capability unprobed | Verify adequate STILL_IMAGE page, lettering, menu-text, ruby and handwritten-text inspection |
| HNL-SRC-10 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered image map with chapter labels, layout/colour verification, apparatus classification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| HNL-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-17 import record, import manifest, propagation manifest and live folder listings |

No source lock, page map or reading exists.
