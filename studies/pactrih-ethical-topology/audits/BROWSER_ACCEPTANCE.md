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

**Result: passed on 2026-12-19**, for dataset v21 and the atlas with SHA-256 `ec14e3800b837571a380323c37e89f06f41186b8aa5ca4dfd04e1588fb3518ca`. A changed atlas needs a new check.

[check_atlas_browser.js](../scripts/check_atlas_browser.js) opened the file from disk in headless Chromium 158 (Chrome/158.0.8127.88) on Linux, in a cloud session, using the page's light colors.

| Check | Observed |
| --- | --- |
| Ethics map and PCA; k = 8, 10, 12; both color modes; all four unit filters | All 48 combinations passed the script's mark-count and cluster-color checks |
| Units | 115 characters, 7 factions, 8 historical agents; 130 subjects |
| Scoped names | All 30 found by the script's search check |
| Inherited reviews | Both checked by the script (Chisato Nishikigi and Takina Inoue) |
| Labels | None 0, selected 4, priority 39, all 130 |
| Errors and requests | No page or console errors; the page made no outside request |

The script's other checks (selection, radar, nearest neighbors, tooltip and Clear) also passed. Its JSON result records only the totals above.

The script counted no outside request from the page. During the run the session's network proxy refused one connection that Chromium made on its own behalf, to its component-update host; the page itself made none.

An agent looked at the script's four screenshots and at one more taken with Playwright in the same Chromium build:

- **Chisato Nishikigi (script screenshot `inherited-history.png`).** The selection panel named the current review `assessment:lycoris-recoil:nishikigi-chisato@television-anime~inherited-v12.r1` with its description and scores P 9, A 7, C 9, T 5, R 6, I 2, H 3, Humane 8.0 and Structure 7.0. Below it, an "Original v12 scores" box showed the unchanged v12 description and P 10, A 9, C 10, T 8, R 8, I 1, H 3. Her point sits at Humane Regard 8.0 and Moral Structure 7.0. Nearest neighbors were Hestia (DanMachi) at 1.41, Fujita Kotone at 2.45, Yasushi Takagi at 2.65, Sakurakoji Kinako at 3.00 and Nobuo Terashima at 3.16. The radar drew her current vector.
- **Takina Inoue (Playwright screenshot).** The selection panel named `assessment:lycoris-recoil:inoue-takina@television-anime~inherited-v12.r1` with its description and P 7, A 5, C 7, T 3, R 6, I 4, H 7, Humane 6.0 and Structure 5.0. The "Original v12 scores" box showed the unchanged v12 description and P 7, A 7, C 7, T 7, R 7, I 4, H 7. Her point sits at Humane Regard 6.0 and Moral Structure 5.0. Nearest neighbors were Rudeus Greyrat (Mushoku Tensei LN V15) at 2.45, Kogane Mochiko at 3.16, Ren Honjo at 4.12, Iseri Nina at 4.12 and Reira Serizawa at 4.24. The page made no outside request.
- **Four selected (`ethics-four-selected.png`).** Hazuki Ren, Sakurakoji Kinako, Yoneme Mei and Onitsuka Tomari were selected. Onitsuka Tomari's panel showed P 8, A 7, C 7, T 3, R 6, I 3, H 2, and the radar drew all four profiles.
- **PCA (`pca-clusters.png`).** The PCA view colored by Ward cluster at k = 10 drew all 130 subjects.
- **All labels (`ethics-all-labels.png`).** The ethics map drew every label. Tamaki Shintarou's panel showed P 8, A 7, C 7, T 3, R 6, I 2, H 1, with Yoneme Mei at 1.00 as nearest neighbor.

## Cosmetic findings

Neither blocks use, and both were present in the previous release.

- With "All labels", and with only the selected labels shown, some names run past the right edge of the ethics map and are cut off, including the scoped Love Live! Superstar!! names. They stay available by tooltip and selection.
- Labels overlap where points are dense, for example near Moral Structure 5.0 (Iseri Nina, Awa Subaru, Onitsuka Tomari) and along the top edge.

## Not tested

Other browsers, phones and tablets, the dark color scheme, keyboard-only use, screen readers, and the copy GitHub serves. The screenshots were not compared pixel by pixel with the previous release.
