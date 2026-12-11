---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: validation_report
scope: CSV_V13_ATLAS_V4
generation: V1.0
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# v13 / v4 validation report

**Date:** 2026-12-10. This report distinguishes analytical review, deterministic
code validation, simulated DOM behavior and actual browser observation.

## Completed analytical and technical review

The [addition review](ADDITION_REVIEW.md) and [cross-review](CROSS_REVIEW.md)
record acceptance of seventeen bounded, provisional vectors. The
[technical review](TECHNICAL_REVIEW.md) records independent numerical checks,
legacy-reference verification and two corrected generator defects. All original
100 CSV records are preserved byte for byte.

## Final candidate checks

- `build_atlas.py`: PASS; HTML and projection metadata reproduce byte for byte.
- `validate_scores.py`: PASS; 117 rows, exact CSV/HTML parity, original-prefix/source
  preservation, independent current pins, deterministic rebuild and Node syntax.
- `python -m unittest discover -s studies/pactrih-ethical-topology/scripts/tests -p 'test_*.py'`:
  **22 tests passed**, including the two final manifest/pin-dependent tests and
  the permanent non-greedy label-assignment case.
- [Offline DOM verification](DOM_VERIFICATION.md): **50/50 cases passed**, 13,188
  assertions, 17/17 new scoped profiles, zero runtime/jsdom/console errors or
  warnings. Actual unchanged inline application code and event handlers were
  exercised with Node v24.22.3 / jsdom 31.1.0. This does not establish rendering.
- Repository author preflight (`--phase current --snapshot index` with the
  study routing preflight): **PASS**, 13,309 paths, no deferred routing paths and
  no reconstruction currentness notices.
- Full repository regression execution (`audit_execution.py --snapshot index`):
  **527 tests passed**, zero failures, errors, skips, expected failures or
  unexpected successes; regression stage 616.874 seconds.

The repository author preflight and full regression suite above tested index
tree `18aff759117526a28b5463e5a925d4d2d086b675`. After those runs, only this
results prose and its corresponding release-manifest fingerprint were updated.
Executable code, data, rendered HTML, analytical assessments and repository
controls did not change during that bookkeeping step. The final candidate's
study checks and author preflight are verified again before commit; the full
527-test result remains attributed to its actual tested tree.

## Browser acceptance remains pending

The runtime's system Chromium launcher has no installed browser binary. The
Playwright browser installation request returned HTTP 403. The available cloud
browser then rejected local-file navigation under its URL security policy. No
attempt was made to bypass that restriction. Consequently this session has not
observed real rendering, browser interaction or a browser network trace.

Any separately completed DOM simulation is a code-level interaction test, not a
substitute for those observations. The study's required offline browser smoke
check remains pending. Keep the PR in draft until that check is completed and
recorded; do not infer readiness for integration from Python/Node tests or the
repository audit alone.

The remaining manual/browser check is the existing study procedure: ethics/PCA,
all k=8/10/12 cluster views, all unit filters and marker shapes, search/selection,
four-profile radar, nearest-neighbor selection, labels and clear; verify absence
of page errors and external requests. Include the seventeen scoped names and
their wrapped radar labels in the visual inspection.

## Publication and authority

This report records a candidate on the continuing study branch. It does not
claim an open PR, a passing remote exact-head audit or a merge. Those states are
reported from the provider after publication. An unmerged candidate does not
supersede main.
