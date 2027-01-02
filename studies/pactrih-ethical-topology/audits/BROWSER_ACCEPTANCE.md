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

**Passed on 2 January 2027** for dataset v39 and Atlas v5. The SHA-256 of [the tested file](../interactive/atlas.html) is `d0ec600231fa01906f6a9c328554a14e933cb76a82cacaafed6037fa12e2a664`. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chrome for Testing 159 (Chrome/159.0.8154.112) on Linux with Node.js 22.24.0. It reported no page or console errors and no requests beyond the file itself. An agent then looked at screenshots of the opening view, one added series, the PCA cluster view, X's history panel, the four-subject comparison and the phone layout. The dark color scheme was last looked at in the v38 build, which used the same template. Two earlier drafts of v39, with 169 and 172 profiles, were checked first. This record covers only the file named above, which replaced them.

## Inherited histories

The test checked the history panels of all twelve inherited characters with a review: the latest review ID, its description and scores, the "Original v12 scores" entry and that the panel fits its contents. The values below come from the [successor records](../data/inherited_successors.json), the [published CSV](../data/pactrih_scores.csv) and the embedded records. This release adds X and a second review of Lin Ling. The cluster labels are those of this build.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 6, 7, 9 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 6, 7, 6 |
| Rin Shima | 8 8 7 2 6 1 1 | 9 10 7 2 8 1 0 | 8.0 / 4.5 | 7, 8, 5 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 3, 5, 3 |
| Go Gunhee | 8 7 8 9 6 4 4 | 9 9 10 10 9 3 5 | 7.5 / 8.5 | 6, 7, 9 |
| Sung Jinwoo | 7 4 7 6 5 7 8 | 8 8 8 8 7 4 7 | 5.5 / 6.5 | 6, 7, 6 |
| Kōenji Rokusuke | 4 5 5 2 3 4 5 | 6 8 5 2 6 4 3 | 4.5 / 3.5 | 5, 6, 7 |
| Lin Ling | 8 7 7 5 7 3 3 | 9 9 8 8 8 1 2 | 7.5 / 6.0 | 7, 4, 11 |
| Ayanokōji Kiyotaka | 4 2 3 5 5 9 8 | 6 3 5 7 8 8 5 | 3.0 / 4.0 | 3, 5, 3 |
| Kanon Shibuya | 8 6 7 5 6 2 1 | 10 9 9 8 9 1 1 | 7.0 / 6.0 | 7, 8, 4 |
| Queen (To Be Hero X) | 7 6 6 8 5 2 3 | 7 5 9 10 8 5 6 | 6.5 / 7.0 | 7, 8, 4 |
| X (To Be Hero X) | 6 5 5 4 4 4 5 | 8 9 7 5 8 2 5 | 5.5 / 4.5 | 5, 6, 7 |

An agent looked at a screenshot of X's panel, which shows the current review above the original v12 scores and their description. Lin Ling and Rin Shima each have two reviews. An agent read the text of both panels from the page. Lin Ling's shows the current review (8 7 7 5 7 3 3), then the earlier review (8 7 7 5 7 2 3) under its own ID and description, then the original v12 scores. Rin Shima's has the same order. For the other nine an agent read the current scores, means and cluster labels from the page, and the test rechecked their history panels.

An agent read the nearest neighbors of the eight reviews added in this release from the page.

