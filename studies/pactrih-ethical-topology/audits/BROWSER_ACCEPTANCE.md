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

**Passed on 22 December 2026** for dataset v24 and Atlas v4. The SHA-256 of [the tested file](../interactive/atlas.html) is `385b8c4a3282a28c3a4a1429a7d29fabe0db80f7146e70ae7f8a20e1d77bed73`. This build adds half-point display and one explanatory note. The dataset, all 130 embedded records, coordinates and clusters are the same as in the previous check. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chrome 159 (Chrome/159.0.8154.108) on Windows with Node.js 26.13.0. The screenshots show the dark color scheme. The test reported no page or console errors and no requests beyond the file itself. An agent looked at the PCA and history screenshots.

## Inherited histories

The test checked all six inherited reviews: each panel's review ID, description and current scores, the "Original v12 scores" entry and that both fit inside the panel. The history screenshot shows Sung Jinwoo's panel with all seven cells of both rows readable, as whole numbers. The values below come from the [successor records](../data/inherited_successors.json), the [published CSV](../data/pactrih_scores.csv) and the embedded records, all unchanged since the previous check.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 6, 7, 9 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 4, 4, 5 |
| Rin Shima | 8 8 7 3 6 2 2 | 9 10 7 2 8 1 0 | 8.0 / 5.0 | 7, 8, 4 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 2, 5, 3 |
| Go Gunhee | 8 7 8 9 6 4 4 | 9 9 10 10 9 3 5 | 7.5 / 8.5 | 6, 7, 9 |
| Sung Jinwoo | 7 4 7 6 5 7 8 | 8 8 8 8 7 4 7 | 5.5 / 6.5 | 4, 4, 5 |

Sung Jinwoo's nearest neighbors were Takina Inoue (2.24), Tatsumaki (2.83), Louis Miller (3.16), Takumi Ichinose (3.32) and Amai Mask (3.46), as before.

## Views and controls

- All 48 combinations of projection, color mode, cluster count and unit filter passed. The atlas displayed 115 characters, 7 factions and 8 historical agents. The marker shapes distinguished the three units. The PCA screenshot showed the 130 subjects colored by Ward cluster at k = 10. The axes reported 60.5% and 27.7% of variance.
- Search found all 30 scoped additions. Selecting four of them drew four radar profiles.
- The label counts were 0 for none, 4 for selected, 39 for priority and 130 for all.

## Half points

No published score is a half point, so the real atlas cannot show one. The same test also passed on a [disposable copy](../scripts/tests/half_point_fixture.py) with 131 subjects. It holds two synthetic profiles made of whole and half scores and was published through the real release script. An agent looked at its screenshots.

| Place | Seen |
| --- | --- |
| Primary panel, new profile | P5.5 A6 C0.5 T9.5 R7 I2.5 H3.5, with Humane 5.75 and Structure 5.0 |
| Primary panel, synthetic correction | P7.5 A4 C6.5 T6 R5 I0 H10, with Humane 5.75 and Structure 6.25, above the whole v12 scores |
| Tooltip | Both vectors and both means, in the same form |
| Ethics map | Each point at its exact means, including 5.75 and 6.25 |
| Radar | Vertices between the grid lines, and no added grid lines |
| Neighbors, clusters, unit filter, search, comparison | Both profiles took part like any other |

The atlas has no filter, sort, histogram or export by score, so none was tested.

## Limits

As in the prior release, labels overlap in dense areas of the ethics map. Long names can be clipped at the right edge of the plot. Search, the selection list and the primary panel still exposed the full names. No clipping affected the six reviewed history panels.

This check covered headless Chrome in the dark color scheme. It did not test other browsers, mobile devices, the light theme, keyboard-only use, screen readers or the hosted copy. Screenshots stayed outside the repository.
