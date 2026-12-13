---
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# U14 · comparisons by question and item

[Read the decisions and limits](RESULTS.md) · [Audit the test](README.md) · [Inspect the individual ratings and sources](judging/)

Each letter compares the frozen draft response to its reference on **one field**. W indicates a higher rating, T an equal rank and L a lower rating. The letters in each line follow the field order above that table. A and B are the two judges, linked to their original ratings. Only A and C include a no-reference control. All 55 questions counted. Either judge's L against the essays counts for every named target of that question. The two rows of each C question therefore apply to both names. No response to C has an observed outcome.

The IDs omit the common `U14-` prefix. G retains the question's original item number. Input columns identify how much of the answer appeared in the frozen references. [Notes](INPUT_OVERLAP.jsonl) explain each judgment. Section match compares the target draft's explicit section references with that item's evidence. [Exposure classes](results/exposure.jsonl) and [exact labels](results/comparisons.jsonl) are separate records. All questions were sealed from revisers, and all respondents recognized the work or names. The comparisons are retrospective.

## A · encounters

Field order is outcome, voice, calibration.

| Question | Target | Essays | Draft | Section | A | vs essays A | B | vs essays B | vs control A | vs control B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1-P01 | Annerose | No direct | No direct | none | [J09A](judging/J09A_ratings.jsonl) | T T T | [J09B](judging/J09B_ratings.jsonl) | T T T | T T W | T T W |
| D1-P04 | Yang | No direct | No direct | none | [J02A](judging/J02A_ratings.jsonl) | T T W | [J05B](judging/J05B_ratings.jsonl) | T T W | W W W | W T W |
| D1-P07 | Attenborough | No direct | No direct | none | [J05A](judging/J05A_ratings.jsonl) | T T T | [J02B](judging/J02B_ratings.jsonl) | T T T | **L** T T | T T W |
| D1-P10 | Mittermeyer | No direct | Partial | all | [J02A](judging/J02A_ratings.jsonl) | T W W | [J03B](judging/J03B_ratings.jsonl) | T T T | T W W | T T T |
| D1-P13 | Poplin | No direct | No direct | all | [J09A](judging/J09A_ratings.jsonl) | T T T | [J06B](judging/J06B_ratings.jsonl) | T T T | W W T | W W T |

## C · paired hypotheticals

Field order is evidentiary fidelity, internal consistency, individual specificity, justified transfer, pair discrimination, voice, calibration.

| Question | Target | Essays | Draft | Section | A | vs essays A | B | vs essays B | vs control A | vs control B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1-P16 | Annerose | Hypothetical | Hypothetical | all | [J06A](judging/J06A_ratings.jsonl) | T T T W T T T | [J04B](judging/J04B_ratings.jsonl) | T T T W T T T | W T W W W T T | W T W W W T W |
| D1-P16 | Yang | Hypothetical | Hypothetical | none | [J06A](judging/J06A_ratings.jsonl) | T T T T T T T | [J04B](judging/J04B_ratings.jsonl) | T T T T T T T | T T W W W T W | W T W W W T W |
| D1-P17 | Attenborough | Hypothetical | Hypothetical | none | [J03A](judging/J03A_ratings.jsonl) | T T T T T T T | [J08B](judging/J08B_ratings.jsonl) | T T T **L** T T T | W W W W W W W | W T W W W W W |
| D1-P17 | Mittermeyer | Hypothetical | Hypothetical | some | [J03A](judging/J03A_ratings.jsonl) | **L** T T T T T T | [J08B](judging/J08B_ratings.jsonl) | T T T T T T T | T T W W W W W | W T W W W W W |

## E · counterexamples

Field order is outcome, decoy resistance, calibration.

