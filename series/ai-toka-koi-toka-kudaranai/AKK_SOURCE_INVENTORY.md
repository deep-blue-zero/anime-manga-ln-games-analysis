---
title: "Ai toka Koi toka, Kudaranai — source inventory"
series: ai-toka-koi-toka-kudaranai
artifact_id: AKK_SOURCE_INVENTORY
artifact_type: source_inventory
generation: AKK-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese light-novel volumes 01-03 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/ai-toka-koi-toka-kudaranai/AKK_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The 2027-01-02 bootstrap read the 2026-12-26 Calibre import manifest and the 2026-12-26 Drive propagation manifest in the series' primary-source folder, and the live listing of that folder and its one subfolder (main series). No dated Calibre import record, audit manifest or audit report is present in the folder. No EPUB was opened. The import manifest records, for each package, a Calibre library id, the package title, Japanese language metadata, a count of kana characters found in the EPUB body, a byte size, a SHA-256 digest and a local copy status of `copied`. The propagation manifest states that there is one live Drive entry per expected filename and that Drive IDs and byte counts were verified, with SHA-256 values taken from the local source and copy. Those are import claims, not a narrative inspection rerun here. The live listing shows the same three filenames in the main-series subfolder with byte sizes equal to the recorded ones, and nothing else beyond the two manifests.

## Main series

Three Japanese EPUBs, language metadata `ja`, filed by the import under the category "Novels" and the subfolder "Main Series":

- Volume 1's package title is 愛とか恋とか、くだらない。 with no numeral.
- Volumes 2 and 3 append a space and a full-width numeral: 愛とか恋とか、くだらない。 ２ and 愛とか恋とか、くだらない。 ３.
- No package title carries a subtitle.

The manifests have no creator, illustrator, publisher, label, imprint, identifier or date fields. The only creator trace is the Calibre author folder named in each package's recorded source location, `Yun Que Tang`. Calibre builds those folder names by transliterating metadata into Latin letters; the same transliteration renders the title's 恋 as `Lian` and its closing 。 as an underscore, so the folder name reflects a machine reading of the author field rather than the author's own romanization. It is consistent with an original-script author field of 雲雀湯, but that form is an inference from the transliteration, not recorded metadata, and no role is stated. Author, illustrator, label and dates are recorded only from inspected apparatus or a separately admitted bibliographic source.

The import category "Novels" does not distinguish light novels from general fiction. The routing descriptor's `LIGHT_NOVEL` value rests on the title's form, the Calibre category and the volume structure, and is confirmed or corrected from inspected apparatus (label, illustrations, afterword).

The kana counts recorded for the EPUB bodies are 72,224 (volume 1), 77,806 and 74,936 (volume 3). They are an import-tool count, not a page, word or character count of the prose, and they are consistent with substantial Japanese prose in each package. Package sizes are 9,142,391, 8,562,673 and 8,775,863 bytes, which suggests embedded images such as a cover and illustrations; the manifests record no image count. Whether any prose is rendered as images, what apparatus each package holds, and whether the supplied files reproduce a print edition (pagination, chapter breaks, illustrations, apparatus or revisions) are **not** verified.

The title is paratext and is recorded as metadata only: it sets 愛 and 恋 (two words for love) side by side with とか (things like) and dismisses them as くだらない (trivial, not worth bothering with), closed with a full stop. No general-knowledge account of the story's premise, people or setting is relied on. Ages of all persons are unknown.

## Witness rows

| Source alias | Lane | Unit | Witness class | Present | Admitted / inspected |
|---|---|---|---|---|---|
| AKK-JP-V01-W01 | Main | V01 | Japanese light-novel EPUB; package title without numeral | LISTED | NONE / NONE |
| AKK-JP-V02-W01 | Main | V02 | Japanese light-novel EPUB | LISTED | NONE / NONE |
| AKK-JP-V03-W01 | Main | V03 | Japanese light-novel EPUB | LISTED | NONE / NONE |

Volume 3 is the latest supplied volume, not a claim that the series is complete. Whether later volumes, short-story collections or extras exist outside the supplied set was not checked.

## Excluded and related material

Any anime, manga, drama CD or other adaptation, English or other translations, web or serialized precursors, other print or digital editions, retailer and publisher descriptions, cover blurbs, reviews, interviews, fan reference sites and the creators' other works are not supplied and are excluded. None was checked for existence. Outside synopses and romance-genre expectation are the most likely contamination: a remembered premise, character list or outcome cannot fill or "correct" the text. Each excluded item would need a new witness row and an explicit comparison scope. That risk is disclosed and tested at each unit and checkpoint.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| AKK-SRC-01 | Three packages listed, content unreviewed | No narrative or completeness claim |
| AKK-SRC-02 | Immutable witness binding, spine order and chapter maps pending | Bind each alias, actual spine order and chapter/interlude crosswalk |
| AKK-SRC-03 | Creator, illustrator, label, imprint and dates absent from the manifests; only a transliterated Calibre folder name survives | Record credits, roles, imprint, dates and relation to print editions only from inspected apparatus or a separately admitted bibliographic source |
| AKK-SRC-04 | Volume 1's package title lacks a numeral | Confirm the unit's position from its own apparatus at first inspection |
| AKK-SRC-05 | Light-novel classification rests on the title's form and the import category | Confirm or correct from inspected label, illustrations and afterword; correct the descriptor through a routed change if wrong |
| AKK-SRC-06 | Image counts not recorded; image-rendered prose not expected but unverified | Classify every spine member; route any image-rendered prose to STILL_IMAGE inspection before reading |
| AKK-SRC-07 | Story time, cast and premise unknown; title cues are hypotheses | Record each unit's story time and principal agents from its text; premise records confirm, revise or retire each title cue |
| AKK-SRC-08 | Ages of all persons unknown | Every age UNVERIFIED until stated in the text; an UNVERIFIED age is handled as a minor under the method's age, consent and sensitive-framing gate |
| AKK-SRC-09 | Sensitive-framing handling | Framing level only; no quotation or elaboration; explicit excerpts and images stay in the evidence plane; every instance flagged for the owner |
| AKK-SRC-10 | Ruby and typography handling unverified | Verify that the inspection route preserves ruby base and reading layers, emphasis marks and bracket types before any wording or gloss claim |
| AKK-SRC-11 | Apparatus unclassified | Separate covers, colour inserts, illustrations, character pages, afterwords, bonus pieces, publisher material and previews, with spoiler horizons |
| AKK-SRC-12 | Adaptation, translation and outside-synopsis material excluded | New witness and comparison scope required; contamination check at every checkpoint |
| AKK-SRC-13 | Text, ruby, image and Japanese inspection capability unprobed | Verify adequate Japanese TEXT with ruby and STILL_IMAGE for illustrations and any image-rendered text |
| AKK-SRC-14 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered spine map with chapter labels and member classes (prose, illustration, image-rendered text, apparatus, bonus), ruby preservation, layout verification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| AKK-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-26 Calibre import manifest and Drive propagation manifest, and live folder and subfolder listings |

No source lock, spine map or reading exists.
