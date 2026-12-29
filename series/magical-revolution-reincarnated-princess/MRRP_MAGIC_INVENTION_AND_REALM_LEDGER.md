---
title: "The Magical Revolution of the Reincarnated Princess and the Genius Young Lady — magic, invention, reincarnation and the realm"
series: magical-revolution-reincarnated-princess
artifact_id: MRRP_MAGIC_INVENTION_AND_REALM_LEDGER
artifact_type: longitudinal_ledger
generation: MRRP-G1
version: "1.0"
status: canonical
authority_scope: "Magic and spirit rule, doctrine, ability-assessment, past-life account, research, invention, demonstration, reception, institution and succession/status schemas; zero records"
source_boundary: "Japanese novel volumes 01-13, the Oukyu Hiwa side story and manga-adaptation volumes 01-09 metadata verified; no narrative admission or inspection"
canonical_home: series/magical-revolution-reincarnated-princess/MRRP_MAGIC_INVENTION_AND_REALM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Magic, invention, reincarnation and the realm

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Reincarnation premise verified | NONE | Expectation from the title and general knowledge only |
| Past-life accounts | 0 | No memory finding |
| Magic, spirit and doctrine records | 0 / 0 | No magic or belief finding |
| Ability assessments | 0 | No aptitude finding |
| Research statements / inventions / demonstrations / reception records | 0 / 0 / 0 / 0 | No research or invention finding |
| Institution and succession/status records | 0 / 0 | No realm, office or succession finding |
| Side-story setting or institutional material | NOT_ASSESSED | Placement and component classification pending |
| Manga rendering of magic and inventions | NOT_ASSESSED | Adaptation claims only, after correspondence |
| Anime, translation or fan-reference magic-system and succession summaries | OUT_OF_SCOPE | Never evidence of a rule, event or institution |

This ledger preserves the structure of magic and belief, remembered earlier-life knowledge, research and invention, and the institutions, offices and succession of the realm as the text establishes them, so that mechanics, doctrine, knowledge and status can be checked across volumes. Full reading or study prose owns the explanation of motive, reasoning and consequence; a row cannot make a rule, a memory or a succession true by recording it. Every record carries a lane value (LN, LN-OH or MG) and a story-time field. If inspection shows that past-life memory or invention does not recur, those record types stay empty, the decision is recorded in the history table and the ledger continues for magic and the realm.

## Record schemas

