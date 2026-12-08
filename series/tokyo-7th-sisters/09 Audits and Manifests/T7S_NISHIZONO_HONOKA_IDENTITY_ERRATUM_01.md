---
title: "Tokyo 7th Sisters — Nishizono Honoka identity erratum 01"
artifact_id: T7S_NISHIZONO_HONOKA_IDENTITY_ERRATUM_01
artifact_type: analytical_erratum
series: Tokyo 7th Sisters
generation: V1
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
source_boundary: "Identity metadata for the existing game subject through B0260, witness T7S_GAME_OFFLINE_JA_R484, corpus c20260909-r484, SourceLock 12.170"
created: 2026-12-08
last_updated: 2026-12-08
identity_normalization:
  identity_id: IDENTITY-0083
  character_state_id: CHAR-0063
  character_entity_id: "tokyo-7th-sisters:nishizono-honoka"
  analysis_subject_id: "tokyo-7th-sisters:nishizono-honoka@game"
  japanese: 西園ホノカ
  reading: にしぞの ホノカ
  family_name_first: Nishizono Honoka
  given_name_first: Honoka Nishizono
  unit: Le☆S☆Ca
  legacy_local_handle: saionji-honoka
---

# Nishizono Honoka identity erratum 01

**REVISE** the surname reading for 西園ホノカ wherever the local analytical record gives her full name. Use **Nishizono Honoka** in Japanese name order or **Honoka Nishizono** in Western order. Both designate the existing Le☆S☆Ca member, `IDENTITY-0083` / `CHAR-0063`.

## Evidence for the reading

The official game's character profile 19 pairs the Japanese heading 西園ホノカ with a second name graphic reading **HONOKA NISHIZONO**. The profile's ユニット field gives Le☆S☆Ca. The lettering is in the graphic itself; its HTML alternative text repeats the Japanese name. [Official character profile](https://t7s.jp/character/chara/19.html) · [Japanese heading](https://t7s.jp/image/page/character/name/19_name_k.png) · [Roman-letter heading](https://t7s.jp/image/page/character/name/19_name_r.png)

The official store independently pairs its 西園ホノカ collection heading with the Japanese-order route `nishizono-honoka`. Dengeki Online supplies the kana explicitly in its fifth-place entry for the game, 西園ホノカ（にしぞの ほのか）. The normalized reading above preserves the character's published katakana given name. [Official store collection](https://store.t7s.jp/collections/nishizono-honoka) · [Dengeki Online, fifth-place entry](https://dengekionline.com/elem/000/000/954/954987/)

## Two corrections to preserved readings

| Reading and original locator | Correction | SHA-256 of the preserved reading |
| --- | --- | --- |
| [B0160, Result and entering boundary](../02%20Readings/T7S_B0160_DEEP_READING.md), line 31. Native family `200170`, chapter `301320`, episodes `612201701–03`. | Read “Saionji Honoka” as “Nishizono Honoka” in the identification of 西園ホノカ with `IDENTITY-0083` / `CHAR-0063`. | `7c85a85277f8ea8058de4599ef0619784bbee866ea6e9a14e60a1f781fe842e8` |
| [B0248, Character relations](../02%20Readings/T7S_B0248_DEEP_READING.md), line 1373. Event family `200410`, episodes `505018301–04`. | Read the opening “Saionji Honoka” as “Nishizono Honoka.” Honoka remains the actor in the account of filming, asking for support and making the announcement. | `7f8508efa9c26da0d95a433e2f5f6fddbd3a8e428557e88d6a23ba9c691c6103` |

These are retrospective corrections to the display name. B0160 remains the original receipt-bound legacy reading. B0248 retains the exact bytes cited by the SourceLock, claim, entity and story components and by discovery. The judgments about agency, the evidence locators and the original knowledge horizons still apply.

## Identity and compatibility

Resolve the legacy local handle in the front matter to the two local IDs above and the existing [global game subject](../../../characters/index/tokyo-7th-sisters.md#nishizono-honoka). Use the corrected display name in prose and the existing global subject ID for discovery. Treat the local handle as an opaque join key when reading or extending the same local route. This mapping also governs relationship endpoints, historical coverage decisions and SourceLock receipts. The erroneous surname has no standing as a spoken name or character alias.

The earliest recovered introduction is `ecf87b031` (B0084), where two coverage records and the identity/state ledger rows pair the local key with the literal 西園ホノカ. At `f2526010c`, the B0100–B0159 completion audit reconciled three B0157 coverage rows to that established key. Its description of the earlier token as mistaken applies only to the storage-key mismatch. B0160 (`b80f0c4a1`) and B0248 (`71ad048af`) later used the key's surname as prose. Git establishes this sequence; the original author's reason for the reading is unknown. The text has 西園; the extra 寺 in 西園寺 belongs to a different surname. [B0157 coverage decision, Fidelity and correction record](T7S_B0100_B0159_COMPLETION_AUDIT.md)

The November 7 discovery enrollment (`bcb9289ba`) already distinguished the project key from the Nishizono reading. The [solo-stage portfolio, entry 19](../02%20Readings/T7S_2034_SOLO_STAGE_MESSAGE_PORTFOLIO.md) also uses the correct Western-order name. Discovery retains one game subject and six evidence records. The identity correction adds no narrative material or reconstruction assessment.

## Extent of the legacy spelling

Counts below are individual matches in the tracked tree at `67330feea26b67529ffeb7f4137c4e80eb311662`. Component and reading numbers identify the physical files under their respective project headings.

| Artifact | Files and counts | Treatment |
| --- | --- | --- |
| Coverage and routing | Base shard 2, current 002–006 respectively 9, 20, 30, 3, 28 (92 total) | Stable subject joins, including B0157 current 003 lines 38–40. |
| SourceLock components | 004, 005, 006, 007, 008, 010, 012, 015 respectively 8, 6, 7, 5, 4, 3, 4, 1 (38 total) | Historical receipts and token reconciliation. |
| Sequential readings | B0160 and B0248 one display name each. B0186, B0199, B0213, B0232 one key each and B0244 three keys (9 total). | This erratum governs both names and identifies all seven keys. |
| Entity state and story/causal state | Entity components 001, 002, 003, 004, 005, 006, 009, 010, 011 respectively 2, 1, 8, 10, 1, 1, 5, 8, 2. Story/causal component 003 once (39 total). | Identity, state and relationship joins within manifest-bound ledgers. |
| Completion audit | B0100–B0159 once | Historical decision qualified above. |
| Discovery | Tokyo 7th Sisters registry partition once | Existing provenance note explicitly identifies the local token and gives the correct reading. |

The 180 matches in 33 files comprise two display errors and 178 key references. A further 108 matches in 25 files concern the *Watayuri* café role, including its discovery records and generated pages. The global index's Honoka link already uses the Nishizono anchor. The tracked audit found no Honoka filename or anchor needing migration, no reversed-order display error and no mistaken Japanese spelling of her name.
