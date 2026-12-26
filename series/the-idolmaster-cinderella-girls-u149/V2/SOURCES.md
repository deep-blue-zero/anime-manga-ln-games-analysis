---
title: "U149 V2 — Source map and common lock contract"
artifact_id: U149_V2_SOURCES
artifact_type: source_inventory
series: the-idolmaster-cinderella-girls-u149
generation: V2
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
source_boundary: "No V2 admissions. Prospective scope E01–E12 and separate OVA."
canonical_home: series/the-idolmaster-cinderella-girls-u149/V2/SOURCES.md
recommended_reasoning_class: BOUNDED_STANDARD
---
# U149 V2 — Source map and common lock contract

## What was verified on 2026-12-20

[INVENTORY.tsv](INVENTORY.tsv) is the ordered candidate manifest. Use E01 through E12, then OVA. It records byte retrieval and technical reconnaissance only. No narrative inspection, decode integrity pass, alignment by ear, comparable harness delivery, source lock or admission has occurred. CPU hashing, header reads and timestamp parsing are I/O work with no video decoding.

The canonical Drive evidence root identified by AGENT_ROUTING Section 4.1 and its 01_SERIES_AND_EVIDENCE_INVENTORY document yielded no identified U149 anime source route. A title and archive-name search found no confirmed source payload. No claim of exhaustive absence or Drive/local equivalence. The similarly named analytical folder is outside the evidence root. Do not use the mobile collection.

Resolve local originals through the owner's Anime Storage library and the extraction category `Anime and donghua/THE_IDOLM@STER_CINDERELLA_GIRLS_U149/`. Match `key` to `item_slug` in these relative files, pinning their SHA-256. Never distribute a library browser or unfiltered manifests.

| Manifest | SHA-256 | Provenance |
|---|---|---|
| `prepared_inputs/00_metadata/manifest.json` | `cdb356bf6e3d7265a214d7fc055dd01357b5823d085caf2d694d3626263fce28` | Original MKV by `source_path` and external JPSC ASS by `subtitle_source.path` |
| `00_metadata/manifest.json` | `47cef40425128fe578ae4fbc0c47f8d6903c7f720f59209538c017db73a3684e` | Pipeline input was a prepared softsub with Japanese filtered ASS, then extraction and derivatives |

Old extraction paths name the former Anime category. Resolve by relative suffix plus digest. Both softsub directories lacked the referenced intermediates at survey. Do not assert an unbroken remux chain. Thirteen analysis-hardsub MKVs were listed, unselected and unqualified. Avoid baked text obscuring performance. Alternate releases, JPTC sidecars, CDs, scans, SPs, creditless cuts, previews outside the selected files, commentary, other anime, manga, games and creator material are excluded. Any extension requires a separate decision.

### Edition and streams

The selected Nekomoe kissaten & VCB-Studio Ma10p_1080p encode uses [01] through [12] and [OVA] file labels. All 13 MKV byte sizes matched the prepared manifest. SHA-256 was computed over entire files. ffprobe identified the following common absolute stream indices, all starting at zero on a 1/1000 time base. Duration is the container extent rounded to ms. Check actual stream endpoints before closing coverage.

- `V0` HEVC 1920×1080 yuv420p10le, reported average 24000/1001 fps.
- `A1` Japanese Main Audio FLAC, 48 kHz, two channels. Select explicitly.
- `C2` additional Japanese Audio Commentary AAC, 48 kHz, two channels on E03, E05, E08 and E12 only. Exclude before delivery.

