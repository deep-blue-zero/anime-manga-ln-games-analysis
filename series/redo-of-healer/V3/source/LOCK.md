---
series: redo-of-healer
artifact_id: RH3_LOCK
artifact_type: source_lock
version: "1.0"
authority_generation: V3
scope: "Edition and locator infrastructure. Reading status belongs to each transaction"
source_boundary: "Japanese light novels V01–V10, V10 promotional sample excluded"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Japanese witness register and retrieval rules

The ten Japanese EPUBs of 『回復術士のやり直し』 (*Redo of Healer*) are the entire source boundary. [WITNESSES.tsv](WITNESSES.tsv) records byte counts and full SHA-256 values for the originals and package and navigation members. [SPINE.tsv](SPINE.tsv) records the exact ordered spine, including every empty, illustrated and excluded component. [ROUTES.tsv](ROUTES.tsv) resolves historical citations. Each is version RH-L1. The private block index, ruby lookup, exact titles, original names, OPF metadata and image-resource manifest stay with the evidence. These tables establish identity and addressability. The per-unit transaction alone establishes reading.

## Edition checks

All ten local hashes agree with the [frozen list](../../V2%20Analysis/05%20Final%20Synthesis%20and%20Release/V2_SOURCE_CHECKSUMS.txt), V1 and Phase 2. Their sizes match the ten Japanese EPUB listings in the authorized Drive primary-source folder. The local manual inventory dated 2026-12-26 covers V01–09 only. The differently named V10 is the same frozen object by SHA-256. Drive size matching is an independent inventory check, not a second digest verification of remote bytes. The evidence establishes equivalence to the historical witnesses. It supplies no further chain of acquisition.

The OPFs identify Japanese, 月夜 涙 and the expected title and volume sequence. V01 alone carries the electronic special edition label. V01–04 give KADOKAWA / Kadokawa Shoten and V05–10 the corporate KADOKAWA form. V01–09 also list しおこんぶ. The year 0101 in these nine OPFs is unusable for publication chronology. V10 records 2024-03-29. Neither filenames nor dates override the byte identities. V01–09 use OPF 2.0 and V10 uses OPF 3.0. Every ZIP passed CRC, unique member, MIME, container resolution, XML and manifest-target checks within the declared scope. The NCX supplies chapter labels. V10 also has non-spine navigation XHTML. Spine order is linear throughout.

| Volume | Story members | Story ¶ | Afterword member | Afterword ¶ | Apparatus ¶ |
|---|---|---:|---|---:|---:|
| V01 | 001–023 | 3,408 | 024 | 7 | 52 |
| V02 | 001–024 | 3,256 | 025 | 17 | 52 |
| V03 | 001–022 | 3,633 | 023 | 15 | 50 |
| V04 | 001–023 | 3,487 | 024 | 18 | 50 |
| V05 | 001–021 | 3,324 | 022 | 16 | 43 |
| V06 | 001–017 | 2,939 | 018 | 9 | 39 |
| V07 | 001–021 | 3,121 | 022 | 14 | 47 |
| V08 | 001–025 | 3,213 | 026 | 14 | 51 |
| V09 | 001–019 | 2,554 | 020 | 13 | 45 |
| V10 | 001–022 | 3,346 | 023 | 18 | 49 |
| **Total** | **217 members** | **32,281** | **10 members** | **141** | **478** |

Of 393 spine entries, N denotes story and A denotes author afterword. Both are required reading under separate authority. The 478 additional nonempty paragraphs in T (contents) and B (publication apparatus, including title, caution, credit and colophon components) are mapped, outside narrative reading. I covers image-only matter including covers, plates, electronic bonus illustration and publisher surfaces. No distinct prose bonus or independent narrative table was found outside the story members. No story inference rests on cover, image, alt attribute or publisher copy. Among indexed components 461 image references include repetitions and headings. Visual coverage starts at zero. A claim about an image requires separate direct inspection. The lone inline external glyph at V09 019.78, raw position 82, must be checked in context before a reading-dependent claim.

