---
title: Year 3 Volume 5 — Source and reconciliation audit
series: Classroom of the Elite / ようこそ実力至上主義の教室へ
year: 3
volume: '5'
source_code: Y3V05
artifact_type: source_audit
status: canonical
authority_state: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
method: COTE_Y3_ANALYTICAL_METHOD_V2
method_version: '2.0'
architecture: COTE_CHARACTER_MONOGRAPH_ARCHITECTURE_V1.md
base_architecture: COTE_Multi_Document_Synthesis_Architecture_v1.md
source_language: Japanese
source_boundary: Y3V05
spoiler_boundary: through Y3V05
completion_state: local_volume_complete_year_incomplete
expected_future_revision: false
provenance_status: verified_primary_source
source_sha256: 752a9c73c8ff981936506fcad46c904ae0bcd6c153bf4f20afd6d84dfaee9678
normalized_text_sha256: 6c16d3e461962ad42aab95d268953c9864d98d473ec77f7f907ca4dad0514fe5
inherited_snapshot: Y3V04
current_year_boundary: Y3V05
historical_predecessor_remains_authoritative: true
source_codes:
- Y3V05
longitudinal_threads:
- AYANOKOJI_AUTHORSHIP
- AYANOKOJI_IRREPLACEABILITY
- HORIKITA_INDEPENDENCE
- CLASS_CONSTITUTIONS
- GENERATIVE_ABILITY
- ENVIRONMENTAL_AUTHORSHIP
- RELATIONSHIP_RECIPROCITY
- SUCCESSION_SEPARATION
- ORDINARY_LIFE_COUNTER_CURRICULUM
- PROTECTION_OWNERSHIP
- EXPULSION_DISPOSABILITY
- TRUTH_PROOF_RECORD
class_polities:
- POLITY-HORIKITA
- POLITY-RYUEN
- POLITY-SAKAYANAGI-ORIGIN
- POLITY-ICHINOSE
created_at: '2026-12-22'
version: '1.0'
locators_verified: true
---

# Year 3 Volume 5 — Source and reconciliation audit

The full Japanese EPUB was read in order before the thesis was written: **12/12 chunks, 3,793 paragraphs, 145,547 characters, 29 OPF spines**. All 26 art or paratext occurrences and the one inline glyph asset were inspected. The Volume 4 record was complete before Volume 5 was opened. No later novel, advertised short story, campaign text or adaptation supplies evidence.

## Source identity

| Field | Value |
|---|---|
| Edition | ようこそ実力至上主義の教室へ 3年生編5; Kinugasa Shōgo; illustrations Tomoseshunsaku; KADOKAWA |
| Embedded digital issue / print first edition | 2026-10-30 ver.001 / 2026-10-25 (`COTE:Y3V05:spine27:para0005`–`para0010`) |
| EPUB bytes | 11772999 |
| EPUB SHA-256 | `752a9c73c8ff981936506fcad46c904ae0bcd6c153bf4f20afd6d84dfaee9678` |
| Normalized SHA-256 | `6c16d3e461962ad42aab95d268953c9864d98d473ec77f7f907ca4dad0514fe5` |
| Extractor | `COTE-Y3-EPUB-1.5-V05` |
| Extraction anomalies reported | None |

Locators `COTE:Y3V05:spineNN:paraNNNN` use one-based OPF order and nonempty normalized paragraphs. Base Japanese is retained, ruby readings excluded, boundary whitespace trimmed and embedded line and tab runs folded. The normalization is that of the Volume 4 extractor; only the EPUB path and the glyph map differ.

## The restored glyph and the superseded extraction

The EPUB prints the character 櫛, the first character of Kushida's surname, as an image (`item/image/gaiji-0001.png`) with an empty alternative text. The first extraction therefore dropped it without reporting an anomaly. The image was read as 櫛 and restored in all **16 occurrences, in 14 paragraphs**: `COTE:Y3V05:spine12:para0545` and `para0561`, and `COTE:Y3V05:spine13:para0013`, `para0015`, `para0074`, `para0079`, `para0082`, `para0095`, `para0100`, `para0121`, `para0131`, `para0132`, `para0253` and `para0255`.

| Extraction | Normalized SHA-256 | Characters | Paragraphs | Status |
|---|---|---|---|---|
| First | `cf241a6c7779682cb6fadaace87caa0a48afe7c1bd71b9b4981ea2756b9e5522` | 145,531 | 3,793 | Superseded, kept privately |
| Restored | `6c16d3e461962ad42aab95d268953c9864d98d473ec77f7f907ca4dad0514fe5` | 145,547 | 3,793 | Admitted |

