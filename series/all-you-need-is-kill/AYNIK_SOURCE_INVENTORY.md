---
title: "All You Need Is Kill — source inventory"
series: all-you-need-is-kill
artifact_id: AYNIK_SOURCE_INVENTORY
artifact_type: source_inventory
generation: AYNIK-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese novel (one unnumbered volume) and manga-adaptation volumes 01-02 metadata verified; no narrative admission or inspection"
canonical_home: series/all-you-need-is-kill/AYNIK_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The work is supplied in two primary-source folders, one for the novel and one for the manga, each with a main-series subfolder. The 2026-12-11 bootstrap read, for each folder, the 2026-12-09 Calibre import record, the Calibre import manifest and the Drive propagation manifest, and the live listings of both folders and both main-series subfolders. No other subfolder exists, and no audit manifest or audit report is present in either folder. No EPUB was opened. The import manifests report, for each package, Japanese language metadata, a passed CRC test and no packaging warnings, with digests taken from the source files; unlike some other imports, they report no image or spine counts. The propagation manifests state that source and local SHA-256 values matched and that unique filenames and byte sizes were verified in the expected Drive folders. Those are import claims, not a narrative inspection rerun here. The live listings show the same three EPUB filenames in the recorded subfolders with byte sizes equal to the recorded ones.

## One work in two media

Both lanes carry the Latin-script title "All You Need Is Kill" and share the creator name 桜坂洋 (written 桜坂　洋, with a full-width space, in the novel record). The manga packages add three further creator names. The two folders therefore hold one work supplied as a novel and as a manga adaptation, not separate works, and both lanes are in scope.

The Japanese package title is itself the Latin-script "All You Need Is Kill"; no Japanese-script title is recorded, so the canonical title carries that one form. The title is English-language wording inside a Japanese edition; it is paratext, recorded as such, and is not a translation of anything in the text.

## Novel lane

One Japanese EPUB, titled "All You Need Is Kill" with no volume number, language metadata `ja`, no publication date. Its identifier is a twenty-digit numeric string, not in ISBN form; what it identifies was not checked. Creator metadata lists 桜坂　洋 alone, without a role. Publisher metadata reads 株式会社 集英社 (with a half-width space). No package record names an illustrator, a label or an imprint.