X reserves V10 spines 34–41, `OEBPS/Text/p-024.xhtml` to `p-031.xhtml`. The NCX starts a separate trial edition at 024. These eight members have only structural identity and hashes here. The private reader rejects them. The later cover, colophon and store members are outside the fiction. The V2 inclusive endpoint 023 includes the afterword. The story ends at 022.

## Retrieving one paragraph

1. Resolve the volume in WITNESSES. Check the EPUB digest and follow the container to the OPF. Resolve manifest hrefs relative to the package in itemref order. For example, `V01 002.21–26` expands to V1, chapter title from the matching NCX target, `item/xhtml/p-002.xhtml` ¶21–26. Use `OEBPS/Text/` for V10. Padding is optional in prose. Member, idref, spine ordinal and exact hash are in SPINE. Titles come from navigation, never a reading of an illustration.
2. Parse namespaced XHTML body paragraphs in document order. Count from one, retaining a paragraph when the joined descendant text contains non-whitespace after Unicode whitespace splitting. Include ruby text in this emptiness test. Ignore styling and attributes. Image-only and break-only paragraphs consume a raw DOM position, never a legacy ¶. This reproduces README §5 and the first re-entry tranche convention. Neither number is a print page. Expand the inclusive `dom_runs` ranges in sequence. The j-th integer gives the one-based raw paragraph index of normalized ¶j. In V01 001, ¶1 maps to raw 4 and ¶224 to raw 230. Any material text outside paragraphs requires a separate typed ordinal and review. None was found in the nonexcluded spine.
3. Preserve source characters, internal whitespace, child order and tails. Omit rt and rp contents in the base view. In the reader view enclose each rt at its original position in U+300A and U+300B. Keep rb content, map br to LF and the inline gaiji to `⟦GAIJI⟧`, trim outer whitespace only. The reader marks in-paragraph LF as ↵ on display. No compatibility folding. Check the original XML if markup matters. Each private row stores both UTF-8 digests, raw ordinal, base length and rt count.
4. For each block-map digest concatenate one UTF-8 line per nonempty paragraph in order, with decimal ¶, decimal raw index, lowercase base SHA-256 and lowercase reader SHA-256 separated by single tabs and ended by LF. A dash indicates no map. Reopen the cited paragraph and surrounding text before relying on a claim.

## Earlier coordinates

See [publication inventory](../audit/ORIGINS.md) for exact versions. A citation key gives document, one-based Markdown line and one-based XHTML mention on that line. D01–D10 refer to the frozen publications. G04 and G05 preserve the different Git files, R1 and R2 denote Phase 2 re-entry tranches and P6 denotes the final Phase 6 audit. The stated ordinal or range is preserved. An asterisk means a member reference without an ordinal. A continued citation inherits the last explicit volume on the line. R2.863.1 refers back to the same member on line 857. R1 and P6 boundary rows concern administrative scope. P6.253 records a retracted endpoint and its correction.

The 434 rows comprise 201 numbered XHTML mentions in the release, 61 Git variant mentions, 153 explicit re-entry mentions plus one contextual continuation and 18 Phase 6 references. All 201 release mentions resolve within bounds. Six working or variant occurrences exceed a limit. G04.661.1 and R2.475.1 repeat one range. R1.1226.1, R2.380.1, R2.997.1 and R2.1153.1 are distinct. These locations are preserved unchanged. Neither clamping to the last paragraph nor assigning an adjacent member establishes what the writer meant. Unit audits adjudicate actual support. Works without XHTML references still require section-level review.

The supplement in ORIGINS identifies a complete pre-audit set in K7. Another 201 rows (K plus document number) capture those earlier coordinates, including K04 and K05 identical to G04 and G05. Five earlier occurrences exceed the bound. They are K04.661.1, K07.474.1, K08.347.1, K10.115.1 and K10.896.1. CM.48.1–3 add the frozen corpus manifest's three V10 boundaries. Its wording compresses the afterword into scope and the closing apparatus into the sample exclusion. Use the exact roles above. The resulting 638 rows preserve versions, not 638 independent observations. The release's 201 numbered citations address 74 distinct volume/member pairs.
