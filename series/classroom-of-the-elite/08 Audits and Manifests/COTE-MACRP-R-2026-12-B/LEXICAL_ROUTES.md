---
title: Historical paragraph numbers and lexical attribution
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
artifact_id: COTE-MACRP-R-2026-12-B-ROUTES-3
---

# Historical paragraph numbers and lexical attribution

## RT08 · An address in bounds can still point to the wrong words

This addendum updates [RT01](ROUTING_AUDIT.md) and the [expanded reference count](ADDITIONAL_LOCATORS.md). Preserve the earlier denominators as measurements at their own checkpoints. **Use 227 of the first 259 and 36 of the next 37** as the more conservative count of centers outside the screened reference ranges. All 37 units received the draws. The exceptional unit is Y1V11. The distinction matters because its older paragraph numbers exclude illustration records. V13's inspection prompted an independent cross-volume check of this hypothesis.

**Test.** Use the 283 stable JY1 entries in `COTE_Y1_13_JAPANESE_TERMINOLOGY_AND_PASSAGE_INDEX.md`, lines 528–810. Exclude the seven documentary image entries JY1-266–272 from the lexical text denominator. Each remaining entry supplies one search string and a spine-specific interval. Include the short strings omitted from the [longer expression study](WORDING_CHECKS.md). Test the exact string as a contiguous substring in a single paragraph at the historical number (after the spine conversion), and again after reindexing the spine using only rows other than standalone image placeholders. The character-pass witness itself remains unchanged. Use the interval's two converted endpoints.

A hit with equal endpoints under both methods is **same**. If endpoints differ, a hit can favor **printed** only, **both** or **converted** only. A failure at both intervals can still produce a hit **elsewhere** on the spine. **Absent** means no match on that spine. Out-of-bounds alternate endpoints supply no alternate match. Joined or normalized glosses can legitimately fail a literal test. The second total repeats the search with NFKC normalization and punctuation, spacing and underscores removed.

| Unit | Entries | Same | Printed | Both | Converted | Elsewhere | Absent |
|---|---|---|---|---|---|---|---|
| Y1V01 | 12 | 4 | 0 | 0 | 0 | 6 | 2 |
| Y1V02 | 13 | 12 | 0 | 0 | 0 | 1 | 0 |
| Y1V03 | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| Y1V04 | 8 | 5 | 0 | 0 | 0 | 1 | 2 |
| Y1V04.5 | 17 | 17 | 0 | 0 | 0 | 0 | 0 |
| Y1V05 | 19 | 19 | 0 | 0 | 0 | 0 | 0 |
| Y1V06 | 24 | 7 | 15 | 1 | 0 | 0 | 1 |
| Y1V07 | 14 | 12 | 0 | 0 | 0 | 0 | 2 |
| Y1V07.5 | 25 | 8 | 10 | 0 | 0 | 0 | 7 |
| Y1V08 | 30 | 22 | 8 | 0 | 0 | 0 | 0 |
| Y1V09 | 24 | 7 | 17 | 0 | 0 | 0 | 0 |
| Y1V10 | 25 | 25 | 0 | 0 | 0 | 0 | 0 |
| Y1V11 | 28 | 15 | 0 | 0 | 12 | 0 | 1 |
| Y1V11.5 | 12 | 6 | 1 | 3 | 0 | 2 | 0 |
| Y1FF | 11 | 11 | 0 | 0 | 0 | 0 | 0 |
| Total literal | 276 | 184 | 51 | 4 | 12 | 10 | 15 |
| Total normalized | 276 | 186 | 52 | 4 | 13 | 11 | 10 |

**Y1V11 alone accounts for all 12 converted-only literal hits and a thirteenth with punctuation normalized.** No point test on this volume discriminated in favor of keeping a changed number. Its analytical file counts 4,490 against the character index's 4,501. Removing precisely eleven image records accounts for the difference. They are at 9:1, 14:304, 16:230, 16:281, 16:895, 17:118, 17:373, 18:143, 20:94, 20:439 and 20:665. For Y1V11 pipe addresses alone, take the nth non-image record in that spine. Use the converted endpoints as a starting point for verification. A true location outside *both* intervals, a summary label and an error in attribution remain possible. No offset applies to the character-pass locators themselves.