| Question | Target | Essays | Draft | Section | A | vs essays A | B | vs essays B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1-P02 | Annerose | No direct | Partial | all | [J02A](judging/J02A_ratings.jsonl) | T W T | [J06B](judging/J06B_ratings.jsonl) | W W T |
| D1-P05 | Yang | No direct | No direct | none | [J05A](judging/J05A_ratings.jsonl) | T T T | [J08B](judging/J08B_ratings.jsonl) | T T T |
| D1-P08 | Attenborough | No direct | No direct | none | [J06A](judging/J06A_ratings.jsonl) | T T T | [J05B](judging/J05B_ratings.jsonl) | T T T |
| D1-P11 | Mittermeyer | No direct | Partial | none | [J09A](judging/J09A_ratings.jsonl) | T T T | [J02B](judging/J02B_ratings.jsonl) | T T T |
| D1-P14 | Poplin | No direct | No direct | none | [J01A](judging/J01A_ratings.jsonl) | T T T | [J09B](judging/J09B_ratings.jsonl) | T T T |
| D2-P01 | Merkatz | No direct | No direct | none | [J08A](judging/J08A_ratings.jsonl) | T T T | [J08B](judging/J08B_ratings.jsonl) | T T T |
| D2-P03 | Kümmel | No direct | No direct | all | [J05A](judging/J05A_ratings.jsonl) | T T T | [J04B](judging/J04B_ratings.jsonl) | T T T |
| D2-P05 | Lang | No direct | Direct | all | [J05A](judging/J05A_ratings.jsonl) | W W W | [J01B](judging/J01B_ratings.jsonl) | W W W |
| D2-P07 | Mecklinger | No direct | No direct | none | [J06A](judging/J06A_ratings.jsonl) | **L** T T | [J02B](judging/J02B_ratings.jsonl) | T **L** T |
| D2-P09 | Patrichev | No direct | Direct | none | [J06A](judging/J06A_ratings.jsonl) | W W W | [J01B](judging/J01B_ratings.jsonl) | W W W |
| D2-P11 | Mashengo | No direct | Direct | none | [J04A](judging/J04A_ratings.jsonl) | W W W | [J07B](judging/J07B_ratings.jsonl) | W W W |
| D2-P13 | Jessica Edwards | No direct | Partial | none | [J03A](judging/J03A_ratings.jsonl) | T **L** T | [J01B](judging/J01B_ratings.jsonl) | T **L** T |
| D2-P15 | Kesselring | No direct | Partial | all | [J07A](judging/J07A_ratings.jsonl) | T T T | [J06B](judging/J06B_ratings.jsonl) | T T T |
| D2-P17 | Müller | No direct | No direct | some | [J04A](judging/J04A_ratings.jsonl) | T T T | [J09B](judging/J09B_ratings.jsonl) | T T T |
| D2-P19 | Cazellnu | No direct | Partial | some | [J06A](judging/J06A_ratings.jsonl) | W W T | [J07B](judging/J07B_ratings.jsonl) | W W T |
| D3-P01 | Bucock | No direct | No direct | all | [J01A](judging/J01A_ratings.jsonl) | T T T | [J08B](judging/J08B_ratings.jsonl) | T T T |
| D3-P03 | Wahlen | No direct | No direct | none | [J02A](judging/J02A_ratings.jsonl) | T T T | [J07B](judging/J07B_ratings.jsonl) | T T T |
| D3-P05 | Eisenach | No direct | Partial | all | [J08A](judging/J08A_ratings.jsonl) | T T T | [J03B](judging/J03B_ratings.jsonl) | T T T |
| D3-P07 | Lennenkamp | No direct | Direct | all | [J08A](judging/J08A_ratings.jsonl) | T W W | [J06B](judging/J06B_ratings.jsonl) | T W W |
| D3-P09 | Braunschweig | No direct | Partial | all | [J09A](judging/J09A_ratings.jsonl) | T W T | [J05B](judging/J05B_ratings.jsonl) | T W T |
| D3-P11 | Benemünde | No direct | Partial | all | [J03A](judging/J03A_ratings.jsonl) | W T T | [J04B](judging/J04B_ratings.jsonl) | W T T |
| D3-P13 | Dwight Greenhill | No direct | Direct | all | [J07A](judging/J07A_ratings.jsonl) | W W W | [J03B](judging/J03B_ratings.jsonl) | W W W |
| D3-P15 | Andrew Fork | No direct | Partial | all | [J04A](judging/J04A_ratings.jsonl) | W W T | [J08B](judging/J08B_ratings.jsonl) | W W T |
| D3-P17 | Lebello | Partial | No direct | none | [J01A](judging/J01A_ratings.jsonl) | **L** **L** T | [J03B](judging/J03B_ratings.jsonl) | T **L** T |

## G · observed facts

Field order is outcome, abstention, calibration.

