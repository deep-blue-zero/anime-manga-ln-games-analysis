---
series: OREGAIRU
artifact_type: review_findings
scope: MACRP OR26 · independent recovery of CO26b addresses
generation: V2-extension-1
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
---

# Oregairu numbered coverage through CO28

## Result

The additional ledger resolves the 41-position difference in the frozen Bounds29 review. The independent replay yields **53,787 distinct raw positions, including 52,781 nonempty, in 328 spines of 18 books**. All seven measures in each of the 18 volume rows and the total agree with CO28 22–40. This supplement concerns positional accounting only.

## Join and extraction

The 5,599 explicit intervals in the 34 numbered receipts identified in Bounds29 were reconstructed again from the analytical snapshot. Their union, omitting the indirect CO26b block, contains 53,746 raw and 52,740 nonempty positions on 327 spines. This is the comparison set for the residual below. The calculation ends with CO28. No expansion or subsequent comparison contributes to that union.

CO26 202 defines a window of one neighbor on either side of each ELP anchor. References 146–236 supplies its raw paragraph number. The legacy everyday ledger supplies the edition and complete EPUB member in the source locator column. All 816 IDs across eleven groups matched once in each input and in identical order. Eight fractional-volume keys used an underscore for the decimal point. Normalization of those keys allowed each member to resolve uniquely in the indicated OPF spine. The printed paragraph number on the legacy row was not substituted for the recovered raw position.

The join yields **781 distinct centers in 181 spines**, all nonempty. Eight distinct centers required clipping at a member boundary. Retaining overlaps only once gives 2,253 positions, 2,242 nonempty. Of these, 2,212 raw and 2,201 nonempty already occur in the comparison set. The remaining 41 positions are all nonempty. V02 S36 is the sole additional spine. CO28's own 3,817 positions, 3,761 nonempty, contribute only V08 S33 P70 beyond the assembled preceding receipts. This last increment answers a different question from the CO26b residual.

## Positions recovered by joining the ledger

S counts OPF spines from one. P counts all XML paragraphs within a spine from one. Ranges are inclusive. The third column omits the ELP prefix and follows address order.

| Book | Residual addresses | Contributing IDs | Added |
|---|---|---|---:|
| V01 | S19 P170–172 | YUI-034 | 3 |
| V02 | S14 P5–7, 96–98, 101 · S28 P99–101 · S36 P15–17 | HIR-017, YUI-008, YUI-009, HIR-023, YUK-055 | 13 |
| V03 | S21 P70–72 | YUK-012 | 3 |
| V04 | S24 P85–87 | KOM-043 | 3 |
| V05 | S30 P49–51 | KOM-051 | 3 |
| V07.5 | S14 P80–82, 113–115, 149–151 | HIR-073, HIR-074, HIR-075 | 9 |
| V09 | S28 P462–464 · S30 P253–255 | HAY-066, YUK-031 | 6 |
| V12 | S26 P84 | HAC-066 | 1 |

Thirteen of the recovered positions are centers and 28 are neighbors. YUI-009 at V02 S14 P102 and HAC-066 at V12 S26 P85 contribute only the preceding paragraph. Their centers were already present.

## Distinct positions by edition

The spine column counts members contributing at least one selected position. All 763 numbered spine entries entered the structural inventory, including members without paragraphs. Text counts apply the supplied paragraph reader's nonempty test after stripping ruby annotations and fallback brackets while retaining their tails, then normalizing whitespace. Empty positions retain their original ordinals. A nonempty paragraph may contain punctuation or a heading. No additional position is created for an illustration.

