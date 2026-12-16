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

**Result: passed on 2026-12-16**, for CSV v19 and the atlas with SHA-256 `7c3d9f1099262d8ca749ad7a32fa1dd8e77931f492b70c21bab468078d5536bb`. A changed atlas needs a new check.

[check_atlas_browser.js](../scripts/check_atlas_browser.js) opened the file from disk in headless Chromium 158 (Chrome/158.0.8127.88) on Linux, in a scheduled cloud session, using the page's light colors.

| Check | Observed |
| --- | --- |
| Ethics map and PCA; k = 8, 10, 12; both color modes; all four unit filters | All 48 combinations passed the script's mark-count and cluster-color checks |
| Units | 114 characters, 7 factions, 8 historical agents; 129 subjects |
| Scoped names | All 29 found by the script's search check |
| Labels | None 0, selected 4, priority 39, all 129 |
| Errors and requests | No page or console errors; the page made no outside request |

The script's other checks (selection, radar, nearest neighbors, tooltip and Clear) also passed. Its JSON result records only the totals above.

The script counted no outside request from the page. During the run the session's network proxy refused one connection that Chromium made on its own behalf, to its component-update host; the page itself made none.

An agent looked at three screenshots. The first showed the ethics map with four profiles selected: Awa Subaru, Hazuki Ren, Sakurakoji Kinako and Yoneme Mei. The selection panel showed Yoneme Mei (Love Live! Superstar!! TV, S2E01–S3E12) with her recorded scores (P 8, A 7, C 7, T 4, R 6, I 2, H 1) and description, Humane 7.5 and Structure 5.5, with Tamaki Shintarou and Sakurakoji Kinako as nearest neighbors at distance 1.00, and the radar drew all four profiles. Sakurakoji Kinako's point sits at Humane Regard 7.5 and Moral Structure 6.0. The second showed the PCA view colored by Ward cluster at k = 10. The third showed the ethics map with all labels; its selection panel showed Tamaki Shintarou (P 8, A 7, C 7, T 3, R 6, I 2, H 1) with Yoneme Mei as nearest neighbor.

## Cosmetic findings

Neither blocks use, and both were present in the previous release.

- With "All labels", and with only the selected labels shown, some names run past the right edge of the ethics map and are cut off. They include the scoped names of Hazuki Ren, Sakurakoji Kinako and Yoneme Mei. They stay available by tooltip and selection.
- Labels overlap where points are dense. The Iseri Nina and Awa Subaru labels overlap near Moral Structure 5.0, and the Kawaragi Momoka and Yoneme Mei labels overlap near 5.5.

## Not tested

Other browsers, phones and tablets, the dark color scheme, keyboard-only use, screen readers, and the copy GitHub serves. The screenshots were not compared pixel by pixel with the previous release.
