---
title: "LOGH MACRP-01 draft erratum register — baseline locators and attributions"
artifact_id: "LOGH-MACRP-01-ERRATA"
artifact_type: macrp_erratum_register_draft
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# Baseline locator and attribution errata (draft)

## Status and route

This register lists errors in the frozen final release (`05 Final Release/`, documents 00–15 at baseline commit `247ccac4c19ccb38e81359bfd8c22e8809a06a3b`) that this run found and checked against the Japanese source. It changes nothing in the release. The release is analytically immutable. An erratum cannot be applied in place as administrative maintenance: AGENT_ROUTING Section 8.2 permits only routing metadata that alters no claim or evidence interpretation, and a corrected locator or attribution changes the evidence a frozen claim rests on. The route is either a current claim-revision ledger that the architecture adopts and that readers consult alongside the frozen documents, or successor documents (protocol Section 9.5). Both need the owner route (run record, hold H2); the companion governance proposal on the architecture and corpus-map extension sets out the options. Until then the frozen documents stay current as they are, and this register is a noncurrent draft.

**Why it matters.** The baseline assessment (run record §3, diagnosis D01) estimated that about half of the sampled chapter locators were wrong. Most were one chapter too high. Every specialist who checked baseline locators independently found the same pattern, in volumes with and without a prologue file. **Any baseline chapter locator should be re-verified before reuse.** This register lists only the errors actually verified. It is not a census.

**Check under owner decision D4 (tranche 9).** The owner decided that a correction resting on one specialist enters the claim-revision ledger only after a further check. All 27 such rows, and the single-specialist parts of LE-36 and AE-15, were checked by an independent checker. 18 are confirmed as written, and 11 are confirmed with a correction, marked in the row; none failed. The principal then confirmed every anchor the checker gave: 94 anchors, each on its named line, with the expected section, and none in the chapter a baseline locator named. The principal also read the source window at each anchor of the attribution rows. The register's own section errors in LE-42 and AE-11 are corrected in place and tagged. No row now rests on one specialist alone.

**Verification grades.**

| Grade | Meaning |
|---|---|
| `PRINC-GREP` | The principal grep-checked the distinctive term or phrase: it occurs at the corrected locator and not at the baseline locator. Checks used the working-plane chapter text and the run's term-location script. Ruby readings are stripped in that text. |
| `PRINC-WINDOW` | The principal read the source window. |
| `SPEC-2` | Two or more specialists found the correction independently, in separate contexts. |
| `SPEC-1` | One specialist found and verified it. The principal has not checked it. |
| `CHECK` | An independent checker, in a separate context, confirmed the row in the Japanese text, with anchors (owner decision D4, tranche 9; `reviews/LOGH_MACRP_01_ERRATUM_CHECK_D4.md`). Corrections it found are marked in the row. |

## A. Locator errata

