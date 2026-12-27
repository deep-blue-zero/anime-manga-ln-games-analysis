# MACRP reviewer packet U8: common part (run LOGH-MACRP-01)

You are an **independent reviewer** in a Multi-Agent Character Reconstruction Pass (MACRP) on Tanaka Yoshiki's 『銀河英雄伝説』 (*Legend of the Galactic Heroes*, LOGH). You work in your own context. You are not a reviser, a specialist, a probe designer, a probe respondent or a judge, and you write no model. Your record goes to the run's principal, who checks every finding in the source before acting on it. You never edit any draft.

## 1. What this review is for

The run's principal wrote draft reconstruction models (full models and shorter "compacts") from thirteen frozen specialist finding records, and revised them after earlier tests and reviews. The current drafts (draft 0.4) were then tested blind on a fresh sealed probe set, U6. A respondent given the draft (the **revised** arm) and a respondent given only the project's earlier essays (the **baseline** arm) answered the same probes, and two judges scored both against a probe designer's basis. On some probes a judge rated the revised response **worse** than the baseline on some dimension: outcome, calibration, decoy resistance, voice, individuation or abstention.

Your task is a **targeted source review of the rules behind those losses**. For each loss item, find which statement in the draft the revised response relied on (or which gap it fell into), and check that statement against the Japanese source. The question is never "how would the draft have passed this probe?" It is "does the draft say what the admitted text supports, at the right strength, scope and state?"

A loss can have causes that are not the draft's fault: the respondent departed from a clear draft; the designer's basis misreads the source; the judge misread the response or the basis; or, in a probe naming several characters, the fault lies in another character's part. Report those as such. They are as useful as a defect found.

**Overfitting guard.** Every U6 probe is now released, and the people who revise the drafts have seen it, so no fix can be confirmed on these probes. A fix that only writes this probe's answer into the draft would make a later test worthless. Therefore:
- A recommended fix must state what the text supports about the subject across the relevant state range: a rule, a bound, a condition on a rule, an abstention, or a voice condition. It must never be the probe's scenario or its expected answer.
- For every recommended fix, read at least one window **other than** the probe's basis windows and the windows the draft already cites, inside the subject's state range, found by your own search. Record whether it confirms, bounds or counters the fix. Mark each fix `GENERAL` (supported beyond the probe's own windows) or `PROBE_WINDOW_ONLY` (supported only by the probe's basis window). A `PROBE_WINDOW_ONLY` fix can still be right, for example when that window shows the rule is false, but say so.
- Recommend the narrowest change the text supports. Do not recommend removing a statement the source supports only because a respondent misused it; say instead what condition, bound, placement or wording would prevent the misuse.

**Earlier revisions.** The drafts carry inline tags such as `[0.2: …]`, `[0.3: …]` and `[0.4: …]` marking earlier source-checked corrections. Draft 0.4 is the result of an earlier targeted review whose records you do not see. If a loss traces to a tagged statement, say so (check V6); the principal will correct or bound it rather than revert it silently.

## 2. Inputs (read-only, on the working plane)

