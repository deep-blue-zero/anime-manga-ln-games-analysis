---
title: "Gakuen Idolmaster V2 - Source Identity and Dedup Ledger"
project: "Gakuen Idolmaster"
document_type: "persistent ledger"
version: "2.3"
source_lock: "GAKUMAS V2 Source Locks 1.0–1.3"
initialized: "2026-08-13"
last_updated: "2026-12-06 — Source Lock 1.3 text and typed availability routing; 2026-11-25 — Carbon character and claim write-through"
status: "seeded; cumulative"
---

# SOURCE IDENTITY AND DEDUP LEDGER

This is a cumulative V2 project ledger. It is initialized in Phase 0 and must be updated rather than recreated as later phases add evidence.

## Schema

| field | meaning |
| --- | --- |
| canonical_source_id |  |
| original_name |  |
| sorted_relative_path |  |
| category |  |
| bundle_aliases |  |
| message_count |  |
| checksum |  |
| dedup_status |  |
| notes |  |

## Seed entries

| seed_id | source_or_alias | Phase 0 action | status |
| --- | --- | --- | --- |
| EVENT001005-ALIAS | shared event 001-005 view | 25-source overlap with dedicated event bundle | DEDUP REQUIRED |
| PSTORY003-REVERSI-WORLD-FINAL | adv_pstory_003_reversi_world-explanation-final.txt | promote shared institutional alias; retain original path | UNIQUE SOURCE |
| TOWER001 | adv_tower-001.txt | promote institutional alias; retain original path | UNIQUE SOURCE |


## Source Lock 1.1 — transcript refresh, 2026-11-12

| canonical delta group | basis | identity disposition |
| --- | --- | --- |
| Source Lock 1.1 | [versioned source record](../01_CORPUS_AUDIT_AND_SOURCE_LOCK/GKM_SOURCE_REFRESH_20261112.md) and [195-row per-object delta](../01_CORPUS_AUDIT_AND_SOURCE_LOCK/GKM_SOURCE_DELTA_20261112.tsv) | 3,754 identical, 172 additions, 13 revised bytes, 10 moves and zero removals |
| Dear 010-01 aliases | same original name and SHA-256, versioned path changes in delta | one evidence object per original identity, with two valid archive locators |
| Dear 037-01 | [episode comparison](../03_SOURCE_FACING_READINGS/01_CHARACTER_CORE_READINGS/GKM_DEAR_EPILOGUES_AND_COMMON_ADV_REV86.md) | 13 distinct raw objects with shared structural template. Use each only in its D track and avoid treating template repeats as independent corroboration. |
| Kanae horizontal arc | 5 A1 rows under generic Dear location, all new unassigned bundle entries | [dedicated reading](../03_SOURCE_FACING_READINGS/01_CHARACTER_CORE_READINGS/06_KURAMOTO_CHINA/GKM_KANAE_CHINA_DEAR_000_READING.md) routes the 5 objects. Derivatives and bundle appearances add no identities. |
| `musics.txt` | pinned raw bytes in both revisions, 22,304 → 25,584 bytes | opaque resource, no musical claim inferred |

## Source Lock 1.2 — transcript refresh, 2026-11-15

| canonical delta group | basis | identity disposition |
| --- | --- | --- |
| Revision 88 | [Source Lock 1.2](../01_CORPUS_AUDIT_AND_SOURCE_LOCK/GKM_SOURCE_REFRESH_20261115.md) and [per-object delta](../01_CORPUS_AUDIT_AND_SOURCE_LOCK/GKM_SOURCE_DELTA_20261115.tsv) | 103 additional A1 objects, zero removed/modified/moved. 96 exact A2 derivations and seven message-free step files. All 3,949 earlier A1 and corresponding A2 objects retain identity and bytes. |
| Kanae A3 gap | 89 additions / 2,369 messages without a character-bundle assignment | A3 character map lacks `hkne`. Recover all objects from manifest and exact A1 paths. The seven support additions and seven common steps are separately bundled. |
| Horizontal and numbered Dear | H05 L630–650 → D001 L14–50, H03 L1038–1065 → D001 L211–256 and D008 L312–317 | Separate source objects that reprise one consultation and one speech. Interpret reuse and framing while counting each remembered event only once. The mirrored run and pinky-promise scenes are separate diegetic events with later repeated wording. |
| Produce and communicating variants | GKM-R88-02, GKM-R88-03 and GKM-R88-06 | Distinct source objects survive byte-based deduplication. Parallel examinations, opposite `Condition` outcomes, wrapper pairs and repeated opening/ending templates are related alternatives or modules. Distinct content hashes do not imply independent corroboration of one outcome. |

