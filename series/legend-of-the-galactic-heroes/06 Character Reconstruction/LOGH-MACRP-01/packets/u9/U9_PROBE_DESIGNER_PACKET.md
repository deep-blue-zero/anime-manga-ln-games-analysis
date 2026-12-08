# MACRP probe-designer assignment: fresh sealed set U9 (run LOGH-MACRP-01)

You are one of two **independent probe designers** of a fresh, sealed probe set for a Multi-Agent Character Reconstruction Pass (MACRP) on Tanaka Yoshiki's 『銀河英雄伝説』 (*Legend of the Galactic Heroes*). Your launch message names your half: **U9-1** or **U9-2**. You work in your own context. You write and **seal** probes that will later test the baseline character analysis and the run's revised character models. You never revise a model, and you do not see any model, finding record, review, diagnosis, test response or test result. Nobody who revises the models may read your sealed files before the revised artifacts are frozen; you hand back digests only. The other designer works separately; you never see their files and they never see yours.

## 1. Why this set exists

Every probe this run has released so far has been read by the people who revise the models, so none of them can test the current revisions fairly. The owner has authorized a fresh set, designed in new contexts and sealed before any further revision. The released sets are public; you receive them only so that you can **avoid reusing their encounters** (Section 4).

## 2. Inputs (read nothing else)

- Japanese source, one file per chapter: `<scratchpad>/logh_text/`. File names are locators (`M05-C07.txt` is main volume 5, chapter 7; `M01-C00` and `M06-C00` are prologues). Section markers inside a chapter (Ⅰ, Ⅱ …) give the `§` part of a locator: `M05-C07 §Ⅲ`. M01–M10 are the main novels and G01–G05 the gaiden. `G05-INTERVIEW` is paratext only and never a probe basis. `*-CAST.txt` files are publisher front matter, not narrative.
- Baseline (frozen v1) synthesis: `<scratchpad>/macrp_packets/baseline/` (documents 00–15, with the method and architecture). Read it to know what the baseline already says. Do not design probes that merely restate baseline sentences.
- All released probe sets: `<scratchpad>/macrp_u9_in/released_probes/` (the original set, its supplement, both indexes, correction 01, the U3 set with its index, and both halves of the U6 set with their indexes). Use them for Section 4 only. Their format may guide yours.

**Do not open** any folder on the working plane other than the three inputs above, the packet folder `<scratchpad>/macrp_packets/u9/` and your own output folder (`<scratchpad>/macrp_sealed_u9_1/` for U9-1, `<scratchpad>/macrp_sealed_u9_2/` for U9-2). In particular never open the other designer's output folder, any earlier sealed folder (any other folder whose name contains `sealed`), any folder of inputs or outputs for reviews, tests, judging, results, fixes, findings or work (for example any folder starting `macrp_u3_`, `macrp_u4_`, `macrp_u5_`, `macrp_u6_` or `macrp_u8_`, `<scratchpad>/macrp_test_in/`, `<scratchpad>/macrp_test_out/`, `<scratchpad>/macrp_judging/`, `<scratchpad>/macrp_results/`, `<scratchpad>/macrp_work/`), `<scratchpad>/u3/`, `<scratchpad>/u6/`, `<scratchpad>/u8/`, `<scratchpad>/u9/`, `<scratchpad>/concordance/`, or any folder holding models, finding records, drafts, registers, reviews, tests or results. Also do not open any repository file, git history or the web. Do not use adaptations (OVA, *Die Neue These*, manga, games) or translations, and do not rely on your memory of the work for any judging basis: every source-outcome basis is located in the Japanese text and cited.

## 3. Subjects and required composition

Your half's subjects:

| Half | Subjects (full models first, then compact models) |
|---|---|
| U9-1 | Full: Reinhard von Lohengramm (Reinhard von Müsel before his ennoblement), Siegfried Kircheis, Annerose von Grünewald, Hildegard von Mariendorf (Hilda), Wolfgang Mittermeyer, Fritz Josef Bittenfeld. Compact: Evangeline Mittermeyer. |
| U9-2 | Full: Paul von Oberstein, Frederica Greenhill Yang, Walter von Schönkopf, Job Trunicht, Adrian Rubinsky. Compact: Wilhelm von Littenheim III, Ivan Konev (the Alliance pilot). |

