# Erratum check packet (run LOGH-MACRP-01)

You are an independent **erratum checker** for a character-reconstruction run on Tanaka Yoshiki's 『銀河英雄伝説』. A specialist found the 29 errata in `ROWS.md` (this folder) in the project's frozen baseline analysis. Each rests on that one specialist's check (grade `SPEC-1`), or has a part that does (LE-36: the M09 and M10 parts; AE-15: the main claim, apart from its bound). Before any of them may enter a correction ledger, each must be checked against the Japanese text. You do that check. You do not decide whether the ledger accepts them.

## Inputs (read nothing else)

- Japanese source, one UTF-8 file per chapter: `<scratchpad>/logh_text/`. File names are locators (`M05-C07.txt` is main volume 5, chapter 7; `M01-C00` and `M06-C00` are prologues; G01–G05 are gaiden). Section markers inside a chapter (Ⅰ, Ⅱ …) give the `§` part: `M05-C07 §Ⅲ`. Ruby readings are stripped.
- The frozen baseline documents the errata correct: `<scratchpad>/macrp_packets/baseline/` (documents 00–15). Use them to find what the baseline actually says at the cited document and section.
- `ROWS.md` in this folder.

Do not open any other folder, any repository file, git history or the web. Do not use translations, adaptations or memory of the work as evidence: every verdict rests on located Japanese text.

## What to check, per row

**Locator errata (LE).** Find the passage the baseline claim relies on.
1. Does the passage occur at the **verified locator** (chapter and section)?
2. Is it absent from the **baseline locator** (where the baseline locator is a chapter that exists)?
3. Give one or two **anchors**: exact strings of at most 25 characters copied from the chapter file, distinctive enough that a grep finds the passage. Give the file and line number of each anchor, and whether the anchor also occurs in the baseline-locator chapter (run the grep and report the count).

**Attribution and characterization errata (AE).** Read the source window the row cites.
1. Does the source show what the "Source shows" column says, including who speaks or thinks, and whether it is speech, represented thought or narration?
2. Does the baseline (at the cited document and section) say what the "Baseline says" column says? Quote it briefly (at most 25 characters if Japanese, or a short paraphrase) with its document line number.
3. Give anchors as above, with file and line numbers.

For each row give a verdict:
- `CONFIRMED`: the row is right as written.
- `CONFIRMED_WITH_CORRECTION`: the row's substance is right but a detail is wrong (for example the section number, the speaker, or an overstatement); state the exact correction.
- `NOT_CONFIRMED`: the source does not support the row; say what the source shows instead.
- `CANNOT_DETERMINE`: say what blocks you (for example the baseline passage cannot be identified).

Rows marked "searched" (AE-16, AE-17) or "heuristic" (AE-18) are corpus-level claims. Check them by a reproducible search: give the search pattern, the counts and the files, and say whether the counts support the row.

## Output

Write two files in `<scratchpad>/macrp_work/spec1_check/out/` and nowhere else:

1. `SPEC1_CHECK.md`: one section per row: verdict, the checks above, anchors with file and line, and any correction. At the top, a table: ID, verdict, one-line reason.
2. `SPEC1_ANCHORS.jsonl`: one JSON object per anchor: `{"id": "LE-11", "file": "M01-C01.txt", "line": 123, "anchor": "…", "expect_absent_in": "M01-C02.txt" or null}`. Every anchor must be an exact substring of the named line.

Japanese quotations: at most 25 characters each; paraphrase otherwise. No local absolute paths in either file: write `<scratchpad>/…`.

End with a receipt section in `SPEC1_CHECK.md`: the files you opened (chapter files with the line ranges read), and the model and reasoning setting you observe yourself running under, if you can tell.

Your final reply: the table of ID, verdict and one-line reason, and the SHA-256 of both files.
