---
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# U14 · How to audit this test

This directory contains process records for one bounded comparison. The [test plan](../../packets/u14/U14_TEST_PLAN.md) fixes the allocation, comparisons and decision rule. The [draft freeze](FREEZE.json) identifies the Git blobs used. No file here is a current model or a literary source. Responses are synthetic. No text from a response, judgment or prompt establishes what happened in a novel.

## Order and custody

1. The prelaunch packet hashes and scope predate design. The run record at the seal commit gives nine design digests. The [source review](../../drafts/LOGH_MACRP_01_U13_DISPOSITION_RECORD.md) and [reader checks](../u13_review/U13_VERIFICATION.md) precede the draft freeze. The actual [design files](../../probes/u14/) become available after the freeze publication passes its audit.
2. `RELEASE.json` binds the published head to the nine files. `PRECHECK.json` records eligibility, omissions, locator qualifications and exclusions before answering. The raw definitions are immutable. `source_bounds.json` stores line counts and heading positions for the admitted texts. It contains no prose.
3. `INPUT_OVERLAP.jsonl` records how much of each target answer the two reference inputs already supply. The scripted check separately matches explicit section citations for the named target and item only. A chapter citation may lack section precision. A reference can supply an answer without citing that section or cite it for another reason. Both diagnostics matter.
4. `ADMINISTRATION.json` fixes an independently ordered one-probe batch per arm. For each batch, the prompt is [common](../../packets/u14/U14_RESPONDENT.md). The question consists only of the named subjects, state, conditions and ordered slots from the sealed record. The expected file list includes the question, instructions and every reference available to that respondent. Each return lists access separately. Each batch name maps to a distinct fresh context. Shared filesystem access was restricted by instruction and verified input inventories. There is no independent operating-system access log.
5. The [receipts](receipts/) preserve original submissions. The files under `responses/` are readable copies. See the byte checks below. The stripping and substitution log in `normalization.json` is replayable. Each [judge](../../packets/u14/U14_JUDGE.md) had an independent context, a capsule with normalized responses in shuffled order, and the authorized Japanese fiction. The two panels each cover every administered question. Judge labels repeat across questions. Arm assignments can differ at each use.
6. The [judgment records](judging/) include the exact capsules, notes, locators, ratings and receipts. `BLIND_CHECK.json` gives flags, source dispositions and exclusions before decoding. `KEYS.json` gives seeds and mappings for reproduction after blinding ends.
7. [Comparison records](results/) include item overlaps, exposure declarations, individual comparisons, disagreements and coverage. The original `results/counts.json` reproduces the tests using the **pretest** checks in `CRITERIA.json`. Its embedded subject decisions and movements are intermediate values. The [source check recorded before decoding](BLIND_SOURCE_CHECK.md) preserves an additional qualification under §12.2(b). [Terminal decisions](results/decisions.json) apply it using the same function, without altering the earlier checks. Use **that file** for all 52 decisions and [the results report](RESULTS.md) for the reasons.
8. The [field-by-field table](ITEMS.md) links all 81 items to both independent judges. The comparison code counts every revised loss to baseline for every named target. Control comparisons remain separate. No hypothetical ratings or abstention items are combined into a score.

## Submission and script bytes

The [original receipts](receipts/submissions.jsonl) bind every incoming response before any display conversion. Of the 117 files, 85 are identical under `responses/`. For the other 32, [crlf.jsonl](receipts/crlf.jsonl) carries the exact UTF-8 originals as JSON strings, preserving every carriage return, including the mixed endings in R026. Encoding each decoded `utf8` value as UTF-8 recovers the submitted bytes. In the corresponding display files only, CRLF becomes LF. The [export receipts](receipts/respondents.jsonl) hold both sizes and hashes. The transport verifier checks all originals, exports and parsed values. Judge inputs came from the original submissions.

[SCRIPT_BYTES.json](SCRIPT_BYTES.json) reconciles the precheck hashes for eight scripts with the published versions. A final blank line was removed from each before publication. Adding one LF byte restores each earlier digest. The syntax trees matched. The transport verifier is a later, separate check.

## Reproduction

Use a full clone containing the seal, draft, publication and frozen baseline Git objects. With Python 3.11 or later, standard library only, run from this directory with assertions enabled.

```text
python -B -m unittest discover -s scripts -p "test_*.py"
python -B scripts/verify_transport.py
python -B scripts/verify_blind.py
python -B scripts/replay.py
python -B scripts/terminal_decisions.py
```

The unit tests use artificial examples. The blind verifier checks the references against the recorded chapter and section bounds and the judges’ access declarations. It also checks that each rating cites evidence overlapping the specified item. It reads no key. The replay reads the actual committed bytes and recovers the earlier acceptance table from the pre-revision commit. It verifies the file declarations, arm allocation, questionnaire equality, unique contexts, normalization, blinded labels and coverage. It then regenerates item comparisons, subject liabilities, agreement and the pretest calculation. The last command verifies the locked supplemental source check and regenerates the final decisions. Only Benemünde’s source check changes. Every comparison stays identical. It stops on a mismatch. The scripts read Git objects and files. They do not call a model, issue a new judgment or write a new result.

A successful replay establishes internal reproducibility. Independent evaluation of freshness, the manual overlap readings, source accuracy, competence of a judgment and unreported mental recall remains a separate question. File separation is procedural. The evidence permits no prospective prediction claim, promotion or comparison of model families.
