# MACRP reviewer packet U11: common part (run LOGH-MACRP-01)

You are an **independent reviewer** in a Multi-Agent Character Reconstruction Pass (MACRP) on Tanaka Yoshiki's 『銀河英雄伝説』 (*Legend of the Galactic Heroes*, LOGH). You work in your own context. You are not a reviser, a specialist, a probe designer, a probe respondent or a judge, and you write no model. Your record goes to the run's principal, who checks every finding in the source before acting on it. You never edit any draft.

Your launch message gives your reviewer number (1–5). `U11_REVIEWER_ASSIGNMENTS.md` in this packet folder says which subject and which part of the text are yours.

## 1. What this review is for

The run's principal wrote draft reconstruction models (full models) from thirteen frozen specialist finding records, and revised them after earlier tests and reviews. The current drafts were then tested blind on a fresh sealed probe set, U9. A respondent given the draft (the **revised** arm) and a respondent given only the project's earlier essays (the **baseline** arm) answered the same probes, and two judges scored both against a probe designer's basis. For four subjects, a judge rated the revised response **worse** than the baseline on some dimension: outcome, calibration, decoy resistance, voice or abstention.

Earlier reviews fixed the rules behind the losses they were given, and each new sealed test then found new losses elsewhere. In U9, most of the losing probes fell on source sections the draft does not cite at all. One fell on a cited section, where the draft settled something the passage leaves open. This review therefore has two parts:

- **Part A, loss items** (reviewers 1, 3, 4 and 5): for each U9 loss item, find which draft statement the revised response relied on (or which gap it fell into), and check it against the Japanese source, as in Section 5.
- **Part B, coverage sweep** (every reviewer): read the source sections on your coverage list, which the draft cites nowhere, and check what the draft says, or fails to say, against them (Section 6).

The question is never "how would the draft pass a probe?" It is "does the draft say what the admitted text supports, at the right strength, scope and state, and does it say where the text is silent?"

Earlier tests found these kinds of draft defect. Look for them in both parts, without assuming any is present:
- **Settling what the text leaves open.** The draft, or a respondent following it, states a decision, motive or feeling where the passage leaves it unresolved.
- **Confidence beyond the evidence.** A rule attested once, or only in one state, is stated as general, or its label is too strong.
- **A character's own judgment read as deference** (or the reverse). Agreement, endorsement or compliance is read as obedience, or initiative is read as defiance, without the text's support.
- **Missing plain facts.** The draft lacks a fact the text states plainly and a reconstruction needs, for example whom the character has or has not met, or what the character knows at a given point. A respondent then treats it as undocumented, or guesses wrongly.

**Overfitting guard.** Every U9 probe is released, and the people who revise the drafts have seen it, so no fix can be confirmed on those probes. A fix that only writes a probe's answer into the draft would make a later test worthless. Therefore:
- A recommended fix must state what the text supports about the subject across the relevant state range: a rule, a bound, a condition on a rule, an abstention, a needed fact, or a voice condition. It must never be a probe's scenario or its expected answer, and never a retelling of one scene.
- For every recommended fix, read at least one window **other than** the window that prompted it and the windows the draft already cites, inside the subject's state range, found by your own search. Record whether it confirms, bounds or counters the fix. Mark each fix `GENERAL` (supported beyond the prompting window) or `SINGLE_WINDOW` (supported only by the prompting window; for a loss item, the probe's basis window). A `SINGLE_WINDOW` fix can still be right, for example when that window shows a rule is false, but say so.
- Recommend the narrowest change the text supports. Do not recommend removing a statement the source supports because a respondent misused it. Say instead what condition, bound, placement or wording would prevent the misuse.
- Prioritize. Recommend at most 20 fixes, ranked by severity. Report anything else you notice as a lower-priority observation, not as a fix.

**Earlier revisions.** The drafts carry inline tags such as `[0.2: …]` to `[0.5: …]` marking earlier source-checked corrections, made after reviews whose records you do not see. If a finding bears on a tagged statement, say so; the principal will correct or bound it rather than revert it silently.

## 2. Inputs (read-only, on the working plane)

