---
series: GKM
artifact_type: versioned_source_lock_and_corpus_comparison
scope: revision88_to_revision93_bounded_refresh
generation: SourceLock1.3
status: canonical
source_boundary: GAKUMAS V2 Source Lock 1.2 and Source Lock 1.3; separately versioned audiovisual and official lyric evidence
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
publication_state: "Reviewed continuing-branch projection; main authority effective only after merge"
projection_scope: "Metadata, public navigation and receipt apparatus only; accepted substantive analysis retained"
---

# Source Lock 1.3 — transcript refresh, 2026-12-05

The owner authorized inclusion of the recently collected story, event and video material on December 5. This bounded refresh admits revision 93 of `DreamGallery/Campus-adv-txts` as **GAKUMAS V2 Source Lock 1.3**. It adds 21 A1 source objects and revises ten within the existing extraction model. It does not replace historical Source Locks 1.0–1.2 or relabel their readings, audiovisual observations and release records as having used this newer evidence.

This declaration accompanies a reviewed publication transaction on the continuing `series/gakuen-idolmaster` branch. Source Lock 1.3 was admitted locally for authorized reading, and the bounded textual findings have received independent review and principal adoption. The [integration receipt](GKM_SOURCE_LOCK_13_INTEGRATION_RECEIPT_20261205.md) distinguishes that acceptance from pending distributed updates and publication. This document does not assert that the transaction has already merged. The main branch's current source frontier changes through the accepted merge and its current-state routing, while earlier locks and recording editions retain their historical authority. Admission and textual acceptance do not complete an audiovisual, character or synthesis gate.

## Exact terminal boundary

| State | Commit | Revision | Retained local archive | Archive generated UTC |
|---|---|---:|---|---|
| Historical 1.2 | `f8ff5ef7b243f2f7e3b2723def31072874539ca9` |88| `gakuen-idolmaster-transcripts-archive.pre-update-20261202` |2026-11-15T17:13:55Z|
| Current 1.3 | `38aa158b2709c0602d375b2dc3fc56f1ba8b887e` |93| `gakuen-idolmaster-transcripts-archive` |2026-12-03T04:03:43Z|

The current archive name has moved forward. The older declaration's unsuffixed route describes its historical snapshot; use the retained predecessor above to retrieve revision 88 today. The source checkout remains at 93 and has not been reset to accommodate an older review. Revisions 89, 90 and 92 intervene before 93. The terminal is the exact `Resource/` tree at the stated pin, rather than an indefinitely moving latest archive.

| Measure | Revision 88 | Revision 93 | Change |
|---|---:|---:|---:|
| Raw A1 objects |4,052|4,073|21 added; 10 revised; 4,042 unchanged|
| Raw message commands |103,374|104,136|762|
| Extracted A2 messages |103,355|104,117|762|
| Deleted or renamed objects |—|0|0|

The 21 additions contribute 6,088 raw physical lines: six idol-communication parts, eight support-story parts and seven event/introduction parts. Nine revised objects change one message each while preserving counts and speaker order. Misuzu communication 3-018 part 01 instead adds a presentation command; its 35 messages remain unchanged. The revision marker is provenance and is not an additional story object. The [31-row source delta](GKM_SOURCE_DELTA_20261205.tsv) records original names, A1 routes, old/new Git blobs, exact archive-byte hashes, lines and message counts.

## Integrity and derivative limits

| SHA-256 control | Revision 88 | Revision 93 |
|---|---|---|
| `00_context/manifest.csv` |`10ad24271fbf7d322284a8364af09ba3551635ea4e793f2046dbdb491ce2c423`|`fa2a02982a819bcc95029b5d4e62de161e9f1398af9ba2d8abd6c3e33a385222`|
| `00_context/manifest.json` |`d6d922a20cd599555d7ea687d092b92f248502ea4c8b8299f24438375a5c147e`|`f697dcf136d3484ec522206afa979f67cf7726f3cd66540fd7f7d22f84424da1`|
| Raw inventory |`3f04f275a8d18ae1d2741bcf4e0b63a1666a905a921d117779a55a7fb477a599`|`c52f8b8320c54810ead0a675b0ca4de3c707bfa366b118527c9c1ce0d1ea4a18`|
| A2 inventory |`c6ee96ed4f8da720dedbf4ba35f2a17e73b3d2a03228a952d2b565344fbb5d4b`|`4c17b6927f93cc1adef031ab9c139353c84ab046b6c59dd9424aca397d0232da`|

