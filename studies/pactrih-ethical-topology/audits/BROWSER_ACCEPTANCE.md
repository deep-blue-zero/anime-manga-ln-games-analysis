---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: validation_report
scope: ATLAS_V4_REAL_BROWSER_SMOKE_CHECK
generation: V1.0
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Atlas real-browser check

**Result: passed on 2026-12-14**, for CSV v14 and the atlas with SHA-256 `50222c42cc753deb77c64c636bcbcca792c6d945918aed41c2da6d2e19c3357f`. A changed atlas needs a new check.

[check_atlas_browser.js](../scripts/check_atlas_browser.js) opened the file from disk in headless Chrome 159 on Windows 11, in a 1280-pixel-wide window using the page's dark colors.

| Check | Observed |
| --- | --- |
| Ethics map and PCA; k = 8, 10, 12; both color modes; all four unit filters | All 48 combinations drew the right number of marks inside the plot, and cluster coloring showed exactly 8, 10 or 12 colors with all units shown |
| Marker shapes | 104 circles, 7 diamonds, 8 triangles; each filter showed only its own shape |
| Scoped names | All 19 found by typing the name and pressing Enter, and complete inside the radar legend |
| Selection and radar | A click selected the point under the pointer; a fifth selection replaced the oldest; four polygons and 28 points drawn |
| Nearest neighbors | Five listed; choosing one selected it |
| Labels | None 0, selected 4, priority 39, all 119 |
| Tooltip and Clear | Tooltip showed name, type and scores; Clear emptied selection, chips and radar |
| Errors and requests | No page or console errors; the only request was the page itself |

Views, filters and label modes were switched through the page's own change events. Selection, search and the tooltip used real pointer and keyboard input. The script was also run on two deliberately broken copies and failed both.

An agent looked at three screenshots: the ethics map with four profiles selected, the PCA clusters, and the ethics map with all labels. Both new profiles showed their recorded scores and descriptions.

## Cosmetic findings

Neither blocks use, and both were present in the previous release.

- With "All labels", some names run past the right edge of the ethics map and are cut off. They stay available by tooltip and selection.
- Labels and the upper quadrant captions overlap where points are dense.

## Not tested

Other browsers, phones and tablets, the light color scheme, keyboard-only use, screen readers, and the copy GitHub serves.
