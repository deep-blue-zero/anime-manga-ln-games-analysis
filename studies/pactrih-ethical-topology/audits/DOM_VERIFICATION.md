---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: dom_verification_report
scope: CSV_V13_ATLAS_V4
generation: V1.0
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# PACTRIH atlas v4: offline DOM verification

## Result

**50/50 cases passed; 0 failed; 13188 assertions attempted.** This test executed the generated atlas's actual, unchanged inline JavaScript with jsdom. It verified DOM state and event-handler behavior. **It is not a browser rendering test, and the real-browser smoke check remains pending.**

- Dataset: **117 rows** — **102 Character**, **7 Faction**, **8 Historical Agent**.
- New explicitly scoped profiles checked: **17/17**.
- Runtime errors: **0**; jsdom errors: **0**; console errors: **0**; console warnings: **0**.
- Node v24.22.3; jsdom 31.1.0; started 2026-12-10T22:11:22.429Z; finished 2026-12-10T22:11:25.248Z.

## Method and boundaries

The test reads the HTML as a string and runs it without modification in jsdom. It dispatches change, click, keyboard, mouseenter, mousemove, and mouseleave events to the actual controls/markers. It observes the resulting DOM, SVG attributes, tooltip text, selected chips, primary scores, neighbor buttons, and radar legends. No application-state hooks, function replacement, layout mocks, browser navigation, browser downloads, or remote-browser use were used. jsdom was installed from the official npm registry in a temporary dependency directory, without repository changes or installation scripts. No external resources are referenced by the page or enabled for loading.

Canonical row/name/type/vector/unit expectations and nearest-neighbor distances come from the CSV. Embedded PCA/cluster data are checked for finite values and their actual use by controls, not independently recomputed here. The 24-case control matrix covers both projections, all three cluster counts, and every unit filter.

The test checks full scoped names in search, scatter labels, primary headings, and radar legend spans. Wrap assertions cover word preservation, line limits, span offsets, and configured baseline spacing. These are semantic/attribute checks; they do not establish measured text width, absence of clipping, or real visual legibility.

## Coverage and behavior

- Ethics/PCA: real select handlers redraw points and axis descriptions; ethics quadrants/midlines disappear in PCA; sample PCA position changes; all coordinates remain finite across each filter.
- Ward k=8/10/12: active metric/legend/tooltip memberships update; same cluster receives consistent color tokens; all k clusters are represented with distinct tokens in the full dataset.
- Unit filters: observed marker counts and circle/diamond/triangle shapes match canonical units; the Dataset metric correctly remains 117. Filtering retains selected profiles and the primary panel.
- Search: exact and substring matching, case/whitespace normalization, button and Enter selection, no-op empty/unknown inputs, and non-Enter behavior are exercised.
- Selection/radar: 0–4 profiles, fifth-selection eviction, no duplicate on reselection, chip primary change, actual marker deselection, seven vertices per profile, and radial values matching canonical scores.
- Neighbors: five results and displayed distances checked independently for all 17 additions, with active unit filtering; buttons select the named neighbor, and comparisons remain capped at four. The neighbor pool remains the full dataset.
- Labels: selected/priority/all/none modes checked with every unit filter; full names are preserved.
- Tooltip and clear: actual show/move/hide events run; clear resets selection, primary scores, neighbor buttons, selected labels, and radar profiles. Tooltip positioning is not assessed.

## Cases

