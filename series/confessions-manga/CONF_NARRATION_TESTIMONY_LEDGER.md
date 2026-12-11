---
title: "Confessions (manga) — narration, testimony, chronology and page form"
series: confessions-manga
artifact_id: CONF_NARRATION_TESTIMONY_LEDGER
artifact_type: narration_testimony_ledger
generation: CONF-G1
version: "1.0"
status: canonical
authority_scope: "Account, page-rendering, story-time event, disclosure, diegetic-document and page-form schemas; zero observations"
source_boundary: "Japanese standalone manga adaptation 告白, one EPUB, metadata verified; no narrative admission or inspection"
canonical_home: series/confessions-manga/CONF_NARRATION_TESTIMONY_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Narration, testimony, chronology and page form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Chapter and teller structure verified | NONE | Multi-narrator structure is an unverified expectation from the source novel |
| Account records | 0 | No teller identified |
| Rendering (frame) records | 0 | No panel frame assessed |
| Story-time event / disclosure records | 0 / 0 | No chronology |
| Diegetic document records | 0 | No in-story writing inspected |
| Page-form instances / patterns | 0 / 0 | No formal findings; recurrence unassessed |
| Novel or film comparison | OUT_OF_SCOPE | No adaptation claim |

This ledger preserves who tells what, to whom, when and in what frame; what the admitted pages establish about story-time events across accounts; when the reader learns each version; and the page form that renders it. Full reading or study prose owns the explanation; a row cannot make an event true or a pattern real by naming it.

## Record schemas

| Record / key | Required fields |
|---|---|
| Account `CONF-A-nnnn` | Teller (person key or UNKNOWN); diegetic addressee or audience; medium (SPOKEN_ADDRESS/WRITTEN_DOCUMENT/INTERIOR_MONOLOGUE/REPORTED/RECORDED/UNKNOWN); situation and time of telling; locator range; events covered; teller's access to them as established; stated purpose and inferred purpose kept apart; known omissions; evidence label and confidence; full reading anchor |
| Rendering `CONF-R-nnnn` | Exact locator range; frame (UNFRAMED_SCENE/VISUALIZED_ACCOUNT/VISUALIZED_RECOLLECTION/IMAGINED_OR_HYPOTHETICAL/REPORTED_SPEECH/DOCUMENT_INSERT/AMBIGUOUS); account ID if account-bound; the page cues that set the frame (captions, borders, tone, lettering, layout); rival frame; confidence |
| Story-time event `CONF-E-nnnn` | Proposition; relative story-time position and anchors; asserting account IDs with each version's wording or paraphrase; unframed depiction, if any; status (DEPICTED_UNFRAMED/SINGLE_ACCOUNT/CORROBORATED/CONTESTED/REVISED_BY_LATER_ACCOUNT/UNRESOLVED); joining inference if accounts are combined; counterevidence; related claim IDs |
| Disclosure `CONF-D-nnnn` | Event ID; chapter and locator where the reader learns this version; disclosing account; prior version it confirms, extends, contradicts or recasts; REVEALED_NOT_NEW flag; prospective freeze it bears on |
| Diegetic document `CONF-DOC-nnnn` | Exact region; document kind (letter, note, diary, screen, post, print, other); attributed author as supported; addressee; quote status; minimal excerpt and gloss; whether it is also an account |
| Page form `CONF-F-nnnn` | Witness/image/panels or spread; literal description; structural feature (caption layout, text over image, reaction panel, silent panel, framing/scale, gaze, isolation, repeated composition, tone or colour change, layout break); proposed effect and evidence label; confidence; rival account; related person/edge/claim IDs; full reading anchor |
| Pattern `CONF-NP-nnnn` | Proposed relation across accounts, frames or forms; checked scope; occurrence IDs; counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR and remembered wording from the novel or film are not exact verification. A panel inside a visualized account shows that teller's version and is never recorded as DEPICTED_UNFRAMED. Symbolic or exaggerated rendering is described first; any psychological meaning remains inference.

## Channel and update rules

Every claim separates what unframed pages show, what an account asserts and what the analyst infers. Accounts are not merged into one chronology without naming the accounts and the joining inference. A CONTESTED event stays contested until the pages, not the analyst's preference or the novel, settle it. Patterns start only after recurrence.

Append consequential records within the accepted chapter transaction. When a later chapter recasts an earlier account, append a disclosure record and a new event status; the earlier records and the earlier chapter's freeze remain. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified frame and form claims until mapped. At each checkpoint, test whether the novel, the film or a later chapter has shaped any account, frame or event record, and downgrade what the admitted pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| CONF-NA-001 | No pages, captions, lettering or documents inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| CONF-NA-002 | Chapter and teller structure unverified | NOT_ASSESSED | First inspection confirms or revises unit definition and locator grammar |
| CONF-NA-003 | Novel and film not supplied | SOURCE_SCOPE_LIMIT | No adaptation or divergence claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| CONF-NH-001 | 2026-12-11 | Initialized account, rendering, event, disclosure, document, form and pattern schemas | No narration, testimony or form finding |
