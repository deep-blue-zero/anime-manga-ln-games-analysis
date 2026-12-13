---
title: "Otaku Doryo to Giso Kekkon — arrangement and disclosure"
series: otaku-doryo-to-giso-kekkon
artifact_id: ODGK_ARRANGEMENT_AND_DISCLOSURE_LEDGER
artifact_type: longitudinal_ledger
generation: ODGK-G1
version: "1.1"
status: canonical
authority_scope: "Marriage-layer, terms, per-person knowledge of pretense and hobby identities, hobby-disclosure, staged-performance and household schemas; zero observations"
source_boundary: "Japanese main-series volumes 01-04 import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/otaku-doryo-to-giso-kekkon/ODGK_ARRANGEMENT_AND_DISCLOSURE_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Arrangement and disclosure

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Arranged or pretended marriage established | NOT_ASSESSED | The premise is a title cue only |
| Marriage-layer events | 0 | No layer of any arrangement observed |
| Terms records | 0 | No agreement, motive or rule observed |
| Knowledge entries (pretense / hobby identity) / hobby disclosures | 0 / 0 / 0 | No knower, audience or disclosure observed |
| Staged-performance records | 0 | No performance observed |
| Household records | 0 | No living arrangement observed |
| Outside legal context | NOT_IMPORTED | Pages alone establish rules, risks and consequences |

This ledger holds the arrangement as the pages build it, kept in separate layers, together with the map of who knows what about it and about each person's hobby identity. It does not hold felt affection: each person's directed attitude toward the other belongs in the [person/relationship ledger](ODGK_PERSON_RELATIONSHIP_LEDGER.md) as directed edges. Full reading or study prose owns the explanation; a row cannot make an arrangement, a term or a disclosure true by naming it.

## Record schemas

| Record / key | Required fields |
|---|---|
| Marriage layer `ODGK-MS-nnnn` | Unit/chapter/horizon; layer (LEGAL_OR_ADMINISTRATIVE, SOCIAL_PRESENTATION, PRIVATE_TERMS, HOUSEHOLD); proposition exactly as the pages establish it; source layer (shown, stated by whom, document or screen on the page); prior event; change cause; locators; counterevidence or ambiguity; related claims; full reading anchor |
| Terms `ODGK-T-nnnn` | Parties; who proposed and how; each party's stated motive as SELF_REPORT with speaker; stated rules, limits, duration and exit terms; what the agreement leaves unstated; amendment of a prior term (with its ID); breach or departure as shown; each party's understanding where it differs; locators; related claims |
| Knowledge `ODGK-K-nnnn` | Individual knower; domain (PRETENSE or HOBBY_IDENTITY); precise proposition (the arrangement, a specific term, or whose hobby identity and which aspect); KNOWS/BELIEVES/SUSPECTS/UNAWARE/UNKNOWN; how acquired (told, overheard, inferred, discovered, never shown); event time and reader disclosure unit; source layer and confidence; diagnostic evidence for UNAWARE; prior entry for this knower and proposition; related disclosure ID if any; consequence; locators and claims |
| Hobby disclosure `ODGK-HD-nnnn` | Person whose hobby identity is at stake; audience (workplace, family, friends, partner, public); DISCLOSED/CONCEALED/UNKNOWN; manner (chosen, accidental, forced or unresolved); what exactly was revealed or withheld; consequence; related knowledge IDs if any; prior entry; locators |
| Staged performance `ODGK-SP-nnnn` | Audience; performers; occasion; what is performed (story told, address terms, touch, gifts, shared space, ring or other token as drawn); whether planned or improvised, as the pages show; audience response; observable departure from the performance's evident purpose, if any; strongest performance reading and strongest felt-relation reading; locators; related edges and claims |
| Household `ODGK-H-nnnn` | Living arrangement as drawn or stated (residence, rooms, shared and private space, chores, money, schedules, hobby space and collections); source layer; who established it; change from the prior record; locators; no floor plan or routine assumed beyond what is drawn |

UNAWARE and CONCEALED need diagnostic evidence; silence or absence is not proof. Disclosure does not prove uptake, and concealment does not prove ignorance. Record each person's knowledge separately, even when no disclosure occurred. A near-discovery is not a disclosure. Record its consequence in the reading and update only the knowledge states that changed, including a new suspicion. A staged performance is evidence of what was performed and how its audience responded; it is not evidence of felt relation in either direction until a reading argues the slippage and states the rival.

## Channel and update rules

Keep the four layers apart. A registration document on the page establishes the LEGAL_OR_ADMINISTRATIVE layer only as far as the page shows it; what the couple tell a parent establishes SOCIAL_PRESENTATION for that parent only; what they agree alone establishes PRIVATE_TERMS. No layer is inferred from another, and none is inferred from genre convention. Outside legal or social knowledge is never imported as a finding; if a reading uses it to explain a located statement, it is labeled as outside context with its limit.

The two concealments (the marriage's nature, and an otaku identity) are tracked per person and per audience. A disclosure to one audience does not update another. Entering knowledge at the start of each volume is frozen before reading, and a later disclosure that a person knew all along is REVEALED_NOT_NEW.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original record. At each checkpoint, test whether the title's premise, the genre expectation that a pretended marriage turns real, or memory of the prose original has shaped any layer, term or disclosure record, and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| ODGK-AA-001 | The pretended-marriage premise comes from the title only | NOT_ASSESSED | First accepted reading confirms, revises or retires the marriage-specific records with located evidence; retain the hobby knowledge and disclosure route independently |
| ODGK-AA-002 | Legal or administrative status of any marriage unobserved | NOT_ASSESSED | Recorded only from what the pages show; outside law not imported |
| ODGK-AA-003 | No audience, knower or hobby disclosure observed | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |

| History ID | Date | Operation | Result |
|---|---|---|---|
| ODGK-AH-001 | 2026-12-11 | Initialized marriage-layer, terms, knowledge-of-pretense, hobby-disclosure, staged-performance and household schemas | No arrangement, term or disclosure finding |
| ODGK-AH-002 | 2026-12-12 | Separated individual knowledge of hobby identities from disclosure events and limited premise retirement to marriage-specific records | Schema only; no observations |
