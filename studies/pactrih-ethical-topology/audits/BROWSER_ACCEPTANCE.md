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

**Passed on 28 December 2026** for dataset v37 and Atlas v4. The SHA-256 of [the tested file](../interactive/atlas.html) is `e30dd00afaab500138c92d32d8c28569860abaf5828c824c18b3b21fa6306295`. This build adds John Paul, Williams, Motoya Kitsukawa and Narasaka Maaya to the four rows of the unmerged v36 draft (Heanna Sumire, Sebas Tian, Remedios Custodio and Clavis Shepherd), and refits the projection over 159 profiles. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chrome for Testing 159 (Chrome/159.0.8154.112) on Linux with Node.js 22.24.0, in the scheduled run's cloud environment. The script was the unmodified version on `main`. It reported no page or console errors and no requests beyond the file itself. The environment's proxy refused one connection from Chromium's own update service during the run; the page made none. After the test, an agent opened the same file offline in the same browser build through Playwright, selected all eight pending characters in turn, and read each primary panel and neighbor list. That pass also saw no page error and no outside request.

## Inherited histories

The test checked all eleven inherited reviews: each panel's review ID, description and current scores, the "Original v12 scores" entry and that both fit inside the panel. The values below come from the [successor records](../data/inherited_successors.json), the [published CSV](../data/pactrih_scores.csv) and the embedded records. This release adds none and changes no score among them. The cluster labels are those of this build.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 7, 4, 11 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 6, 3, 8 |
| Rin Shima | 8 8 7 2 6 1 1 | 9 10 7 2 8 1 0 | 8.0 / 4.5 | 7, 8, 6 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 3, 5, 3 |
| Go Gunhee | 8 7 8 9 6 4 4 | 9 9 10 10 9 3 5 | 7.5 / 8.5 | 8, 7, 9 |
| Sung Jinwoo | 7 4 7 6 5 7 8 | 8 8 8 8 7 4 7 | 5.5 / 6.5 | 6, 3, 8 |
| Kōenji Rokusuke | 4 5 5 2 3 4 5 | 6 8 5 2 6 4 3 | 4.5 / 3.5 | 4, 6, 7 |
| Lin Ling | 8 7 7 5 7 2 3 | 9 9 8 8 8 1 2 | 7.5 / 6.0 | 7, 4, 11 |
| Ayanokōji Kiyotaka | 4 2 3 5 5 9 8 | 6 3 5 7 8 8 5 | 3.0 / 4.0 | 3, 5, 5 |
| Kanon Shibuya | 8 6 7 5 6 2 1 | 10 9 9 8 9 1 1 | 7.0 / 6.0 | 7, 8, 4 |
| Queen (To Be Hero X) | 7 6 6 8 5 2 3 | 7 5 9 10 8 5 6 | 6.5 / 7.0 | 7, 8, 4 |

An agent looked at a full-page screenshot of Queen's history panel in this build. It shows the current review ID and scores above the original v12 scores and their original description. The other ten panels were not looked at by hand in this release, though the test rechecked them.

| Character | Nearest neighbors |
| --- | --- |
| John Paul | Keyaru / Keyarga (2.00), Psykos (3.16), Altair (3.32), Late-stage Eren Yeager (3.46), Yan Mo (3.74) |
| Williams | Remedios Custodio (3.46), Majima (3.87), Gendo Ikari (3.87), Louis Miller (3.87), Takina Inoue (4.24) |
| Motoya Kitsukawa | Shinonome Akito (2.00), Yoneme Mei (2.24), Heanna Sumire (2.29), Sakurakoji Kinako (2.45), Kanon Shibuya (2.65) |
| Narasaka Maaya | Yanami Anna (1.41), Umaru Doma (2.00), Onitsuka Tomari (2.00), Tamaki Shintarou (2.24), Yoneme Mei (2.45) |
| Heanna Sumire | Onitsuka Tomari (2.06), Leen (2.06), Saya (2.06), Motoya Kitsukawa (2.29), Kaori Miyazono (2.50) |
| Sebas Tian | Sung Jinwoo (2.65), Takina Inoue (2.83), Genos (3.32), Amai Mask (3.32), Tatsumaki (3.61) |
| Remedios Custodio | Schugel (3.32), Louis Miller (3.32), Williams (3.46), Sung Jinwoo (4.36), Asumi Ogasawara (4.36) |
| Clavis Shepherd | Takina Inoue (3.87), Adrian Rubinsky (3.87), Kogane Mochiko (4.12), Ayanokōji Kiyotaka (4.24), Rudeus Greyrat (4.36) |

## Projection

The release appended four rows to the v36 draft. Among the 155 profiles of that draft, the cluster label changes for 64 at k = 8, 24 at k = 10 and 34 at k = 12. The refit with four new vectors causes this. No published score changed.

## Views and controls

- All 48 combinations of projection, color mode, cluster count and unit filter passed. The atlas displayed 144 characters, 7 factions and 8 historical agents, and the marker shapes distinguished the three units.
- Search found all 59 scoped names. The four-selection screenshot drew radar profiles for the four characters added in this build. An agent looked at it with Motoya Kitsukawa in the primary panel, showing P6 A6 C7 T5 R5 I3 H2, Humane 6.0 and Structure 6.0, and at a single selection of John Paul, showing P4 A1 C6 T8 R7 I9 H10, Humane 2.5 and Structure 7.0. The agent also looked at the PCA cluster view.
- The label counts were 0 for none, 4 for selected, 39 for priority and 159 for all.

## Half points

The four characters added in this build have whole scores only. The pending release also holds the second half point, Heanna Sumire's H 2.5; the first is Aragaki Ayase's R 6.5. In this build an agent saw Sumire's H in her primary panel as "2.5" beside whole scores on the other axes, with her radar's H vertex between grid lines and no added grid line. Her ethics-map point is unaffected, because H is not one of its coordinates. In the v28 check an agent saw Ayase's R in her primary panel as "6.5" beside whole scores on the other axes, and her radar's R vertex drawn between grid lines with no added grid line; her ethics-map point is unaffected because R is not one of its coordinates. The tooltip and the synthetic-correction cases were not retested on the real atlas; the record below is from an earlier check, on a [disposable copy](../scripts/tests/half_point_fixture.py) with 133 subjects holding two synthetic profiles of whole and half scores, published through the real release script. An agent looked at its screenshots then.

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

As in the prior release, labels overlap in dense areas of the ethics map. Long names can be clipped at the right edge of the plot. Search, the selection list and the primary panel still exposed the full names. The test found no clipping in the eleven reviewed history panels.

This check covered headless Chrome in the light color scheme. It did not test other browsers, mobile devices, the dark color scheme, keyboard-only use, screen readers or the hosted copy. Screenshots stayed outside the repository.
