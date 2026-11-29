---
title: Love Live! Superstar!! — Audiovisual Evidence and Reconciliation Index
series: LLS
artifact_id: LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX
artifact_type: evidence_index
generation: V2.4
date: '2026-11-26'
status: active_provisional
scope: Inspection coverage, provenance, independent freezes and AV evidence retrieval
source_boundary: Existing V2 semantic corpus through S3E08; independent AV run LLS-V24-IND-AV-01 active through S1E02 (2/36 candidate units closed, draft_noncurrent)
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
mutable_in_place: true
---

# Love Live! Superstar!! — Audiovisual Evidence and Reconciliation Index

## Responsibility and initialization

This is the single cumulative route for V2.4 AV inspection receipts, source/clock mappings, independent freezes and source-locator/recurrence retrieval. Initialized before the independent run; **live V2.4 source-inspection receipts for `LLS-V24-IND-AV-01` are recorded below as candidate units close in the `draft_noncurrent` lane**. That absence says nothing about the evidence already preserved in the historical readings and five existing ledgers. Do not retrospectively invent worker identities, continuous-video coverage or observation timestamps for them.

The [current map](../01%20Source%20Lock%20and%20Inventory/LLS_CURRENT_STATE_AND_CORPUS_MAP.md) owns current operational state. The [execution plan](../07%20Audits%20and%20Manifests/LLS_V2_4_AV_EXECUTION_PLAN.md), [companion method](../00%20Frameworks/LoveLiveSuperstar_Continuous_AV_Companion_Method_V2.md) and [reconciliation profile](../00%20Frameworks/LoveLiveSuperstar_AV_Reconciliation_Profile_V2.md) govern the work. The [claim-revision ledger](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER.md) owns accepted formulations and transition history; this index points to them. The five existing ledgers remain the cumulative interpretive homes.

An index receipt certifies only the documented inspection/process fact. An independent candidate's observations do not become current narrative findings by being indexed. Keep its `draft_noncurrent` identity and distinguish run-local acceptance from cross-run integration.

## 1. Run and unit receipts

Append a row only for an actual artifact or inspection transaction. The complete source/worker record lives with the corresponding unit, so repeated shared profiles may be linked by immutable identity rather than copied. New rows cannot overwrite earlier freezes.