| Index | Spine | Printed | Character pass | Match after conversion |
|---|---|---|---|---|
| JY1-237 | 14 | 317 | 318 | Literal |
| JY1-240 | 16 | 434 | 436 | Literal |
| JY1-241 | 16 | 473 | 475 | Literal |
| JY1-242 | 16 | 479 | 481 | Literal |
| JY1-243 | 16 | 832 | 834 | Literal |
| JY1-244 | 16 | 296 | 298 | Literal |
| JY1-246 | 17 | 337 | 338 | Normalized |
| JY1-247 | 17 | 341 | 342 | Literal |
| JY1-248 | 17 | 368 | 369 | Literal |
| JY1-250 | 18 | 480 | 481 | Literal |
| JY1-251 | 20 | 178 | 179 | Literal |
| JY1-252 | 20 | 589 | 591 | Literal |
| JY1-253 | 20 | 652 | 654 | Literal |

The Y1V11 rule changes 162 of 369 full pipe mentions across 90 distinct input intervals. Of these, 77 mentions are in the volume reading, 59 in the Year 1 ledger and 26 in the terminology file, including its repeated routes. Three of sixteen additional short pipes in the router also change, at lines 866, 1412 and 1846. The private address search acquired 162 additional alternatives. The original lookup hash is `2893706f083c40a6ef8520a369d720c9c7ab64788517f1d1ea15b3d47c2dac25` and the enlarged one is `6e568e7413696f9ce8bf200bc6210eecc35f1d85ea70b696a6017ccfbe081bf4`. Earlier comparison readers had the original search plus concept, ID and neighboring-page retrieval. X3, for example, could already reach the dinner via E085–87. The helper is not a test for silence.

**Negative controls.** An indiscriminate conversion would lose 51 exact interval hits, including 17 in Y1V09. For Y1V11.5 the sum of the eight narrative and afterword lengths at reading lines 181–90 equals 4,659 exactly, preserving visual markers. The remaining 32 rows in the count of 4,691 are outside those eight spines. No 32-place displacement follows. The occasional unmatched labels still need interpretation, as in P36 below.

## RT09 · When every paragraph has a scene number

The amended Y1V11 union adds just six positions to the 4,434 formerly masked. They are 14:336, 17:434–435, 18:491 and 20:663–664. Even dropping the superseded long intervals gives the same 4,440 covered positions. Of the 4,431 substantive addresses on story spines 11–20 after excluding each title and stand-alone plates, none remain outside. The principal checked the titles at paragraph 1 on each spine and the final plate marker. They cannot supply an ordinary uncited exchange.

The previous middle and late centers and the additional one sit in real scenes. Y1V11:17:427-435 shows the handshake and Kiyotaka's assessment of Hirata's value, with Kōenji excepted from the general change. The earlier 406–433 becomes 408–435. Y1V11:20:649-665 shows Arisu withdrawing the first explanation for the choice of contest, stretching their time together, communicating through touch and words he says he does not understand, and initiating ordinary conversation. The earlier 650–662 becomes 652–664. An absence of purpose in his narration of the ensuing conversation at 663 need not negate the purpose she reported at 651. This **removes two original sample centers and one supplemental center** from the uncited count. The 126 wholly free initial windows are unaffected. The new conservative total masked across the series is 109,017. Of 296 distinct initial and supplementary centers, **263** in 36 units remain outside all ranges captured by this test.

**Independent fallback.** For each position, find the shortest mapped interval containing it, allowing the converted historical endpoints and both versions of short router references. Exclude all positions hit by non-long-pipe references, including model and monograph routes, the expanded lists and short pipes. This leaves 2,023 story positions. Require an eleven-paragraph window made entirely of those positions, each with no covering interval of forty or fewer paragraphs. Separate every window position from earlier draw centers by more than ten places on that spine. Choose one center per qualifying spine, favoring positions with no recorded A3, X3, V13 or principal visit by 06:05:30 UTC, then the longest minimum span, ties broken by the ascending SHA-256 of `baseline_commit:adj:spine:paragraph` in UTF-8, decimal unpadded. The cutoff is for drawing only. The new reader receives no earlier interpretations or other returns.

| Spine | Center | Minimum covering span | Earlier recorded visit | Eligible centers |
|---|---|---|---|---|
| 14 | 247 | 161 | False | 13 |
| 15 | 135 | 134 | False | 147 |
| 16 | 685 | 185 | False | 259 |
| 18 | 41 | 145 | False | 126 |
| 19 | 75 | 58 | False | 22 |
| 20 | 267 | 70 | False | 251 |

A11 has these six windows plus all ten chapter headings. The additional selection commitment is `0f7883f292f544e4d49b1ec336e60f9665bd6ce54cd562fa807cc9a8d6c23635`. These are challenges to scene-level retrieval. None is added to the strict 263. An incidental mention elsewhere or a reader's independent recognition remains possible. The staged results measure reference sensitivity, with no claim of random prevalence.

## P35 · A wish, a conditional and a correction