| Record / key | Required fields |
|---|---|
| Magic or spirit rule `MRRP-M-nnnn` | Lane; story time; phenomenon, kind of magic, spirit or being in source form with ruby; what is claimed about how it works; who states it (narrator, character, document, teacher, institution); status (TEXT_ESTABLISHED by authoritative narration or consistent demonstration / STATED_BY_CHARACTER / DOCTRINE / RESEARCH_HYPOTHESIS / BELIEVED / CONTESTED / AMBIGUOUS); supporting or contrary demonstrations; disclosure unit; locators; linked claims |
| Doctrine or teaching `MRRP-MD-nnnn` | Lane; holder (institution, faith, house, school, community); content as stated in source form; who teaches or invokes it and to whom; interests it serves as the text shows them; dissent or contestation; relation to text-established mechanics (consistent / in tension / contradicted / untested); linked institution records; locators |
| Ability assessment `MRRP-MA-nnnn` | Lane; subject; ability, inability or aptitude as stated or shown; assessor and method (test, ritual, observation, reputation, self-report); social, institutional or personal consequence; whether later evidence revises it; evidence layer and confidence; locators. An assessment is a report about subject and assessor, not a measurement |
| Past-life account `MRRP-PL-nnnn` | Lane; rememberer; content of the memory as presented, minimal and in source terms; channel (depicted scene, narrated recollection, inner monologue, statement to another person, dream or vision, implication); clarity and certainty as the text marks them; event time in this world when remembered or disclosed; disclosure unit; who else learns, how and when (linked knowledge events); use made of it in this world; status (ACCOUNT_ONLY / CORROBORATED_IN_TEXT / CONTESTED / UNRESOLVED); REVEALED_NOT_NEW where disclosed late; placement record ID; locators |
| Research or theory statement `MRRP-RT-nnnn` | Lane; researcher(s); claim or hypothesis in source form with ruby on technical terms; stated basis (earlier-life knowledge, experiment, observation, doctrine, reasoning, another person's work); audience; status (STATED / TESTED_SUPPORTED_IN_TEXT / TESTED_FAILED_IN_TEXT / CONTESTED / UNTESTED); linked demonstrations; locators |
| Invention or artifact `MRRP-I-nnnn` | Lane; story time; name in source form with ruby; inventor(s) with each person's own part; problem it addresses as the inventor frames it; design account and claimed principle; dependence on earlier-life knowledge, this-world knowledge, materials or others' help as the text shows it; stage (CONCEPT / PROTOTYPE / WORKING_AS_SHOWN / FAILED / ADOPTED / SUPPRESSED / UNRESOLVED); linked research, demonstration and reception IDs; full reading anchor |
| Demonstration or test `MRRP-ID-nnnn` | Invention or claim tested; event and locator span; who conducts it and who witnesses; outcome as shown; how participants and witnesses interpret it; whether interpretation differs from what is shown; linked knowledge events |
| Reception and diffusion `MRRP-IR-nnnn` | Invention, discovery or idea; person, group or institution responding; response (acceptance, use, refusal, opposition, appropriation, regulation, imitation, indifference) in their own terms; stated reasons; consequence for people, status, institutions, economy, war or belief as the text shows it; linked succession/status and institution records |
| Institution, office or polity `MRRP-R-nnnn` | Lane; story time; crown, court, royal family as institution, noble house, office, faith and its bodies, school or academy, guild, army, territory or neighbouring polity in source form with ruby; formal rule versus what characters say it requires, custom, rumour and assumption; status (TEXT_ESTABLISHED / ACCOUNT_BY_CHARACTER / BELIEVED / CONTESTED / AMBIGUOUS); source of any historical account; disclosure unit; REVEALED_NOT_NEW where an account of the past is disclosed later; locators; linked claims |
| Succession or status event `MRRP-RS-nnnn` | Lane; story time; kind (designation, renunciation, removal or disinheritance, claim, challenge, betrothal, dissolution of betrothal, marriage, appointment, promotion, demotion, exile, rebellion, restoration, OTHER); actor and subject; authority invoked and legitimacy basis claimed, including any tie to magic, as the claimant's account; audience and setting (public, court, private); who accepts or contests it; formal change versus change in practice; private decisions behind the public act as separate linked records; linked bond, person-state and claim IDs; locators |
| Pattern `MRRP-MP-nnnn` | Proposed recurring relation (pattern of reception, doctrine-versus-practice tension, use of earlier-life knowledge, legitimacy argument); lane and witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. A rule's or doctrine's wording is load-bearing only when EXACT_VERIFIED, with ruby layers kept. A doctrine, a researcher's theory, an inventor's explanation, an assessor's verdict, a claimant's argument and a rememberer's account are accounts until narration, demonstration or other evidence supports them. The analyst's own judgment of whether an idea would work, whether a theory is sound or whether an institution's rule is just is EVALUATION and stays labeled as such.

## Channel and update rules

Every claim separates what the text establishes, what a participant or institution asserts and what the analyst infers. A rule established for one kind of magic, one spirit or one place is not assumed elsewhere unless the text says so. An earlier-life memory is never treated as verified knowledge of this world, and real-world science, engineering or history is CONTEXT that cannot establish a mechanic, an invention's success or a character's knowledge. An institutional rule stated by an interested party is that party's account. A later revelation about a rule, an institution's past or a person's earlier life appends a record and revisions to affected claims at the new horizon and never rewrites what an earlier passage established at its own horizon. Patterns start only after recurrence; "revolution" is a pattern claim that needs several recorded receptions and consequences with counter-instances.

Append consequential records within the accepted unit transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original record. At each checkpoint, test whether anime memory, translation terms, fan-reference magic-system summaries, remembered succession outcomes or genre expectations about reincarnation stories have shaped any record and downgrade what the text does not support. Side-story setting material and manga renderings stay in their own lanes until their gates pass.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| MRRP-MIA-001 | No magic, research, invention, institutional or past-life passage inspected | NOT_INSPECTED | Actual inspected text with ruby preserved |
| MRRP-MIA-002 | Reincarnation and invention premise is an expectation from the title and general knowledge | NOT_ASSESSED | First inspection confirms, revises or retires the expected use of the past-life and invention schemas |
| MRRP-MIA-003 | Succession premise is an expectation from general knowledge only | NOT_ASSESSED | First inspection confirms, revises or retires it |
| MRRP-MIA-004 | Side-story form and any setting or institutional material unclassified | NOT_ASSESSED | Component classification and placement gate |
| MRRP-MIA-005 | Anime, translation and fan reference material not supplied | SOURCE_SCOPE_LIMIT | No rule, event, institution or terminology from those sources; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| MRRP-MIH-001 | 2026-12-11 | Initialized magic and spirit rule, doctrine, ability-assessment, past-life account, research, invention, demonstration, reception, institution, succession/status and pattern schemas | No magic, invention, past-life or realm finding |
