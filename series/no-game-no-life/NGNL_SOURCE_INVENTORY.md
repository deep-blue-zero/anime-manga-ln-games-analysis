---
title: "No Game No Life — source inventory"
series: no-game-no-life
artifact_id: NGNL_SOURCE_INVENTORY
artifact_type: source_inventory
generation: NGNL-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese novel volumes 01-13, the Practical War Game side story and manga volume 02 metadata verified; no narrative admission or inspection"
canonical_home: series/no-game-no-life/NGNL_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2026-12-11 bootstrap read, for each of the two primary-source folders (the novel folder and the manga folder), the 2026-12-07 Calibre import record, the Calibre import manifest and the Drive propagation manifest, and the live listings of each folder and its subfolders (novel: main series and side stories; manga: main series). No audit manifest or audit report is present in either folder. No EPUB was opened. The import manifests report, for each package, Japanese language metadata, a passed ZIP CRC test, no packaging warnings and a count of spine images, with digests taken from the source bytes. The propagation manifests state that source and local SHA-256 values matched and that Drive filenames, parent folders, unique file IDs and byte sizes were verified. Those are import claims, not a narrative inspection rerun here. The live listings show the same fifteen filenames in the recorded subfolders with byte sizes equal to the recorded ones.

## Novel lane

Fourteen Japanese EPUBs, language metadata `ja`, every package with a UUID identifier, no ISBN and no publication date:

- **Numbered volumes 1–13**, titled ノーゲーム・ノーライフ 1 through ノーゲーム・ノーライフ 13, each followed by a subtitle. Creator metadata is 榎宮　祐 (with a full-width space) on all but volumes 7 and 8, which read 榎宮祐; volumes 1–6 list the creator twice. Publisher metadata reads 株式会社ＫＡＤＯＫＡＷＡ on volumes 2–4 and 8–13, KADOKAWA / メディアファクトリー on volumes 1, 5 and 6, and ＫＡＤＯＫＡＷＡ on volume 7.
- **Side story** ノーゲーム・ノーライフ　プラクティカルウォーゲーム, filed in a side-stories subfolder, creator metadata 榎宮　祐, publisher metadata KADOKAWA / メディアファクトリー.

No package records an illustrator, a label or an imprint. General knowledge, not checked here, holds that the author also provides the illustrations and names a publisher label; neither is package metadata, and illustration authorship and imprint are recorded only from inspected apparatus or a separately admitted bibliographic source.

The subtitles are paratext and are recorded as metadata only. Twelve of the thirteen numbered subtitles name ゲーマー兄妹 (a gamer brother and younger sister), ゲーマー兄妹たち or ゲーマーたち as their subject; volume 6 names ゲーマー夫嫁 (a gamer husband and wife). Volume 10's subtitle carries the bracketed reading 過去(ツケ) and volume 13's carries 討つ（すくう）, which suggests gloss-bearing typography; volume 12's and 13's carry 『魔王』. Volumes 11 and 12's titles end 【電子特典付き】 (digital bonus included). None of this has been checked against the text.

Spine image counts vary widely: 23 (volume 1), 126, 76, 75, 173, 77, 126, 89, 168, 225, 298 (volume 11), 234 and 33 (volume 13), and 222 for the side story. For prose volumes, some of these counts are far above what illustrations alone usually need. Whether the higher counts reflect extensive illustration, image-rendered text pages, digital bonus material, apparatus or some other packaging is **not** verified, and it bears directly on the inspection route: image-rendered text would need STILL_IMAGE inspection rather than text extraction. Whether the supplied files reproduce a print edition (pagination, chapter breaks, illustrations, apparatus or revisions) has not been verified either.

General knowledge, not checked here, describes the work as a fantasy in which a pair of gamer siblings come to a world where disputes are settled by games under binding rules, among many kinds of beings, and holds that at least one volume is set in an earlier era of that world. The titles' wording is consistent with this. These are expectations to confirm or retire at the first authorized inspection, not findings.

## Manga lane

One Japanese EPUB, ノーゲーム・ノーライフ 2, filed as volume 02 of the manga, language metadata `ja`, UUID identifier, no ISBN and no date. Creator metadata lists 柊ましろ＆榎宮祐 and then 榎宮祐 twice; the record does not state roles. Publisher metadata reads ＫＡＤＯＫＡＷＡ. The package reports 147 spine images, which suggests a fixed-layout comic volume, but page completeness, apparatus, colour pages and reading order are unverified. Volume 1 of the manga is not supplied. Which novel chapters this volume adapts, and whether further manga volumes exist, was not checked.

## Witness rows