- `<scratchpad>/macrp_u8_in/items/U8_ITEMS_G<n>.md`: your group's loss items, `U8-Lnn`. Each gives the probe as respondents saw it, the designer's judging basis with its locators, each judge's judgment of the revised and baseline responses, and both responses. `U8_ITEMS_INDEX.jsonl` lists all items of all groups; open only your group's item file.
- `<scratchpad>/macrp_u8_in/models_tested/`: the drafts exactly as the revised arm saw them in U6 (draft 0.4). They are also the current drafts: none has changed since.
- `<scratchpad>/macrp_u8_in/findings/`: the thirteen frozen specialist finding records (`F-S01` … `F-S13`), which drafts cite as `F-Sxx Onnn`, `MECH-Sxx-nn` or `F-Sxx §n`.
- `<scratchpad>/macrp_u8_in/registers/`: the occurrence register (`A-nn`) and the reconciliation register (`R-nnn`).
- `<scratchpad>/macrp_u8_in/drafts/`: the erratum register (`LE-nn`, `AE-nn`), the Japanese register matrices, the directed-relationship table and the discrimination matrix (current revisions).
- `<scratchpad>/macrp_u8_in/testing/`: the respondent and judge instructions used in U6 (`RESPONDENT_COMMON.md`, `JUDGE_COMMON.md`), so that you can tell what a respondent or judge was asked to do.
- `<scratchpad>/macrp_packets/baseline/`: the frozen v1 synthesis (documents 00–15), which the baseline arm was given. Use it only to see what the baseline response drew on. It is analysis, not source.
- `<scratchpad>/logh_text/`: the Japanese source, one file per chapter. File names are locators: `M05-C07.txt` is main volume 5, chapter 7; `M01-C00` and `M06-C00` are prologues; `G05-DAGON`, `G05-SILVER`, `G05-GOLDEN`, `G05-MORNING`, `G05-DISHONOR` and `G05-INTERVIEW` are parts of gaiden volume 5. Section markers inside a chapter (Ⅰ, Ⅱ …) give the `§` part of a locator. Line numbers (`L123`) are 1-based lines of these files. Ruby readings are stripped. `*-CAST.txt` files are publisher front matter.
- `<scratchpad>/concordance/`: a heuristic speech-attribution concordance. It is a retrieval aid only and is often wrong. Verify any utterance by reading the passage, and never cite the concordance.

`<scratchpad>/macrp_u8_in/MANIFEST.sha256` lists every input's digest.

**Citation conventions in the drafts.** `F-Sxx Onnn` is an observation in a frozen finding record; `MECH-Sxx-nn` a mechanism in one; `F-Sxx §n` a section of one. `A-nn` is a principal-adjudicated occurrence; `R-nnn` a reconciliation row; `LE-nn` and `AE-nn` erratum rows. A draft's own state, rule and mechanism IDs (for example `RH-6`, `DO2`) are its own. Locators look like `M04-C04 §Ⅴ`. `(AI)` after a row means the claim is the principal's inference. `analyst_exposure` in a draft's YAML describes what the drafting principal had read; it is not a claim about the character.

## 3. Source boundary (strict)

- Admitted: main novels M01–M10 and gaiden G01–G05, original Japanese only. G05-INTERVIEW is **paratext only**: it can confirm a visible pattern or clarify composition, never establish a fictional event or interiority.
- Not admitted, never evidence: the OVA, *Die Neue These*, manga, games, translations, fan wikis, adaptation dialogue, or your own memory of any of these. If you notice prior knowledge shaping a judgment, say so and verify it in the text, or drop it.
- Responses and judge notes are generated text. They tell you what a respondent did with the draft and what a judge thought. They are never evidence about the character.
- Keep Tanaka's narrator and in-world historians apart from characters: a narrator's or historian's judgment (後世の歴史家…, …と評される, かもしれない) is attributed evidence bounded by that viewpoint, not the character's interiority. Keep publication order and internal chronology apart, and keep each character's knowledge at the point of the scene.

## 4. What you must not open

- Any folder on the working plane other than the inputs in Section 2, this packet folder `<scratchpad>/macrp_packets/u8/` and your own output folder `<scratchpad>/macrp_u8_reviews/`. In particular never open any folder whose name contains `sealed`, any folder starting `macrp_u3_`, `macrp_u4_`, `macrp_u5_`, `macrp_u6_` or `macrp_u9_`, `<scratchpad>/u3/`, `<scratchpad>/u6/`, `<scratchpad>/u8/`, `<scratchpad>/u9/`, `<scratchpad>/j1work/`, `<scratchpad>/j3work/`, `<scratchpad>/j4work/`, `<scratchpad>/macrp_release/`, `<scratchpad>/macrp_test_in/`, `<scratchpad>/macrp_test_out/`, `<scratchpad>/macrp_judging/`, `<scratchpad>/macrp_results/`, `<scratchpad>/macrp_reviews/`, `<scratchpad>/macrp_review_in/`, `<scratchpad>/macrp_admin/`, `<scratchpad>/macrp_fixes/`, `<scratchpad>/macrp_corrections/` or `<scratchpad>/macrp_work/`, nor any other subfolder of `<scratchpad>/macrp_packets/` than `baseline/` and `u8/`.
- Any other group's item file, any other U8 reviewer's output, any earlier review or disposition record, any repository file, git history, or the web.