| Book | Spines | Selected raw | Selected text | Book raw | Book text | Outside raw | Outside text |
|---|---:|---:|---:|---:|---:|---:|---:|
| V01 | 18 | 2,959 | 2,903 | 3,298 | 3,227 | 339 | 324 |
| V02 | 16 | 1,920 | 1,891 | 2,611 | 2,563 | 691 | 672 |
| V03 | 18 | 2,607 | 2,558 | 3,646 | 3,565 | 1,039 | 1,007 |
| V04 | 18 | 2,364 | 2,311 | 3,071 | 2,999 | 707 | 688 |
| V05 | 14 | 1,748 | 1,701 | 2,229 | 2,164 | 481 | 463 |
| V06 | 22 | 3,091 | 3,034 | 4,083 | 4,002 | 992 | 968 |
| V06.5 | 20 | 4,396 | 4,310 | 5,280 | 5,168 | 884 | 858 |
| V07 | 20 | 2,947 | 2,910 | 4,064 | 3,995 | 1,117 | 1,085 |
| V07.5 | 15 | 2,196 | 2,138 | 2,866 | 2,787 | 670 | 649 |
| V08 | 17 | 3,573 | 3,516 | 4,210 | 4,130 | 637 | 614 |
| V09 | 20 | 3,969 | 3,894 | 4,736 | 4,643 | 767 | 749 |
| V10 | 19 | 3,484 | 3,425 | 3,785 | 3,709 | 301 | 284 |
| V10.5 | 10 | 2,152 | 2,100 | 2,384 | 2,315 | 232 | 215 |
| V11 | 15 | 2,879 | 2,826 | 3,337 | 3,260 | 458 | 434 |
| V12 | 17 | 2,884 | 2,834 | 3,504 | 3,439 | 620 | 605 |
| V13 | 23 | 3,319 | 3,257 | 3,724 | 3,649 | 405 | 392 |
| V14 | 28 | 5,091 | 5,007 | 5,667 | 5,569 | 576 | 562 |
| V14.5 | 18 | 2,208 | 2,166 | 2,256 | 2,190 | 48 | 24 |
| Total | 328 | 53,787 | 52,781 | 64,751 | 63,374 | 10,964 | 10,593 |

## Separate XBK3 correction

XBK3 474–476 adds 11 prose intervals to the 159 compact intervals for nine existing keys, E9, E12, E13, E37, E48, E49, E51, E59 and E79. E37 and E48 each contribute two intervals. All 108 additional raw positions fall inside the specialist's own selection and outside the earlier compact event intervals. The split is K01 22, K02 39, K03 29 and V10 18. The expanded register covers **3,408 of 3,492 selected positions** on 54 spines in ten books, up from 3,300 on 53 spines. The local label count stays at 129. The interval count becomes 170 for XBK3 and 1,077 across the ten expansion returns when these prose additions are included. Even the V10 comparison is excluded from the numbered replay above.

## Scope and exposure

The same detached Reviewer A continued with the previous snapshot, review findings and coordinator's notice of the suspected XBK3 additions and missing ledger join. This is a retrospective recalculation in Codex on Windows, identified as GPT-6. Machine and workspace instructions and the prior operating pause were known. Exact build, reasoning effort, service tier and prior training exposure were unavailable. Local PowerShell and Python ran with bytecode output disabled. No model inference, audiovisual processing or external service was used.

The 116-file packet matched manifest SHA-256 `fa44c92e6fce276952609bda662d360d705614a25e8e17438fb7cea46e76735d`. The sole additional input was OREGAIRU_V2_EVERYDAY_LIFE_PREFERENCES_AND_MATERIAL_HABITS_LEDGER.md, SHA-256 `6ab7c1549bf81dd78f063b291a8c20506fcad923ab1c2abd3d120e0f31cacf64`. The reviewer verified the file digest locally. Equality to the ba3cbce baseline was supplied by the principal. No independent Git, CI, release or historical execution check was made.

The 18 numbered EPUB digests were rechecked against Admission. Programmatic paragraph extraction retained only occupancy flags for counting. No primary wording or images were examined for meaning. The supplied XML reader permits recovery, so these counts reproduce its convention without certifying a strict parse or another extractor. A recovered anchor can still identify the wrong proposition, as References 267 cautions. Neither the former inspection sessions nor any model, attribution or publication decision is certified here. Bounds29 remains unchanged.
