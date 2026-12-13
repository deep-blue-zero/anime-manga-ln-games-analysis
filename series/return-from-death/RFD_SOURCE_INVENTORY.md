---
title: "Return from Death — source inventory"
series: return-from-death
artifact_id: RFD_SOURCE_INVENTORY
artifact_type: source_inventory
generation: RFD-G1
version: "1.0"
status: canonical
authority_scope: "Bibliographic/witness controls and source gaps only"
source_boundary: "Japanese novel volumes 01-03 and manga-adaptation volumes 01-07 metadata verified; no narrative admission or inspection"
canonical_home: series/return-from-death/RFD_SOURCE_INVENTORY.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Source inventory

The series' primary-source folder holds two collection folders, one for the light novel and one for the manga, each with a main-series subfolder. The 2026-12-11 bootstrap read, for each collection folder, the 2026-11-17 Calibre import record, the Calibre import manifest and the Drive propagation manifest, and the live listings of the series folder, both collection folders and both main-series subfolders. No other subfolder exists, and no audit manifest or audit report is present. No EPUB was opened. The import manifests report, for each package, Japanese language metadata, a passed ZIP CRC test, passed manifest resources, no packaging warnings and image counts, with digests taken from the local files. The propagation manifests, both marked verified, state that each EPUB and supporting file was listed once by its expected name in the target folder and that byte sizes matched the audited local files. Those are import claims, not a narrative inspection rerun here. The live listings show the same ten EPUB filenames in the recorded subfolders with byte sizes equal to the recorded ones.

## One work in two media

Both lanes carry the same Japanese work title, 死に戻りの魔法学校生活を、元恋人とプロローグから（※ただし好感度はゼロ）, and share the creator name 六つ花えいこ and the name 秋鹿ユギリ. The manga packages add a third creator name. The folder therefore holds one work supplied as a light novel and as a manga adaptation, not separate works, and both lanes are in scope.

The two import records use different English routing labels: "Return from Death" for the novel, which is also the series folder's name, and "Re-Living My Life with a Boyfriend Who Doesn't Remember Me" for the manga. The manga's propagation manifest names the series folder "Return from Death". Neither label is a supplied translation, and neither establishes story facts, names or genders.

## Novel lane

Three Japanese EPUBs, language metadata `ja`, every package with a UUID identifier, no ISBN and no publication date. The titles read 死に戻りの魔法学校生活を、元恋人とプロローグから（※ただし好感度はゼロ） followed by a full-width space, the volume number 1, 2 or 3 and 【電子書店共通特典SS付】 (a bonus short story common to e-book stores included). Creator metadata lists 六つ花えいこ and 秋鹿ユギリ on every volume, without roles. Publisher metadata reads アース・スター エンターテイメント on every volume. No package records a label or imprint. General knowledge, not checked here, holds that the second creator is the illustrator; illustration authorship and imprint are recorded only from inspected apparatus or a separately admitted bibliographic source.

The import manifest reports two image figures per package: 28 images and 48 spine images (volume 1), 32 and 72 (volume 2), 37 and 81 (volume 3). Why the spine figure exceeds the image figure, for example repeated use of one image across spine members or image-only pages, is **not** verified, and neither is whether any prose or the bonus story is rendered as images. Whether the supplied files reproduce a print edition (pagination, chapter breaks, illustrations, apparatus or revisions) has not been verified either.

## Manga lane

Seven Japanese EPUBs, filed as volumes 01–07 of the manga, language metadata `ja`, UUID identifiers, no ISBN and no date. The titles read 死に戻りの魔法学校生活を、元恋人とプロローグから, a space, the volume number in full-width digits, a full-width space and （※ただし好感度はゼロ）; volume 1's title adds 【電子限定特典付き】 (a digital-exclusive bonus included). Creator metadata lists 白川　蟻ん, 六つ花　えいこ and 秋鹿　ユギリ (with full-width spaces) on every volume, without roles; volume 1 alone adds アース・スターノベル, which reads as a label name rather than a person. Publisher metadata reads 株式会社ＫＡＤＯＫＡＷＡ on every volume, which differs from the novel's publisher metadata; the relation between the two publishers was not checked. Image counts, with spine counts equal, are 171, 187, 171, 171, 179, 171 and 163. These suggest fixed-layout comic volumes, but page completeness, apparatus, colour pages and reading order are unverified.