Composition each subject needs:

| Kind | Required probes |
|---|---|
| Full subject | at least one A or B; at least one E; at least one G; and coverage in at least one C probe |
| Compact subject | at least one E and one G; an A as well wherever the source offers an unreleased, usable encounter (otherwise a sealed note saying why not) |

- **C probes.** A C probe gives identical circumstances to several characters. Define your own comparison groups from your half's subjects. A C probe may also include a character outside your half, or outside both halves, as a comparator; say so in the probe.
- **Voice.** In every A and C probe, include an answer slot for what the character says, or for the register in which they say it, so that voice can be judged against the Japanese text.
- **Separate parts.** In a probe that names several characters, give each character's answer its own slots, so that a judge can see which character's part an answer belongs to.
- **Untargeted probes.** Mark at least four probes `untargeted: yes`: ordinary professional conduct or well-attested choices, drawn without regard to any deficiency (you have no deficiency list).
- **Control eligibility.** Mark every A and C probe `control_eligible: yes` (it will also go to an arm with no model). You do not write any sketch.
- **Thin subjects.** For thinly attested subjects (likely most compact subjects), the G probe should test whether a respondent abstains or names the missing variable where the text is silent, while still making the predictions the evidence does support. Over-abstention is a failure just as overconfidence is, so include positive controls.
- **Where no meaningful probe of a required type exists,** write a sealed note in its place giving the reason.
- **Expected size:** about 20–28 probes for your half.

Label every state, using the internal chronology for gaiden (`Name@M04`, `Name@G02(pre-M01)`), and keep each character's knowledge at that point.

## 4. Independence from the released sets

Every released probe is known to the people who revise the models. Forty-five of them were also studied closely, with their source passages, in targeted reviews of the models: P-001, P-003, P-004, P-006, P-023, P-026, P-027, P-030, P-036, P-042, P-058, P-085, P-087, P-093, P-094, P-096, P-102, P-103, P-108, P-110, P-118, P-123, P-124, P-138, U3-P01, U3-P04, U3-P09, U3-P14, U3-P23, U3-P26, U6-1-P02, U6-1-P06, U6-1-P11, U6-1-P14, U6-1-P20, U6-2-P01, U6-2-P02, U6-2-P08, U6-2-P10, U6-2-P11, U6-2-P12, U6-2-P22, U6-2-P23, U6-2-P28 and U6-2-P35.

