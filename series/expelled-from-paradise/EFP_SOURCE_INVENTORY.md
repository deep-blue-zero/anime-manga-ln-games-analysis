---
title: "Expelled from Paradise — source inventory"
series: expelled-from-paradise
artifact_id: EFP_SOURCE_INVENTORY
artifact_type: source_inventory
generation: EFP-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese prose-novel lanes M0 (mission.0) and R2 (2.0): import and Drive propagation metadata verified; no narrative admitted or inspected"
canonical_home: series/expelled-from-paradise/EFP_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2027-01-02 bootstrap read the 2026-12-26 Calibre import manifest and the 2026-12-26 Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and of its only subfolder, the main-series folder. The folder holds no dated Calibre import record, no audit manifest and no audit report. No EPUB was opened. The import manifest gives, for each package, the embedded title, language metadata `ja`, a count of kana characters found in the EPUB body, the byte size and a digest taken from the local source. Unlike some other imports, it records no creator field, publisher, identifier, date, ZIP CRC result or packaging-warning field. The propagation manifest states that there is one live Drive entry per expected filename and that Drive IDs and byte counts were verified, with SHA-256 values taken from the local source and copy. Those are import claims, not an inspection rerun here. The live listing shows the same two filenames in the main-series subfolder with byte sizes equal to the recorded ones.

## Two novels, two lanes

The two packages share the Japanese title element 楽園追放, which the project takes as its Japanese identifier, paired with the Drive series label "Expelled from Paradise". They are not numbered volumes of one work:

| Lane | Embedded title | Drive filename label | Package size | Kana count (import) |
|---|---|---|---|---:|
| M0 | 楽園追放 mission.0 | Expelled from Paradise - Mission.0 [Japanese] | 5.7 MB | 102,738 |
| R2 | 楽園追放2.0 楽園残響―Godspeed You― | Expelled from Paradise 2.0 - Rakuen Zankyo - Godspeed You [Japanese] | 1.1 MB | 105,095 |

The embedded titles are quoted as the import manifest gives them. The manifest writes mission.0 in lower case where the Drive filename capitalizes it, separates 2.0 from 楽園残響 with a space, and brackets Godspeed You with a dash character whose exact code point is to be verified at inspection. "Rakuen Zankyo" is the Drive's romanization of 楽園残響, without the long vowel; it is a routing label, not supplied text, and cannot establish a reading.

The import records carry no creator metadata. The only creator trace is each package's local Calibre author-folder name, which romanizes a name by the Chinese readings of its characters. For M0 it is consistent with 手代木正太郎, and for R2 with 大樹連司, the authors general knowledge, not checked here, names for these books. Those folder names are import artifacts, never name readings and never creator metadata; authorship, readings and any illustrator are recorded only from inspected apparatus or a separately admitted bibliographic source. On that general-knowledge basis the two novels have different authors, so each is a separate lane with its own narrating voice, conventions and horizon, not a continuation of the other's prose.

The packages carry no numbering, dates or series listing in the supplied records. The titles' "mission.0" and "2.0" suggest that M0 is set before something and R2 after it; that is paratext, not a finding. Publication order, story chronology and each novel's relation to the other are unverified. The import lists R2 before M0; that is a listing order, not evidence of either.

Media is recorded as NOVEL, the value that matches the Drive category "Novels". The supplied records name no publisher, label or imprint, so whether either book appeared under a light-novel label is unverified; if inspected apparatus shows one, the descriptor is revised through a routing change. Both kana counts indicate substantial Japanese prose in each package. M0's package is about five times the size of R2's with a similar kana count, which suggests more image resources in M0; whether either contains illustrations beyond a cover, image-rendered text, a colophon, an afterword or other apparatus is unverified.

## Premise as an expectation

