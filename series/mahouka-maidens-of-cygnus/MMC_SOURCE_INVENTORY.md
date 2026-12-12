---
title: "The Irregular at Magic High School: Maidens of Cygnus — source inventory"
series: mahouka-maidens-of-cygnus
artifact_id: MMC_SOURCE_INVENTORY
artifact_type: source_inventory
generation: MMC-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls, related-project boundaries and source gaps only"
source_boundary: "Japanese light-novel volumes 01-07 and manga-adaptation volumes 01-06 metadata verified; no narrative admission or inspection"
canonical_home: series/mahouka-maidens-of-cygnus/MMC_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The work has two primary-source folders directly under the primary-source root, one named for the light novel ("The Irregular at Magic High School - Maidens of Cygnus") and one for the manga (the same name followed by "- Manga"), each with a main-series subfolder. The 2026-12-11 bootstrap read, for each folder, the 2026-12-07 Calibre import record, the Calibre import manifest and the Drive propagation manifest, and the live listings of both folders and both main-series subfolders. No other subfolder exists, and no audit manifest or audit report is present. No EPUB was opened. The import manifests report, for each package, Japanese language metadata, a passed ZIP CRC test, no packaging warnings and a spine-image count, with digests taken from the local files; unlike some other imports, they report no separate image count and no manifest-resource check. The propagation manifests state that source and local SHA-256 matched and that Drive filenames, parent folders, unique file IDs and byte sizes were verified. Those are import claims, not an inspection rerun here. The live listings show the same thirteen EPUB filenames in the recorded subfolders with byte sizes equal to the recorded ones.

## One work in two media

Both lanes carry the same Japanese work title, 新・魔法科高校の劣等生 キグナスの乙女たち, and share the creator names 佐島 勤 and 石田可奈 (spacing varies, see below). The manga packages add a third creator name, La-na. The two folders therefore hold one work supplied as a light novel and as a manga, presumed to be an adaptation of the novel, not separate works, and both lanes are in scope. The adapted span is unverified.

The English name "The Irregular at Magic High School - Maidens of Cygnus" comes from the folder names and import records. It is a routing label, not a supplied translation, and establishes no story facts, names, terms or genders.

## Novel lane

Seven Japanese EPUBs, language metadata `ja`, every package with a UUID identifier, no ISBN and no publication date. The package titles read 新・魔法科高校の劣等生 followed by a full-width space and キグナスの乙女たち; volume 1's title carries no number, and volumes 2–7 add a half-width parenthesized number, (2) to (7). Volume 1 is therefore a project slot assigned by the import filename, not a number printed in the package title. Creator metadata lists 佐島 勤 (half-width space) and 石田可奈 on volumes 1–5, and 佐島　勤 and 石田　可奈 (full-width spaces) on volumes 6–7, without roles; these read as the same two names in different spacing, which is not verified further. Publisher metadata reads 株式会社ＫＡＤＯＫＡＷＡ on every volume. No package records a label or imprint. General knowledge, not checked here, holds that the first creator is the author and the second the illustrator; creator roles and imprint are recorded only from inspected apparatus or a separately admitted bibliographic source.

The import manifest reports spine-image counts of 17 (volumes 1–4), 18 (volumes 5–6) and 24 (volume 7). Package sizes range from 5,079,137 bytes (volume 1) to 12,108,150 bytes (volume 5); why volumes 5 and 7 are noticeably larger than the others was not checked. What the spine images are (cover, colour inserts, illustrations, diagrams or image-rendered text), whether any prose is rendered as images, and whether the supplied files reproduce a print edition (pagination, chapter breaks, illustrations, apparatus or revisions) are not verified.

## Manga lane

Six Japanese EPUBs, filed as volumes 01–06 of the manga, language metadata `ja`, UUID identifiers, no ISBN and no date. The titles read 新・魔法科高校の劣等生, a full-width space, キグナスの乙女たち, a full-width space and the volume number in full-width digits, １ to ６. Creator metadata lists La-na, 佐島　勤 and 石田　可奈 (with full-width spaces) on every volume, without roles. General knowledge, not checked here, holds that La-na draws the manga. Publisher metadata reads 株式会社ＫＡＤＯＫＡＷＡ on every volume, the same as the novel. Spine-image counts are 177, 185, 163, 137, 159 and 153, and package sizes run from 74,390,175 to 104,946,904 bytes. These suggest fixed-layout comic volumes, but page completeness, apparatus, colour pages and reading order are unverified.

