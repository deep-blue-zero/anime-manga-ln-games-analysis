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

**Passed on 22 December 2026 UTC** for dataset v25 and Atlas v4. The SHA-256 of [the tested file](../interactive/atlas.html) is `4013869fcc4e693da2806354ac664f3f88e1b8c636604e4e66f283782dc204f9`. This release adds two new scoped profiles, Laios and Marcille (Delicious in Dungeon manga, V01–V14). The six inherited successors of the previous check (Chisato Nishikigi, Takina Inoue, Rin Shima, Majima, Go Gunhee and Sung Jinwoo) are unchanged. A changed atlas needs a new check.

[The browser test](../scripts/check_atlas_browser.js) opened the local file in headless Chromium 159 (Chrome/159.0.8154.112) on Linux with Node.js 22.24.0, in a scheduled cloud session. The screenshots show the light color scheme. Neither the test nor the additional panel and history check, run with Playwright in the same Chromium, reported page or console errors or requests from the page. During the run the session's network proxy refused one connection that Chromium made on its own behalf, to its component-update host; the page itself made none.

## Inherited histories

The test checked all six inherited reviews: each panel's review ID, description and current scores, the "Original v12 scores" entry and that both fit inside the panel. The additional Playwright check selected each character and read the panel from the page. The current reviews match the [successor records](../data/inherited_successors.json), and the original descriptions and vectors match the [published CSV](../data/pactrih_scores.csv). Each panel showed one current review above one original v12 entry. No earlier draft appeared in any history. The session looked at the history screenshot, which shows Sung Jinwoo's panel with all seven cells of both rows readable.

| Character | Current review in P A C T R I H order | Original v12 | Regard / structure | Clusters at k = 8, 10, 12 |
| --- | --- | --- | --- | --- |
| Chisato Nishikigi | 9 7 9 7 7 3 4 | 10 9 10 8 8 1 3 | 8.0 / 8.0 | 6, 7, 9 |
| Takina Inoue | 7 4 7 4 5 6 8 | 7 7 7 7 7 4 7 | 5.5 / 5.5 | 4, 4, 5 |
| Rin Shima | 8 8 7 3 6 2 2 | 9 10 7 2 8 1 0 | 8.0 / 5.0 | 7, 8, 4 |
| Majima | 4 2 5 7 3 8 9 | 4 2 6 9 5 7 9 | 3.0 / 6.0 | 2, 5, 3 |
| Go Gunhee | 8 7 8 9 6 4 4 | 9 9 10 10 9 3 5 | 7.5 / 8.5 | 6, 7, 9 |
| Sung Jinwoo | 7 4 7 6 5 7 8 | 8 8 8 8 7 4 7 | 5.5 / 6.5 | 4, 4, 5 |

All six reviewed characters kept the same scores and cluster labels as in the previous check. Sung Jinwoo's nearest neighbors were again Takina Inoue (2.24), Tatsumaki (2.83), Louis Miller (3.16), Takumi Ichinose (3.32) and Amai Mask (3.46), and Go Gunhee's again Margaret Thatcher (1.73), Chisato Nishikigi (2.83), Sensei (3.00), Hazuki Ren (3.32) and Kureha Claret (3.61). Among all previously published profiles the changelog reports 10 label changes at k = 8, 0 at k = 10 and 0 at k = 12. No score changed. Cluster labels move with the cohort and are not ethical change.

## New profiles

The additional Playwright check selected Laios and Marcille and read their panels. Both match their rows in the [published CSV](../data/pactrih_scores.csv) and their assessments in `maintenance/assessments/delicious-in-dungeon/`. Neither has a score history, as expected for new profiles.

| Character | Scores in P A C T R I H order | Regard / structure | Clusters at k = 8, 10, 12 | Nearest neighbors |
| --- | --- | --- | --- | --- |
| Laios (Delicious in Dungeon manga, V01–V14) | 8 6 7 5 7 3 4 | 7.0 / 6.0 | 6, 7, 9 | Osaki Nana and Marcille (1.73), Ren Honjo (2.00) |
| Marcille (Delicious in Dungeon manga, V01–V14) | 8 6 7 6 8 3 3 | 7.0 / 6.5 | 6, 7, 9 | Osaki Nana (1.41), Laios (1.73), Saki Yoshida (2.45) |

## Views and controls

- All 48 combinations of projection, color mode, cluster count and unit filter passed. The atlas displayed 117 characters, 7 factions and 8 historical agents. The marker shapes distinguished the three units. The PCA screenshot showed the 132 subjects colored by Ward cluster at k = 10. The axes reported 60.6% and 27.6% of variance.
- Search found all 32 scoped additions. The four-selection screenshot drew radar profiles for Yoneme Mei, Onitsuka Tomari, Laios and Marcille, with Marcille in the primary panel showing P8 A6 C7 T6 R8 I3 H3 and her description; her nearest neighbors were Osaki Nana (1.41) and Laios (1.73). The session looked at the PCA, four-selection and history screenshots.
- The label counts were 0 for none, 4 for selected, 39 for priority and 132 for all.

## Limits

As in the prior release, labels overlap in dense areas of the ethics map. Long names can be clipped at the right edge of the plot. Search, the selection list and the primary panel still exposed the full names. No clipping affected the six reviewed history panels or the two new panels.

This check covered headless Chromium in the light color scheme. It did not test other browsers, mobile devices, the dark theme, keyboard-only use, screen readers or the hosted copy. Screenshots stayed outside the repository.
