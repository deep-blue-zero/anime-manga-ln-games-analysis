---
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
---

# Makeine cross-provider analytical audit (PR #777): Crew A independent primary-source reading

This folder publishes the **frozen observation record of Crew A**, the independent primary-source lane of the
cross-provider audit of 負けヒロインが多すぎる！ (雨森たきび, Gagaga Bunko). Crew A read the original Japanese
before seeing the completed analysis under audit.

**Authority.** This is a noncanonical audit artifact. It does not modify, supersede or certify any canonical
Makeine reading, ledger, synthesis, monograph or reconstruction artifact. Its identifiers (CA-CL, CA-EV,
CA-PRED, CA-DX, CA-SYN, CA-CHR, CA-SR and the rest) belong to Crew A only and carry no canonical repository
authority. Crew A assigned **no** reconstruction capability grades.

**Status of the comparison.** Crew A froze its record before any participant was exposed to PR #777, Gemini's
analysis or Crew B. **No comparison was made.** Comparison and adjudication belong to the subsequent
reconciliation stage.

Freeze date 2026-12-05. Coordinator and principal of record: Claude Opus 5.5 (`claude-opus-5-5`), Claude Code
desktop. 40 fresh-context subagents served as principal readers, specialists, critical reviewers and synthesis
authors (see `A_SOURCE_AND_EXECUTION_MANIFEST.md` §8).

## Where to start

1. `07_freeze/F_COMPLETION_REPORT.md`: freeze statement, scope, gaps, unresolved questions and limitations.
2. `06_synthesis/C_LONGITUDINAL_SYNTHESIS.md` (deliverable C): the longitudinal account across the whole corpus.
3. `06_synthesis/D_CHARACTER_EVIDENCE_ASSESSMENT.md` (deliverable D): characters with enough evidence for
   portraits or modelling, with Crew-A dispositions (QUALIFIED_PENDING / DEFERRED_EVIDENCE /
   NOT_QUALIFIED_AT_BOUNDARY).
4. `06_synthesis/E_DIAGNOSTIC_REGISTER.md` (deliverable E): 140 diagnostic entries (CA-DX-NNN) for adjudication.
5. `06_synthesis/SYNTHESIS_REVIEW.md`: the independent review of C, D and E.
6. `04_units/U01_V01/ … U12_V09/` (deliverable B): one accepted `UNIT_RECORD.md` per reading unit. Each unit
   also includes the principal's record, the independent specialist's record, the critical review, the neutral
   state handed to the next unit, and the unit freeze hashes.
7. `A_SOURCE_AND_EXECUTION_MANIFEST.md` (deliverable A): witnesses, concordance, exposure log, participants and
   **errata ER-01…ER-08**. Errata correct the frozen unit records without editing them, so read them alongside
   those records.

Supporting material:
- `05_cumulative/`: the neutral and analytic state carried between units.
- `03_concordance/CONCORDANCE.md`: the work-level concordance of bonus stories and collected stories.
- `PARTICIPANT_BRIEF.md`, `tools/`: the neutral participant packet, prompt templates and deterministic scripts.
- `CHECKPOINT.md`: the execution log.

## Names used in the records

The records abbreviate names as follows:

| Abbreviation | Name |
|---|---|
| N | 温水和彦 |
| Y | 八奈見杏菜 |
| Yk | 焼塩檸檬 |
| Km | 小鞠知花 |
| Kj | 温水佳樹 |
| Ti | 馬剃天愛星 |
| Sk | 志喜屋夢子 |
| Hb | 放虎原ひばり |
| Sa | 桜井弘人 |
| Tk | 月之木古都 |
| Tm | 玉木慎太郎 |
| As | 朝雲千早 |
| Ay | 綾野光希 |
| H | 袴田草介 |
| Hm | 姫宮華恋 |
| Rico | 白玉リコ |
| Gon | 権藤アサミ |
| Am | 甘夏古奈美 |
| Ko | 小抜小夜 |

Source keys: V01–V09 and V08_5 are the novel volumes, SSS is the short-story collection, `BW-*` are the
BOOKWALKER bonus packages, and BWA = BW-ARTWORKS.

Locators take the form `<KEY>:sNNN:pNNNN` (spine item, then line within the reading copy). V05 locators are
line-level because its witness is degraded.