| ID | Document § | Claim (abridged) | Baseline locator | Verified locator | Grade | Found by |
|---|---|---|---|---|---|---|
| LE-01 | 02 §III.3 | Reinhard: "those who do not assert their own rights…" | G05-DISHONOR | G05-MORNING §Ⅵ | PRINC-GREP | S01 |
| LE-02 | 02 §VI.3 | Lack of sincerity made up with deference | G01-C03 | G01-C01 §Ⅰ | PRINC-GREP | S01, S11 |
| LE-03 | 02 §IV.1 | The court as a spider's web | G01-C04 | G01-C02 (蜘蛛 occurs there, including the chapter title; not in G01-C04) | PRINC-GREP | S01 |
| LE-04 | 02 §VII.6 | "The universe in about ten years" | G03-C02 | G03-C01 §Ⅲ (the numeral is written 一○年) | PRINC-GREP | S01 |
| LE-05 | 02 §VII.6 | "How can I obtain it, if…" | G03-C08 | G03-C07 §Ⅳ | PRINC-GREP | S01 |
| LE-06 | 02 §XI; 04 §III.4; 05 §IV.4 | Westerland: decision and Kircheis's objection | M02-C07 (04: "M02-C07/C09") | Braunschweig's order M02-C06 §Ⅵ; Reinhard's consent M02-C06 §Ⅶ; confrontation with Kircheis M02-C08 §Ⅰ. ヴェスターラント does not occur in M02-C07, and neither does キルヒアイス. | PRINC-GREP | S01, S10, S13 |
| LE-07 | 04 §IV.3–4 | Hilda as "straw"; the night scene; the first proposal | M09-C03 | M09-C02 §Ⅲ (藁) and §Ⅳ (proposal) | PRINC-GREP | S01, S13 |
| LE-08 | 04 §IV.1 | Hilda's intelligence "worth more than a fleet" (Mittermeyer) | M06-C02 | Utterance M05-C09 §Ⅲ; narrator's recap M06-C01 §Ⅰ | PRINC-GREP, PRINC-WINDOW | S01, S06 |
| LE-09 | 04 §III.6 | Naming the son Alexander Siegfried | M10-C07 | M10-C06 §Ⅴ | PRINC-GREP | S01 |
| LE-10 | 03 §III.2–3 | Tai-long's lessons | M01-C02 | M01-C01 §Ⅳ (M01-C02 is the Astarte chapter) | PRINC-GREP | S02 |
| LE-11 | 03 §III.3 | Being a person does not by itself make one free | M01-C02 | M01-C01 §Ⅴ | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S02 |
| LE-12 | 03 §IV.2 | Hero image versus the real person | G04-C02 | G04-C01 §Ⅰ | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S02 |
| LE-13 | 03 §V.1 | "Never a judicial mind; always a historian" (narrator) | G04-C08 | G04-C07 §Ⅴ (the historian-versus-prosecutor passage) | PRINC-WINDOW | S02 |
| LE-14 | 03 §V.3–4 | The "simple, naive question"; spiral-shaped thought | G04-C06 | G04-C05 §Ⅱ | SPEC-1 (the key term also occurs elsewhere); CHECK, PRINC-GREP (tranche 9) | S02 |
| LE-15 | 03 §VII.3 | Limiting ordinary rulers is worth the cost of limiting a rare hero | M03-C09 | M03-C08 §Ⅰ (represented thought, not dialogue) | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S02 |
| LE-16 | 03 §X.1 | Benevolent emperor's despotism versus democracy | M03-C06 | M03-C05 §Ⅱ (thought under house arrest) | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S02 |
| LE-17 | 03 §VI.2, §VII.5 | Democratic forms as 「弱者の甲冑」; his absence might be better for his followers | M08-C03 | M08-C02 §Ⅱ (narrated reasoning and represented thought, not speech) | PRINC-GREP | S02 |
| LE-18 | 03 §VII.8 | Unfinished essay on Reinhard as a realized savior legend | M10-C07 | M10-C06 §Ⅰ | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S02 |
| LE-19 | 04 §VI.2 | Frederica's filial conflict | M02-C06 | M02-C03 §Ⅴ and M02-C07 §Ⅴ. Frederica does not appear in M02-C06. | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S02 |
| LE-20 | 04 §VI.2 | Frederica brushes Yang's hair; "most handsome man in the universe" | M08-C06 | M08-C05 §Ⅱ | PRINC-GREP; SPEC-2 | S02, S03, S12, S13 |
| LE-21 | 04 §VI.5 | The "torch" of thought passed on | M09-C02 | M09-C01 §Ⅰ (Julian's represented thought, with 「ほんのわずかだけにしても」). Torch vocabulary also occurs at M09-C02 §Ⅱ; the baseline's own passage was not identified there. | PRINC-GREP (partial) | S02 |
| LE-22 | 06 §III.6 | Cazellnu asks Frederica to lead; her reasons to Julian | M08-C09 | M08-C06 §Ⅴ. M08-C09 §Ⅲ holds the later organization of the government. | PRINC-GREP; SPEC-2 | S02, S07, S13 |
| LE-23 | 06 §III.6 | Historians' "orphan and widow coalition" | M09-C03 | M09-C01 §Ⅰ | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S02 |
| LE-24 | 06 §IV.5 | Historian: Julian a polished mirror of Yang | M08-C04 | M08-C02 §Ⅱ | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S02 |
| LE-25 | 06 §IV.5 | Julian's love of Yang's small world and hatred of those who broke it | M09-C05 | M09-C03 §Ⅳ | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S02 |
| LE-26 | 05 §VIII | Mittermeyer's arrest after the G01 execution | G01-C06 | G01-C04 | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S04 |
| LE-27 | 05 §VIII.3 | Mittermeyer: "could I be a politician?" | M10-C02 | M10-C01 §Ⅰ (asked of Evangeline at home) | SPEC-2 | S04, S05, S13 |
| LE-28 | 05 §VI | Oberstein's artificial eyes | M01-C04 / M01-C07 | 義眼 at M01-C03, C05, C06 and C10; main scene M01-C06 §Ⅱ. "Born blind" was not verified. | PRINC-GREP | S04 |
| LE-29 | 05 §VII | Reuenthal's mother wound "made explicit in M09" | M09 | First explicit at M03-C02 §Ⅳ; again at M06-C04 §Ⅲ; M09-C05 §Ⅳ adds the father **Check (tranche 9):** M05-C02 §Ⅲ also states the mother's attempt on his eye, her suicide and the father's ruin. M09-C05 §Ⅳ adds the father's own words. | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S04 |
| LE-30 | 04 §VII.1 | The twin admirals have each saved the other's life | M06-C05 | M06-C04 §Ⅰ | SPEC-2 | S04, S13 |
| LE-31 | 04 §VIII | The narrator calls "Oberstein has no feelings" a prejudice | M06-C05 | M06-C04 §Ⅰ | SPEC-2 | S04, S06 |
| LE-32 | 04 §VIII | Oberstein's dog, butler and wine | M04-C03 | M04-C02 §Ⅳ | SPEC-2 | S04, S06 |
| LE-33 | 04 §VII.2 | Reuenthal: could he have had a peaceful household? | M09-C06 | M09-C05 §Ⅳ | PRINC-GREP; SPEC-2 | S04, S06, S13 |
| LE-34 | 04 §VII.4 | Mittermeyer to the dead Reuenthal: watching from heaven with a drink | M10-C08 | M10-C07 §Ⅳ. M10-C08 §Ⅱ holds his memory of Reuenthal's last request. | PRINC-GREP; SPEC-2 | S04, S06, S13 |
| LE-35 | 10 (line ~314) | Oberstein: three months more of civil war would have cost ten million more dead | M09-C03–C05 | M09-C02 §Ⅱ | SPEC-1 (the principal's pattern check was weak); CHECK, PRINC-GREP (tranche 9) | S04 |
| LE-36 | 05 §XI.4 | Lang: three target groups and charity; Kessler and Lang's wife; execution | M08-C09; M09-C10; M10-C07 | M08-C08 §Ⅰ; M09-C09 §Ⅲ; M10-C06 §Ⅳ. M09-C10 does not exist in the edition. ラング does not occur in M08-C09. | PRINC-GREP (M08) / SPEC-1; CHECK, PRINC-GREP (tranche 9) | S05 |
| LE-37 | 06 §XI.2 | Murai's departure leading the malcontents | M08-C09 | M08-C06 §Ⅵ | PRINC-GREP; SPEC-2 | S08, S09 |
| LE-38 | 06 §XI.2 | Murai after Lagpool "remains part of the surviving network" | M10-C10 | Lagpool M10-C05 §Ⅱ; hospital and retirement M10-C09 §Ⅲ, §Ⅴ. Murai does not occur in M10-C10. The claim is also overstated: he retires. | SPEC-2 | S08, S09 |
| LE-39 | 06 §XI.4 | Fischer's death and the narrator's assessment | M08-C06 | M08-C04 §Ⅴ | SPEC-2 | S08, S09 |
| LE-40 | 06 §XI.6 | Mashengo's death | M10-C09 | M10-C08 §Ⅴ (M10-C09 §Ⅰ only lists him among the dead) | SPEC-2 | S08, S09 |
| LE-41 | 06 §X.4 | The Earth Cult's manipulation of Fork | M08-C04 | M08-C02 §Ⅵ; M08-C05 §Ⅲ, §Ⅴ | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S08 |
| LE-42 | 04 §IX.4 (tranche 9: was "04 §4") | The New Year party rationale | G02-C03 | G02-C02 (spoken by Schönkopf and Poplin together); Poplin reprises it at M07-C05 §Ⅰ | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S09 |
| LE-43 | 06 §XII.5 | Reuenthal kills Trunicht | M09-C09 | M09-C08 §Ⅳ (M09-C09 §Ⅱ only reports the death) | PRINC-GREP | S10 |
| LE-44 | 08 §IV.4 | Trunicht's self-congratulatory ceremonies make citizens into props | M07-C04 | M07-C02 §Ⅲ (the inauguration with four youths, told in retrospect). トリューニヒト does not occur in M07-C04. | PRINC-GREP | S10 |
| LE-45 | 10 (Westerland) | Braunschweig orders the nuclear attack | M02-C07 | M02-C06 §Ⅵ | PRINC-GREP | S10 |
| LE-46 | 07 §II.1, §II.5, §X.1 | Reinhard–Boltik meeting; the demand for passage | M04-C02 | M04-C01 §Ⅲ (made). M04-C02 §Ⅰ reports it. **Check (tranche 9):** document 07 §V.1 also places the first encounter in M04-C02. The image cited at 07 §X.1 (playing the flute behind the curtain) is at M04-C01 §Ⅰ, before the meeting. | SPEC-1; CHECK, PRINC-GREP (tranche 9) | S10 |
| LE-47 | 07 §III.7 | "Rubinsky's Fire Festival" | M10-C10 | First at M10-C09 §Ⅳ; M10-C10 §Ⅰ refers back. The baseline cites the back-reference, not the event. | PRINC-GREP | S10 |
| LE-48 | 04 §V.2 | Reinhard's dream of Kircheis urging him to stop fighting Yang | M08-C06 | M08-C05 §Ⅰ | PRINC-GREP | S13 |

## B. Attribution and characterization errata

These are cases where the baseline gives a passage to the wrong speaker or thinker, or states as a character's reason something the text does not give. Each is a `MATERIAL_CORRECTION` in the reconciliation register.

| ID | Document § | Baseline says | Source shows | Grade | Found by |
|---|---|---|---|---|---|
| AE-01 | 04 §I (and by implication §X.2) | Evangeline leaves open that Felix may later take his father's surname | This is Mittermeyer's represented thought as he names the child. Evangeline contributes the name Felix (M09-C09 §Ⅳ). 04 §VII.5 has it right. | SPEC-1; CHECK, PRINC-WINDOW (tranche 9) | S13 |
| AE-02 | 10 §VIII.3 | Frederica articulates the constitutional principle at Vermilion | In M05-C09–C10 it is Julian, speaking privately to Schönkopf (M05-C09 §Ⅳ). Julian grounds his own compliance personally: he obeys Yang alone. | SPEC-2 | S07, S02 |
| AE-03 | 06 §VII.3 | Cazellnu persuades Frederica to accept political leadership | Cazellnu argues the case to Julian and credits Attenborough with the idea. Frederica accepts after Julian consults her, on Mrs Cazellnu's advice (M08-C06 §Ⅴ). | SPEC-2 | S07, S02, S13 |
| AE-04 | 09 (M06 case) | Cazellnu among the organizers of the extraction (M06-C05–C07) | Yang names Cazellnu among those who knew nothing (M06-C07 §Ⅲ). Cazellnu joins afterwards by resigning (M06-C08 §Ⅳ). | SPEC-1; CHECK, PRINC-WINDOW (tranche 9) | S07 |
| AE-05 | 04 §IV.1 | Mittermeyer "jokes" that Hilda is worth more than a fleet | The utterance is sincere praise, delivered with a respectful bow (M05-C09 §Ⅲ) | PRINC-WINDOW | S06 |
| AE-06 | 03 §VII.2 | Yang rejects Schönkopf's dictatorship route because temporary guardianship has no mechanism for returning authority | Yang gives no such argument at the only exchange (M02-C03 §Ⅴ). He says the role does not suit him, asks whether Schönkopf has told anyone else, and turns away. The rationale is the baseline's reconstruction. | PRINC-WINDOW | S02, S13 |
| AE-07 | 06 §III.6 | Frederica accepts office because of the political capital in Yang's name | Her own reasons (M08-C06 §Ⅴ) are to build on his foundation, to keep terror from moving history, and to testify to his duty. "Political capital" is Cazellnu's and the narrator's frame. The hereditary objection is raised by Cazellnu in order to dismiss it. | PRINC-GREP (passage); SPEC-2 | S02, S13 |
| AE-08 | 04 §VI.2 | Yang's "last thoughts": death would be "unfair" to Frederica | The text has 悪い ("wrong of me toward her"). It is represented thought during the attack, not his last; his last words are an apology (M08-C05 §Ⅵ). **Check (tranche 9):** the apology is his last utterance, and the text says it may not have been voiced (M08-C05 §Ⅵ). | SPEC-1; CHECK, PRINC-WINDOW (tranche 9) | S02 |
| AE-09 | 06 §XII.5 | Reuenthal rejects universalizing one man's corruption into a verdict on a system | Reuenthal says Trunicht's offences against democracy are none of his concern. He shoots him for smearing the Emperor's dignity, and the narrator calls the act an outburst of private feeling (M09-C08 §Ⅳ). | PRINC-GREP | S10 |
| AE-10 | 05 §XII.6; 09 §VI.8; 06 §IX.2 | Merkatz serves the Lippstadt coalition out of duty or inherited affiliation; defects through his own judgment | He gave way when the talk turned to his family's safety (M02-C02 §Ⅵ). The defection was Schneider's proposal after a suicide attempt (M02-C08 §Ⅳ; also M02-C09 §Ⅵ, M04-C04 §Ⅴ, M08-C06 §Ⅵ). | SPEC-2 | S05, S07 |
| AE-11 | 05 §XI.1 | Franz von Mariendorf supports Hilda and is willing to align with Reinhard | Hilda persuaded him; his default was neutrality (M02-C02 §Ⅲ; tranche 9: was §Ⅳ). | SPEC-1; CHECK, PRINC-WINDOW (tranche 9) | S05 |
| AE-12 | 09 (Lennenkamp section) | Lebello seeks to satisfy Imperial pressure while keeping his office | Unsupported for Lebello personally. The text gives state survival, narrowness and a misreading of where authority lay. Self-interest is attributed to Rockwell and Oliveira. **Check (tranche 9):** yielding to the High Commissioner's pressure appears in the text as the critics' judgment (M06-C07 §Ⅱ). Rockwell's self-interest is avoiding blame (M06-C07 §Ⅰ). | SPEC-1; CHECK, PRINC-WINDOW (tranche 9) | S08 |
| AE-13 | 07 §III.4 | Rubinsky's paternity "purely instrumental" | Overstated. There is a day off for the anniversary of Rupert's mother's death and an admitted regret (M03-C09 §Ⅱ), plus a counterfactual about a scholar son (M05-C03 §Ⅳ). UNRESOLVED. **Check (tranche 9):** the counterfactual is that a son without talent should have aimed to be a scholar or an artist (M05-C03 §Ⅳ). The regret is toward Rupert's mother (M03-C09 §Ⅱ). UNRESOLVED stands. | SPEC-1; CHECK, PRINC-WINDOW (tranche 9) | S10 |
| AE-14 | 07 §IV.4 | Rubinsky kills his son | Guards he had prepared, behind a one-way mirror, fire in his presence (M04-C09 §Ⅱ) **Check (tranche 9):** the literal "kills" is at 07 §III.4; 07 §IV.4 speaks of responsibility. The narrator calls him 息子殺しの父親 (M05-C03 §Ⅳ), so the row corrects precision, not substance. | SPEC-1; CHECK, PRINC-WINDOW (tranche 9) | S10 |
| AE-15 | 07 §VII.4; 10 §2 | The Earth Cult recruits Kümmel and supplies his narrative | Recruitment is never shown. His motive is represented before any Cult presence (M03-C09 §Ⅳ), and the trigger is Reinhard refusing him the pendant (M06-C01 §Ⅳ). The baseline claim is a HYPOTHESIS presented as fact. Bound (run draft 0.2; Review B C11; principal read the window): "before any Cult presence" means before any shown presence. A Church agent later reports that Kümmel has been readied 「一年以上も前から」 and is easy to steer through his envy of Reinhard's 器量と健康 (M05-C10 §Ⅳ), so independence of the motive from Church contact is not established; the recruitment itself is still never shown. **Check (tranche 9):** the pendant refusal triggers only his final outburst. The attack is already prepared (M06-C01 §Ⅲ), and Earth Cult involvement in it is shown (M06-C01 §Ⅳ). The recruitment itself is still never shown. | SPEC-1; bound PRINC-WINDOW; CHECK, PRINC-WINDOW (tranche 9) | S10; Reviewer B |
| AE-16 | 02 §XIX; 15 | Reinhard's register moves from おれ to 予 | In public it is 私 → 予, from M06-C01 §Ⅱ. おれ persists in private, toward the living and the dead Kircheis and in soliloquy. **Check (tranche 9):** document 02 §XIX already says the shift is not a simple replacement; the flat claim is document 15's. The checker's pattern finds 221 予 hits. | SPEC-1 (searched: 220 予 hits); CHECK (search reproduced by the checker), PRINC-WINDOW at its anchors (tranche 9) | S11 |
| AE-17 | 11; 15 | Hilda's language moves toward partnership | At the level of forms it moves toward more deference as Reinhard's office rises | SPEC-1 (searched); CHECK (search reproduced by the checker), PRINC-WINDOW at its anchors (tranche 9) | S11 |
| AE-18 | 03 §XVIII.2, §VI.4 | と思う, かな and どうだろう are characteristic Yang forms | Not distinctive. Heuristic rates are near the corpus average. His understatement is structural: あまり with a negative, fillers, self-interruption. **Check (tranche 9):** あまり with a negative and the fillers support the row. どうだろう is too rare to rate (five lines), and the ellipsis proxy gives no support for self-interruption. | SPEC-1 (heuristic attribution; accuracy unmeasured); CHECK (search reproduced by the checker), PRINC-WINDOW at its anchors (tranche 9) | S12 |
| AE-19 | 03 §XIX.5 | Yang's security was porous partly because he resisted court-like separation | No support in the windows inspected. At the staff meeting it is Schönkopf, not Yang, who discounts assassination (M08-C05 §Ⅰ). | SPEC-1; CHECK, PRINC-WINDOW (tranche 9) | S02 |
