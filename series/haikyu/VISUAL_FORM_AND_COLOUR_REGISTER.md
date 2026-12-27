---
title: "Haikyu!! — Visual Form and Colour Register"
artifact_id: HQ_VISUAL_REGISTER
artifact_type: visual_form_colour_register
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: HQ-INITIAL
authority_scope: "INITIAL-generation register rules and current view, plus the rows accepted through the frontier recorded in CURRENT_STATE_AND_CORPUS_MAP.md"
source_boundary: "Japanese colour-edition main V01–V45 in accepted order; the admitted frontier is stated in CURRENT_STATE_AND_CORPUS_MAP.md. 10th Chronicle and Final Guidebook are a separately admitted lane"
created: 2026-11-07
last_updated: 2026-12-26
---

# Visual form and colour register

## Responsibility

The supplied colour edition needs a distinct visual record. This register retains evidence routes for graphic timing, collective/individual framing, rendering changes and colour effects. It does not claim equivalence with an original monochrome edition. Pages are inspected volume by volume, and the current view names the volumes covered.

## Schemas

| Record / key | Required fields |
|---|---|
| Page/spread form `HQ-VF-nnnn` | Exact witness/page occurrences; verified facing relation; panel reading order; framing/gaze; gutters/borders/bleeds; scale; silence/reaction placement; described feature; proposed effect; alternative explanation; full analysis |
| Rendering/lettering `HQ-VR-nnnn` | Exact region/panel; ordinary/exaggerated/abstract register as source-established; graphic convention; local baseline; anomaly; speech/sound-effect type; nonliteral versus diegetic inference; counterexample |
| Colour observation `HQ-VC-nnnn` | Colour-witness identity; exact region; visible contrast/palette/emphasis or other bounded feature; interpretation; rival; reproduction/readability limits; colouring provenance UNKNOWN unless evidenced; prohibited monochrome inference |
| Visual recurrence `HQ-VX-nnnn` | Earlier/later exact pages; repeated and changed features; selection basis; causal/formal relation proposed; counterinstances; confidence; full comparative home |
| Modality debt `HQ-VD-nnnn` | Needed page/region/spread; missing/unreadable/mapping issue; affected claims; required route; owner; completion evidence |

A page-turn claim requires verified edition layout. A crop retains coordinates and full-page context. A sound effect is a drawn convention, not measured sound; a change of rendering does not automatically change fictional physiology. Still-image evidence cannot certify exact intervening motion.

## Update and comparison rules

After each accepted reading, append consequential observations with actual inspection routes. Report scoped no-material-addition where appropriate, without treating uninspected pages as reviewed. Require feature/effect/alternative analysis in full prose; an attractive screenshot or motif tag does not settle interpretation.

A colour-to-monochrome comparison remains deferred until both exact witnesses and aligned pages are authorized/inspected. Do not normalize away colour or silently attribute it to the original creator. A new witness or image mapping triggers affected visual-claim retrieval review.

At checkpoints, test whether formal claims overfit memorable dramatic pages. Include quiet transitions, group/individual framing changes and counterinstances when available. Preserve the full close reading and prior interpretations through claim revisions.

## Current view

Frontier: end of V01. Detailed rows: [V01–V05 partition](ledgers/HQ_VISUAL_COLOUR_V01_V05.md).

| Feature to test in later volumes | V01 pages | Caution |
|---|---|---|
| The abandoned toss redrawn, and interrupted (HQ-VX-0001) | i0131, i0142, i0161, i0166–i0167 | Does it return after Hinata's answer? |
| Kageyama's pupil reflecting ball or person (HQ-VX-0002) | i0142, i0161, i0167 | He misjudges Hinata soon after |
| Wall and the view beyond it (HQ-VX-0003) | i0005, i0034, i0058, i0103, i0154, i0180 | Who uses the word matters |
| Black gutters or grounds (HQ-VX-0004) | i0009, i0058, i0103, i0107, i0142, i0160 | Usually memory, not always |
| Crows and feathers (HQ-VX-0005) | i0081–i0083, i0085, i0181 | No claim yet |
| Clause broken at a page turn (HQ-VF-0001, 0003 to 0006) | i0005, i0041, i0123, i0177 | Strong turns are also a serial habit |
| Lettering without balloon or tail (HQ-VR-0001) | i0038–i0039, i0122–i0124 | Never assign a voice without argument |

Colour identifies schools and marks recalled panels. Painted pages: i0005–i0007 and i0062. The kind of ball carries no established meaning (HQ-VC-0004). HQ-VA-002 is narrowed by the edition's own statement on colouring (HQ-VC-0001); the monochrome relation stays open.

## Administrative gaps

| Administrative ID | Initial condition | State | Required evidence |
|---|---|---|---|
| HQ-VA-001 | V01 inspected in full; later volumes not inspected | CLOSED for V01 (`HQ-TX-0001`); OPEN beyond | Actual readable STILL_IMAGE evidence and deterministic mapping |
| HQ-VA-002 | Colour provenance and monochrome equivalence unknown | OPEN; linked HQ-SG-002 | Specific authorized comparative/provenance verification |
| HQ-VA-003 | Facing pages and page turns established for V01; recurrences known only within V01 | IN_PROGRESS | Exact facing-page evidence and repeated/counterexample inspection |

| History ID | Date | Operation | Result |
|---|---|---|---|
| HQ-VH-001 | 2026-11-07 | Initialized form/colour/recurrence/debt schemas | No visual findings; original-edition equivalence unclaimed |
| HQ-VH-002 | 2026-12-26 | Opened for run HQ-RUN-20261226-COL-V01-V45 | Accepted rows go to five-volume partitions `ledgers/HQ_VISUAL_COLOUR_Vaa_Vbb.md`; this file keeps schemas, rules and the compact current view |
| HQ-VH-003 | 2026-12-26 | Volume 01 integrated under `HQ-TX-0001` | Form, lettering, colour and recurrence rows in the V01–V05 partition; current view opened |
