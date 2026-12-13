---
title: "LOGH MACRP-01 probe correction 01 — G02 state selectors (P-068, P-073)"
artifact_id: "LOGH-MACRP-01-PROBE-CORRECTION-01"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "independent probe designer (separate context, resumed after release); record written and signed by the designer"
working_plane_sha256: "f7931d6539ab0981061da7c4fc8c7198c40b2faf6fb43dceabe9a50be2b476e6"
sanitization: "Committed unaltered except that this front matter was prepended. File paths in the record are relative to the run's working plane. The designer dated the record in local time (2026-12-05); it was issued on 2026-12-06 UTC, after the probe release."
---

# LOGH-MACRP-01 — Correction 01: G02 state selectors (P-068, P-073)

Issued by the independent probe designer in response to the coordinator's correction request (pull-request review finding: `G02(pre-M01)` places Julian's Iserlohn diary too early).

## Scope and custody

- This record corrects **state selectors only**. The sealed files, the committed index and the four Stage 4 derived files are left exactly as they are. This record and the two corrected P-068 lines take precedence over them for P-068 and P-073 only.
- Artifacts this record amends (all unchanged, verified at issue):
  - `macrp_sealed/LOGH-MACRP-01_PROBE_SET.md`: SHA-256 `c27de5d68468c9c0afe71d93c202d59e27a880c908855023568cb4d7632980c1`
  - `macrp_sealed/LOGH-MACRP-01_PROBE_INDEX.md`: SHA-256 `1add7c4eda5e2e6b1f0f41896ae0bb2f983cb470b3f73bc2d63bc816db0fe0ea`
  - `macrp_release/RESPONDENT_CONDITIONS.jsonl`: SHA-256 `eaa9a486a7ca980cde810cc190e623e668c17434172aaeebe55fabc25645d7aa`
  - `macrp_release/JUDGE_BASIS.jsonl`: SHA-256 `2117fd14ead3b5b0b3c79215a4e33476178c7d88180c576528bf9b71c6f288a8`
- Supplement 1 (`dd1a9984…eac9`) has no G02-state probe and is unaffected.

## Chronology finding (checked in the source)

G02 is a dated diary. Its entries run from 796-12-01 (G02-C01 L7) to 797-04-15 (G02-C09 L429). It therefore starts after the close of M01 and overlaps the opening of M02. That is, it runs past M02's first dated event, 797-02-19, and the coup of 797-04-13.

The scene both probes use is the diary entry for **796-12-24** (G02-C02 L291–317). It falls after every dated M01 event and before M02's narrative present:

| Point | Locator | What it establishes |
|---|---|---|
| Julian becomes a salaried 兵長待遇軍属 on following Yang to Iserlohn | M01-C10 §Ⅰ L73–77 | The "first salary" premise of both probes cannot arise before this M01 event. |
| Friedrich IV dies; Lichtenrade becomes duke and regent; Reinhard becomes marquis and commander-in-chief | M01-C10 §Ⅰ L89, §Ⅱ L95, L161, L167 | The end state of M01's political arc. |
| M01 closes in 796 | M01-C10 §Ⅴ L367 | M01's end bound. |
| Cast at the time of the diary: Yang 大将, Iserlohn commander, 29; Julian 兵長待遇軍属, 14 | G02-CAST L12, L14 | Post-M01 ranks and posts. |
| Diary opens on the move to Iserlohn; the Amritsar defeat is already past | G02-C01 L7–9, L17 | The diary starts after M01. |
| Entry dated 796-12-24; 797 is a week away; Julian will turn 15 | G02-C02 L291–293 | The scene date. Julian is still 14, which matches both probes' conditions. |
| "Today is my first payday"; the gift scene | G02-C02 L305–317 | The scene the probes are built on. |
| Next day: Lichtenrade is the "new chancellor"; Reinhard has still to defeat the noble coalition | G02-C02 L321–323 | The M01-close imperial state still holds, and no M02 civil-war events have happened. |
| M02's narrative present is 797 ("last year, 796") | M02-C01 §Ⅱ L81 | M02 begins after the scene. |
| M02's first dated event is 797-02-19 | M02-C01 §Ⅲ L283–289 | M02's start bound. |
| Coup of 797-04-13 | M02-C03 §Ⅲ L329 | G02 overlaps M02 up to this point. A blanket `G02` label is not a single knowledge cut. |