## What is not published here

These items stay in the local audit workspace (`<CREW_A_WORKSPACE>`, see below) and never enter Git:
- `01_extraction/` and `02_reading/`: deterministic extractions and reading copies of the EPUB witnesses (full
  primary-source text and images).
- `03_concordance/bw_vs_sss_diffs.txt`: line diffs of bonus and collected story text (primary-source text).
- `00_reference_snapshot/`: a bounded `git archive` of this repository at the pre-analysis revision
  `5cf01b46786e158a9b56fe88e966d64a9da12aac`, which is already in history.

The records quote short Japanese anchors for evidence. Under `THIRD_PARTY_NOTICES.md`, quoted source text is
excluded from the repository's licence grant.

## Binding to the freeze

`07_freeze/FREEZE_MANIFEST.sha256.txt` is the freeze manifest exactly as frozen. It lists the SHA-256 of all 1,605
workspace files, published or not, and its own SHA-256 is
`827b12c19666808f9e3ba3999d1e2b5404cfea2b779949b81792ca3ccfddf75b`.

`PUBLICATION_MAP.tsv` binds each of the 110 published files to its frozen hash. Before publication, every one of
the 110 workspace files was re-hashed and matched its manifest entry. To meet the repository's tracked-file,
whitespace and publication-hazard controls, publication applied five declared transformations, alone or combined.
None of them changes analytical content.

| Transformation | Files | Change |
|---|---|---|
| `RENAME_SHA256_TO_SHA256_TXT` | 30 | `.sha256` files are published as `.sha256.txt`, because the tracked-file policy allows only listed text extensions. Contents are byte-identical, and the paths inside them still name the workspace originals. |
| `NORMALIZE_CRLF_TO_LF` | 34 | CRLF line endings, written by some agents, became LF. |
| `STRIP_WHITESPACE_ONLY_LINES` | 4 | Lines consisting only of spaces were emptied. |
| `TRIM_EXTRA_NEWLINES_AT_EOF` | 2 | A blank line at the end of the file was removed. |
| `REDACT_LOCAL_ABSOLUTE_PATHS` | 17 | Local absolute paths were replaced by the placeholders below. In `tools/contact_sheets.py`, the absolute font path became `'arial.ttf'`, which the imaging library resolves from the system font directory. |

| Placeholder | Meaning |
|---|---|
| `<CREW_A_WORKSPACE>` | The local Crew A audit workspace (outside Git; this folder's source) |
| `<MAKEINE_SOURCE_ROOT>` | The local folder holding the 26 EPUB witness packages (outside Git) |
| `<LOCAL_REPOSITORY_CHECKOUT>` | The local clone of this repository used to fetch the pre-analysis revision |
| `<LOCAL_ANALYSIS_ROOT>` | The owner's local analysis directory, which held repository checkouts and was outside the barrier |

The map records both the frozen hash and the published hash of every file. The 33 `BYTE_IDENTICAL` files and the
30 renamed files keep their frozen hash. The workspace copies remain the hash-exact frozen originals. To check the
published copies:

```python
import csv, hashlib, pathlib
root = pathlib.Path("series/makeine/audits/MAKEINE_PR777_CREW_A_INDEPENDENT_READING")
for r in csv.DictReader(open(root / "PUBLICATION_MAP.tsv", encoding="utf-8"), delimiter="\t"):
    h = hashlib.sha256((root / r["published_path"]).read_bytes()).hexdigest()
    assert h == r["published_sha256"], r["published_path"]
    if r["transformation"] in ("BYTE_IDENTICAL", "RENAME_SHA256_TO_SHA256_TXT"):
        assert h == r["frozen_sha256"], r["published_path"]
```

## Exposure after the freeze

The freeze record lists every exposure up to the freeze. This publication added the following after it. To
choose the folder location and satisfy the publication controls, the coordinator read:
- `AGENTS.md`;
- the change-integration checklist;
- the tracked-file policy;
- the authority-metadata section of `characters/README.md`;
- the directory names under `series/makeine/` and the three filenames under `series/makeine/audits/`.

No Makeine analytical content and nothing from PR #777 or Crew B was opened. The frozen record does not depend on
any of this exposure.
