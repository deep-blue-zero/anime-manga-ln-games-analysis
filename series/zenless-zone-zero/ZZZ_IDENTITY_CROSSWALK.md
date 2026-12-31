---
title: "Zenless Zone Zero — Identity, joins and deduplication"
artifact_id: ZZZ_IDENTITY_CROSSWALK
artifact_type: identity_and_join_crosswalk
series: zenless-zone-zero
version: "1.1"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Identity, joins and deduplication"
authority_scope: source_bounded_initial_design_only
source_boundary: "Historical target-projection metadata, plus an unverified report of a later 3.3.0 extraction; native source lock unbound; no narrative or AV inspection and no admitted units"
canonical_home: series/zenless-zone-zero/ZZZ_IDENTITY_CROSSWALK.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Zenless Zone Zero — identity and native join crosswalk

The crosswalk records adjudication, not a presumed cast list. Partner/contact/speaker joins are partial; mixed-speaker scene fragments and unresolved graph branches remain unbound. The package target is a retrieval label; no character biography or continuity mapping follows from it, and it gives no subject priority.

**Identity row unit:** one native speaker/role/variant/contact occurrence or demonstrably shared key. Fields: record ID; source lock, artifact and exact field; native key/display label; candidate analytical subject(s); identity type `RESOLVED/AMBIGUOUS/COMPOUND/GENERIC/HIDDEN/TEMPLATE_SLOT/UNBOUND`; frame/role/form; correspondence evidence; negative/exclusion evidence; language; conditions; `disclosed_at`; scope of decision; reviewer; prior decision; successor. Never globally replace a generic display label or propagate a source-local key to another build without proof.

**Join row unit:** one relation between source objects. Fields: source/target keys and namespaces, join rule and normalization version, candidate cardinality zero/one/many, native link evidence, reachability/condition, missing or conflicting pointers, chosen result or `UNRESOLVED`, and affected evidence/claims. A near-match is not a successful join. Corrections preserve old result and dependent retest obligations.

**Dedup row unit:** one native evidence identity across views/branches. Fields: canonical native identity, source fingerprint, all projection/packet occurrences, common-prefix/shared-script status, semantic differences if any and counting unit. Multiple target bundles containing the same line count once. Genuinely independent branch occurrences remain independent only when established from native structure.

**Contacts, partners and speakers.** A message contact key, a partner record and a speaker key are three rows, even when they carry the same display name. A join between any two needs a stored link, never a matching name. Until it is found, messages stay with the contact and are not attributed to a person.

**Mixed-speaker fragments.** Each line of such a fragment has its own row and status. The label of the package that contained the fragment is not evidence of who speaks. A line stays `UNBOUND` until stored graph structure settles it.

**The player character.** The name Proxy and the fact that the player controls the role come from general background and await native records. Those records decide how many identities the role has, and each has its own row. Keep four things apart: what every route shares, what the player chooses, what others attribute to the role, and what the game imposes. Only the first and the last can support a disposition. A chosen line is evidence about the option, not about the person. Replies in messages and trust exchanges address the option taken, so record that option with the reply.

Update when actual source inspection establishes a binding, contradiction or changed build. Append adjudication history and preserve old-state validity. Reading must stop on a load-bearing unresolved identity rather than manufacture a speaker. State and claim records link these IDs and may not silently override them.

Current adjudicated identities, joins and dedup rows: **none**. Metadata control obligation: `ZZZ-SRC-03` and `ZZZ-SRC-05`. No actor name has been promoted from package title to a literary finding.

**History.** 2026-12-31, version 1.1: added rules for contact, partner and speaker keys, for mixed-speaker fragments and for the player character. Added the identity type `TEMPLATE_SLOT`. No earlier sentence was narrowed, and no row existed to migrate.