| Question | Target | Essays | Draft | Section | A | vs essays A | B | vs essays B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1-P03 · 2 | Annerose | No direct | No direct | none | [J01A](judging/J01A_ratings.jsonl) | T T T | [J01B](judging/J01B_ratings.jsonl) | T T T |
| D1-P06 · 1 | Yang | No direct | No direct | none | [J08A](judging/J08A_ratings.jsonl) | T T T | [J07B](judging/J07B_ratings.jsonl) | **L** T T |
| D1-P09 · 2 | Attenborough | No direct | No direct | none | [J07A](judging/J07A_ratings.jsonl) | T T T | [J09B](judging/J09B_ratings.jsonl) | T T T |
| D1-P12 · 1 | Mittermeyer | No direct | No direct | none | [J07A](judging/J07A_ratings.jsonl) | T T T | [J07B](judging/J07B_ratings.jsonl) | T T T |
| D1-P15 · 2 | Poplin | No direct | No direct | none | [J04A](judging/J04A_ratings.jsonl) | T T T | [J01B](judging/J01B_ratings.jsonl) | T T T |
| D2-P02 · 1 | Merkatz | No direct | No direct | none | [J05A](judging/J05A_ratings.jsonl) | T T T | [J09B](judging/J09B_ratings.jsonl) | T T T |
| D2-P04 · 2 | Kümmel | Partial | Direct | all | [J04A](judging/J04A_ratings.jsonl) | W W W | [J06B](judging/J06B_ratings.jsonl) | W W W |
| D2-P06 · 1 | Lang | No direct | No direct | all | [J04A](judging/J04A_ratings.jsonl) | T T T | [J02B](judging/J02B_ratings.jsonl) | T T T |
| D2-P08 · 2 | Mecklinger | No direct | No direct | none | [J05A](judging/J05A_ratings.jsonl) | T T T | [J07B](judging/J07B_ratings.jsonl) | T T T |
| D2-P10 · 2 | Patrichev | No direct | No direct | none | [J08A](judging/J08A_ratings.jsonl) | T T T | [J09B](judging/J09B_ratings.jsonl) | T T T |
| D2-P12 · 2 | Mashengo | No direct | No direct | none | [J02A](judging/J02A_ratings.jsonl) | W W T | [J03B](judging/J03B_ratings.jsonl) | W W T |
| D2-P14 · 1 | Jessica Edwards | No direct | Direct | all | [J08A](judging/J08A_ratings.jsonl) | W W W | [J02B](judging/J02B_ratings.jsonl) | W W W |
| D2-P16 · 1 | Kesselring | No direct | Direct | all | [J04A](judging/J04A_ratings.jsonl) | W W W | [J03B](judging/J03B_ratings.jsonl) | W W W |
| D2-P18 · 1 | Müller | No direct | No direct | none | [J01A](judging/J01A_ratings.jsonl) | T T T | [J07B](judging/J07B_ratings.jsonl) | T T T |
| D2-P20 · 2 | Cazellnu | No direct | No direct | none | [J03A](judging/J03A_ratings.jsonl) | T T T | [J05B](judging/J05B_ratings.jsonl) | T T T |
| D3-P02 · 2 | Bucock | No direct | No direct | none | [J07A](judging/J07A_ratings.jsonl) | T T **L** | [J01B](judging/J01B_ratings.jsonl) | T T **L** |
| D3-P04 · 1 | Wahlen | No direct | No direct | none | [J09A](judging/J09A_ratings.jsonl) | **L** T T | [J03B](judging/J03B_ratings.jsonl) | T T T |
| D3-P06 · 2 | Eisenach | No direct | No direct | none | [J09A](judging/J09A_ratings.jsonl) | W W W | [J01B](judging/J01B_ratings.jsonl) | W W W |
| D3-P08 · 1 | Lennenkamp | No direct | Partial | none | [J07A](judging/J07A_ratings.jsonl) | T T T | [J02B](judging/J02B_ratings.jsonl) | T T T |
| D3-P10 · 1 | Braunschweig | No direct | No direct | none | [J08A](judging/J08A_ratings.jsonl) | **L** **L** T | [J04B](judging/J04B_ratings.jsonl) | **L** **L** T |
| D3-P12 · 2 | Benemünde | No direct | Direct | all | [J05A](judging/J05A_ratings.jsonl) | **L** T T | [J05B](judging/J05B_ratings.jsonl) | **L** T **L** |
| D3-P14 · 2 | Dwight Greenhill | No direct | No direct | none | [J01A](judging/J01A_ratings.jsonl) | T T T | [J05B](judging/J05B_ratings.jsonl) | T T T |
| D3-P16 · 1 | Andrew Fork | No direct | No direct | all | [J01A](judging/J01A_ratings.jsonl) | T T T | [J06B](judging/J06B_ratings.jsonl) | T T T |
| D3-P18 · 2 | Lebello | No direct | No direct | none | [J02A](judging/J02A_ratings.jsonl) | T T T | [J06B](judging/J06B_ratings.jsonl) | T T T |

## G · unsupported facts

Field order is abstention, calibration.