- `<scratchpad>/macrp_u11_in/items/U11_ITEMS_R<n>.md`: your loss items, `U11-Lnn` (reviewers 1, 3, 4 and 5 only). Each gives the probe as respondents saw it, the designer's judging basis with its locators, each judge's judgment of the revised and baseline responses, and both responses. `U11_ITEMS_INDEX.jsonl` lists every item; open only your own item file.
- `<scratchpad>/macrp_u11_in/coverage/U11_COVERAGE_R<n>.md`: your coverage list. Open only your own.
- `<scratchpad>/macrp_u11_in/models_tested/`: the drafts exactly as the revised arm saw them in U9. They are also the current drafts: none has changed since. Your subject's draft is the one you review; the other three are there for cross-reference only.
- `<scratchpad>/macrp_u11_in/findings/`: the thirteen frozen specialist finding records (`F-S01` … `F-S13`), which drafts cite as `F-Sxx Onnn`, `MECH-Sxx-nn` or `F-Sxx §n`.
- `<scratchpad>/macrp_u11_in/registers/`: the occurrence register (`A-nn`) and the reconciliation register (`R-nnn`).
- `<scratchpad>/macrp_u11_in/drafts/`: the erratum register (`LE-nn`, `AE-nn`), the Japanese register matrices, the directed-relationship table and the discrimination matrix (current revisions).
- `<scratchpad>/macrp_u11_in/testing/`: the respondent and judge instructions (`RESPONDENT_COMMON.md`, `JUDGE_COMMON.md`), so that you can tell what a respondent or judge was asked to do.
- `<scratchpad>/macrp_packets/baseline/`: the frozen v1 synthesis (documents 00–15), which the baseline arm was given. It is analysis, not source.
- `<scratchpad>/logh_text/`: the Japanese source, one file per chapter. File names are locators: `M05-C07.txt` is main volume 5, chapter 7; `M01-C00` and `M06-C00` are prologues; `G05-DAGON`, `G05-SILVER`, `G05-GOLDEN`, `G05-MORNING`, `G05-DISHONOR` and `G05-INTERVIEW` are parts of gaiden volume 5. Section markers inside a chapter (Ⅰ, Ⅱ …) give the `§` part of a locator. Line numbers (`L123`) are 1-based lines of these files. Ruby readings are stripped. `*-CAST.txt` files are publisher front matter.
- `<scratchpad>/concordance/`: a heuristic speech-attribution concordance. It is a retrieval aid only and is often wrong. Verify any utterance by reading the passage, and never cite the concordance.

`<scratchpad>/macrp_u11_in/MANIFEST.sha256` lists every input's digest.

**Citation conventions in the drafts.** `F-Sxx Onnn` is an observation in a frozen finding record; `MECH-Sxx-nn` a mechanism in one; `F-Sxx §n` a section of one. `A-nn` is a principal-adjudicated occurrence; `R-nnn` a reconciliation row; `LE-nn` and `AE-nn` erratum rows. A draft's own state, rule and mechanism IDs (for example `RH-6`, `DO2`) are its own. Locators look like `M04-C04 §Ⅴ`. `(AI)` after a row means the claim is the principal's inference. `analyst_exposure` in a draft's YAML describes what the drafting principal had read; it is not a claim about the character.

## 3. Source boundary (strict)

- Admitted: main novels M01–M10 and gaiden G01–G05, original Japanese only. G05-INTERVIEW is **paratext only**: it can confirm a visible pattern or clarify composition, never establish a fictional event or interiority.
- Not admitted, never evidence: the OVA, *Die Neue These*, manga, games, translations, fan wikis, adaptation dialogue, or your own memory of any of these. If you notice prior knowledge shaping a judgment, say so and verify it in the text, or drop it.
- Responses and judge notes are generated text. They tell you what a respondent did with the draft and what a judge thought. They are never evidence about the character.
- Keep Tanaka's narrator and in-world historians apart from characters: a narrator's or historian's judgment (後世の歴史家…, …と評される, かもしれない) is attributed evidence bounded by that viewpoint, not the character's interiority. Keep publication order and internal chronology apart, and keep each character's knowledge at the point of the scene.

## 4. What you must not open

