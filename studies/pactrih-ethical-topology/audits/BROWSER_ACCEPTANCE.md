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

**Passed on 22 December 2026** for dataset v26 and Atlas v4. The SHA-256 of [the tested file](../interactive/atlas.html) is `a172cbdbf47885fa346e233f36dad94aae21b1d5706993b03f32c8a3a22fea1d`. This build adds Kagamihara Nadeshiko and refits the projection over 133 profiles. No cluster label of an already published profile changed at k = 8, 10 or 12. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chrome for Testing 159 (Chrome/159.0.8154.112) on Linux with Node.js 22.24.0, in the scheduled run's cloud environment. The screenshots show the light color scheme. The test reported no page or console errors and no requests beyond the file itself. The environment's proxy refused one connection from Chromium's own update service during the run; the page made none.

## Inherited histories

The test checked all six inherited reviews: each panel's review ID, description and current scores, the "Original v12 scores" entry and that both fit inside the panel. The values below come from the [successor records](../data/inherited_successors.json), the [published CSV](../data/pactrih_scores.csv) and the embedded records. Their scores are unchanged since the previous check. An agent looked at Sung Jinwoo's history panel in the inherited-history screenshot: current review P7 A4 C7 T6 R5 I7 H8 above the original v12 scores, clusters 4, 4, 5.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 6, 7, 9 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 4, 4, 5 |
| Rin Shima | 8 8 7 3 6 2 2 | 9 10 7 2 8 1 0 | 8.0 / 5.0 | 7, 8, 4 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 2, 5, 3 |
| Go Gunhee | 8 7 8 9 6 4 4 | 9 9 10 10 9 3 5 | 7.5 / 8.5 | 6, 7, 9 |
| Sung Jinwoo | 7 4 7 6 5 7 8 | 8 8 8 8 7 4 7 | 5.5 / 6.5 | 4, 4, 5 |

The scores and cluster labels are the same as in the previous check. Nearest-neighbor lists can now include the new profile.

## New profiles

This release adds Kagamihara Nadeshiko. An agent looked at her panel in the four-selection screenshot, which shows whole numbers, her description and the values below. Laios and Marcille, added in the previous release, keep their scores and clusters; both are now flagged for reassessment in the maintenance ledgers, with these published values in force.

| Character | Scores in P A C T R I H order | Regard / structure | Clusters at k = 8, 10, 12 | Nearest neighbors |
| --- | --- | --- | --- | --- |
| Laios (Delicious in Dungeon manga, V01–V14) | 8 6 7 5 7 3 4 | 7.0 / 6.0 | 6, 7, 9 | Osaki Nana and Marcille (1.73), Ren Honjo (2.00) |
| Marcille (Delicious in Dungeon manga, V01–V14) | 8 6 7 6 8 3 3 | 7.0 / 6.5 | 6, 7, 9 | Osaki Nana (1.41), Laios (1.73), Saki Yoshida (2.45) |
| Kagamihara Nadeshiko (Yuru Camp manga, V01–V19) | 8 8 6 2 5 1 1 | 8.0 / 4.0 | 7, 8, 4 | Rin Shima and Tamaki Shintarou (2.24), Hitori Gotoh and Yui Hirasawa (2.45), Rupa (2.65) |

## Views and controls

- All 48 combinations of projection, color mode, cluster count and unit filter passed. The atlas displayed 118 characters, 7 factions and 8 historical agents. The marker shapes distinguished the three units. The axes reported 60.5% and 27.7% of variance.
- Search found all 33 scoped additions. The four-selection screenshot drew radar profiles for Onitsuka Tomari, Laios, Marcille and Kagamihara Nadeshiko, with Nadeshiko in the primary panel showing P8 A8 C6 T2 R5 I1 H1, Humane 8.0, Structure 4.0 and her description. An agent looked at this screenshot and at the PCA cluster view.
- The label counts were 0 for none, 4 for selected, 39 for priority and 133 for all.

## Half points

No published score is a half point, so the real atlas cannot show one. The half-point display was not retested in this run; the record below is from the previous check, on a [disposable copy](../scripts/tests/half_point_fixture.py) with 133 subjects holding two synthetic profiles of whole and half scores, published through the real release script. An agent looked at its screenshots then.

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

As in the prior release, labels overlap in dense areas of the ethics map. Long names can be clipped at the right edge of the plot. Search, the selection list and the primary panel still exposed the full names. The test found no clipping in the six reviewed history panels.

This check covered headless Chrome in the light color scheme. It did not test other browsers, mobile devices, the light theme, keyboard-only use, screen readers or the hosted copy. Screenshots stayed outside the repository.
