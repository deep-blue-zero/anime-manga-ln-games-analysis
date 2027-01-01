---
series: WUWA
artifact_type: evidence_routing_authority
scope: TITLE_WIDE
source_boundary: "Git analytical authority paired with owner-authenticated Google Drive evidence authority"
generation: V0.3
status: canonical
release_state: mutable_active
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# WUWA evidence routing and authority

## Governing split

| Object class | Authority | Examples |
|---|---|---|
| Analytical interpretation | Git | monographs, deep readings, relationship/state analysis, specialist synthesis |
| Analytical method and routing | Git | protocols, corpus map, indexes, audits |
| Primary/deterministic derived evidence | Drive | raw mirror, normalized corpus, scene ledgers, identity crosswalks, voice mappings |
| Large performed/visual evidence | Drive/local source domain | FLAC shards, audiovisual clips, contact sheets, client packages |
| Build/extraction machinery | local or separately governed tooling home | caches, decoders, extraction scripts, working databases |

## Canonical Drive route

Evidence root (owner-authenticated Drive folder ID): `19ZmRcjKQR3g0lhU1A3sXujsyihhdKs-2`

Preferred evidence route:

`00 README` → `02 Normalized Semantic Corpus` → `03 Analysis Bridge Corpora` → exact identity/source locator → `04 Voice Evidence` or `05 Selected Audiovisual Evidence` → `01 Source Lock and Raw Semantic Mirror` for escalation.

## Source hierarchy

For current source generation 3.6.0:

1. official primary/client evidence for observed raw media/package facts;
2. pinned normalized semantic source at commit `353f2eaed119bc9f680eab92807d20ac75a79b40`;
3. official localization witnesses (`ja`, `ko`, `en`) alongside `zh-Hans` semantic anchor;
4. deterministic evidence bridges and crosswalks;
5. bounded third-party client-recorded audiovisual witnesses, explicitly lower-authority than official footage;
6. analytical inference in Git.

Official-client raw-media authority does not prove independently decoded semantic parity with the normalized corpus.

## Git evidence citation contract

An analytical claim should carry enough of the following to retrieve its basis:

- source generation/commit;
- text key or evidence ID;
- `wuwa://` exact source locator;
- semantic occurrence ID;
- character/story bridge artifact;
- language witness;
- render association and PCM/FLAC identity for voice claims;
- bounded AV witness and timestamp for visual claims.

Do not embed large source payloads merely to make a Git document self-contained.

## Escalation rule

Use the narrowest source capable of answering the question:

1. current Git synthesis;
2. claim/revision ledger;
3. Drive character/story bridge;
4. normalized semantic corpus;
5. pinned raw mirror;
6. client media or bounded audiovisual witness.

Exact wording, attribution, visual staging, and performance questions require deeper escalation than thematic orientation.

**Exception for a first story reading.** For a first sequential reading of a story block the order is reversed: read the complete accepted source of the block, and leave Git syntheses, claim ledgers and character bridges closed. The [narrative protocol](WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#withheld-material-and-exposure) says what stays closed and for how long.

## Authority within a declared evidence scope

Owner-accepted pre-AV character packets are current `active_provisional` analytical authority for their completed textual interpretation and actually reviewed audio evidence. Use the complete authority quartet with `do_not_use_as_current_authority: false`. Pending AV changes the scope and confidence of dependent claims, not the authority of the entire model. Unaccepted drafts and owner-retired legacy artifacts retain their noncurrent veto.

Start with the current packet router and its source-facing deep dive or synthesis. Escalate claim-specific uncertainty to its evidence matrix and relevant modality. Textual observation, machine measurement, direct performance interpretation, AV completion, and compiled-model status remain independently reported; current authority does not certify any unperformed operation.

## Authority caveats

- `source_generation_frozen: true` does not make every interpretation canonical.
- Drive replication does not promote active-provisional analysis.
- A Git model package is subordinate to the monograph, the claim ledger and the readable model. The [folder contract](WUWA_CHARACTER_FOLDER_CONTRACT.md#order-of-authority-inside-a-packet) gives the full order and says where each rule has its authoritative wording.
- A character packet or an audiovisual reconciliation is not a sequential story reading and gives no story coverage.
- A Drive machine table is measurement evidence, not interpretation.
- A later evidence package does not silently rewrite an earlier Git source boundary.

## Public-repository constraint

The Git repository is public. Do not add full scripts, large reproduced dialogue, raw audio, video, client assets, private review archives, secrets, or local paths. Use bounded excerpts only when analytically necessary and preserve evidence IDs/locators instead.

## Revision history

- 2026-12-31: V0.3. Added the reversed order for a first story reading, the place of the readable model, and the statement that packets give no story coverage.
