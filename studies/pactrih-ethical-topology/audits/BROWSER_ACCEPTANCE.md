---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: validation_report
scope: ATLAS_V5_REAL_BROWSER_SMOKE_CHECK
generation: V1.0
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Atlas real-browser check

**Passed on 29 December 2026** for dataset v38 and Atlas v5. The SHA-256 of [the tested file](../interactive/atlas.html) is `23444c7b03a95982bdf6da286c85f60d95bb90f33eecade57f04cba77282e297`. Atlas v5 changes the display only. The embedded scores, descriptions, PCA coordinates and clusters are identical to those of the v4 build of dataset v38, which was checked the same day. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chrome for Testing 159 (Chrome/159.0.8154.112) on Linux with Node.js 22.24.0. It was extended for v5. It reported no page or console errors and no requests beyond the file itself. An agent then looked at screenshots of the opening view, one added series, two added series, the PCA cluster view, Queen's history panel, the phone layout and the dark color scheme.

## Inherited histories

The test checked all eleven inherited reviews: each panel's review ID, description and current scores, the "Original v12 scores" entry and that both fit inside the panel. The values below come from the [successor records](../data/inherited_successors.json), the [published CSV](../data/pactrih_scores.csv) and the embedded records. This release adds none and changes no score among them. The cluster labels are those of this build.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 6, 4, 9 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 4, 3, 8 |
| Rin Shima | 8 8 7 2 6 1 1 | 9 10 7 2 8 1 0 | 8.0 / 4.5 | 7, 8, 11 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 3, 5, 3 |
| Go Gunhee | 8 7 8 9 6 4 4 | 9 9 10 10 9 3 5 | 7.5 / 8.5 | 6, 4, 9 |
| Sung Jinwoo | 7 4 7 6 5 7 8 | 8 8 8 8 7 4 7 | 5.5 / 6.5 | 4, 3, 8 |
| Kōenji Rokusuke | 4 5 5 2 3 4 5 | 6 8 5 2 6 4 3 | 4.5 / 3.5 | 5, 6, 7 |
| Lin Ling | 8 7 7 5 7 2 3 | 9 9 8 8 8 1 2 | 7.5 / 6.0 | 6, 4, 9 |
| Ayanokōji Kiyotaka | 4 2 3 5 5 9 8 | 6 3 5 7 8 8 5 | 3.0 / 4.0 | 3, 5, 5 |
| Kanon Shibuya | 8 6 7 5 6 2 1 | 10 9 9 8 9 1 1 | 7.0 / 6.0 | 7, 8, 4 |
| Queen (To Be Hero X) | 7 6 6 8 5 2 3 | 7 5 9 10 8 5 6 | 6.5 / 7.0 | 7, 8, 4 |

An agent looked at a full-page screenshot of Queen's history panel in this v5 build. It shows the current review ID and scores above the original v12 scores and their original description. The other ten panels were not looked at by hand in this release, though the test rechecked them.

The neighbors below were read in the v4 build of the same dataset. Their inputs have not changed.

| Character | Nearest neighbors |
| --- | --- |
| Kyoichi Otomo | Kusunoki (2.24), Elaina (2.83), Aragaki Ayase (2.87), Kushida Kikyō (3.32), Kogane Mochiko (3.32) |
| Fujinami Kaho | Saki Yoshida (1.00), Akagi Yuina (1.41), Marcille (1.41), Kanon Shibuya (1.73), Lin Ling (1.73) |
| Yomiuri Shiori | Umaru Doma (1.73), Yanami Anna (1.73), Onitsuka Tomari (1.73), Narasaka Maaya (1.73), Miyagi (2.06) |
| Hinami Aoi | Kogane Mochiko (1.73), Kushida Kikyō (2.65), Louis Miller (3.46), Aragaki Ayase (3.50), Takina Inoue (3.61) |
| Totsuki Sheena | Nobuo Terashima (1.50), Hitagi Senjougahara (2.06), Kiriyama Rei (2.29), Azusawa Kohane (2.29), Tenma Saki (2.29) |
| Cartethyia | Chisato Nishikigi (2.00), Go Gunhee (2.00), Hazuki Ren (2.24), Tenma Tsukasa (2.24), Margaret Thatcher (2.65) |
| Kusunoki | Momo Adachi (1.73), Aragaki Ayase (2.06), Kyoichi Otomo (2.24), Iseri Nina (2.65), Miyagi (3.04) |
| Miyagi | Yanami Anna (1.12), Onitsuka Tomari (1.80), Tsukinoki Koto (2.06), Yomiuri Shiori (2.06), Umaru Doma (2.29) |

## Projection

The release appends eight rows to v37. Among its 159 profiles, the cluster label changes for 62 at k = 8, 18 at k = 10 and 50 at k = 12. The refit with eight new vectors causes this. No published score changed.

## Views and controls

- The map opens with the eight historical figures and nothing else. Each is labeled, every label is inside the plot, and no figure hides another. Lyndon B. Johnson and Margaret Thatcher have equal coordinates and stand side by side.
- Each of the 64 series was added and removed in both projections. The number of marks and labels was right each time, and all were inside the plot. In the PCA view, adding a series moved no existing point.
- All 48 combinations of projection, color mode, cluster count and group passed. The atlas displayed 152 characters, 7 factions and 8 historical agents, and the marker shapes distinguished the three units.
- Search found all 67 scoped names, and each search added one subject to the map. The four-subject comparison, its radar, neighbor selection, tooltip and clearing worked.
- The label counts were 0 for none, 4 for selected, 39 for priority and 167 for all.
- At a phone width of 390 pixels, with one series added, the page did not scroll sideways and every mark and label was inside the plot.

## Half points

Two characters added in dataset v38 have a half point: Totsuki Sheena's T 5.5 and Miyagi's A 5.5. Both axes are ethics-map coordinates. The panels show the half points beside whole scores and the exact means, 6.25 and 6.75. On the map each point sits between the neighboring whole and half positions. On the radar each vertex falls between two values, and no grid line is added. The two published half points, Aragaki Ayase's R 6.5 and Heanna Sumire's H 2.5, still read as "6.5" and "2.5". The tooltip and the synthetic-correction cases were not retested on the real atlas. The record below is from an earlier check, on a [disposable copy](../scripts/tests/half_point_fixture.py) with 133 subjects holding two synthetic profiles of whole and half scores, published through the real release script. An agent looked at its screenshots then.

| Place | Seen |
| --- | --- |
| Primary panel, new profile | P5.5 A6 C0.5 T9.5 R7 I2.5 H3.5, with Humane 5.75 and Structure 5.0 |
| Primary panel, synthetic correction | P7.5 A4 C6.5 T6 R5 I0 H10, with Humane 5.75 and Structure 6.25, above the whole v12 scores |
| Tooltip | Both vectors and both means, in the same form |
| Ethics map | Each point at its exact means, including 5.75 and 6.25 |
| Radar | Vertices between the grid lines, and no added grid lines |
| Neighbors, clusters, unit filter, search, comparison | Both profiles took part like any other |

These readings come from the v4 build of the same dataset. The code that prints scores and means is unchanged, and the optional DOM test compared every one of them with the data in this build.

The atlas has no filter, sort, histogram or export by score, so none was tested.

## Limits

Labels still overlap when many subjects are shown with all labels on, and a few overlap on a phone with a series added. With more than 25 subjects on the map, those with equal coordinates cover each other. Search, the selection list and the primary panel still expose every full name.

This check covered headless Chrome. It did not test other browsers, physical phones, keyboard-only use, screen readers or the hosted copy. Screenshots stayed outside the repository.