The two texts differ only by the 16 restored characters, so no locator moved. The correction arrived while reading was under way. In the first version the surname appeared as 田 alone in those paragraphs, which could be mistaken for another name; all evidence entries and Japanese keys were checked against the restored text.

## Complete narrative and paratext map

| Spine / source member / paragraphs | Chapter | Focal and temporal work | Printed contents start |
|---|---|---|---|
| 11 / `item/xhtml/p-001.xhtml` / 60 | 天沢一夏の独白 | Amasawa, first person; undated reflection on Nanase's plan and on freedom. | P011 |
| 12 / `item/xhtml/p-002.xhtml` / 1012 | 注目の的 | Kiyotaka, first person; the day after the island exam, from the cabin to the leaders' meeting and his exclusion. | P016 |
| 13 / `item/xhtml/p-003.xhtml` / 396 | 封じられた綾小路 | Horikita, first person; preparation without Kiyotaka, the overheard classmates and Wang's question. | P094 |
| 14 / `item/xhtml/p-004.xhtml` / 320 | 石上の戦略 | External narration; first exam day, Hōsen and Ishigami, then Nanase with Utomiya and Kuze. | P127 |
| 15 / `item/xhtml/p-005.xhtml` / 529 | 今と過去、そして未来 | External narration of Kei and Ichinose and of Kuze and Kōenji; then Kiyotaka, first person, in isolation on the first evening. | P154 |
| 16 / `item/xhtml/p-006.xhtml` / 923 | 行動する天沢 | Amasawa, first person; second day, café, corridor and library. | P202 |
| 17 / `item/xhtml/p-007.xhtml` / 294 | 99％ | External narration close to Nanase; last hour of the exam, promenade deck and break-in. | P272 |
| 18 / `item/xhtml/p-008.xhtml` / 215 | そして、最後の夏休みがやってくる | Kiyotaka, first person; questioning, result, and the library before docking. | P301 |

Spines 1–7 and 9 hold cover, title and colour art and the illustrated contents. Spine 8 gives three paragraphs of digital cautions and spine 10 the nine-paragraph text contents. Spine 19 is the complete 11-paragraph afterword. Spines 20–26 hold advertisements, campaign bands and the jacket, spine 27 the 18-paragraph colophon, spine 28 the three-paragraph rights notice and spine 29 retailer branding.

## Reading record and its limits

Three readings support this volume. The principal and the specialist reading were made independently of each other, each through the whole text in order. A third, adversarial review read spines 11 to 19 in full, recorded its own observations, and only then opened the other two. It read spine 12 out of sequence. It then compared entries of both with the source. Its sample included entries already known to fail, so its pass rate is not an estimate of overall accuracy.

- **Partial priming.** The adversarial reviewer's assignment had named the strongest claim of the principal reading, that Kiyotaka's method no longer needs him. The doubt about it was therefore not wholly independent. The claim was withdrawn because of the locators, not because of the reviewer's impression.
- **Illustrations.** One reader inspected all 26 occurrences and wrote the [illustration audit](COTE_Y3_V05_ILLUSTRATION_AND_PARATEXT_AUDIT.md). The principal reader had separately viewed the ten plates inside the chapters, the five colour plates, both bands and two advertisements, and names the same people in the ten chapter plates. The cover, title page, full jacket, the second pair of advertisement pages and the retailer logo rest on one reader. The adversarial review opened no image, so no description has been checked by a reviewer. Nanase's identity in the plate after `COTE:Y3V05:spine16:para0167` was first misread as Hiyori by the principal reader and corrected from the ribbon and hair.
- **Prior knowledge.** The readers worked without web access or later volumes. General familiarity with the series cannot be excluded; every claim about Volume 5 rests on a cited paragraph.

## Numerical reconciliation

The rules give 3 points for a win, 1 for a draw and 0 for a loss over twenty events (`COTE:Y3V05:spine12:para0872`–`para0877`).

| Point in the exam | What is printed | What follows |
|---|---|---|
| After 5 events | Third-years win two and lose three (`COTE:Y3V05:spine15:para0458`–`para0473`) | Juniors 9, third-years 6 |
| After 10 | Kiyotaka reads five more results; the text does not give them (`COTE:Y3V05:spine15:para0474`–`para0475`) | Juniors slightly ahead; not computable |
| After 18 | A third-year win levels the score (`COTE:Y3V05:spine16:para0445`) | Juniors led by exactly 3 after event 17 |
| After 20 | A draw, then a third-year win (`COTE:Y3V05:spine18:para0039`) | Final margin exactly 3 |

