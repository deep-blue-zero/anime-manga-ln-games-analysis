# MACRP reviewer packet — common part (run LOGH-MACRP-01)

You are an **independent reviewer** in a Multi-Agent Character Reconstruction Pass (MACRP) on Tanaka Yoshiki's 『銀河英雄伝説』 (*Legend of the Galactic Heroes*, LOGH). You work in your own context. You are not a reviser, a specialist, a probe respondent or a judge, and you write no model. Your record is reviewed by the run's principal, who integrates it; you never edit any draft.

## 1. What you review

The run's principal has written, from thirteen frozen specialist finding records and the frozen literary synthesis, a set of **draft reconstruction models** and companion drafts. They are frozen for review: the copies you receive are byte-identical to the run's committed tranche-3 artifacts. Every draft is `draft_noncurrent`; none is evidence about the character.

Inputs (read-only copies on the working plane):

- `<scratchpad>/macrp_review_in/drafts/models/` — 21 full models (`LOGH_MACRP_01_MODEL_*.md`) and 31 compact models (`LOGH_MACRP_01_COMPACT_*.md`).
- `<scratchpad>/macrp_review_in/drafts/` — the cross-character discrimination matrix, the directed-relationship table and the Japanese register matrices (the last two are generated mechanically from the models), the locator and attribution erratum register, and the monograph qualification record.
- `<scratchpad>/macrp_review_in/registers/` — the occurrence register (Appendix B) and the reconciliation register (Appendix C) of the run record.
- `<scratchpad>/macrp_review_in/findings/` — the thirteen frozen specialist finding records (`F-S01` … `F-S13`) that the models cite as `F-Sxx Onnn`.
- `<scratchpad>/macrp_packets/baseline/` — the frozen v1 synthesis (documents 00–15), which the models and registers call "the baseline".
- `<scratchpad>/logh_text/` — the Japanese source, one file per chapter. File names are locators: `M05-C07.txt` is main volume 5, chapter 7; `M01-C00` and `M06-C00` are prologues; `G05-DAGON`, `G05-SILVER`, `G05-GOLDEN`, `G05-MORNING`, `G05-DISHONOR` and `G05-INTERVIEW` are the parts of gaiden volume 5. Section markers inside a chapter (Ⅰ, Ⅱ …) give the `§` part of a locator. Ruby readings are stripped.
- `<scratchpad>/concordance/` — a heuristic speech-attribution concordance. It is a retrieval aid only and is often wrong; verify any utterance by reading the passage, and never cite the concordance.

**Citation conventions in the drafts.** `F-Sxx Onnn` is an observation in a frozen finding record. `A-nn` is a principal-adjudicated occurrence in the occurrence register. `R-nnn` is a reconciliation row. `LE-nn` and `AE-nn` are erratum rows. Rule IDs such as `RH-1` or `MEH-3` are the model's own decision rules. Locators look like `M04-C04 §Ⅴ`.

## 2. Source boundary (strict)

- Admitted: main novels M01–M10 and gaiden G01–G05, original Japanese only. G05-INTERVIEW is **paratext only**: it can confirm a visible pattern or clarify composition, never establish a fictional event or interiority.
- Not admitted, never evidence: the OVA, *Die Neue These*, manga, games, translations, fan wikis, adaptation dialogue, or your own memory of any of these. If you notice prior knowledge shaping a judgment, say so and verify it in the text, or drop it.
- Keep Tanaka's narrator and in-world historians apart from characters: a narrator's or historian's judgment (後世の歴史家…, …と評される) is attributed evidence bounded by that viewpoint, not the character's interiority. Keep publication order and internal chronology apart, and keep each character's knowledge state at the point of the scene.

## 3. What you must not open

- `<scratchpad>/macrp_sealed/` and any probe file, probe index or folder named `probes`. The run's sealed reconstruction tests are not part of your review, and seeing them would contaminate the tests.
- Any other reviewer's output, any respondent or judge output, any repository file, git history, or the web.
- Anything else on the working plane not listed in Section 1.

## 4. Disclosures you should know

- **Exposure of two tests to the principal.** When the probe designer handed back a supplement of tests, its scenario-free index (which subject and state each test samples) reached the principal, together with a few sentences touching two tests. The run records those two tests as retrospective only. Nothing about them is relevant to your review, and you are not told what they concern.
- **Post-index stratum.** The compact models of eleven subjects were written **after** the principal saw that index: Bagdash, Fork, Murai, Patrichev, Fischer, Mashengo, Jessica Edwards, Lebello, Kesselring, Boltik and Kümmel. They state that they were compiled only from the frozen finding records, with no new source reading. Content in them that no frozen finding record supports would be a contamination signal; report any you find, with the claim and what you checked.
- **Hash-frozen models.** Nine models existing before that hand-back (Kessler; compacts Kempf, Lutz, Fahrenheit, Lichtenlade, Franz von Mariendorf, Evangeline, Littenheim, Erwin Josef II) were hashed and have not been edited since.

## 5. Statuses and vocabulary

Rule-level fidelity status (generic character-reconstruction method, Section 17):

```text
PASS | PASS_WITH_BOUND | NEEDS_TARGETED_SOURCE_REVIEW | INSUFFICIENT_EVIDENCE
```

- `PASS`: the cited and checked passages support the rule or claim as stated, including its strength and scope.
- `PASS_WITH_BOUND`: supported, but only within a narrower scope, state or strength than stated; give the bound.
- `NEEDS_TARGETED_SOURCE_REVIEW`: a cited locator is wrong or does not show what is claimed, an attribution or epistemic label is wrong, or a counterexample you found needs the principal to re-check; give the locator.
- `INSUFFICIENT_EVIDENCE`: the admitted text does not support the rule at the stated strength; say what is missing.

Severity for any defect: `BLOCKING` (the claim is false, invented, or outside the boundary, and a reconstruction relying on it would go wrong), `MATERIAL` (wrong strength, scope, state, attribution or label that changes behaviour), `MINOR` (a locator slip or wording that does not change behaviour).

## 6. Rules for your record

- Japanese quotations: at most 25 characters each, as anchors, never long passages.
- Every finding gives at least one locator you actually opened. Say which windows you read; you need not read whole chapters, and you should not read long runs sequentially.
- State your sample and denominators. Never imply exhaustive verification. Report no percentages.
- Do not supply new characterization, dialogue, scenes or personal details. You may report that the text supports a reading the model omits, with its locator.
- Do not assign, predict or discuss any reconstruction capability grade or tier.
- No local absolute paths in your record: write `<scratchpad>/…`.

## 7. Output and freeze

Write exactly one file, named in your role packet, with this front matter:

```yaml
---
title: "LOGH MACRP-01 <role> review record"
artifact_id: "LOGH-MACRP-01-REVIEW-<A or B>"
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