Six manga volumes against seven supplied novel volumes means the manga may cover only part of the supplied novel span, may expand or reorder it, may add material, or any combination. Which novel chapters each manga volume adapts, and whether further novel or manga volumes exist, was not checked.

## Title paratext

The shared title is recorded as paratext only. 新・ ("new") prefixes 魔法科高校の劣等生 (The Irregular at Magic High School), and the subtitle キグナスの乙女たち names キグナス (Cygnus, the Latin name of the swan constellation, in katakana) and 乙女たち (maidens, plural). Together these suggest a newer work under the 魔法科高校の劣等生 name set at a magic high school, with more than one central figure and something called Cygnus. That is an expectation to confirm or retire at the first authorized inspection, not a finding. How this work relates to the earlier works (sequel, new series in the same setting, or otherwise), what Cygnus names and who the maidens are, are unknown.

## Related projects

| Related work / scope | Root | Boundary |
|---|---|---|
| 魔法科高校の劣等生 夜の帳に闇は閃く (prose spin-off) | `series/mahouka-yoru-no-tobari/`, existing root | NOT_ADMITTED here; no evidence, state, rule, chronology or terminology transfer in either direction without an accepted bridge record |
| 魔法科高校の劣等生 (main light-novel series) | `series/mahouka-koukou-no-rettousei/`, sibling bootstrap being created at the same time | NOT_ADMITTED here; same boundary; its publication state is tracked operationally, not asserted here |
| Other franchise works not supplied here (sequels, other spin-offs, their manga) | No root asserted | Excluded; shared franchise membership cannot supply missing narrative facts |
| Anime, films, games and other adaptations | No root asserted | Excluded; contamination risk |

Related roots are independent projects. This inventory owns only this project's admission edges and does not create a franchise study or a shared character model. A cross-project comparison needs an accepted bridge record in the [claim ledger](MMC_CLAIM_REVISION_LEDGER.md); current bridge records: none. A similar or identical name is not an accepted correspondence. This root writes nothing in either related root.

## Witness rows

| Source alias | Lane | Unit | Witness class | Spine images | Bytes | Present | Admitted / inspected |
|---|---|---|---|---:|---:|---|---|
| MMC-JP-V01-W01 | LN | V01 | Japanese light-novel EPUB, unnumbered title | 17 | 5,079,137 | LISTED | NONE / NONE |
| MMC-JP-V02-W01 | LN | V02 | Japanese light-novel EPUB | 17 | 6,485,431 | LISTED | NONE / NONE |
| MMC-JP-V03-W01 | LN | V03 | Japanese light-novel EPUB | 17 | 6,707,216 | LISTED | NONE / NONE |
| MMC-JP-V04-W01 | LN | V04 | Japanese light-novel EPUB | 17 | 6,590,795 | LISTED | NONE / NONE |
| MMC-JP-V05-W01 | LN | V05 | Japanese light-novel EPUB | 18 | 12,108,150 | LISTED | NONE / NONE |
| MMC-JP-V06-W01 | LN | V06 | Japanese light-novel EPUB | 18 | 7,509,271 | LISTED | NONE / NONE |
| MMC-JP-V07-W01 | LN | V07 | Japanese light-novel EPUB | 24 | 10,913,621 | LISTED | NONE / NONE |
| MMC-MG-JP-V01-W01 | MG | MG-V01 | Japanese manga-adaptation EPUB | 177 | 94,475,044 | LISTED | NONE / NONE |
| MMC-MG-JP-V02-W01 | MG | MG-V02 | Japanese manga-adaptation EPUB | 185 | 104,946,904 | LISTED | NONE / NONE |
| MMC-MG-JP-V03-W01 | MG | MG-V03 | Japanese manga-adaptation EPUB | 163 | 88,847,053 | LISTED | NONE / NONE |
| MMC-MG-JP-V04-W01 | MG | MG-V04 | Japanese manga-adaptation EPUB | 137 | 74,390,175 | LISTED | NONE / NONE |
| MMC-MG-JP-V05-W01 | MG | MG-V05 | Japanese manga-adaptation EPUB | 159 | 85,463,797 | LISTED | NONE / NONE |
| MMC-MG-JP-V06-W01 | MG | MG-V06 | Japanese manga-adaptation EPUB | 153 | 84,644,994 | LISTED | NONE / NONE |