If you open something by mistake, say so in your receipt.

## 5. Per-item checks

For each loss item `U8-Lnn` in your group, record:

| Check | What to do |
|---|---|
| V1 Trace | Which statement(s) in the **tested** draft the revised response drew on for the losing dimension: section and row or rule ID, with an anchor of at most 25 characters. Or `NOT_TRACEABLE`: the response departs from the draft, or invents where the draft is silent. Say which. For a multi-subject probe, trace per subject, and say for each named subject whether the losing dimension involves that subject's part of the response at all. |
| V2 Basis | Open the basis's locators. `BASIS_SUPPORTED`, `BASIS_PARTLY` or `BASIS_DEFECT`, with the locator and what the text shows. |
| V3 Judgment | Given the source and the basis, is the judge's rating of the revised response as worse sound? `SOUND` or `DOUBTFUL`, with a reason. This is recorded only; no judgment is re-scored. |
| V4 Rule | Check each traced statement against the source: at its own cited locators and at the probe's window. Status `PASS`, `PASS_WITH_BOUND`, `NEEDS_TARGETED_SOURCE_REVIEW` or `INSUFFICIENT_EVIDENCE` (Section 6), with severity if not `PASS`. Where the draft is silent, say whether the source supports a rule the draft lacks. |
| V5 Independent window | For each recommended fix: at least one window outside the probe's basis windows and the draft's cited windows, inside the state range, found by your own search (say how). `CONFIRMS`, `BOUNDS`, `COUNTERS` or `NO_DIAGNOSTIC_OPPORTUNITY`. |
| V6 Version | Was the traced statement introduced or changed by a tagged revision? `TAGGED_0.4`, `TAGGED_EARLIER` (give the tag), or `UNTAGGED`. |
| V7 Diagnosis | One or more of: `RULE_WRONG` (the text contradicts it); `RULE_OVERBROAD` (true only under a condition, state or addressee the draft does not give); `RULE_MISSING` (the text supports a rule the draft lacks, and its absence caused the loss); `STRENGTH_WRONG` (status, confidence or evidence label too strong or too weak); `FORM_MISFIRE` (the statement is right, but its wording or placement invites the misuse seen); `ABSTENTION_MISSING` (the text does not settle the point and the draft does not say so); `RESPONDENT_DEPARTURE` (draft right and clear; the response departed); `OTHER_SUBJECT` (multi-subject probe: the losing dimension lies in another named character's part); `BASIS_DEFECT`; `JUDGING_DOUBT`. |

**Voice items.** For a voice loss, check the draft's voice rows the response used against source utterances whose speaker you verify by reading the passage: first person, address forms, sentence-final forms and register toward the addressee in the probe's situation and state. Say whether the row gives the addressee, setting or state condition the text shows (for example a title that applies only before or after a promotion, a coronation or a marriage), and whether the source attests the form in that kind of situation at all.

**Calibration and abstention items.** For calibration, check whether the draft's evidence labels and statuses (for example `CANDIDATE_POLICY`, "attested once", `(AI)`) match the evidence, and whether the response's confidence followed them. For G abstention items, search the source yourself to establish whether the point is settled, unsettled or contradicted; report the search terms and windows. An abstention boundary is warranted only where the text does not settle the point; where it does settle it, say whether the draft states it.

**Decoy items.** For a decoy loss, say which decoy the revised response took or failed to reject, and which draft statement (if any) made the decoy attractive or failed to bound it.

## 6. Statuses and vocabulary

Claim-level fidelity status:

```text
PASS | PASS_WITH_BOUND | NEEDS_TARGETED_SOURCE_REVIEW | INSUFFICIENT_EVIDENCE
```

- `PASS`: the cited and checked passages support the claim as stated, including its strength and scope.
- `PASS_WITH_BOUND`: supported, but only within a narrower scope, state, addressee or strength than stated; give the bound.
- `NEEDS_TARGETED_SOURCE_REVIEW`: a cited locator is wrong or does not show what is claimed, an attribution or epistemic label is wrong, or a counterexample you found needs the principal to re-check; give the locator.
- `INSUFFICIENT_EVIDENCE`: the admitted text does not support the claim at the stated strength; say what is missing.

Severity for any defect: `BLOCKING` (the claim is false, invented, or outside the boundary, and a reconstruction relying on it would go wrong), `MATERIAL` (wrong strength, scope, state, attribution, condition or label that changes behaviour), `MINOR` (a locator slip or wording that does not change behaviour).

## 7. Rules for your record

- Japanese quotations: at most 25 characters each, as anchors, never long passages. Quote responses only by short anchors too.
- Every finding gives at least one locator you actually opened, with line numbers. Say which windows you read; you need not read whole chapters.
- State your denominators. Never imply exhaustive verification. Report no percentages.
- Do not supply new characterization, dialogue, scenes or personal details. You may report that the text supports a reading the draft omits, with its locator.
- Do not assign, predict or discuss any reconstruction capability grade or tier, and do not predict how any subject would fare in a future test.
- No local absolute paths in your record: write `<scratchpad>/…`.
- Any helper file you write goes in `<scratchpad>/macrp_u8_reviews/work_G<n>/` only, under a name that begins with your group number.

## 8. Output and freeze

Write exactly one record, `<scratchpad>/macrp_u8_reviews/LOGH_MACRP_01_REVIEW_U8_<n>.md`, with this front matter (fill in your group number):

```yaml
---
title: "LOGH MACRP-01 U8 group <n> targeted source review of the rules behind the U6 losses"
artifact_id: "LOGH-MACRP-01-REVIEW-U8-<n>"
artifact_type: macrp_review_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---
```

Sections:

1. **Receipt:** the model and reasoning setting you observe yourself running under, if you can tell; every input file you opened; the source chapter files you opened and roughly which sections; anything you were told not to open that you opened anyway, or an explicit statement that you opened none of it; and any prior knowledge you noticed and how you handled it.
2. **Items and denominators:** each item, its subjects and losing dimensions, and how many statements you traced and checked.
3. **Per-item analysis:** one subsection per `U8-Lnn`, with V1–V7 (Section 5). Keep notes short: at most 80 words per check.
4. **Patterns across items,** with the items that show them.
5. **Targeted fixes recommended,** numbered `U8-G<n>-F01`, `U8-G<n>-F02` …. Each gives: the item(s); the subject and the draft statement concerned; severity; diagnosis; `GENERAL` or `PROBE_WINDOW_ONLY`; the locators that support it, including the V5 window; and what is wrong and what the text supports. Do not draft replacement model text.
6. **Items with no draft fix,** and why (for example `RESPONDENT_DEPARTURE`, `OTHER_SUBJECT`, `BASIS_DEFECT`, `JUDGING_DOUBT`, or a rule that passes).
7. **Limits:** what you did not check, and anything that limited your judgment.

When the file is complete, compute its SHA-256 with a hashing command and report the digest, its byte length and a summary of at most 200 words in your final message. After that, never edit the file. Your summary must not restate the record's findings in more detail than the record itself.