With *w* wins each at the level score, the third-years finish on *w* + 22 and the juniors on *w* + 19. The first five results require *w* to be at least 3, and eighteen events allow at most 9. The final score therefore lies between 25–22 and 31–28. It is not printed. Class points of +20 for each of four classes and −10 for each of eight sum to zero; payment and class totals are not narrated.

Two passages call the remaining time about fifty minutes although a conversation lies between them (`COTE:Y3V05:spine17:para0084` and `para0158`). The text is left unrepaired. Kiyotaka's isolation runs from the afternoon before the first exam day to about ten minutes after the scheduled end, which is longer than the two exam days.

## Dispositions

| Question | Disposition | Evidence |
|---|---|---|
| Does Kiyotaka's method no longer need him? | Withdrawn. The two designs resemble each other in structure; transmission and dispensability are not shown. | [E022](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e022), [E123](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e123) |
| Did Nanase strike first? | Rejected as wording. Her attempt is the first confirmed hostile act; she says it answered weeks of pressure. | [E116](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e116), [E146](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e146) |
| Does Ishigami tell the truth? | No assertion of his is shown to be false. His account of the boat, of finding Nanase and of his aim is unverified. | [E117](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e117), [E121](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e121) |
| Was the isolation meant to reach Hiyori? | Open. Nanase suspects it; Ishigami denies it with a practical argument. | [E118](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e118) |
| Who first proposed Hiyori's role on the island? | Largely settled by the call narrated in Volume 4 (`COTE:Y3V04:spine18:para0157`–`para0171`): Ryūen already had a gamble in mind when he called, she asked for orders before he had stated it, and he gave them. How complete his plan was, and when he settled on her, is not said. Her Volume 5 “I asked” states her readiness. | [E107](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e107) |
| Why does Kiyotaka shield Nanase? | Open. The act tests, and does not contradict, the Volume 4 finding of one non-substitutable person. | [E127](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e127), [E131](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e131) |
| Does Kiyotaka recognise Hiyori's book friend? | Open. His narration records no recognition; he had earlier listed the people around him as possible targets. | [E140](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e140), [E150](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e150) |
| Is Horikita's postponement an act of respect? | Not established. She gives the exam as her reason; the scruple is Amasawa's conjecture. | [E098](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e098), [E099](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e099) |
| Does Hiyori change within hours? | Not claimed. She says more to Kiyotaka than to her friends. | [E106](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e106), [E138](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e138) |
| Which phone holds the footage of Hiyori? | Open. | [E151](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e151) |
| Did Ishigami cause the 2-D expulsion? | Open. Hōsen has only instinct. In Volume 4 Nanase had reported the same thing (`COTE:Y3V04:spine15:para0051`–`para0055`, with Ishigami named at `para0068`). The two agree, but neither is proof, and Volume 5 does not show her telling Hōsen. | [E059](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md#y3v05-e059) |

Evidence entries `E001`–`E145` keep the numbers of the principal reading and contain its corrected wording. `E146`–`E179` add what the specialist reading and the review supplied. Where a correction changed the sense, the limit column says so.

## Class letters

Volume 5 prints the class of Horikita and Kei (A), Hiyori (B), Kiyotaka (C), Ishigami (2-A), Hōsen and Nanase (2-D) and Kuze (1-A). Other letters used in this package are taken from earlier volumes.

| Person | Class | Printed at |
|---|---|---|
| Ichinose | D | `COTE:Y3V04:spine12:para0028` |
| Amasawa | 2-A | `COTE:Y3V01:spine15:para0244`; as a first-year 1-A at `COTE:Y2V01:spine13:para0762` |
| Utomiya | 2-C | `COTE:Y3V02:spine18:para0093` |

## Boundary discipline

The analysis uses paraphrase and short Japanese keys. The novel, its extracted text, its art and its promotional codes are not part of the package. The advertised stories and the author's announcement of Volume 5.5 are recorded as paratext and support no narrative claim. The accounts of what Kiyotaka privately knows, of what the school was told and of what other students believe are kept apart in the ledger.

[Deep reading](../01%20Canonical%20Volume%20Deep%20Readings/COTE_Y3_V05_DEEP_READING.md) · [Evidence](COTE_Y3_V05_EVIDENCE_AND_LOCATOR_LEDGER.md) · [Illustration and paratext audit](COTE_Y3_V05_ILLUSTRATION_AND_PARATEXT_AUDIT.md) · [Japanese index](COTE_Y3_V05_JAPANESE_PASSAGE_INDEX.md) · [Source manifest](COTE_Y3_V05_SOURCE_MANIFEST.json).