Volume 7 is the latest supplied novel volume and volume 6 the latest supplied manga volume. Whether either sequence ends there, and whether further volumes, short-story collections or extras exist outside the supplied set, was not checked. A spine-image count is package data; it does not identify illustrations or extra material, measure narrative completeness, or certify that any image is legible.

## Excluded material

The anime and any film, game, drama, audio or other adaptation, its performances and staging, is not supplied and is excluded. English or other translations, web or magazine serialization, other print or digital editions, the franchise works not supplied here and the creators' other works are also excluded. Fan reference sites, wikis and their premise summaries, character lists, family and ability lists, timelines and English terminology are excluded. Remembered content from any of these cannot fill or "correct" novel or manga evidence. Each would need a new witness row and an explicit comparison scope, or, for a related root, an accepted bridge record. That risk is disclosed and tested at each unit and checkpoint.

The manga is a separate adaptation lane, not a supplement to the novel. It cannot supply missing novel scenes, wording, rules or states, cannot correct novel evidence, and cannot continue the novel past its supplied volumes (see the architecture's adaptation-correspondence gate).

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| MMC-SRC-01 | Thirteen packages listed, content unreviewed | No narrative or completeness claim |
| MMC-SRC-02 | Immutable witness binding, spine order and chapter maps pending | Bind each alias, actual spine order and chapter/interlude crosswalk |
| MMC-SRC-03 | Creator roles unstated; creator-name spacing varies between volumes; no label, imprint or date in package records | Record roles, imprint, dates, illustration credit and relation to print editions only from inspected apparatus or a separately admitted bibliographic source |
| MMC-SRC-04 | Novel volume 1's title is unnumbered; V01 is a project slot from the import filename | Confirm at first inspection that the witness is the opening volume from its own apparatus, not from folder order |
| MMC-SRC-05 | Novel spine-image counts (17–24) and package sizes (volumes 5 and 7 noticeably larger) unexplained; image-rendered text possible but unverified | Classify every spine member; verify whether any prose, diagram or extra text is rendered as images and route it to STILL_IMAGE inspection before reading |
| MMC-SRC-06 | No package title announces bonus material; apparatus and any extras unclassified | Separate covers, colour inserts, illustrations, diagrams, character pages, afterwords, extra stories, publisher material and previews, with spoiler horizons and a component-placement record for any narrative extra |
| MMC-SRC-07 | Manga lane holds six volumes against seven novel volumes; adapted novel span unknown; possible manga-only material | Adaptation-correspondence gate mapping the covered span and marking chapters with no supplied novel counterpart; manga never extends the novel; quarantine if read ahead of the novel span it adapts |
| MMC-SRC-08 | Related roots `series/mahouka-yoru-no-tobari/` and `series/mahouka-koukou-no-rettousei/` share the franchise name; this work's relation to the earlier works is a title expectation only | No evidence, claim or state crosses roots without an accepted bridge record; shared names recorded as this text establishes them; unexplained references held as gaps |
| MMC-SRC-09 | English name is a routing label; not a translation | No wording, name, term, gender or story fact from it |
| MMC-SRC-10 | Ruby and typography handling unverified; invented magic terms expected to carry readings | Verify that the inspection route preserves ruby base and reading layers, emphasis marks, bracket types and any diagrams before any wording or gloss claim |
| MMC-SRC-11 | Combat, danger and romantic or fan-service framing among students possible | Explicit images and excerpts stay in the evidence plane; Git carries locators and minimal non-explicit descriptions; ages only as the text states them |
| MMC-SRC-12 | Anime, other adaptations, translations, unsupplied franchise works and fan-reference material excluded | New witness and comparison scope required; contamination check at every checkpoint |
| MMC-SRC-13 | Text, ruby, image and Japanese inspection capability unprobed | Verify adequate Japanese TEXT with ruby, STILL_IMAGE for illustrations, diagrams and image-rendered text, and manga page and lettering inspection |
| MMC-SRC-14 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered spine map with chapter labels and member classes (prose, illustration, diagram, image-rendered text, apparatus, extra), ruby preservation, layout verification, authorization and actual inspection; for the manga lane, an ordered image map with chapter labels and layout/colour verification. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| MMC-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-07 import records, Calibre import manifests and propagation manifests for both folders, and live folder listings |

No source lock, spine map, page map or reading exists.
