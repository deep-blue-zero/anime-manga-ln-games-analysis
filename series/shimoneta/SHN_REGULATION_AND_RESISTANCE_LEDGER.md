---
title: "Shimoneta — regulation, enforcement and resistance"
series: shimoneta
artifact_id: SHN_REGULATION_AND_RESISTANCE_LEDGER
artifact_type: longitudinal_ledger
generation: SHN-G1
version: "1.0"
status: canonical
authority_scope: "Rule, doctrine, enforcement, surveillance-apparatus, resistance, institution, information-control and public-discourse schemas; zero records"
source_boundary: "Japanese light-novel volumes 01-11 (volume 09 in two packages) and the EX volume metadata verified; no narrative admission or inspection"
canonical_home: series/shimoneta/SHN_REGULATION_AND_RESISTANCE_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Regulation, enforcement and resistance

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Regulation premise verified | NONE | Expectation from the title and general knowledge only |
| Rule and doctrine records | 0 / 0 | No law or doctrine finding |
| Enforcement events / apparatus records | 0 / 0 | No enforcement or surveillance finding |
| Resistance acts / organization records | 0 / 0 | No resistance finding |
| Information-control records | 0 | No finding about what anyone knows or is kept from knowing |
| Public-discourse records | 0 | No campaign, broadcast or speech finding |
| Minor-protection flags | 0 | Gate in force for every record |
| EX regulation or institutional material | NOT_ASSESSED | Placement and component classification pending |
| Anime, translation or fan-reference summaries of the setting | OUT_OF_SCOPE | Never evidence of a rule, event or institution |

This ledger preserves the rules that govern expression in the story's world as the text establishes them, how those rules are taught, enforced and monitored, how they are resisted, which institutions carry them, and what people know or are kept from knowing, so that rule, doctrine, practice and account can be checked across volumes. Full reading or study prose owns the explanation of motive, reasoning and consequence; a row cannot make a rule, a motive or a satirical meaning true by naming it. Every record carries a lane value (LN or LN-EX) and a `minor_protection_flag` field. Under the [minor-protection gate](SHN_ANALYTICAL_METHOD.md#minor-protection-gate), what a rule prohibits, what an enforcer seizes, what a resister distributes and what a regime suppresses are recorded by neutral category only; the prohibited material itself is never described, quoted or reconstructed where a minor or a person whose age is UNVERIFIED is involved, and is described at most minimally and non-explicitly where only established adults are.

## Record schemas

