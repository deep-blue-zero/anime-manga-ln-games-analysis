---
title: "Shimoneta — source inventory"
series: shimoneta
artifact_id: SHN_SOURCE_INVENTORY
artifact_type: source_inventory
generation: SHN-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese light-novel volumes 01-11 (volume 09 in two packages) and the EX volume metadata verified; no narrative admission or inspection"
canonical_home: series/shimoneta/SHN_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The work is supplied in one primary-source folder with three subfolders: a main-series subfolder holding eleven EPUBs, a side-stories subfolder holding one, and an archives subfolder whose alternate-packages subfolder holds one. The 2027-01-02 bootstrap read the folder's 2026-12-09 audit report, the 2026-12-09 audit manifest and the 2026-12-09 Drive propagation manifest, and the live listings of the folder and every subfolder. No Calibre import record or Calibre import manifest is present. No EPUB was opened.

The audit manifest reports, for each package, its package metadata (title, creator, language, identifiers, publisher, date), byte size, a SHA-256 of the source bytes, a SHA-256 of the whitespace-normalized reading-order text, a reading-order character count, a kana count, an image count, a spine image count, packaging warnings and a ZIP CRC result. The audit report states that all files passed ZIP CRC, package-resource and spine checks, that Japanese prose was sampled in every book and is extractable from the reading order, that file hashes were rechecked after filing, and that six packages carry ZIP mimetype placement or compression warnings. The propagation manifest states that local SHA-256 values were verified and that Drive copies were verified by unique filename, parent folder and byte size. Those are import claims, not an inspection rerun here; this bootstrap read no prose. The live listings show the same thirteen filenames in the recorded subfolders with byte sizes equal to the recorded ones. The audit report also links to a publisher listing for volume 11; the link was not followed.

## Numbered lane

Twelve Japanese EPUBs representing volumes 1–11, language metadata `ja`, creator metadata 赤城大空 on every package with no role stated:

- **Volume 1.** Package title ガガガ文庫 下ネタという概念が存在しない退屈な世界（イラスト完全版）: the label name ガガガ文庫, the series title and the designation イラスト完全版 (fully illustrated edition) in full-width parentheses, with no numeral. Publisher metadata 小学館. Identifiers are two UUIDs and a ten-character alphanumeric string whose issuer was not checked. Date metadata 2012-07-22T14:00:00+00:00. It is the only package with a usable date.
- **Volumes 2–11.** Publisher metadata 株式会社小学館. Numerals vary in width and spacing: volumes 2–5, 7 and 8 append a full-width numeral with no space (…世界２); volume 6 uses a full-width space and a full-width numeral (…世界　６); volume 9's main-series package uses a half-width space and a full-width numeral (…世界 ９); volume 10 a half-width space and half-width digits (…世界 10); volume 11 a full-width space and half-width digits (…世界　11). No package carries a subtitle. Volumes 9 (main-series package) and 10 each repeat one UUID identifier twice and carry the date value 0101-01-01T00:00:00+00:00, which is a placeholder, not a date; the other packages carry one UUID identifier and no date.
- **Volume 9, second package.** The alternate-packages subfolder holds a second volume 9 package, title 下ネタという概念が存在しない退屈な世界　９ (full-width space), its own UUID, no date, publisher 株式会社小学館. The audit reports the same reading-order character and kana counts, the same image and spine image counts, and an identical whitespace-normalized reading-order text digest as the main-series package, with different source bytes and size. The audit treats the main-series package, which has conventional mimetype placement, as the main copy. This inventory binds it as `SHN-JP-V09-W01` and the alternate as the comparison witness `SHN-JP-V09-W02`. Whether the two differ in apparatus, images, markup or anything the normalized text digest does not capture is unverified.

The audit manifest also preserves each package's original import filename. For five packages those filenames carry a year (2012 for volume 1, 2014 for volumes 6 and 7, 2015 for volumes 9 and 10), and for volumes 7, 9 (main-series package) and 10 an ISBN-13 string (9784094515114, 9784094515558 and 9784094515725) and a reference to the label. These are filename data, not package metadata, and were not checked against any bibliographic source. Twelve of the thirteen original filenames also name an outside download archive; the manifests record no access terms.

On 2027-01-02 the owner answered SHN-SRC-15 in these words: "I own them." That statement is recorded here exactly as given (event SHN-SRC-E02). It does not say which edition or format is owned, nor how these particular files were obtained; both are recorded as unstated. It is the owner's answer to the source-domain question that SHN-SRC-15 left to the owner, so SHN-SRC-15 is recorded as satisfied. The filename record in the paragraph above is unchanged and is kept as provenance. This update verified no licence, purchase record or match between an owned edition and the supplied packages, and the statement is not binding, witness comparison, admission, inspection or run authorization. Edition, label, date and relation-to-print questions stay with SHN-SRC-03 and SHN-SRC-04, to be settled from inspected apparatus or a separately admitted bibliographic source. No EPUB was opened for this update.