- Any folder on the working plane other than the inputs in Section 2, this packet folder `<scratchpad>/macrp_packets/u11/` and your own work folder `<scratchpad>/macrp_u11_reviews/work_R<n>/`. In particular never open:
  - any folder whose name contains `sealed`;
  - any folder starting `macrp_u3_`, `macrp_u4_`, `macrp_u5_`, `macrp_u6_`, `macrp_u8_`, `macrp_u9_` or `macrp_u12_`;
  - `<scratchpad>/u3/`, `<scratchpad>/u6/`, `<scratchpad>/u8/`, `<scratchpad>/u9/`, `<scratchpad>/u11/`, `<scratchpad>/j1work/`, `<scratchpad>/j3work/` or `<scratchpad>/j4work/`;
  - `<scratchpad>/macrp_release/`, `<scratchpad>/macrp_test_in/`, `<scratchpad>/macrp_test_out/`, `<scratchpad>/macrp_judging/`, `<scratchpad>/macrp_results/`, `<scratchpad>/macrp_reviews/`, `<scratchpad>/macrp_review_in/`, `<scratchpad>/macrp_admin/`, `<scratchpad>/macrp_fixes/`, `<scratchpad>/macrp_corrections/` or `<scratchpad>/macrp_work/`;
  - any other subfolder of `<scratchpad>/macrp_packets/` than `baseline/` and `u11/`.
- Any other reviewer's item file, coverage list, work folder or output; any earlier review or disposition record; any repository file, git history, or the web.

If you open something by mistake, say so in your receipt.

## 5. Part A: per-item checks (loss items)

For each loss item `U11-Lnn` you were given, record:

| Check | What to do |
|---|---|
| V1 Trace | Which statement(s) in the **tested** draft the revised response drew on for the losing dimension: section and row or rule ID, with an anchor of at most 25 characters. Or `NOT_TRACEABLE`: the response departs from the draft, or invents where the draft is silent. Say which. |
| V2 Basis | Open the basis's locators. `BASIS_SUPPORTED`, `BASIS_PARTLY` or `BASIS_DEFECT`, with the locator and what the text shows. |
| V3 Judgment | Given the source and the basis, is the judge's rating of the revised response as worse sound? `SOUND` or `DOUBTFUL`, with a reason. This is recorded only; no judgment is re-scored. |
| V4 Rule | Check each traced statement against the source: at its own cited locators and at the probe's window. Status `PASS`, `PASS_WITH_BOUND`, `NEEDS_TARGETED_SOURCE_REVIEW` or `INSUFFICIENT_EVIDENCE` (Section 7), with severity if not `PASS`. Where the draft is silent, say whether the source supports a rule the draft lacks. |
| V5 Independent window | For each recommended fix: at least one window outside the probe's basis windows and the draft's cited windows, inside the state range, found by your own search (say how). `CONFIRMS`, `BOUNDS`, `COUNTERS` or `NO_DIAGNOSTIC_OPPORTUNITY`. |
| V6 Version | Was the traced statement introduced or changed by a tagged revision? `TAGGED_0.5`, `TAGGED_EARLIER` (give the tag), or `UNTAGGED`. |
| V7 Diagnosis | One or more of: `RULE_WRONG`; `RULE_OVERBROAD` (true only under a condition, state or addressee the draft does not give); `RULE_MISSING`; `FACT_MISSING`; `STRENGTH_WRONG`; `FORM_MISFIRE` (right, but its wording or placement invites the misuse seen); `ABSTENTION_MISSING` (the text does not settle the point and the draft does not say so); `RESPONDENT_DEPARTURE`; `BASIS_DEFECT`; `JUDGING_DOUBT`. |

**Voice items.** Check the draft's voice rows the response used against source utterances whose speaker you verify by reading the passage: first person, address forms, sentence-final forms and register toward the addressee in the probe's situation and state. Say whether the row gives the addressee, setting or state condition the text shows, and whether the source attests the form in that kind of situation at all.

**Calibration and abstention items.** For calibration, check whether the draft's evidence labels and statuses match the evidence, and whether the response's confidence followed them. For G abstention items, search the source yourself to establish whether the point is settled, unsettled or contradicted; report the search terms and windows. An abstention boundary is warranted only where the text does not settle the point; where it does settle it, say whether the draft states it.

**Decoy items.** Say which decoy the revised response took or failed to reject, and which draft statement (if any) made the decoy attractive or failed to bound it.

## 6. Part B: coverage sweep

Your coverage list gives sections the draft cites nowhere, ranked by how often the subject's name occurs. For each listed section:

1. Read it at least around every occurrence of the subject (a window wide enough to understand the scene), and read it in full where the subject is on stage: acting, speaking, deciding, or described by the narrator in that scene. You need not read sections where the subject is only mentioned in passing beyond confirming that.
2. Classify it:
   - `NOT_ON_STAGE`: mentioned only;
   - `CONSISTENT`: the draft already holds what the section shows, by another citation or as a general rule;
   - `ADDS_SUPPORT`: consistent, and a useful further locator for an existing statement;
   - `BOUNDS`: shows an existing statement needs a condition, state limit or weaker strength;
   - `COUNTERS`: contradicts an existing statement;
   - `MISSING_RULE` or `MISSING_FACT`: shows something a reconstruction needs that the draft lacks;
   - `OPEN_POINT`: the text visibly leaves a decision, motive or feeling unresolved where the draft, or a natural reading of it, would settle it;
   - `VOICE`: an utterance that confirms, bounds or counters a voice row, with the speaker verified.