| Run / unit | Actual source and profile reference | Principal coverage | Independent specialist / critic references | Observation-freeze and exposure record | Required gaps | Unit receipt / authority | Claim transitions / write-through |
|---|---|---|---|---|---|---|---|
| `LLS-V24-IND-AV-01` / `PREFLIGHT_S1E01_PROBE` | S1E01 dual-audio BD MKV (`343,250,222` B, SHA-256 `17aebd29...`, `1423.126` s) matched to `LLS_s01e01_screenshots.zip` (`fc0efe0e...`) + `subtitles/S01E01.ja.corrected.ass` (`25e843be...`); clean MP4 probe `00:00:18.000–00:00:45.000` (`742592da...`, Japanese Stream `#2` `0:a:1` 48 kHz AAC only, English dub/subtitles excluded; observed `1.0 fps` video + continuous audio; 1080p frame anchors verified for full horizontal width and subsecond cuts) | Principal (`856b0b4d`, Carbon inherited; requested Neon/Extra, subagent effort unexposed) verified `CONTINUOUS_AV` audible/visible J-cut timing (`00:00:37.2–00:00:39.2`), private output SHA-256 `ae73c958...` (`2026-11-29T19:15:39Z`) | `spec_music` (`e5076b43`, `87e73061...`, `19:16:36Z`); `spec_voice` (`2e3cad1f`, `5c34252d...`, `19:16:52Z`); `spec_visual` (`23ad29a1`, `643519d8...`, `19:20:35Z`); `spec_sound` (`68fd997a`, `464427c3...`, `19:17:54Z`, `AM` 50 ms RMS verified); `spec_jpn_char` (`cd2d3598`, `8c39dda2...`, `19:18:11Z`); `critic` (`4db46204`, Carbon/High parent picker, `a0d89680...`, `19:16:10Z`) | All 7 private probe receipts written and read-back verified in isolated worker directories before full-episode release (`blind_order_achieved: true`; no repository, legacy V2, or English translation exposure) | Completed in `S1E01` unit row below | Preflight & activation receipt (`ACTIVE`) | None (`draft_noncurrent` independent lane; five V2 ledgers untouched) |
| `LLS-V24-IND-AV-01` / `S1E01` | S1E01 BD MKV (`17aebd29...`, Stream `#2` `jpn` 48 kHz AAC, subtitles off) segmented into 6 overlapping clean 720p MP4s (`seg01`–`seg06`, `0.000–1423.126` s, 7 anchors verified, `0.00` s drift) + `S01E01.ja.corrected.ass` (`25e843be...`, 408 events) + `s01e01.complete-audio.mp3` (`67abe604...`) + 832 clean 1080p frames; future preview `00:23:35.998+` isolated as paratext | Whole-episode ordered `CONTINUOUS_AV` + `STILL_IMAGE`/`TEXT`/`AM` (`COMPLETE_FOR_DECLARED_SCOPE`); blind freeze `9fe65f03...` (`19:52:50Z`, `95,048` B); Phase 2 `4c8299bf...` (`20:15:08Z`); Phase 3 final `71c68a92...` (`20:40:49Z`, `155,037` B) | `spec_music` (`e7c851d1...`, `19:51:55Z`, `54,750` B); `spec_voice` (`4d343cb2...`, `19:42:47Z`, `69,679` B); `spec_visual` (`6a8a06f2...`, `19:49:09Z`, `85,736` B); `spec_sound` (`c61495d7...`, `19:44:58Z`, `49,051` B); `spec_jpn_char` (`4ae69657...`, `19:45:58Z`, `55,090` B); `critic` blind `cb4ebb2a...` (`19:40:51Z`, `40,655` B) + Phase 2 check `92cbc5d8...` (`20:26:06Z`, `35,031` B) | All 7 Phase-1 blind freezes (`450,009` B total) verified on disk prior to cross-worker sharing (`blind_order_achieved: true`; zero legacy/repo/English exposure) | None for `S1E01` (`COMPLETE_FOR_DECLARED_SCOPE`); 5 prospective `SP` obligations tracked for `S1E02+` | [LLS_S1E01_INDEPENDENT_AV_DEEP_READING_V2_4.md](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S1E01_INDEPENDENT_AV_DEEP_READING_V2_4.md) (`draft_noncurrent`, `5948fc86...`) | Candidate deltas retained in unit Sec. 10; five V2 ledgers untouched prior to full-run freeze |
| `LLS-V24-IND-AV-01` / `S1E02` | S1E02 BD MKV (`391,116,114` B, SHA-256 `bbe3fa2f...`, `1422.101` s, Stream `#2` `jpn` 48 kHz AAC, subtitles off) segmented into 6 overlapping clean 720p MP4s (`seg01`–`seg06`, `0.000–1422.101` s, 4 anchors verified, `0.000` ms lag) + `S01E02.ja.corrected.ass` (`f1d060c0...`, 441 events) + `s01e02.complete-audio.mp3` (`37a8c7e7...`) + 836 clean 1080p frames; future preview `00:23:34.997+` isolated as paratext | Whole-episode ordered `CONTINUOUS_AV` + `STILL_IMAGE`/`TEXT`/`AM` (`COMPLETE_FOR_DECLARED_SCOPE`); Principal (`37e09820`) blind freeze `87e46190...` (`2026-11-29T21:17:09Z`, `104,878` B); Phase 2 `0df3808c...` (`2026-11-29T21:32:20Z`); Phase 3 final `78f87172...` (`2026-11-29T22:01:24Z`, `138,624` B) | `spec_music` (`bb2bc785`, `f5270e3d...`, `61,335` B); `spec_voice` (`3604d62e`, `5a16287f...`, `62,058` B); `spec_visual` (`e5015ed2`, `b29c02a9...`, `60,262` B); `spec_sound` (`79544525`, `71c4cade...`, `51,121` B); `spec_jpn_char` (`77f309fb`, `721ac95e...`, `44,177` B); `critic` (`36e2d95d`) blind `41996e40...` (`28,582` B) + Phase 2 check `87a6f7b9...` (`22,810` B) | All 7 Phase-1 blind freezes (`412,413` B total) verified on disk prior to cross-worker sharing (`blind_order_achieved: true`; zero legacy/repo/English exposure) | None for `S1E02` (`COMPLETE_FOR_DECLARED_SCOPE`); `Track 1` full vocal & Yoyogi stage test tracked as `SP` for `S1E03+` | [LLS_S1E02_INDEPENDENT_AV_DEEP_READING_V2_4.md](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S1E02_INDEPENDENT_AV_DEEP_READING_V2_4.md) (`draft_noncurrent`, `8549dff1...`) | Candidate deltas retained in unit Ch. 8; five V2 ledgers untouched prior to full-run freeze |

