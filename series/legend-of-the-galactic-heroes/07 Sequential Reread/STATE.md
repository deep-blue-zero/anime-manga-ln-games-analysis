---
title: "LOGH SR1 evidence and revision registers"
artifact_id: LOGH-SR1-STATE
artifact_type: ledger
series: legend-of-the-galactic-heroes
version: "1.0"
authority_generation: LOGH-SR1
authority_scope: "Schema and initialized run state. Analytical partitions remain candidates."
source_boundary: "Japanese EPUBs M01–M10 and G01–G05 in WITNESSES.tsv, including the separately classified interview. Structural scope only."
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Reading the evidence in sequence

Use [the transaction register](TRANSACTIONS.md) to find the last complete volume. Its reading and its ledger belong together. Follow [the edition rules](EDITION.md) to recover the Japanese position. The complete state at any frontier is the ordered prefix of admitted partitions ending there, including contrary evidence, rejected claims, hold notices and subsequent dispositions available **at that frontier**. For a retrospective view only, follow later references to the same IDs. The SR1 directory implements [the architecture supplement](../00%20Frameworks/LOGH_Sequential_Reread_Architecture_v1.2.md).

## Initial values at the opening of SR1

| Register | Initial state | Append rule |
|---|---|---|
| Witness and inspection | 15 locked EPUBs, 197 members, 34,069 addressable text blocks, zero credited to any reader | Each participant lists inclusive spans, explicit exclusions, failed or repeated attempts and unique inspected count |
| Publication, story and disclosure | Before M01, no story date or information assigned | Give date and calendar as stated, uncertainties and event order, who learns what from whom, what remains inaccessible, and any retrospective frame |
| Persons, ties and language | No assumed persons, reciprocal ties, established behavior or speech defaults | Give stable person key and aliases, change in title, role or resources and evidence for each change. Separate A→B from B→A, public performance from private conduct, incident from propensity |
| Narrated history | No privileged chronicle | For each material report give reporter, source channel, temporal distance, access, counter-account and certainty. Preserve irony, omissions and unresolvable contradictions |
| Institutions and political agency | No assigned powers, mandates, constituencies or policy effects | Track offices and limits, legal and actual discretion, consent, information, resources, participation, accountability, change and affected people |
| Decisions and outcomes | No inferred victory, control or ethical warrant | Give authority, knowledge then, pressures, alternatives, staff and material causes, result observed or reported, rival and unknown. Distinguish tactical, operational, strategic, political, legal, sociological and moral consequences |
| Claims and forecasts | No SR1 claims, forecasts or completed prospective tests | Bind risks to the actual pre-disclosure cutoff. Retain the exact initial judgment, then append resolution, alternatives and changed dependencies |
| Legacy findings | Older authority intact, no inherited finding assumed verified here | Link inherited anchor, documentary scope, diagnostic source and adjudication. Separate newly encountered material from an actual prior failure |
| Qualification and review | No SR1 reassessment. Historical directory and run outcomes unchanged | Record substantive evidence even for minor persons. Flag changed readiness, follow the qualification route and preserve material independent dissent |

## Keys, views and precision

An unqualified local reference inherits the containing volume. Use `C03.42–45` for consecutive blocks, `C03.42, C03.45` for distinct positions and `M01-C03.42` across volumes. A range is inclusive. Repeated citations to a block can index different propositions. The occurrence is the cited event or wording in that block. Distinguish separate speakers with a name or clause cue. Join to [SPINE](SPINE.tsv) for the exact chapter, witness member, legacy route and section. The old chapter code in an inherited claim remains visible even when the route fails.

Use `M01-E01` for a first-order evidence record, `M01-K01` for a derived claim, `M01-P01` for a prospective entry, `M01-F01` for an audit test. Local forms E01, K01, P01 and F01 expand with the unit prefix. Never recycle a key. Cross-volume references keep the prefix. Supplementary S and R keys identify distinct specialist and reviewer contributions in REVIEW. A stable person key is a unique short name or slug, qualified on collision. Record the Japanese source form and alternate names on introduction or change. Keep an unresolved identity separate until the source warrants joining it. Link existing registry identities in the retrospective crosswalk without silently importing state or future titles. No authority to change that registry follows.

