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

**Passed on 23 December 2026** for dataset v29 and Atlas v4. The SHA-256 of [the tested file](../interactive/atlas.html) is `45d1fd27a7638a5788fee15a6975a128a543bb4f68649d72390fe3008ebc09b2`. This build adds four new Project SEKAI profiles (Aoyagi Toya, Azusawa Kohane, Tenma Saki and Shinonome Akito) and refits the projection over 140 profiles. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chrome for Testing 159 (Chrome/159.0.8154.112) on Linux with Node.js 22.24.0, in the scheduled run's cloud environment. It reported no page or console errors and no requests beyond the file itself. The environment's proxy refused one connection from Chromium's own update service during the run; the page made none. After the test, an agent opened the same file in the same browser through Playwright, selected Aoyagi Toya, Azusawa Kohane, Tenma Saki, Shinonome Akito and Rin Shima in turn, and read each primary panel and its neighbor list. That pass also saw no page error and no outside request.

## Inherited histories

The test checked all six inherited reviews: each panel's review ID, description and current scores, the "Original v12 scores" entry and that both fit inside the panel. The values below come from the [successor records](../data/inherited_successors.json), the [published CSV](../data/pactrih_scores.csv) and the embedded records. No inherited history changed in this release, and the test rechecked all six.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 6, 7, 9 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 4, 4, 5 |
| Rin Shima | 8 8 7 2 6 1 1 | 9 10 7 2 8 1 0 | 8.0 / 4.5 | 7, 8, 4 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 2, 5, 3 |
| Go Gunhee | 8 7 8 9 6 4 4 | 9 9 10 10 9 3 5 | 7.5 / 8.5 | 6, 7, 9 |
| Sung Jinwoo | 7 4 7 6 5 7 8 | 8 8 8 8 7 4 7 | 5.5 / 6.5 | 4, 4, 5 |

An agent read Rin Shima's panel in this release: current scores P8 A8 C7 T2 R6 I1 H1, with neighbors Kagamihara Nadeshiko (1.41), Tamaki Shintarou (1.73), Hitori Gotoh (2.00), Rupa (2.24) and Yoneme Mei (2.45). In the previous release an agent saw the current review `assessment:yuru-camp:shima-rin@manga~inherited-v12.r2` above the earlier review `…inherited-v12.r1` and the original v12 scores; the history panel was not reopened by hand this time, though the test rechecked it. An agent also looked at Sung Jinwoo's history panel in the inherited-history screenshot: current review P7 A4 C7 T6 R5 I7 H8 above the original v12 scores.

## New profiles

The release appended four rows. An agent read each primary panel and neighbor list in the browser.

| Character | Scores in P A C T R I H order | Regard / structure | Clusters at k = 8, 10, 12 | Nearest neighbors |
| --- | --- | --- | --- | --- |
| Aoyagi Toya (Project SEKAI game, main story–EVENT_0222) | 8 7 8 4 7 2 2 | 7.5 / 6.0 | 7, 8, 4 | Hestia, Fujita Kotone, Yoneme Mei and Tenma Saki (1.73), Tamaki Shintarou (2.00) |
| Azusawa Kohane (Project SEKAI game, main story–EVENT_0222) | 8 8 7 5 6 1 1 | 8.0 / 6.0 | 7, 8, 4 | Sakurakoji Kinako (1.41), Yoneme Mei and Tenma Saki (1.73), Saki Yoshida and Hestia (2.24) |
| Tenma Saki (Project SEKAI game, main story–EVENT_0222) | 8 7 7 4 7 1 1 | 7.5 / 5.5 | 7, 8, 4 | Yoneme Mei (1.41), Akagi Yuina, Tamaki Shintarou, Sakurakoji Kinako and Azusawa Kohane (1.73) |
| Shinonome Akito (Project SEKAI game, main story–EVENT_0222) | 7 6 8 5 6 2 2 | 6.5 / 6.5 | 7, 8, 4 | Sakurakoji Kinako and Aoyagi Toya (2.00), Hestia and Yoneme Mei (2.24), Saki Yoshida (2.65) |

All four fall in the same cluster at each k as the local everyday-humanism group. Among profiles published earlier, no cluster label changed at k = 8, 10 or 12; PCA positions move only because the cohort grew, not because any score changed.

## Views and controls

- All 48 combinations of projection, color mode, cluster count and unit filter passed. The atlas displayed 125 characters, 7 factions and 8 historical agents, and the marker shapes distinguished the three units.
- Search found all 40 scoped names. The four-selection screenshot drew radar profiles for Shinonome Akito, Azusawa Kohane, Tenma Saki and Aoyagi Toya, with Aoyagi Toya in the primary panel showing P8 A7 C8 T4 R7 I2 H2, Humane 7.5 and Structure 6.0. An agent looked at this screenshot and at the PCA cluster view.
- The label counts were 0 for none, 4 for selected, 39 for priority and 140 for all.

## Half points

Aragaki Ayase's R 6.5 remains the only published half point; this release adds none. In the v28 check an agent saw it in her primary panel as "6.5" beside whole scores on the other axes, and her radar's R vertex drawn between grid lines with no added grid line; her ethics-map point is unaffected because R is not one of its coordinates. The tooltip and the synthetic-correction cases were not retested on the real atlas; the record below is from an earlier check, on a [disposable copy](../scripts/tests/half_point_fixture.py) with 133 subjects holding two synthetic profiles of whole and half scores, published through the real release script. An agent looked at its screenshots then.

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