Seven manga volumes against three supplied novel volumes means the manga may run past the supplied novel span, expand it, or both. Which novel chapters each manga volume adapts, and whether further novel or manga volumes exist, was not checked.

## Title paratext

The shared title is recorded as paratext only. It names 死に戻り (returning by dying), 魔法学校生活 (life at a magic school), 元恋人 (a former lover), プロローグから (from the prologue) and the annotation （※ただし好感度はゼロ） ("note: affection is zero, however"). The manga label adds that the former lover does not remember. Together these suggest a story in which someone dies, returns to the start of a school life and meets a former lover who has no memory or regard from before. That is an expectation to confirm or retire at the first authorized inspection, not a finding; who returns, how often, and what anyone remembers are unknown.

## Witness rows

| Source alias | Lane | Unit | Witness class | Images (spine) | Present | Admitted / inspected |
|---|---|---|---|---|---|---|
| RFD-JP-V01-W01 | LN | V01 | Japanese light-novel EPUB, bonus-story title | 28 (48) | LISTED | NONE / NONE |
| RFD-JP-V02-W01 | LN | V02 | Japanese light-novel EPUB, bonus-story title | 32 (72) | LISTED | NONE / NONE |
| RFD-JP-V03-W01 | LN | V03 | Japanese light-novel EPUB, bonus-story title | 37 (81) | LISTED | NONE / NONE |
| RFD-MG-JP-V01-W01 | MG | MG-V01 | Japanese manga-adaptation EPUB, digital-bonus title | 171 | LISTED | NONE / NONE |
| RFD-MG-JP-V02-W01 | MG | MG-V02 | Japanese manga-adaptation EPUB | 187 | LISTED | NONE / NONE |
| RFD-MG-JP-V03-W01 | MG | MG-V03 | Japanese manga-adaptation EPUB | 171 | LISTED | NONE / NONE |
| RFD-MG-JP-V04-W01 | MG | MG-V04 | Japanese manga-adaptation EPUB | 171 | LISTED | NONE / NONE |
| RFD-MG-JP-V05-W01 | MG | MG-V05 | Japanese manga-adaptation EPUB | 179 | LISTED | NONE / NONE |
| RFD-MG-JP-V06-W01 | MG | MG-V06 | Japanese manga-adaptation EPUB | 171 | LISTED | NONE / NONE |
| RFD-MG-JP-V07-W01 | MG | MG-V07 | Japanese manga-adaptation EPUB | 163 | LISTED | NONE / NONE |

Volume 3 is the latest supplied novel volume and volume 7 the latest supplied manga volume. Whether either sequence ends there, and whether further volumes, short-story collections or extras exist outside the supplied set, was not checked.

## Excluded and related material

Any anime, drama, audio or other adaptation that may exist, its performances and staging, is not supplied and is excluded. English or other translations, web or magazine serialization, other print or digital editions, and the creators' other works are also excluded. Fan reference sites, wikis and their premise summaries, character lists, timelines and English terminology are excluded. Remembered content from any of these cannot fill or "correct" novel or manga evidence. Each would need a new witness row and an explicit comparison scope. That risk is disclosed and tested at each unit and checkpoint.