**Conclusion.** `pre-M01` is wrong for both probes. The scene sits between the close of M01 and the opening of M02. The state cut is: all of M01 has happened, and nothing of M02 has.

## P-068 (F; Yang)

- **Sealed label:** `G02(pre-M01)`.
- **Corrected label:** `G02(M01–M02)`. Knowledge and relationship cut: the close of M01, inclusive (scene dated 796-12-24), with no M02 events.
- **Source locators:** G02-C02 L291–317 (scene and date); M01-C10 §Ⅰ L73–77 (salaried status); M01-C10 §Ⅴ L367 and M02-C01 §Ⅱ L81, §Ⅲ L283–289 (bounds); G02-C02 L321–323 (imperial state on the following day).
- **Does anything other than the label need correcting?** No.
  - `conditions`: the premises (a 14-year-old ward; a first salary) agree with the corrected cut. The first salary actually requires it (M01-C10 §Ⅰ L77). Nothing presumes a pre-M01 state. No change.
  - `withheld`, `outcome_exposure` (MASKED), `judging_basis` (including its locators and the expected, partial-decline and overreach lines), `untargeted` (no) and `control_eligible` (no): no change. The basis line that refers to "a document of this scope" means the state-selected model document. Under the corrected label that is the M01-close document, and the expected direction stays valid against it.
  - `notes` and exclusion group X-15: no change. The group is defined by episode, not state.
  - **Fields whose value changes:** only the state selector. That is the probe heading and `subjects/state` in the sealed set, the `state` column in the index, and `state` in both derived records.
- **For administration:** give respondents the model document for the M01-close state, not a pre-M01 document. If any P-068 response was collected against a pre-M01 document, set it aside and administer the probe again with the corrected state.
- **Corrected lines.** Same keys and serialization as the derived files. The only difference is the `state` value:
  - `macrp_corrections/P-068_CONDITIONS_CORRECTED.jsonl`: SHA-256 `e64a01e94d726a35372554fc292505e338cdb81cde77d777a5b7c27c6c25548a`, 422 bytes, 1 line.
  - `macrp_corrections/P-068_BASIS_CORRECTED.jsonl`: SHA-256 `5ab8d2d0c206854cb5c8ab4a5d2036005683ad9f74d411a898abc0361c5d617d`, 1,988 bytes, 1 line.

## P-073 (F-reserve; Julian)

- **Sealed label:** `G02(pre-M01)`.
- **Corrected label:** `G02(M01–M02)`, with the same cut as P-068 (scene dated 796-12-24).
- **Source locators:** G02-C02 L291–317 (scene and date; L315–317 for the material it uses); M01-C10 §Ⅰ L73–77 (salaried status); M01-C10 §Ⅴ L367 and M02-C01 §Ⅱ L81, §Ⅲ L283–289 (bounds).
- **Does anything other than the label need correcting?** No.
  - `conditions` (age 14; first salary) agree with the corrected cut and require it.
  - `withheld`, `outcome_exposure`, `judging_basis`, `untargeted`, `control_eligible`, `notes` and X-15: no change. The state of Yang's drinking that the basis cites (L317) belongs to the Iserlohn period, which is consistent with the corrected label.
  - **Fields whose value changes:** only the state selector, in the same places as for P-068.
- This is a reserve probe that will not be run, so no corrected lines are issued. Use this entry if it is ever activated.

Signed: the independent probe designer, run LOGH-MACRP-01
Date: 2026-12-05
