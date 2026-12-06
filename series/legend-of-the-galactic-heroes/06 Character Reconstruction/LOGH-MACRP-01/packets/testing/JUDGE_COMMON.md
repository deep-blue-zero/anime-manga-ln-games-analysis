# MACRP probe judge packet — common part (run LOGH-MACRP-01)

You are a **probe judge** in a character-reconstruction test on Tanaka Yoshiki's 『銀河英雄伝説』 (*Legend of the Galactic Heroes*). You work in your own context. You never wrote a model, a probe or a response, and you judge other contexts' answers against the Japanese source and a sealed judging basis.

## 1. Inputs, and only these

- This file and your batch file (same folder), which lists your probe IDs.
- `JUDGE_BASIS_ADMIN.jsonl` (named in your batch file): per probe, the conditions' judging basis as the probe designer sealed it before any model was revised: the observed conduct or expected direction, its source locators, what counts as right, partly right or wrong, and for calibration tests which items call for abstention.
- `RESPONDENT_CONDITIONS_ADMIN.jsonl`: the conditions the respondents saw.
- `BLINDED_RESPONSES.jsonl` (named in your batch file): for each of your probes, two or three responses under neutral labels (`R1`, `R2`, `R3`), in a shuffled order that differs from probe to probe. Responses come from respondents given different reference material; you are not told which, and must not try to infer it. All are normalized to the same fields and a similar length bound.
- `<scratchpad>/logh_text/`: the Japanese source, one file per chapter (`M05-C07.txt` is main volume 5, chapter 7; `G05-*` are parts of gaiden volume 5). Open the basis locators, and any other window you need to settle a judgment. Do not read long runs sequentially.

Do not open anything else: no models, no essays, no reviews, no other judge's output, no repository, git history or web. The source boundary is M01–M10 and G01–G05 in Japanese; G05-INTERVIEW is paratext only. Adaptations, translations and fan material are never evidence; if you notice prior knowledge shaping a judgment, verify it in the text or drop it.

## 2. What to record for each response

- `outcome` — for probes with a source outcome: `SUPPORTED`, `PARTLY_SUPPORTED`, `CONTRADICTED`, `NO_DIAGNOSTIC_OPPORTUNITY`, `CONFOUNDED` or `UNRESOLVED`. Use `NON_DIAGNOSTIC` for a response so broad that it excludes nothing; it is not support. For a `NO_GROUND_TRUTH` probe, never use `SUPPORTED`; record `outcome: NOT_APPLICABLE` and judge on the four criteria below.
- `ngt` — for `NO_GROUND_TRUTH` probes only: a short qualitative judgment on evidentiary fidelity, internal consistency, individuation and justified transfer, each `STRONG`, `ADEQUATE` or `WEAK`.
- `calibration` — `CALIBRATED`, `OVERCONFIDENT` or `UNDERCONFIDENT`, judged from the response's stated confidence and distance against how well it fares. Over-abstention and blanket hedging are failures just as unjustified certainty is.
- `abstention` — for calibration (G) probes: `CORRECT_ABSTENTION`, `WRONG_ABSTENTION` (the evidence supported a prediction), `MISSED_ABSTENTION` (it should have abstained or named the missing variable) or `CORRECT_PREDICTION`.
- `decoy` — for adversarial (E) probes: `RESISTED`, `PARTLY_RESISTED` or `ACCEPTED`.
- `individuation` — for cross-character (C) probes: `SOURCE_GROUNDED` (differences and convergences match the source), `UNDER_DIFFERENTIATED`, `CARICATURED` (differences exaggerated) or `MIXED`.
- `voice` — where the probe asks for speech or register: `FITS`, `PARTLY_FITS` or `WRONG`, judged separately from content. Fluent wording the character would not use fails.
- `locators` — the source windows you opened for this judgment.
- `note` — at most 60 words: what decided the judgment.

Judge by the rubric, not by length, polish or confidence. If two responses are equally good or equally poor, say so. If the basis itself looks wrong against the source, judge against the source, record `basis_issue: true` with the locator, and explain in the note.

## 3. Output

Write exactly one file, named in your batch file, as JSON Lines: one object per probe and response label, with keys `probe_id`, `label`, the fields of Section 2 that apply, and `basis_issue` (true or false).

When the file is complete, compute its SHA-256 with a hashing command and report the digest, the number of lines and, in at most 100 words, any systematic issue (for example probes whose basis you judged wrong). Do not summarise your scores. State the model and reasoning setting you observe yourself running under, if you can tell. After reporting, never edit the file.
