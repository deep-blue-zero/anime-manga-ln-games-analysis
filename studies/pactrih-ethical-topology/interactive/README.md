# Interactive

[atlas.html](atlas.html) is the self-contained Interactive Ethical Atlas v4, generated from the canonical 117-subject CSV. Download it and open the downloaded HTML file directly in a modern browser. No network fetch or local server is required; viewing its source on GitHub does not execute it.

It retains the ethics map, PCA projection, Ward k=8/10/12 color views, seven-axis Euclidean nearest neighbors, up to four selected-subject radar profiles, labels/search, unit filter, and circle/diamond/triangle markers for characters, factions, and historical agents. Long source/era labels wrap in the radar legend.

The [CSV](../data/pactrih_scores.csv) is the numerical authority. The atlas is a deterministic projection, not an independently editable score source. Its maintained template is [atlas_template.html](../scripts/atlas_template.html); the builder fills numerical records, counts and explained variance. PCA and clusters are refitted over the complete cohort, with legacy cluster IDs/colors assigned by maximum membership overlap. Priority flags are preserved for inherited identities; new subjects default to ordinary labels. Follow the [update procedure](../scripts/README.md). PACTRIH-SR and public hosting are outside this release.
