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

**Result: passed on 2026-12-16**, for CSV v17 and the atlas with SHA-256 `8e00a5049af58fc0df7a5a9d951bc2ddb5a47aef7ca6631cbb50f55c35a2bc85`. A changed atlas needs a new check.

[check_atlas_browser.js](../scripts/check_atlas_browser.js) opened the file from disk in headless Chromium 158 (Chrome/158.0.8127.88) on Linux, in a scheduled cloud session, using the page's light colors.

| Check | Observed |
| --- | --- |
| Ethics map and PCA; k = 8, 10, 12; both color modes; all four unit filters | All 48 combinations passed the script's mark-count and cluster-color checks |
| Units | 110 characters, 7 factions, 8 historical agents; 125 subjects |
| Scoped names | All 25 found by the script's search check |
| Labels | None 0, selected 4, priority 39, all 125 |
| Errors and requests | No page or console errors; the page made no outside request |

The script's other checks (selection, radar, nearest neighbors, tooltip and Clear) also passed. Its JSON result records only the totals above.

The script counted no outside request from the page. During the run the session's network proxy refused one connection that Chromium made on its own behalf, to its component-update host; the page itself made none.

An agent looked at three screenshots. The first showed the ethics map with four profiles selected: Iseri Nina, Yanami Anna, Kawaragi Momoka and Rupa. The selection panel showed Rupa (Girls Band Cry TV, E01–E13) with her recorded scores (P 8, A 8, C 7, T 3, R 6, I 3, H 1) and description, with Tamaki Shintarou as nearest neighbor, and the radar drew all four profiles. Kawaragi Momoka's point sits at Humane Regard 6.5 and Moral Structure 5.5, and Rupa's at 8.0 and 5.0. The second showed the PCA view colored by Ward cluster at k = 10. The third showed the ethics map with all labels; its selection panel showed Tamaki Shintarou (P 8, A 7, C 7, T 3, R 6, I 2, H 1) with Rupa as nearest neighbor.

## Cosmetic findings

Neither blocks use, and both were present in the previous release.

- With "All labels", and with only the selected labels shown, some names run past the right edge of the ethics map and are cut off. They include the scoped names of Tamaki Shintarou, Iseri Nina, Yanami Anna and Kawaragi Momoka. They stay available by tooltip and selection.
- Labels overlap where points are dense. The Iseri Nina, Rupa, Tamaki Shintarou and Tsukinoki Koto labels overlap at Moral Structure 5.0.

## Not tested

Other browsers, phones and tablets, the dark color scheme, keyboard-only use, screen readers, and the copy GitHub serves. The screenshots were not compared pixel by pixel with the previous release.
