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

# Atlas v4 real-browser check

**Result: passed on 2026-12-14**, for the atlas with SHA-256 `3fd9760560b56c53947f67a70e36c2d240f5865cbec4b149468541f466974b60`. A changed atlas needs a new check.

The page ran in a real, rendering Chromium 156 engine (the Claude desktop app's browser pane) on Windows 11, in a 1280-pixel-wide window using the page's dark colors. It was served unmodified from the local machine, because the pane's inspection tools do not work on pages opened from disk. The file did open that way, but nothing was measured there.

| Required check | Observed |
| --- | --- |
| Ethics map and PCA; k = 8, 10, 12; both color modes; all four unit filters | All 48 combinations drew the right number of marks inside the plot, and cluster coloring showed exactly 8, 10 or 12 colors with all units shown |
| Marker shapes | 102 circles, 7 diamonds, 8 triangles; each filter showed only its own shape |
| Search and selection | A mouse click selected a point; a typed partial name and Enter selected the right subject; a fifth selection replaced the oldest |
| Four-profile radar | Four polygons and 28 points drawn |
| Seventeen scoped names | Each read on screen in the radar legend: wrapped, complete, inside the figure, no overlap |
| Nearest neighbors | Five listed with distances; choosing one selected it |
| Labels | None 0, selected 4, priority 39, all 117 |
| Tooltip and Clear | Tooltip showed name, type and scores; Clear emptied selection, chips, radar and panel |
| Errors and requests | No page or console errors; the only request was the page itself |

Views and filters were switched by script through the page's own change events. Selection, search and the tooltip used real pointer and keyboard input.

## Cosmetic findings

Neither blocks use.

- With "All labels" on the ethics map, 9 of 117 labels run past the right edge and are cut off; with "Priority labels", 5 of 39. The names stay available by tooltip and selection.
- Labels and the upper quadrant captions overlap where points are dense.

## Not tested

Other browsers, phones and tablets, the light color scheme, keyboard-only use, screen readers, and the copy GitHub serves.