| Character | Nearest neighbors |
| --- | --- |
| Nuaza | Takumi Ichinose (1.41), Keyaru / Keyarga (2.83), Tatsumaki (3.00), Schugel (3.00), Majima (3.32) |
| Miach Mihie | Yan Mo (1.41), Majima (3.00), Psykos (3.46), Black Legion (3.74), John Paul (4.00) |
| X (To Be Hero X) | Leen (2.00), Elaina (2.65), Saya (2.65), Reira Serizawa (2.83), Kōenji Rokusuke (3.00) |
| Lin Ling | Saki Yoshida (1.73), Fujita Kotone (1.73), Momoi Airi (1.73), Tenma Tsukasa (1.73), Shinichi Okazaki (2.00) |
| Grace | Louis Miller (2.00), Kushida Kikyō (3.00), Adrian Rubinsky (3.32), Clavis Shepherd (3.46), Hinami Aoi (3.46) |
| Akihiro Ruka | Lin Ling (2.00), Motoya Kitsukawa (2.00), Fujita Kotone (2.24), Laios (2.45), Shinonome Akito (2.45) |
| Onitsuka Natsumi | Kushida Kikyō (2.00), Kudo Eiha (2.45), Elaina (2.65), Kyoichi Otomo (2.65), Reira Serizawa (3.16) |
| Kudo Eiha | Onitsuka Natsumi (2.45), Kushida Kikyō (2.83), Reira Serizawa (2.83), Heanna Sumire (2.87), Asumi Ogasawara (3.00) |

## Projection

The release appends six rows to v38 and replaces the current vectors of X and Lin Ling. Among the profiles already published, the cluster label changes for 44 at k = 8, 21 at k = 10 and 70 at k = 12. The refit over 173 profiles causes this. It is not ethical change. Apart from X and Lin Ling, no published score changed.

## Views and controls

- The map opens with the eight historical figures and nothing else. Each is labeled, every label is inside the plot, and no figure hides another. Lyndon B. Johnson and Margaret Thatcher have equal coordinates and stand side by side.
- Each of the 66 series was added and removed in both projections. The number of marks and labels was right each time, and all were inside the plot. In the PCA view, adding a series moved no existing point.
- All 48 combinations of projection, color mode, cluster count and group passed. The atlas displayed 158 characters, 7 factions and 8 historical agents, and the marker shapes distinguished the three units.
- Search found all 73 scoped names, and each search added one subject to the map. The four-subject comparison, its radar, neighbor selection, tooltip and clearing worked.
- The label counts were 0 for none, 4 for selected, 39 for priority and 173 for all.
- At a phone width of 390 pixels, with one series added, the page did not scroll sideways and every mark and label was inside the plot.

## Half points

This release adds no half point. The four published ones are Aragaki Ayase's R 6.5, Heanna Sumire's H 2.5, Totsuki Sheena's T 5.5 and Miyagi's A 5.5. Their panels were read in the v38 build and not again by hand. The code that prints them is unchanged. The tooltip and the synthetic-correction cases were not retested on the real atlas. The record below is from an earlier check, on a [disposable copy](../scripts/tests/half_point_fixture.py) with 133 subjects holding two synthetic profiles of whole and half scores, published through the real release script. An agent looked at its screenshots then.

| Place | Seen |
| --- | --- |
| Primary panel, new profile | P5.5 A6 C0.5 T9.5 R7 I2.5 H3.5, with Humane 5.75 and Structure 5.0 |
| Primary panel, synthetic correction | P7.5 A4 C6.5 T6 R5 I0 H10, with Humane 5.75 and Structure 6.25, above the whole v12 scores |
| Tooltip | Both vectors and both means, in the same form |
| Ethics map | Each point at its exact means, including 5.75 and 6.25 |
| Radar | Vertices between the grid lines, and no added grid lines |
| Neighbors, clusters, unit filter, search, comparison | Both profiles took part like any other |

These readings come from that earlier check. The code that prints scores and means is unchanged. The optional DOM test was not run for this release.

The atlas has no filter, sort, histogram or export by score, so none was tested.

## Limits

Labels still overlap when many subjects are shown with all labels on, and a few overlap on a phone with a series added. With more than 25 subjects on the map, those with equal coordinates cover each other. Search, the selection list and the primary panel still expose every full name.

This check covered headless Chrome. It did not test other browsers, physical phones, keyboard-only use, screen readers or the hosted copy. Screenshots stayed outside the repository.