| Source alias | Lane / strand | Unit | Witness class | Images | Present | Admitted / inspected |
|---|---|---|---|---|---|---|
| NGNL-JP-V01-W01 | LN | V01 | Japanese light-novel EPUB | 23 | LISTED | NONE / NONE |
| NGNL-JP-V02-W01 | LN | V02 | Japanese light-novel EPUB | 126 | LISTED | NONE / NONE |
| NGNL-JP-V03-W01 | LN | V03 | Japanese light-novel EPUB | 76 | LISTED | NONE / NONE |
| NGNL-JP-V04-W01 | LN | V04 | Japanese light-novel EPUB | 75 | LISTED | NONE / NONE |
| NGNL-JP-V05-W01 | LN | V05 | Japanese light-novel EPUB | 173 | LISTED | NONE / NONE |
| NGNL-JP-V06-W01 | LN | V06 | Japanese light-novel EPUB | 77 | LISTED | NONE / NONE |
| NGNL-JP-V07-W01 | LN | V07 | Japanese light-novel EPUB | 126 | LISTED | NONE / NONE |
| NGNL-JP-V08-W01 | LN | V08 | Japanese light-novel EPUB | 89 | LISTED | NONE / NONE |
| NGNL-JP-V09-W01 | LN | V09 | Japanese light-novel EPUB | 168 | LISTED | NONE / NONE |
| NGNL-JP-V10-W01 | LN | V10 | Japanese light-novel EPUB | 225 | LISTED | NONE / NONE |
| NGNL-JP-V11-W01 | LN | V11 | Japanese light-novel EPUB, digital-bonus title | 298 | LISTED | NONE / NONE |
| NGNL-JP-V12-W01 | LN | V12 | Japanese light-novel EPUB, digital-bonus title | 234 | LISTED | NONE / NONE |
| NGNL-JP-V13-W01 | LN | V13 | Japanese light-novel EPUB | 33 | LISTED | NONE / NONE |
| NGNL-PWG-JP-W01 | LN-PWG | PWG | Japanese EPUB filed as side story; form unverified | 222 | LISTED | NONE / NONE |
| NGNL-MG-JP-V02-W01 | MG | MG-V02 | Japanese manga-adaptation EPUB | 147 | LISTED | NONE / NONE |

Volume 13 is the latest supplied numbered volume. Whether the novel ends there, and whether further volumes, short-story collections or extras exist outside the supplied set, was not checked. The side story's release position, story position and form are unknown until its own text and apparatus are inspected.

## Excluded and related material

The television anime and the theatrical film, their performances, music and staging are not supplied and are excluded. Remembered adaptation events, rule explanations, outcomes, casting and endings cannot fill or "correct" novel or manga evidence. Fan reference sites, wikis and their rule summaries, rankings, chronologies and English terminology are excluded for the same reason. English or other translations, web or magazine serialization, other print or digital editions, other spin-off manga or novels, and the creators' other works are also excluded. Each would need a new witness row and an explicit comparison scope. That risk is disclosed and tested at each unit and checkpoint.

The manga is a separate adaptation lane, not a supplement to the novel. It cannot supply missing novel scenes, wording, rules or states, and it cannot correct novel evidence (see the architecture's adaptation-correspondence gate).

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| NGNL-SRC-01 | Fifteen packages listed, content unreviewed | No narrative or completeness claim |
| NGNL-SRC-02 | Immutable witness binding, spine order and chapter maps pending | Bind each alias, actual spine order and chapter/interlude crosswalk |
| NGNL-SRC-03 | Publisher spellings vary; no illustrator, label, imprint or date in package records | Record imprint, dates, illustration credit and relation to print editions only from inspected apparatus or a separately admitted bibliographic source |
| NGNL-SRC-04 | Image counts vary from 23 to 298; image-rendered text possible but unverified | Classify every spine member; verify whether any prose is rendered as images and route it to STILL_IMAGE inspection before reading |
| NGNL-SRC-05 | Volumes 11 and 12 titled as carrying digital bonus material | Locate and classify bonus material separately from the main text, with its own spoiler horizon |
| NGNL-SRC-06 | Volume 6 subtitle names a different pair; story time of every volume unverified | Record each unit's story time and principal agents from its text; story-time placement record before other-time events join present-time states |
| NGNL-SRC-07 | Side story form, release position and story position unknown | Component classification and side-story placement gate before any merged claim; separate horizon and quarantine |
| NGNL-SRC-08 | Manga lane holds volume 2 only; manga volume 1 absent; adapted novel span unknown | Adaptation-correspondence gate; missing manga volume recorded as a gap, never filled from the novel; quarantine if read ahead of the novel span it adapts |
| NGNL-SRC-09 | Ruby and typography handling unverified; titles suggest meaning-bearing glosses | Verify that the inspection route preserves ruby base and reading layers, emphasis marks and bracket types before any wording or gloss claim |
| NGNL-SRC-10 | Apparatus unclassified | Separate covers, colour inserts, illustrations, maps, character pages, afterwords, bonus and publisher material, with spoiler horizons |
| NGNL-SRC-11 | Sensitive framing handling | Explicit images and excerpts stay in the evidence plane; Git carries locators and minimal non-explicit descriptions; ages only as the text states them |
| NGNL-SRC-12 | Anime, film, translation and fan-reference material excluded | New witness and comparison scope required; contamination check at every checkpoint |
| NGNL-SRC-13 | Text, ruby, image and Japanese inspection capability unprobed | Verify adequate Japanese TEXT with ruby, STILL_IMAGE for illustrations and image-rendered text, and manga page and lettering inspection |
| NGNL-SRC-14 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane and strand, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered spine map with chapter labels and member classes (prose, illustration, image-rendered text, apparatus, bonus), ruby preservation, layout verification, authorization and actual inspection; for the manga lane, an ordered image map with chapter labels and layout/colour verification. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| NGNL-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-07 import records, Calibre import manifests and propagation manifests for both folders, and live folder listings |

No source lock, spine map, page map or reading exists.
