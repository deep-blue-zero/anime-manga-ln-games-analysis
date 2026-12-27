---
title: Wording, attribution and Japanese text retrieval
series: Classroom of the Elite
artifact_type: macrp_review_record
status: draft_noncurrent
authority_state: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
run_id: COTE-MACRP-R-2026-12-B
source_boundary: Y3V05
created_at: '2026-12-27'
artifact_id: COTE-MACRP-R-2026-12-B-WORD
---

# Wording, attribution and Japanese text retrieval

## W01 · How the search was tested

This is a source-fidelity screen by the principal, exposed to the baseline. It extends beyond locator validation. Its strongest result is an ability to *find questions*, such as the reversed subject in [P15](PRINCIPAL_WITNESS_TESTS_2.md) and the split between the Year 1 lexical analysis and the later portrait in P17. A matching string cannot establish an actor, source of knowledge, type of speech or warrant for a rule.

**Population.** The frozen reading packet has 469 eligible Markdown files excluding the series entrypoint. A line scan yields 4,347 marked strings in 246 files and 2,734 unique normalized keys. This is a count of mentions, including duplicated material, both Kiyotaka versions, headings, lists, names and terms. Only 29 model files have such strings. Many model fields are English paraphrases. Many short Japanese expressions and embedded YAML addresses do not enter this screen.

**Selection.** Take non-overlapping single-line runs of 2–190 characters between Japanese quotation marks, single backticks, English curly double quotes or straight double quotes. Strip exterior Japanese quotation marks and spaces. Require at least four kana or CJK characters, including the iteration sign, and four characters after normalization. Exclude runs with three consecutive Latin letters. Parse inline locators on the full line after restoring escaped pipes. Search individual paragraphs for the phrase, preferring any normalized match in a parsed interval to a match elsewhere. A literal match retains internal punctuation, spacing and orthography in the displayed base text. A normalized match uses Unicode NFKC and removes non-word characters and underscores. The base text contains visually resolved inline glyphs and excludes ruby. Ruby and original plates were checked separately where indicated.

**Interpretation.** In the first two columns after mentions, the match lands inside at least one recognized interval on the line. In the next two there is an interval but the hit lies outside every interval parsed there. In the next two there is no recognized inline interval. The last column means no normalized match in any one text paragraph. “Norm” excludes literal matches within the same preferred set. Files are grouped by unit, model and portrait filename, review or audit prefix, then ledger or passage index name. Other includes the rest of the packet. These are lexical counts across document families, not an estimate of defective quotations or unique claims.

| Type | Mentions | Inside literal | Inside norm | Outside literal | Outside norm | No span literal | No span norm | No hit |
|---|---|---|---|---|---|---|---|---|
| volume | 1821 | 717 | 196 | 26 | 1 | 754 | 45 | 82 |
| ledger | 847 | 500 | 5 | 38 | 3 | 200 | 5 | 96 |
| portrait | 868 | 619 | 119 | 52 | 3 | 72 | 1 | 2 |
| model | 76 | 0 | 0 | 0 | 0 | 69 | 0 | 7 |
| review | 148 | 106 | 8 | 15 | 4 | 13 | 2 | 0 |
| other | 587 | 78 | 1 | 7 | 0 | 486 | 6 | 9 |
| Total | 4347 | 2020 | 329 | 138 | 11 | 1594 | 59 | 196 |

**Investigation.** All 196 no-hit strings and the source-facing lines behind the 55 outside-span portrait hits were screened. Only selected routes received full Japanese comparison. The 91 no-hits in the Year 1 terminology file include kana readings and joined labels. Forty-five in Y1V08 include multi-part headings and visual prompts. Seven in the source inventory are book labels. No-hit lists contain separate address forms in a single field, lemma forms, editorial text on images and paraphrases, as well as real defects. Treat lists of words as lists. The seven model no-hits are such fields, including the same field in both Kiyotaka versions. Correcting them into a continuous utterance would introduce an error. The two portrait no-hits are the following names.

