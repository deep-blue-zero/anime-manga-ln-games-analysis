---
title: "Makeine — Source register and reconnaissance"
artifact_id: MAKEINE_SOURCE_REGISTER
artifact_type: source_inventory
series: makeine
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-INITIAL
source_boundary: "NONE; bootstrap architecture and metadata reconnaissance only"
canonical_home: series/makeine/source-inventory/MAKEINE_SOURCE_REGISTER.md
created: 2026-12-01
last_updated: 2026-12-01
recommended_reasoning_class: BOUNDED_STANDARD
---

# Makeine — Source register and reconnaissance

## Current source state

**Admitted narrative units: 0. Completed source readings: 0.** This register records source availability and preparation obligations. No primary narrative, illustration, audio or video was inspected during the bootstrap, and no source hash or content-verification result is asserted as independently checked here.

Live enumeration of the owner-supplied source collection on 2026-12-01 found **26 EPUB packages**: ten numbered volumes including 8.5, SSS, two companion books, twelve standalone BOOKWALKER bonuses and one archived alternate bonus package. All enumerated folders were exhausted without a remaining continuation page. Package metadata identifies these as Japanese holdings; language and edition identity still require witness inspection.

This bootstrap assigns the logical collection alias `MAKEINE_SOURCE_COLLECTION_01` to the source folder supplied in the initiating owner instruction. No durable private alias-resolution receipt has been created or verified here. `PREPARE_NOVEL_RUN` must create or verify that receipt and the package-to-file mapping through the owner-accessible evidence route before claiming source access. The private source locations, original filenames, acquisition details, audit files and source bytes remain outside Git; the alias is not a public download or a substitute for a verified witness.

The package count is not a count of independent stories. A package may contain multiple works, a work may occur in several packages, and companion books may mix illustrations, commentary and prose. Neither availability nor a checksum establishes admission, inspection, analytical acceptance or franchise-wide completeness.

## Planned source boundary and sequence

The proposed finite prose boundary comprises the held Japanese volumes **V01–V09, V08.5, SSS and unique held BOOKWALKER narrative bonuses**. `PREPARE_NOVEL_RUN` must resolve the actual editions, constituent-story inventory, duplication, disclosure order and exact authorized run bounds before any narrative admission. The volume labels alone do not determine where SSS or a bonus belongs in a prospective reading sequence.

The anime is a later phase, after an accepted checkpoint for that finite novel boundary. Its initial proposed installment is the television anime's first season; exact episode extent, edition/cut, language tracks, source route and derivative availability remain to be verified at anime preparation. No anime files were present in this enumerated collection. This is a bounded inventory finding, not a claim that the owner lacks anime sources elsewhere.

**The manga adaptation is `EXCLUDED`.** It has no candidate or deferred lane in this project. Future novel releases, unacquired supplements and other adaptations do not automatically enter either boundary and do not prevent completing the finite admitted pass. A later expansion requires its own explicit scope and source preparation.

## Held package inventory

Keys below are stable logical package slots, not authenticated witness IDs or work-level narrative IDs. Every row is `HOLDING_LISTED`, `NOT_ADMITTED`, with direct inspection `NOT_STARTED`. Edition-qualified witnesses and constituent works receive separate identifiers during preparation. Titles are normalized descriptions of the observed package metadata, not a verified bibliographic transcription of title pages.

### Numbered prose, collection and companions

