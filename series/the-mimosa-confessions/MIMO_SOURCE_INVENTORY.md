---
title: "The Mimosa Confessions — source inventory"
series: the-mimosa-confessions
artifact_id: MIMO_SOURCE_INVENTORY
artifact_type: source_inventory
generation: MIMO-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese light-novel volumes 01-05 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/the-mimosa-confessions/MIMO_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2027-01-02 bootstrap read the 2026-12-26 Calibre import manifest and the 2026-12-26 Drive propagation manifest in the series' primary-source folder, and the live listings of that folder and its only subfolder, `Main Series`. The folder holds no dated Calibre import record, no audit manifest and no audit report. No EPUB was opened. The import manifest reports, for each package, Japanese language metadata, a count of Japanese kana found in the package body and a local SHA-256 digest; the propagation manifest states that it verified one live Drive entry per expected filename with matching Drive IDs and byte counts, the digests being local source and copy hashes. Those are import claims, not a narrative inspection rerun here. The live listing shows the same five EPUB filenames in the recorded subfolder with byte sizes equal to the recorded ones.

One lane is present:

- **Main series** — ミモザの告白 volumes 1–5, Japanese EPUBs filed by the import under the category "Novels". The package titles are ミモザの告白 for volume 1 and ミモザの告白 ２, ３, ４ and ５ for volumes 2–5, the volume numbers written with full-width digits. Language metadata `ja` on every package. The kana counts run from about 84,000 to about 114,000 per package, an import-side signal of Japanese body text, not a measure of length or completeness. The packages are about 6.1 to 8.6 MB.

The import manifest has no creator, illustrator, publisher, label, identifier or date field. The only creator trace is the local library folder name, which romanizes the author's name by Chinese readings of its characters; that is an import artifact, never a name reading and never evidence for how a name is read. The English title "The Mimosa Confessions" is the import's and the Drive folder's filing label, not a package title. The package sizes suggest mostly reflowable text with some images, but whether the packages contain illustrations, image-rendered text or apparatus, and whether they reproduce a print edition, is unverified.

General knowledge, not checked here, attributes the novel to 八目迷 with illustrations by くっか, published in 小学館's ガガガ文庫 label. None of this is package metadata. Authorship, illustration credit, label, dates and edition are recorded only from inspected apparatus (colophon, credits, afterwords) or a separately admitted bibliographic source.

## Premise and title as expectations

The package titles say nothing about the story beyond the title itself. General knowledge, not checked here, describes a youth drama among high-school students in which the narrator's childhood friend begins to present differently in gender from how others had known them, and follows how the narrator, classmates, families and school respond. That description is the expectation the [method](MIMO_ANALYTICAL_METHOD.md) and ledgers are prepared for, not a finding. Who the narrator is, who the friend is, what changes, what each person says about it, who knows what, and how others respond are unknown until the text is inspected. The people's ages are UNVERIFIED; a school setting, if confirmed, establishes school years only as the text states them.

The title's two cues are hypotheses. ミモザ names a flower, commonly the acacia in Japanese usage; whether it is a motif, an object, a place, a name or nothing the text explains is unknown, and its flower-language and cultural associations are external context. 告白 can denote a disclosure, an admission or a declaration of feeling; which sense the text uses, by whom and to whom, is established only from located passages.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| MIMO-JP-V01-W01 | Main | V01 | Japanese light-novel EPUB | LISTED | NONE / NONE |
| MIMO-JP-V02-W01 | Main | V02 | Japanese light-novel EPUB | LISTED | NONE / NONE |
| MIMO-JP-V03-W01 | Main | V03 | Japanese light-novel EPUB | LISTED | NONE / NONE |
| MIMO-JP-V04-W01 | Main | V04 | Japanese light-novel EPUB | LISTED | NONE / NONE |
| MIMO-JP-V05-W01 | Main | V05 | Japanese light-novel EPUB | LISTED | NONE / NONE |

Volume 5 is the latest supplied volume, not a claim that the series is complete. Whether later volumes, short stories, bonus booklets or extras exist outside the supplied set was not checked.

## Excluded and related material

Any adaptation (none was checked for existence), translations, magazine or web serialization, store-exclusive extras not in the packages, retailer or publisher descriptions, cover blurbs, reviews, interviews and web synopses are excluded. The general-knowledge premise and the title's cues are the most likely contamination routes, followed by outside synopses and character lists and by genre expectations about school youth drama; none can fill or "correct" novel evidence. Remembered terminology from outside discussion of the work cannot replace the text's own words for identity, names or relationships. Each excluded class would need a new witness row and an explicit comparison scope. That risk is disclosed and tested at each unit and checkpoint.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| MIMO-SRC-01 | Five packages listed, content unreviewed | No narrative or completeness claim |
| MIMO-SRC-02 | Immutable witness binding, spine order and chapter maps pending | Bind each alias, actual spine order and chapter/section crosswalk |
| MIMO-SRC-03 | No creator, illustrator, publisher, label, identifier or date in the import record | Record credits, label, dates and relation to print editions only from inspected apparatus or a separately admitted bibliographic source |
| MIMO-SRC-04 | Image content and possible image-rendered text unknown | Classify every spine member; route illustrations and any image-rendered text to STILL_IMAGE inspection before reading |
| MIMO-SRC-05 | Premise, setting, people and ages are general-knowledge expectations only | First accepted reading confirms, revises or retires the premise from located evidence; ages stay UNVERIFIED until the text states them |
| MIMO-SRC-06 | Title cues ミモザ and 告白 unassessed | Enter as questions; a title claim needs located invocation records |
| MIMO-SRC-07 | Possible depiction of minors in romantic or sexual situations, and other sensitive material, unassessed | Age, consent and sensitive-framing gate in the method: framing-level records only, owner flag on each instance; excerpts stay in the evidence plane |
| MIMO-SRC-08 | Ruby, emphasis and script handling unverified | Verify that the inspection route preserves ruby base and reading layers and emphasis before any wording or gloss claim |
| MIMO-SRC-09 | Apparatus unclassified | Separate covers, colour inserts, frontispieces, illustrations, character pages, afterwords, publisher material and previews, with spoiler horizons |
| MIMO-SRC-10 | Adaptation/translation/serialization/synopsis excluded | New witness and comparison scope required; contamination check at every checkpoint |
| MIMO-SRC-11 | Text, ruby, image and Japanese inspection capability unprobed | Verify adequate Japanese TEXT with ruby and STILL_IMAGE for illustrations and image-rendered text |
| MIMO-SRC-12 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered spine map with chapter labels and member classes (prose, illustration, image-rendered text, apparatus), ruby preservation, layout verification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| MIMO-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-26 Calibre import manifest, 2026-12-26 propagation manifest and live folder listings |

No source lock, spine map or reading exists.