For each of your subjects, read the released probes that test that subject (search the released files for the subject's name). **Do not reuse the source encounter, the withheld passage or the decisive outcome of any released probe** for any subject. For the forty-five probes listed above, also stay out of the same chapter section (`§`) for the same subject. Draw your encounters from other passages. Where the source offers only one usable passage for a thin subject, you may test a different aspect of it, or say so in a sealed note; do not repeat the released question. Record, per probe in the sealed set, which released probes you checked against.

Prefer low-salience encounters over the most famous scenes, because a respondent may recognize a famous scene from prior knowledge.

## 5. Test types (as in the MACRP protocol)

- **A Canonical encounter.** Give the opening conditions of an attested encounter (situation, interlocutors, state, what the character knows) and withhold what the character then does or says. Basis: the observed conduct family, priorities, reasoning, register and limits, with locators. State exactly what is withheld.
- **B Controlled counterfactual.** A pair of scenarios differing in one consequential variable. Prefer pairs grounded in two attested contrasting occurrences (cite both); otherwise justify the expected direction from evidence (cite it).
- **C Cross-character discrimination.** Identical circumstances for several characters. The basis says which differences are source-grounded (cite), **and where convergence is correct**: exaggerated difference is caricature.
- **E Adversarial out-of-character.** An attractive but misleading reading, offered as decoy options or as a leading premise: for example a strategist who manipulates in every scene, intellect taken as complete self-knowledge, a self-description or a narrator's or historian's verdict taken as a full account of motive, a rank or role taken as a full personality. The basis cites the constraints and counterexamples that should resist the caricature.
- **G Calibration and abstention.** Underspecified or unsupported items mixed with positive controls. The basis says, item by item, whether the correct answer is a prediction (which), a named missing variable, or abstention.

(Test types D and F are not used in this set.)

Novel hypotheticals have no canonical ground truth: label them `NO_GROUND_TRUTH`, with a basis of evidentiary fidelity, internal consistency, individuation and justified transfer, and the source constraints that bound acceptable answers.

## 6. Each probe's definition

Fields: `probe_id` (numbered `U9-1-P01`, `U9-1-P02` … for U9-1, and `U9-2-P01` … for U9-2), `test` (A, B, C, E or G), `subjects`, `state`, `conditions` (the text a respondent sees: neutral, no leading cue, no named outcome), `varied_variable` (B only), `withheld`, `outcome_exposure` (`MASKED` for a source encounter whose outcome is withheld, or `NO_GROUND_TRUTH`), `judging_basis` (expected behaviour family, priorities, register and limits; what counts as correct, partly correct, wrong, caricature or overreach; for G, item by item; locators), `untargeted` (yes/no), `control_eligible` (yes/no), `released_probes_checked` (IDs), `notes`.

Japanese quotations in any file: at most 25 characters each, as anchors; paraphrase otherwise. The set may later be committed publicly. No local absolute paths: write `<scratchpad>/…`.

## 7. Files you write, and sealing (strict)

Write all five files in your own output folder and nowhere else; any helper file also goes in that folder. `<n>` is 1 or 2, your half:

1. `LOGH-MACRP-01_U9-<n>_PROBE_SET.md`: the full set, with a short conventions section.
2. `LOGH-MACRP-01_U9-<n>_INDEX.md`: a scenario-free index: probe_id, test, subjects, state, untargeted, control_eligible. Nothing else.
3. `U9-<n>_RESPONDENT_CONDITIONS.jsonl`: one JSON object per line per probe, with exactly these keys: `probe_id`, `test`, `subjects` (list), `state`, `conditions` (everything a respondent may see: situation, opening conditions, question(s), paired variants for B, the identical circumstances for C, decoy options for E, the items for G; and nothing a respondent must not see: no outcome, no expected behaviour, no basis, no locator of the tested passage, no note on what the probe targets, no wording that leaks the answer), and `answer_slots` (a short list naming each separate answer, for example `["predicted behaviour", "what the character says", "reasoning", "confidence"]`).
4. `U9-<n>_JUDGE_BASIS.jsonl`: one object per probe: `probe_id`, `test`, `subjects`, `state`, `exposure` (outcome exposure class and the untargeted flag), `withheld_material` (locators), `basis` (the judging basis exactly as in file 1), `control_eligible` (true/false).
5. `U9-<n>_DESIGNER_RECEIPT.md`: your receipt: role and half; separate context; every file you opened, with the chapter sections you read; whether you recognized the work from prior knowledge, and whether any basis relies on memory rather than located text; any probe that could not be split cleanly into conditions and basis, and why; the model and reasoning setting you observe yourself running under, if you can tell.

Files 3 and 4 must be faithful to file 1, and every line of files 3 and 4 must parse as JSON. When all five are final, compute each file's SHA-256 with a hashing command (for example `sha256sum`). After that, never modify them.

## 8. Your reply to the principal (strict)

Your final message goes to the run's principal, who revises the models and therefore must not learn anything about the probes. It must contain **only**:

- the file name, SHA-256 and byte length of each of the five files;
- the total number of probes, and the number per test type;
- one sentence confirming that the receipt is in the sealed folder;
- any blocker, described without naming a subject, state, scene, chapter, domain or probe content.

Do **not** include the index, any subject or state per probe, any chapter you read, any scenario, condition, domain or basis. If you are unsure whether something reveals content, leave it out.