| Package key | Listed title or volume | Category | Intended disposition |
| --- | --- | --- | --- |
| MK-LN-V01 | Too Many Losing Heroines! — Volume 01, Japanese | Numbered novel package | Proposed initial prose boundary |
| MK-LN-V02 | Too Many Losing Heroines! — Volume 02, Japanese | Numbered novel package | Proposed initial prose boundary |
| MK-LN-V03 | Too Many Losing Heroines! — Volume 03, Japanese | Numbered novel package | Proposed initial prose boundary |
| MK-LN-V04 | Too Many Losing Heroines! — Volume 04, Japanese | Numbered novel package | Proposed initial prose boundary |
| MK-LN-V05 | Too Many Losing Heroines! — Volume 05, Japanese | Numbered novel package | Proposed initial prose boundary |
| MK-LN-V06 | Too Many Losing Heroines! — Volume 06, Japanese | Numbered novel package | Proposed initial prose boundary |
| MK-LN-V07 | Too Many Losing Heroines! — Volume 07, Japanese | Numbered novel package | Proposed initial prose boundary |
| MK-LN-V08 | Too Many Losing Heroines! — Volume 08, Japanese | Numbered novel package | Proposed initial prose boundary |
| MK-LN-V08_5 | Too Many Losing Heroines! — Volume 08.5, Japanese | Numbered prose package | Resolve constituent units and disclosure order at preparation |
| MK-LN-V09 | Too Many Losing Heroines! — Volume 09, Japanese | Numbered novel package | Proposed finite numbered-volume endpoint |
| MK-SS-SSS | Too Many Losing Heroines! — SSS, Japanese | Short-story collection | Work-level concordance and disclosure placement required |
| MK-REF-ARTWORKS | Too Many Losing Heroines! — Imigimuru ARTWORKS, Japanese | Illustrated companion | Classify illustrations, commentary and any embedded prose before use |
| MK-REF-ANIME-GUIDE | Too Many Losing Heroines! — Official Anime Guide, Japanese | Anime companion | Hold interpretation and production commentary until the anime-native observation freeze |

### Standalone BOOKWALKER packages

| Package key | Listed association | Category | Identity or classification work |
| --- | --- | --- | --- |
| MK-BW-V01 | Volume 01 | Retailer bonus | Identify actual work and any collected duplicate |
| MK-BW-V02 | Volume 02 | Retailer bonus | Separately issued package is present; identify actual work |
| MK-BW-V03 | Volume 03 | Retailer bonus | Identify actual work and any collected duplicate |
| MK-BW-V04 | Volume 04 | Retailer bonus | Identify actual work and any collected duplicate |
| MK-BW-V05 | Volume 05 | Retailer bonus | Compare with archived alternate; audit reports equivalent normalized text |
| MK-BW-V06 | Volume 06 | Retailer bonus | Identify actual work and any collected duplicate |
| MK-BW-V07 | Volume 07 | Retailer bonus | Audit reports the same story as MK-BW-SSS; verification pending |
| MK-BW-V08 | Volume 08 | Retailer bonus | Identify actual work and disclosure placement |
| MK-BW-V08_5 | Volume 08.5 | Retailer bonus | Identify actual work and disclosure placement |
| MK-BW-V09 | Volume 09 | Retailer bonus | Identify actual work and disclosure placement |
| MK-BW-SSS | SSS | Retailer bonus | Audit reports the same story as MK-BW-V07; verification pending |
| MK-BW-ARTWORKS | ARTWORKS | Companion-associated bonus | Classify as paratext, illustration or embedded narrative before admission |

### Retained alternate package

| Package key | Listed association | Category | Disposition |
| --- | --- | --- | --- |
| MK-BW-V05-ALT | Volume 05 BOOKWALKER bonus, archived alternate | Alternate packaging | Retain package provenance; do not count as an independent story merely because bytes or packaging differ |

## Audit provenance and limits

The following administrative records are retained with `MAKEINE_SOURCE_COLLECTION_01`, outside Git:

| Record basename | Bootstrap verification | Permitted reliance |
| --- | --- | --- |
| `AUDIT_REPORT_2026-11-30.md` | Full readable report inspected | Attribute its integrity and duplicate statements as audit-reported |
| `audit_manifest_2026-11-30.json` | Presence and metadata verified; readable content unavailable through the text fetch | No assertion that its individual hashes or mappings were checked |
| `calibre_import_manifest_2026-11-30.json` | Presence and metadata verified; readable content unavailable through the text fetch | No assertion that its individual import records were checked |
| `drive_propagation_manifest_2026-11-30.json` | Presence and metadata verified; readable content unavailable through the text fetch | No assertion that propagation identity was independently reproduced |
| `CALIBRE_IMPORT_2026-11-30.md` | Presence and metadata verified | Administrative evidence route only; content not inspected in this bootstrap |

The report states that the original 24 packages passed ZIP CRC and EPUB resource/reading-order checks, and that the two later companion imports passed resource checks and matched their Calibre hashes. These are retained audit assertions. This bootstrap neither repeated the checks nor inspected the underlying manifest hash values.

