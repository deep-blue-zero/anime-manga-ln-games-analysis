---
title: "JK Haru Is a Sex Worker in Another World — world, work and content handling"
series: jk-haru-is-a-sex-worker-in-another-world
artifact_id: JKH_WORLD_WORK_AND_CONTENT_HANDLING_LEDGER
artifact_type: longitudinal_ledger
generation: JKH-G1
version: "1.0"
status: canonical
authority_scope: "World rule, origin-world account, institution, work and money, harm, content-flag and owner-notification schemas; zero records"
source_boundary: "Japanese complete-edition novel volumes (unmarked, summer, autumn) metadata verified; no narrative admission or inspection"
canonical_home: series/jk-haru-is-a-sex-worker-in-another-world/JKH_WORLD_WORK_AND_CONTENT_HANDLING_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# World, work and content handling

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Movement between worlds / origin-world accounts | 0 / 0 | Presence unverified; the title names another world only |
| World-rule and institution records | 0 / 0 | No setting inspected |
| Work, money and debt records | 0 | The title names sex work; no terms, conditions or institutions inspected |
| Harm records | 0 | No content observed |
| Content flags / AGE_CONCERN flags | 0 / 0 | No content observed; gate binding from first inspection |
| Owner notifications / owner decisions | 0 / 0 | None needed yet |
| Adaptation, other-edition or synopsis comparison | OUT_OF_SCOPE | No comparison claim |

This ledger preserves how the other world and any movement into it are established, how work, money, debt and institutional control are organized and how people move within them, and where sensitive material lies, routing to it by locator without repeating it. Full reading or study prose owns explanation; a row cannot make a rule true or a pattern real by naming it. Every row carries a strand value (MAIN, SUM or AUT) and follows the method's [content gate](JKH_ANALYTICAL_METHOD.md#content-gate). Work and institution records describe conditions, terms and consequences and never describe sexual conduct.

## Record schemas

| Record / key | Required fields |
|---|---|
| Movement `JKH-MV-nnnn` | Strand; person key; how presented (depicted, narrated, recalled, reported, implied); when the reader learns of it; stated cause or mechanism as the text gives it, or UNRESOLVED; who else knows; evidence label and confidence; locators; linked knowledge and claim IDs |
| Origin-world account `JKH-OW-nnnn` | Strand; person key; what is recalled or carried over (knowledge, habit, language, norm, status as stated); channel (narration, thought, speech, document); the rememberer's stated confidence; whether the text corroborates it; placement status (PROPOSED/ACCEPTED/OPEN); locators; linked claims |
| World rule `JKH-WR-nnnn` | Strand; proposition; layer (TEXT_ESTABLISHED, INSTITUTIONAL_CLAIM, CHARACTER_ACCOUNT, RUMOUR); who states or shows it; demonstration if any; first locator and disclosure point; counter-instances; linked institution and claim IDs |
| Institution `JKH-IN-nnnn` | Strand; name in source form with ruby; kind (household, workplace, guild, authority, religious body, market, other as stated); stated purpose and rules by layer; who controls it; relation to other institutions; first locator; linked work and claim IDs |
| Work and money `JKH-WK-nnnn` | Strand; person key; occupation or position as stated; employer or controller; terms as stated (pay, share, debt, contract, duration, obligations, penalties); exit options shown; entry, change, transfer or departure event; who acts and under what claimed authority; alternatives available at the time; evidence label and confidence; locators; linked boundary-and-power and claim IDs; no description of sexual conduct |
| Harm `JKH-HM-nnnn` | Strand; kind (violence, sexual violence, coercion, exploitation, confinement, self-harm, illness or injury, death, other); participants by key; age_concern_involved; depiction level; minimum non-explicit description or FRAMING_LEVEL_ONLY; behavior, framing, motive, consequence and judgment kept separate; content-flag ID; linked claims |
| Content flag `JKH-CF-nnnn` | Strand; witness/spine/paragraph or image range; category (SEXUAL_EXPLICIT, SEXUAL_NON_EXPLICIT, ROMANTIC, NUDITY, SEXUAL_VIOLENCE_OR_COERCION, OTHER_VIOLENCE, SELF_HARM, ABUSE_OR_EXPLOITATION, AGE_CONCERN, OTHER); participants by project key; allowed description level (FRAMING_LEVEL_ONLY, CODED_VARIABLES_ONLY, MINIMUM_SUMMARY, ORDINARY); age-concern basis if any (stated age, school status, unstated or ambiguous age, title-named subject); framing note (narrative mode, focalizer, how the text frames the material, how narration and other characters respond, consequence); owner-notification ID if AGE_CONCERN; related boundary-and-power events and claims; reading anchor |
| Owner notification `JKH-ON-nnnn` | Date; content-flag IDs; unit and strand; what was flagged, stated only at framing level; question put to the owner; status (SENT, AWAITING_DIRECTION, DIRECTION_RECORDED); owner decision reference and date once given; analysis held until direction (YES) |
| Pattern `JKH-WP-nnnn` | Proposed relation across movement, world, institution, work or harm records; checked scope; occurrence IDs; counter-instances; variation; competing account; supported effect or OPEN; related claims |

FRAMING_LEVEL_ONLY is mandatory for any sexual or romantic material involving an age-concern subject: the record carries the locator range, category, participants by key, the basis of the age concern and the framing note, and nothing that reproduces, quotes, paraphrases in detail, summarizes as events or elaborates the material. An AGE_CONCERN flag always has an owner-notification record. Owner direction can narrow or close further work; it cannot authorize reproduction or elaboration. Explicit wording is EXPLICIT_NOT_TRANSCRIBED, and no excerpt, transcription or illustration crop of sexual or sexualized material enters Git.

## Channel and update rules

Every claim separates what the text establishes, what an institution or character asserts and what the analyst infers. A work record's terms are the text's terms, not the analyst's assumptions about the occupation; compulsion and choice are coded at the time of action from evidence. An origin-world account is the rememberer's until the text corroborates it. Patterns start only after recurrence; a familiar genre convention may be routine design rather than meaning specific to this work. Graphic degree, where any is present, is a rendering fact, not a measure of feeling or moral meaning.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or extraction route invalidates unverified rule, term and wording claims until mapped. At each checkpoint, test whether the title, an outside synopsis, genre expectation or another edition has shaped any record, whether any description exceeds its allowed level, whether every AGE_CONCERN flag has an owner notification, and downgrade what the text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| JKH-WA-001 | No prose, illustration or apparatus inspected | NOT_INSPECTED | Actual mapped TEXT and STILL_IMAGE inspection |
| JKH-WA-002 | Presence and extent of sexual, romantic and other sensitive material unverified | NOT_ASSESSED | First inspection raises content flags or records none, with passages checked |
| JKH-WA-003 | Every character's age UNVERIFIED; the title-named character starts as an age-concern subject | GATE_BINDING | Ages only as the text states them; only the owner lifts an age concern |
| JKH-WA-004 | Movement between worlds and origin-world material expected from the title only | NOT_ASSESSED | Movement and origin-world records from the text; placement before present-time merge |
| JKH-WA-005 | Season strands' world, institutions and people unplaced | NOT_ASSESSED | Season-strand placement gate before any merged record |
| JKH-WA-006 | Adaptations, other editions and synopses not supplied | SOURCE_SCOPE_LIMIT | No comparison claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| JKH-WH-001 | 2027-01-02 | Initialized movement, origin-world, world-rule, institution, work-and-money, harm, content-flag, owner-notification and pattern schemas | No world, work or content finding |
