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

**Result: passed on 2026-12-15**, for CSV v16 and the atlas with SHA-256 `fc61ac810a15676e741b7cd9a315f1e1af644023e48e1a64a33ac6b4c17917e3`. This atlas was rebuilt after Iseri Nina's I was revised from 3 to 4, and the earlier check of this release no longer applies. A changed atlas needs a new check.

[check_atlas_browser.js](../scripts/check_atlas_browser.js) opened the file from disk in headless Chromium 158 (Chrome/158.0.8127.88) on Linux, in an interactive cloud session, using the page's light colors.

| Check | Observed |
| --- | --- |
| Ethics map and PCA; k = 8, 10, 12; both color modes; all four unit filters | All 48 combinations passed the script's mark-count and cluster-color checks |
| Units | 108 characters, 7 factions, 8 historical agents; 123 subjects |
| Scoped names | All 23 found by the script's search check |
| Labels | None 0, selected 4, priority 39, all 123 |
| Errors and requests | No page or console errors; the page made no outside request |

The script's other checks (selection, radar, nearest neighbors, tooltip and Clear) also passed. Its JSON result records only the totals above.

The script counted no outside request from the page. Requests the browser makes on its own behalf were not observed in this run.

An agent looked at three screenshots. The first showed the ethics map with four profiles selected. The selection panel showed Yanami Anna (Makeine LN, V01–BW_V09) with her recorded scores (P 8, A 6, C 6, T 2, R 6, I 3, H 2) and description, and the radar drew all four profiles, including Iseri Nina (Girls Band Cry TV, E01–E13), whose I point sits at 4. The second showed the PCA view colored by Ward cluster at k = 10. The third showed the ethics map with all labels; its selection panel showed Umaru Doma with Yanami Anna as nearest neighbor.

## Cosmetic findings

Neither blocks use, and both were present in the previous release.

- With "All labels", and with only the selected labels shown, some names run past the right edge of the ethics map and are cut off. They include the scoped names of Tamaki Shintarou, Iseri Nina and Yanami Anna. They stay available by tooltip and selection.
- Labels overlap where points are dense. The Iseri Nina, Tamaki Shintarou and Tsukinoki Koto labels overlap at Moral Structure 5.0.

## Not tested

Other browsers, phones and tablets, the dark color scheme, keyboard-only use, screen readers, and the copy GitHub serves. The screenshots were not compared pixel by pixel with the previous release.