## Source-to-analysis audit corrections — 2026-11-15

Source anomalies and conventions surfaced by the source-to-analysis audit (GKM-SAA-291, with GKM-SAA-241, 213 and 270). Each was re-read in A1 on this date. None changes a source identity or count; each changes how an object may be cited. Locators resolve in the [locator ledger](GKM_PRIMARY_SOURCE_LOCATOR_LEDGER.md#source-to-analysis-audit-corrections--2026-11-15).

| anomaly | A1 object and lines | observation | handling | audit ID |
| --- | --- | --- | --- | --- |
| (a) duplicated title card | `adv_unit_01-01_05.txt` L13 (cf. `01-01_04` L75, `01-01_06` L21) | part 05 carries the title card `6話`, as does part 06; part 04 carries `4話` | chronology follows archive part order; the title card is not a sequence locator (`LOC-SAA-291A`) | GKM-SAA-291(a) |
| (b) name field on Misuzu-voiced lines | `adv_live_hmsz_001_start-03-01.txt` L1, L21–L24 | `name=佑芽` on two lines whose actor is `hmsz` and whose voice assets are `hmsz-01` and `hmsz-02`; the other Misuzu live lines read `name=美鈴` | probable copy error; attribute the murmur to Misuzu; AV-D confirmation pending (`LOC-SAA-241A`) | GKM-SAA-241, GKM-SAA-291(b) |
| (c) `hkne` voice stems in China's narration | `adv_pstory_003_kcna_selection-failure-01.txt` L92–L99 | the three `ナレーション` lines carry voice assets `hkne-001`..`003` under `actorId=kcna`, in a Source Lock 1.0 object | the asset stem is recorded; whether the voice is Kanae's is an AV question (Carbon candidate) (`LOC-SAA-291C`) | GKM-SAA-291(c), GKM-SAA-213 |
| (d) parenthesised Producer lines | corpus-wide, current A1 | 841 of 842 parenthesised `{user}` messages lack `isInner=true` | Producer interiority is marked typographically; parsers keyed on `isInner` miss it | GKM-SAA-291(d) |
| (e) festival dating tension | `adv_event_024_main-02.txt` L4; `adv_event_028_main-01.txt` L9, `-02` L155, `-03` L452 | E024 dates festival planning to late September (`――9月下旬。`); SL1.1 E028 places the culture festival "next week" while the September 100 Pro exam is still ahead | OPEN; recorded here as a source-level tension; the continuity disposition belongs to the continuity ledger (`LOC-SAA-291E`) | GKM-SAA-291(e), GKM-SAA-270 |

## Carbon character and claim write-through — 2026-11-25

| Prior route | Evidence and decision |
| --- | --- |
| `LOC-SAA-291C`, GKM-SAA-213/291(c), `PROP-0044/0284/0308` | **REVISE.** The earlier sound question is answered at the source-take level. On the complete retained P3 China failure, three Kanae-coded `hkne-001..003` takes match near 43.77, 50.77 and 55.02 s. The recorded nameplate and A1 name the role as narrator. The China actor behind an iris-out and the flanking China voice assets do not change that match. In-world identity and any quiet layer masked in the mix remain OPEN. [Scoped story and source tests](../05_AUDIOVISUAL_ANALYSIS/06_KURAMOTO_CHINA/GKM_CHINA_CARBON_AV_UPDATE_20261125.md) |
| `SRC-0168` · `PROP-0303` | **REJECT** as a canonical China-only or Hiro-free acting control. The 54.010 s vertical edited Short uses three characters, China, Hiro and Ume, with added music. [Current China package](../05_AUDIOVISUAL_ANALYSIS/06_KURAMOTO_CHINA/GKM_CHINA_CARBON_AV_UPDATE_20261125.md) |
| `SRC-0024` versus `SRC-0025` | **REVISE** recorded boundary. Choice 1 of the Sept 12 upload cannot be matched by clock alone to choice 2 of the Sept 21 upload. Exclude the redirect into ending footage as a dialogue witness. [Current Kotone timelines](../05_AUDIOVISUAL_ANALYSIS/03_FUJITA_KOTONE/GKM_KOTONE_CARBON_AV_UPDATE_20261125.md) |
| GKM-SAA-241 · RES-03 | **REVISE.** The recorded Misuzu-coded opening assets match the C-stage capture at about 3.08 and 5.18 s. The written messaging labels the character Ume, while the actor and voice assets identify Misuzu. The runtime speaker label remains OPEN. [Current Misuzu scope](../05_AUDIOVISUAL_ANALYSIS/11_HATAYA_MISUZU/GKM_MISUZU_CARBON_CHARACTER_RECONCILIATION_20261125.md) |

## Hiro’s distinct guard and person-answer keys — 2026-12-03

The existing public China joins 43/RA (Event 002-01), 37/A (support 2-0068 part 01) and 37/B (support 3-0088 part 03) match the same locked source object, format, original/child hash and guard for Hiro. Those three additions are answer-level joins. Support 2-0021 part 01 (37/C), 3-0050 part 03 (46/A), Event 006 part 04 (48/A), and support 3-0010 part 01 and 3-0016 part 02 (48/B–C) are five new public guards. Q484 uses the Q483 parent at a distinct part and interval. Neither a repeated participant, a source asset with an omitted actor field nor an alternative language stream alters the physical guard identity. [Exact identity and union](../05_AUDIOVISUAL_ANALYSIS/07_SHINOSAWA_HIRO/GKM_HIRO_GUARDED_RECORDING_INDEX_20261203.json)

## Source Lock 1.3 — identity, editions and aliases, 2026-12-05

The [revision93 declaration](../01_CORPUS_AUDIT_AND_SOURCE_LOCK/GKM_SOURCE_REFRESH_20261205.md), [31-object delta](../01_CORPUS_AUDIT_AND_SOURCE_LOCK/GKM_SOURCE_DELTA_20261205.tsv) and [integration receipt](../01_CORPUS_AUDIT_AND_SOURCE_LOCK/GKM_SOURCE_LOCK_13_INTEGRATION_RECEIPT_20261205.md) retain both source editions. The new A1 boundary is `38aa158b2709c0602d375b2dc3fc56f1ba8b887e`. Nothing below retargets an old recording or overwrites its source identity.

| canonical delta group | basis | identity disposition |
| --- | --- | --- |
| Revision93 versus88 | Exact original filenames, Git blobs, raw paths and archive hashes in the per-object delta | 21 additions, ten modified objects, 4,042 byte-identical objects; zero deletions or moves. Current total:4,073 raw objects /104,136 raw messages /104,117 A2 extracted messages. The same19 A2 omissions remain; these are different accounting surfaces, not nineteen missing new scripts. |
| GKM-R93-01 through07 | [Seven locator groups](GKM_PRIMARY_SOURCE_LOCATOR_LEDGER.md#source-lock-13--transcript-refresh-2026-12-05) | Seven retrieval groups partition21 added A1 objects /762 messages. Bundles, a generic introduction and a shared event title do not multiply source identities. The introduction's exact unit/member/event join remains OPEN. |
| GKM-R93-08A throughJ | [Inherited revision readback](../01_CORPUS_AUDIT_AND_SOURCE_LOCK/GKM_SOURCE_REVISION_READBACK_20261205.md) | Ten inherited objects /707 messages at each boundary, with nine changed message witnesses and one added presentation command. Both versions survive. Six orthographic changes and two removed honorifics are not new fictional events or newly heard words. Misuzu's named entrustment recipient is Ume; actual delivery is unverified. |
| Event031 sides and portrait compilation | [Event031 reading](../03_SOURCE_FACING_READINGS/02_STORY_EVENT_READINGS/GKM_EVENT_031_AND_REVISION_93_SUPPORTS_READING.md) and [typed AV intake](GKM_SOURCE_LOCK_13_AVAILABILITY_AND_REQUEST_ROUTING_20261206.md) | Mao's Producer/dorm parts01–03 and Tsubame's Producer/home parts04–06 retain distinct participant-conditioned premises. The portrait compilation overlaps the sides and has its own clock; it is not a third independent event. Exact alignment precedes playback transfer or passage counting. |
| Retained recording and lyric frontier | [74-object register](GKM_SOURCE_LOCK_13_AVAILABILITY_REGISTER_20261206.tsv) | 54 physical recordings and20 lyric TEXT files;4,145,979,801bytes. Roar's two retained encodes share one provider identity. Unbalance music editions occur in the ten revision93-related recordings and are referred to, not duplicated, in the music work groups. Physical hashes distinguish files, not independent performances. No new global SRC allocation or perceptual attendance is asserted. |

The ten revised scripts have no established exact revision93 recording in this intake. Existing Source Locks1.0–1.2 recordings and the frozen Manifest50 revision88 job retain their own editions. Presentation command `gkgt`, script actor/voice stems and sampled captions are not a measured runtime nameplate, heard identity or full playback.