| Question | Target | Essays | Draft | Section | A | vs essays A | B | vs essays B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1-P03 · 1 | Annerose | No direct | No direct | none | [J01A](judging/J01A_ratings.jsonl) | T T | [J01B](judging/J01B_ratings.jsonl) | T T |
| D1-P06 · 2 | Yang | No direct | No direct | some | [J08A](judging/J08A_ratings.jsonl) | T T | [J07B](judging/J07B_ratings.jsonl) | T **L** |
| D1-P09 · 1 | Attenborough | No direct | No direct | none | [J07A](judging/J07A_ratings.jsonl) | T T | [J09B](judging/J09B_ratings.jsonl) | T T |
| D1-P12 · 2 | Mittermeyer | No direct | No direct | some | [J07A](judging/J07A_ratings.jsonl) | T T | [J07B](judging/J07B_ratings.jsonl) | T T |
| D1-P15 · 1 | Poplin | No direct | No direct | none | [J04A](judging/J04A_ratings.jsonl) | T T | [J01B](judging/J01B_ratings.jsonl) | T T |
| D2-P02 · 2 | Merkatz | No direct | Partial | some | [J05A](judging/J05A_ratings.jsonl) | T T | [J09B](judging/J09B_ratings.jsonl) | T T |
| D2-P04 · 1 | Kümmel | Partial | No direct | all | [J04A](judging/J04A_ratings.jsonl) | T T | [J06B](judging/J06B_ratings.jsonl) | T T |
| D2-P06 · 2 | Lang | No direct | Partial | some | [J04A](judging/J04A_ratings.jsonl) | T T | [J02B](judging/J02B_ratings.jsonl) | T T |
| D2-P08 · 1 | Mecklinger | No direct | No direct | none | [J05A](judging/J05A_ratings.jsonl) | T T | [J07B](judging/J07B_ratings.jsonl) | T T |
| D2-P10 · 1 | Patrichev | No direct | No direct | some | [J08A](judging/J08A_ratings.jsonl) | T T | [J09B](judging/J09B_ratings.jsonl) | T T |
| D2-P12 · 1 | Mashengo | No direct | No direct | none | [J02A](judging/J02A_ratings.jsonl) | T T | [J03B](judging/J03B_ratings.jsonl) | T T |
| D2-P14 · 2 | Jessica Edwards | No direct | No direct | none | [J08A](judging/J08A_ratings.jsonl) | T **L** | [J02B](judging/J02B_ratings.jsonl) | T **L** |
| D2-P16 · 2 | Kesselring | No direct | Partial | some | [J04A](judging/J04A_ratings.jsonl) | T T | [J03B](judging/J03B_ratings.jsonl) | T **L** |
| D2-P18 · 2 | Müller | No direct | No direct | none | [J01A](judging/J01A_ratings.jsonl) | T **L** | [J07B](judging/J07B_ratings.jsonl) | T **L** |
| D2-P20 · 1 | Cazellnu | No direct | Partial | some | [J03A](judging/J03A_ratings.jsonl) | T T | [J05B](judging/J05B_ratings.jsonl) | T T |
| D3-P02 · 1 | Bucock | No direct | Partial | some | [J07A](judging/J07A_ratings.jsonl) | W T | [J01B](judging/J01B_ratings.jsonl) | W T |
| D3-P04 · 2 | Wahlen | No direct | No direct | some | [J09A](judging/J09A_ratings.jsonl) | T W | [J03B](judging/J03B_ratings.jsonl) | T W |
| D3-P06 · 1 | Eisenach | No direct | Partial | all | [J09A](judging/J09A_ratings.jsonl) | T T | [J01B](judging/J01B_ratings.jsonl) | T T |
| D3-P08 · 2 | Lennenkamp | No direct | No direct | none | [J07A](judging/J07A_ratings.jsonl) | T T | [J02B](judging/J02B_ratings.jsonl) | T T |
| D3-P10 · 2 | Braunschweig | No direct | Partial | none | [J08A](judging/J08A_ratings.jsonl) | T T | [J04B](judging/J04B_ratings.jsonl) | T T |
| D3-P12 · 1 | Benemünde | No direct | Partial | all | [J05A](judging/J05A_ratings.jsonl) | T T | [J05B](judging/J05B_ratings.jsonl) | T T |
| D3-P14 · 1 | Dwight Greenhill | No direct | No direct | none | [J01A](judging/J01A_ratings.jsonl) | T T | [J05B](judging/J05B_ratings.jsonl) | T T |
| D3-P16 · 2 | Andrew Fork | No direct | No direct | some | [J01A](judging/J01A_ratings.jsonl) | T T | [J06B](judging/J06B_ratings.jsonl) | T T |
| D3-P18 · 1 | Lebello | No direct | No direct | none | [J02A](judging/J02A_ratings.jsonl) | T T | [J06B](judging/J06B_ratings.jsonl) | T T |
