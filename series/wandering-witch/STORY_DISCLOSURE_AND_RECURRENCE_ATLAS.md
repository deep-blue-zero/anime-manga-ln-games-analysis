---
title: "Wandering Witch — Story, Disclosure and Recurrence Atlas"
artifact_id: WW_STORY_ATLAS
artifact_type: story_disclosure_recurrence_atlas
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: WW-INITIAL
authority_scope: "INITIAL bootstrap rules and attributed source metadata only; no literary findings"
source_boundary: "Metadata reconnaissance: Japanese main volumes 01–25 plus separate 2014 Upper and Lower editions; no narrative admitted"
created: 2026-11-07
last_updated: 2026-12-11
---

# Story, disclosure and recurrence atlas

## Responsibility

This atlas relates source-established local units without replacing their full analyses. It preserves each unit's particular causal and interpretive problem, its disclosure frontier, local rules and possible connections. There are **no narrative units or recurrence findings** at INITIAL. The source's actual segmentation must be learned under an authorized run.

## Schemas

| Register / key | Required fields |
|---|---|
| Local unit `WW-U-nnnn` | Witness/version; verified chapter/section and boundaries; segmentation rationale; movements; full-reading route; source-established subjects/setting; central local question; causal conditions/options/consequences; closure/open endpoint; rival account; evidence; limits |
| Sequence constraint `WW-T-nnnn` | Two or more local/event positions; disclosure order; story/travel-time relation with uncertainty; publication/edition relation kept separate; supporting/contrary evidence; feasible alternatives; admitted frontier; mode |
| Knowledge position `WW-K-nnnn` | Narrator/focalizer/subject/reader; proposition; known/believed/rumored/withheld/unknown state; acquisition/disclosure; audience; source evidence; reliability of this act; later revision and retrospective limits |
| Recurrence edge `WW-X-nnnn` | Source units; relation type; exact identity or analogy evidence; meaningful variation; counterinstances; competing grouping; confidence; full comparative argument; allowed generalization scope |
| Local rule/condition `WW-LW-nnnn` | Unit/setting; asserted rule and speaker; observed operation/enforcement; exceptions; who benefits/is constrained; resources/choices; evaluation positions; evidence; whether any cross-unit generalization is supported |
| Open endpoint `WW-OE-nnnn` | Unit; unresolved event/motive/outcome; explicitly absent evidence versus genuine alternatives; character/reader knowledge; future test allowed only within run; linked claim/dispute; closure history |

Recurrence relation types are `SAME_REFERENT_CONFIRMED / POSSIBLE_SAME_REFERENT / SAME_EVENT_RETOLD / FORMAL_RHYME / THEMATIC_ANALOGY / SITUATION_VARIATION / LEXICAL_SIMILARITY / UNRESOLVED`. A candidate link cannot be silently promoted because a synthesis prefers continuity. Same title/name or similar social function is insufficient alone.

Epistemic modes are `PROSPECTIVE_AT_BOUNDARY / RETROSPECTIVE_WITHIN_ADMITTED_BOUNDARY / EDITION_COMPARATIVE / UNRESOLVED`. Keep the earlier reader's uncertainty even after a later source resolves identity. A main/original comparison stores paired witness identities and cannot overwrite main-lane state.

## Full-argument discipline

Every local-unit record links to the developed full reading. Preserve supporting subjects, mundane activity, language, causal alternatives and ethical positions independent of their usefulness to a recurring subject's development. An atlas blurb is navigation only.

A recurrence proposal must explain selection and exclusion: which units were eligible, which differ, and whether the apparent pattern depends on cherry-picking. A local rule is not world law until evidence supports that scope. A shared structure may host contrary values or different causal mechanisms.

Chronological constraints retain unknowns; do not manufacture dates or one total travel order from disclosure sequence. An unresolved local endpoint remains an analytical result if the source withholds it. Do not search unauthorized later prose or an adaptation to complete the row.

## Update and review

*Amendment of 2026-12-11.* Under [architecture section 5.2](WW_SYNTHESIS_ARCHITECTURE.md#52-standing-reading-configuration-and-physical-layout), the full rows of `WW-U`, `WW-K`, `WW-LW` and `WW-OE` are written in the volume register annex and frozen with the reading. This atlas keeps one index line for each unit, rule and endpoint, the full `WW-T` and `WW-X` rows, and a route to each annex. Where the paragraphs below say to append local records here, that now means: write the full row in the annex and its index line here. An index line carries routes only; wider scope for a rule, or a later identity disclosure, is never written into one as free text.

Create unit keys only after actual segmentation and inspection. At unit/volume closeout, append local records, sequence and knowledge changes, local rules and candidate recurrence edges. Record a scoped no-change finding where a dimension was inspected but yielded no supported change. Add link versions; retain earlier edges and reasons when revised.

At checkpoint, retrieve the full local arguments behind central cross-unit claims. Test identity, chronology and scope separately. Review low-stakes/ordinary material and counterinstances, not only memorable conclusions. A material revision triggers the claim/dependency register and affected persona/specialist outputs.

| Administrative gap | Initial state | Operational consequence | Required next evidence |
|---|---|---|---|
| WW-AA-001 | NO_NARRATIVE_ADMITTED | No local units, places, story events or rules may be populated | Authorized primary inspection and actual boundary mapping |
| WW-AA-002 | Chapter structure and relation of chapter to local story unknown | No presumption of one chapter = one independent tale | Verified source table/spine plus source-grounded segmentation |
| WW-AA-003 | Recurrence and chronology unestablished | No traveler timeline, universal rule or thematic grouping asserted | Specific source routes, alternatives and counterexamples after admission |
| WW-AA-004 | Original/main correspondence unverified | Edition relations cannot resolve main-lane ambiguity | Separate authorized alignment operation; linked WW-SG-003 |

| History ID | Date | Operation | Result |
|---|---|---|---|
| WW-AH-001 | 2026-11-07 | Initialized atlas schemas and segmentation/recurrence gaps | Full local arguments required; zero narrative or recurrence rows |
| WW-AH-002 | 2026-12-11 | Added the routing amendment for the volume register annex | Physical home of unit-local rows changed; schemas' fields unchanged; still zero narrative or recurrence rows |