The manga is a separate adaptation lane, not a supplement to the novel. It cannot supply missing novel scenes, wording, rules or states, cannot correct novel evidence, and cannot continue the novel past its supplied volumes (see the architecture's adaptation-correspondence gate).

Private source IDs, hashes, paths and receipts stay in the governed evidence plane. An authorized operator binds each alias to an actual immutable witness before use.

## Control/gap rows

| ID | Present state | Acceptance duty / consequence |
|---|---|---|
| RFD-SRC-01 | Ten packages listed, content unreviewed | No narrative or completeness claim |
| RFD-SRC-02 | Immutable witness binding, spine order and chapter maps pending | Bind each alias, actual spine order and chapter/interlude crosswalk |
| RFD-SRC-03 | Creator roles unstated; no label, imprint or date in package records; novel and manga publisher metadata differ; a label name appears as a creator on manga volume 1 | Record roles, imprint, dates, illustration credit and relation to print editions only from inspected apparatus or a separately admitted bibliographic source |
| RFD-SRC-04 | Novel spine image figures exceed image figures (48/28, 72/32, 81/37); image-rendered text possible but unverified | Classify every spine member; verify whether any prose or bonus text is rendered as images and route it to STILL_IMAGE inspection before reading |
| RFD-SRC-05 | Every novel volume titled as carrying a bonus short story; manga volume 1 titled as carrying a digital-exclusive bonus | Locate and classify bonus material separately from the main text, with its own spoiler horizon and a bonus-placement record before any merged claim |
| RFD-SRC-06 | Death-and-return premise, number of returns, who remembers and course structure are title expectations only | Record each event's course and story time from the text; course-placement record before course-tagged states; memory accounts kept apart from established events |
| RFD-SRC-07 | Manga lane holds seven volumes against three novel volumes; adapted novel span unknown; possible manga-only span | Adaptation-correspondence gate marking chapters with no supplied novel counterpart; manga never extends the novel; quarantine if read ahead of the novel span it adapts |
| RFD-SRC-08 | Two English routing labels differ; neither is a translation | No wording, name, gender or story fact from either label |
| RFD-SRC-09 | Ruby and typography handling unverified; title uses an annotation mark and note-form brackets | Verify that the inspection route preserves ruby base and reading layers, emphasis marks and bracket types before any wording or gloss claim |
| RFD-SRC-10 | Apparatus unclassified | Separate covers, colour inserts, illustrations, character pages, afterwords, bonus and publisher material, with spoiler horizons |
| RFD-SRC-11 | Death, violence and romantic or sexual framing handling | Explicit images and excerpts stay in the evidence plane; Git carries locators and minimal non-explicit descriptions; ages only as the text states them |
| RFD-SRC-12 | Other adaptations, translations and fan-reference material excluded | New witness and comparison scope required; contamination check at every checkpoint |
| RFD-SRC-13 | Text, ruby, image and Japanese inspection capability unprobed | Verify adequate Japanese TEXT with ruby, STILL_IMAGE for illustrations and image-rendered text, and manga page and lettering inspection |
| RFD-SRC-14 | No owner run; lock CLOSED | NONE_AWAITING_RUN_AUTHORIZATION |

## Update and history

Required witness fields: alias, lane, unit, language/edition/publisher, immutable private binding, integrity/transport, ordered spine map with chapter labels and member classes (prose, illustration, image-rendered text, apparatus, bonus), ruby preservation, layout verification, authorization and actual inspection; for the manga lane, an ordered image map with chapter labels and layout/colour verification. Progress LISTED → IDENTITY_BOUND → INSPECTION_ROUTE_VERIFIED → ADMITTED → INSPECTED_FOR_DECLARED_SCOPE requires separate evidence and authorization. PENDING/BLOCKED records the exact unresolved cause.

Append `event_id | date | witness/control | old/new_state | evidence_basis | role` before updating current cells. New bytes or editions get new aliases and preserved crosswalks.

| Event | Date | Transition | Basis |
|---|---|---|---|
| RFD-SRC-E01 | 2026-12-11 | UNRECORDED → METADATA_VERIFIED_CONTENT_UNREVIEWED | 2026-11-17 import records, Calibre import manifests and propagation manifests for both collection folders, and live folder listings |

No source lock, spine map, page map or reading exists.
