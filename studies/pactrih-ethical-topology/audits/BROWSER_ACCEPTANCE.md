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

**Passed on 21 December 2026 UTC** for dataset v23 and Atlas v4. The SHA-256 of [the tested file](../interactive/atlas.html) is `d0eafadd6f2309049f4e6e4ad375a1fdefa9d807b52775ec411d4943877b6f58`. This release adds Go Gunhee's reviewed successor to the Chisato Nishikigi, Takina Inoue, Rin Shima and Majima successors of the previous check, whose scores are unchanged. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chromium 158 (Chrome/158.0.8127.88) on Linux with Node.js 22.23.5, in a scheduled cloud session. The screenshots show the light color scheme. Neither the test nor the additional history check, run with Playwright in the same Chromium, reported page or console errors or requests from the page. During the run the session's network proxy refused one connection that Chromium made on its own behalf, to its component-update host; the page itself made none.

## Inherited histories

The test checked all five inherited reviews: each panel's review ID, description and current scores, the "Original v12 scores" entry and that both fit inside the panel. The additional Playwright check selected each character and read the panel from the page. The current reviews match the [successor records](../data/inherited_successors.json), and the original descriptions and vectors match the [published CSV](../data/pactrih_scores.csv). Each panel showed one current review above one original v12 entry. No earlier draft appeared in any history. An agent looked at the history screenshot, which shows Go Gunhee's panel with all seven cells of both rows readable.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 6, 7, 9 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 4, 4, 5 |
| Rin Shima | 8 8 7 3 6 2 2 | 9 10 7 2 8 1 0 | 8.0 / 5.0 | 7, 8, 4 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 2, 5, 3 |
| Go Gunhee | 8 7 8 9 6 4 4 | 9 9 10 10 9 3 5 | 7.5 / 8.5 | 6, 7, 9 |

Go Gunhee's nearest neighbors were Margaret Thatcher (1.73), Chisato Nishikigi (2.83), Sensei (3.00), Hazuki Ren (3.32) and Sung Jinwoo (3.46). In the refit Chisato's k = 8 label moved from 8 to 6, and Majima's labels moved from 3, 3 at k = 8 and 10 to 2 and 5. Their scores did not change. Cluster labels move with the cohort and are not ethical change.

## Views and controls

- All 48 combinations of projection, color mode, cluster count and unit filter passed. The atlas displayed 115 characters, 7 factions and 8 historical agents. The marker shapes distinguished the three units. The PCA screenshot showed the 130 subjects colored by Ward cluster at k = 10. The axes reported 60.4% and 27.8% of variance.
- Search found all 30 scoped additions. Selecting Hazuki Ren, Sakurakoji Kinako, Yoneme Mei and Onitsuka Tomari drew four radar profiles, with Onitsuka Tomari in the primary panel. Her nearest neighbors were Rin Shima, Tamaki Shintarou and Rupa at 1.41. The all-labels screenshot showed Rin Shima's panel with Tamaki Shintarou, Rupa and Onitsuka Tomari as the closest matches at 1.41.
- The label counts were 0 for none, 4 for selected, 39 for priority and 130 for all.

## Limits

As in the prior release, labels overlap in dense areas of the ethics map. Long names can be clipped at the right edge of the plot. Search, the selection list and the primary panel still exposed the full names. No clipping affected the five reviewed history panels.

This check covered headless Chromium in the light color scheme. It did not test other browsers, mobile devices, the dark theme, keyboard-only use, screen readers or the hosted copy. Screenshots stayed outside the repository.