**JY1-241–242.** The terminology file at 346–47 and 768–69 has two different levels of failure. The historical numbers 473 and 479 require 475 and 481 in the working index. Independently, the second routing row and its JSON counterpart label the resolution as Horikita's. At Y1V11:16:468-494 Manabu predicts that Suzune could surpass him, subject to breaking with his image and confronting herself. That is his forecast. Kiyotaka moves privately from what he ought to do to what he *wants* to do, initially says she may change, corrects his own wording at 479–80 and announces his intention to try seriously to change her at 481. Manabu reacts with surprise. There is an explicit decision, without proof of eventual efficacy, her consent, or an exhaustive motive. The reading's E080 at 1446 has the agent right. The actor field at JY1-242 is unreliable even after the numerical conversion. D, high confidence. A local attribution error, consequential if used for voice retrieval.

The next inquiry about Tachibana is expressly personal. Manabu denies a relationship. Kiyotaka finds deception unlikely, sees an ambiguous expression and draws a confident inference about her feelings. Treat the question, denial and asymmetry of inference separately. His confidence need not become a fact about her mind.

## P36 · Speaker, paraphrase and private language

**P36a · JY1-258, line 785.** At Y1V11.5:12:1253-1286 Hirata moves from concern about hurting another person to the stumbling, reciprocal invitation to use given names at 1269–72. E048 starts a line after the initial request. The acceptance comes at 1275, self-correction into the name at 1278, and the reason for equal distance and the indexed expression at 1282. Neither form of 1253–72 reaches the term. D and S. Hirata explains a practice of avoiding anyone becoming specially dear to him. Y1V01:12:165-173 invited others to *call him* Yōsuke, as many had in middle school. The later difficulty includes *his* approach to another person. The two directions of address and different times allow both statements to stand. The monograph at 111 locates the later reason correctly. Reading “before” there as an exclusive date for how he himself was addressed would exceed his testimony.

**P36b · JY1-261–262, lines 788–89.** At Y1V11.5:15:182-214 Manabu urges leaving a memory with other students, credits Kiyotaka's efforts for Suzune and recommends becoming someone they remember. His direct formulation at 214 uses a noun for a presence or person. The indexed expression with the noun “student” occurs at 771 as Kiyotaka recalls the advice, then at 773 as he takes it up. At 774 he tentatively supplies development as his own answer. At 776 he tries to name the feeling of excitement, at 781 senses rapid cooling. At 782–94, doubt about his own development and his continued enrollment follows. See Y1V11.5:15:761-794. A legitimate link to Manabu's idea needs a second route for Kiyotaka's wording and an explicit separation of the answer. The pleasure of the imagined role and the subsequent qualification coexist. Neither proves a stable, exclusive mission.

**P36c · JY1-263–265, lines 790–92.** Y1V11.5:17:253-324. Kei's stammer, admission and remarks about height are hers. He declines to kiss her while saying it is a matter of timing, embraces her and then asks about the limit. She accepts that much. His estimate of her willingness at 260 is his own. At 281–89 he treats the relationship as his opportunity to learn and also as a necessary step in what *he* understands to be her need for growth beyond dependency. At 291–301 his claim not to know his own expression gives way to an internal correction. His eventual wish is no observed smile. The textbook label at 314 is his thought, as are the possible alternative at 318 and the prayer at 321–24. JY1-263's assignment to Kei fails for speaking or knowing the label. D, high. The volume reading at 252 and 1974 and monographs at Kei 132 and Kiyotaka 110 give the private comparison and competing wish to him. This is significant protection already in the portraits. Kei 132's more specific account of removing himself to cure her is stronger than the Year 1 references alone. It is a plausible retrospective construction, distinct from his description of her present problem or a settled plan known to her.

**P36d · JY1-257, line 784.** At Y1V11.5:12:1070-1096 the promise of a coming genuine meritocracy at 1088 is Nagumo's. His claim about the absence of rivals, his assessment of Kiyotaka and his stated intention to reform the system are fallible. Suzune asks whether he means ending class competition. He says that the school will not allow this, then promises greater scope for individuals. She withholds assent. Kiyotaka doubts the extent of student council power, while anticipating a difference. The diagnostic attribution points to Manabu. The main entry at 367 discusses both men, and the volume reading at 585 gets Nagumo and the political nature of the claim right. Correct the retrieval label. There is no warrant to reassign the entire institutional analysis.

**Scope.** All four P36 cases are local checks. The narrow defects would be major if converted into beliefs, literal lines or capabilities in a model. Matching an actor's name as topic is not sufficient to establish a speaker. The high-risk use here is the attribution column as a route for reconstructing dialogue. These tests motivated a broader attribution audit. They do not measure its error rate.