**W01a · Guide identities.** Both portrait name fields at line 11 survive inspection of the original Second List pages. The romanization and kana below Kiriyama's name on Y2SL:85:IMG, printed p. 87, give Ikuto. The absence of data in other fields, including club membership, makes those fields unknown. Y2SL:102:IMG, p. 104, supplies Tomoya and Mashima. The reviewer note at 18 in REVIEW_MASHIMA_TOMOYA already explains the replacement of Tomonari. Preserve the historical spelling inside the review. Route that earlier key and the romanized Majima in a raw candidate by identity. A successful name match would not establish reader or actor access to profile details at any earlier point.

## W02 · Extending the late Year 2 test

A second pass took each Markdown table row in a novel reading whose first cell is an explicit volume evidence ID and whose final cell contains Japanese, after stripping an “Anchor” field label where present. The ID must end in a hyphen, E and three digits. The route must parse in that volume. This catches short, unmarked and embedded examples missed by W01. There are 689 such rows. These screens overlap. This is a test of the final field only and excludes descriptions without Japanese. A match again means a substring of a single paragraph within a cited range. No unmatched row in this set needed a cross-paragraph explanation.

| Volume | Fields | Literal | Normalized only | Failed |
|---|---|---|---|---|
| Y2V08 | 167 | 102 | 63 | 2 |
| Y2V09 | 167 | 96 | 67 | 4 |
| Y2V09.5 | 175 | 135 | 39 | 1 |
| Y2V12.5 | 180 | 102 | 78 | 0 |
| Total | 689 | 435 | 247 | 7 |

All seven exceptions coincide with the effects of suppressing image elements in running text. For each, comparing a second projection with those elements removed reproduces the recorded string after normalization. The test was repeated across all 196 W01 no-hits. Exactly seven were recovered this way in paragraphs where restoring inline images changes normalized nonempty text, and they were the same seven rows. This establishes a reproducible mechanism. It does not identify who ran a particular extractor. Later historical text used for character work has the characters restored. The control in Y1V05-E037 fails by a different mechanism.

| Evidence ID | Reading line | Check at | What the complete name identifies |
|---|---|---|---|
| Y2V08-E107 | 1328 | Y2V08:15:390 | Ayanokōji requests silence about Kushida |
| Y2V08-E109 | 1330 | Y2V08:15:421 | Kikyō to Kushida, both forms incomplete |
| Y2V09-E043 | 1195 | Y2V09:13:207 | Kushida as beneficiary |
| Y2V09-E045 | 1197 | Y2V09:13:248 | Her assessment of Horikita |
| Y2V09-E048 | 1200 | Y2V09:13:310 | Her presumed recognition of benefit |
| Y2V09-E124 | 1276 | Y2V09:17:148 | Question addressed to Kushida |
| Y2V09_5-E062 | 646 | Y2V09.5:14:283 | Recollection of conduct toward Kushida |

P18 records the dialogue, narration, adverse examples and effect on the prior review. The verified correction is to use the printed names at these lines. The test supports a transcription defect in the *reading*. Whether a model uses a materially wrong inference requires a separate test. This distinction also applies to the earlier finding about repeated descriptions in [RT03](ROUTING_AUDIT.md).

## W03 · Scope of the language result

[P17–P19](PRINCIPAL_WITNESS_TESTS_2.md) give independent checks on actor attribution, damaged lexical prompts and speech repaired too smoothly. They include examples in which a compressed expression preserves the argument, an earlier error propagates into a synthesis, or a later portrait corrects an earlier reading. There has been no comprehensive comparison of unmarked paraphrases, all ruby in the editions or every use of every dictionary form. Outside-span counts include legitimate multi-example discussions. A quotation can match a different character's speech or a repeated line. This screen cannot validate a translation, dating, register or emotional inference. Even 100 percent matching would leave those questions open.
