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

**Passed on 26 December 2026** for dataset v33 and Atlas v4. The SHA-256 of [the tested file](../interactive/atlas.html) is `9db1c966248005bc04a3179ac24146ab4efae537c10249247ae8420e4b6652e1`. This build adds two new profiles, Asumi Ogasawara and Momo Adachi, publishes a reviewed successor for the inherited Kōenji Rokusuke, and refits the projection over 149 profiles. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chrome for Testing 159 (Chrome/159.0.8154.112) on Linux with Node.js 22.24.0, in the scheduled run's cloud environment. It reported no page or console errors and no requests beyond the file itself. The environment's proxy refused one connection from Chromium's own update service during the run; the page made none. After the test, an agent opened the same file in the same browser build through Playwright, selected the three profiles of this release, the six earlier inherited reviews and X (To Be Hero X) in turn, and read each primary panel and its neighbor list. That pass also saw no page error and no outside request.

## Inherited histories

The test checked all seven inherited reviews: each panel's review ID, description and current scores, the "Original v12 scores" entry and that both fit inside the panel. The values below come from the [successor records](../data/inherited_successors.json), the [published CSV](../data/pactrih_scores.csv) and the embedded records. This release adds one, for Kōenji Rokusuke. The other six are unchanged.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 6, 7, 9 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 4, 3, 5 |
| Rin Shima | 8 8 7 2 6 1 1 | 9 10 7 2 8 1 0 | 8.0 / 4.5 | 7, 8, 11 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 3, 5, 3 |
| Go Gunhee | 8 7 8 9 6 4 4 | 9 9 10 10 9 3 5 | 7.5 / 8.5 | 6, 7, 9 |
| Sung Jinwoo | 7 4 7 6 5 7 8 | 8 8 8 8 7 4 7 | 5.5 / 6.5 | 4, 3, 5 |
| Kōenji Rokusuke | 4 5 5 2 3 4 5 | 6 8 5 2 6 4 3 | 4.5 / 3.5 | 5, 6, 7 |

An agent looked at Kōenji Rokusuke's history panel in the inherited-history screenshot: the current review `assessment:classroom-of-the-elite:koenji-rokusuke@original-light-novels-through-year-2~inherited-v12.r1` with P4 A5 C5 T2 R3 I4 H5, above the original v12 scores P6 A8 C5 T2 R6 I4 H3 and their original description. His neighbors are Elaina (3.46), Leen (3.61), Saya (4.00), Kogane Mochiko (4.36) and Kushida Kikyō (4.80). The history panels of the other six were not reopened by hand in this release, though the test rechecked them. X (To Be Hero X) was flagged for reassessment in this release but has no successor; his panel still shows the inherited P8 A9 C7 T5 R8 I2 H5.

## New profiles

The release appended two rows. An agent read each primary panel and neighbor list in the browser.

| Character | Scores in P A C T R I H order | Regard / structure | Clusters at k = 8, 10, 12 | Nearest neighbors |
| --- | --- | --- | --- | --- |
| Asumi Ogasawara (Kamakura Police Station novels, V01–V07) | 7 4 6 6 4 6 3 | 5.5 / 6.0 | 5, 6, 7 | Reira Serizawa (3.00), Kushida Kikyō (3.32), Leen (3.87), Louis Miller (4.00), kana (4.36) |
| Momo Adachi (Peach Girl manga, V01–V18) | 7 5 6 2 7 3 4 | 6.0 / 4.0 | 7, 8, 4 | Iseri Nina (2.00), Laios (2.45), Yanami Anna (2.65), Aragaki Ayase (3.04), Kaori Miyazono (3.32) |

Among profiles published earlier, the cluster label changes for 54 at k = 8, 29 at k = 10 and 7 at k = 12. The refit over a larger cohort with one changed vector causes this. No score other than Kōenji Rokusuke's changed.

## Views and controls

- All 48 combinations of projection, color mode, cluster count and unit filter passed. The atlas displayed 134 characters, 7 factions and 8 historical agents, and the marker shapes distinguished the three units.
- Search found all 49 scoped names. The four-selection screenshot drew radar profiles for Elaina, Saya, Asumi Ogasawara and Momo Adachi, with Momo Adachi in the primary panel showing P7 A5 C6 T2 R7 I3 H4, Humane 6.0 and Structure 4.0. An agent looked at this screenshot and at the PCA cluster view.
- The label counts were 0 for none, 4 for selected, 39 for priority and 149 for all.

## Half points

Aragaki Ayase's R 6.5 remains the only published half point; this release adds none. One scorer proposed a P of 3.5 for Kōenji Rokusuke, and it was not adopted. In the v28 check an agent saw Ayase's R in her primary panel as "6.5" beside whole scores on the other axes, and her radar's R vertex drawn between grid lines with no added grid line; her ethics-map point is unaffected because R is not one of its coordinates. The tooltip and the synthetic-correction cases were not retested on the real atlas; the record below is from an earlier check, on a [disposable copy](../scripts/tests/half_point_fixture.py) with 133 subjects holding two synthetic profiles of whole and half scores, published through the real release script. An agent looked at its screenshots then.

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
