---
title: "Artemis Under the Same Roof — visual form, title and motif"
series: artemis-under-the-same-roof
artifact_id: ARTM_VISUAL_FORM_AND_MOTIF_LEDGER
artifact_type: visual_form_ledger
generation: ARTM-G1
version: "1.0"
status: canonical
authority_scope: "Page-form, spatial-staging, lettering, title-allusion and motif schemas; zero observations"
source_boundary: "Japanese main-series volume 01 import-audit and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/artemis-under-the-same-roof/ARTM_VISUAL_FORM_AND_MOTIF_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Visual form, title and motif

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Page/panel structure verified | NONE | Fixed-layout comic suggested by image count only |
| Colour pages located | NONE | Colour inserts unverified |
| Inspected form instances | 0 | No formal findings |
| Title or allusion invocations | 0 | "Artemis" and "under the same roof" are title cues, not observations |
| Motif patterns | 0 | Recurrence unassessed |
| Adaptation or alternate-edition comparison | OUT_OF_SCOPE | No comparison witness |

This ledger preserves edition-specific page evidence, any spatial staging of shared rooms, lettering, and every located invocation of the title's figure or phrase. Full reading or study prose owns the explanation of effect; a row cannot make a pattern or an allusion true by naming it.

## Record schemas

| Record / key | Required fields |
|---|---|
| Page form `ARTM-F-nnnn` | Witness/image/panels or spread; chapter and horizon; literal description; formal feature (panel scale, spacing, framing, gaze, grouping or isolation, background, gutter, repeated composition, withheld reaction, colour page, rendering register); proposed effect and evidence label; confidence; rival account; related person/edge/claim IDs; full reading anchor |
| Spatial staging `ARTM-SP-nnnn` | Exact locator; the space as drawn (room, door, wall, threshold, furniture, shared or private area); who occupies or crosses it; what the pages establish about access or ownership; proposed relational effect; rival account; no assumed floor plan beyond what is drawn |
| Lettering `ARTM-L-nnnn` | Exact region; source-language form and quote status; class (speech, thought, caption, handwritten aside, diegetic writing, sound or state effect, ruby); attribution as supported; minimal excerpt and gloss; channel limits |
| Title/allusion `ARTM-AL-nnnn` | Exact locator; the invoking text or image (name, mythological figure, moon, bow, hunt or other element as actually shown); speaker or source layer; whether it names a person, nickname, object, motif or something unresolved; proposed function; strongest non-allusive reading; outside knowledge used and its limit |
| Pattern `ARTM-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR is retrieval, not exact verification. Sound effects can describe manner or state rather than audible events. Exaggerated, chibi or symbolic rendering is described first; any psychological meaning remains inference. A cover or title page belongs to apparatus unless the pages integrate it into the narrative.

## Channel and update rules

An allusion record needs an in-text invocation. Knowledge of the mythological Artemis may explain a located invocation, but it cannot create one, and a resemblance noticed only by the analyst is HYPOTHESIS with a non-allusive rival. Spatial staging records what is drawn; a household layout assembled across scenes needs each contributing locator. Patterns start only after recurrence; a familiar composition may be routine design rather than meaning.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether genre convention or mythology has shaped any form or allusion claim and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| ARTM-FA-001 | No pages, panels, lettering or spaces inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| ARTM-FA-002 | Title cues not located in the pages | NOT_ASSESSED | First reading records each invocation or states that none was found in the pages inspected |
| ARTM-FA-003 | Colour and layout of the supplied edition unverified | NOT_ASSESSED | First inspection locates colour pages and spreads |

| History ID | Date | Operation | Result |
|---|---|---|---|
| ARTM-FH-001 | 2026-12-11 | Initialized page-form, spatial-staging, lettering, title/allusion and pattern schemas | No form, space or allusion finding |