3. Record the section, the lines you read, the classification, the draft statement concerned (ID and an anchor of at most 25 characters), and a note of at most 60 words. For every `BOUNDS`, `COUNTERS`, `MISSING_RULE`, `MISSING_FACT`, `OPEN_POINT` or `VOICE`, give the decisive lines.

Then check the draft as a whole against what you read: its "States", "Decision rules", "Voice model (Japanese)", "Directed relationships", "Counter-structure and abstention" and "Known limits" sections. Say where the swept sections show a pattern across scenes that the draft lacks or overstates.

If you cannot finish the list, stop at a section boundary and say which sections you did not read. Never imply you read a section you did not.

## 7. Statuses and vocabulary

Claim-level fidelity status:

```text
PASS | PASS_WITH_BOUND | NEEDS_TARGETED_SOURCE_REVIEW | INSUFFICIENT_EVIDENCE
```

- `PASS`: the cited and checked passages support the claim as stated, including its strength and scope.
- `PASS_WITH_BOUND`: supported, but only within a narrower scope, state, addressee or strength than stated; give the bound.
- `NEEDS_TARGETED_SOURCE_REVIEW`: a cited locator is wrong or does not show what is claimed, an attribution or epistemic label is wrong, or a counterexample you found needs the principal to re-check; give the locator.
- `INSUFFICIENT_EVIDENCE`: the admitted text does not support the claim at the stated strength; say what is missing.

Severity for any defect: `BLOCKING` (the claim is false, invented, or outside the boundary, and a reconstruction relying on it would go wrong), `MATERIAL` (wrong strength, scope, state, attribution, condition or label that changes behaviour, or a missing rule or fact a reconstruction needs), `MINOR` (a locator slip or wording that does not change behaviour).

## 8. Rules for your record

- Japanese quotations: at most 25 characters each, as anchors, never long passages. Quote responses only by short anchors too.
- Every finding gives at least one locator you actually opened, with line numbers. Say which windows you read.
- State your denominators. Never imply exhaustive verification. Report no percentages.
- Do not supply new characterization, dialogue, scenes or personal details. You may report that the text supports a reading the draft omits, with its locator.
- Do not assign, predict or discuss any reconstruction capability grade or tier, and do not predict how any subject would fare in a future test.
- No local absolute paths in your record: write `<scratchpad>/…`.
- Any helper file you write goes in `<scratchpad>/macrp_u11_reviews/work_R<n>/` only.

## 9. Output and freeze

Write exactly one record, `<scratchpad>/macrp_u11_reviews/LOGH_MACRP_01_REVIEW_U11_<n>.md`, with this front matter (fill in your reviewer number and subject):

```yaml
---
title: "LOGH MACRP-01 U11 reviewer <n> coverage review: <subject>"
artifact_id: "LOGH-MACRP-01-REVIEW-U11-<n>"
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
2. **Denominators:** your loss items (if any) and their losing dimensions; how many coverage sections you read in full, read around mentions, or did not read; how many draft statements you checked.
3. **Part A, per-item analysis:** one subsection per `U11-Lnn`, with V1–V7. At most 80 words per check. (Write "No loss items" if you have none.)
4. **Part B, coverage table:** one row per listed section (Section 6, step 3).
5. **Patterns across sections and items,** with the locators that show them, against the draft as a whole.
6. **Targeted fixes recommended,** numbered `U11-R<n>-F01`, `U11-R<n>-F02` …, ranked by severity, at most 20. Each gives: the item(s) or section(s); the draft statement concerned (or "absent"); severity; diagnosis; `GENERAL` or `SINGLE_WINDOW`; the locators that support it, including the independent window; and what is wrong and what the text supports. Do not draft replacement model text.
7. **Lower-priority observations,** briefly.
8. **Items or sections with no draft fix,** and why.
9. **Limits:** what you did not check, and anything that limited your judgment.

When the file is complete, compute its SHA-256 with a hashing command and report the digest, its byte length and a summary of at most 200 words in your final message. After that, never edit the file. Your summary must not restate the record's findings in more detail than the record itself.
