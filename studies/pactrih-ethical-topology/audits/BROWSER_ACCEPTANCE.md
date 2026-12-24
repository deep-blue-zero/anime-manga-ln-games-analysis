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

**Passed on 24 December 2026** for dataset v30 and Atlas v4. The SHA-256 of [the tested file](../interactive/atlas.html) is `c046c5506cf65eab3243962a90e728990321d507095f7c4b15672343b0b7aa16`. This build adds four new Project SEKAI profiles (Momoi Airi, Otori Emu, Kusanagi Nene and Tenma Tsukasa) and refits the projection over 144 profiles. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chrome for Testing 159 (Chrome/159.0.8154.112) on Linux with Node.js 22.24.0, in the scheduled run's cloud environment. It reported no page or console errors and no requests beyond the file itself. The environment's proxy refused one connection from Chromium's own update service during the run; the page made none. After the test, an agent opened the same file in the same browser build through Playwright, selected Momoi Airi, Otori Emu, Kusanagi Nene, Tenma Tsukasa and Rin Shima in turn, and read each primary panel and its neighbor list. That pass also saw no page error and no outside request.

## Inherited histories

The test checked all six inherited reviews: each panel's review ID, description and current scores, the "Original v12 scores" entry and that both fit inside the panel. The values below come from the [successor records](../data/inherited_successors.json), the [published CSV](../data/pactrih_scores.csv) and the embedded records. No inherited history changed in this release, and the test rechecked all six.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 6, 7, 9 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 4, 4, 5 |
| Rin Shima | 8 8 7 2 6 1 1 | 9 10 7 2 8 1 0 | 8.0 / 4.5 | 7, 8, 11 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 2, 5, 3 |
| Go Gunhee | 8 7 8 9 6 4 4 | 9 9 10 10 9 3 5 | 7.5 / 8.5 | 6, 7, 9 |
| Sung Jinwoo | 7 4 7 6 5 7 8 | 8 8 8 8 7 4 7 | 5.5 / 6.5 | 4, 4, 5 |

An agent read Rin Shima's panel in this release: current scores P8 A8 C7 T2 R6 I1 H1, clusters k8 C7, k10 C8 and k12 C11, with neighbors Kagamihara Nadeshiko (1.41), Tamaki Shintarou (1.73), Hitori Gotoh (2.00), Rupa (2.24) and Yoneme Mei (2.45). Her k = 12 label changed from 4 to 11 because the refit renumbered her whole cluster; her scores did not change. In an earlier release an agent saw the current review `assessment:yuru-camp:shima-rin@manga~inherited-v12.r2` above the earlier review `…inherited-v12.r1` and the original v12 scores; the history panel was not reopened by hand this time, though the test rechecked it. An agent also looked at Sung Jinwoo's history panel in the inherited-history screenshot: current review P7 A4 C7 T6 R5 I7 H8 above the original v12 scores.

## New profiles

The release appended four rows. An agent read each primary panel and neighbor list in the browser.

| Character | Scores in P A C T R I H order | Regard / structure | Clusters at k = 8, 10, 12 | Nearest neighbors |
| --- | --- | --- | --- | --- |
| Momoi Airi (Project SEKAI game, main story–EVENT_0222) | 8 7 7 6 7 2 2 | 7.5 / 6.5 | 7, 8, 11 | Saki Yoshida and Tenma Tsukasa (1.41), Sakurakoji Kinako (1.73), Hestia and Nobuo Terashima (2.00) |
| Otori Emu (Project SEKAI game, main story–EVENT_0222) | 8 6 7 7 6 2 1 | 7.0 / 7.0 | 7, 8, 11 | Momoi Airi (2.00), Sakurakoji Kinako (2.24), Shinonome Akito (2.65), Saki Yoshida and Hestia (2.83) |
| Kusanagi Nene (Project SEKAI game, main story–EVENT_0222) | 8 7 7 4 6 2 1 | 7.5 / 5.5 | 7, 8, 11 | Yoneme Mei (0.00), Tamaki Shintarou and Sakurakoji Kinako (1.00), Tenma Saki (1.41), Akagi Yuina (1.73) |
| Tenma Tsukasa (Project SEKAI game, main story–EVENT_0222) | 8 7 8 6 7 2 3 | 7.5 / 7.0 | 6, 7, 9 | Momoi Airi (1.41), Yasushi Takagi / Yasu (1.73), Hestia and Fujita Kotone (2.00), Chisato Nishikigi (2.24) |

Kusanagi Nene's vector equals Yoneme Mei's, so their distance is 0.00 and their markers coincide on both maps. Among profiles published earlier, the cluster label changed for 16 at k = 8, 18 at k = 10 and 27 at k = 12. At k = 12 most of these are one cluster, the local everyday-humanism group, renumbered from 4 to 11 as a whole. PCA positions and labels move because the cohort grew, not because any score changed.

## Views and controls

- All 48 combinations of projection, color mode, cluster count and unit filter passed. The atlas displayed 129 characters, 7 factions and 8 historical agents, and the marker shapes distinguished the three units.
- Search found all 44 scoped names. The four-selection screenshot drew radar profiles for Momoi Airi, Otori Emu, Kusanagi Nene and Tenma Tsukasa, with Tenma Tsukasa in the primary panel showing P8 A7 C8 T6 R7 I2 H3, Humane 7.5 and Structure 7.0. An agent looked at this screenshot and at the PCA cluster view.
- The label counts were 0 for none, 4 for selected, 39 for priority and 144 for all.

## Half points

Aragaki Ayase's R 6.5 remains the only published half point; this release adds none, and no scorer proposed one for the four new profiles. In the v28 check an agent saw it in her primary panel as "6.5" beside whole scores on the other axes, and her radar's R vertex drawn between grid lines with no added grid line; her ethics-map point is unaffected because R is not one of its coordinates. The tooltip and the synthetic-correction cases were not retested on the real atlas; the record below is from an earlier check, on a [disposable copy](../scripts/tests/half_point_fixture.py) with 133 subjects holding two synthetic profiles of whole and half scores, published through the real release script. An agent looked at its screenshots then.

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
