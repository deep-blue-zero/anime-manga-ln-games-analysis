---
title: "LOGH MACRP-01 governance proposal: entrypoint registration of the run (not applied)"
artifact_id: "LOGH-MACRP-01-PROPOSAL-ENTRYPOINT-REGISTRATION"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: proposal to register the run in the canonical entrypoint

**This is a proposal. The run has not applied it and will not apply it.** It resolves hold H1 in the run record (Section 1) only when the owner, or the CI agent acting for the owner, applies it through a reviewed governance change.

**Status (2026-12-06): applied.** The owner approved this proposal in the session executing the run. On that approval the principal applied form A, with `pass_state` and `next_authorized_action` refreshed from the run record, as a separate administrative commit touching only the entrypoint's front matter (`58faf38239ad7ac83ba6fac687ee141e9a6ba98d`). The routing preflight passed on that change. Hold H1 is resolved; the run record's Section 14 records the commit and its audit. Sections 2–6 below are kept as written, as the record of what was proposed.

## 1. Why a change is needed

Protocol Section 13.2 requires the project's canonical entrypoint to record an executing run under its own key or prose section: the run ID, its modes, its `pass_state`, the run record's path, the artifacts it holds and the next authorized action. Later writers coordinate through that record, and the run record must never act as a second entrypoint.

The canonical entrypoint is `series/legend-of-the-galactic-heroes/05 Final Release/00_README.md`. It belongs to the final release, which is analytically immutable. It is not declared byte-immutable, hash-locked or archival-locked: the release's checksum sidecar records the hash of the delivery archive, and a recorded hash is not a lock (protocol Section 9.5). AGENT_ROUTING Section 8.2 therefore allows a reviewed governance change to add narrowly administrative routing metadata, provided it alters no analytical prose, claim, evidence interpretation, source boundary or substantive release content. Git history must record that the change is administrative.

The run's write authority covers only its own folder (run record Section 2), so it cannot make this change itself.

## 2. Base the patch applies to

| Item | Value |
|---|---|
| File | `series/legend-of-the-galactic-heroes/05 Final Release/00_README.md` |
| Base blob | `b90e0b94311353396d0b91735d76c3c7b1cc324e` |
| Base SHA-256 | `2a8652e0ee7a74019e09bc83571fb0353acb4c220e915b620436d7513122ac8b` |
| Matches the run's frozen baseline | Yes (run record Section 3, row "Entrypoint 00") |

If the file's bytes differ from this base when the patch is applied, stop and re-derive the patch against the new base. Do not apply it blindly.

## 3. Proposed patch (form A, recommended): one front-matter key

Form A adds a single key to the YAML front matter and leaves the body of the document byte-identical. That is the narrowest change that meets Section 13.2.

```diff
--- a/series/legend-of-the-galactic-heroes/05 Final Release/00_README.md
+++ b/series/legend-of-the-galactic-heroes/05 Final Release/00_README.md
@@ -9,4 +9,16 @@
 superseded_by: []
 do_not_use_as_current_authority: false
 primary_corpus: 田中芳樹『銀河英雄伝説』本伝1–10・外伝1–5
+character_reconstruction_runs:
+- run_id: LOGH-MACRP-01
+  protocol: governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md
+  modes: MACRP-T with MACRP-R components; MACRP-F not authorized
+  pass_state: blocked
+  run_record: series/legend-of-the-galactic-heroes/06 Character Reconstruction/LOGH-MACRP-01/LOGH_MACRP_01_RUN_RECORD.md
+  held_artifacts: []
+  outputs_authority: draft_noncurrent; no output is current until accepted and promoted through the owner route
+  next_authorized_action: >-
+    Owner decisions on holds H1 and H2 and on the Section 10.4 route
+    (run record Sections 1 and 13); no further stage is authorized
+  registration_note: Administrative routing metadata under AGENT_ROUTING Section 8.2; no analytical content of this release is changed
 ---
```

**Values that must be refreshed when the patch is applied.** `pass_state` and `next_authorized_action` are given as they stand at the completion tranche (tranche 4): `blocked`, on holds H1 and H2 and the unmet Section 10.4 requirement, with owner decisions as the next action. If the run record's Section 1 has changed by the time of application, copy its current values. Every other line is fixed.

**What the key does not do.** It confers no authority on any output of the run, does not make the run record an entrypoint, and adds no subject to any registry or index.

## 4. Alternative patch (form B): one administrative prose section

Use form B only if the owner prefers the record to be visible in the body, or if the repository's front-matter rules reject an extra key on a canonical entrypoint. Form B appends one section after Section 13 and changes no existing line.

```diff
--- a/series/legend-of-the-galactic-heroes/05 Final Release/00_README.md
+++ b/series/legend-of-the-galactic-heroes/05 Final Release/00_README.md
@@ -265,0 +266,14 @@
+
+## Administrative record: character reconstruction runs
+
+*This section is routing metadata added under AGENT_ROUTING Section 8.2. It does not change any analytical content of this release.*
+
+| Field | LOGH-MACRP-01 |
+|---|---|
+| Protocol | `governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md` |
+| Modes | MACRP-T with MACRP-R components; MACRP-F not authorized |
+| `pass_state` | blocked (refresh from the run record at application) |
+| Run record | `../06 Character Reconstruction/LOGH-MACRP-01/LOGH_MACRP_01_RUN_RECORD.md` |
+| Held artifacts | none |
+| Output authority | `draft_noncurrent`; no output is current until accepted and promoted through the owner route |
+| Next authorized action | Owner decisions on holds H1 and H2 and on the Section 10.4 route (run record Sections 1 and 13; refresh at application) |
```

## 5. How to apply (for the owner or CI agent)

1. Confirm the base in Section 2.
2. Apply form A, or form B, with the two refreshed values.
3. Run the repository's routing preflight on the project and confirm it passes.
4. Commit only the entrypoint file, with a message that names the change as administrative entrypoint maintenance under AGENT_ROUTING Section 8.2 for run LOGH-MACRP-01.
5. Record the commit in the run record's Section 14 and clear hold H1 there.

Steps 2–5 are outside this run's authority.

## 6. Limits

- The patch registers the run. It does not promote any draft and does not resolve hold H2, which concerns homes for promoted outputs; see the companion proposal on the architecture and corpus-map extension.
- Both forms were checked against a scratch copy of the base: each applies cleanly with `git apply`, and under form A the front matter still parses as YAML with the new key. Neither form has been run through the repository's validator as an applied change, so its rules for front matter on a canonical entrypoint are untested; that is why form B is offered.
