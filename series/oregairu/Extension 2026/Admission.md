---
series: OREGAIRU
artifact_type: source_admission
scope: Oregairu Japanese witnesses and release provenance
generation: V2-extension-1
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Edition decisions and audit baseline

The owner’s December 26 execution brief authorizes the 18-volume retrospective audit and eight additional Japanese books. The new reading transaction covers K01–03, A01–04 and T in that order. This register admits those editions for analysis within the limits below. It does not admit their contents as evidence for any other timeline. The source key and spine ordinal are sufficient to identify the EPUB member. The title sequence in each lane follows the supplied numbered works. Release chronology and internal chronology have separate fields in the unit records.

## Identity checks

The 26 root files each matched the SHA-256 in the corresponding local collection or Calibre manifest. August denotes the original 23, October requires both import and propagation manifests, and December denotes the new On Parade edition (Calibre 793). A separate read of the Drive directory found 27 EPUB entries, including the retained OCR witness. The Drive collection text includes that scan where the local August text records a gap. K03 and T are the October additions 111 and 112. Drive metadata alone verifies names and sizes, not byte identity. Local inspection checked ZIP CRC, MIME value, package, manifest paths, spine and Japanese title identity. Counts describe structure, not reading.

| Key | Bytes | Spine | Images | Control | Hash in V2 inventory | SHA-256 |
|---|---:|---:|---:|---|---|---|
| A01 | 2382044 | 45 | 37 | August | yes | 9ea7d2f8d2aec0e8d91c698d3cbd516ea55388b26ea45879c8dd355169fa9abc |
| A02 | 8478429 | 44 | 33 | December | no | e1b6522fa0657bea3bb31b1725ca36f191446222e3922a01e6bddd9749a9c87d |
| A02s | 32908355 | 306 | 306 | Drive scan | yes | 30d677be54a559cd9ebb50e4c611ed928ae77d1c0ae48069bcaab74bed1ee708 |
| A03 | 2904167 | 53 | 42 | August | yes | 279a70586ab66f6d462e8568d3c1215912474ca15596924feb70440bbc87e44f |
| A04 | 3002231 | 56 | 79 | August | yes | fcfc80b10a5a9f73fefea450f3a705d68b139f18b341146a65665eeca62c469c |
| K01 | 9718174 | 50 | 38 | August | no | 27908bc4332a53c80dc155724a54cf3140d08e4c200ba9e1310239063b6b9204 |
| K02 | 3043705 | 46 | 32 | August | no | 0a648a1122a6ffa5211e5f1ea9655d35ffa2e5fd15f84b3442b566b21e9fe275 |
| K03 | 11492351 | 55 | 38 | October | no | 217fd63df42567e90cc059185cac42a014912ea8e3c4a6b0d36d7287f3efbc8f |
| T | 66257581 | 125 | 125 | October | no | cd0470de7ad617f04aaefcdac5efc617a56b9a68bb0606566e0ec36aa300a8a8 |
| V01 | 8861594 | 47 | 33 | August | yes | a42934256694a6890791b63713f2c7ad3f8aeeb82f43a860f77f48288e564271 |
| V02 | 1802434 | 43 | 28 | August | yes | d0cfe91780f75b6c3d8f5b5d4ceef9ef39cecb2097ed787ec1e1b99df032f624 |
| V03 | 1873774 | 41 | 28 | August | yes | b4a8b1c2493dc9278d18252e5729d58079b51ff2f44e319e57e31f01326b6325 |
| V04 | 9426008 | 47 | 35 | August | yes | cf4ab65c52815cd3d4763122054e11b1c7364c9d4810de722f2f26f9cd758d62 |
| V05 | 1733278 | 42 | 29 | August | yes | 23d4ab66b8b364e8e513f8efda6ea3da3a22538f42563a2cebb21f4548a09e29 |
| V06 | 1596762 | 47 | 34 | August | yes | edede8423a7547b56855e0d5f13e70313072d3d236cd152c1d495079d3540989 |
| V06.5 | 1349152 | 40 | 29 | August | yes | bf8cbf94699f11d21233fd417e1e20bbad39a42d68eedd47358c706dedeb6bb2 |
| V07 | 2192182 | 45 | 30 | August | yes | 0fdab575b81352f02849f9181553874af03578fd4580f975c41e9e00f0a7fbf7 |
| V07.5 | 1719884 | 35 | 38 | August | yes | 092ed6998c1cbc16f9b2ffb5842690944bb09484534b876a597d5586274be31b |
| V08 | 5487909 | 36 | 24 | August | yes | 44b65ca272039c0b6230331fdaacbe8af99111315e161463a0eaef6ea2a61312 |
| V09 | 6274082 | 39 | 26 | August | yes | b1f652a331813438477fc5ffe8142a62bc1d30466d6799412fbc116b5492c469 |
| V10 | 1419329 | 36 | 26 | August | yes | 08c8bb6de45f8e6ab5cd2382ff947726ffd6bdea91aadaaf9178140813127879 |
| V10.5 | 982995 | 26 | 21 | August | yes | 1d2a44ce3d63932d849570834b4248c5674191375af6270c1e26d18ee212e3a5 |
| V11 | 1124094 | 34 | 23 | August | yes | 626e8b6754dc4073971f968b9704ee65234ff2b4ad6a01db24d7d0cf5bbcd733 |
| V12 | 4099162 | 71 | 56 | August | yes | 57fe65e7f4f1f3f9c3ec402ab20b9d52bf5c5b0a6a54f8fc7ad9b6f5058e6ce6 |
| V13 | 15141037 | 48 | 31 | August | yes | b482462a2c4a9aee947d42dba0a6d4cfd8e89d748944da5a309538be8e7272d4 |
| V14 | 4514904 | 46 | 26 | August | yes | e83d8a2bb2014bf072e24053973f389f4fdfbfe531fd887fc9c2d5a31bd73d7c |
| V14.5 | 3045132 | 40 | 28 | August | yes | 1a1d6f1af3efe89c746a818ab1dab27096d91251e7aca8a2a8b4daaad4fd321f |