General knowledge, not checked here, holds that 赤城大空 is the author, that a separately credited illustrator provides the illustrations, that the series appeared in Shogakukan's ガガガ文庫 label, and that it was adapted for television. None of this beyond volume 1's title and the publisher field is package metadata. Roles, illustration credit, publication dates and relation to print editions are recorded only from inspected apparatus or a separately admitted bibliographic source, and the adaptation is excluded.

The title is paratext and is recorded as metadata only: 下ネタ (crude or sexual humour), という概念が存在しない (in which the concept does not exist), 退屈な世界 (a boring world). None of this has been checked against the text.

Reading-order character counts range from 116,913 (volume 7) to 171,818 (volume 2), consistent with prose volumes of ordinary light-novel length. Image and spine image counts are 18 and 33 for volume 1, between 16 and 20 images for volumes 2, 3 and 7–11, and much higher for volumes 4 (48 and 103), 5 (41 and 90) and 6 (50 and 88). The manifest does not define the two counts; spine image count is read here as image occurrences in the reading order. Whether volumes 4–6 carry comic pages, bonus sections, image-rendered text or denser illustration, whether any prose is rendered as images, what apparatus each package holds, and whether the supplied files reproduce a print edition (pagination, chapter breaks, illustrations, apparatus or revisions) are **not** verified.

General knowledge, not checked here, describes a near-future Japan under a public-morals law that bans crude or obscene expression, enforced through monitoring, a school setting, and a group that resists the ban. The title's wording is consistent with part of this. These are expectations to confirm or retire at the first authorized inspection, not findings. No character, age or event is recorded here.

## EX lane

One Japanese EPUB filed in the side-stories subfolder, package title 下ネタという概念が存在しない退屈な世界○EX, language `ja`, creator 赤城大空, publisher 株式会社小学館, one UUID identifier, no date. Reading-order characters 136,819, images 20, spine images 27. The ○ between the series title and EX may be a masking character, a separator or a design element; that is unverified. Its form (single narrative, collection, companion material or mix), release position and story position are unknown until its own text and apparatus are inspected.

## Witness rows

| Source alias | Lane | Unit | Witness class | Reading-order chars | Images / spine images | Packaging warnings | Present | Admitted / inspected |
|---|---|---|---|---:|---|---|---|---|
| SHN-JP-V01-W01 | LN | V01 | Japanese light-novel EPUB; label name and fully illustrated edition designation, no numeral | 142,231 | 18 / 33 | none | LISTED | NONE / NONE |
| SHN-JP-V02-W01 | LN | V02 | Japanese light-novel EPUB | 171,818 | 16 / 16 | mimetype not first; mimetype compressed | LISTED | NONE / NONE |
| SHN-JP-V03-W01 | LN | V03 | Japanese light-novel EPUB | 138,854 | 17 / 17 | none | LISTED | NONE / NONE |
| SHN-JP-V04-W01 | LN | V04 | Japanese light-novel EPUB; high image count | 162,956 | 48 / 103 | none | LISTED | NONE / NONE |
| SHN-JP-V05-W01 | LN | V05 | Japanese light-novel EPUB; high image count | 133,450 | 41 / 90 | none | LISTED | NONE / NONE |
| SHN-JP-V06-W01 | LN | V06 | Japanese light-novel EPUB; high image count | 137,499 | 50 / 88 | none | LISTED | NONE / NONE |
| SHN-JP-V07-W01 | LN | V07 | Japanese light-novel EPUB | 116,913 | 17 / 19 | mimetype not first | LISTED | NONE / NONE |
| SHN-JP-V08-W01 | LN | V08 | Japanese light-novel EPUB | 120,082 | 20 / 23 | mimetype not first; mimetype compressed | LISTED | NONE / NONE |
| SHN-JP-V09-W01 | LN | V09 | Japanese light-novel EPUB; main-series package, working witness | 133,550 | 16 / 18 | none | LISTED | NONE / NONE |
| SHN-JP-V09-W02 | LN | V09 | Japanese light-novel EPUB; alternate package, comparison witness only | 133,550 | 16 / 18 | mimetype not first | LISTED | NONE / NONE |
| SHN-JP-V10-W01 | LN | V10 | Japanese light-novel EPUB | 155,010 | 20 / 44 | none | LISTED | NONE / NONE |
| SHN-JP-V11-W01 | LN | V11 | Japanese light-novel EPUB | 161,018 | 20 / 24 | mimetype not first; mimetype compressed | LISTED | NONE / NONE |
| SHN-EX-JP-W01 | LN-EX | EX | Japanese EPUB filed as side story; form unverified | 136,819 | 20 / 27 | mimetype not first; mimetype compressed | LISTED | NONE / NONE |

Volume 11 is the latest supplied numbered volume. Whether the series ends there, and whether further volumes, short-story collections or extras exist outside the supplied set, was not checked. The EX volume's release position, story position and form are unknown.

## Excluded and related material

