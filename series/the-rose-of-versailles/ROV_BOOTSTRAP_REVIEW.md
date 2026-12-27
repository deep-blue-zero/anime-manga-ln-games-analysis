---
title: "The Rose of Versailles — producer review"
series: the-rose-of-versailles
artifact_id: ROV_BOOTSTRAP_REVIEW
artifact_type: bootstrap_review
generation: ROV-G1
version: "1.0"
status: canonical
authority_scope: "Producer scope and transfer record only"
source_boundary: "Japanese volumes 01-09 metadata verified; no narrative admission or inspection"
canonical_home: series/the-rose-of-versailles/ROV_BOOTSTRAP_REVIEW.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Bootstrap producer review

Target `series/the-rose-of-versailles/` on its continuing series branch. Producer: a single cloud agent session acting on the owner's 2026-12-11 request to bootstrap analytical scaffolding for Drive series that had none. Receiver: the CI agent and an independent auditor. Design baseline `423f968311a2c8bd1a641f413220ade6ba6b6843`. The owner's request covers bootstrap only, not any narrative run.

Inputs: the 2026-11-22 Calibre import record (group 2), the Calibre import manifest with package metadata, the Drive propagation manifest, and the live listings of the series folder and its main-series subfolder. The folder holds no separate audit manifest or audit report. No EPUB was opened and no narrative page or text was inspected. No outside description of the work was consulted. Root resolution checked the corpus index, both registries, every series directory, a repository-wide search for the Japanese and English titles, the romanized title and the creator name, the Drive folder ID, and all remote branch names; no existing root or alias for this title was found. The creator name also appears in the related project `series/dear-brother/`, which is on its own branch and is not an alias of this title. Source inspection is NOT_APPLICABLE to this assignment and PENDING for any future authorized reading.

Prior exposure: the producer has general background knowledge that the work is set at the French royal court before and during the Revolution and portrays real historical figures beside fictional ones, that a central fictional figure is generally described as a woman raised as a man who serves in a royal guard, that later side stories and episode chapters exist, and that the work has a television anime, live-action and animated films and long-running musical stage productions. Nothing was looked up for this bootstrap. The design uses that knowledge only to expect the setting, historical narration, the gender-role theme and side-story material, and to name the adaptations, general history and reception as contamination risks; every such expectation is recorded as unverified, and no story person, event, structure or outcome from that knowledge is asserted in the method, architecture or ledgers.

Delivered: entrypoint, method, architecture, source inventory, person/relationship ledger, depicted history, framing and page-form ledger, claim ledger, this review and the routing descriptor.

Distinct design choices:

- One source lane with nine volumes in two packaging groups (title form `N巻` and smaller files for volumes 01, 02 and 09; full-width parenthesized numerals and larger files for 03–08). Edition-continuity checks run before volume 03 and volume 09 are admitted, and a discontinuity is an EDITION finding, not a narrative one. A mandatory first-volume architecture review precedes volume 02; semantic checkpoints follow volumes 03, 06 and 09.
- A historical-context boundary carried over from `series/the-eternal-zero/`: real history, institutions, places, events and people named on the page are page evidence of what the work depicts, never checked or corrected against the historical record. Historical accuracy is out of scope and has no field anywhere. General historical knowledge is recorded only as labelled outside-context notes linked to the question it framed. A real person named on the page is analyzed only as the work's portrayal, a popular anecdote is recorded as depiction without judging its historical standing, and no analyst earns prospective credit from knowing a real person's fate.
- Historical narration captions are their own record type: the narration's presentation of history, including any prolepsis, is NARRATOR_PRESENTATION and is kept apart from what characters know.
- A neutrality boundary: no side on the monarchy, the aristocracy, the revolution, any real person's moral standing, the work's politics or its reception. Framing records keep a character's view, the narration and any work-level stance apart and require rival readings for a stance claim.
- Gender role and presentation have their own records (dress, role, speech forms, others' address and recognition, self-report; assigned, chosen and imposed roles), described in the pages' own terms with no imposed modern identity category; gendered self-reference is sampled as speech evidence with its audience, not as an identity statement.
- Position (title, office, rank, estate, household, origin), accounts (rumours, letters, pamphlets, decrees) and vital status (imprisoned, exiled, dead, by whose report) carry their own fields.
- What ばら names is an open question; roses on the page are decoration until recurrence supports a pattern. French names and titles stay in katakana or ruby source form.
- Side stories or later episode chapters found inside the supplied volumes become `/ side` units behind a side-story gate; a separate side-story collection would enter as a `ROV-EP-` lane with a cross-lane gate, defined but not opened.
- `series/dear-brother/` is named as a related project by the same creator; no evidence crosses, and any comparison belongs in a separate study.

Receiver checks: full files and bytes, current governance drift, source and edition boundary, authority and initiation fields, links and exact author preflight. The auditor should test for adaptation, historical or reception contamination in the design; for any assertion of historical accuracy or inaccuracy; for a political lean in either direction; for imposed identity categories or premature commitment to the gender-role expectation; for loss of substantial argument in ledgers; for evidence crossing from the related project; and for any story person or plot asserted. None are asserted beyond the title's words, the creator and publisher metadata and the expectations disclosed above.

Pending: independent semantic review of this foundation, immutable source, edition, packaging-group and layout verification, any owner-authorized run, actual model or testing evidence, and the repository audit and integration.