Each linked unit record must preserve the following responsibilities:

| Record | Required contents |
|---|---|
| Assignment | Stable run/unit IDs, actual instruction/scope, source edition/language, permitted and actual exposure frontiers, responsibility and stopping boundary |
| Evidence object | Source/bundle and continuous-derivative identities; bytes/hash where accessible; duration/streams/track; transformations; public-safe route back to governed evidence |
| Clock | Citation reference, audio/frame/clip offsets, calibration anchors distributed across the assigned scope, drift and achieved precision; normally three anchors for a full episode |
| Worker | Actual separate-context identity and role, source intervals, transport/processing/inspection/persistence probe, capability result and limitation; requested versus observed settings |
| Coverage | Per channel and interval: requirement, actual inspection state, gaps and what claims remain possible; whole-unit coverage only for a principal who actually completed it |
| Independence | Neutral packet version, actual messages/files seen, source-first observation log, freeze timestamp/hash, release timing, blind-order result and exceptions |
| Evidence | Material observations, locators, evidence labels, reported/anchored status, focused re-view, corroboration, alternatives and inferential limits |
| Acceptance | Critic's diagnostic inspection, challenges and dispositions, retained counterexamples, named-subject/reference check, required remaining debt and accurate bounded completion |
| Persistence | Actual output identities and readback, candidate deltas or accepted ledger write-through, verified run high-water mark and next operation; private paths/payloads excluded |

For channel coverage, preserve the live [handoff contract](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md)'s independent fields for requirement and inspection state; do not collapse REQUIRED into an authority label. Mark unavailable or partial channels and missing intervals explicitly. `UNKNOWN` sampling does not certify a fast movement, edit or precise sound–image alignment.

### Worker record template

The following is an unfilled record specification, not an execution receipt. Populate observed facts when the run actually occurs; unexposed settings stay null with a reason.

```yaml
participant_id: <actual context identifier>
analytical_role: <assigned responsibility>
source_scope: <object and intervals actually inspected>
permitted_frontier: <authorized unit boundary>
actual_exposure: <source, prior analysis, messages and files actually seen>
product_surface: <observed surface>
model_label_requested: null
reasoning_control_requested: null
model_label_observed: null
model_id_observed: null
reasoning_control_observed: null
configuration_basis: UNKNOWN
observation_basis: <runtime or roster evidence; not a prompt or self-description>
continuous_av_inspection: UNVERIFIED
audio_content_inspection: UNVERIFIED
capability_probe_ref: <actual source-local probe and outcome>
effective_visual_sampling: UNKNOWN
clock_profile_ref: <verified calibration record>
observation_freeze_ref: <actual artifact, timestamp and digest>
blind_order_achieved: <true or false after inspecting actual ordering>
exposure_exceptions: <actual disclosures, or verified none>
```

Observed model metadata is provenance, not a claim that one model authored every contribution or that a provider guarantees the same capability for every worker. A model switch inside a contaminated context does not restore independence.

## 2. Observation and event locator routes

Keep detailed observations with their frozen unit records; index the retrievable routes here when useful across episodes. Suggested new IDs are `LLS-AV-<run>-<episode>-O###` and queue IDs `LLS-AV-<run>-<episode>-Q###`. Reuse existing musical event IDs and historical claim references rather than renaming them.