The title and package metadata say nothing about the story. General knowledge, not checked here, associates the title 楽園追放 with a 2014 Japanese animated film, and describes a science-fiction setting in which much of humanity lives as data in a virtual society, set against a ruined physical Earth, with questions of embodiment, artificial intelligence and selfhood. The same knowledge describes the two novels as tie-in works, one set before the film and one after it. That description is the expectation the method and ledgers are prepared for, not a finding. What the setting is, who lives where and in what form, whether any person or machine is what it seems, what each novel presupposes from outside itself, and how the two novels relate are unknown until the text is inspected. The title's wording, "expulsion from paradise", carries an allusion to the Genesis expulsion from Eden; whether and how the text takes it up is an open question, not a theme.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| EFP-M0-JP-W01 | M0 | M0 (single unnumbered novel) | Japanese prose-novel EPUB | LISTED | NONE / NONE |
| EFP-R2-JP-W01 | R2 | R2 (single unnumbered novel) | Japanese prose-novel EPUB | LISTED | NONE / NONE |

The unit labels name the single package in each lane; they are not volume numbers in the packages. Whether other novels, short stories, manga, guidebooks or other works in the same franchise exist outside the supplied set was not checked. Two supplied novels are not a claim about the franchise's extent.

## Excluded and related material

The animated film that general knowledge associates with the title is not supplied and is excluded. Because it is the franchise's best-known work and, by the same general knowledge, the event both novels surround, it is the most likely source of contamination: its characters, designs, voices, dialogue, terminology, setting rules and resolution. Any other adaptation, manga, translation, other edition, magazine publication, audiobook, guidebook, interview, production material, wiki, review or outside synopsis is also excluded. Remembered content from any of these cannot fill or "correct" novel evidence, and cannot supply an event, person, term or rule that a novel presupposes but does not state. Each would need a new witness row and an explicit comparison scope. That risk is disclosed and tested at every unit and checkpoint.

Neither novel is a supplement to the other. One cannot supply missing scenes, wording, rules or states to the other, correct the other's evidence or resolve the other's ambiguity (see the architecture's cross-lane continuity gate).

A commentary (解説), afterword or author's note inside a package, if present, is paratext with its own horizon, not an outside source.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| EFP-SRC-01 | Two packages listed, content unreviewed | No narrative or completeness claim |
| EFP-SRC-02 | Immutable witness binding, spine order and chapter maps pending | Bind each alias, actual spine order and section crosswalk |
| EFP-SRC-03 | Creator, publisher, label, date and identifier absent from the supplied records; authorship known only from general knowledge and import folder names | Record authorship, illustrator, publisher and label only from inspected apparatus; revise media through the descriptor if a light-novel label is shown |
| EFP-SRC-04 | Publication order, story chronology and the two novels' relation to each other and to the unsupplied film unverified; lane order rests on the titles' numbering only | Verify from inspected apparatus and text; record any change to the default order as an owner decision before admission |
| EFP-SRC-05 | Premise, genre and setting known only from general knowledge and the title's wording | First-unit architecture review confirms, revises or retires the setting-dependent homes |
| EFP-SRC-06 | Layout, illustrations and image-rendered text unverified; M0's larger package unexplained | Classify spine members and resources; route any image-rendered prose and illustrations to STILL_IMAGE inspection |
| EFP-SRC-07 | Paratext unclassified | Separate covers, title pages, tables of contents, epigraphs, illustrations, afterwords, commentaries, publisher material and previews, with spoiler horizons |
| EFP-SRC-08 | Ruby, Latin-script and katakana terms, dashes and exact code points in the extraction route unverified | Verify the route preserves ruby, script choice and exact code points before any wording claim |
| EFP-SRC-09 | Characters' ages, and any distinction the text draws between a mind's age and a body's, unverified | Record ages only as the text states them; apply the method's age and sensitive-content framing gate |
| EFP-SRC-10 | Film, other adaptations, translations, other editions and outside summaries excluded | New witness and comparison scope required; contamination and presupposition check at every checkpoint |
| EFP-SRC-11 | Japanese text inspection capability unprobed | Verify adequate TEXT access with ruby, plus STILL_IMAGE for images |
| EFP-SRC-12 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, verified order position, ordered spine and section map, layout and image classification, paratext classification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| EFP-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-26 import manifest, 2026-12-26 propagation manifest and live folder listings |

No source lock, spine map or reading exists.
