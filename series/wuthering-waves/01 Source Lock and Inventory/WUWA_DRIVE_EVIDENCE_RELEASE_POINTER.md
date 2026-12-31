---
series: WUWA
artifact_type: evidence_release_pointer
scope: DRIVE_EVIDENCE
source_boundary: "Owner-authenticated WUWA Google Drive evidence root; base release wuwa-drive-evidence-v0.1 plus explicitly recorded additive character packages"
generation: V0.2
status: canonical
release_state: mutable_pointer
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# WUWA Drive evidence-release pointer

## Canonical location

- Root ID: `19ZmRcjKQR3g0lhU1A3sXujsyihhdKs-2`
- Access: owner-authenticated Drive lookup by root ID.
- First-read README ID: `1vZRelxjX95N-8O7byuYmQBc8uELyb0ht`
- Base release: `wuwa-drive-evidence-v0.1`
- Base source generation: `arikatsu-3.6.0-353f2eae-expanded-v0.3.0-ko`

## Base release layers

1. `01 Source Lock and Raw Semantic Mirror`
2. `02 Normalized Semantic Corpus`
3. `03 Analysis Bridge Corpora`
4. `04 Voice Evidence`
5. `05 Selected Audiovisual Evidence`
6. `08 Manifests and Replication`

The base replication report records 473 physical files and 4,528,325,202 bytes. It includes Cartethyia and Chisa character bridges, 5,358 retained unique PCM/FLAC objects for those two characters, and ten selected Cartethyia audiovisual anchors.

## Additive character material

### Cartethyia

- Bridge folder ID: `1RD8BcQVtNPY0GHcG5IkCSpaWyq0svWd_`
- Current evidence package named in Drive: V0.3.1.

### Chisa

- Bridge folder ID: `1xpu6tz7YGHMpqOor_GA4Pa3cJ_wIWmvS`
- Evidence package: V0.1.

### Lynae

- Bridge folder ID: `1OCxQve4YIlSCQhhq7shQjgdqeF0DreIt`
- Collection report ID: `1lUuEa58IeOKbDWriOluVhCPWnvdQ3Xtk`
- Status: active provisional additive collection; collection integrity valid, formal voice completeness false because three PhoneMessage lines have unresolved runtime dispatch.

### Aemeath

- Bridge folder ID: `13L8W_Gb15b1h-ovJ_MXOgJY8jr8uPyR_`, as recorded in the packet router.

### Denia

- Bridge folder ID: `1RCrb3zpoAF05f9_YEC4CJ62zY9CoehrV`, as recorded in the packet router.

### Sigrika

- Bridge folder ID: `1_tN8pPJeqrvSuqyIdED5dYU8ClU946lO`, as recorded in the packet router.
- Direct voice view: `158YddOayEgrjhOZqe16qCnVPoLLjNMHM`.

### Other packets

The routers of Augusta, Brant, Cantarella, Changli, Iuno, Jinhsi, Luuk Herssen, Phoebe, Qiuyuan, Shorekeeper, Yinlin and Zani record no separate bridge folder ID. Start from the packet router in the [character index](../07%20Evidence%20and%20Indexes/WUWA_CHARACTER_INDEX.md) and the evidence root above.

## Chapter II shared audiovisual dataset

`WUWA_RINASCITA_CH2_SHARED_AV_V01` is restricted and outside Git. Its [manifest](../08%20Audits%20and%20Manifests/WUWA_RINASCITA_CH2_SHARED_AV_RECONCILIATION_MANIFEST.json) names the evidence root above and records its counts and hashes; no separate folder ID is recorded in Git. The [reconciliation audit](../08%20Audits%20and%20Manifests/WUWA_RINASCITA_CH2_SHARED_AV_RECONCILIATION_AUDIT.md) is the first read. The dataset is a retrospective record of one played path and is [closed to story readers](../00%20Frameworks%20and%20Methods/WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#withheld-material-and-exposure).

Do not assume an additive package has been incorporated into the base release manifest solely because its folder exists. Follow its publication receipt and current root/manifests.

## Retrieval rule

Git analysis should point to the character/story bridge first, then descend to normalized or raw evidence only when the question requires it. A first sequential reading of a story block starts from the complete accepted source of that block instead. Machine voice summaries in Git should route to line-level tables and content-addressed audio in Drive rather than reproducing them.

## Revision history

- 2026-12-31: V0.2. Added the bridge folders recorded in the Aemeath, Denia and Sigrika routers, the route for the other packets and the Chapter II dataset. The identifiers were copied from this repository; the folders were not opened.