| Evidence / queue ID | Episode and calibrated interval | Cue / frame / shot anchor | Channel and evidence label | Frozen observation artifact | Re-view / corroboration / resolution | Claim or cumulative home |
|---|---|---|---|---|---|---|
| `LLS-AV-IND01-S01E01-O001` | `S1E01` `00:00:06.570–00:00:35.400` & `00:04:23.160–00:04:56.800` | `CUE-0001`, `CUE-0062`, `Frame 000017`, `000238` | `CONTINUOUS_AV` + `STILL_IMAGE` + `TEXT` (`AF`, `MF`, `JT`, `SUBTITLE_DIVERGENCE_SUSPECTED`) | [LLS_S1E01_INDEPENDENT_AV_DEEP_READING_V2_4.md](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S1E01_INDEPENDENT_AV_DEEP_READING_V2_4.md) Sec. 5.2(1), 6.4 | `ANCHORED`: `spec_music` + `principal` re-view confirmed sung conditional `悲しい時なら` vs ASS `悲しい時なんだ` & 1st-fret capo `F major` | Candidate `S01E01-MD-01` (`draft_noncurrent`) |
| `LLS-AV-IND01-S01E01-O018` | `S1E01` `00:10:56.500–00:11:56.810` | `CUE-0190`–`0205`, `Frame 000476`, `000591` | `CONTINUOUS_AV` + `STILL_IMAGE` + `AM` (`AF`, `PF`, `MF`, `AM`) | [LLS_S1E01_INDEPENDENT_AV_DEEP_READING_V2_4.md](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S1E01_INDEPENDENT_AV_DEEP_READING_V2_4.md) Sec. 4.1, 4.3, 6.1 | `ANCHORED`: 60.3 s scoreless confrontation; Ren right-arm detachable armband (`000476`) & `あなた`/`この生徒` switch (`CUE-0174–0175`) verified | Candidate Sec. 4, 7, 10 (`draft_noncurrent`) |
| `LLS-AV-IND01-S01E01-O031` | `S1E01` `00:19:32.671–00:20:08.000` | `CUE-0353`–`0357`, `Frame 000977`, `000994`, `001002` | `CONTINUOUS_AV` + `STILL_IMAGE` + `AM` (`AF`, `MF`, `AM`, `FR`) | [LLS_S1E01_INDEPENDENT_AV_DEEP_READING_V2_4.md](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S1E01_INDEPENDENT_AV_DEEP_READING_V2_4.md) Sec. 4.4, 6.1 | `ANCHORED`: Scene 14 silent headphones (`-31.85 dBFS` scene mean), ~2 s standstill (`-78.25 dBFS`), right-hand headphone removal (`001002`) | Candidate Sec. 4.4, 10.2 (`draft_noncurrent`) |
| `LLS-AV-IND01-S01E01-O034` | `S1E01` `00:20:25.000–00:23:34.640` | `CUE-0368`–`0399`, `Frame 001056`–`001058`, `001179`, `001182`, `001238`, `001240` | `CONTINUOUS_AV` + `STILL_IMAGE` + `AM` (`AF`, `PF`, `MF`, `AM`, `FR`) | [LLS_S1E01_INDEPENDENT_AV_DEEP_READING_V2_4.md](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S1E01_INDEPENDENT_AV_DEEP_READING_V2_4.md) Sec. 5.2(4), 6.2 | `ANCHORED`: `21:05.82` shout+vocal overlap (`Peak -1.99 dBFS`), `21:07.266` whip-pan non-diegetic liftoff, `22:29` Harajuku street return (Keke holding Kanon's backpack `001179`/`001240`, BGM-zero crowd applause `-19.78 dBFS`) | Candidate `S01E01-MD-04` (`draft_noncurrent`) |
| `LLS-AV-IND01-S01E02-O012` | `S1E02` `00:09:43.800–00:12:05.000` | `CUE-0211`–`0267`, `Frame 000531`, `000557`, `000562`, `000619` | `CONTINUOUS_AV` + `STILL_IMAGE` + `AM` (`AF`, `PF`, `JT`, `AM`, `SI`) | [LLS_S1E02_INDEPENDENT_AV_DEEP_READING_V2_4.md](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S1E02_INDEPENDENT_AV_DEEP_READING_V2_4.md) Ch. 2.3(6), 4.2, 6 | `ANCHORED`: `141.2` s scoreless span; Ren `-8.55 dB` / `-156 Hz` vocal collapse (`CUE-0231`) + Headmistress public-pride endorsement (`CUE-0234`) + Chisato un-subtitled `12:03` voiced sigh (`-41.08 dBFS`) | Candidate `CLM-06`, `CLM-07` (`draft_noncurrent`) |
| `LLS-AV-IND01-S01E02-O021` | `S1E02` `00:17:08.600–00:17:27.900` | `CUE-0359`–`0371`, `Frame 000885`, `000887`, `000890` | `CONTINUOUS_AV` + `STILL_IMAGE` + `AM` (`AF`, `MF`, `PF`, `AM`, `FR`, `SI`) | [LLS_S1E02_INDEPENDENT_AV_DEEP_READING_V2_4.md](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S1E02_INDEPENDENT_AV_DEEP_READING_V2_4.md) Ch. 3.2(4), 4.1, 4.5 | `ANCHORED`: Un-subtitled `Track 1 / no name` shared via white headphones in virtually mono mix (`Side RMS -104.30 dBFS`, interior `-107.09 dBFS`), legitimating Chisato's 1st-place choreography contract | Candidate `MUS-19`, `CLM-10` (`draft_noncurrent`) |
| `LLS-AV-IND01-S01E02-O024` | `S1E02` `00:18:20.000–00:18:50.000` | `CUE-0385`, `Frame 000950`, `000965`, `000967`, `000974` | `CONTINUOUS_AV` + `STILL_IMAGE` + `AM` (`AF`, `MF`, `JT`, `AM`, `FR`, `SI`, `IT`, `SUBTITLE_DIVERGENCE_SUSPECTED`) | [LLS_S1E02_INDEPENDENT_AV_DEEP_READING_V2_4.md](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S1E02_INDEPENDENT_AV_DEEP_READING_V2_4.md) Ch. 2.6, 3.2(5), 5.5 | `ANCHORED`: Un-subtitled `Eb major` Music Course female choir triggers Kanon's `もう1セット！` and bridges across `18:39.660` (`-16.51 dB` RMS, `>3 kHz` `-35.5 dB`) into Ren closing strawberry-stickered PC (`000974`) | Candidate `MUS-21`, `CLM-11` (`draft_noncurrent`) |
| `LLS-AV-IND01-S01E02-O028` | `S1E02` `00:19:03.800–00:23:34.200` | `CUE-0388`–`0436`, `Frame 001023`, `001045`, `001135`, `001144`, `001155`, `001218` | `CONTINUOUS_AV` + `STILL_IMAGE` + `AM` (`AF`, `MF`, `PF`, `AM`, `FR`, `SI`, `IT`) | [LLS_S1E02_INDEPENDENT_AV_DEEP_READING_V2_4.md](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S1E02_INDEPENDENT_AV_DEEP_READING_V2_4.md) Ch. 2.6–2.7, 3.2(4)(6), 7.3 | `ANCHORED`: Open-nut `G major` royal-road composition (`D4` pedal, `C#` absent) completed by single `Cadd9` chord (`19:53.4`); footbridge right fist + live breath (`22:12.3`) cuts into solo ED (`E -> G major` at `22:56.9`) | Candidate `MUS-22`, `MUS-24`, `CLM-12` (`draft_noncurrent`) |

For musical events, link the existing [musical-dramaturgy ledger](LLS_MUSICAL_DRAMATURGY_LEDGER.md) when accepted. The observation packet may segment vocal handoffs, lyric perspective, staging, listener position and diegetic changes independently of musical form; a segment ID alone does not establish a verse or bridge.

## 3. Score, sound and visual-motion recurrence routes

This section supplies a retrieval home for recurring score, ambience, sound bridges, visual motion and acting patterns that would otherwise be scattered. It does not duplicate the song-event history or the character voice ledger. Add a record when at least two inspected occurrences support comparison inside the authorized frontier, or explicitly mark a first occurrence as a candidate awaiting comparison.

| Recurrence ID / provisional description | Inspected occurrences and locators | Match or transformation basis | Changed context / function | Counterexample or competing explanation | Evidence status / frontier | Argument home |
|---|---|---|---|---|---|---|
| `LLS-AV-IND01-REC-001` — White over-ear headphones acoustic/agency arc | `S1E01` Scene 02–04, 10, 14–15 (`001002`); `S1E02` Scene 01c (unworn commute), Scene 05a (`000828` bedroom monitor), Scene 06a (`000887–000890` shared `Track 1` on Chisato's ears) | Same white headphone prop + `AM` bleed (`-64.48 dBFS` in `S1E01`) -> silent wearing (`-31.85 dBFS`) -> manual removal -> virtually mono interpersonal playback (`Side RMS -104.30 dBFS` in `S1E02`) | Completes 180-degree inversion from external-world defensive shield (`S1E01`) to private composition monitor and creative sharing bridge (`S1E02`) | Shared only with trusted childhood friend Chisato so far; Keke & public audience have not yet heard `Track 1` | `ANCHORED` across `S1E01–S1E02` (`draft_noncurrent`) | Candidate `S1E01` Sec. 4.4; `S1E02` Ch. 3.2(4), 8.2(C) |
| `LLS-AV-IND01-REC-002` — Reverse over-the-shoulder performer-to-audience geometry & `Eb major` stage piano | `S1E01` Scene 01 (`01:04.6`, `000033`, `ME-03` `Eb`), Scene 09 (`13:40.6`, `000674`, `ME-13` `Eb`), Scene 17 (`23:23.9`, `001238`) | Identical rear-Kanon OTS framing; `Eb major` solo hall piano across both failure flashbacks | Elevated dark silhouette judges/crowd -> eye-level sunlit smiling pedestrians + Keke holding backpack (`001240`) | Street setting lacks institutional/exam stakes (`IT-Rival-A`) | `ANCHORED` within `S1E01` (`draft_noncurrent`) | Candidate `S1E01` Sec. 5.2(2), 6.2 |
| `LLS-AV-IND01-REC-003` — Yuigaoka institutional `Eb major` tonal counterpoint | `S1E01` Scene 01 (`ME-03`) & Scene 09 (`ME-13`) hall exam/choir piano (`Eb major`); `S1E02` Scene 07–08a (`18:20.0–18:49.6`, `MUS-21`) upper-floor Music Course female choir (`Eb major`) | Shared `Eb major` institutional classical tonality verified via chroma/STFT + architectural low-pass bridge (`-39.76 -> -56.27 dBFS`, `>3 kHz` `-35.5 dB`) | In `S1E01`, `Eb major` triggers vocal freeze; in `S1E02`, hearing Music Course choir practice spurs Kanon's voluntary `'よし もう1セット！'` while bridging to Ren's solitary council room | Authorial tonal counterpoint (`FR`/`IT`) kept distinct from Kanon's in-world psychological trigger (`AF`/`SI`) | `ANCHORED` across `S1E01–S1E02` (`draft_noncurrent`) | Candidate `S1E02` Ch. 3.2(5), 8.2(C) |
| `LLS-AV-IND01-REC-004` — Keke peak-sincerity `デス/マス` copula drop | `S1E01` Scene 13 (`18:30–19:25`, `諦めないって約束シマス` context & bare-verb pleas); `S1E02` Scene 02c (`CUE-0114`/`0117` `とっても優しい` / `始めたい`) & Scene 12 (`CUE-0417` `歌っているところが見たい`) | Systematic morphological drop of L2 polite `デス/マス` to bare predicate at peak emotional vulnerability/plea, immediately re-landing on `デス` afterward | Consistently marks moments where Keke's earnest plea bypasses comedic L2 stylization and directly moves Kanon's resolve | Contrasts with Keke's L1 Mandarin leakage under physical exhaustion (`真的〜`, `謝謝…`) | `ANCHORED` across `S1E01–S1E02` (`draft_noncurrent`) | Candidate `S1E02` Ch. 5.1(2), 8.2(C) |

## 4. Reconciliation receipts

After actual adjudication, append the full transition distribution, including PRESERVE and OPEN, with a link to the owning claim records. Keep new findings distinct from changes to existing claims. Do not update accepted ledgers before the independent comparison barrier.

| Run / episode or tranche | Observation and adjudication packet references | PRESERVE / STRENGTHEN / REVISE / DOWNGRADE / REJECT / OPEN | New findings accepted | Disputes / verification routes | Required items unresolved | Accepted write-through and readback |
|---|---|---|---|---|---|---|

No reconciliation receipts yet. A disputed load-bearing report remains provisional; one bounded return and, if necessary, one independent verification route follow the profile. Continued disagreement remains OPEN. The integrator records what the uncertainty prevents rather than claiming whole-unit AV completion.

## 5. Maintenance boundary

Only the named repository record owner maintains this index. During the independent phase this is the repository-aware coordinator, separate from the fresh principal who owns only candidate readings and run-local deltas; after the scoped freeze it may be the designated current-corpus integrator. Specialists write distinct assigned contributions. Preserve frozen observation bytes and append post-exposure additions separately. Current route rows may be corrected from verified source records, with the correction recoverable; do not manufacture retrospective dates or inspection. When an independently frozen candidate is promoted, link its acceptance and update the correct canonical home without deleting the original independent record.

Initialization is infrastructure, not completion. The archive's existing source locks, readings, checkpoints, music entries and four character ledgers remain unchanged.
