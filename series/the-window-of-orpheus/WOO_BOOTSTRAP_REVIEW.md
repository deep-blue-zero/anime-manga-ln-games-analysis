---
title: "The Window of Orpheus — producer review"
series: the-window-of-orpheus
artifact_id: WOO_BOOTSTRAP_REVIEW
artifact_type: bootstrap_review
generation: WOO-G1
version: "1.0"
status: canonical
authority_scope: "Producer scope and transfer record only"
source_boundary: "Japanese volumes 01-18 metadata verified; no narrative admission or inspection"
canonical_home: series/the-window-of-orpheus/WOO_BOOTSTRAP_REVIEW.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Bootstrap producer review

Target `series/the-window-of-orpheus/` on its continuing series branch. Producer: a single cloud agent session acting on the owner's 2026-12-11 request to bootstrap analytical scaffolding for Drive series that had none. Receiver: the CI agent and an independent auditor. Design baseline `423f968311a2c8bd1a641f413220ade6ba6b6843`. The owner's request covers bootstrap only, not any narrative run.

Inputs: the 2026-11-22 Calibre import record, the Calibre import manifest with package metadata, the Drive propagation manifest, and the live listings of the series folder and its main-series subfolder. The folder holds no separate audit manifest or audit report. No EPUB was opened and no narrative page or text was inspected. No outside description of the work was consulted. Root resolution checked the corpus index, both registries, every series directory, a repository-wide search for the Japanese and English titles and the creator's name, and all remote branch names; no existing root or alias for this title was found. The only repository text matching "Orpheus" is an unrelated song title in another project. Source inspection is NOT_APPLICABLE to this assignment and PENDING for any future authorized reading.

Prior exposure: the producer has general background knowledge that this is a well-known long shōjo manga by 池田理代子 from the 1970s, described as set in early twentieth-century Europe, with music students and the Russian Revolution among its subjects, and has some outline knowledge of its principal figures and turns. Nothing was looked up for this bootstrap. The design uses that knowledge only to expect a European setting with music and political upheaval and to name outline knowledge of the story, general history, music history, the Orpheus myth and the creator's other works as contamination risks; every expectation is recorded as unverified, and no story person, event, identity, structure or outcome is asserted in these files. The presented-identity fields are justified by the genre's general reliance on concealed identity and parentage; the auditor should test whether any field anticipates a specific plot point beyond what that justification covers.

Delivered: entrypoint, method, architecture, source inventory, person/relationship ledger, depicted history, music and page-form ledger, claim ledger, this review and the routing descriptor.

Distinct design choices:

- One source lane with eighteen volumes, treated as a long series: each volume closes as one transaction; a mandatory first-volume architecture review before volume 02; semantic checkpoints after volumes 03, 06, 09, 12, 15 and 18; a structural checkpoint wherever the pages open a new part or a principal change of setting; a frozen synthesis-input snapshot at sequential completion; preferred execution ownership follows the long-series protocol.
- A historical-context boundary carried over from `series/the-eternal-zero/`: real places, events, institutions, movements and people named on the page are page evidence of what the work depicts, never checked or corrected against the historical record. Historical accuracy is out of scope and has no field anywhere. General historical knowledge is recorded only as labelled outside-context notes linked to the question it framed. A real person named on the page is analyzed as the work's portrayal.
- A music boundary following the treatment in `series/bocchi-the-rock/`: the manga depicts music but supplies no sound. Records separate what the page shows, what participants assert and how listeners respond; no record certifies sound, quality or technique; named composers and works are page evidence never checked against music history, recordings or scores; drawn notation is lettering.
- A neutrality boundary: the method takes no side on any revolution, monarchy, government, class order, nation or movement the pages depict, or on the work's politics or reception. Framing records keep a character's view, the narration and any work-level stance apart, require rival readings and counterexamples for a stance claim, and hold analyst evaluation in its own labelled field.
- What the window and Orpheus name are open questions; the myth is outside knowledge and never a reading key. In-world tales, beliefs and prophecies have their own records, with belief status and rival readings, and resemblance between events and a tale is never a connection by itself.
- Japanese register is treated as the work's rendering of speech the pages may present as European; depicted language is recorded separately where the pages mark it. European names in katakana and European script drawn on the page are recorded in source form.
- Presented identity, position (class, family, institution, allegiance), whereabouts and vital status (shown versus reported, with the reporter) and accounts of the past have their own fields, because a long historical melodrama can be expected to separate people, withhold identities and deliver the past through tellers.
- Shōjo decorative rendering and floating monologue are framing registers and channels, not literal event, automatic symbol or diagnosis, as in `series/dear-brother/`.
- `series/dear-brother/` and the sibling bootstrap `series/the-rose-of-versailles/` are named as related projects by the same creator. No evidence crosses between them; a cross-work comparison would belong in a `studies/` root.

Receiver checks: full files and bytes, current governance drift, source and edition boundary, authority and initiation fields, links and exact author preflight. The auditor should test for contamination from outline knowledge of the story, general history, music history, the myth or the creator's other works in the design; for any assertion of historical or musical accuracy, or any claim about how music sounds; for a political lean in either direction in the method's wording; for loss of substantial argument in ledgers; for premature commitment to the setting, language or part-structure expectations; and for any story person or plot asserted. None are asserted beyond the title's words, the creator and publisher metadata and the expectations disclosed above.

Pending: independent semantic review of this foundation, immutable source, edition and layout verification, credited roles and colophons, any owner-authorized run, actual model or testing evidence, and the repository audit and integration.