General knowledge, not checked here, holds that the novel was first published in a Shueisha light-novel label, that its illustrations are by 安倍吉俊 (a name that appears in the manga creator metadata but not in the novel's), and that it is complete in one volume. None of this is package metadata. Illustration authorship, label and completeness are recorded only from inspected apparatus or a separately admitted bibliographic source.

The package is about 1.2 MB, which suggests mostly reflowable text with few images, but the manifest gives no image count. Whether the package contains illustrations, image-rendered text, apparatus or bonus material, and whether it reproduces a print edition (pagination, chapter breaks, illustrations or revisions), has not been verified. No title announces bonus material.

## Manga lane

Two Japanese EPUBs, titled "All You Need Is Kill 1" and "All You Need Is Kill 2" and filed as volumes 01 and 02 of the manga, language metadata `ja`, UUID identifiers, no ISBN and no date. Creator metadata is one string on both volumes, 桜坂洋┴竹内良輔┴安倍吉俊┴小畑健, in which ┴ appears to be the import's joining character between four names; the record states no roles. Publisher metadata reads 集英社 on both volumes, the same publisher as the novel's metadata in a shorter form. The packages are about 51 MB and 53 MB, which suggests fixed-layout image volumes, but page completeness, apparatus, colour pages and reading order are unverified.

General knowledge, not checked here, holds that the four names divide original story, composition or scenario, original character design and manga art, and that the manga was serialized in a Shueisha magazine and runs to two volumes. Creator roles, serialization and completeness are recorded only from inspected credits or a separately admitted bibliographic source. Which novel chapters each manga volume adapts, whether the manga adds, omits, compresses or reorders material, and whether further manga volumes exist, was not checked.

The import records' local author-folder names romanize the creators' names by Chinese readings of the characters. They are import artifacts, never name readings, and never evidence for how a name is read.

## Premise as an expectation

The title and package metadata say nothing about the story. General knowledge, not checked here, describes the work as military science fiction in which a soldier in a war against non-human invaders dies in battle and finds the same span of time beginning again, repeatedly, carrying memory and learned skill forward. That description is widely repeated by the adaptations and fan sources excluded below and is the expectation the method and ledgers are prepared for, not a finding. Who repeats, how often, from what point, what is carried across a repetition, who else knows, and how any repetition ends are unknown until the text is inspected.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| AYNIK-LN-JP-W01 | LN | LN (single unnumbered volume) | Japanese light-novel EPUB | LISTED | NONE / NONE |
| AYNIK-MG-JP-V01-W01 | MG | MG-V01 | Japanese manga-adaptation EPUB | LISTED | NONE / NONE |
| AYNIK-MG-JP-V02-W01 | MG | MG-V02 | Japanese manga-adaptation EPUB | LISTED | NONE / NONE |

The novel lane's unit label LN names the single package; it is not a volume number in the package. Volume 2 is the latest supplied manga volume. Whether either lane is complete as supplied, and whether further volumes, sequels, short stories or extras exist outside the supplied set, was not checked.

## Excluded and related material

The 2014 American live-action film adaptation, released in English as *Edge of Tomorrow*, is not supplied and is excluded. Because it is widely known and has its own names, setting, characters and resolution, it is the most likely source of contamination, followed by any other adaptation that may exist (for example a graphic novel or an animated version), its staging, dialogue, designs and terminology. English or other translations, magazine serialization, other print or digital editions, the creators' other works, and fan reference sites, wikis and their premise summaries, character lists, loop counts, timelines and English terminology are also excluded. Remembered content from any of these cannot fill or "correct" novel or manga evidence. Each would need a new witness row and an explicit comparison scope. That risk is disclosed and tested at each unit and checkpoint.

The manga is a separate adaptation lane, not a supplement to the novel. It cannot supply missing novel scenes, wording, rules or states, cannot correct novel evidence, and cannot resolve a novel ambiguity (see the architecture's adaptation-correspondence gate).

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| AYNIK-SRC-01 | Three packages listed, content unreviewed | No narrative or completeness claim |
| AYNIK-SRC-02 | Immutable witness binding, spine order and chapter maps pending | Bind each alias, actual spine order and chapter/section crosswalk |
| AYNIK-SRC-03 | Creator roles unstated; novel record names no illustrator, label, imprint or date; non-ISBN numeric identifier; manga creator string joined by an import character | Record roles, illustration credit, label, dates and relation to print editions only from inspected apparatus or a separately admitted bibliographic source |
| AYNIK-SRC-04 | No image or spine counts in either import manifest; novel image content and possible image-rendered text unknown | Classify every spine member; route any image-rendered prose, diagrams or illustrations to STILL_IMAGE inspection before reading |
| AYNIK-SRC-05 | Single unnumbered novel volume; internal chapter, section and narrator structure unknown | Map actual chapters and sections before the owner sets units or tranches; no tranche boundary from memory of another edition or adaptation |
| AYNIK-SRC-06 | Repetition-through-death premise, its count, rules and ending are general-knowledge expectations only | Iteration-placement record from the text before iteration-tagged states; narrated counts recorded as the narrator's statement; memory accounts kept apart from depicted events |
| AYNIK-SRC-07 | Manga lane holds two volumes against one novel volume; adapted span, additions and reordering unknown | Adaptation-correspondence gate marking manga chapters with no novel counterpart; manga never supplies, corrects or overrides the novel; quarantine if read ahead of the novel span it adapts |
| AYNIK-SRC-08 | Live-action film and any other adaptation widely known and excluded | No name, term, event, design or ending from any adaptation; contamination check at every checkpoint |
| AYNIK-SRC-09 | Latin-script, loanword, numeral and ruby handling unverified | Verify that the inspection route preserves ruby base and reading layers, Latin script, full-width and half-width forms and emphasis before any wording or gloss claim |
| AYNIK-SRC-10 | Apparatus unclassified | Separate covers, colour inserts, illustrations, character pages, afterwords, author's notes, publisher material and previews, with spoiler horizons |
| AYNIK-SRC-11 | Repeated death, war violence, injury and any romantic framing | Explicit images and excerpts stay in the evidence plane; Git carries locators and minimal non-explicit descriptions; ages only as the text states them |
| AYNIK-SRC-12 | Translations and fan-reference material excluded | New witness and comparison scope required; contamination check at every checkpoint |
| AYNIK-SRC-13 | Text, ruby, image and Japanese inspection capability unprobed | Verify adequate Japanese TEXT with ruby, STILL_IMAGE for any illustrations and image-rendered text, and manga page and lettering inspection |
| AYNIK-SRC-14 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered spine map with chapter labels and member classes (prose, illustration, image-rendered text, apparatus), ruby preservation, layout verification, authorization and actual inspection; for the manga lane, an ordered image map with chapter labels and layout/colour verification. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| AYNIK-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-09 import records, Calibre import manifests and propagation manifests for both folders, and live folder listings |

No source lock, spine map, page map or reading exists.
