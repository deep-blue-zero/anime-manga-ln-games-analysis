---
title: "Expelled from Paradise — producer review"
series: expelled-from-paradise
artifact_id: EFP_BOOTSTRAP_REVIEW
artifact_type: bootstrap_review
generation: EFP-G1
version: "1.0"
status: canonical
authority_scope: "Producer scope and transfer record only"
source_boundary: "Japanese prose-novel lanes M0 (mission.0) and R2 (2.0): import and Drive propagation metadata verified; no narrative admitted or inspected"
canonical_home: series/expelled-from-paradise/EFP_BOOTSTRAP_REVIEW.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Bootstrap producer review

Target `series/expelled-from-paradise/` on its continuing series branch. Producer: a cloud agent session acting on the owner's request to bootstrap analytical scaffolding for Drive series that had none, continued on 2027-01-02. Receiver: the CI agent and an independent auditor. Design baseline `0e9d36e99e1af3e634d1a26eed44505c6751aaed`. The owner's request covers bootstrap only, not any narrative run.

Inputs: the 2026-12-26 Calibre import manifest and the 2026-12-26 Drive propagation manifest, and the live listings of the series folder and its main-series subfolder. The folder holds no dated import record, audit manifest or audit report. No EPUB was opened and no narrative text was inspected. At bootstrap no outside description of the work was consulted; the few general-knowledge statements (the authors' names, the existence of a 2014 animated film of the same title, the franchise's premise and the two novels' placement around the film) were labelled as such and admitted as nothing. During pull request review two public bibliographic pages were checked, the film's official news page and Hayakawa's catalog entry for R2 (EFP-SRC-E02). They now supply the published works' credits, M0's imprint, R2's two editions and the publication relation to the film, kept apart from the import metadata; their synopses were not imported, and the premise remains general knowledge only. Root resolution checked the corpus index, both registries, every series directory, a repository-wide search for the English and Japanese titles and all remote branch names; no existing root or alias for this work was found. Source inspection is NOT_APPLICABLE to this assignment and PENDING for any future authorized reading.

Delivered: entrypoint, method, architecture, source inventory, person/relationship ledger, world, continuity and narration ledger, claim ledger, this review and the routing descriptor.

Distinct design choices:

- The media stays NOVEL, matching the Drive category "Novels", as the umbrella value for a mixed pair. The supplied records name no publisher or label; the public bibliography establishes M0's imprint for the published work as ガガガ文庫 (小学館), a light-novel imprint, and records R2 as a 2015 Nitroplus book revised and expanded for ハヤカワ文庫JA in 2016 (EFP-SRC-E02). The held copies' labels are confirmed from inspected apparatus, and a disagreeing colophon reopens the value. The method adapts the generic novel method, and inspection needs Japanese TEXT with ruby and script choice preserved, with STILL_IMAGE for covers, any illustrations and any image-rendered text.
- The two packages are separately authored novels, not volumes of one work, so each is its own lane (M0 for 楽園追放 mission.0, R2 for 楽園追放2.0 楽園残響―Godspeed You―) with its own witness alias. A cross-lane continuity gate governs every correspondence between them; neither fills, corrects or resolves the other, and a shared name is a proposed correspondence until supported in both lanes.
- The default lane order, M0 then R2, rests on the public bibliography rather than on the titles' numbering alone: M0 is the film's official prequel and R2 its official sequel novel, so the publication relation is M0 → the unsupplied 2014 film → R2, and the two novels are not consecutive complete witnesses. The import lists them the other way. Each held edition, story chronology and cross-lane identity stay unverified, and no continuity is identified with any later film. Lane order is a source control, and any change, or a division of a novel into smaller units, is an owner decision.
- Names, readings and official spellings follow handoff §15.2 with prospective-horizon limits: a spelling found only in film material is attributed to the film, one lane's form does not fill the other's before the cross-lane gate supports the identity, and a check unsafe at a prospective horizon is deferred with its earliest permitted review point.
- Tie-in novels may presuppose a film that is not supplied, so a presupposition record names every off-text reference and its disposition; none is filled from the film or memory. A presupposition audit precedes longitudinal reconciliation.
- The general-knowledge premise (life as data in a virtual society, a ruined Earth, embodiment and artificial minds) is an expectation only. World-rule and embodiment homes are initialized to serve it and are confirmed, revised or retired at the first-unit review. World rules keep five source layers apart and stay within their lane; copies, transfers and instances of a person are never silently merged or split, and personhood questions are left as the text poses them.
- Narration and focalization are mandatory and described per lane, because two authors may use different modes; a narrator's or machine's account is never adopted as world fact or as another person's mind.
- The titles mix scripts (kanji with "mission.0", "2.0" and "Godspeed You"), so Latin-script, katakana and ruby glossing are preserved as orthographic facts; the Genesis allusion in 楽園追放 is recorded as title paratext, not a theme.
- Characters' ages are recorded as UNVERIFIED, with any distinction between a mind's age and a body's age or origin recorded only as the text states it. Because the cast may include minors or characters of unstated age, the method carries an age and sensitive-content framing gate: such material is recorded only at the level of what the text frames and how, in neutral categories, never reproduced or elaborated, flagged for the owner, and excluded from every description, scenario, model and example. No character, age or scenario is described in this foundation.
- The animated film, other adaptations, translations, outside summaries and genre expectation are named as the main contamination risks, with an exposure disclosure and checkpoint test.

Receiver checks: full files and bytes, current governance drift, source and order boundary, authority and initiation fields, links and exact author preflight. The auditor should test for film, summary or genre contamination in the design, premature commitment to the general-knowledge premise or to the titles' suggested meanings, evidence moved or assumed between the two lanes, overreach from a narrator's account to world rules or psychology, any age or body asserted, loss of substantial argument in ledgers, and any story people or plot asserted. None are asserted beyond the titles' words, the byte, language and kana-count metadata, and the public bibliography's credits, imprints, dates and publication relation.

Pending: independent semantic review of this foundation, binding of each held edition (including which of R2's 2015 and 2016 texts the package carries) and confirmation of its authorship, publisher, label and apparatus, story chronology, immutable source, layout and image verification, any owner-authorized run, actual model or testing evidence, and the repository audit and integration.
