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

**Passed on 26 December 2026** for dataset v34 and Atlas v4. The SHA-256 of [the tested file](../interactive/atlas.html) is `bfce9ab0fbc819136a624166019762335e19ef8e2d86db0697db751c98e51e9c`. This build publishes reviewed successors for the inherited Lin Ling and Ayanokōji Kiyotaka and refits the projection over the same 149 profiles. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chrome for Testing 159 (Chrome/159.0.8154.112) on Linux with Node.js 22.24.0, in the scheduled run's cloud environment. The script was the unmodified version on `main`. It reported no page or console errors and no requests beyond the file itself. The environment's proxy refused one connection from Chromium's own update service during the run; the page made none. After the test, an agent opened the same file in the same browser build through Playwright, selected the two characters of this release in turn, and read each primary panel, history and neighbor list. That pass also saw no page error and no outside request.

An earlier draft release, withdrawn before publication, failed this test at "Choosing a neighbor selects it". The cause is in the script and not in the atlas: its full-page screenshot hides the page scrollbar, and when the scrollbar returns, long names in the four newest rows can move the button. This release adds no new row, so those four names are unchanged and the test passes. A release that adds new names can still meet the fault.

## Inherited histories

The test checked all nine inherited reviews: each panel's review ID, description and current scores, the "Original v12 scores" entry and that both fit inside the panel. The values below come from the [successor records](../data/inherited_successors.json), the [published CSV](../data/pactrih_scores.csv) and the embedded records. This release adds two, for Lin Ling and Ayanokōji Kiyotaka. The other seven are unchanged.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 7, 8, 11 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 3, 5, 3 |
| Rin Shima | 8 8 7 2 6 1 1 | 9 10 7 2 8 1 0 | 8.0 / 4.5 | 7, 8, 5 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 3, 5, 3 |
| Go Gunhee | 8 7 8 9 6 4 4 | 9 9 10 10 9 3 5 | 7.5 / 8.5 | 6, 7, 9 |
| Sung Jinwoo | 7 4 7 6 5 7 8 | 8 8 8 8 7 4 7 | 5.5 / 6.5 | 3, 5, 3 |
| Kōenji Rokusuke | 4 5 5 2 3 4 5 | 6 8 5 2 6 4 3 | 4.5 / 3.5 | 5, 6, 7 |
| Lin Ling | 8 7 7 5 7 2 3 | 9 9 8 8 8 1 2 | 7.5 / 6.0 | 7, 8, 11 |
| Ayanokōji Kiyotaka | 4 2 3 5 5 9 8 | 6 3 5 7 8 8 5 | 3.0 / 4.0 | 3, 5, 3 |

An agent looked at full-page screenshots of both new history panels. Each shows the current review ID and scores above the original v12 scores and their original description. The history panels of the other seven were not reopened by hand in this release, though the test rechecked them.

| Character | Nearest neighbors |
| --- | --- |
| Lin Ling | Saki Yoshida (1.41), Momoi Airi (1.41), Tenma Tsukasa (1.41), Marcille (1.73), Aoyagi Toya (1.73) |
| Ayanokōji Kiyotaka | Adrian Rubinsky (2.65), Majima (3.74), Hōsen Kazuomi (4.00), Idi Amin (4.36), Gendo Ikari (4.47) |

## Projection

The release appended no row. Among profiles published earlier, the cluster label changes for 34 at k = 8, 23 at k = 10 and 43 at k = 12. The refit with two changed vectors causes this. No score other than those of Lin Ling and Ayanokōji Kiyotaka changed.

## Views and controls

- All 48 combinations of projection, color mode, cluster count and unit filter passed. The atlas displayed 134 characters, 7 factions and 8 historical agents, and the marker shapes distinguished the three units.
- Search found all 49 scoped names. The four-selection screenshot drew radar profiles for Elaina, Saya, Asumi Ogasawara and Momo Adachi, with Momo Adachi in the primary panel showing P7 A5 C6 T2 R7 I3 H4, Humane 6.0 and Structure 4.0. An agent looked at this screenshot and at the PCA cluster view.
- The label counts were 0 for none, 4 for selected, 39 for priority and 149 for all.

## Half points

Aragaki Ayase's R 6.5 remains the only published half point; this release adds none. One scorer proposed a C of 6.5 for Lin Ling, and it was not adopted. In the v28 check an agent saw Ayase's R in her primary panel as "6.5" beside whole scores on the other axes, and her radar's R vertex drawn between grid lines with no added grid line; her ethics-map point is unaffected because R is not one of its coordinates. The tooltip and the synthetic-correction cases were not retested on the real atlas; the record below is from an earlier check, on a [disposable copy](../scripts/tests/half_point_fixture.py) with 133 subjects holding two synthetic profiles of whole and half scores, published through the real release script. An agent looked at its screenshots then.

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

As in the prior release, labels overlap in dense areas of the ethics map. Long names can be clipped at the right edge of the plot. Search, the selection list and the primary panel still exposed the full names. The test found no clipping in the nine reviewed history panels.

This check covered headless Chrome in the light color scheme. It did not test other browsers, mobile devices, the dark color scheme, keyboard-only use, screen readers or the hosted copy. Screenshots stayed outside the repository.