- V01–14.5 remain Japanese prose authority within V2. V07 carries an anomalous package creator field, so use the work’s credits. V13's MIME entry order is a packaging advisory. The V12 reading's 61-digit prefix lacks the final `ce6`. The inventory's existing SRC-ERR-001 resolves the edition, with no demonstrated change of prose. Retain the original bytes and use the complete key above.
- A02s is the separately recovered historical scan. The Drive copy matches the original validation sidecar. All 306 image digests match the page inventory, comprising 296 book pages and ten jacket images. The pipeline copy (32,908,667 bytes, SHA-256 `02fe6387edca10d9a5825ef63670a8ad4f92f398b1c0c49cffec1ef70df29d15`) differs at container level. Every historical member has identical uncompressed bytes there. Use book image numbers, never OCR alone, for consequential assertions. A02 is a distinct Japanese reflowable witness of the same collection, with 44 spine entries and 33 images. It can clarify wording under the historical OCR admission's clean-edition provision. Preserve scan checks and report discrepancies. Neither is independent narrative corroboration.
- K01–03 constitute an alternate line only. A01–04 extend the earlier Document 12 classification with contribution readings. Each signed Watari narrative begins as supplementary with placement to prove. A guest author supplies a comparative version, an illustration supplies visual framing, and a profile supplies attributed paratext. T is a 125-image publication. Its profiles, history, interviews, design material and any narrative require individual attribution. Production recollection cannot update knowledge in fiction.
- Archive V03 is byte-identical. Alternate V05, V09 and V11 have SHA-256 `fb4c53a27de311d6be8beff73e72dd6ce48f550f631001ed993c68ac31813134`, `dc4bc9c5e763c2353472343273978b8c173ad0c1ccf7ab36bb8b81fd3944ee23` and `5357c887ca10d1efb48f7ab14a93154a2d5478c3631843f631b8519c884d6413`. The earlier collection comparison classified V05/09 as near matches and V11 as a UUID variant. Treat all four as duplicate witnesses. No new events follow.
- The historical inventory's 53 identities include PDFs and recordings. Only already admitted supplementary uses survive. Preserve the 6.25/6.50/6.75 genealogy and SRC-ERR-002. Three omitted booklet stories remain outside the present reading. No new audio, booklet, adaptation, campaign, Another or Shin inspection is authorized. No new performance claim follows from text.

## Publication lineage

The frozen comparison is main `ba3cbceb12dc9b508743416079d48dbbfe46133e`. All 68 migration crosswalk paths resolve and 56 still match the imported bytes. Subsequent Git revisions govern. The original project authors retain attribution. Historical mirrors do not replace the integrated work.

[PR 189](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/189) integrated the expansion at `5d3c740092dc142234d8617b5c2e729e03d6697f`. [PR 195](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/195) records the final receipt at `30aa05eecb4860c7f83f95fa8c6d0ce415db7dd7`, tree-identical to `8867d1711fdb0856e18a7e1604ebb5762f05e756`. The exact archived ZIP was reopened. Its 6,100,919 bytes hash to `756d56f008cf2b0b6f7335d72b0f79922b01a78bc8e726273bf04d7408aa5eb5`. Its receipt hashes to `f208bc1802cbf0140ad176aafe14bbe384e2c0954f70efa0b6f65109b83cd17e`. All 89 CRCs and 88 package member checksums pass. Of 85 corpus records, 83 entered the package. The self digest belongs to package checksums. The only series delta from that main to the comparison baseline is the later link-scanner repair in the builder (PR 194). The manifest's builder digest resolves at the release commit. A live-directory rebuild must not be presented as the historical package.

The ZIP remains immutable. The release explicitly retains the live [map](../V2%20Analysis/07%20Archive%20and%20Manifests/OREGAIRU_V2_DRIVE_CORPUS_MAP.md) as mutable. Its prior pending-publication statements describe the pre-receipt stage. Its historical model digests are construction snapshots. The closed checkpoints, literary release, tests and evidence remain untouched.
