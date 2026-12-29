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

**Passed on 27 December 2026** for dataset v35 and Atlas v4. The SHA-256 of [the tested file](../interactive/atlas.html) is `82a07db64d3fda8ab7f1d189d21194a8fa250faf02f889b29b25686046147a1c`. This build adds Aki Hayakawa and Luo Li, publishes reviewed successors for the inherited Kanon Shibuya and Queen (To Be Hero X), replaces the rows of Hazuki Ren, Yoneme Mei, Sakurakoji Kinako and Onitsuka Tomari in place, and refits the projection over 151 profiles. Two earlier drafts in the same pull request, numbered v35 and v36, also passed. Review then changed a score, so all eight assessments were rebuilt into this one release, and this record covers only the rebuilt file. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chrome for Testing 159 (Chrome/159.0.8154.112) on Linux with Node.js 22.24.0, in the scheduled run's cloud environment. The script was the unmodified version on `main`. It reported no page or console errors and no requests beyond the file itself. The environment's proxy refused one connection from Chromium's own update service during the run; the page made none. After the test, an agent opened the same file offline in the same browser build through Playwright, selected all eight released characters in turn, then two groups of four, and read each primary panel and neighbor list. That pass also saw no page error and no outside request.

## Inherited histories

The test checked all eleven inherited reviews: each panel's review ID, description and current scores, the "Original v12 scores" entry and that both fit inside the panel. The values below come from the [successor records](../data/inherited_successors.json), the [published CSV](../data/pactrih_scores.csv) and the embedded records. This release adds two, for Kanon Shibuya and Queen (To Be Hero X). The scores of the other nine are unchanged.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 7, 5, 11 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 3, 3, 3 |
| Rin Shima | 8 8 7 2 6 1 1 | 9 10 7 2 8 1 0 | 8.0 / 4.5 | 7, 8, 5 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 3, 3, 3 |
| Go Gunhee | 8 7 8 9 6 4 4 | 9 9 10 10 9 3 5 | 7.5 / 8.5 | 8, 7, 9 |
| Sung Jinwoo | 7 4 7 6 5 7 8 | 8 8 8 8 7 4 7 | 5.5 / 6.5 | 3, 3, 3 |
| Kōenji Rokusuke | 4 5 5 2 3 4 5 | 6 8 5 2 6 4 3 | 4.5 / 3.5 | 4, 6, 7 |
| Lin Ling | 8 7 7 5 7 2 3 | 9 9 8 8 8 1 2 | 7.5 / 6.0 | 7, 5, 11 |
| Ayanokōji Kiyotaka | 4 2 3 5 5 9 8 | 6 3 5 7 8 8 5 | 3.0 / 4.0 | 3, 3, 3 |
| Kanon Shibuya | 8 6 7 5 6 2 1 | 10 9 9 8 9 1 1 | 7.0 / 6.0 | 7, 8, 5 |
| Queen (To Be Hero X) | 7 6 6 8 5 2 3 | 7 5 9 10 8 5 6 | 6.5 / 7.0 | 7, 5, 11 |

An agent looked at a full-page screenshot of Kanon Shibuya's history panel in this build. It shows the current review ID and scores above the original v12 scores and their original description. Queen's was looked at in the previous draft and has not changed since. The other nine were not looked at by hand in this release, though the test rechecked them.

| Character | Nearest neighbors |
| --- | --- |
| Aki Hayakawa | Iseri Nina (1.73), Kaori Miyazono (2.45), Kawaragi Momoka (2.45), Laios (2.65), Osaki Nana (2.83) |
| Luo Li | Queen (To Be Hero X) (3.00), Saya (3.74), Leen (3.87), Sakurakoji Kinako (4.00), Yoneme Mei (4.12) |
| Sakurakoji Kinako | Kanon Shibuya (1.00), Yoneme Mei (1.73), Kusanagi Nene (1.73), Shinonome Akito (2.00), Hestia (2.24) |
| Onitsuka Tomari | Yanami Anna (1.41), Laios (1.73), Yoneme Mei (2.00), Akagi Yuina (2.24), Tamaki Shintarou (2.24) |
| Kanon Shibuya | Sakurakoji Kinako (1.00), Kusanagi Nene (1.41), Akagi Yuina (1.73), Shinonome Akito (1.73), Saki Yoshida (2.00) |
| Queen (To Be Hero X) | Hazuki Ren (2.83), Otori Emu (2.83), Luo Li (3.00), Momoi Airi (3.46), Go Gunhee (3.61) |
| Hazuki Ren | Momoi Airi (2.00), Otori Emu (2.00), Tenma Tsukasa (2.45), Shinonome Akito (2.65), Kanon Shibuya (2.83) |
| Yoneme Mei | Sakurakoji Kinako (1.73), Kanon Shibuya (2.00), Onitsuka Tomari (2.00), Kusanagi Nene (2.00), Akagi Yuina (2.24) |

## Projection

The release appended two rows. Among profiles already published, the cluster label changes for 45 at k = 8, 31 at k = 10 and 6 at k = 12. The refit with two new and six changed vectors causes this. No score other than those of the eight released characters changed.

## Views and controls

- All 48 combinations of projection, color mode, cluster count and unit filter passed. The atlas displayed 136 characters, 7 factions and 8 historical agents, and the marker shapes distinguished the three units.
- Search found all 51 scoped names. The four-selection screenshot drew radar profiles for Asumi Ogasawara, Momo Adachi, Aki Hayakawa and Luo Li, with Luo Li in the primary panel showing P7 A6 C6 T6 R3 I2 H4, Humane 6.5 and Structure 6.0. An agent looked at this screenshot and at the PCA cluster view. Two further four-selection views, of Aki, Luo Li, Kinako and Tomari and of Aki, Kinako, Queen and Kanon, showed each vector in the radar. In the second, Kanon's panel showed P8 A6 C7 T5 R6 I2 H1. Tomari's panel showed P7 A6 C6 T3 R6 I3 H2 and the note that her period starts at S3E02. The labels of Aki, Luo Li, Kinako and Kanon overlap on the ethics map, because all four have Structure 6.0, and Kinako and Kanon share one point.
- The label counts were 0 for none, 4 for selected, 39 for priority and 151 for all.

## Half points

Aragaki Ayase's R 6.5 remains the only published half point; this release adds none. One scorer proposed R 5.5 for Tomari, and the integration adopted 6. In the v28 check an agent saw Ayase's R in her primary panel as "6.5" beside whole scores on the other axes, and her radar's R vertex drawn between grid lines with no added grid line; her ethics-map point is unaffected because R is not one of its coordinates. The tooltip and the synthetic-correction cases were not retested on the real atlas; the record below is from an earlier check, on a [disposable copy](../scripts/tests/half_point_fixture.py) with 133 subjects holding two synthetic profiles of whole and half scores, published through the real release script. An agent looked at its screenshots then.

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
