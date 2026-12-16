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

**Result: passed on 2026-12-16**, for CSV v18 and the atlas with SHA-256 `543e924e74b637a770df4c24cc6a4971b1a3aebe34639a92bf169fb2a104e303`. A changed atlas needs a new check.

[check_atlas_browser.js](../scripts/check_atlas_browser.js) opened the file from disk in headless Chromium 158 (Chrome/158.0.8127.88) on Linux, in a scheduled cloud session, using the page's light colors.

| Check | Observed |
| --- | --- |
| Ethics map and PCA; k = 8, 10, 12; both color modes; all four unit filters | All 48 combinations passed the script's mark-count and cluster-color checks |
| Units | 112 characters, 7 factions, 8 historical agents; 127 subjects |
| Scoped names | All 27 found by the script's search check |
| Labels | None 0, selected 4, priority 39, all 127 |
| Errors and requests | No page or console errors; the page made no outside request |

The script's other checks (selection, radar, nearest neighbors, tooltip and Clear) also passed. Its JSON result records only the totals above.

The script counted no outside request from the page. During the run the session's network proxy refused one connection that Chromium made on its own behalf, to its component-update host; the page itself made none.

An agent looked at three screenshots. The first showed the ethics map with four profiles selected: Kawaragi Momoka, Rupa, Awa Subaru and Hazuki Ren. The selection panel showed Hazuki Ren (Love Live! Superstar!! TV, S1E01–S3E12) with her recorded scores (P 8, A 6, C 8, T 8, R 8, I 3, H 3) and description, Humane 7.0 and Structure 8.0, with Osaki Nana as nearest neighbor, and the radar drew all four profiles. Awa Subaru's point sits at Humane Regard 7.0 and Moral Structure 5.0. The second showed the PCA view colored by Ward cluster at k = 10. The third showed the ethics map with all labels; its selection panel showed Osaki Nana (P 8, A 6, C 7, T 6, R 8, I 4, H 4) with Hazuki Ren among her nearest neighbors.

## Cosmetic findings

Neither blocks use, and both were present in the previous release.

- With "All labels", and with only the selected labels shown, some names run past the right edge of the ethics map and are cut off. They include the scoped names of Hazuki Ren, Iseri Nina, Awa Subaru and Kawaragi Momoka. They stay available by tooltip and selection.
- Labels overlap where points are dense. The Iseri Nina, Awa Subaru, Rupa and Kawaragi Momoka labels overlap near Moral Structure 5.0.

## Not tested

Other browsers, phones and tablets, the dark color scheme, keyboard-only use, screen readers, and the copy GitHub serves. The screenshots were not compared pixel by pixel with the previous release.