The television anime, its performances, music and staging are not supplied and are excluded. Remembered anime events, names, casting and ending cannot fill or "correct" novel evidence. Any manga or other adaptation, fan reference sites, wikis and their character lists, glossaries, chronologies and English terminology are excluded for the same reason. English or other translations, web material, other print or digital editions and the creator's other works are also excluded. Each would need a new witness row and an explicit comparison scope. That risk is disclosed and tested at each unit and checkpoint.

The EX volume is a separate lane, not a supplement to the numbered volumes. It cannot supply missing numbered-volume scenes, wording, rules or states before its placement is accepted (see the architecture's EX placement gate). The volume 9 comparison witness is not a second unit and supplies no story evidence of its own.

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| SHN-SRC-01 | Thirteen packages (twelve works) listed, content unreviewed | No narrative or completeness claim |
| SHN-SRC-02 | Immutable witness binding, spine order and chapter maps pending | Bind each alias, actual spine order and chapter/interlude crosswalk |
| SHN-SRC-03 | Creator roles, illustrator and most dates absent from package records; label named only in volume 1's title; publisher spelling differs on volume 1; ISBN, year and label strings appear only in some original filenames; placeholder dates on two packages | Record roles, label, dates, illustration credit and relation to print editions only from inspected apparatus or a separately admitted bibliographic source |
| SHN-SRC-04 | Volume 1's title lacks a numeral and carries a fully illustrated edition designation | Confirm the unit's position from its own apparatus; record the edition designation as a witness fact and do not assume its text matches another edition |
| SHN-SRC-05 | Volume 9 supplied twice; import audit reports identical normalized reading-order text | Witness-comparison record confirming W01 as working witness; W02 differences recorded as witness facts only |
| SHN-SRC-06 | Volumes 4–6 report far higher image counts; volume 1 reports more spine images than images; image-rendered prose unverified | Classify every spine member; route any image-rendered narrative to STILL_IMAGE inspection before reading |
| SHN-SRC-07 | Six packages carry ZIP mimetype placement or compression warnings; all passed CRC | Packaging facts, not content; confirm the inspection route reads each package completely |
| SHN-SRC-08 | Story time of every unit unverified | Record each unit's story time and principal agents from its text; other-time placement record before such material joins present-time states |
| SHN-SRC-09 | EX form, release position and story position unknown; ○ in its title unclassified | Component classification and EX placement gate before any merged claim; separate horizon and quarantine |
| SHN-SRC-10 | Ruby, masking-character and typography handling unverified; coined and substitute terms expected | Verify that the inspection route preserves ruby base and reading layers, masking characters, emphasis marks and bracket types before any wording or gloss claim |
| SHN-SRC-11 | Apparatus unclassified | Separate covers, colour inserts, illustrations, any comic pages, character pages, afterwords, bonus and publisher material, with spoiler horizons |
| SHN-SRC-12 | Every character's age unverified; the work may present minors in sexually or romantically framed situations | Minor-protection gate: ages only as the text states them; framing category, participants, function, consequence and locator only; no quotation or description; every flag reported to the owner |
| SHN-SRC-13 | Other sensitive framing handling | Explicit images and excerpts stay in the evidence plane; Git carries locators and minimal non-explicit descriptions |
| SHN-SRC-14 | Anime, other adaptations, translations and fan-reference material excluded | New witness and comparison scope required; contamination check at every checkpoint |
| SHN-SRC-15 | SATISFIED 2027-01-02 by the owner's statement "I own them." (event SHN-SRC-E02); edition or format owned and how these files were obtained unstated. Bootstrap state, kept: acquisition route recorded only in original import filenames; access terms not recorded; not assessed by the bootstrap and left to the owner to settle before admission | Owner's statement recorded as given, not verified: no licence, purchase record or edition match checked; filename provenance record unchanged; not binding, witness comparison, admission or run authorization; edition questions stay with SHN-SRC-03 and SHN-SRC-04 |
| SHN-SRC-16 | Text, ruby, masking-character, image and Japanese inspection capability unprobed | Verify adequate Japanese TEXT with ruby and masking characters and STILL_IMAGE for illustrations and any image-rendered text |
| SHN-SRC-17 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered spine map with chapter labels and member classes (prose, illustration, comic page, image-rendered text, apparatus, bonus), ruby and masking-character preservation, layout verification, authorization and actual inspection. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| SHN-SRC-E01 | 2027-01-02 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-12-09 audit report, audit manifest and Drive propagation manifest, and live folder and subfolder listings |
| SHN-SRC-E02 | 2027-01-02 | SHN-SRC-15: acquisition route recorded only in original import filenames, access terms not recorded, owner's view pending → SATISFIED by the owner's statement "I own them."; edition or format owned and how these files were obtained unstated; filename provenance record unchanged; witnesses stay LISTED, nothing admitted or inspected | Owner's own statement of 2027-01-02 in answer to SHN-SRC-15, recorded the same day; no licence, purchase record or edition match verified; no EPUB opened |

No source lock, spine map, page map or reading exists.
