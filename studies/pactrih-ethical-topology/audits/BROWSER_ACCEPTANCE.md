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

**Passed on 20 December 2026 UTC** for dataset v21 and Atlas v4. The SHA-256 of [the tested file](../interactive/atlas.html) is `2559b0aae4ad299281a6447ebca611990cbce12efa2d17781e050258a3f0e0b1`. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in an isolated headless Chrome 159.0.8154.108 session on Windows NT 10.0.26300 with Node.js 26.13.0. The window was set to 1280 × 1600. The screenshots show the dark color scheme. Neither the test nor the additional history check reported page or console errors or requests beyond the local atlas.

## Inherited histories

I inspected the history view and separate captures of each selected character. I also compared the displayed review IDs, descriptions and scores with the [successor records](../data/inherited_successors.json) and both original descriptions and vectors with the [published CSV](../data/pactrih_scores.csv). Each ID wrapped inside the panel. Each panel showed one current review above one original v12 entry. All seven cells in each row were readable. The earlier draft did not appear in either history.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 6, 7, 9 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 4, 4, 5 |

In the full history screenshot Chisato’s point sat at (8, 8). Her radar showed the current review. Nanase Tsubasa and Margaret Thatcher each appeared at distance 2.24.

## Views and controls

- All 48 combinations of projection, color mode, cluster count and unit filter passed. The atlas displayed 115 characters, 7 factions and 8 historical agents. The marker shapes distinguished the three units. The PCA screenshot showed the 130 subjects colored by Ward cluster at k = 10. The axes reported 60.5% and 27.9% of variance.
- Search found all 30 scoped additions. Selecting Hazuki Ren, Sakurakoji Kinako, Yoneme Mei and Onitsuka Tomari drew four radar profiles. The primary panel showed Onitsuka Tomari. Choosing a neighbor switched the primary selection to Tamaki Shintarou. The all-labels screenshot showed Yoneme Mei as the closest match at 1.00.
- The label counts were 0 for none, 4 for selected, 39 for priority and 130 for all. Clearing the selection emptied the radar. Hovering over an exposed point showed its seven scores. Clicking selected the same subject.

## Limits

As in the prior release, labels overlap in dense areas of the ethics map. Long names, including the selected Love Live! Superstar!! profiles, can be clipped at the right edge. Search, the selection list and the primary panel still exposed the full names. No clipping affected the two reviewed history panels.

This check covered desktop Chrome in the observed color scheme. It did not test other browsers, mobile devices, the light theme, keyboard-only use, screen readers or the hosted copy. Screenshots stayed outside the repository.
