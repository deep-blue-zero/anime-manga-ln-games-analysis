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

**Passed on 20 December 2026 UTC** for dataset v22 and Atlas v4. The SHA-256 of [the tested file](../interactive/atlas.html) is `e95c8c7833158f744f0711aa6d576377befcee57f3a263cc8a25f6b48dc5e805`. This release adds Majima's reviewed successor to the Chisato Nishikigi, Takina Inoue and Rin Shima successors of the previous check, whose scores are unchanged. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chromium 158 (Chrome/158.0.8127.88) on Linux with Node.js 22.23.5, in a scheduled cloud session. The screenshots show the light color scheme. Neither the test nor the additional history check, run with Playwright in the same Chromium, reported page or console errors or requests from the page. During the run the session's network proxy refused one connection that Chromium made on its own behalf, to its component-update host; the page itself made none.

## Inherited histories

The test checked all four inherited reviews. An agent looked at the history view, which shows Majima's panel, and read the displayed review IDs, descriptions and scores of all four from the page. They match the [successor records](../data/inherited_successors.json), and the original descriptions and vectors match the [published CSV](../data/pactrih_scores.csv). Each ID wrapped inside the panel. Each panel showed one current review above one original v12 entry. All seven cells in each row were readable. No earlier draft appeared in any history.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 8, 7, 9 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 4, 4, 5 |
| Rin Shima | 8 8 7 3 6 2 2 | 9 10 7 2 8 1 0 | 8.0 / 5.0 | 7, 8, 4 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 3, 3, 3 |

Chisato's nearest neighbors were Nanase Tsubasa and Margaret Thatcher, each at distance 2.24. Chisato's k = 8 label moved from 6 to 8 in the refit; her scores did not change. Rin Shima's nearest neighbors were Tamaki Shintarou, Rupa and Onitsuka Tomari at distance 1.41. In the history screenshot Majima's point sat at (3, 6) and his radar showed the current review; Altair (Re:Creators) was his nearest neighbor at distance 3.16.

## Views and controls

- All 48 combinations of projection, color mode, cluster count and unit filter passed. The atlas displayed 115 characters, 7 factions and 8 historical agents. The marker shapes distinguished the three units. The PCA screenshot showed the 130 subjects colored by Ward cluster at k = 10. The axes reported 60.3% and 28.0% of variance.
- Search found all 30 scoped additions. Selecting Hazuki Ren, Sakurakoji Kinako, Yoneme Mei and Onitsuka Tomari drew four radar profiles. The primary panel showed Onitsuka Tomari. Onitsuka Tomari's nearest neighbor is now Rin Shima at 1.41, and choosing it switched the primary selection to Rin Shima. The all-labels screenshot showed Rin's panel with Tamaki Shintarou, Rupa and Onitsuka Tomari as the closest matches at 1.41.
- The label counts were 0 for none, 4 for selected, 39 for priority and 130 for all. Clearing the selection emptied the radar. Hovering over an exposed point showed its seven scores. Clicking selected the same subject.

## Limits

As in the prior release, labels overlap in dense areas of the ethics map. Long names, including the selected Love Live! Superstar!! profiles, can be clipped at the right edge. Search, the selection list and the primary panel still exposed the full names. No clipping affected the four reviewed history panels.

This check covered headless Chromium in the light color scheme. It did not test other browsers, mobile devices, the dark theme, keyboard-only use, screen readers or the hosted copy. Screenshots stayed outside the repository.
