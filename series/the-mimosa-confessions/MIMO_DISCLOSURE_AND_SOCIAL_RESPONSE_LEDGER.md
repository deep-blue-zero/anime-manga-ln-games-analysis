---
title: "The Mimosa Confessions — disclosure and social response"
series: the-mimosa-confessions
artifact_id: MIMO_DISCLOSURE_AND_SOCIAL_RESPONSE_LEDGER
artifact_type: longitudinal_ledger
generation: MIMO-G1
version: "1.0"
status: canonical
authority_scope: "Self-presentation, disclosure, information-spread, social-response, institutional-rule, family and chronology schemas; zero records"
source_boundary: "Japanese light-novel volumes 01-05 Calibre import and Drive propagation metadata verified; no narrative admission or inspection"
canonical_home: series/the-mimosa-confessions/MIMO_DISCLOSURE_AND_SOCIAL_RESPONSE_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Disclosure and social response

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Premise confirmation record | NONE | Premise is a general-knowledge expectation only |
| Self-presentation events | 0 | No text inspected |
| Disclosure and information-spread records | 0 | No findings |
| Social-response records (peers, family, school, community) | 0 | No findings |
| Institutional and family rules recorded | 0 | No findings |
| Chronology records | 0 | No dates or story times established |
| Adaptation, translation or synopsis comparison | OUT_OF_SCOPE | No outside account of events |

This ledger exists because the expected premise makes changes of self-presentation, disclosures, rumour and the responses of peers, families and school recur as events that are neither one person's state nor one directed edge. It preserves who presented how, who told whom what and by whose choice, how information spread, how named people and groups responded, and which rules the text establishes. Full reading or study prose owns the explanation; a row cannot make a pattern true by naming it. Every record carries a component value (MAIN or APPARATUS) and links the person ledger's subject keys. If the first inspection shows the premise works otherwise, unused record types stay empty and the premise-confirmation record says so. Every record is written under the [age, consent and sensitive-framing gate](MIMO_ANALYTICAL_METHOD.md#age-consent-and-sensitive-framing-gate).

## Record schemas

| Record / key | Required fields |
|---|---|
| Premise confirmation `MIMO-PC-nnnn` | Reading and horizon; each element of the general-knowledge premise and each title cue; CONFIRMED/REVISED/RETIRED/OPEN; located evidence; what the text shows instead where revised; record types activated or left empty |
| Self-presentation event `MIMO-SP-nnnn` | Subject key; unit/chapter/horizon; story time; what changes as the text describes it (clothing, uniform, hair, manner, name, self-reference, other); who is shown initiating it; the subject's own stated account if any (SELF_REPORT, locator); narrator's description and framing kept apart; witnesses present; linked address and state records; confidence; rival account |
| Disclosure `MIMO-D-nnnn` | Proposition disclosed (recorded at the minimum level the argument needs); person concerned; discloser; recipients; channel (face to face, message, letter, overheard, rumour, institution, other); whose choice as the text shows it (self-disclosure, disclosure by another with agreement shown, disclosure by another without agreement shown, accidental, UNCLEAR); story time and disclosure unit; recipients' prior knowledge; immediate consequence; linked knowledge events; whether it is REVEALED_NOT_NEW to the reader |
| Information spread `MIMO-IS-nnnn` | Source record; path (person to person, group, message, institution); content as it changes along the path; who is shown knowing at each step; narrator's generalization kept apart from shown knowledge; consequence |
| Social response `MIMO-SR-nnnn` | Responder (named person, identified group, institution); target; triggering record; response as shown (speech, conduct, inaction); stated reason if any; the target's response; support, acceptance, avoidance, exclusion, ridicule, harassment or other as shown, described non-explicitly; generalization by the narrator ("everyone", "the class") recorded as NARRATOR_PRESENTATION unless the text shows the conduct; evidence label; rival account |
| Institutional or family rule `MIMO-RULE-nnnn` | Institution or household; rule as stated (uniform, facilities, registers, conduct, household expectation); who states it and in what capacity; whether the text establishes it as the rule or only as a claim; how it is applied, contested or changed; affected persons; locators |
| Setting and group `MIMO-G-nnnn` | School, class, club, household, neighbourhood or other group as the text names it; members as stated; stated norms; first locator; changes over time |
| Chronology `MIMO-CH-nnnn` | Event or record ID; story time as the text marks it (date, term, season, school year, relative marker); disclosure unit; order relative to other records; confidence; conflicts with other markers |

Disclosed propositions are recorded at the minimum level the argument needs. A narrator's or character's claim about what "everyone" knows or thinks is that person's presentation. A rule a character states is a claim until the text establishes it. Responses are described non-explicitly; harassment, exclusion, violence, self-harm or distress get the minimum description the claim needs, with locators. Any record touching age and consent framing, adult-minor power asymmetry, or sexual content handling and its framing links a flagged sensitive-framing record in the [narration, text and illustration ledger](MIMO_NARRATION_TEXT_AND_ILLUSTRATION_LEDGER.md) and carries no further description.

## Channel and update rules

Every record separates what the text shows, what the narrator or a character asserts and what the analyst infers. The person concerned's own account of a disclosure or presentation is SELF_REPORT; the narrator's account of it is NARRATOR_PRESENTATION; neither replaces the other. A later disclosure that the reader learns only in a later volume keeps its story time and its disclosure unit separate and is tagged REVEALED_NOT_NEW. Patterns of response start only after recurrence with checked counter-instances; a familiar convention of school drama may be routine design rather than meaning specific to this work.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original record. At each checkpoint, test whether the general-knowledge premise, outside synopses or genre expectation has shaped any record and downgrade what the text does not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| MIMO-DA-001 | No volume inspected; premise unconfirmed | NOT_INSPECTED | Premise-confirmation record at the first accepted reading |
| MIMO-DA-002 | School, family and community settings unknown | NOT_ASSESSED | Setting and group records from the text; provisional situation classes replaced |
| MIMO-DA-003 | Story-time markers and school-year calendar unknown | NOT_ASSESSED | Chronology records from the text; no calendar from outside sources |
| MIMO-DA-004 | Adaptations, translations and outside synopses not supplied | SOURCE_SCOPE_LIMIT | No outside account of events; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| MIMO-DH-001 | 2027-01-02 | Initialized premise-confirmation, self-presentation, disclosure, information-spread, social-response, institutional-rule, setting and chronology schemas | No disclosure or social-response finding |