| Status | Case | Assertions |
| --- | --- | ---: |
| PASS | Offline unmodified source initialization and canonical payload parity | 722 |
| PASS | Control matrix: ethics, k=8, unit=All | 909 |
| PASS | Control matrix: ethics, k=8, unit=Character | 818 |
| PASS | Control matrix: ethics, k=8, unit=Faction | 49 |
| PASS | Control matrix: ethics, k=8, unit=Historical Agent | 54 |
| PASS | Control matrix: ethics, k=10, unit=All | 907 |
| PASS | Control matrix: ethics, k=10, unit=Character | 816 |
| PASS | Control matrix: ethics, k=10, unit=Faction | 48 |
| PASS | Control matrix: ethics, k=10, unit=Historical Agent | 53 |
| PASS | Control matrix: ethics, k=12, unit=All | 905 |
| PASS | Control matrix: ethics, k=12, unit=Character | 814 |
| PASS | Control matrix: ethics, k=12, unit=Faction | 48 |
| PASS | Control matrix: ethics, k=12, unit=Historical Agent | 53 |
| PASS | Control matrix: pca, k=8, unit=All | 706 |
| PASS | Control matrix: pca, k=8, unit=Character | 615 |
| PASS | Control matrix: pca, k=8, unit=Faction | 49 |
| PASS | Control matrix: pca, k=8, unit=Historical Agent | 54 |
| PASS | Control matrix: pca, k=10, unit=All | 704 |
| PASS | Control matrix: pca, k=10, unit=Character | 613 |
| PASS | Control matrix: pca, k=10, unit=Faction | 48 |
| PASS | Control matrix: pca, k=10, unit=Historical Agent | 53 |
| PASS | Control matrix: pca, k=12, unit=All | 702 |
| PASS | Control matrix: pca, k=12, unit=Character | 611 |
| PASS | Control matrix: pca, k=12, unit=Faction | 48 |
| PASS | Control matrix: pca, k=12, unit=Historical Agent | 53 |
| PASS | Reflexivity color handler and tooltip event lifecycle | 120 |
| PASS | All label modes and unit-filter interaction | 64 |
| PASS | Search normalization, Enter, unknown/empty queries and non-Enter key | 50 |
| PASS | Actual marker toggles, four-profile cap, eviction, chip primary and deselection | 538 |
| PASS | Scoped profile and semantic wrap: Ernst Zimmerman (LN through V14) | 33 |
| PASS | Scoped profile and semantic wrap: Endeavor (postwar accountability) | 33 |
| PASS | Scoped profile and semantic wrap: Erwin Smith (Survey Corps command) | 33 |
| PASS | Scoped profile and semantic wrap: Hange Zoë (command arc) | 28 |
| PASS | Scoped profile and semantic wrap: Hawks (war and postwar) | 28 |
| PASS | Scoped profile and semantic wrap: Lady Nagant (post-defection) | 33 |
| PASS | Scoped profile and semantic wrap: Roswaal L. Mathers (Re:Zero LN V15) | 33 |
| PASS | Scoped profile and semantic wrap: Regulus Corneas (Re:Zero LN V19) | 33 |
| PASS | Scoped profile and semantic wrap: Ruijerd Superdia (Mushoku Tensei LN V10) | 33 |
| PASS | Scoped profile and semantic wrap: Azami Nakiri (Central era) | 28 |
| PASS | Scoped profile and semantic wrap: Levi Ackerman (main manga command arc) | 33 |
| PASS | Scoped profile and semantic wrap: Chisaki Kai / Overhaul (Hassaikai project) | 33 |
| PASS | Scoped profile and semantic wrap: Natsuki Subaru (Re:Zero LN V25) | 33 |
| PASS | Scoped profile and semantic wrap: Rudeus Greyrat (Mushoku Tensei LN V15) | 33 |
| PASS | Scoped profile and semantic wrap: Sensei (Blue Archive; authored MAIN) | 33 |
| PASS | Scoped profile and semantic wrap: Kogane Mochiko (manga V08–V10) | 33 |
| PASS | Scoped profile and semantic wrap: Fujita Kotone (Dear through 037) | 33 |
| PASS | Four longest new labels retain scopes in simultaneous radar legends | 85 |
| PASS | Seven-axis nearest-neighbor values and buttons across all 17 new subjects | 1310 |
| PASS | Clear button resets primary, neighbors, labels and radar selection | 17 |
| PASS | No application runtime or console errors; input files unchanged | 6 |

## New-profile wrap text

Slashes below mark actual tspan breaks; the test joins the spans with spaces and requires exact equality to the full canonical scoped label.

| Full scoped label | Actual legend lines |
| --- | --- |
| Ernst Zimmerman (LN through V14) | Ernst Zimmerman (LN / through V14) |
| Endeavor (postwar accountability) | Endeavor (postwar / accountability) |
| Erwin Smith (Survey Corps command) | Erwin Smith (Survey Corps / command) |
| Hange Zoë (command arc) | Hange Zoë (command arc) |
| Hawks (war and postwar) | Hawks (war and postwar) |
| Lady Nagant (post-defection) | Lady Nagant / (post-defection) |
| Roswaal L. Mathers (Re:Zero LN V15) | Roswaal L. Mathers / (Re:Zero LN V15) |
| Regulus Corneas (Re:Zero LN V19) | Regulus Corneas (Re:Zero / LN V19) |
| Ruijerd Superdia (Mushoku Tensei LN V10) | Ruijerd Superdia (Mushoku / Tensei LN V10) |
| Azami Nakiri (Central era) | Azami Nakiri (Central era) |
| Levi Ackerman (main manga command arc) | Levi Ackerman (main manga / command arc) |
| Chisaki Kai / Overhaul (Hassaikai project) | Chisaki Kai / Overhaul / (Hassaikai project) |
| Natsuki Subaru (Re:Zero LN V25) | Natsuki Subaru (Re:Zero LN / V25) |
| Rudeus Greyrat (Mushoku Tensei LN V15) | Rudeus Greyrat (Mushoku / Tensei LN V15) |
| Sensei (Blue Archive; authored MAIN) | Sensei (Blue Archive; / authored MAIN) |
| Kogane Mochiko (manga V08–V10) | Kogane Mochiko (manga / V08–V10) |
| Fujita Kotone (Dear through 037) | Fujita Kotone (Dear / through 037) |

## Inputs and reproducibility

- HTML: `interactive/atlas.html`
- SHA-256: `3fd9760560b56c53947f67a70e36c2d240f5865cbec4b149468541f466974b60`
- CSV: `data/pactrih_scores.csv`
- SHA-256: `0f4d1d401fd4fe57af83813506451a295020206cca7506883b953a38ed22d34a`
- Run: `node studies/pactrih-ethical-topology/scripts/test_atlas_dom.js`

Input hashes were rechecked at completion; no repository files were written by the test. The published [DOM test](../scripts/test_atlas_dom.js) emits its detailed result to standard output; the [script instructions](../scripts/README.md) document the isolated jsdom dependency.

## Remaining limits

- jsdom has no rendering/layout engine. No claims about actual appearance, pixel bounds, tooltip placement, clipping, text collisions, browser font metrics, responsive layout, dark mode, CSS color-mix paint, accessibility interaction, or browser-native datalist behavior.
- PCA and cluster controls were exercised against the generated payload. This is not an independent recomputation or statistical validation of PCA/Ward.
- The test dispatches DOM events directly. It does not perform physical pointer hit testing, keyboard focus navigation, or real-browser automation.
- Real-browser smoke verification remains pending. No browser navigation, browser download, remote-browser access, or workaround was attempted.