| Record / key | Required fields |
|---|---|
| Rule `SHN-R-nnnn` | Lane; story time; name in source form with ruby; issuing authority; scope (who, where, which media or conduct) and what it prohibits or requires, by category; stated rationale; sanctions; layer (TEXT_ESTABLISHED by authoritative narration or consistent enforcement / OFFICIAL_DOCTRINE / INSTITUTIONAL_PRACTICE / CHARACTER_ACCOUNT / RUMOUR / CONTESTED / AMBIGUOUS); who states it; first locator and disclosure point; later revisions or amendments in the story; confidence |
| Doctrine or moral teaching `SHN-RD-nnnn` | Lane; holder (state, school, family, community, movement); content as stated, by category, in source terms where the gate allows; who teaches or invokes it and to whom; interests it serves as the text shows them; dissent; relation to the text-established rule (consistent / in tension / contradicted / untested); linked institution records; locators |
| Enforcement event `SHN-EN-nnnn` | Lane; story time; enforcing person or body; target; rule invoked and authority claimed; means (surveillance, search, detention, discipline, confiscation, public exposure, persuasion, other); procedure as shown; witnesses; what the target knew; outcome; contestation or evasion; consequence for people and institutions; minor_protection_flag; locators |
| Surveillance or enforcement apparatus `SHN-AP-nnnn` | Lane; device, system or practice named in source form with ruby; who deploys it and on whom; what the text establishes it detects, records or misses; stated versus shown capability; who knows how it works; whether it is evaded and how, by category; first locator and disclosure point; linked rules and enforcement events |
| Resistance act `SHN-RS-nnnn` | Lane; story time; actor(s) and organization, with persona names kept separate from persons until disclosure; aim as stated; method category (distribution of prohibited material, public action, concealment, persuasion, sabotage, rescue, other); target and audience; concealment or persona used; what each participant knew; outcome; institutional response; consequence; minor_protection_flag; locators. The content of distributed or displayed material is recorded by category only where the gate applies |
| Organization or institution `SHN-INST-nnnn` | Lane; story time; name in source form with ruby; kind (state body, school, student government, enforcement body, resistance group, family, media, company, other); membership as stated, including covert membership and who knows of it; authority claimed versus shown; relations to other institutions; changes with locators; status (TEXT_ESTABLISHED / ACCOUNT_BY_CHARACTER / BELIEVED / CONTESTED / AMBIGUOUS) |
| Information control `SHN-IC-nnnn` | Lane; story time; category of information or expression restricted; who is kept from it and who holds it; means of restriction (law, education, surveillance, censorship of media, social pressure, other); how a person's knowledge or ignorance is shown, with diagnostic evidence; consequence; linked knowledge events in the person ledger; minor_protection_flag; locators. Ignorance is a knowledge state, never assumed from silence |
| Public discourse `SHN-PD-nnnn` | Lane; story time; speech, broadcast, rally, announcement, campaign, publication or other public act; speaker and audience; claim in source terms where the gate allows; rhetorical mode (official, moralizing, comic, satirical, subversive); reception as shown; locators |
| Pattern `SHN-RP-nnnn` | Proposed recurring relation (rule-versus-practice gap, escalation of enforcement, resistance method, satirical target, information-control effect); lane and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. A rule's or doctrine's wording is load-bearing only when EXACT_VERIFIED, with ruby and masking layers kept, and is never quoted where the minor-protection gate bars the wording. A doctrine, an enforcer's justification, a resister's manifesto and a character's account of the law are accounts until narration, consistent enforcement or other evidence supports them. The analyst's own judgment of the law, of censorship or of the resistance is EVALUATION with its basis stated, never the text's verdict.

## Channel and update rules

Every claim separates what the text establishes, what a participant or institution asserts and what the analyst infers. A rule established for one place, institution or medium is not assumed elsewhere unless the text says so. Real-world laws, censorship history and politics are CONTEXT that cannot establish a rule, event or institution in the story. Whether the work satirizes the rule, its enforcers, its opponents or all of them is a pattern claim that needs recurrence and checked counter-instances.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original record. At each checkpoint, test whether anime memory, translation terms, fan-reference setting summaries or genre expectations have shaped any rule, enforcement, resistance or institutional record, and audit every record against the minor-protection gate.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| SHN-RRA-001 | No rule, enforcement, resistance, institutional or information-control passage inspected | NOT_INSPECTED | Actual inspected text with ruby and masking characters preserved |
| SHN-RRA-002 | Regulation and resistance premise is an expectation from the title and general knowledge | NOT_ASSESSED | First inspection confirms, revises or retires the expected use of these schemas |
| SHN-RRA-003 | Surveillance apparatus is an expectation from general knowledge only | NOT_ASSESSED | First inspection confirms, revises or retires it |
| SHN-RRA-004 | EX form and any setting or institutional material unclassified | NOT_ASSESSED | Component classification and EX placement gate |
| SHN-RRA-005 | Prohibited material may involve minors or persons of UNVERIFIED age | GATE_IN_FORCE | Category, participants, function, consequence and locator only; flag raised and reported to the owner |
| SHN-RRA-006 | Anime, translation and fan reference material not supplied | SOURCE_SCOPE_LIMIT | No rule, event, institution or terminology from those sources; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| SHN-RRH-001 | 2027-01-02 | Initialized rule, doctrine, enforcement, apparatus, resistance, institution, information-control, public-discourse and pattern schemas | No regulation, enforcement, resistance or institutional finding |
