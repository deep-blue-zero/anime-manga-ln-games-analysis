---
title: "Honkai: Star Rail — Identity, joins and deduplication"
artifact_id: HSR_IDENTITY_CROSSWALK
artifact_type: identity_and_join_crosswalk
series: honkai-star-rail
version: "1.1"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Identity, joins and deduplication"
authority_scope: source_bounded_initial_design_only
source_boundary: "Historical target-projection metadata, plus an unverified report of a later 4.7.0 extraction; native source lock unbound; no narrative or AV inspection and no admitted units"
canonical_home: series/honkai-star-rail/HSR_IDENTITY_CROSSWALK.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Honkai: Star Rail — identity and native join crosswalk

The crosswalk records adjudication, not a presumed cast list. Form-family memberships and technical IDs are reported but not independently adjudicated; no unified analytical person or chronology is asserted. The package target is a retrieval label; no character biography or continuity mapping follows from it, and it gives no subject priority.

**Identity row unit:** one native speaker/role/variant/contact occurrence or demonstrably shared key. Fields: record ID; source lock, artifact and exact field; native key/display label; candidate analytical subject(s); identity type `RESOLVED/AMBIGUOUS/COMPOUND/GENERIC/HIDDEN/TEMPLATE_SLOT/UNBOUND`; frame/role/form; correspondence evidence; negative/exclusion evidence; language; conditions; `disclosed_at`; scope of decision; reviewer; prior decision; successor. Never globally replace a generic display label or propagate a source-local key to another build without proof.

**Join row unit:** one relation between source objects. Fields: source/target keys and namespaces, join rule and normalization version, candidate cardinality zero/one/many, native link evidence, reachability/condition, missing or conflicting pointers, chosen result or `UNRESOLVED`, and affected evidence/claims. A near-match is not a successful join. Corrections preserve old result and dependent retest obligations.

**Dedup row unit:** one native evidence identity across views/branches. Fields: canonical native identity, source fingerprint, all projection/packet occurrences, common-prefix/shared-script status, semantic differences if any and counting unit. Multiple target bundles containing the same line count once. Genuinely independent branch occurrences remain independent only when established from native structure.

**Form families.** Each form has its own row, and so does each technical variant of a form. A family key groups rows for retrieval and joins nobody. A relation between two forms uses the correspondence values of [method §4](HSR_ANALYTICAL_METHOD.md#4-order-state-and-branch-discipline) and is a decision with its own evidence, horizon and reviewer. Each form also has its own context set. Until a relation is decided, nothing passes from one form to another: not biography, knowledge, relationships or register.

**Pairs.** The historical March 7th and Dan Heng projection is a list of scenes selected for containing both. It is evidence of selection, not of a relationship, and it was not drawn to show how either behaves toward anyone else.

**Witness.** An identity decision names the language witness whose label it used. Two witnesses that show different labels for one key are recorded as a conflict and not resolved by majority.

**The player character.** The name Trailblazer and the fact that the player controls the role come from general background and await native records. Those records decide how many identities, variants or forms the role has, and each has its own row. Keep four things apart: what every route shares, what the player chooses, what others attribute to the role, and what the game imposes. Only the first and the last can support a disposition. A chosen line is evidence about the option, not about the person. Where a form of the role changes who is present or what others say, record the form with the line.

Update when actual source inspection establishes a binding, contradiction or changed build. Append adjudication history and preserve old-state validity. Reading must stop on a load-bearing unresolved identity rather than manufacture a speaker. State and claim records link these IDs and may not silently override them.

Current adjudicated identities, joins and dedup rows: **none**. Metadata control obligation: `HSR-SRC-03` and `HSR-SRC-05`. No actor name has been promoted from package title to a literary finding.

**History.** 2026-12-31, version 1.1: added rules for form families, for the paired projection, for language witnesses and for the player character. Added the identity type `TEMPLATE_SLOT`. No earlier sentence was narrowed, and no row existed to migrate.