The report also identifies two duplication cases: the two volume 5 bonus packages have identical whitespace-normalized text, and the volume 7 and SSS bonus editions contain the same story according to the retailer. Preserve these as **audit-reported equivalences pending direct verification**. Different package hashes do not prove different narrative works; equality of extracted, normalized text does not by itself establish that illustrations, unextracted matter or edition-specific framing are identical.

Before a bonus is admitted, construct a constituent-work concordance against SSS and the other held packages. For each work record the source packages, exact title, author attribution where available, prose/paratext classification, edition differences, original and collected disclosure positions where verified, chosen reading witness and duplicate disposition. Retain every edition identity while counting a repeated story once as a unique narrative work. Distinct editions are not independent corroborating witnesses to a fictional event merely because both repeat it.

The preceding acquisition discussion is not a confirmed bibliography. Unverified publication dates, bonus titles, retailer exclusives, promotional narratives and availability claims from that discussion must be re-established from appropriate evidence before entering a future inventory or admission record.

## Novel source-lock contract

Before opening a prose run, bind the planned slots to real witnesses and record the following in the actual source receipt and coverage record:

1. **Witness identity:** original-language title, publisher and edition/revision where recoverable, format, logical package and work keys, byte size and per-witness SHA-256. Preserve a different file as a distinct witness until its relationship is verified. The receipt exposes only public-safe identifiers and verification results; private acquisition routes and source payloads remain external.
2. **Complete package inventory:** EPUB reading-order/spine members, actual narrative sections, bonus works, illustrations, afterwords, previews, advertisements and other matter. Verify that the usable text is complete and its order matches the witness. Text extraction or a keyword search is not a source reading.
3. **Retrievable locators:** pair human-readable volume/chapter/section labels with witness-qualified spine/member and stable anchor or paragraph/character locators. Retrieval-test load-bearing references. Reflowed ebook page numbers must never be presented as print page numbers; printed pagination requires a verified fixed-layout witness.
4. **Image access:** inventory covers, inserts and illustrations, record actual image inspection and its source position, and preserve the distinction between illustration and prose. OCR or an image filename does not establish visual inspection. An unreadable or uninspected required image remains a modality gap.
5. **Disclosure control:** record prospective order separately from publication order and story chronology. Resolve SSS and each unique bonus before admission; isolate later-volume previews, spoiler-bearing illustrations, author commentary and companion interpretation from earlier-horizon participants. Do not backdate a later-disclosed fact into a frozen observation.
6. **Authority and coverage:** separate availability, transport, integrity, verified identity, admission, inspection and acceptance. Record the exact finite run start/end and distinct work count after de-duplication, including explicit exclusions and unresolved source debt.

ARTWORKS and its bonus require component classification before use. Any embedded narrative must receive its own work identity and disclosure placement; illustrations and creator commentary retain their own evidentiary role. Holding the entire companion does not admit every component or allow it to override prose.

## Later anime and companion preparation

The accepted novel-boundary checkpoint must exist before anime analysis begins. The later preparation operation verifies the actual television source family, edition/cut, episode sequence, duration, Japanese audio and text layers, subtitle provenance, file identity and byte hashes. It also verifies clocks, track selection, extraction transformations, derivative completeness and the required inspection capabilities. No such source receipt or successful capability probe exists in this bootstrap.

An episode bundle is the synchronized derivative defined by the corpus bundle specification, not a screenshot collection. Public analysis uses stable episode/time and evidence identifiers; private media, extraction outputs and acquisition locations stay external. Anime-native observations are frozen before reconciliation with novel findings, and the Official Anime Guide is admitted only after that anime-native freeze for its separately classified production and commentary role. A known novel fact does not authenticate a visual, vocal, musical or temporal claim in the anime.

## Next preparation work

The next source operation is `PREPARE_NOVEL_RUN`: resolve the external mapping, verify the proposed prose witnesses, build the work-level concordance and source locators, establish disclosure order, and document a bounded execution configuration. The sequential lock remains CLOSED, and this bootstrap authorizes no procurement or narrative reading. Anime preparation cannot advance into analysis until the novel dependency and its own source/capability gates are satisfied.

Missing optional acquisitions do not block this finite source plan. Missing identity, completeness, access or required evidence capability for a source actually selected for the run does block that source's admission until resolved or explicitly removed from the run boundary.
