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

**Passed on 23 December 2026** for dataset v27 and Atlas v4. The SHA-256 of [the tested file](../interactive/atlas.html) is `cbbcc7cab52b7140afcaf5804debbb8d7c36764c922e7fc98b78ca19d7fbae5d`. This build replaces the Laios and Marcille rows with their reassessed scores, adds a second review to Rin Shima's inherited history, and refits the projection over 133 profiles. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chrome for Testing 159 (Chrome/159.0.8154.112) on Linux with Node.js 22.24.0, in the scheduled run's cloud environment. It reported no page or console errors and no requests beyond the file itself. The environment's proxy refused one connection from Chromium's own update service during the run; the page made none. After the test, an agent opened the same file in the same browser through Playwright, selected Rin Shima, Laios and Marcille in turn, and looked at each primary panel and its neighbor list. That pass also saw no page error and no outside request.

## Inherited histories

The test checked all six inherited reviews: each panel's review ID, description and current scores, the "Original v12 scores" entry and that both fit inside the panel. The values below come from the [successor records](../data/inherited_successors.json), the [published CSV](../data/pactrih_scores.csv) and the embedded records. Only Rin Shima's current review changed in this release.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 6, 7, 9 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 4, 4, 5 |
| Rin Shima | 8 8 7 2 6 1 1 | 9 10 7 2 8 1 0 | 8.0 / 4.5 | 7, 8, 4 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 2, 5, 3 |
| Go Gunhee | 8 7 8 9 6 4 4 | 9 9 10 10 9 3 5 | 7.5 / 8.5 | 6, 7, 9 |
| Sung Jinwoo | 7 4 7 6 5 7 8 | 8 8 8 8 7 4 7 | 5.5 / 6.5 | 4, 4, 5 |

An agent looked at Rin Shima's panel. It shows the current review `assessment:yuru-camp:shima-rin@manga~inherited-v12.r2` (P8 A8 C7 T2 R6 I1 H1, Humane 8.0, Structure 4.5, clusters 7, 8, 4) above the earlier review `…inherited-v12.r1` (P8 A8 C7 T3 R6 I2 H2) and the original v12 scores (P9 A10 C7 T2 R8 I1 H0), each with its own description. Her nearest neighbors are Kagamihara Nadeshiko (1.41), Tamaki Shintarou (1.73), Hitori Gotoh (2.00), Rupa (2.24) and Yoneme Mei (2.45). An agent also looked at Sung Jinwoo's history panel in the inherited-history screenshot: current review P7 A4 C7 T6 R5 I7 H8 above the original v12 scores.

## Replaced profiles

Laios and Marcille keep their scoped names; the release replaced their rows in place with the reassessed scores. An agent looked at each primary panel.

| Character | Scores in P A C T R I H order | Regard / structure | Clusters at k = 8, 10, 12 | Nearest neighbors |
| --- | --- | --- | --- | --- |
| Laios (Delicious in Dungeon manga, V01–V14) | 7 6 6 4 7 3 3 | 6.5 / 5.0 | 7, 8, 4 | Shinichi Okazaki, Iseri Nina and Marcille (2.00), Saki Yoshida and Kaori Miyazono (2.24) |
| Marcille (Delicious in Dungeon manga, V01–V14) | 8 6 6 5 8 2 3 | 7.0 / 5.5 | 7, 8, 4 | Saki Yoshida (1.73), Laios (2.00), Shinichi Okazaki and Akagi Yuina (2.45), Hitagi Senjougahara (2.65) |

At k = 8, ten profiles whose scores did not change now carry label 6 instead of 8 (Paragon Shepard, Midoriya Izuku, Yang Wen-li, Mumen Rider, All Might, Vladilena Milizé, Bang / Silver Fang, Kureha Claret, Hilda von Mariendorf and Sensei). This is the maximum-overlap relabelling after the refit, not an ethical change. Laios and Marcille move from 6, 7, 9 to 7, 8, 4 because their scores changed. No other label changed at k = 10 or 12.

## Views and controls

- All 48 combinations of projection, color mode, cluster count and unit filter passed. The atlas displayed 118 characters, 7 factions and 8 historical agents, and the marker shapes distinguished the three units.
- Search found all 33 scoped names. The four-selection screenshot drew radar profiles for Onitsuka Tomari, Laios, Marcille and Kagamihara Nadeshiko, with Nadeshiko in the primary panel showing P8 A8 C6 T2 R5 I1 H1, Humane 8.0 and Structure 4.0. An agent looked at this screenshot and at the PCA cluster view.
- The label counts were 0 for none, 4 for selected, 39 for priority and 133 for all.

## Half points

No published score is a half point, so the real atlas cannot show one. The half-point display was not retested in this run; the record below is from an earlier check, on a [disposable copy](../scripts/tests/half_point_fixture.py) with 133 subjects holding two synthetic profiles of whole and half scores, published through the real release script. An agent looked at its screenshots then.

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

This check covered headless Chrome in the light color scheme. It did not test other browsers, mobile devices, the dark color scheme, keyboard-only use, screen readers or the hosted copy. Screenshots stayed outside the repository.