Rows may be compact prose. Each E names an exact position, source layer and voice, confidence, an English proposition with its conditions and its limit or rival. Each K links to E, identifies the generalization or interpretation, gives the competing account or counterexample and specifies its reach and downstream use. State changes, directions, language and institutions can share an E with their underlying occurrence. Index these views by key in the same partition. A state synthesis points back to the local evidence rows. Carry unchanged claims expressly where a new opportunity tested them. Do not imply a fresh test from a carry-forward. An absence claim names its search or inspection denominator.

Track method XVII by issue as it arises. The political view includes legitimacy, citizenship, charisma, merit, civilian control and succession. The decision view includes victory, peace, geography, technology and institutional constraints. The history view includes archive, legend, propaganda, origin, religion and resentment. The person and tie views include loyalty, grief, private injury, home, gender and dynastic labor. These are retrieval questions. They supply no prior answers. For speech, identify speaker or thinker, referent, recipient, other audience, relationship, hierarchy, occasion and function. Preserve register shifts, self-reference, address, lexical alternatives and exceptions. Keep orthography, ruby and proposed rendering separate. A character's thought supplies no performed voice.

## Epistemic crosswalk

| Method key | Evidence status in the current vocabulary | Required qualification |
|---|---|---|
| TF | OBSERVATION | Distinguish enacted event, narrated description, attributed speech, explicit rule and represented thought. SELF_REPORT marks a speaker's account of self. The fact of speaking does not verify the content |
| NA | NARRATOR_PRESENTATION | Attribute retrospective assertion, framing or evaluation to the narrator and test the claim separately |
| IH | OBSERVATION of an attributed account | Identify rumor, participant memory, official record, memoir, historian, legend or rhetoric. Give access and grounds for or against the reported content |
| SI | INFERENCE | More than one converging signal, possible dependency and contrary occasion |
| IT | HYPOTHESIS or sustained INFERENCE | Literary, social or political interpretation with stated rival and potential disproof |
| CS | HYPOTHESIS | Name who proposes the unrealized alternative. Keep the imagined outcome conditional |
| VJ | EVALUATION | Name the evaluator, standard, exposure to cost and material countercase |

Label conflicts CONTRADICTION and unsettled judgments UNRESOLVED. Confidence is HIGH, MODERATE, LOW or UNRESOLVED, applied to the stated proposition. A confident attribution may enclose a doubtful report. Mark paraphrase by default, EXACT_VERIFIED for checked quotations and WORKING_TRANSCRIPTION only for unresolved private work. EXTERNAL_REFERENCE is excluded. Paratext states who spoke or supplied the information and in what capacity.

## History and external dependencies

PRESERVE retains a claim at its prior ceiling. STRENGTHEN adds independent support. REVISE changes its content or conditions. DOWNGRADE narrows warrant. REJECT gives specific disconfirmation. OPEN records an unresolved test. A first assertion establishes a version. A transition gives the earlier identity, new evidence, dated horizon, reason, new ceiling and publications or models affected. Later discovery never changes the initial exposure record.

A finding identifies the old path or stable home and section, authority, prior proposition, exact diagnostic route, alternative, new reading, confidence, novelty, consequence, disposition, dependency and proposed action. Mark verified, rejected, unresolved or out of scope. Critical defects invalidate a central route or authority. Major ones change a consequential inference or behavioral condition. Minor ones affect a bounded claim. Editorial ones affect expression or navigation alone. Identify where loss actually occurred, from extraction and attribution through synthesis, migration and operational use. Absence from a selected index does not prove a historical reader overlooked the scene. Denominators and competing causes are mandatory for any pattern claim.
