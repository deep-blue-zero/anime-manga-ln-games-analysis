---
title: "The Irregular at Magic High School — magic, institutions and operations"
series: mahouka-koukou-no-rettousei
artifact_id: MKR_MAGIC_INSTITUTION_AND_OPERATION_LEDGER
artifact_type: longitudinal_ledger
generation: MKR-G1
version: "1.0"
status: canonical
authority_scope: "Magic rule-statement, capability, device, institution, assessment, faction, operation and world-state schemas; zero records"
source_boundary: "Japanese light-novel volumes 01-32, the SS volume and Appendix volumes 1-2 metadata verified; no narrative admission or inspection"
canonical_home: series/mahouka-koukou-no-rettousei/MKR_MAGIC_INSTITUTION_AND_OPERATION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Magic, institutions and operations

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| School-assessment and technical-exposition premises verified | NONE | Expectations from the series title, arc labels and general knowledge only |
| Rule statements / capability records / device records | 0 / 0 / 0 | No magic findings |
| Institution, assessment and faction records | 0 | No institutional findings |
| Operation and competition records | 0 | No operational findings |
| World-state records | 0 | No world findings |
| SS or Appendix setting, term or rule material | NOT_ASSESSED | Component classification and placement pending |
| Related-root, sequel, adaptation or fan-glossary rule summaries | OUT_OF_SCOPE | Never evidence of a rule, rank or institution here |

This ledger preserves the structure of magic as the text states and shows it, of institutions, assessments and factions, and of competitions, investigations and operations, so that rules, standing, intelligence and outcomes can be checked across thirty-two volumes. Full reading or study prose owns the explanation of motive, mechanism and consequence; a row cannot make a rule true or an assessment accurate by recording it. Every record carries a strand value (LN, LN-SS or LN-APX) and a story-time field. If inspection shows that one of these domains does not recur, its records stay empty and the decision is entered in the history table.

## Record schemas

| Record / key | Required fields |
|---|---|
| Rule statement `MKR-MR-nnnn` | Scope (magic, device, institution, law, world); exact locator; who states it (narrator exposition, character, lecture, document, report); source-language form with ruby, quote status and gloss; status (TEXT_ESTABLISHED by authoritative narration or consistent demonstrated outcome / STATED_BY_CHARACTER / TAUGHT / BELIEVED / MISSTATED / DISPUTED / AMBIGUOUS / UNRESOLVED_MECHANISM); supporting or contrary demonstrated effects; rival reading |
| Capability `MKR-MC-nnnn` | Subject; strand; story time; capability in source form; layer (REPORTED by narrator / REPORTED by character / RATED by institution / DEMONSTRATED / CONCEALED / CLAIMED_BY_SELF); conditions, preparation, cost and limits as stated; who in story knows of it; disclosure unit; linked rule statements and operation records; locators; counterevidence |
| Device or technique `MKR-MD-nnnn` | Name in source form with ruby; first locator and disclosure point; who uses, makes or explains it; what the text establishes it does and under what conditions; what is only claimed; linked rule statements and capability records; translation, adaptation or glossary terms explicitly excluded |
| Institution `MKR-I-nnnn` | Strand; story time; body in source form with ruby (school, course or class, committee, family or clan, ranked system, military or state body, company, foreign power, criminal or political group); formal rule versus what characters say it requires, custom and assumption; membership and hierarchy as stated; status (TEXT_ESTABLISHED / ACCOUNT_BY_CHARACTER / BELIEVED / CONTESTED / AMBIGUOUS); disclosure unit; locators; linked claims |
| Assessment `MKR-IA-nnnn` | Institution; subject or group; rating, rank, course or classification in source form; criteria the text says it measures; who applies it and when; consequences the text attaches to it (privilege, exclusion, discrimination, duty); how the subject and others regard it; linked capability records showing agreement or divergence; locators |
| Faction or alignment `MKR-IF-nnnn` | Members or bodies; strand; story time; kind (alliance, rivalry, chain of command, family bloc, conspiracy, temporary cooperation, opponents, UNRESOLVED); basis as stated; each member's stated position; internal disagreement; what is known or hidden within and outside it; change event and cause; locators; linked claims |
| Operation or competition `MKR-O-nnnn` | Strand; story time; unit and locator span; kind (competition, investigation, defence, covert operation, military action, crime, negotiation); authorizing or issuing party and receiving party; briefing or rules as stated; intelligence available to each side at each decision; decisions and options believed open; attempted actions; documented result; attribution (who caused it as the text establishes; who in story knows); rival accounts (faulty intelligence, cover story, recognition after the event, unanticipated intervention); linked person, capability and institution records; full reading anchor |
| World state `MKR-W-nnnn` | Strand; story time; proposition about nations, history, technology, law or society in source form; source (narration, character, document, report); status (TEXT_ESTABLISHED / ACCOUNT_BY_CHARACTER / BELIEVED / CONTESTED / AMBIGUOUS); disclosure unit; REVEALED_NOT_NEW where an account of the past is disclosed later; real-world context explicitly separated; locators; linked claims |
| Pattern `MKR-MP-nnnn` | Proposed recurring relation (rule family, exposition structure, assessment divergence, operational habit, concealment pattern); strand and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. A rule's wording is load-bearing only when EXACT_VERIFIED, with ruby layers kept. Narrator exposition is recorded as NARRATOR_PRESENTATION with its scope; it is authoritative within the fiction only where the text gives it that role and later outcomes do not contradict it. A character's lecture, a report and a rumour are accounts. An institutional rating is the institution's verdict, not a measurement. The analyst's own judgment of whether a mechanism is coherent or an assessment fair is EVALUATION and stays labeled as such.

## Channel and update rules

Every claim separates what the text establishes, what a narrator, participant or institution asserts and what the analyst infers. A capability disclosed later appends a capability record with its event time and disclosure unit and revisions to affected claims at the new horizon; it never rewrites what an earlier passage established at its own horizon. A rule established for one kind of act is not assumed to hold for another unless the text says so. Operations keep orders, interpretations, apparent results and verified results apart. Scientific, engineering, military, historical or geopolitical knowledge from outside the text is CONTEXT and cannot establish a rule, an outcome or a character's knowledge. Patterns start only after recurrence.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original record. At each checkpoint, test whether anime, film or manga memory, fan glossaries and rankings, the sequel series or a related root has shaped any rule, capability, institution or operation record and downgrade what the text does not support. SS and Appendix setting or rule material stays in its own strand until its gate passes.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| MKR-MIA-001 | No magic, institutional or operational passage inspected | NOT_INSPECTED | Actual inspected text with ruby preserved |
| MKR-MIA-002 | School-assessment premise is an expectation from the series title and general knowledge | NOT_ASSESSED | First inspection confirms, revises or retires the assessment schemas' expected use |
| MKR-MIA-003 | Arc labels such as 九校戦, ダブルセブン, 四葉継承 and 師族会議 suggest competitions, families and councils | PARATEXT_ONLY | No institution or event record from a title |
| MKR-MIA-004 | SS and Appendix setting or reference material unclassified | NOT_ASSESSED | Component classification and placement gate |
| MKR-MIA-005 | Related roots, sequel, adaptations and fan glossaries not admitted | SOURCE_SCOPE_LIMIT | No rule, rank, term or outcome from those sources; any crossing separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| MKR-MIH-001 | 2026-12-11 | Initialized rule-statement, capability, device, institution, assessment, faction, operation, world-state and pattern schemas | No magic, institutional, operational or world finding |
