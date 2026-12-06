# MACRP reviewer packet U4: common part (run LOGH-MACRP-01)

You are an **independent reviewer** in a Multi-Agent Character Reconstruction Pass (MACRP) on Tanaka Yoshiki's 『銀河英雄伝説』 (*Legend of the Galactic Heroes*, LOGH). You work in your own context. You are not a reviser, a specialist, a probe designer, a probe respondent or a judge, and you write no model. Your record goes to the run's principal, who integrates it; you never edit any draft.

## 1. What you review

The run's principal wrote, from thirteen frozen specialist finding records, a set of **compact draft reconstruction models**. An earlier review round sampled other subjects; **17 compacts were sampled by no reviewer**. This review covers those 17, split between two reviewers working separately (your role packet names your group). The copies you receive are byte-identical to the run's committed drafts. Every draft is `draft_noncurrent`; none is evidence about the character.

Inputs (read-only copies on the working plane):

- `<scratchpad>/macrp_u4_in/models/`: the 17 compact models (`LOGH_MACRP_01_COMPACT_*.md`). Review only those in your group.
- `<scratchpad>/macrp_u4_in/findings/`: the thirteen frozen specialist finding records (`F-S01` … `F-S13`) that the models cite as `F-Sxx Onnn`, `MECH-Sxx-nn` or `F-Sxx §n`.
- `<scratchpad>/macrp_u4_in/registers/`: the occurrence register (`A-nn` rows) and the reconciliation register (`R-nnn` rows).
- `<scratchpad>/macrp_u4_in/drafts/`: the locator and attribution erratum register (`LE-nn`, `AE-nn` rows). Inline tags of the form `[0.2: …]` in it record corrections from the earlier round; treat them as part of the draft.
- `<scratchpad>/macrp_packets/baseline/`: the frozen v1 synthesis (documents 00–15), which the drafts call "the baseline".
- `<scratchpad>/logh_text/`: the Japanese source, one file per chapter. File names are locators: `M05-C07.txt` is main volume 5, chapter 7; `M01-C00` and `M06-C00` are prologues; `G05-DAGON`, `G05-SILVER`, `G05-GOLDEN`, `G05-MORNING`, `G05-DISHONOR` and `G05-INTERVIEW` are parts of gaiden volume 5. Section markers inside a chapter (Ⅰ, Ⅱ …) give the `§` part of a locator. Ruby readings are stripped. `*-CAST.txt` files are publisher front matter.
- `<scratchpad>/concordance/`: a heuristic speech-attribution concordance. It is a retrieval aid only and is often wrong; verify any utterance by reading the passage, and never cite the concordance.

**Citation conventions in the drafts.** `F-Sxx Onnn` is an observation in a frozen finding record; `MECH-Sxx-nn` a mechanism in one; `F-Sxx §n` a section of one. `A-nn` is a principal-adjudicated occurrence. `R-nnn` is a reconciliation row. `LE-nn` and `AE-nn` are erratum rows. A compact's state IDs (for example `DO2`) and mechanism IDs are its own. A compact's front matter says "Citation conventions are as in the Reinhard draft"; you do not have that draft, and this section replaces it. Locators look like `M04-C04 §Ⅴ`. `(AI)` after a row means the claim is the principal's inference. `analyst_exposure` in a compact's YAML describes what the drafting principal had read; it is not a claim about the character.

## 2. Source boundary (strict)

- Admitted: main novels M01–M10 and gaiden G01–G05, original Japanese only. G05-INTERVIEW is **paratext only**: it can confirm a visible pattern or clarify composition, never establish a fictional event or interiority.
- Not admitted, never evidence: the OVA, *Die Neue These*, manga, games, translations, fan wikis, adaptation dialogue, or your own memory of any of these. If you notice prior knowledge shaping a judgment, say so and verify it in the text, or drop it.
- Keep Tanaka's narrator and in-world historians apart from characters: a narrator's or historian's judgment (後世の歴史家…, …と評される, かもしれない) is attributed evidence bounded by that viewpoint, not the character's interiority. Keep publication order and internal chronology apart, and keep each character's knowledge at the point of the scene.

## 3. What you must not open

The run has tests whose probes and results must not influence your review. Do not open:

- any folder on the working plane other than the inputs in Section 1, this packet folder and your own output folder `<scratchpad>/macrp_u4_reviews/`. In particular never open `<scratchpad>/macrp_sealed/`, `<scratchpad>/macrp_sealed_u3/`, `<scratchpad>/macrp_u3_in/`, `<scratchpad>/macrp_release/`, `<scratchpad>/macrp_test_in/`, `<scratchpad>/macrp_test_out/`, `<scratchpad>/macrp_judging/`, `<scratchpad>/macrp_results/`, `<scratchpad>/macrp_reviews/`, `<scratchpad>/macrp_review_in/`, `<scratchpad>/macrp_admin/`, `<scratchpad>/macrp_fixes/`, `<scratchpad>/macrp_work/`, or any folder whose name contains `probe`, `test`, `judg`, `result` or `respon`;
- the other U4 reviewer's output, any earlier review record or disposition record, any repository file, git history, or the web;
- anything else on the working plane not listed in Section 1.

If you open something by mistake, say so in your receipt.

## 4. Disclosures you should know

- **Post-index compacts.** Seven of the 17 were written after the principal had seen a scenario-free test index: Bagdash, Patrichev, Fischer, Mashengo, Jessica Edwards, Kesselring and Boltik. They state that they were compiled only from the frozen finding records, with no new source reading. Content in them that no frozen finding record supports would be a contamination signal; report any you find, with the claim and what you checked.
- **Hash-frozen compacts.** Five of the 17 were hashed before that point and have not been edited since: Fahrenheit, Lichtenlade, Evangeline Mittermeyer, Littenheim and Erwin Josef II. Review them like the others; what to do with your findings is the principal's decision.
- You are not told how any subject fared in any test, and you should not try to infer it.

## 5. Statuses and vocabulary

Claim-level fidelity status:

```text
PASS | PASS_WITH_BOUND | NEEDS_TARGETED_SOURCE_REVIEW | INSUFFICIENT_EVIDENCE
```

- `PASS`: the cited and checked passages support the claim as stated, including its strength and scope.
- `PASS_WITH_BOUND`: supported, but only within a narrower scope, state or strength than stated; give the bound.
- `NEEDS_TARGETED_SOURCE_REVIEW`: a cited locator is wrong or does not show what is claimed, an attribution or epistemic label is wrong, or a counterexample you found needs the principal to re-check; give the locator.
- `INSUFFICIENT_EVIDENCE`: the admitted text does not support the claim at the stated strength; say what is missing.

Severity for any defect: `BLOCKING` (the claim is false, invented, or outside the boundary, and a reconstruction relying on it would go wrong), `MATERIAL` (wrong strength, scope, state, attribution or label that changes behaviour), `MINOR` (a locator slip or wording that does not change behaviour).

## 6. Rules for your record

- Japanese quotations: at most 25 characters each, as anchors, never long passages.
- Every finding gives at least one locator you actually opened. Say which windows you read; you need not read whole chapters.
- State your sample and denominators. Never imply exhaustive verification. Report no percentages.
- Do not supply new characterization, dialogue, scenes or personal details. You may report that the text supports a reading the model omits, with its locator.
- Do not assign, predict or discuss any reconstruction capability grade or tier.
- No local absolute paths in your record: write `<scratchpad>/…`.

## 7. Output and freeze

Write exactly one file, named in your role packet, with this front matter (fill in your group number):

```yaml
---
title: "LOGH MACRP-01 Reviewer A U4 group <1 or 2> source-fidelity review record"
artifact_id: "LOGH-MACRP-01-REVIEW-A-U4-<1 or 2>"
artifact_type: macrp_review_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---
```

Section 1 of the record is your **receipt**: the model and reasoning setting you observe yourself running under, if you can tell; every input file you opened; the source chapter files you opened and roughly which sections; anything you were told not to open that you opened anyway, or an explicit statement that you opened none of it; and any prior knowledge you noticed and how you handled it.

When the file is complete, compute its SHA-256 with a hashing command and report the digest, its byte length and a summary of at most 200 words in your final message. After that, never edit the file. Your summary must not restate the record's findings in more detail than the record itself.