The [official volume 4 listing](https://idolmaster-official.jp/cinderellagirls/u149_anime/bd/bd_04.html) separates the two new animation pieces from TV E10–E12. [Release notice](https://prtimes.jp/main/html/rd/p/000001003.000051316.html) places the disc on 25 October 2023. Bibliographic identification only. The single 1,535,995 ms OVA candidate has chapter starts at 0, 15015, 105022, 687020, 762011 and 1469009 ms. Verify completeness and part boundaries against the actual program at its frontier before accepting OVA. Index both pieces within one file clock. No chapter marker proves a narrative break. Post-TV inspection order implies no story date, TV episode number or retroactive knowledge.

### Text and derivative checks

For each key the table hashes the external JPSC, `01_subtitles/analysis_ass/<key>.analysis.ass`, `03_ai_analysis/ISCGU149_<key>_screenshots.zip` and `03_ai_analysis/audio/<key>.complete-audio.mp3`. ZIP entries count central-directory records. No CRC, internal identity, audio delay or bundle completeness claim. Treat as candidate partial episode derivatives until bundle specification Section 5 identity, timestamped frames and manifest, text/dialogue mapping, full audio, synchronization and provenance checks pass. Record contact sheets, shot indexes, sampling/deduplication, omissions and repeated OP/ED handling. Inspect repeated material in every original.

Each ASS count covers Dialogue events in file order, including coincident events. First/last are minimum start and maximum end in ms. Clock hash is SHA-256 of compact UTF-8 JSON `[[start_ms,end_ms],…]` in that order without spaces or trailing newline. Every filtered pair occurs in the corresponding sidecar with sufficient multiplicity. Large count differences preclude transferring cue ordinals. Map by file hash, 1-based event ordinal, start/end and duplicate occurrence, resolving collision by later authorized text and audible context. Timing inclusion cannot verify wording, speaker, completeness, Japanese accuracy or lip sync. Treat JPSC as a translation-bearing candidate and the filtered Japanese label as metadata. Never back-translate.

### Jimaku caption candidates

Retrieved 28 Japanese SRTs on 2026-12-20 from [TV entry 1606](https://jimaku.cc/entry/1606) and [OVA entry 5685](https://jimaku.cc/entry/5685). Look under the local title's `01_subtitles/jimaku_srt/` by release and `<unit>.ja.srt`. Its private `inventory.json` records source URLs, filenames, sizes, SHA-256, clock hashes, endpoints, prefix counts and checks. Original bytes matched listing sizes and local hash readback. UTF-8 cue structures parsed. TX E01–02 and Koi-Raws E12 are alternatives. Recap 07.5 is outside scope and was excluded.

The two complete TV sets each yield 513 of 4,200 cues with a short bracketed line prefix followed by text, 446 with a prefix repeated within the file. These can include sounds and miss standalone labels. A broader parenthesis check including standalone labels found 655 matching cues per TV set. All 12 TV cue-body hashes matched across NanakoRaws and SubsPlease after removing numbering and timing and normalizing line endings. Treat them as one textual witness with alternative timing. No speaker names or wording verified. The sole OVA SRT has 368 cues and zero such prefixes. Do not infer identity from the prior turn, treat matching tag counts as independent corroboration or assume release clocks align. NanakoRaws E12 ends at 1,441,999 ms, beyond the selected master. Match each track locally with multiple anchors and test for broadcast breaks. Keep source ordinals, unresolved matches, tags and audible identifications distinct. Mask advance identity disclosures. Admit only the same checked layer to both runs. The two TV columns and OVA row below identify retrieval candidates, without choosing a track.

| Unit | NanakoRaws or OVA Nekomoe-BDRip SHA-256 | SubsPlease SHA-256 |
|---|---|---|
| E01 | dd0f3371b00a9f85bd4fe21c447b22b986f54e770340d7201d69cb3713d6b1ae | 54c3316968f89abab04d1f7ec23d2a09a22789f298efd1bd1758aa2305c10e81 |
| E02 | ea77e268cdc0c13b7fefcb7d77f03dd83f408112ad8deda170ef207707ac99d8 | aebf7704b500c144280a6a5bde514f153d0a33b1b2118137034eac1f240648b8 |
| E03 | 0c85ce9c9f5d7f25b60f0b43248176e581114ae8d2b8d6514fd9b9e1dea97267 | 0b33d696f1c3c7dca172a5b869ab010655f9812da71cd74e6ddc4688d855a969 |
| E04 | adc3f41aedaf53e1b35c2190c765be1c5e71ebeb35ecda711a24f2fdb82410ea | 53ac08d33b16eb4c451325220dabe0e2583cb21103d7304774c627d34ba7e32d |
| E05 | de48d7fc64f829435e4f3df097a92c473278f059326e597579445b9839927393 | 454e10b9d5eb9b63c3b2d2985c2fbf696630dab49c34953023a37e8151537849 |
| E06 | 32a471077afa3693f3893a64d9c71c49d14553f711b325244efb3f562c66e91f | 71fe802c3d24acfcf893e9eddc913c0574efbd93696f2fbaee916a8e9639bd12 |
| E07 | 2ada216abe997ac05dec61adbd7bd778c588d49efec302a50456d3c70caf952c | 8081edb5d3382d12bbd670ae1a3c8ba82101d2e0436a5d9c46dd1335911b340f |
| E08 | 9d03fd45ea475f1351f92230c6480dc414042132c3d7e1d8b3e55e3acc58e006 | 3485c99519379c2ec35c96f6cb43f6ca6327cd58b0929d50fabe5430b810d7d4 |
| E09 | 93f609c351b7bf5ab820b5cf95cd445d13930a9be31f6ffec1c3492ec46ec380 | 9803dc4efdf2f09371f51db437aa14cd7511c2ff1737627b7824dfbdf61e08fa |
| E10 | 812a07351479c8ff21578b0a7f9981fe251c67ade5afae6b68323993debd5b37 | d285b53efbfd329ed31748f7192a22d1bee40ea925a7177fb6713cdc96e8b708 |
| E11 | 291b0a566b1e7c31d21a4f4ec1c68e643f4b69ca963d43c2ea4089a90e9d25ee | ef9047195af37b531c4c34c926f6ae59b22084b1b9aa1a7c50584b0e00144556 |
| E12 | 449f56b5466b4e7fe69d3013f2337548d4ec4e22e8c17852b076da1574ae566d | 15a56f8447b719c3f072e4a5fd12e47db02f7a2593f63f949329016e9fb23835 |
| OVA | 8966258fe1d69294fe461e83a859c7ccb7b320ca20d7d20e82dbdd24a9115754 | Unavailable |

## Binding the common source

1. The custodian maintains one versioned, read-only `lock/<revision>/manifest.tsv` in the private evidence plane. Adopt the inventory columns and add lock ID, manifest digest reference, edition confirmation, stream endpoints, selected tracks, disclosure exclusions, object revision, integrity check and exceptions, retrieval route, verifier, UTC, approval reference and per-unit state. Sign off a separately hashed snapshot. Carry the same digest to both witnesses. Record availability, successful byte retrieval, technical integrity, approved lock and narrative admission as independent dated decisions. No admission by listing or hashing.
2. Rehash on delivery, test demux/decode continuity, truncation, layout, color and synchronization. For derivatives record parent and child SHA-256, transformation, settings, crop/overlay, rate and audio changes, seams, dropped/duplicated samples and reproducible child-to-master mappings. Verify no content loss against the original and equal required detail in both environments. A shorter transcode or mismatching edition needs explicit resolution. Never silently substitute.
3. Use `U149/<unit>/<master SHA-256>/V0+A1@[start_ms,end_ms)` with presentation timestamps from program zero. Append part, scene, stream or frame PTS and cue/file key as appropriate. At the permitted frontier calibrate each worker's playback, ASS, MP3, bundle frames and any clip actually used against separated distinctive anchors near start, middle, end and both sides of joins. Record local and master times, offset, slope/drift, piecewise breaks, maximum residual and effective precision. Respect audio priming and subtitle lead. Recheck after transport changes. Cite the actual inspected interval. If uncertainty spans an asserted ordering, withhold that ordering.
4. Before access, use only nonsemantic technical probes. After authorization check actual program alignment as encountered, without searching ahead. Preserve failures and gaps in the transaction. Retry from the approved master or equivalent verified delivery. Unresolved required identity, integrity, sync, wording or perception blocks the affected acceptance. Optional missing detail remains explicit. Source assets, cue dumps, media and raw inventories stay outside Git.