Both complete raw inventories bind their Git trees, using the recorded CRLF-to-LF route for textual objects and byte identity for opaque `musics.txt`. Archive hashes always describe exact local bytes. Unchanged source objects have no extraction-only changes. The same 19 inherited raw-to-A2 omissions remain in four files; A1 governs their inspection. Revision 93 has 3,853 A3 memberships covering 3,820 distinct A1 identities. Its 13 historical character bundles do not define the entire admitted corpus, and absence of a Kanae bundle does not imply absence of Kanae's A1 evidence. Use exact A1 locators for uncovered identities. Historical thirteen-character Phase 3 accounting remains unchanged.

An independent admission critic checked the exact inventory, 71 distinct live controls, 8,125 old/new Git identity rows and reconstructed fingerprints, the 31 delta rows, 41 changed raw archive witnesses and 74 selected media/lyric assets. The inventory author's whole-archive inspection and the critic's independently verified witnesses are separate contributions. Neither hashing nor caption matching is perceptual review.

## Source units and continuity

The additions comprise Mao's three-part communication 023, Tsubame's three-part communication 020, complete support stories 2-0085, 3-0116 and 3-0117, Event 031's six parts and the separate unit introduction. Complete-unit readers must preserve the two Event 031 recruitment/cohabitation premises rather than concatenate them into a universal chronology. Mao 023 part 02 contains an explicitly two-years-earlier scene. The introduction's four messages describe a unit-activity plan; the retained text alone does not specify the unrevealed members.

The ten inherited revisions concern Misuzu CIDOL 3-018/01, Rinami CIDOL 3-007/02 and Dear chapters Tsubame 002, Rinami 033, Saki 032, Ume 017, Sena 016, Sena 031, Hiro 010 and Temari 019. Their source-version corrections must be distinguished from in-fiction development. Apply accepted consequences to the affected living cores, evidence matrices, relationship/state and Japanese-register records, and portrait scopes through attributed additions or revisions. Inventory cast metadata routes the review; it does not establish those analytical consequences by itself.

## Separate media and lyric intake

The bounded companion intake comprises **74 physical objects / 4,145,979,801 bytes**: ten revision 93-related recordings, 44 music recordings and 20 official Japanese lyric texts. The 44 music recordings are 43 primary editions, including 20 official instrumental WAVs, plus one retained quality alternate. Instrumentals are already included in that total. Alternate encodes are not extra independent performances. Official lyric text is supplementary textual evidence, not an A1 ADV object or evidence of heard singing.

The existing AV crosswalk, verification queue, song and voice-performance ledgers govern these editions. Textual 1.3 does not silently become a multimedia source lock. Acquisition, file integrity, exact script matching, continuous inspection and claim acceptance remain separate states. Sampled captions match 20 of 21 added script identities, leaving the introduction's exact recording unresolved; this does not certify complete audiovisual inspection. Exact revised-edition recordings for all ten inherited corrections are also unestablished. Existing accepted Rinha, Kanae and historical Tsubame reviews retain their actual sources, intervals and modalities and should be reused within those limits. The 20 new lyric texts and available studio/instrumental editions do not automatically inherit prior listening credit.

The collector's 79-target overlay is a mixture of prior reuse, source joins, acquisition gaps and new targets. It is not 79 completed inspections. Exact commercial-CD equivalence, Kanae's native gameplay presentation and Rinha's C073 whole-container requirement retain their existing dispositions. These local limits do not bar independent textual analysis.

## Execution and authority

The standing configuration is LOCAL_ONLY: principal complete-delta A1 reading and shared integration, fresh independent specialists for complete units, and a distinct source-first critic who freezes a diagnostic before reading candidates. Agents use separate private paths; the principal owns maintained shared artifacts and publication. The [integration receipt](GKM_SOURCE_LOCK_13_INTEGRATION_RECEIPT_20261205.md) identifies actual source-reading acceptance and the still-pending distributed dispositions. An inventory PASS is not used as a substitute for reading review.

Manifest 50 remains exclusively Source Lock 1.2/revision 88. New 1.3 evidence is excluded from its native workers and receiving counts. Existing portraits and character gates remain at their actually accepted boundaries until their revisions are reviewed. Gate E/F/G and Phase 7 exit receive no automatic credit from admission or this document. The source declaration, accepted readings and necessary current-state routing may publish in one coherent tranche under the continuing series branch, independent review, author preflight and exact-head audit.

[Inherited revision readback](GKM_SOURCE_REVISION_READBACK_20261205.md) · [Mao and Tsubame communications/support](../03_SOURCE_FACING_READINGS/01_CHARACTER_CORE_READINGS/GKM_COMMUNICATION_REVISION_93_MAO_TSUBAME_DEEP_READING.md) · [Event 031 and supports](../03_SOURCE_FACING_READINGS/02_STORY_EVENT_READINGS/GKM_EVENT_031_AND_REVISION_93_SUPPORTS_READING.md)
