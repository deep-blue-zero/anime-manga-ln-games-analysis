---
title: Love Live! Superstar!! — Audiovisual Evidence and Reconciliation Index, Volume 02
series: LLS
artifact_id: LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX_VOLUME_02
artifact_type: evidence_index
generation: V2.4
status: active_provisional
source_boundary: Japanese television episodes through S3E12, 32 historical audits, four new GPT readings, 36 reconciliations and three season checkpoints
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
mutable_in_place: true
logical_entrypoint: LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX.md
---

# Audiovisual Evidence and Reconciliation Index · Volume 02

This volume continues the [same evidence index](LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX.md) with the prospective GPT readings. The earlier volume holds the historical audits, common protocol and independent-run receipts. Each entry distinguishes the first inspection, comparison and later checks. The [late caption review](#late-caption-reach) qualifies earlier entries. The [Season 3 evidence](#season-three-review) includes the comparison sequence, cross-review and targeted checks.

<a id="s3e09-source-note"></a>

## S3E09 *ザルツブルガー・ノッケルン* source and reconciliation record

[Prospective GPT reading](../02%20Episode%20Deep%20Readings/Season%203/LLS_S3E09_DEEP_READING_V2.md) · [Reconciliation](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S3E09_GPT_AUDIT_RECONCILIATION_V2_4.md) · [Decisions](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_06.md#s3e09-accepted-source-specific-records) · [Music](LLS_MUSICAL_DRAMATURGY_LEDGER_VOLUME_02.md#s3e09-musical-dramaturgy)

### Admission and sources

First prospective continuation of the 32 earlier V2 readings. The [music readback](../07%20Audits%20and%20Manifests/LLS_GPT_AUDIT_RECONCILIATION_STATUS.md#music-continuation-release) cleared the continuation hold. Release at `41affdc18`, [audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/49401151931) and [unchanged head](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/49402635475) verified, local gate receipt `aaece0ab0c8c85d06181f6dcc9f597bda93ad92c231051d14cce4ac31a976826`. The [merge](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/957) at `f53a5702` preserved the same series tree, `53359958b`. No previous GPT episode text to audit here. The comparison belongs to this unit. The next principal can legitimately inherit accepted earlier findings.

| Source | Checks |
|---|---|
| Japanese program | neoDESU S03E09 Blu-ray, 319,451,599 bytes, SHA-256 `3d45dd8158cb7b0c6c275509138e53b8f029c7bb0b170bfad387d0edeabfbb25`. HEVC stream 0, Japanese opus stream 1 (48000 Hz, 2 channels). Duration 1,423.098 s. |
| Bundle | 162,739,046 bytes, SHA-256 `8dd447b180ff37269f3df7681fcd112e2c0fed3aebe5ad4255f8e639b62fc71e`. 804 primary matches among 862 files, including 802 retained pictures. F is the original frame number. NS indexes the retained list from 1. 34 references excluded. 3 of 4 matching Phase 0 rows have complete identity fields. No inferred fields. |
| Corrected Japanese | SRT, 39,110 bytes, SHA-256 `e2f44f25ad90a84feb7b8c85a789b32a0d8a79638c7f27b142ffafc51ebf9a15`. E1–466, L00001–L02083, 466 distinct time intervals. E counts overlapping and nonverbal events. |
| Broadcast | NHK E S3E09, member SHA-256 `d1fa6475154b57152b106f6e6edf1075c58e6d39ef8c7ac82a12ac5b5ccd4a84`. Apply -1.720 s to this file. B numbers preserved. 465 intervals retained. For each E group take the nearest B start. After NFKC and removal of spacing, line breaks and style marks, 465 groups match in full and 0 by ordered subsets of simultaneous lines. Of those matches, 465 have both edges within 6 ms. Verify words at the scene. Two matching texts can have a common source. |
| Complete audio | MP3 28,463,325 bytes, SHA-256 `57e9c8f1de1d9ac810fb04b0b00dcad82acdd31e8afc8c0a1b83d973257ae6b4`. Strict decode passed. At 18, 700, 1350 s compare 40000 samples per window at 8000 Hz. Maximum absolute lag 0.0 s. Normalized correlations 0.99965, 0.99984, 0.99899. A local clock check only. |
| Joint viewing | Private 960 × 540 H.264/AAC, SHA-256 `d1658afcf716a1f097ac8f20db950b64cdc7ef6226482875a733174f0148ffc6`. RTX 3080 Ti CUDA decode and scaling, NVENC encode. 34,120 pictures from 0.0 to 1423.047 s. Maximum picture clock drift 0.0 s. All 68,308,320 original stereo frames retained before encoding. Ignore the 672 additional decoded AAC frames. The first-party tool reports 1423.09 s. Sound returns at 24 kHz with timed picture samples. Hashing and acoustic work on CPU. |

The incomplete Phase 0 CSV record for the archive has no hash, CRC, duration, cue count or frame count. The complete records bind the ZIP independently. No missing values supplied from inference. One clock for navigation at BD zero. The maximum observed departure of picture time from ordinal was about half a millisecond. The last displayed frame precedes the end of the decoded sound. Treat E466’s last eight milliseconds as beyond that sound. Broadcast row 466 crosses the boundary and rows 467–469 fall later, so the local secondary route stops at B465. A row can contain several turns. Punctuation, effects and shortened labels differ from complete audition. No English subtitle required to decide a line.

### Personal encounters

`LLS-AV-GPT-AUDIT-REC-01-S3E09`, Q001–004. The repository-aware coordinator selected the packet, made a separate source pass, measured and integrated. Four fresh contexts used first-party Video Understanding and original stills. Requested gpt-6.3-astra, extra high for P, M and C, high for L. Only the GPT-6 family description was exposed independently. No attestation of served build, effort or continuity of a specific backend across the client restart. Scripts did file, clock, coverage and arithmetic checks. No new outside reviewer in the first phase.

Separate synthetic checks before release tested Japanese print against audible speech, original images, movement, a color change and a sound within it. Each detected the speech discrepancy and placed the sound in the right field. P missed a brief mark at the survey rate. Two listeners reported two of three pulses, and one M control excerpt needed other returns. Treat counting, very short events and precise coincidence as separate tests. On the episode, early, middle and late sound and shot comparisons support about half-second navigation at the checked sites. P saw a different mouth state at nominal 1312 from F1148. Nominal time on the sample grid does not select a unique animation exposure.

| Assignment and probe anchors | Evidence actually inspected before discussion |
|---|---|
| Q001 P · principal and visual form · F19,541,562,1140,1148,1158 | P01 at 1/s then S01–16 at 0.20–0.25/s in order, 326 pictures. Full 1,423.09 s with 63 sound blocks. R01–47 across the first and focused passes up to 6/s. Total 158 pages, 1,088 of 1,091 pictures seen, 137 sound blocks and 14 native stills. R44 last three missing pictures in the credits, R45 returns 1385–89 at 360 instead of 540, supported by F1234,1236. |
| Q002 L · Japanese, behavior, relationship and performed voice · F86,566,1162 | All E, three probes, D1–14, X1–4 and R1–28 to 4/s. 30–1211 and 1305–1336 s, 118 pages, 985 pictures including three restored from the same R25 return, 106 sound blocks and eight stills. Text only elsewhere. |
| Q003 M · music, score and sound space · F5,566,1224 and P04 tail | S01–57 in order at 0.25/s, 356 pictures and 60 contiguous blocks of sound. Four probes and R01–68 to 4/s. In all 135 pages, 1,159 pictures, 135 sound blocks and 13 native stills. Independent evidence for the whole episode, including entry and exit for the performances. |
| Q004 C · source-aware critic · F97,566,1140,1158 | Five Japanese text blocks, then targeted choices within the material read. 31–91, 102–231, 234–748, 752–880 and 995–1338 s. Probes, diagnostic windows and R01–30 to 4/s. 106 pages, 799 of 811 pictures seen, 104 sound blocks and eight stills. P02 lost 12 images, restored in P02b. The bedroom exchange after the oven and much of the credits are text-only here. |

P and M each inspected 34,154,160 samples in the 24 kHz baseline. The route delivers continuous sound in pages with timed images, sometimes on different pages from the corresponding words. It does not supply full-cadence motion to the observer. The counts above include repeats. All four read corrected Japanese E1–466 and checked the verbatim layer. They had the episode, its technical procedure, a high-level checkpoint and administrative hold information. Only P had a screened packet of earlier accepted evidence, SHA-256 `b23bf5c90e400c69c80c5e50e8f419b38462f7ddb7d177cb34836c6f158dd3eb`, ending at S3E08. No previous episode's raw ledger export to the principal. No peer findings until the four source seals. The in-program preview is paratext. No future episode or independent-run interpretation in these readings.

P sealed sixteen dated chronological captures at 22:15:23 UTC on 14 December 2026, SHA-256 `1ccd15d45f46338ad146a25e3a0a700ff74e0c2915d916c99a5581c0cf63b3ee`. Before a synopsis a stumble had brought out help from the initially uncertain greeter, the offers of play had produced a response some hosts found frustrating, and the offer of authority had given one person a reason to stay outside practice. Once the coach credited her pupils, the issue for the performance was who would appear at the edges. First synopsis at 23:00:18 UTC. These checkpoints survived a client restart. P, C and M continued with their own original encounters and verified files. M’s later notes qualify the finger and warning, P’s correct an early misreading of the shop sign, and C’s distinguish drawing all eleven from excluding two. The restart confers no extra independence.

The coordinator’s W1–16 span the program sound at 0.23–0.5 pictures/s with short overlaps, W17–29 are recovery and closer checks. Their page accounting was reconstructed from the same earlier returns. No new observation claimed for reconstruction. W16 lost 14 pictures, W18 two, W21 28, W22 all 36. See W17, W2, W6–7 and W23–25 for the passages used. W30–37 revisited authority at 692–718, address at 1180–1216, performance and aftermath at 1214–1336, conjecture at 599–628 and the tablet at 835.5–878.5, to 4/s. Original pictures F51,124,557,696,1138,1168,1225,1234 also inspected. W denotes the exposed coordinator throughout.

### Coverage and reading guide

E follows the corrected Japanese with spaces between cues taken with adjacent scenes. P1 means S3E09-P-O001 and similarly for L, M and C. R is a return by the preceding reader touching the passage or its immediate context. L’s X1, X2, X3 and X4 add the table, practice, verdict and opening count. Each row locates an argument. The role limits above apply throughout. W in this table denotes only the coordinator’s first survey.

| Japanese | Survey and independent observations | Issue |
|---|---|---|
| E1–10 | W1–2, P1 R01/03, L1, M1 R03 | What the recap selects from the festival, the request and the name. |
| E11–31 | W2, P2–3 R03–05, L1/15 R01–02, M2/21 R03–05, C1 R01–02 | Chinese echo, push, welcome and response by ten. Music through a wait. |
| E32–43 | W2–3, P4 R05–07, L2/16, M3/21 R05, C2 R03 | Continuing count, title between bodies, practical help before the new introduction. |
| E44–55 | W3, P5–6 R07–08, L2/16 R03, M3/21 R06, C2 R04 | Interlocked arms, uneasy exit and tightening reassurance. |
| E56–76 | W3–4, P7 R09, L2/17 R04, M4/21 R07, C3 R05 | Keke's self-launch, purpose and cost. Kanon acts as interpreter. |
| E77–95 | W4, P8–9 R10, L3/28, M5/22, C4 R06/09 | Five at table, social and training alternatives. Who takes the menu. |
| E96–112 | W4–5, P10–11 R11, L3–4/18 R05, M6/22 R08, C5 R07 | Aprons, pan, timing and refusal in advance. |
| E113–136 | W5–6, P11–12 R11–12, L4/18 R06–07, M6/22 R08–09, C4/6 R08 | Plan and ちゃん, newcomer split, crumpled commitment, awkwardness on both sides. |
| E137–149 | W6, P13–14 R13, L5/19 R07, M7 R10, C7 R10–11 | Rift pitch, halted video, tentative sympathy, one girl reading with several looking on. |
| E150–172 | W6–7, P15–16 R14–15, L5–6/19 R08, M7/22 R10, C7–8 R12 | Two senses of sameness and a frank challenge. |
| E173–195 | W7, P16–17 R15–16, L6/20 R09, M7–8, C8–9 R13 | Passes, second chance, phone, five tasters, frustrated hosts and cut-off proposal. |
| E196–211 | W7–8, P18 R16–17, L7/21 R10, M8, C9 R14 | Crêpes and conjecture. Reported history vs. a plan for naturalness. |
| E212–227 | W8, P19–20 R02/17–18, L7–8/21 R11, M9–10/22 R11–12, C10 R15 | Shop threshold, shared joke, phone request broken by bumper. |
| E228–248 | W8–9, P20–21 R02/19–20, L8/22 R12/24, M10/22 R12–13, C11 R16 | Two assignments, scope of consent, expert and social rationales. |
| E249–255 | W9, P22 R19–20, L9/28, M11/23 R13–15, C12 R17 | Six run, three vocalize, pianist and observer. No demonstration of the song. |
| E256–265 | W9–10, P22 R20–22, L9/23/28, M12/24 R15–18, C12 R17–18 | Temporary marks, rhythm, bodies compared across edits, catches of breath. |
| E266–278 | W10, P23 R23, L9/23 R13/25, M12–13/24 R19–20, C12–13 | Invitation, two critical judgments and Kanon's change of standard. |
| E279–289 | W10–11, P24 R23–24, L9/23 R13–14/26, M13/24 R20–21, C13 R19 | Facing the audience on paper. Conditional terms, question, answer, shadow. |
| E290–302 | W11, P25–26 R24–25, L10/24 R15, M14/25, C13 text | Success claimed in a kitchen, first taste reserved. Door and sigh. |
| E303–328 | W11–12, P26–28 R25–26, L10/24 R15–16, M14–15/25 R22–24, C13 text | Recollection and its qualifier. Head position, hesitation, answer and tissues. |
| E329–341 | W12, P29 R27, L11/25 R17, M15/25 R24–25, C14 R21 | Split request, anticipated failure, a self-test and a plural vow. |
| E342–353 | W12, P30 R27–28/32, L11/25 R18, M15–16/25 R25–27, C14 R20 | Invitation returned, two refusals, restraint and last year. Exit and send-off. |
| E354–368 | W12–13, P31–32 R28–31/33, L11/26 R18–20/27, M16/26 R27–32, C15 R22–23 | Observers, counted repetition, shimmer, shared question. The next cycle requested. |
| E369–378 | W13, P33–34 R33–34, L12/27 R20, M17/27 R32–34, C16 | Senior last, echo, ambition, collective answer and held invitation. |
| E379–396 | W13–14, P34–35 R34–37, L12/27 R20–22, M17/28 R34–40, C16 R24–25 | One eleven. Learner names teachers, a hand moves, Kanon resumes the call. |
| E397–401 | W14, P36 R35/37, L13 text, M18/29–30 R40–43, C17 R26–27 | Pledge, opening distribution, graphic title and instrumental passage. |
| E402–413 | W14–15, P36–37 R38–39, L13 text, M18–19/31–32 R43–49/58, C17 R27 | Individual leads, contrast of texture and transfer to Natsumi over Ren. |
| E414–425 | W15, P37 R39–40/42, L13 text, M19/33–34 R49–55/59–60, C18 R28–29 | Table inserts, sunset bridge and return to common phrase. Frontal positions. |
| E426–437 | W15, P38–39 R40–43/47, L13/29 R23/28, M19/35–36 R55–57/61–62, C19 R29–30 | Crowd, uncertain interjection, shared verdict, remote witnesses and menu. |
| E438–465 | W15–16, P40 R43–46, L13 text, M20/36 R01–02/63–68, C19 entry R30 | Credit over other bodies. Answering vocal parts and group pictures. |
| E466 and tail | W16, P41 R46, L13 text, M20/36 | Spoken preview, unmatched music symbol. No continuation evidence. |

Source envelopes P `db8009434ef1a01d3dad52076e21f2bbdd33c2d5b429cdabbc91753eb999854d`, L `a777b81b4f33202555d159213deb2ecbcba38a798bda02dc9d168e03a2f2a7c0`, M `466aaf13ad66ee805cf0088d8e8f170fbfcb20029372ede99c294704d47112ab`, C `66b72274da8ac3f855a4af0bd6e2bf6bd5c72556299f4d138f6caec91fcadaa5`. Private digests here and below give SHA-256 for identification. The coordinator checked supporting hashes, contiguous page numbers, cursor closure, native references and sound coverage separately. The 99 inputs were bound at 23:08:28 UTC on 14 December 2026 under `2a79aecf08f82f07910dafbadd313ff7cc4492466a43bec7ce027f8e4867c91a` before exchange. No log checksum certifies a perception.

### Internal review before comparison

At the first review, after the four source freezes, P integrated the others’ first accounts. L and M challenged the principal’s initial draft within their specialisms. C tested the draft, P’s synthesis and the L and M returns. These exchanges are documentary. They do not increase the number of independent witnesses.

- **L** separated Chisato’s narration from Mei’s request, the two purposes of 同じ and the incomplete remark from Tomari’s reported view. Kinako and Natsumi share three turns. The last changes what they are judging. Preserve the ending かも. The person who protects Kanon from questioning and the person who explains anyway have not become a single voice.
- **M** made the scales a distinct instance of listening, checked the two counts by arm phrase and tracked changing attention inside the song. Keep the local M3 for practice, the question of mastery separate. M2 for the preparation commission, the room and doorstep, and the collective address, with subordinate scoring graded separately. The much smaller power after the landing qualifies an impression of a large wash of sound.
- **C** challenged an easy transfer of authority. Asking for coaching does not compel participation beside them. Chisato and Ren can learn as observers without supervising. Kinako gets no movement diagnosis as specific as the one for Natsumi. Natsumi’s finish could even suit the rationale of the advice. A conventional showcase could account for the rotation of attention and a reassuring cut to the pair without settling a hierarchy of skill. Keep the actual district outing and their different speech act. C qualified the earlier estimate of Natsumi’s opening height and strengthened the likely human voice on the game call after P’s return.
- **Corrections to first descriptions.** W37 and F695–696 establish the displayed proposal, with all eleven still present. L, P and C read F1168 without a middle dot in the dish name, correcting W’s initial rendering. The title and captioned dish retain it. Earlier readings of a guaranteed further trial, a completed resignation, the public discovery of a lesson or a resolved succession would outrun the evidence. The written ふん series has no new Wien instance here.
- **Continuing disagreement.** M2 would describe a successful trial of what the girls have already agreed to try. M3 at the shrine concerns what the teacher does that the invitation alone could not establish. Let the objection stand against using that grade for technical mastery. The institutional consequence of the district number is competing together. Its result is a separate question.

The principal’s integrated manuscript has SHA-256 `d25ddc8e068be28252189d5c6247a7d0c1f7e6cc7a1b2f8ead2b4497c148e7ea`. Before the freeze the coordinator put Nanami’s E8 request before the offered hand at F51 during E9, following P’s own first observation. Four line edits narrow what Kinako asks, identify the name Kanon calls, distinguish the probable speakers at E144 and E183 and mark the E13 rendering as auditory. The body sealed at that point contains no post-comparison amendments. The current opening and reconciliation came later.

### Source and bundle sound

FFmpeg 8.1.1, strict stereo decode to float at 48 kHz, zero relative to decoded content. The MP3 stream start of 0.023021 s is metadata. Source Opus and gapless MP3 both yielded 68,308,320 stereo sample frames. The original decoded stream identifies as `e60d607d07d10fffa43795aa5da531c9622a6c1471e4d6eb1acda987558390bb` in interleaved f32le. Aligned L/R vector cosine in complete disjoint 2 s blocks with source RMS above 0.0005 and nonzero bundle sound gives 709 blocks with minimum 0.93645, fifth percentile 0.99282 and median 0.99923. A substantial match to a different encoding. Do not read phase identity or perfect sync into it.

Selected from 78 source / bundle checks, SHA-256 of the retained measurement record `72a4cee3254d496450f63afb48c5aea4282e5d02146b63a1b9924d9b3f1354c1`. Values in dBFS, half-open seconds rounded to nearest sample. Square both channels in double precision and average their powers. Take 10 log10 of overall mean, maximum single-frame mean square and median power for complete 100 ms blocks from the left boundary, with linear interpolation on powers. Last column gives overall bundle level by the same method. A floor entry denotes zero median power. Blocks and effects need not start on the same sample.

| Seconds | Original | Peak | Block median | MP3 |
|---|---:|---:|---:|---:|
| 59–75.39 | -29.05 | -8.98 | -36.10 | -29.49 |
| 75.4–81.19 | -32.83 | -18.29 | -34.34 | -33.27 |
| 81.2–83.13 | -29.88 | -13.04 | -46.28 | -30.31 |
| 83.14–104.7 | -26.75 | -6.15 | -31.05 | -27.19 |
| 128.73–172.5 | -31.04 | -9.31 | -38.39 | -31.48 |
| 174–209 | -25.89 | -7.68 | -27.33 | -26.33 |
| 209–224 | -27.12 | -10.54 | -29.74 | -27.57 |
| 410–412 | -35.02 | -11.54 | -38.99 | -35.44 |
| 412–429 | -25.85 | -8.43 | -26.68 | -26.30 |
| 449–482.9 | -27.50 | -5.48 | -29.27 | -27.95 |
| 570–579 | -30.76 | -12.77 | -39.79 | -31.21 |
| 579–627.4 | -28.36 | -10.38 | -31.08 | -28.80 |
| 671–676.38 | -24.10 | -7.34 | -28.24 | -24.55 |
| 676.38–694.8 | -27.53 | -8.94 | -29.77 | -27.97 |
| 763.67–772.95 | -27.04 | -10.86 | -27.31 | -27.49 |
| 783.1–791.5 | -27.65 | -3.44 | -38.32 | -28.09 |
| 791.5–795.2 | -38.78 | -16.81 | -52.00 | -39.22 |
| 818.3–823.9 | -24.85 | -8.05 | -28.46 | -25.29 |
| 842–861.4 | -30.71 | -11.45 | -38.04 | -31.15 |
| 905–928.4 | -31.94 | -11.12 | -41.73 | -32.38 |
| 928.4–954.8 | -29.83 | -11.41 | -32.77 | -30.28 |
| 954.8–959.9 | -35.80 | -14.84 | -47.58 | -36.24 |
| 959.9–985 | -25.03 | -7.64 | -26.93 | -25.47 |
| 992.8–1027.7 | -28.44 | -9.18 | -33.66 | -28.89 |
| 1027.7–1040 | -33.09 | -11.63 | -47.25 | -33.53 |
| 1040–1057 | -29.39 | -8.52 | -36.27 | -29.83 |
| 1057–1064.5 | -32.84 | -10.57 | -46.24 | -33.29 |
| 1064.5–1081.8 | -30.46 | -10.34 | -33.96 | -30.91 |
| 1081.8–1089.5 | -29.37 | -8.67 | -39.63 | -29.82 |
| 1089.5–1093.8 | -39.15 | -21.56 | -41.46 | -39.59 |
| 1093.8–1105.8 | -29.87 | -5.41 | -57.19 | -30.31 |
| 1105.8–1106.9 | -164.63 | -144.90 | floor | -165.19 |
| 1141–1151 | -33.53 | -17.02 | -39.34 | -33.96 |
| 1151–1186 | -25.39 | -6.54 | -26.55 | -25.83 |
| 1186–1203.3 | -23.62 | -6.19 | -24.44 | -24.07 |
| 1203.3–1211 | -21.40 | -2.54 | -26.38 | -21.84 |
| 1211–1215 | -61.42 | -40.74 | -73.38 | -61.88 |
| 1215.3–1305.1 | -19.73 | -6.57 | -19.64 | -20.15 |
| 1215.3–1229.3 | -19.78 | -6.57 | -19.70 | -20.21 |
| 1229.3–1237.5 | -19.70 | -8.60 | -19.63 | -20.12 |
| 1237.5–1246.9 | -24.36 | -7.33 | -24.75 | -24.80 |
| 1246.9–1265.6 | -20.35 | -6.86 | -20.48 | -20.78 |
| 1265.6–1291.36 | -18.57 | -8.01 | -18.59 | -18.99 |
| 1291.36–1305.1 | -19.43 | -8.31 | -18.86 | -19.85 |
| 1305.2–1316.48 | -21.94 | -6.11 | -23.60 | -22.38 |
| 1316.5–1320.2 | -19.41 | -2.27 | -23.85 | -19.85 |
| 1320.2–1336 | -23.68 | -6.35 | -24.93 | -24.12 |
| 1336–1415 | -21.70 | -8.65 | -21.67 | -22.13 |
| 1415–1423.09 | -30.22 | -8.15 | floor | -30.66 |

These are deliberately mixed intervals. The welcome waits with appreciable sound still present. Attention shifts to breath in a quieter stretch than the preceding count. The quieter profile near the unfinished sentence changes substantially at the embrace. The effect at the shrine is conspicuous even in a low-energy interval after the landing. The black interval contains very little measurable signal. A different floor follows the group cry before the live. The verse beginning around 1237.5 falls well below the fuller connection passage. The first domestic applause is forceful even against the preceding cheering. Neither a reason for a pause nor a stem, player or singer is identified by any of these levels.

### Questions outstanding at the first freeze

At the pre-comparison freeze these obligations remained pending. For current dispositions of A01–20 see the decision guide in the [reconciliation](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S3E09_GPT_AUDIT_RECONCILIATION_V2_4.md) and [D064–136](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_06.md#s3e09-accepted-source-specific-records). They cover identity and timing, re-view, the distinction between a sound and its inferred source, and the consequence of each observation. A supported observation may survive even when an extension cannot. The freeze records evidence before comparison. It does not certify completion of these checks.

Mark `SUBTITLE_DIVERGENCE_SUSPECTED` for the scope of E13’s language-only caption, the continuing count after E32, the group call near 673 with no separate row, the earlier audible numbers under other speech before E361’s five, and the preview speech and unmatched music symbol at E466. Keep the corrected Japanese and broadcast text intact. Use the original sound for the presence and apparent ordering of the extra material. Leave any stronger claim about wording or identity unsettled until checked.

No source file was changed. The calibrated private viewing copy and notes remain available at freeze. The source index records the later disposition. The underlying print, pictures, sound and private page logs stay outside public Git.

### Audiovisual questions at the GPT freeze

A question first goes to the existing independent account. Many already have provisional answers in the source records. Verify the specific observations, test the rivals and retain the limit where the stronger reading has no support. No exact interval or physiological claim follows from an impression.

| ID | Inspection and consequence |
|---|---|
| A01 | 0–46, E1–16. How does the recap compress the four, school answer, clasp and group name? What is heard over torso shots at E13, how far can we identify the speaker or quote it? Avoid reopening the earlier vote. |
| A02 | 42–126, E17–42. Locate push, distributed welcome, swell during a split reply, continuing count and catch. Does the score fall away, and is there any basis for a silence interval? Track reciprocity before the formal pair. |
| A03 | 125–235, E42–76. Who leaves the stretch, does the second reassurance turn, who reacts? Test footfalls, change of backing and the job of the consolation after Keke’s rebuff. Avoid supplying the missing reason. |
| A04 | 235–410, E77–136. Who owns the split, which names and markers are on the paper, who holds the pan, and what travels through the doorway? Test the two refusals, paper sound and Kanon’s small afterthought. |
| A05 | 410–513, E135–172. Speaker handoff at E144–46, reading behind glass, two intensities of objection, crossing the threshold. Does the phone prove a report or the cut any rope result? |
| A06 | 510–588, E172–197. Identify passes, English defeat voice against device image and mouth, tutorial answer, cups, tasters and cut-off Tomari. What can be said of participation and success? |
| A07 | 580–676, E196–227. Scope the Vienna inference and attribution of the new duty over crêpes. Who sets a standard, who laughs, and how far does the reaction, call and divider identify Kanon’s idea? |
| A08 | 652–752, E222–249. Compare dance by phone and two jobs in person. Allocate the exchange among the seniors. Is there an audible pledge to win, a practice commitment or a mandate to decide everything? |
| A09 | 748–783, E249–258. M2. Establish observer, rooms, exercise singers and score against piano, order and number of audible phrases. Can this support an actual singing chart? |
| A10 | 773–817 and 1081–99, E256–271,361–65. M2. Count and clap, provisional marks, who moves beside whom and who requests criticism. Determine any reproducible difference from the night phrase. No objective grade from an edited comparison. |
| A11 | 805–880, E268–290. M2. Who asks for a different ideal? Check two shocks, tablet orientation, relative depth and color, denial of compulsion and eventual consent. Identify the reaction before the oven. |
| A12 | 877–995, E290–328. M2. Aria’s report versus demonstrated labor. Which claims about the trio and heart belong to Wien? Check musical entry, unfinished clause, laughter, tears, embrace and tissue. No completed withdrawal by inference. |
| A13 | 989–1065, E327–353. Split request, honorific, breath and shift to plural. Who invites whom, who refuses or restrains, whose explanation and how separate is the farewell? |
| A14 | 1064–1109, E354–368. M2 or M3. Who watches and warns? Check extra count before E361, comparison under changed leadership, impact, brightness, split question, answer and restart. Is a further attempt seen or only requested? |
| A15 | 1105–1188, E368–389. M2. Attribute senior finality, echo, precedent and goal. Compare the wait with E28–29 and determine the claim made about these eleven and the two teachers. |
| A16 | 1178–1216, E387–397. M2. Join the speech to the hand action. Can we tell who reaches, who speaks for both and who resumes? Test step, mass response and musical clearance. |
| A17 | 1214–1258, E397–409. M3. Promise gesture, projected arrangement vs. first wide view, foreground voices, opening graphics and texture change at Kinako. Which findings require singer or version corroboration? |
| A18 | 1256–1306, E409–426. M3. Natsumi handoff, visual field changes, eating inserts, release of Ren and Mei, bridge, pronouncement and closing gesture. Compare two full views to the paper, distinguish levelling from equality. |
| A19 | 1303–1336, E425–437. Who has the short exclamation and shared verdict? Resolve the F1148 clock issue, cheers into clapping, viewers, question vs. result, and the wording, authorship and function of the card. |
| A20 | 1320–1423.09, E432–466. M2. Locate musical pickup, credit over other pictured roles, layers and last event. Check the terminal music symbol against the preview and exclude out-of-range broadcast material. |

### Comparison after the GPT seal

On 14 December 2026 UTC the four personal source records and supporting files were bound together at `2a79aecf08f82f07910dafbadd313ff7cc4492466a43bec7ce027f8e4867c91a`. Internal review, the principal manuscript `d25ddc8e068be28252189d5c6247a7d0c1f7e6cc7a1b2f8ead2b4497c148e7ea`, edited first account and proposals were sealed before comparison at 23:39:13, `cc9f989105fdceb1e65d3fff11a1554ee4eae247ace3bd5ae8ea76d88bcbf6be`. The first 63 local decision ordinals were reserved on that pass. See below for reconstruction. They represent proposals at that point. The accepted decisions include revisions to those proposals.

**Material released.** [Independent episode](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S3E09_INDEPENDENT_AV_DEEP_READING_V2_4.md), LLS-V24-IND-AV-01, G1–546 by physical line, including its English précis. [First evidence volume](LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX.md), I70 and I237–239. These sources remain frozen. Release `e9aa5480b6d926aac490105275b2fe36fa94e8ca344230579be9412bd22af2df`. G has 148,522 bytes, Git object `6c2b8838379f90b19698f133c49d834847fc5f9e`, SHA-256 `decc2aaa3e659f6ad0b329b37642eaa424646c1c54ae4192e40dbdb381bda245`. G76–530, byte offsets [6526, 139571), gives the 133,045-byte Japanese adjudication with SHA-256 `94c73768c4e0a432d0f352e56e9faa8d96038d95f2571650380909c483c56673`. The archive, corrected Japanese, complete audio and video match by digest. G’s stream identification at the front agrees with inspection. The AAC reference in G279 does not describe the selected original.

**What survives of the prior run.** G66–72 give seven individual first records totaling 467,285 bytes and separate synthesis and critical review records. Nine digest prefixes plus the adjudicated text above. The seven context IDs in table order are 7c2e55fd, 9dec11cc, 40f2f153, 76b2a802, de5e876a, 77977aab and 63adce85. Reported Gemini 4 Neon inherited, effort unknown per worker. Earlier pilot, six overlapping 720p pieces, second-spaced pictures and supplementary stills. No separate full worker records verified among the 27 documentary candidates and scoped Git records. No claim to reproduce their exposure or to have resumed those reviewers. Their direct reports can support local evidence. The recorded unanimity after six major objections, six minor, three additions and seven confirmations is a history of editing. Compare D097, D102, D106 and D114. Redacting preview detail does not reverse any earlier exposure.

P, L and M compared only after the GPT lock. Comparison records SHA-256 `87cd4d153ca80df433faefd8c045bc7ae3024d6f8bf69e9c268dde8d4ac50b73`, `b462d40acb70335b0df3b0f2d3a4d4859e5fd87149bc0324423f17a435569487` and `06c3befe2c8b27a4388a660facda279a8bb8bfa2881cc9da6bad587117582047`. At 23:52:03 the coordinator bound the existing review and remaining questions at `c3bd70c29e5d51fe3b8b16057987254b8d49a432ab964831fbb0c9ed767935e4`. The following are returns by that exposed coordinator on the same calibrated route. No new Gemini analysis. The [adjudication](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S3E09_GPT_AUDIT_RECONCILIATION_V2_4.md) gives the question map, alternatives, changes and what remains open.

### Targeted sound and picture after comparison

Each W interval below includes sound throughout at the same 24 kHz delivery rate. Page sample boundaries checked against both ends and one another. Picture columns are requested pictures per second, requested resolution parameter and actual displayed count, respectively. Topic identifies the question. Consult D for actual findings. An interval may cover only one disputed part of a topic.

| Return | Seconds | Sampling | Question |
|---|---|---|---|
| W38 | 1184–1196 | 1 / 216 / 12 | A16 gratitude, hand ownership, self and Tomari |
| W39 | 23–44 | 0.57 / 194 / 12 | A01 E9–16 recap hand, transition and DIV02 echo attribution |
| W40 | 90–112 | 0.52 / 196 / 12 | A02 E32–35, catch, backing vs title and omitted count |
| W41 | 143–175 | 0.42 / 186 / 14 | A03 E45–55, stretch geometry, reassurance and movement vs score |
| W42 | 192–238 | 0.37 / 178 / 18 | A03 E61–76 runner rebuff, legs, score timing and reaction |
| W43 | 249–271 | 0.4 / 180 / 9 | A04 E84 speaker and projected group, meeting texture |
| W44 | 325–348 | 0.45 / 180 / 11 | A04 cookware, abrupt refusal and doorway bridge |
| W45 | 393–415 | 0.4 / 180 / 9 | A04–05 E129–137 paper, cut and exclamation against DIV06 |
| W46 | 457–481 | 0.47 / 180 / 12 | A05 E154 vs E149 and E158, glass group, second objection and door |
| W47 | 529–548 | 0.35 / 180 / 7 | A06 E172–185 agreement, cards and device alternative |
| W48 | 565–588 | 0.34 / 180 / 8 | A06/7 cups, pause, trailing objection, E196–197 street switch |
| W49 | 652–677 | 0.38 / 180 / 10 | A07/8 F519 call after double laugh, timbre and ident |
| W50 | 755–794 | 0.3 / 180 / 12 | A09/10 E252–264 music across rooms, count and assessment |
| W51 | 802–829 | 0.32 / 180 / 9 | A11 asker, jaw and two shocks plus standard |
| W52 | 912–940 | 0.32 / 180 / 9 | A12 teacher absence, room and score entrance vs E305–7 |
| W53 | 959–993 | 0.33 / 180 / 12 | A12 interruption, embraces, tissue and remote call |
| W54 | 1064–1082 | 0.52 / 200 / 10 | A14 F899 identity, shrine onlookers and voices before count |
| W55 | 1079–1109 | 0.34 / 180 / 11 | A10/14 DIV01 extra count, tones, question/reply, feet and order |
| W56 | 1116–1132 | 0.59 / 192 / 10 | A15 E371–375 speakers, goal and answer |
| W57 | 1144–1172 | 0.33 / 180 / 10 | A15 E378–384 wait and register |
| W58 | 1199–1222 | 0.52 / 180 / 12 | A16–17 E394–399 ownership, step, clearance, entry and photo |
| W59 | 1234–1258 | 0.48 / 212 / 12 | A17 logo to verse, leads and joins |
| W60 | 1257–1281 | 0.45 / 204 / 11 | A18 E410–417 hand links, leads, food shifts |
| W61 | 1285–1307 | 0.52 / 218 / 12 | A18 E418–426 hand release, call, bridge and gesture |
| W62 | 1305–1338 | 0.34 / 198 / 12 | A19/20 E428–438 F1148 clock, applause, screen, card and music |
| W63 | 1365–1389 | 0.44 / 188 / 11 | A20 thinning, buildup and two credits over different groups |
| W64 | 1411–1423.09 | 0.2 / 160 / 3 | A20 DIV05 terminal sound check, technical only, no preview inference |

**Closer picture tests.** 163 retained-image views with repeats, 2 earlier insert credit views, then or interleaved with the following 32 ranges, containing 2,467 displayed positions including overlaps. The initial request for a missing still numbered 406 yielded no evidence. Neither 406 nor 408 assumed present. See F-cards. These group labels always include a letter and a word. F followed by a number still means a retained image. GPU batch decode at source cadence. Times below give actual inclusive first and last picture timestamps, every gap 41 or 42 ms. Box is width, height, x and y in source pixels, width alone means a reduction from the full composition. Sheets examined in order, some reduced for display, cropped passes and retained views used for details. These are additional picture checks, not another audio pass.

| Group | Seconds | Views | Layout before assembly |
|---|---|---:|---|
| A-paper | 395.312–399.482 | 101 | width 234 |
| A-speak | 429.512–436.186 | 161 | width 234 |
| A-watch | 464.005–469.886 | 142 | width 234 |
| A-game | 542.250–544.878 | 64 | width 234 |
| A-dusk | 581.039–586.669 | 136 | width 234 |
| B-roof | 785.326–789.580 | 103 | width 234 |
| B-answer | 840.840–845.970 | 124 | width 234 |
| B-link | 1064.480–1070.027 | 134 | width 310 |
| B-night | 1086.002–1089.588 | 87 | width 234 |
| B-aim | 1120.828–1127.918 | 171 | width 234 |
| C-reach | 1187.812–1190.898 | 75 | width 460 |
| C-last | 1203.202–1207.081 | 94 | width 234 |
| C-up | 1215.131–1217.466 | 57 | width 310 |
| C-point | 1223.556–1224.974 | 35 | width 320 |
| C-relay | 1242.450–1246.996 | 110 | width 234 |
| D-pair | 1260.176–1262.178 | 49 | width 234 |
| D-offer | 1266.682–1269.560 | 70 | width 320 |
| D-food | 1275.024–1278.360 | 81 | width 234 |
| D-release | 1286.035–1289.163 | 76 | width 234 |
| D-close | 1298.923–1301.967 | 74 | width 340 |
| D-breath | 1309.350–1316.482 | 172 | width 310 |
| D-end | 1334.500–1336.877 | 58 | width 234 |
| E-join | 1188.437–1189.355 | 23 | box 448:384:758:546 |
| E-back | 1066.524–1067.024 | 13 | box 800:414:444:664,width 480 |
| E-type | 99.891–100.559 | 17 | box 568:494:804:572,width 388 |
| F-cards | 523.440–525.817 | 58 | width 408 |
| F-pivot | 430.221–433.767 | 86 | box 462:500:1450:10,width 180 |
| G-pinky | 1299.381–1300.132 | 19 | box 384:692:776:115,width 206 |
| G-start | 1215.131–1215.714 | 15 | box 900:1068:188:0,width 235 |
| G-rim | 1277.109–1277.735 | 16 | box 670:1070:1248:0,width 168 |
| G-say | 1309.642–1310.935 | 32 | box 1416:500:288:146,width 470 |
| G-label | 1311.727–1312.269 | 14 | box 640:456:621:302,width 287 |

Coordinator return and proposed revisions bound on 15 December at 00:24:23 UTC, `8b4e7a52c7e7062f1120324be55c4349a699933b2f3daa8abaf4577bfee3b773`. The following measurements belong to this return.

### Auditing the earlier sound map

Recomputed on both complete decodes. Values in each cell are stereo RMS and largest absolute sample in either channel, dBFS, followed by side minus mid RMS in dB. Same arithmetic and clock as above, [start, end) at nearest sample per channel. G's windows and names identify tests rather than adopted boundaries, silences or music grades. G177 ends at the sound limit. Some ranges overlap or leave gaps. For full coverage see the continuous passes above. Resolution record SHA-256 `b72ca67be07e0ce908a52f97f8c705ac14238a754c025677cdaccd6fd303e8e9`.

| Earlier locator | Seconds | BD Japanese | Supplied MP3 |
|---|---|---|---|
| G144 SC-01 | 1.3–30.5 | −24.13 / −5.82 / −12.35 | −24.57 / −6.42 / −12.32 |
| G145 SIL-01 | 30.5–45.2 | −25.64 / −9.28 / −32.65 | −26.09 / −9.89 / −32.66 |
| G146 SC-02/03 | 45.2–106.5 | −27.11 / −6.15 / −13.91 | −27.55 / −6.58 / −13.90 |
| G147 SIL-02 | 106.5–128.6 | −26.03 / −5.49 / −34.98 | −26.48 / −5.88 / −34.98 |
| G148 SC-04 | 128.7–171.6 | −30.95 / −9.10 / −13.40 | −31.40 / −9.57 / −13.39 |
| G149 SC-05 | 171.8–235.5 | −26.84 / −7.34 / −9.93 | −27.29 / −7.69 / −9.93 |
| G150 SIL-03 | 235.6–295.5 | −27.55 / −7.68 / −34.24 | −27.99 / −8.15 / −34.24 |
| G151 SC-06 | 300–338.5 | −26.96 / −5.87 / −12.67 | −27.40 / −6.28 / −12.67 |
| G152 SC-07 | 345–413 | −28.87 / −9.56 / −15.58 | −29.31 / −10.27 / −15.58 |
| G153 SIL-04 | 413.2–449.9 | −27.39 / −8.42 / −35.00 | −27.84 / −8.78 / −34.98 |
| G154 SC-08/09 | 450–513.5 | −26.87 / −5.44 / −13.30 | −27.31 / −5.94 / −13.30 |
| G155 SIL-05 | 514–536.4 | −26.73 / −4.55 / −37.13 | −27.17 / −5.03 / −37.13 |
| G156 SC-09c | 536.5–565.8 | −26.39 / −7.66 / −16.72 | −26.84 / −8.25 / −16.71 |
| G157 SIL-06 | 565.8–585.8 | −29.10 / −8.24 / −34.53 | −29.55 / −8.57 / −34.52 |
| G158 SC-10/11/12 | 586–671.6 | −27.70 / −7.05 / −20.04 | −28.14 / −7.51 / −20.00 |
| G159 EYE | 671.9–675.5 | −22.38 / −6.04 / −2.82 | −22.83 / −6.52 / −2.81 |
| G160 SIL-07 | 676.5–694.7 | −27.48 / −8.94 / −41.25 | −27.92 / −9.41 / −41.25 |
| G161 SC-13 | 694.8–741.5 | −28.22 / −8.61 / −21.72 | −28.66 / −8.96 / −21.72 |
| G162 SIL-08 | 741.8–756.7 | −28.00 / −8.03 / −33.04 | −28.45 / −8.47 / −33.04 |
| G163 SC-14 (EVT-04) | 756.8–773.1 | −27.21 / −8.04 / −7.40 | −27.66 / −8.47 / −7.40 |
| G164 SIL-09 (EVT-05a) | 773.1–818.2 | −27.61 / −3.42 / −17.45 | −28.06 / −3.81 / −17.45 |
| G165 SC-15/16 (EVT-05b) | 818.2–875.8 | −28.67 / −3.89 / −15.69 | −29.11 / −4.11 / −15.70 |
| G166 SIL-10 | 877.1–929.4 | −28.02 / −7.33 / −33.87 | −28.46 / −7.87 / −33.89 |
| G167 SC-17 (EVT-06) | 929.5–992.3 | −27.51 / −7.42 / −14.18 | −27.95 / −7.78 / −14.18 |
| G168 SC-18 | 993.5–1063.8 | −29.47 / −8.42 / −17.81 | −29.91 / −8.89 / −17.81 |
| G169 SIL-11 + SFX-03 (EVT-07) | 1064.5–1105.6 | −30.42 / −5.40 / −20.44 | −30.86 / −5.87 / −20.33 |
| G170 BLK-VAC | 1105.6–1107.05 | −78.82 / −53.03 / −7.14 | −79.24 / −53.21 / −7.05 |
| G171 SC-19 (EVT-08) | 1107.05–1211.5 | −25.47 / −2.24 / −9.54 | −25.91 / −2.70 / −9.53 |
| G172 WHT-VAC | 1211.5–1215.57 | −69.55 / −48.07 / −2.81 | −70.00 / −48.46 / −2.82 |
| G173 INS-01 (EVT-09) | 1215.56–1305.3 | −19.72 / −6.16 / −7.28 | −20.15 / −6.44 / −7.20 |
| G174 POST-VAC + APP-01 | 1305.14–1316.52 | −21.98 / −5.45 / −5.74 | −22.42 / −5.84 / −5.72 |
| G175 AMB-CF / SC-19b | 1316.52–1327.35 | −22.10 / −2.27 / −23.88 | −22.55 / −2.70 / −23.81 |
| G176 ED-01 (EVT-10) | 1327.35–1414.89 | −21.81 / −5.95 / −9.96 | −22.23 / −6.48 / −9.86 |
| G177 PARATEXT | 1415.998–1423.09 | −29.65 / −8.15 / −66.36 | −30.09 / −8.58 / −66.36 |
| Insert 1a | 1215.56–1221.35 | −21.15 / −6.16 / −9.40 | −21.58 / −6.44 / −9.40 |
| Insert 1b | 1221.35–1229.23 | −18.91 / −7.56 / −7.17 | −19.34 / −7.30 / −7.10 |
| Insert 2 | 1229.23–1237.52 | −19.67 / −7.91 / −6.85 | −20.09 / −8.17 / −6.79 |
| Insert 3 | 1237.52–1248.9 | −22.86 / −6.53 / −9.57 | −23.29 / −6.51 / −9.54 |
| Insert 4 | 1248.9–1258.14 | −19.90 / −7.95 / −8.57 | −20.34 / −8.24 / −8.50 |
| Insert 5 | 1258.14–1269.02 | −20.96 / −7.94 / −8.07 | −21.38 / −8.05 / −7.98 |
| Insert 6 | 1269.02–1289.4 | −18.35 / −7.21 / −6.77 | −18.77 / −7.26 / −6.68 |
| Insert 7 | 1289.4–1305.3 | −19.39 / −7.16 / −6.45 | −19.81 / −7.48 / −6.38 |

**Reading the comparison.** The insert agrees closely on amplitude, shape and the prominence of the sides. Compare segments 3 and 6, a roughly 4.5 dB lift and a much wider presentation. Only the complete mix is measured. G155 gives −27.73 where both balances here are −37.13. For G176 the claimed peak and balance agree with the shorter 1336.01–1414.89 MP3 interval, −22.12 / −8.60 / −9.60. The louder peak in the full window occurs around 1334.08. G177's preview is strongly centered. Its reported floor cannot be substituted for the balance measure. G144–149 relate to the recap and event 01, G150–162 to 02, G163 to 03, G164–165 to 04, G166–168 to 05, G169–170 to 06, G171–172 to 07, G173–175 to 08 and G175–177 to 09 including the boundary test. The [Music volume](LLS_MUSICAL_DRAMATURGY_LEDGER_VOLUME_02.md#s3e09-musical-dramaturgy) grades the actions within which the little cues operate.

**Quiet, thresholds and zero.** Nonoverlapping complete 50 ms blocks, starting respectively at 565, 675, 1105, 1211, 1305 and 1419. Longest runs locally below −60 / −70 dBFS, in seconds on original stereo. For comparison the last columns give simultaneous literal zero, bounds in seconds at the named sites, also checked on the derivative.

| Site | Below thresholds | Original zeros | MP3 zeros rounded to μs |
|---|---|---|---|
| Cups | .75 / .30 | none | none |
| Eyecatch | 1 / .95 | 675.7735–676.506 | 675.778979–676.477 |
| Black | 1.45 / 1.40 | 1105.8335–1106.9785 | 1105.834979–1106.953 |
| White | 3.95 / 2.90 | none | none |
| Stage release | .50 / .35 | 1305.5735–1305.666 | 1305.574979–1305.653 |
| Tail | 3.50 / 3.50 | 1419.8535–1423.09 | 1419.862979–1423.09 |

The white passage is an especially strong counterexample. Even 1214.5–1215.5, averaging −130.66 dBFS, contains signal. E397 leads the apparent entry at about 1215.56. A quiet preceding interval including the caption start can still sound empty. Compare D109 and D128. The 1150–51 wait and 1098–1103 yard are different again. The latter averages −58.77, the command window 1103.06–1104.9 averages −24.25. For 1107.05–1150, 1150–51 and 1151–1211.5 compare original −28.23, −50.62, −24.16 with MP3 −28.67, −51.07, −24.60. The change across the address stands up much better than a claim of three absolute vacuums.

**Distance and color.** On the 48 kHz original mid, symmetric Hann over each stated interval, one-sided power divided by length times sum of squared window weights, frequencies lower inclusive, upper exclusive. For the phone voice at 664.8–666.3 the bands below 300 and from 5000 to 14000 Hz relative to 300–5000 are −21.7 and −18.6 dB. For 667.1–669.65, −10.3 and −14.7. At 989.4–991.8 the distant call gives −24.7 and −22.8. At 884.2–887.7 the comparison gives −28.5 and −18.6, so the lower band is weak in both and the particular contrast depends on the comparator. This supports caution about G270–271 even where a change of perspective is perfectly audible. At 1327.35–1336.01 and 1336.01–1414.89 the mid below 250 measures −32.20 then −26.16 dBFS. A change of instrumentation or the end of talk can do some of that work.

**A sound behind the count.** For 1098–1103 the four bands used in G268,498 (edges 70, 176, 1000, 3400, 12000 Hz) give −65.19, −62.89, −73.59 and −69.30 dBFS. The second is indeed strongest. For a different question use consecutive 25 ms Hann blocks. Compare the 5520–6000 Hz band with the mean dB of the two equally wide flanking bands. At least 10 dB above in 32/200 blocks here, 14/88 at 1064.6–1066.8 and 3/160 at 925–929. A check prompted by a repeated high chirrup, with the band chosen after inspection. Compatible with the sound the minority report picked out. Neither a blind detector nor an identification of the sound-maker. A bright peak around 5250 during the hit and reaction at 1088.5–1093.2 belongs to a different passage.

**Color through a cut.** 756.8–763.6 and 763.6–773.1. Accumulate power in 70–1300 Hz over complete 200 ms Hann blocks, nearest semitone at A440 reduced to pitch class, normalize each 12-vector to unit length. Side before vs side after .876, side before vs mid after .784. D and G prominent on both sides of the edit. G183's specific similarities are method dependent. These summaries cannot establish one key or a common meter over the audible rise of the singing, much less prove identities or differences of cues in G272.

**Counts and pace.** Mid, resampled to 12 kHz. 50 ms Hann STFT every 5 ms. Sum positive increments of log(1 + 500 × magnitude) in 40–5400 Hz, remove the mean and autocorrelate, normalizing by the zero lag. Strongest local peak between 55 and 180 hops for 783–791.5 is .499 at 500 ms. For 1081.5–1089.2 it is .433 at 525 ms. Check the actual attacks in 300–5400 Hz at source rate with the same timescale, local maxima at least 370 ms apart with 3% of maximum prominence or more. First sixteen from the 782.96–791.9 and 1080.4–1089.9 searches run 783.125–790.850 and 1081.045–1088.565, median steps 500 and 515 ms. Peaks include claps, feet and other voices. A close parallel survives, the exact tempo assertion does not. Returning to 40–5400 Hz, the strongest recurring steps for the insert, segment 6 and the ending after 1336.01 are 335, 340 and 500 ms. This supports the change in drive heard across the two numbers.

**Voices.** Same 12 kHz mid. Remove each 50 ms frame mean every 10 ms, Hann, normalized by lag-zero energy. Strongest autocorrelation peak at 13–120 samples with three-point interpolation, pre-window power above −48 dBFS and correlation at least .64. E379 passes 214/436, E388 134/479, E394 101/342. Median periodicities 299, 269 and 415 Hz. The corresponding comparison for Kanon, E317 against E346, gives 586 and 295 (198/293 and 110/319). Timing these windows by the cues yields directionally useful tests. In E428 only 19/209 pass, and a strong central short attack near 1310.675 need not coincide with a mouth opening. Heavy contamination and octave errors are possible even on much stronger material. No identity, mood, superlative or isolated performance level from this method.

### Paired tests within the accepted horizon

**Question.** G214,486 correctly reserve whether this is the opening exactly. G222,509 distinguish the household sounds from the beginning of the ending. Could material already available in the accepted episodes help? These checks follow documentary release. Their results do not belong to the first reading.

**Method.** Original Japanese stereo in S3E09 against the earlier full bundle MP3, mid and side separately downsampled to 8 kHz by polyphase filtering with half a second of extra context. Pearson correlation over every possible sample start in the reference interval. Use the largest signed value. Compare with the next best outside ±250 ms. Lag is reference minus current. A match indicates shared signal even though foreground dialogue, level or picture can differ. Failure to match does not establish unrelated cues.

**Opening against insert.** 181 one-second excerpts starting each half-second from 1215 through 1305 against S3E08 at 92–188. In mid 178, in side 179 choose a lag within 1 ms of −1120.036. First 178 in both, minimum correlations .851 and .744, minimum margins .155 and .274 to three places. A quarter second at 1215.25 fails, one from 1215.375 includes a strong match. No claim of sound over every instant. As a check on overcalling melodic resemblance, the two count passages in this episode at 1080–1091 against 781–793, same one-second window with .25 s step, give side maxima below .10.

**Picture comparison.** Match 2,163 successive images in [1215.2, 1305.4) to the closest timestamp in [94.5, 186) of S3E08 after subtracting 1120.036 s. Maximum timing residual 1 ms. GPU decode, 192 × 108 gray. Median of per-picture mean absolute differences .789 on a 0–255 scale, against 53.739 after shifting one sequence 24 pictures cyclically. At this alignment 1,573 give at most 3 and 511 over 12. Overlays, timing and credit changes can all contribute. These are neither counts of edits nor evidence of bit identity. Review of 36 paired color views at width 410 included the following controls.

| S3E08 seconds | S3E09 seconds | Comparison |
|---|---|---|
| 97.306, 102.853 | 1217.341, 1222.888 | Eleven before the decision in the earlier story. Center grouping shared. |
| 104.104, 105.063 | 1224.140, 1225.099 | Graphic figures of Natsumi and Sumire give way to the uniformed group with Mei pointing. |
| 109.985, 114.281 | 1230.020, 1234.316 | Title in both. Graphic Mei vs sisters in motion. |
| 117.951, 122.873, 125.459 | 1237.987, 1242.908, 1245.494 | Kinako's lead view and the movement through the two first-years recur. |
| 141.099, 143.185, 144.978 | 1261.135, 1263.220, 1265.014 | Palms, wink and Ren already there. Superimposed type differs. |
| 153.445 | 1273.481 | Earlier opening already credits the eleven. Compare the separate festival insert credit at 1383.173–1384 of S3E08. |
| 155.655, 156.531, 157.491 | 1275.691, 1276.567, 1277.526 | Running or dancing vs three outsized meals. |
| 167.459, 168.794, 169.961 | 1287.495, 1288.829, 1289.997 | Ren and Mei holding hands, then a difference at Kanon, then a corresponding call gesture. |
| 171.296–177.094 | 1291.332–1297.129 | Uniforms and bridge in both at matched samples. |
| 179.846, 180.597, 183.475, 185.143 | 1299.882, 1300.633, 1303.510, 1305.179 | Lift, spread and finish in common. Earlier bulletin board vs held stage. |

**Ending.** Current 1321–1332, half-second excerpts every .25 s against 1316–1340 in each of S3E07 and S3E08. All 43 on the side select respectively zero and −1.001 s within 1 ms. Against S3E07 the minimum match is .741, minimum margin .470. S3E08 has weaker individual matches. Also test 1320–1338 in seconds stepped by .25, reference 1313–1341. 68/69 and 69/69 side hits at the same lags. These tests cannot name a singer. They do show that the opening of the closing passage shares material well before the emphatic beat around 1327.35, under café talk and before the visual switch to the classroom. G's alternative continuous lead-in gains considerable weight. Neither title identity at the first trace nor a nine-episode fixed timing band follows.

### Decisions after the second critical review

C returned on the same assignment after the independent contribution, internal review and GPT freeze. This was an exposed check of the two accounts and proposals against earlier encounters and the new verification records. No extra firsthand witness claimed. C verified all 32 close picture sequences against the timestamps, the W38–64 coverage against the log and the grades of nine events against the draft. The critic’s report has SHA-256 `c8eaedf4c77e322c7294e87e8a9b2b1c96fb193c999284cb37a6e75dce213201`, the coordinator’s dispositions `eb5be9aa6af33c798d167251cd4b665bb2ce77987c5009d869370a5a34bf976c`, both bound with the reviewed draft on 15 December 2026 at 00:41:52 UTC under `b6c95d23751fc009d7faaba1fbfe140ee2b933f4e11c7e0869fb4d075ebaee86`.

* **Who speaks and who acts.** Accepted the corrections. Kinako gives her name, the two exchange greetings. Wien asks what Keke is after. Kinako seeks three games, with no agreement about counting the first one. Aria reserves the first taste for her teacher. Kanon hears the concern before interrupting the conclusion. Kinako’s sleepless frustration concerns an imagined failure to help. The personal standard comes next. Two seek instruction, three do the work, one calls for its renewal, two agree. One tentative appraisal spans E429–430. The family’s encouragement comes before its question.
* **What the task establishes.** The request covers formation and division of singing. The episode does not settle who allocated the parts. D084–090 and D135 preserve the order of the spoken assessment, Kanon’s question, the conditional display and the disclaimer. C withdrew reliance on the earlier pairing at the stone. Keep M3 at 06 and 08. Keep M2 at the other seven, including the speech and the ending, for the reasons and alternatives in the [Music record](LLS_MUSICAL_DRAMATURGY_LEDGER_VOLUME_02.md#s3e09-musical-dramaturgy).
* **What the camera and recording establish.** C-reach and E-join establish who reaches. W38 supports the heard sequence. The stage contacts, release inward and left index opening into a spread need different pictures, D055 and D116–119. The final fist is in another shot. Use D-food and G-rim with D117 to qualify C018’s general impression of laughter. D102 counts 25 ms intervals at the stated 10 dB criterion. D132 limits the spectral comparison. The display checks run from D068,072,079,083,089 and 124 to D129 for the plate, cropped sign, lanterns, work and site credits. D130 retains the small vocal sounds without assigning an extra line in the dialogue.
* **Names and references.** The five third-years, four second-years and two new members were checked against named cues, prior accepted state and the performance credits. The four involved in making the earlier song cross two years. Wien and Margarete refer to the same first-year. E8, E431–437, F1168,1204,1224–1225,1234,1241,1256 keep the school request, two spectators, menu and production roles separate. Preserve both Japanese title witnesses. No identification by recognition of a performer outside the episode.

**Exit.** All A01–20 have decisions, with no outstanding required observation supporting a current claim. See [D001–136](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_06.md#s3e09-accepted-source-specific-records) for the accepted register. D082 leaves the friends’ account of prior treatment unconfirmed. D136 carries existing questions, including advancement here and school, family and personal choices. The limits on small turns of speech, individual voices inside the song, exact sources of sounds, dates of meal images, control of the final formation and any technical improvement stand. No later evidence was used. The completed independent project stays separate.

Private working media were retained through this preparation. Release the reproducible viewing and measurement copies and work sheets only after verified Git receipt and readback. Keep source identities, calibration, time and crop records, observation and comparison material, both editions and their verification records. The owner’s sources remain unchanged.

### Recovering the reading before comparison

The first account is preserved in the episode file. Its last 101,174 bytes, including the final LF, are the original analytical body. SHA-256 `bbb3c39405a0f1c1bb9b0f729871d36bb2d9b4e2bc8daa63c4a672cd0e8d130c`. To recover the full frozen candidate, put the following header (restore the archive suffix by appending a period and lowercase zip immediately after the final s in the source_bundle value), terminated by two LF bytes, before those bytes. Use UTF-8 without a BOM. Together they have 103,335 bytes and SHA-256 `5b783be25790cd806344f94b5148cbd077647ec094153fe1f4a5c18df6df64d3`. The header records that stage alone.

```yaml
---
series: LLS
artifact_type: deep_reading
artifact_role: DEEP_READING
scope: S3E09
generation: V2.4
status: draft_noncurrent
source_boundary: Japanese-audio TV S1E01-S3E09
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
mutable_in_place: false
season: 3
episode: 9
episode_title_japanese: ザルツブルガー・ノッケルン
episode_title_source: F124
artifact_id: LLS_S3E09_DEEP_READING_V2
analysis_mode: prospective GPT continuation with independent contributions and internal review
source_bundle: LLS_s03e09_screenshots
source_sha256: 8dd447b180ff37269f3df7681fcd112e2c0fed3aebe5ad4255f8e639b62fc71e
source_bytes: 162739046
source_language: Japanese audio and corrected Japanese SRT with aligned broadcast text
semantic_evidence_boundary: S1E01-S3E09
future_semantic_evidence_used: false
entered_from: accepted through S3E08 at 41affdc18e17bc3afcd98af6f50ec70dcc628b24
analysis_method: LoveLiveSuperstar_Analytical_Method_V2.md v2.4
architecture_protocol: LoveLiveSuperstar_Multi_Document_Architecture_V2.md v2.4
inspection_lanes: [VIDEO_FULL_EPISODE_ESCALATION, CONTINUOUS_AV, JT, AF, AM]
retained_frames: 802
contact_sheets_reviewed: 0
program_audio_duration_seconds: 1423.09
audio_preflight_status: verified original Japanese stream 1 and complete bundle audio
audio_sha256: 57e9c8f1de1d9ac810fb04b0b00dcad82acdd31e8afc8c0a1b83d973257ae6b4
audio_codec: mp3
audio_sample_rate_hz: 48000
audio_channels: 2
acoustic_audit_status: original stereo and complete derivative checked at GPT freeze
auditory_perception_mode: timed program sound with sampled pictures and focused replays
source_lifecycle: owner originals retained externally
model_ledgers_updated: false
local_cleanup_status: private working material retained pending verification
retained_local_derivatives: calibrated viewing copy and supporting analysis records at freeze
transaction: LLS-AV-GPT-AUDIT-REC-01-S3E09
observation_freezes: 2a79aecf08f82f07910dafbadd313ff7cc4492466a43bec7ce027f8e4867c91a
blind_order_achieved: true
blind_order_scope: source roles through individual seals and this reading before its corresponding comparison
pending_av: A01-A20
---
```

<a id="s3e10-source-note"></a>

## S3E10 *桜小路きな子* source and reconciliation record

[Prospective GPT reading](../02%20Episode%20Deep%20Readings/Season%203/LLS_S3E10_DEEP_READING_V2.md) · [Reconciliation](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S3E10_GPT_AUDIT_RECONCILIATION_V2_4.md) · [Decisions](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_06.md#s3e10-accepted-source-specific-records) · [Music](LLS_MUSICAL_DRAMATURGY_LEDGER_VOLUME_02.md#s3e10-musical-dramaturgy)

### Admission and sources

The [music readback](../07%20Audits%20and%20Manifests/LLS_GPT_AUDIT_RECONCILIATION_STATUS.md#music-continuation-release) cleared the continuation hold before S3E09. This second new reading was admitted from `b3a1661b17b22a46d9c2655ed0d60a35dfb69f43` after its [audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/49432696477) and [unchanged head check](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/49434502836). Local gate receipt `fed8c7271c0da55d197082077025ec1058ca64e191a0ca08d1fbce134bc03946`. [PR 960](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/960) merged at `7527e16c` during the reading. Final branch head `cdcd10fb` also [audited](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/49436554981) with [unchanged housekeeping](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/49437687392). Same series tree `1eb98eef7d5d0acff7bf944659d5f118cf5169d2` on admission and after the local fast-forward to `6ab00d20`. No earlier GPT reading of S3E10 to audit. Only the current episode is protected from the corresponding independent interpretation.

| Source | Checks |
|---|---|
| Japanese program | neoDESU S03E10 Blu-ray, 368,716,034 bytes, SHA-256 `c342226edebba8b65e9f957ca11a20736684e0e7b691376b6a554cbb1a552662`. HEVC stream 0, Japanese opus stream 1 (48000 Hz, 2 channels). Duration 1,422.098 s. |
| Bundle | 172,492,430 bytes, SHA-256 `9ec7f0b22dc1c802b351a362c86665083271595b1f4b326d4e5c61d133d4bbc1`. 952 primary matches among 1020 files, including 950 retained pictures. F is the original frame number. NS indexes the retained list from 1. 88 references excluded. 3 of 4 matching Phase 0 rows have complete identity fields. No inferred fields. |
| Corrected Japanese | SRT, 35,828 bytes, SHA-256 `beab85bee07cf715391aed6dee27b36aecd4044d601d95e1ed3439be9c80898f`. E1–438, L00001–L01938, 438 distinct time intervals. E counts overlapping and nonverbal events. |
| Broadcast | WEBRip S3E10, member SHA-256 `9a22e66535709ea20518af90b982b7564b6b0407621edfabd7fc26f7b7cdb3f7`. Apply -2.660 s to this file. B numbers preserved. 437 intervals retained. For each E group take the nearest B start. After NFKC and removal of spacing, line breaks and style marks, 437 groups match in full and 0 by ordered subsets of simultaneous lines. Of those matches, 436 have both edges within 6 ms. Verify words at the scene. Two matching texts can have a common source. |
| Complete audio | MP3 28,443,233 bytes, SHA-256 `eadbf6dfe2157c49d99b9b117fde6a0ced01cf88c5e5f505e08887bdfe3c5f82`. Strict decode passed. At 18, 700, 1350 s compare 40000 samples per window at 8000 Hz. Maximum absolute lag 0.0 s. Normalized correlations 0.99966, 0.99990, 0.99893. A local clock check only. |
| Joint viewing | Private 960 × 540 H.264/AAC, SHA-256 `6215e467993422e432beffd6ec760f0f0d3ba36ab4c89a7f8e75ef2d086a007a`. RTX 3080 Ti CUDA decode and scaling, NVENC encode. 34,096 pictures from 0.0 to 1422.046 s. Maximum picture clock drift 0.0 s. All 68,260,320 original stereo frames retained before encoding. Ignore the 544 additional decoded AAC frames. The first-party tool reports 1422.09 s. Sound returns at 24 kHz with timed picture samples. Hashing and acoustic work on CPU. |

One of the archive's Phase 0 CSV records lacks hash, CRC, duration, cue count and frame count. Three complete records independently bind the ZIP. Use the Blu-ray clock from zero. The maximum observed departure of picture times from ordinal was about half a millisecond. A matched subtitle start is a navigation aid. The secondary file here is labeled WEBRip. The projection uses a 369-anchor fit. B1 starts 10 ms early on this projection. Excluded secondary cue 438 at 1420.100–1490.700 runs beyond the program. E438 itself ends eight milliseconds beyond the sound. A speaker label can be missing, malformed or followed by another speaker inside one row. Read the two texts as related witnesses. No English subtitle supplied a missing line.

### Personal encounters

`LLS-AV-GPT-AUDIT-REC-01-S3E10`, Q001–004. One repository-aware coordinator and integrator outside four separate GPT contexts. P principal and visual form, L Japanese language, behavior, relationships and performed voice, M musical dramaturgy, score and sound relations, C independent source criticism. Requested gpt-6.3-astra, extra high P, M and C, high L. The GPT-6 family description was visible. Exact model served and effort unverified. Mechanical work by scripts. First-party Video Understanding for timed picture and sound, original stills for detail. No new external commission.

Separate synthetic checks preceded episode access. Each read Japanese and individual coded stills, distinguished the spoken control from what appeared in writing, and tracked a moving disk, field changes and a late sound. P, L and C reported two of three brief pulses. M reported three. A short mark during green went unreported at the survey rate. Fine timing, counts and instantaneous actions therefore need their own checks. Personal episode probes below and their corresponding early, middle and late comparisons support navigation at about half a second in the passages tested. This is a limit on locating pictures, not sample-accurate proof of synchronization.

| Assignment and personal checks | What the reviewer actually inspected before discussion |
|---|---|
| Q001 P · P01 at 0–8, F10,105,662,712,1392 | S01–11b in 18 ordered windows at 0.20–0.25 pictures/s. All 333 survey pictures and 61 contiguous sound blocks. P01 and R01–44 bring the total to 148 pages, 1,097 of 1,098 pictures, 120 sound blocks and 17 original stills. R36 lost one image at 1158.000. R24 and R37 provide separate samples there and at 1158.032. Maximum 2.5/s. |
| Q002 L · P1–3 at 181,697,1127, F245,703,1062 | Japanese throughout. AV at 176–236, 319–367, 434–518, 669–759, 768–912, 948–1004, 1021–1195, 1311–1334, totaling 679 s. Ten diagnostic passages plus probes and returns to 1/s. 51 pages, 360 pictures, 50 sound blocks, six original stills. Other intervals text only. |
| Q003 M · P01–03 at 0,659,1313, F10,663,1295 | S01–15 at 0.25/s. All 356 survey pictures and 60 contiguous sound blocks. Three probes and 49 further windows up to 3/s. In all 186 pages, 1,410 of 1,813 pictures, 130 sound blocks and eleven original stills. All 403 omitted pictures are from repeat windows. X01–19 give further samples at affected sites. Neither omissions nor compensating samples count as inspection of a lost frame. |
| Q004 C · P01–03 at 56,659,1313, F85,664,1295 | Text in blocks, sometimes ahead of a targeted sound or picture, including closing text before the concert check. AV at 30–90, 176–248, 304–400, 443–791, 815–955, 1020–1336 and 1408–1422.09. Total 1046.09 s in 51 diagnostics plus probes and R01–43 up to 3/s. 103 pages, 1,164 pictures, 103 sound blocks, thirteen original stills. |

P and M each followed 34,130,160 samples at 24 kHz from zero through 1422.09, including opening, credits, preview and end. Contiguous sound with timed picture samples. Picture and sound pages can have different boundaries. No claim to see every animation frame. All four read corrected Japanese E1–438, checked the verbatim witness to the extent recorded in their roles and consulted the secondary text. P and L checked the full text against raw lines, M and C selected raw lines. All had administrative notice of a resumption and hold. Only P saw a screened packet of prior accepted evidence, SHA-256 `0d66fe3dc5280471227c5b12efd72f9ffeaedd922654ffb8e2e1b0abe7cb072d`, through S3E09. No other unit's raw ledger or prospective findings. No peer observations until the four source seals. The in-program preview supplies no later story evidence.

P sealed ten ordered captures at 01:33:26 UTC on 15 December 2026 under `fbbdbe2496162f85f5d07e0ab2f1cbd9edc3c2f84406c5370364fff8016528b8`. The question moved from who could direct the group through what the writer needed to who could hear her, whether she would stand and how people could answer. First synopsis at 01:56:04 UTC. Preserve the distinction between a chronological capture and a judgment after hearing the outcome.

The coordinator's W1–5 and W7–17 cover the program sound with timed pictures at 0.20–0.50/s. W6 was delivered at a context change and is excluded. W7 covers 396–492 afresh. W18–26 check caption gaps, the folded messages, recorder, entrance, applause and result at up to 2.7/s. W25 contributed the sound and twelve pictures. Exclude 22 other pictures despite delivery receipts. W26 supplies a separate 25-picture pass over 1304.46–1322.14. Native F238,418–419,572,585,587,589–590 also inspected. The correction at F418 replaces an early description of the poster as a pledge. It is a solicitation.

### Coverage and reading guide

Read intervening uncaptioned time with its neighboring passages. P1 means S3E10-P-O001 and likewise for L, M and C. R and X denote that reader's returns. The letters after L's R are its review labels. Numbers in the middle column locate observations of the scene or context. They include text observations outside the AV windows specified above. A row does not imply a whole re-view by every reader. W is the coordinator's separate pass.

| Japanese | Survey and independent observations | Issue |
|---|---|---|
| E1–10 | W1–2, P1 R38, L2, M1 R01 | Ren's attribution and white stage entrance. How broad is the delegation? |
| E11–25 | W2, P2 R01, L2, M2 R01–03, C1 R01 | Two screens. Is there a remote audience? Permission to worry. |
| E26–28 | W2, P3 R02, L2, M2 R03–04, C1 | Result text before the relay of syllables, contact and relief. |
| E29–57 | W2–3, P3–4 R02/R39, L2, M3 R04–07/X01 | Opening role after a qualifying live. Check singer credit against focus. |
| E58–70 | W3–4, P5 R03, L3 RA, M4 R07/X01, C2 R02–03 | A name in the pond, older writing and younger stakes. Request and assent. |
| E71–79 | W4, P6, L4, M4 R07–08/X01–02, C3 R03–04 | What the blank page fails to measure. Helpers in the doorway. |
| E80–85 | W4/W18, P7 R04, L4, M4 R08/X02–03, C3 | Overheard urgency, books and broken captions. |
| E86–100 | W4–5/W18, P7–8 R04–05, L5, M5, C4 R05 | Custom in a young school. Who needs time and who could be asked? |
| E101–115 | W5/W19, P9–10 R05, L5–6 RB, M5 X18, C4 R05–06 | A workload objection becomes rejection in the telling. Uneven reassurance. |
| E116–123 | W5, P10 R40, L5, M5, C5 R07 | Marker, public invitation and private name. No appointment. |
| E124–143 | W5/W7, P11 R06, L7, M5–6 R09, C6 R08 | Trying a technique and resisting the role of sender. |
| E144–156 | W7/W20, P12–13 R06–07/R41, L7–8 RC, M6 R09, C6 R08–09 | A refusal, a listener's smile, a hurried leave and a stop. |
| E157–167 | W7–8/W20, P13 R07/R42, L9, M6, C7 R09–10 | Advice becomes self-description. Appetite and the size of a gift. |
| E168–184 | W8, P14 R08/R42, L5, M7 R10, C8–9 R11–12 | Inside the box, then underneath it. Choosing the criteria for choosing. |
| E185–196 | W8–9/W21, P15 R09–11, L10, M7 R10, C9–10 R13–15 | Written prompts, an offscreen scale and ten written hands in the fox. |
| E197–202 | W9, P16 R11, L10, M7–8 R10–11, C10–11 R15–16 | Counting, a singular statement, chalk and the first line. |
| E203–213 | W9, P16–17 R11–13, L10, M8 R11–13/X04, C11 R15–20 | Drawing and a solo. The corridor listener's access has limits. |
| E214–223 | W9–10, P18 R13–14, L10–11 RD, M8–9 R13/X17, C12 R20–22 | Abundant words, admission of play, surprising office and retreat. |
| E224–239 | W10, P19 R15/R22, L11–12 RE/RD, M8–9 R14–15, C12 R22–24 | The visitor's conviction comes back as reason to ask. Space between them. |
| E240–249 | W10–11, P20 R22, L13 RE, M9 R15, C13 R24 | Anticipation of public failure, cut to real spectators on the street. |
| E250–269 | W11, P21 R16/R43, L14, M9, C14 | Looking for strength in a junior with plans to leave. |
| E270–287 | W11–12, P22 R16–17, L14–15 RF, M9 R16–17, C14 R25–26 | A reciprocal compliment and the younger critic's memory. |
| E288–296 | W12/W22, P23 R18, L16, M10 R17–18, C15 R27–28 | A raised foot, a recorder and one written phrase against two sung. |
| E297–317 | W12–13/W22, P24 R18–19, L16 G and later RG, M11 R18, C15 R28 for the threshold only | Last shift, plan, report at E304–305 and conjecture at E306 in L G, conditional celebration. |
| E318–337 | W13, P25–26 R20–21, L17, M11–12 R19/X16, C16 R29–30 | Birds and breathing. Candidacy, severe list, notebook number and picture. |
| E338–349 | W13–14, P26 R21/R35, L17–18 RJ, M12 R19–20/X05/X16, C16–17 R30 then S35 | Completed words and direction of support. Hear the gate exchange. |
| E350–357 | W14/W23, P27 R21/R23/R35, L19 RH, M13 R20–21/X05–07, C17 R31–32 | Appointment, three short calls, falling stand and a close prompt. |
| E358–370 | W14–15/W23–24, P27 R24/R36–37, L20 H/P3 then RK, M13 R21–22/X07–08, C18 R33 | Formal self-introduction, persistent doubt, return and bow. |
| E371–377 | W15/W24, P28 R25–26/R44, L21 RH2/RK, M13 R22–23/X08–09, C18 R33–36 | Applause grows from one visible pair of hands. Is the center named? |
| E378–383 | W15, P28–29 R26–27, L22, M14–15 R23–24/X09, C19 R36, S42 and R37 | Tower, projected title, English call with answers and acted pairs. |
| E384–391 | W15–16, P29–30 R27–28, L22, M15 R24–25/X10, C19 R37–38/R41 | Hands cross and gather. Changing bodies at center, crossing reply, break. |
| E392–400 | W16, P30 R28–30, L22, M15 R25–26/X10–11, C19 R38–39/R41–42 | Voices multiply as a familiar phrase travels. Return to the middle. |
| E401–403 | W16/W25–26, P30–31 R30–31, L22, M15–16 R26–27/X11–12, C19–20 R39–40 | Formation and last smile. From stage to waiting beneath a screen. |
| E404–408 | W16/W25–26, P31 R31–32, L22 RI, M16–17 R27–28/X12–13, C20 R43 | Second and finalist separated. Qualification and a new caller. |
| E409–425 | W16–17, P32 R32–33, L22, M17 R28–29/X13–14 | Two credited singers and a fuller school comedy. |
| E426–437 | W17, P32 R33–34, L22, M17/19 R29–30/X14–15/X19 | Visible title credits, year groups, last megaphone picture. |
| E438 and tail | W17, P32 R34, L22, M18 X19 | End of BD, ident and incomplete clock reach of last cue. No prospective use. |

Source envelopes P `6e2245eecfc25cd245efd7a5663527956cade2e00763e8007046d7d092241928`, L `6b628596a7673404fbe9b4bb689edaeb39202715c94a1604440077197d82fca9`, M `7d751be7203e3a67b18d611712f4af838315fc516ddb6dece6fa283e189aeec2`, C `f5561d8912891152ab4487c9db1f36a7b6a60e7deb1b7ec105273dc9529682cc`. All identifiers here are SHA-256. The coordinator checked the supporting hashes, page and cursor records, native references and sound spans. The 91 records were bound at 02:05:14 UTC on 15 December 2026 under `54ae39a47c899ebfedfa6299174f3e7ce788524fcf13d328bb84edd1f1d40323` before exchange. A digest identifies the record. It cannot verify a perception.

### Internal review before comparison

Following four independent source records, P considered the other observations. L and M challenged the reading in their fields. C received these exchanges as well as the original accounts and proposed changes. P then addressed the criticism. These exchanges were documentary and added no independent perceptions.

- **Language and attribution.** L separated the duty to make words from the task Ren recalls, the greeting and second reply in E61, an offer of office from consideration, and an intention to listen from a pledge. Preserve the joint coaching request even when told as a reason to heed one person. Keep the little time reassurance absent in print as a heard sense. The book has a back and front. Naming the finished lyrics does not depend on a handover.
- **Music and sound.** Keep M's diagnostic opening, two chances for the writer to hear practice and the late access of her own listener. The greater level at the interruption by the mic is a useful check on the impression that sound drops away. Fourteen full event proposals include three M3 interventions. The classroom act changes what can be heard and whom Ren will ask. At the lectern the actual address makes the listeners participants, the compositional interruption alone merits M2. In Tokyo material in a different order can be performed by eleven. Qualification is a separate decision. The twelve individual and group index updates distinguish what is done by each participant from what that action can mean.
- **Criticism.** C's strongest rival explains the opportunities particularly well. Several older members stand to benefit from having a younger member ready. One has seen a likeness before anyone asks her for a selection criterion. Keep pleasure independent of ambition, a request to consider independent of the initial demand, and the real differences between the two doubts. Disagreement, being prepared to be corrected and independently initiating a call all tell against mere compliance. Limited judgment of this speaker by particular people, no proof of general approval.
- **Corrections.** The early suggestion that Tomari states the same wish as Wien, that nobody uses Kinako's help and that the book changes hands are withdrawn. M withdrew photographic identity and P a strong numerical rank. W5's initial poster account yields to the visible invitation. P R28, alongside C R41 and M X10, covers the sung pickup. R29–30 alone would start too late. Use E212's tag for a reaction. Keep the handclaps, ring and the unassigned fragments subject to the tests below.

The principal's integrated manuscript has SHA-256 `87635a21d17bec3f33d17a27068e07e64841ddec17df7c44f8be9f84daf3c594`. Before this freeze the coordinator identified earlier line references, aligned the story heading, limited the claims about viewers, the vacancy, glass, result of the poster, group picture and performance, corrected the W25 time limit and removed suggestions of a further duet or missing earlier inspection. The original manuscript and the exact editorial changes remain separately identifiable. No comparison changes have been folded into this reading.

### Source and bundle sound

FFmpeg 8.1.1, stereo decode to float at 48 kHz, zero relative to decoded content. The MP3 stream start of 0.023021 s is metadata. Source Opus and gapless MP3 both yielded 68,260,320 stereo sample frames. The original decoded stream identifies as `fd4d3e353a20bb9a0a9a02d88b233bbf8f71b2d25d3182c6d048298c95ad1262` in interleaved f32le. Aligned L/R vector cosine in complete disjoint 2 s blocks with source RMS above 0.0005 and nonzero bundle sound gives 704 blocks with minimum 0.98288, fifth percentile 0.99273 and median 0.99929. A substantial match to a different encoding. Do not read phase identity or perfect sync into it.

All 98 source / bundle checks, SHA-256 of the retained measurement record `8d6651b8ee860ecad10ab544a214140cb65df43c24ca0b75c9c76b7f567fa872`. Values in dBFS, half-open seconds rounded to nearest sample. Square both channels in double precision and average their powers. Take 10 log10 of overall mean, maximum single-frame mean square and median power for complete 100 ms blocks from the left boundary, with linear interpolation on powers. Last column gives overall bundle level by the same method. Blocks and effects need not start on the same sample. A floor entry means zero power at that statistic.

| Seconds | Original | Peak | Block median | MP3 |
|---|---:|---:|---:|---:|
| 0–30.2 | -25.76 | -7.07 | -27.66 | -26.20 |
| 30.2–42.5 | -28.44 | -8.89 | -33.62 | -28.89 |
| 42.5–60.3 | -25.33 | -8.78 | -26.66 | -25.78 |
| 60.3–69 | -25.19 | -8.69 | -26.13 | -25.63 |
| 69–80.7 | -29.03 | -9.24 | -37.49 | -29.47 |
| 80.7–86.9 | -24.17 | -4.58 | -43.86 | -24.60 |
| 87–110 | -20.99 | -8.48 | -20.86 | -21.41 |
| 110–137 | -22.87 | -9.60 | -23.25 | -23.29 |
| 137–173.9 | -20.84 | -10.30 | -20.82 | -21.26 |
| 174–186.9 | -27.85 | -9.45 | -29.98 | -28.28 |
| 186.9–212 | -27.10 | -7.94 | -30.42 | -27.55 |
| 212–246.9 | -28.05 | -6.14 | -33.09 | -28.49 |
| 246.9–264.2 | -25.26 | -5.51 | -28.28 | -25.71 |
| 264.2–306.5 | -28.06 | -10.68 | -29.35 | -28.51 |
| 306.5–334.1 | -26.47 | -5.51 | -30.61 | -26.91 |
| 334.1–338.6 | -27.53 | -10.46 | -32.18 | -27.96 |
| 338.6–385.8 | -26.30 | -7.70 | -28.74 | -26.74 |
| 385.8–421.9 | -28.89 | -10.40 | -34.34 | -29.34 |
| 421.9–448.8 | -28.23 | -9.93 | -31.36 | -28.67 |
| 448.8–474.6 | -26.13 | -7.04 | -28.85 | -26.57 |
| 474.6–501.9 | -27.81 | -9.06 | -30.21 | -28.25 |
| 502–509.7 | -23.03 | -9.40 | -28.13 | -23.47 |
| 509.7–518.6 | -23.66 | -9.45 | -25.62 | -24.11 |
| 518.6–536 | -27.91 | -7.61 | -40.14 | -28.36 |
| 536–560.7 | -27.70 | -9.88 | -29.49 | -28.14 |
| 560.7–573.6 | -32.96 | -10.54 | -44.08 | -33.41 |
| 573.6–581.1 | -44.38 | -19.11 | -49.17 | -44.83 |
| 581.1–590.2 | -34.41 | -11.32 | -46.84 | -34.86 |
| 590.2–605.5 | -44.32 | -22.47 | -51.14 | -44.76 |
| 605.5–614.5 | -40.64 | -25.15 | -45.11 | -41.09 |
| 614.5–620.8 | -26.21 | -7.74 | -28.15 | -26.65 |
| 620.8–622.43 | -34.71 | -9.99 | -40.10 | -35.15 |
| 622.43–633 | -24.74 | -8.61 | -25.19 | -25.18 |
| 633–642 | -20.49 | -4.96 | -21.01 | -20.93 |
| 642–645.49 | -22.31 | -6.46 | -22.80 | -22.76 |
| 645.49–651 | -22.13 | -5.48 | -22.86 | -22.57 |
| 651–659.7 | -21.00 | -4.97 | -21.03 | -21.43 |
| 659.7–669.5 | -21.97 | -9.80 | -22.25 | -22.42 |
| 669.5–684.1 | -27.06 | -8.25 | -43.44 | -27.50 |
| 684.1–688.82 | -26.43 | -8.77 | -32.85 | -26.88 |
| 688.82–690.55 | -59.21 | -49.21 | -58.68 | -59.65 |
| 690.55–694.1 | -20.07 | -9.46 | -19.43 | -20.52 |
| 694.1–697.2 | -23.66 | -5.82 | -34.80 | -24.07 |
| 697.2–714.9 | -26.48 | -9.24 | -29.87 | -26.92 |
| 714.9–759.2 | -28.78 | -10.41 | -31.64 | -29.23 |
| 759.2–778.81 | -25.56 | -5.72 | -34.32 | -26.01 |
| 778.81–795 | -26.76 | -9.16 | -28.94 | -27.20 |
| 795–821.1 | -28.03 | -8.82 | -30.72 | -28.48 |
| 821.1–839 | -25.03 | -4.60 | -26.54 | -25.48 |
| 839–858 | -27.48 | -8.63 | -32.06 | -27.93 |
| 858–869.1 | -27.25 | -9.32 | -31.19 | -27.70 |
| 869.1–894.1 | -28.23 | -8.85 | -30.48 | -28.67 |
| 894.1–908.1 | -27.39 | -8.05 | -33.57 | -27.84 |
| 908.1–925.6 | -30.03 | -11.15 | -33.18 | -30.47 |
| 925.6–938.85 | -33.93 | -9.69 | -53.05 | -34.37 |
| 938.85–941.9 | -44.03 | -13.88 | -67.52 | -44.43 |
| 941.9–945.65 | -31.57 | -16.14 | -33.54 | -32.02 |
| 945.65–949.45 | -32.49 | -16.80 | -32.94 | -32.94 |
| 949.45–971.9 | -27.55 | -8.75 | -28.59 | -28.00 |
| 971.9–993.42 | -27.21 | -8.34 | -28.65 | -27.65 |
| 993.42–1004.3 | -28.62 | -11.02 | -39.02 | -29.06 |
| 1004.3–1008.62 | -58.08 | -20.98 | -68.05 | -58.53 |
| 1008.62–1015 | -38.52 | -16.56 | -42.54 | -38.94 |
| 1015–1021.65 | -32.81 | -10.24 | -45.36 | -33.25 |
| 1021.65–1029.97 | -27.85 | -7.41 | -34.00 | -28.29 |
| 1029.97–1041.12 | -25.97 | -8.84 | -27.73 | -26.41 |
| 1041.12–1064.55 | -25.74 | -7.37 | -28.08 | -26.18 |
| 1064.55–1088 | -27.03 | -7.97 | -29.35 | -27.47 |
| 1088–1097.8 | -27.26 | -6.05 | -39.89 | -27.71 |
| 1097.8–1115.3 | -25.86 | -4.08 | -28.66 | -26.31 |
| 1115.3–1118.2 | -24.40 | -6.74 | -31.24 | -24.86 |
| 1118.2–1128.6 | -27.23 | -3.66 | -35.02 | -27.67 |
| 1128.6–1144.6 | -23.18 | -6.00 | -24.36 | -23.62 |
| 1144.6–1169.82 | -21.65 | -4.29 | -23.51 | -22.09 |
| 1169.82–1172.65 | -20.35 | -7.48 | -19.81 | -20.79 |
| 1172.65–1174.48 | -41.63 | -13.14 | -54.64 | -42.09 |
| 1174.48–1188.59 | -29.47 | -5.70 | -31.22 | -29.89 |
| 1188.59–1194.91 | -27.83 | -8.77 | -30.19 | -28.26 |
| 1194.91–1200 | -37.60 | -18.21 | -56.45 | -38.01 |
| 1200–1206.36 | -68.84 | -51.94 | -146.82 | -69.29 |
| 1206.36–1213.1 | -19.99 | -8.83 | -20.45 | -20.42 |
| 1213.1–1219.3 | -21.19 | -8.94 | -21.59 | -21.63 |
| 1219.3–1231 | -22.03 | -9.17 | -22.78 | -22.48 |
| 1231–1243.6 | -20.40 | -8.78 | -20.89 | -20.84 |
| 1243.6–1257.9 | -20.52 | -9.76 | -20.79 | -20.96 |
| 1257.9–1261.7 | -19.95 | -7.46 | -20.42 | -20.39 |
| 1261.7–1277.8 | -17.93 | -7.38 | -17.86 | -18.36 |
| 1277.8–1289.3 | -18.85 | -7.81 | -18.98 | -19.28 |
| 1289.3–1302.3 | -22.04 | -8.66 | -21.94 | -22.47 |
| 1302.3–1304.6 | -70.47 | -52.34 | -87.85 | -70.91 |
| 1304.6–1316.85 | -58.61 | -31.17 | -65.11 | -59.06 |
| 1316.85–1321.73 | -17.33 | -3.04 | -18.10 | -17.76 |
| 1321.73–1331.8 | -20.27 | -1.67 | -22.45 | -20.70 |
| 1331.8–1335.1 | -21.04 | -9.43 | -21.40 | -21.47 |
| 1335.1–1367.3 | -21.83 | -9.23 | -21.94 | -22.26 |
| 1367.3–1378.1 | -22.74 | -10.01 | -22.65 | -23.16 |
| 1378.1–1415.8 | -21.72 | -9.98 | -21.62 | -22.14 |
| 1415.8–1422.09 | -29.02 | -7.79 | floor | -29.44 |

Overall levels are useful here precisely where a first impression can mislead. The effect that interrupts the entrance at 1115.3–1118.2 is exposed and slightly stronger on average than the preceding score and introduction. Applause spreads without reaching the previous flourish's mean. A local opening at 1257.9–1261.7 can coexist with a high overall level. The lower decile of the block powers falls from −22.80 to −31.34 dBFS in comparison with the preceding window. No power ratio can tell us who is singing.

For exact zeros use simultaneous zero-valued sample pairs in the decoded original. The extended interval 1203.8935–1206.6035, 130,080 frames, contains the lighted pavement. In contrast the very low 1302.3–1304.6 and 1304.6–1316.85 contain no such frames. The tail at 1418.7935–1422.09 contains 158,232. These tests concern the supplied stream, with no inference of silence in a room or absence of people outside the frame.

### What the freeze leaves to verify

All obligations below are pending. The decision about each observation requires a check of source, clock, re-view, sampling, support and analytical consequence. Repeated reports of a feeling do not establish private motives. The staged proposals cover all five cumulative homes and the musical events. None has been accepted here.

Use `SUBTITLE_DIVERGENCE_SUSPECTED` for possible omissions and conflicts. The relevant intervals are E11 at 32–35 (language only), E82–85 at 247–264, E106 at 332.88–338.49, E155–156 at 476–485, E217–219 at 684–700, E242 at 769–781, E272 at 863.88–866.78, E391–392 at 1257–1263, E407 at 1324–1330 and E437–438 through 1422.09. The two printed witnesses can share an omission. Preserve supplied text, separate audible meaning from exact words and check the manuscript independently. The spelling of a line alone cannot decide who said it.

The calibrated copy and records remain private at freeze. No source changes. The evidence index gives later dispositions.

### Audiovisual questions at the GPT freeze

A question first goes to the existing independent account. Many already have provisional answers in the source records. Verify the specific observations, test the rivals and retain the limit where the stronger reading has no support. No exact interval or physiological claim follows from an impression.

| ID | Inspection and consequence |
|---|---|
| A01 | 0–34, E1–11. Check speaker, words and scope of the recap assignment, responsibility for both newcomers’ aspiration, and the difference from S3E09 E222–230. Is any additional judged performance present? |
| A02 | 30–88, E11–28. Music 01 M2. Separate chant, language echo, polite reply, high plea, first starts. Check camera and screen users, turned face, objection and result evidence, score through the release. |
| A03 | 87–184, E29–60. Music 02 M2. Follow voice and pose changes through the opening. Check billing and last sound against the next name. Does this amount to a new district live? |
| A04 | 177–217, E58–71. Music 03 M2. Identify the requested work, the population expected to lead, the E61 second response and the pressure before the reply. Who asks again? |
| A05 | 214–267, E71–85. Music 03. Verify the doorway order, notebook distinction and shift from repeated phrase to urgent sound. What is missing around E82–85? What brings her to Nanami's attention? |
| A06 | 264–396, E86–126. Separate custom, obligation, turn at departure and actual refusals. Check picture change and compressed voices at E105–111. Poster gesture, signed appeal, promise and outcome. |
| A07 | 390–519, E124–167. Music 04 M2. Test E139 speaker, immediate refusal, support under the answer, E155–156 gap, tentative likeness, actual service and physical scale of the dessert. Does anybody play a song? |
| A08 | 519–573, E168–187. Who asks and diagnoses? Box handling, changed criterion, cut between two questions, difference between accepting help and obtaining an applicant. |
| A09 | 558–620, E184–201. Music 05 M2. Verify the exercise, glance before discovery, ten individual notes, counted restart, second glance and speech. Who leads, who could be listening, and what does timing support about cause? |
| A10 | 613–670, E201–213. Music 06 M3. Test chalk to singing, visible group, ellipsis, movement and changes of voice and accompaniment. At 655–665 locate Ren, intake and threshold. How much is in the room? |
| A11 | 670–760, E214–238. Music 06. Extra voice and break, turns at E222, fists, retreat, apology, competing explanations and smaller request. Has anything beyond an emerging song been completed? |
| A12 | 759–820, E238–259. Music 07 M2. Determine imagined failure versus real audience, name, laughter and outcry. Who suggests daily effort, who calls that strength and who calls on whom to lead? |
| A13 | 815–914, E259–287. Music 07. Check conditions on leaving and listening, E272 uncertainty, recalled voices, two admirations, difficult thanks and what carries over from S3E09. |
| A14 | 913–951, E287–297. Music 08 M2. Identify the action after Kanon's name and its limits as a precedent. Link breathing and pitch to the recorder and writing. Does anything prove a completed recording? |
| A15 | 949–1024, E297–324. Check speakers, especially the offscreen report and conjecture. Last shift, conditional audition and celebration. Is last replaced by best? Establish the changes of breath and environment. |
| A16 | 1022–1099, E324–350. Music 09 M2. Establish order of candidacy, self-attack, book presentation and acknowledgment. Compare photo across appearances. Resolve the support direction, who voices E345–346 and response. |
| A17 | 1098–1129, E350–358. Music 10 M3. Office and entrance. Check E353 split, ring and interruption, who controls the mic and what kind of help is present when the music returns. Compare the earlier imagined attempt. |
| A18 | 1126–1174, E356–373. Music 10. Assess the three uses of company, shift of register, doubt, listener cuts, duration of bow and what can be read on the page around 1156–1159. A possible difference from speech needs direct evidence. |
| A19 | 1168–1197, E370–377. Music 10. Identify the first emphasized clapper, spread and uptake. Who is credited with settling the center? What authority can that exchange bear? |
| A20 | 1195–1219, E377–380. Music 11 M2 and 12 M3. Check the transition, zeros and title. What can be located in the world of the venue? Compare the framing English exchange with E295–296. |
| A21 | 1219–1263, E381–392. Music 12. Compare the classroom language with the two pairs, the return of Kinako and the new words. Test crossings, hand contacts, vocal leads, thinning under the tower and the E391–392 join. |
| A22 | 1261–1305, E392–403. Music 12. Test circles, answers, sustained foregrounds, central gesture and last pose. What can be attributed and which audience response is audible before the result? |
| A23 | 1302–1335, E403–409. Music 13 M2. Measure the wait against 11. Separate the quartet and the photograph, place and qualification, excited turns and the caller at E407. Check what the arrow omits and how music returns. |
| A24 | 1322–1422.09, E406–438. Music 14 M2. Separate ending singers, depicted groups and insert credit. Follow alternating and joined portions, return of drawings, last sound and last picture. Test E438 against original stereo. |

### From the sealed reading to comparison

The four first records were bound at `54ae39a47c899ebfedfa6299174f3e7ce788524fcf13d328bb84edd1f1d40323`. Internal review preceded the complete GPT reading. At 02:42:17 UTC on 15 December 2026 this reading was sealed with evidence, dispositions, D001–075, character and music proposals and the outstanding questions above. Receipt `3131df0af295c3c1c81c1a82e59f6532452d2d1104e52bdf5a66d0d11449e9b9`, proposal `c401a1b6bbe2e8b88010858c809f2d998d29ec922d2815ac2672219fa34eb149`. See the recovery instructions below. The [decisions](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_06.md#s3e10-accepted-source-specific-records) include changes to these proposals and the later D076–165.

**Independent record.** Only then was the [Gemini episode](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S3E10_INDEPENDENT_AV_DEEP_READING_V2_4.md) released with the original [evidence index](LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX.md) I71 and I240–242, receipt `56c118a16723d553e6c20db8d8b525ab86a43adffe9cfb0568aa74bea08c4be6`. G1–432 by physical line including its English précis. The 122,255 bytes have SHA-256 `4434cd910406ae05c8b55f08788bd282310f53ec7738e3c9c68a3e23cff9db76` and Git blob `fce4d72be7ef0e4cd92c554c5b1b3bbc1a8b7227`. Japanese adjudication G76–416 at byte offsets [6554,112301), 105,747 bytes, SHA-256 `c775016c13225774c00d423f356029abed74ffe487a6994ae19782be603655a0`. Archive, video, corrected text and audio match by digest. No change of status for LLS-V24-IND-AV-01.

G66–72 give seven first records totaling 431,439 bytes in contexts 9ea0fd38, 779c82eb, a0466ad9, d3059c30, f860d704, 634d6aa1 and 2766cded in order, plus integration and critical records. Gemini 4 Neon inherited, individual effort unverified. Six overlapping 720p parts sampled about a second apart, separate stills and acoustic checks. Earlier pilot and three clock anchors, with reported concurrence after review. No independent verification of each observer. None of nine prefixes recovered among 27 documentary candidates and prior-run Git objects. Original reviewers unavailable. Read observations in G and I on their merits. No new external run. I71’s 971 pictures include 21 materializations. Current manifest 1,038 entries, 950 local images and 88 shared OP or ED references. All 96 distinct six-digit frame numbers in G occur in the local set. No independent certification of the additional 21.

P, L and M comparison records `0b7cbfd73068045ace9f5fb0740cd37883384f4d4934aae1d632a7e50a6eefd1`, `7023974695db18be6d76672ed221e2605979062ac46cbefd8f84e46a09c1e9aa`, `689885460e6766972450f464389bc04dacfaeaf21fa0ebeb59749cf77a109f53`. Existing review and bounded questions sealed at 02:54:11 UTC, `b8c18b587a74fd06d871e37b3eaee02c1a2dab865ad8b53f2d705c2ce32b2ef5`. The [reconciliation](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S3E10_GPT_AUDIT_RECONCILIATION_V2_4.md) maps G and I to the questions and their dispositions.

### Returns with both accounts in view

Timed visits by the coordinator on the same calibrated 24 kHz sound and sampled picture route. Audio pages meet throughout and at both bounds. Sampling gives requested pictures per second, resolution parameter and returned picture count. Each visit tests a particular part of the question.

| Return | Seconds | Sampling | Question |
|---|---|---|---|
| W27 | 1146–1167 | 1.1 / 206 / 24 | A18 text vs voice, third return and line of sight |
| W28 | 1171–1197 | 1.1 / 198 / 29 | A19 clap sequence, crowd and delayed exchange |
| W29 | 28–52 | 0.48 / 198 / 12 | A02 E11 two utterances, E15 reassurance and recording |
| W30 | 55–89 | 0.34 / 198 / 12 | A02 E25 and first relay, cut and attack |
| W31 | 176–210 | 0.34 / 198 / 12 | A03–04 E58–61 requests and reply order |
| W32 | 215–246 | 0.37 / 192 / 12 | A05 room exit, two notebooks and repetition, hand and fall |
| W33 | 243–266 | 0.5 / 176 / 12 | A05 E85 unprinted end, greeting and impact after turn |
| W34 | 296–313 | 0.68 / 184 / 12 | A06 reported decisions vs custom, steps |
| W35 | 330–342 | 0.9 / 176 / 11 | A06 E106 turn to unguarded thought, answer versus label |
| W36 | 393–418 | 0.46 / 198 / 12 | A07 title, offer and use of book, tray and breath |
| W37 | 427–456 | 0.4 / 198 / 12 | A07 E139 speaker and contrast to immediate refusal |
| W38 | 495–533 | 0.3 / 192 / 12 | A07–08 portrait, dessert and stinger, Shiki, Ren, box |
| W39 | 561–589 | 0.41 / 198 / 12 | A09 erasure, sound prompts and gaze, warm up |
| W40 | 602–628 | 0.45 / 198 / 12 | A09–10 last breath, count, chalk and solo attack |
| W41 | 632–672 | 0.29 / 216 / 12 | A10 E208 inflection and sound layers around door, first listener |
| W42 | 683–710 | 0.43 / 216 / 12 | A11 E217–222 reaction structure and ident, who resists |
| W43 | 735–784 | 0.23 / 198 / 12 | A11–12 post of trust vs help, then imagined audience, crash or cry |
| W44 | 852–872 | 0.58 / 198 / 12 | A13 E272 and invitation to listen |
| W45 | 871–915 | 0.26 / 206 / 12 | A13 E276–286 pronouns, hands and score overlap |
| W46 | 960–1006 | 0.25 / 198 / 12 | A15 E304–306 report, inference, pause and response |
| W47 | 1018–1043 | 0.46 / 198 / 12 | A16 E325 declaration, breathing, delayed score and book |
| W48 | 1074–1108 | 0.34 / 198 / 12 | A16 E345–346 speaker and last sound, speaker and adult at change |
| W49 | 1198–1221 | 0.5 / 200 / 12 | A20 onset vs title and recorder, orientations |
| W50 | 1221–1244 | 0.5 / 206 / 12 | A21 ownership and actual direction of two contact gestures and passage |
| W51 | 1243–1265 | 0.53 / 206 / 12 | A21 who pictured vs heard and E391–392 omission |
| W52 | 1262–1305 | 0.27 / 206 / 12 | A22 E395 and call, linked hands, lips vs recorder, tail |
| W53 | 1314–1338 | 0.48 / 206 / 12 | A23 E405–408 speaker split, gesture and lead |
| W54 | 1341–1376 | 0.33 / 184 / 12 | A24 possible voice changes and drawn counterparts |

**Additional picture checks.** The episode header counts archival contact sheets. Its zero excludes the new inspection sheets below. 164 local retained views including repeats on 148 different numbers. Fourteen excluded deliveries were followed by separate views of all fourteen at another scale. F1093 was also read turned 180 degrees. Eight earlier views in the S3E01 school office sequence and intervening café cuts to identify the adult, chiefly 165.54 s. Separate GPU batch decodes over the following 50 ranges. Inclusive picture times, all steps 41 or 42 ms, 4,831 positions with overlaps. Consecutive frames displayed in order in sheets, some reduced for display. Box is source width, height, x and y, followed where applicable by reduction width. Group names have letters and words. F followed by a number is still a retained picture. G followed by a number is still a documentary line.

| Group | Seconds | Positions | Layout before assembly |
|---|---|---:|---|
| A-relay | 79.621–86.086 | 156 | width 232 |
| A-plea | 65.983–69.528 | 86 | width 232 |
| A-answer | 185.977–189.272 | 80 | width 232 |
| A-lean | 201.618–207.332 | 138 | width 232 |
| A-fall | 234.526–240.699 | 149 | width 232 |
| B-offer | 430.639–433.475 | 69 | width 232 |
| B-shift | 525.734–532.282 | 158 | width 232 |
| B-glance | 572.030–577.577 | 134 | width 232 |
| B-draft | 659.033–663.496 | 108 | width 232 |
| B-crash | 775.024–779.779 | 115 | width 232 |
| B-run | 636.010–645.520 | 229 | width 232 |
| B-help | 1110.026–1113.988 | 96 | width 308 |
| C-reach | 890.139–894.685 | 110 | width 232 |
| C-raise | 932.431–936.060 | 88 | width 232 |
| C-report | 968.801–975.683 | 166 | width 232 |
| C-gate | 1087.336–1094.593 | 175 | width 232 |
| C-catch | 1115.072–1118.909 | 93 | width 316 |
| C-claps | 1172.421–1176.675 | 103 | width 320 |
| C-pen | 1156.072–1159.283 | 78 | width 308 |
| D-path | 1203.411–1204.370 | 24 | width 320 |
| D-tap | 1219.176–1224.265 | 123 | width 232 |
| D-escort | 1224.098–1228.894 | 116 | width 314 |
| D-cross | 1231.021–1236.694 | 137 | width 232 |
| D-join | 1258.257–1262.845 | 111 | width 308 |
| D-lip | 944.861–947.738 | 70 | width 256 |
| E-link | 1263.220–1267.266 | 98 | width 232 |
| E-trio | 1277.526–1282.573 | 122 | width 232 |
| E-line | 1283.407–1289.288 | 142 | width 232 |
| E-last | 1294.335–1301.926 | 183 | width 232 |
| E-result | 1316.023–1321.904 | 142 | width 232 |
| E-tip | 1328.744–1332.248 | 85 | width 232 |
| E-ending | 1334.375–1335.709 | 33 | width 232 |
| F-echo | 32.032–34.660 | 64 | box 1350:800:300:258,width 256 |
| F-reply | 41.541–44.294 | 67 | width 246 |
| F-hug | 84.584–86.962 | 58 | box 812:624:1108:102,width 300 |
| F-page | 560.977–563.730 | 67 | box 1210:560:20:311,width 372 |
| F-rub | 570.945–574.115 | 77 | box 1210:560:20:311,width 372 |
| F-chalk | 620.453–623.873 | 83 | width 254 |
| G-pond | 186.937–188.814 | 46 | box 730:540:418:95,width 322 |
| G-draw | 202.202–204.079 | 46 | box 1440:900:440:154,width 282 |
| G-fear | 774.899–778.027 | 76 | box 410:310:505:214,width 302 |
| G-boost | 1110.234–1113.654 | 83 | box 1614:590:306:70,width 394 |
| G-touch | 1221.095–1223.931 | 69 | box 1264:830:340:64,width 297 |
| G-rings | 1259.383–1260.843 | 36 | width 478 |
| G-hidden | 1267.099–1268.601 | 37 | width 356 |
| G-all | 1288.245–1289.830 | 39 | box 1920:732:0:348,width 572 |
| G-wait | 1308.265–1311.018 | 67 | box 672:486:898:110,width 312 |
| G-loud | 1315.022–1316.857 | 45 | width 248 |
| G-reply2 | 1318.776–1321.654 | 70 | box 1900:574:8:0,width 508 |
| G-turn | 1323.322–1326.784 | 84 | width 297 |

The coordinator bound these returns and proposed transitions at 03:39:31 UTC, `fe501abcdcf9303fc9e691852c7595efe9372722afa1cb98d3e9047c124377dd`. The following measurements belong to those returns.

### Tests of the prior sound map and delivery claims

Same clock as above. Decode both entire 48 kHz tracks to stereo float, arithmetic in double precision, half-open intervals rounded to nearest sample. These 107 checks use both G’s windows and alternatives around the disputed events, overlapping as needed. For orientation i1–i6 are the six divisions of the performance in G191–196. G labels are comparison points, not certifications of G’s segmentation or methods. First table gives stereo, mid, side and largest channel sample in dBFS. Average power across channels for stereo. Half-sum and half-difference for mid and side. Resolution record SHA-256 `6267ebf8a3377a119b4d181a74ea8f726ad7442d6c91172b4d235b4132c061be`.

| Locator | Seconds | BD Japanese | Supplied MP3 |
|---|---|---|---|
| G167 | 0.5–29.2 | −25.54 / −25.87 / −36.93 / −5.18 | −25.98 / −26.31 / −37.34 / −5.69 |
| G168 | 30.1–86.1 | −26.19 / −26.53 / −37.41 / −4.45 | −26.64 / −26.98 / −37.85 / −4.88 |
| G169 | 87.5–176.3 | −21.48 / −22.22 / −29.54 / −7.52 | −21.90 / −22.65 / −29.90 / −7.58 |
| G172 | 573.3–670.7 | −24.80 / −26.05 / −30.84 / −2.83 | −25.24 / −26.49 / −31.28 / −3.36 |
| G173 | 938.2–949.5 | −33.65 / −33.65 / −77.95 / −13.87 | −34.10 / −34.10 / −78.45 / −14.51 |
| G174 | 1097.6–1196.2 | −24.16 / −25.01 / −31.65 / −3.57 | −24.60 / −25.45 / −32.09 / −3.91 |
| G175 | 1196.3–1206.6 | −61.13 / −61.59 / −71.19 / −31.27 | −61.57 / −62.02 / −71.61 / −31.33 |
| G176 | 1206.6–1302 | −19.98 / −20.71 / −28.06 / −6.82 | −20.41 / −21.15 / −28.47 / −6.70 |
| G177 | 1301.6–1316.7 | −63.11 / −64.19 / −69.65 / −38.77 | −63.54 / −64.63 / −70.08 / −39.50 |
| ed | 1326.4–1413.2 | −21.45 / −21.86 / −31.93 / −1.59 | −21.88 / −22.29 / −32.27 / −1.73 |
| op | 87.004–176.35 | −21.51 / −22.24 / −29.57 / −7.52 | −21.93 / −22.68 / −29.93 / −7.58 |
| cue | 68–80.8 | −28.37 / −30.89 / −31.94 / −7.52 | −28.81 / −31.33 / −32.38 / −7.94 |
| zoom | 79.5–83.8 | −29.04 / −30.07 / −35.81 / −9.18 | −29.49 / −30.52 / −36.27 / −9.55 |
| tail1 | 85–87.5 | −22.11 / −22.11 / −62.38 / −4.45 | −22.55 / −22.55 / −62.83 / −4.88 |
| tail2 | 175–178 | −31.55 / −31.77 / −44.48 / −11.38 | −31.99 / −32.21 / −44.92 / −11.85 |
| pond | 177.5–214.5 | −26.90 / −26.91 / −62.94 / −6.13 | −27.35 / −27.35 / −63.38 / −6.50 |
| foot | 305–310 | −53.24 / −53.26 / −75.46 / −22.87 | −53.68 / −53.71 / −75.90 / −23.32 |
| sundae | 503–508.7 | −25.15 / −25.85 / −33.41 / −8.47 | −25.59 / −26.30 / −33.84 / −8.96 |
| G183 | 613–670.2 | −22.55 / −23.81 / −28.56 / −2.83 | −22.99 / −24.25 / −28.99 / −3.36 |
| warm | 577–581 | −50.75 / −51.99 / −56.79 / −35.87 | −51.19 / −52.43 / −57.24 / −36.33 |
| fox | 590.5–612.8 | −44.06 / −46.47 / −47.78 / −21.79 | −44.50 / −46.91 / −48.22 / −22.11 |
| count | 607.9–612.7 | −44.36 / −47.26 / −47.48 / −27.63 | −44.80 / −47.70 / −47.93 / −28.08 |
| room | 622–670.2 | −22.04 / −23.28 / −28.08 / −2.83 | −22.48 / −23.72 / −28.52 / −3.36 |
| room1 | 622.4–635.8 | −24.32 / −25.36 / −31.04 / −7.30 | −24.76 / −25.80 / −31.48 / −7.79 |
| room2 | 635.8–665 | −21.33 / −22.71 / −26.97 / −2.83 | −21.76 / −23.15 / −27.40 / −3.36 |
| hold | 665.3–668.7 | −20.38 / −21.07 / −28.70 / −8.16 | −20.82 / −21.52 / −29.14 / −8.63 |
| gap | 688.1–690.6 | −57.00 / −57.69 / −65.32 / −32.84 | −57.45 / −58.14 / −65.76 / −33.59 |
| long | 697–758 | −27.94 / −27.94 / −58.27 / −9.08 | −28.38 / −28.39 / −58.71 / −9.48 |
| deck | 783–857 | −26.90 / −26.91 / −52.60 / −4.57 | −27.34 / −27.35 / −53.04 / −5.00 |
| bridge | 856.5–938.2 | −28.65 / −28.84 / −42.39 / −8.04 | −29.10 / −29.28 / −42.83 / −8.49 |
| floorM | 938.2–942.2 | −45.20 / −45.20 / −76.10 / −13.87 | −45.61 / −45.61 / −76.63 / −14.51 |
| device | 942.2–949 | −31.56 / −31.56 / −79.17 / −16.13 | −32.00 / −32.00 / −79.61 / −16.61 |
| rest | 997–998.25 | −31.90 / −31.90 / −62.66 / −15.35 | −32.34 / −32.34 / −63.09 / −15.70 |
| chirp | 1004.4–1007.6 | −62.92 / −63.42 / −72.60 / −37.81 | −63.38 / −63.88 / −73.00 / −38.19 |
| hit | 1115–1119 | −25.63 / −26.90 / −31.57 / −6.28 | −26.09 / −27.37 / −32.01 / −6.74 |
| claps | 1172.7–1174.55 | −41.62 / −41.76 / −56.63 / −13.10 | −42.08 / −42.22 / −57.06 / −13.54 |
| hall | 1172.8–1196.2 | −29.33 / −30.17 / −36.86 / −5.54 | −29.76 / −30.61 / −37.25 / −6.27 |
| tower | 1196.4–1202.7 | −59.39 / −59.79 / −69.92 / −45.81 | −59.84 / −60.24 / −70.37 / −46.25 |
| G151 | 1202.715–1206.608 | −127.42 / −127.81 / −138.08 / −95.83 | −127.80 / −128.20 / −138.29 / −94.39 |
| start | 1206.608–1206.758 | −22.04 / −22.63 / −30.99 / −8.40 | −22.50 / −23.10 / −31.39 / −8.82 |
| i1 | 1206.6–1219.3 | −20.44 / −21.30 / −27.90 / −7.61 | −20.88 / −21.74 / −28.31 / −8.13 |
| i2 | 1219.3–1231.1 | −21.99 / −22.39 / −32.59 / −8.81 | −22.44 / −22.84 / −33.02 / −9.04 |
| i3 | 1231.1–1243.6 | −20.41 / −20.99 / −29.51 / −8.41 | −20.85 / −21.43 / −29.94 / −8.72 |
| i4 | 1243.6–1259.2 | −20.45 / −21.05 / −29.41 / −8.94 | −20.89 / −21.49 / −29.82 / −9.36 |
| i5 | 1259.2–1289.3 | −18.41 / −19.24 / −26.02 / −6.82 | −18.84 / −19.68 / −26.42 / −6.70 |
| i6 | 1289.3–1302 | −21.94 / −22.81 / −29.35 / −8.16 | −22.37 / −23.25 / −29.74 / −8.56 |
| thin | 1258.65–1262.75 | −19.35 / −20.18 / −26.92 / −6.82 | −19.78 / −20.62 / −27.32 / −7.52 |
| low | 1301.65–1303.45 | −59.74 / −60.61 / −67.12 / −39.42 | −60.16 / −61.03 / −67.54 / −39.74 |
| cold | 1304.6–1316.7 | −64.16 / −65.37 / −70.29 / −39.09 | −64.60 / −65.82 / −70.72 / −39.54 |
| cheer | 1316.5–1321.3 | −17.31 / −18.09 / −25.12 / −1.58 | −17.74 / −18.53 / −25.54 / −1.79 |
| cheer2 | 1315.5–1319.1 | −17.87 / −18.75 / −25.25 / −1.58 | −18.30 / −19.18 / −25.67 / −1.79 |
| arrive | 1326.4–1335.009 | −19.42 / −19.70 / −31.55 / −1.59 | −19.85 / −20.13 / −31.89 / −1.73 |
| tail3 | 1412–1414.25 | −48.51 / −49.16 / −57.09 / −30.49 | −48.93 / −49.59 / −57.45 / −30.72 |
| G156 | 1414.255–1416.373 | −121.89 / −122.98 / −128.44 / −96.07 | −122.82 / −124.18 / −128.51 / −95.86 |
| tag | 1418.64–1422.09 | −81.66 / −82.12 / −91.65 / −48.44 | −82.06 / −82.52 / −92.06 / −48.69 |

G167’s −26.31 and G176’s −21.15 closely reproduce the **mid** of the supplied version. Side in G176 also matches to two decimals. In the full stereo calculation Tokyo is about −20.41 there and −19.98 on the original. The difference is enough to make direct comparisons across sources misleading. For the low tower bed at 1196.4–1202.7, about 92.7% of one-sided original stereo spectral power falls below 250 Hz (both channels, sum across complete nonoverlapping 50 ms symmetric Hann windows, DC included). At 1304.6–1316.7 it is about 74.8%. A low-frequency majority neither rules out high sounds nor identifies winter.

**Voice tests.** Each cell gives stereo dBFS, retained over available frames, then lower quartile, median, upper quartile and an alternative median of periodicity candidates in Hz. Cue numbers locate the windows, some of which include another person or accompaniment. SD identifies the earlier reading’s numbered discrepancy. The longer van window is a deliberately mixed comparison. Mid polyphase downsample to 12 kHz. Remove frame mean and apply symmetric Hann, 50 ms every 10 ms. Strongest normalized autocorrelation local maximum at 13–120 samples, three-point parabolic interpolation, retain correlation at least .64 and unwindowed AC energy above −48 dBFS. Alternative chooses shortest qualifying peak at least .86 times the strongest. No inference of a singer or speaking voice directly from these numbers.

| Locator | Seconds | BD Japanese | Supplied MP3 |
|---|---|---|---|
| van | 949.5–1004.2 | −27.6 · 2759/5466 · 274.8 / 340.0 / 403.8 / 341.7 | −28.0 · 2754/5466 · 274.8 / 339.9 / 403.6 / 341.6 |
| E18 | 48.78–51.42 | −23.4 · 189/260 · 445.9 / 572.9 / 693.8 / 632.8 | −23.8 · 189/260 · 445.9 / 573.1 / 693.8 / 635.6 |
| E105 | 329.91–332.88 | −24.1 · 170/293 · 497.9 / 568.2 / 644.9 / 584.0 | −24.5 · 168/293 · 493.3 / 566.4 / 644.8 / 583.1 |
| E139 | 430.95–433.19 | −31.0 · 74/220 · 216.3 / 245.3 / 266.9 / 245.3 | −31.5 · 74/220 · 216.3 / 245.2 / 266.9 / 245.2 |
| E164 | 507.99–510.3 | −18.2 · 175/227 · 696.4 / 745.0 / 769.3 / 754.1 | −18.7 · 175/227 · 696.3 / 745.0 / 769.3 / 754.1 |
| E171 | 526.15–528.38 | −31.8 · 42/219 · 201.0 / 210.4 / 218.8 / 210.4 | −32.3 · 42/219 · 201.1 / 210.4 / 218.7 / 210.4 |
| E172 | 528.38–531.35 | −23.9 · 225/293 · 595.8 / 667.3 / 746.9 / 685.8 | −24.3 · 225/293 · 595.8 / 667.3 / 746.4 / 685.7 |
| E187 | 571.23–573.57 | −30.6 · 110/230 · 272.0 / 305.8 / 336.5 / 308.6 | −31.0 · 103/230 · 271.5 / 293.8 / 332.6 / 300.6 |
| E213 | 662.37–670.71 | −22.2 · 520/830 · 430.8 / 440.9 / 441.7 / 441.0 | −22.7 · 516/830 · 429.3 / 440.9 / 441.7 / 441.0 |
| E226 | 722.8–726.57 | −28.0 · 191/373 · 227.2 / 282.0 / 381.9 / 282.0 | −28.4 · 191/373 · 227.3 / 282.0 / 381.9 / 282.0 |
| E227 | 726.57–730.77 | −28.7 · 196/416 · 237.6 / 262.7 / 329.4 / 263.0 | −29.1 · 196/416 · 237.6 / 262.7 / 329.4 / 263.0 |
| E240 | 769.12–774.92 | −24.0 · 354/576 · 350.4 / 442.2 / 590.6 / 462.4 | −24.5 · 356/576 · 349.9 / 442.4 / 590.9 / 462.4 |
| E263 | 835.48–840.19 | −28.0 · 263/467 · 209.7 / 226.8 / 266.0 / 227.1 | −28.4 · 262/467 · 210.1 / 226.9 / 266.0 / 227.1 |
| E273 | 866.78–870.29 | −33.0 · 155/347 · 203.7 / 241.3 / 705.3 / 241.3 | −33.5 · 151/347 · 202.9 / 235.5 / 705.3 / 235.5 |
| E276 | 875.16–879.2 | −27.4 · 230/400 · 234.4 / 252.4 / 287.3 / 253.6 | −27.8 · 231/400 · 234.5 / 252.4 / 287.9 / 253.6 |
| E278 | 881.13–884.17 | −27.6 · 172/300 · 225.4 / 242.7 / 261.4 / 242.9 | −28.0 · 172/300 · 225.0 / 242.6 / 261.4 / 242.8 |
| E280 | 887.91–890.31 | −28.0 · 119/236 · 230.1 / 240.9 / 253.0 / 240.9 | −28.4 · 119/236 · 230.1 / 240.9 / 252.9 / 240.9 |
| E286 | 904.69–908.19 | −30.0 · 43/346 · 311.7 / 405.3 / 447.5 / 411.9 | −30.4 · 43/346 · 311.7 / 405.3 / 447.4 / 411.9 |
| E295 | 941.86–945.72 | −31.7 · 226/382 · 390.7 / 413.7 / 442.5 / 427.8 | −32.1 · 226/382 · 390.7 / 413.8 / 442.5 / 427.8 |
| E296 | 945.72–949.5 | −32.5 · 233/374 · 387.7 / 417.0 / 441.1 / 433.9 | −32.9 · 233/374 · 387.7 / 417.1 / 441.1 / 433.9 |
| E302 | 964.85–966.92 | −26.5 · 142/203 · 274.1 / 305.8 / 421.1 / 308.6 | −26.9 · 141/203 · 274.1 / 303.1 / 408.1 / 308.5 |
| E303 | 966.92–969.06 | −27.1 · 98/210 · 308.9 / 361.5 / 403.7 / 361.5 | −27.6 · 98/210 · 308.9 / 360.8 / 401.5 / 361.5 |
| E306 | 973.39–977.16 | −27.7 · 223/373 · 239.9 / 290.1 / 354.6 / 290.1 | −28.2 · 222/373 · 238.8 / 290.1 / 354.7 / 290.1 |
| E312 | 988.27–990.88 | −26.4 · 157/257 · 318.1 / 379.7 / 429.6 / 391.7 | −26.8 · 158/257 · 318.3 / 382.1 / 429.9 / 392.5 |
| E315 | 995.55–997.92 | −26.9 · 139/233 · 353.8 / 378.8 / 433.1 / 378.8 | −27.4 · 139/233 · 353.8 / 378.8 / 433.1 / 378.8 |
| E316 | 997.92–1001.79 | −27.6 · 184/383 · 295.9 / 335.2 / 433.7 / 336.0 | −28.1 · 184/383 · 295.9 / 335.5 / 433.7 / 336.0 |
| E325 | 1025.05–1028.65 | −25.2 · 226/356 · 242.6 / 379.1 / 464.3 / 400.6 | −25.7 · 223/356 · 239.2 / 379.5 / 465.3 / 402.4 |
| E345 | 1088.14–1090.78 | −29.1 · 112/260 · 280.8 / 295.0 / 310.1 / 300.0 | −29.6 · 110/260 · 279.8 / 294.9 / 310.4 / 299.0 |
| E346 | 1090.78–1092.72 | −24.9 · 165/190 · 294.7 / 436.3 / 486.2 / 499.4 | −25.3 · 165/190 · 294.7 / 436.3 / 486.2 / 499.3 |
| E348 | 1094.95–1096.89 | −25.9 · 105/190 · 390.8 / 436.9 / 460.2 / 438.9 | −26.4 · 104/190 · 390.7 / 435.8 / 460.1 / 438.0 |
| E356 | 1122.38–1125.08 | −27.3 · 137/266 · 197.6 / 275.4 / 329.2 / 275.4 | −27.8 · 137/266 · 197.6 / 275.2 / 329.3 / 275.2 |
| E357 | 1125.08–1128.59 | −24.1 · 38/347 · 146.9 / 185.0 / 449.2 / 185.2 | −24.5 · 40/347 · 146.9 / 184.9 / 327.2 / 185.0 |
| E358 | 1128.59–1134.39 | −22.3 · 232/576 · 302.5 / 383.2 / 423.6 / 384.3 | −22.8 · 234/576 · 301.9 / 380.8 / 423.3 / 383.1 |
| E361 | 1142.34–1144.57 | −24.7 · 62/219 · 272.3 / 387.3 / 428.7 / 387.3 | −25.1 · 62/219 · 272.1 / 387.3 / 428.7 / 387.3 |
| E369 | 1164.46–1166.39 | −19.5 · 50/189 · 481.7 / 495.6 / 504.1 / 495.6 | −19.9 · 50/189 · 481.7 / 495.6 / 504.1 / 495.6 |
| E370 | 1166.39–1169.9 | −20.1 · 62/347 · 467.8 / 489.0 / 501.4 / 491.9 | −20.6 · 61/347 · 469.4 / 490.4 / 501.8 / 491.7 |
| E385 | 1236.6–1240.41 | −20.2 · 16/377 · 678.4 / 735.0 / 847.5 / 735.0 | −20.6 · 16/377 · 678.1 / 735.2 / 847.8 / 735.2 |
| E405 | 1319.22–1321.69 | −19.4 · 81/243 · 539.5 / 610.7 / 796.0 / 613.6 | −19.8 · 82/243 · 541.0 / 607.3 / 791.8 / 612.8 |
| E26–27 part | 81.2–81.95 | −35.5 · 9/71 · 366.9 / 374.4 / 379.7 / 374.4 | −36.0 · 9/71 · 367.2 / 374.2 / 379.3 / 374.2 |
| SD1 | 248.8–251.2 | −26.5 · 123/236 · 210.4 / 473.9 / 529.2 / 484.2 | −26.9 · 122/236 · 210.4 / 474.0 / 529.3 / 484.5 |
| SD2 | 254–257.5 | −24.3 · 233/346 · 392.3 / 482.3 / 572.4 / 483.1 | −24.7 · 232/346 · 391.9 / 482.2 / 570.5 / 482.9 |
| SD4 | 261.4–263.6 | −25.9 · 140/216 · 378.8 / 409.5 / 581.7 / 414.8 | −26.3 · 140/216 · 379.9 / 409.5 / 582.8 / 414.8 |
| SD5 | 334.2–338.2 | −27.3 · 147/396 · 286.8 / 362.7 / 535.4 / 367.4 | −27.8 · 147/396 · 286.8 / 362.7 / 535.1 / 367.4 |
| E145 part | 449.2–450.67 | −26.0 · 80/143 · 378.2 / 402.5 / 418.6 / 402.9 | −26.4 · 80/143 · 378.2 / 402.4 / 418.6 / 402.9 |
| SD6 | 479.5–482.2 | −27.8 · 125/266 · 214.7 / 243.3 / 282.6 / 243.5 | −28.2 · 125/266 · 214.8 / 243.3 / 282.6 / 243.5 |
| SD7 | 603.2–605.3 | −38.5 · 59/206 · 221.1 / 430.1 / 554.0 / 440.3 | −39.0 · 58/206 · 221.1 / 326.0 / 553.8 / 440.3 |
| SD8 | 687.8–688.1 | −24.4 · 11/26 · 592.1 / 694.4 / 775.7 / 694.4 | −24.9 · 11/26 · 592.1 / 694.3 / 775.7 / 694.3 |
| E291–292 | 925.64–931.21 | −45.3 · 2/553 · 561.2 / 562.5 / 563.7 / 562.5 | −45.7 · 2/553 · 561.2 / 562.4 / 563.6 / 562.4 |
| E304–305 | 969.06–973.39 | −26.7 · 264/429 · 279.6 / 351.2 / 419.1 / 351.2 | −27.2 · 263/429 · 278.9 / 351.2 / 421.4 / 351.2 |
| E318–319 part · approach to running breath | 1008–1011.2 | −39.4 · 0/316 · — / — / — / — | −39.9 · 0/316 · — / — / — / — |
| SD10 | 1259–1262.6 | −19.4 · 76/356 · 331.6 / 344.3 / 388.0 / 344.6 | −19.9 · 77/356 · 331.5 / 344.4 / 387.5 / 344.4 |
| SD11 | 1326.5–1329.3 | −19.6 · 126/276 · 433.3 / 507.1 / 675.3 / 512.0 | −20.1 · 127/276 · 433.8 / 508.6 / 673.2 / 510.9 |

The short windows retain their measured endpoints. The window filed under `v320` includes the last .60 s of E318 and part of E319. E320 starts at 1012.43, outside it. No retained pitch estimate here says anything about E320. The window on Sumire’s auditions includes the report ending in E305. The earlier power table measures the peak of stereo mean square over a sample frame. The comparison table uses the largest channel sample.

Shiki’s result and Ren’s outcry separate conspicuously even though the exact pitch difference does not reproduce. Compare the few frames retained for E171 with the many in E172. SD6 is compatible with Ren’s relatively low reassurance, E306 with Kanon’s conjecture. A mixed cue cannot prove either allocation. E273 is a warning against claiming a personal minimum from this procedure. Its original central half extends from about 204 to 705 Hz. At the flight into the refrain, E385 and SD10 contain pitched layers besides the singer. For speaker decisions use the video and Japanese comparisons at D078–109, D113–125, D144–145 and D159–160.

### Boundaries and impacts

**Four representations.** From the complete decodes test both channels simultaneously for exact zero, then round 32768 times each sample to nearest even integer and saturate to signed 16 bits. Separately decode the MP3 to signed 16-bit PCM from the beginning. All seventeen selected intervals agree sample for sample between the two routes to the 16-bit bundle. The table gives maximal continuous runs near the two long rests and terminal black. Duration alone can hide which shot contains the beginning. SHA-256 `c2a41d559789acb0a9c604cbbe0b8fb414da3367a9fce4c2542b16e6360fc503`.

| Passage | Original float | MP3 float | Original to 16 bits | MP3 to 16 bits |
|---|---|---|---|---|
| Title on the ground | 1203.8935–1206.6035 (2.71) | 1203.8989792–1206.577 (2.6780208) | 1202.7148542–1206.6078542 (3.893) | 1202.7147917–1206.6078542 (3.8930625) |
| After ending decay | 1414.5135–1416.3685 (1.855) | 1414.5229792–1416.349 (1.8260208) | 1414.2567083–1416.3733333 (2.116625) | 1414.2552292–1416.3733333 (2.1181042) |
| Terminal black | 1418.7935–1422.09 (3.2965) | 1418.7949792–1422.09 (3.2950208) | 1418.6823333–1422.09 (3.4076667) | 1418.6827083–1422.09 (3.4072917) |

G151 and G156 match the indicated 16-bit representation to displayed milliseconds. Even so, the window [1202.715,1206.608) contains six nonzero sample frames of maximum magnitude one in that version. D-path shows the pavement replacing the prior view at 1203.661. The long 16-bit rest has already run for about .946 s then. The long float rest has yet to begin. Four earlier original float zero runs at 1203.4135–1203.4335, 1203.5335–1203.5535, 1203.6535–1203.7135 and 1203.7535–1203.8535 include one spanning the picture change. A short earlier G check near 1.8 s at the ending cannot be assigned to seeking alone from the available record. The proposed terminal start 1418.64 still includes values up to 120 in that 16-bit version. The usable part of E438 starts later at 1420.1, during sustained zeros. The last eight ms of the cue have no corresponding decoded samples. No extrapolation into the story.

Near the opening, the substantial 16-bit MP3 runs are about 86.942–87.527 and 176.467–177.555. These do not support 1.41 and 1.17 s. The original has no sustained comparable run before, about .935 s after and .6725 s across the ident at 696.8535. No simultaneous zero frames of the original in 688.1–690.6 or 995–1000. Zero is not −240 dBFS. No finite increase can be inferred from zero itself.

**Time and dynamics.** Measured on the original. Consecutive 5 ms power blocks in stereo and after fourth-order Butterworth high-pass at 1,800 Hz. Local peaks at least 7 dB prominent, above −80 dBFS, at least about 55 ms apart. These locate attacks, not the people responsible. Compare W34 for seven selected taps among the detected peaks. A stop could contribute to the final close pair. Times in seconds are 305.980, 306.740, 307.480, 308.230, 309.030, 309.740 and 310.115. Compare W28 and C-claps for hand closures about 1172.922, 1173.422, 1173.923, 1174.423, 1174.924. Nearby high-band peaks 1172.945, 1173.455, 1173.910, 1174.435, **1174.580**, 1174.910 at −36.2, −35.0, −35.4, −30.6, −35.4, −39.5. The extra attack falls inside the last visible cycle. These are selected coincidences from a larger set of peaks. Compare D125.

For the first hundred ms at each specified time, the Tokyo display has −67.6 at 1316, −69.8 at 1316.5, −56.0 at 1316.6 and −13.4 at 1317.5. One choice gives a 56 dB jump like G’s. That jump is neither at the very change of picture nor a general measure of the crowd. Compare G-loud and W53. The small reply to Ren earlier peaks near 688.03 and yields to a very low bed for about two and a half seconds before the cry. The van’s pause remains around −55 over roughly 997.3–998.3. Neither has to be empty to change how we hear a sentence.

### Three different kinds of musical relationship

**A moving sound can change our account of a voice.** D116 tests W47 against G145. A new attack after Ren’s intake is particularly clear. Yet across 250 ms windows beginning at 1022, 1023 and 1024 the side already has prominent components near 528, 528 and 1053 Hz at about −49, −51 and −47 dB peak respectively. Compare about −77 for the strongest 90–1800 Hz side peak at 1021. Sustained components pass under E325 then dip. The declaration has support before the reaction. In the earlier terrace conversation very little comparable side activity is evident up to 868, followed by sparse piano-like sound around the close of E273 and a much wider sound by 870. For the two high chirps use the windows at 1004.75 and 1006.75. Strongest 1600–8000 Hz mid components around 3.54 and 4.16 kHz there. These are local tests. No species or universal 4266 Hz.

Same 250 ms test on the long classroom ending. At 667.25 the mid peaks at 1763.25 Hz in 90–1800. Nearby components at 441, 881.75 and 1322.5 Hz, about −33, −25 and −24 dB peak respectively. Similar family across much of 665.25–668.75. The median of about 441 Hz at E213 is quite plausible. G183’s strong 881.8 is thereabouts too. The third multiple of 441 is a serious objection to treating 882 as the measured fundamental. Neither measure separates the voice from the accompaniment. Mean removed, symmetric Hann scaled by 1/3000 on FFT magnitudes, grid zero-padded to .25 Hz. This grid spacing does not measure accuracy. Record `7cad42d3c73b6755699890c4fb76279215dec4c36cfc3a208c9954953e5e8f1e`.

**Pulse and tonal resemblance.** Mid downsampled by four with polyphase filtering. Hann windows 600 samples, hop 60 at 12 kHz. Sum positive changes of log(1 + 500 times spectral magnitude) over 40–5400 Hz and separately 1600–5400 Hz. Mean-center and take autocorrelation divided by zero-lag value. Search local peaks at lags 55–180 in units of 5 ms. Broad and upper maxima respectively at 67 and 67 for the opening, 115 and 113 over 607.9–612.7, 76 and 77 for 1206.6–1302 and 100 and 100 for 1326.4–1413.2. Approximate rates 179, 104–106, 156–158 and 120 per minute. The count is brief. Tokyo’s broad correlation .576 at lag 76 competes with .539 at 153. The two classroom regions 622.4–635.8 and 635.8–665 give much weaker broad maxima at 72 and 86, .119 and .217. Avoid reading a single tempo off a local division, or the count through the whole solo.

To test the proposed transposition on both versions, compare only matched verbal units as well as the broader spans. Primary measure on the same 12 kHz mid. DC-removed 200 ms Hann windows stepped 30 ms, 8192 FFT, local peaks at least 9.5% of band maximum in 84–1500 Hz. Split magnitude by fractional semitone between adjacent pitch classes relative to 440, ignore frames below .000316 RMS. Normalize each vector by Euclidean length. Test all 12 circular rotations of the earlier material. Compare pooled mean vectors by cosine. Separately resample each matching unit to 64 vectors by linear interpolation, normalize again and average corresponding cosines. Reverse the latter sequence as a check against a lucky rotation. Supplementary bands 170–1000 and 65–300, side at 84–1500 and 115 ms mid at 100–1400. Tone record `6572f8510e36027ecc4067b544237efe1e2c6201ce0ed94a7a9507ec39b748fb`.

| Material | Earlier seconds matched to later seconds | Largest pooled, aligned, reversed on the original (rotation and cosine) |
|---|---|---|
| Verse | 622.42–627.7 and 627.82–632.72 to 1219.35–1224.18 and 1224.19–1229.03 | 10 / 0.950, 8 / 0.558, 10 / 0.591 |
| Joining | 633–635.24, 635.24–637.56, 637.61–642.95, 645.4–650.86 to 1259.24–1261.17, 1261.22–1265.61, 1265.6–1268.67, 1268.7–1271.9 | 8 / 0.969, 3 / 0.609, 3 / 0.616 |
| Tail | 650.9–654.56, 654.56–656.44, 656.45–659.65, 659.7–662.27, 662.37–669.3 to 1277.67–1280.91, 1280.92–1282.48, 1282.5–1283.98, 1284.04–1285.58, 1285.6–1289.28 | 8 / 0.955, 8 / 0.677, 8 / 0.632 |
| Refrain | Joining plus tail | 8 / 0.974, 3 / 0.635, 8 / 0.635 |
| Recorder | 942.18–945.38 and 945.6–948.86 to 1213.1–1215.83 and 1216.15–1218.91, again to 1289.32–1292.26 and 1292.64–1295.22 | 10 / 0.776, 10 / 0.356, 10 / 0.365 |
| Comparison | 590.5–612.6, 470.2–489.6, 857–880 and 1021.5–1064.2 each against 1259.2–1289.3 | 7 / 0.947, 3 / 0.516, 3 / 0.526 |

For the refrain the main aligned +3 narrowly beats +8 (.635 to .619), while the reverse peaks at +8 with .635. The same ordering returns in the MP3. The shorter window and the 170–1000 Hz band favor +8 even when aligned. The tail alone shows better order sensitivity. A pooled control as high as .947 is reason to distrust pooled similarity on its own. Rotations are modulo twelve, without a register or direction. Against Krumhansl–Kessler major and minor profiles (Pearson, mean vectors across the actual windows), the main method favors G major at 622.4–633 and A major at 633–669.3. Tokyo opens and closes with F major favored. The aggregate 1259.2–1289.3 favors C with F winning some alternative bands. Speech under the message and on the terrace complicates any inference of a theme from a center. Retain the verbal and audible return. The tests do not establish the specific harmonic account proposed in G181–185 or one directed interval for the whole return. The further questions of take identity and distribution of work require other evidence.

### Shared signals and pictures

For each tested interval compare the current original stereo with the corresponding complete MP3, including within the same episode. Use a half-second of context to either side, polyphase resample to 8 kHz, mid and side separately. Maximize Pearson correlation against every possible reference start, compare next best outside ±.25 s. Lags in seconds **added to current time**. A peak alone can be uninformative, especially on sustained tones.

- **Opening.** Current starts 87–176 in half-second steps, one second at a time, against 92–189 in S3E08 and 1211–1309 in S3E09. All 179 on both channels match within 1 ms at +8.008 and +1128.044 respectively. Minimum mid and side correlations .986 and .920, .854 and .709. All 2,157 pictures from 87.004 to 176.927 also pair with S3E08 on the earlier lag with mean absolute luma difference below three codes. Compare the full check 86.7–177, median .297 versus 52.05 shifting the reference circularly by 24 frames. Native source PTS, nearest frame, 192 × 108 grayscale. Visual identity to the S3E09 competition version is not implied.
- **Instruction remembered.** Corrected search at 868–876 against 994–1006 of S3E09, half-seconds stepped .125. Discard the initial 1100–1200 reference search which missed the lesson request. At 870, 870.5 and 871 the best mid lag +127.72625 gives .926, .860, .917. At 872 and 872.5 lag +127.809625 gives .988 and .981. From 873 to 874.5 every .5 s, +128.059875 gives .961–.983. The side does not track those matches. Strong evidence for returning parts of both pupils’ earlier sound under a changed setting. No claim about how the production isolated the voices.
- **Same episode.** 620–668 and 942–949 against 1206–1302, 1 and .5 s lengths stepped .25. Neither mid nor side maximum exceeds .34. Additional 1 s tests stepped .5, 860–878 against 1029–1097, 470–491 against 855–935, 590–609 against 615–666 and 563–573 against 449–496. An isolated side match as high as .822 at 868.5 competes with .736 elsewhere and lacks a continuing common lag. No strong positive case here for reuse of the same complete signal. Melodic similarities can survive these differences.
- **Ending.** 1321–1332 in half-seconds stepped .25 against 1316–1340 of S3E08 and S3E09. All 43 side matches within 1 ms at 0 and +1.001 respectively. Additional .25 s test stepped .125 against 1299–1340, side correlations .794 and .801 at 1324, .840 and .841 at 1325.5. Compare the clear rhythm around 1326.4. In the visual check 1321.4–1339 at +1.001 against S3E09, 96 matching pictures under the same criterion from 1335.000–1338.963. The earlier common material comes under speech. The first identifiable beat and first identifiable shared signal answer different questions.

The matched images and sounds support D082, D109 and D146. No result assigns individual vocals, makes playback an event inside the story or determines an episode-invariant number of seconds.

### Decisions after the second critical review

The original C returned after the GPT freeze and both comparisons. After an interruption C resumed the same documentary check of the same proposal, drawing on the earlier independent inspection, Japanese text, accounts, proposals, returned observations and measurements. C’s first inspection still has the limits recorded above. C checked transmission of the 98 original and 107 later windows against the records and recovered both the earlier body and complete reading. This adds no independent hearing of a return and no personal inspection of the coordinator’s new pictures. The proposal (`998650549117aee76193a6109fe89670460db2b86b6b1d01779674ca9d4c76e6`), critique (`8fe8875d12a4960f981937068527bd3da26442839525f674b5de0fbac7b2ac7f`) and dispositions (`d38789a745a4b53c4385baa4d7f5caaa0391fbc1245d6b3487b6a11df9c34f03`) are bound at 04:15:42 UTC on 15 December 2026 under `6f13f332840951adf7b7414c0ef6a63ecebccb9903225b178722fa9326e9c9b8`. The [current register](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_06.md#s3e10-accepted-source-specific-records) and [reconciliation](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S3E10_GPT_AUDIT_RECONCILIATION_V2_4.md) apply these decisions. Use this note where the record of earlier work points to an observation that was subsequently narrowed.

* **Representing the other account.** Corrected the proposed comparisons at D078–079,083,097,102,120,126. The echo need not be a single bilingual turn. G118 already sees nerves. The two seniors have different parts in making the request. The school procedure is absent from view. G293 tests what its omission means. G109,134,183,373 make the important distinction between what Ren witnesses and what the program gives us to see and hear. They place Ren near the end. G314 already presents first place as inference and G371 corrects ownership of the gloves. Keep the arguments where they survive, including G’s warning about work concentrated in one person.
* **Attribution and reference.** Checked the first synopsis, house, street, gate, desk, assembly, performance, two verdicts and exit against the named cues, credit observations and prior state. Extended the sample to all major relationships and the music changes. D052 revises the early description of three classmates backstage. Their shared year and voices do not locate them with the two people in the wings or establish a common homeroom. Kinako refuses the proposed topic, Ren recognizes a likeness, Kinako understands the link later. Margarete recommends Kinako before we hear both earlier pupils. Her wish to help is reported in retrospect. The first critic’s internal account of which side of the book faces Ren is withdrawn. The title faces Ren. E332 already includes みんな. E334 names the group, E335 adds the school, E339 returns to the word. Ren introduces Kinako. A hand is on the paper during E366–367. The other pupils’ objections remain individual. After the collective E404 reaction two girls share E405. See D040,048–059,063,071–072,093,106–109,117–126,140–145.
* **Where to look.** C R28 ends at 951, L RG starts at 981. Use L G with W46 for the middle of the van conversation. C R30 ends at 1085. Use C S35 with L RJ and W48 at the close of the gate exchange. L H and P3 cover the speech opening. C S42 precedes and overlaps R37, which begins after the first pair’s palms meet. Compare W50 and G-touch. In the [Music ledger](LLS_MUSICAL_DRAMATURGY_LEDGER_VOLUME_02.md#s3e10-musical-dramaturgy) find the recap, council and van interludes and boundary after event 14. The early trials and their later returns meet in 06,08,12. M3 at the board, lectern and Tokyo performance, M2 for the other eleven events. The proposal to equate attention to a center with a single rule of selection is declined.
* **Measurement and credit.** Separate brief zeros from the long run, power from channel peak, a low core from the surrounding wait, regular impact positions from sole clapper, reversal from forward melodic matching, and membership in a credit from a singing part. A similar maximum with the refrain reversed matters to D155 even if it does not explain the heard return. D148 counts eight selected ending credits. No fixed lead for all editions follows from this comparison.

### Questions carried at this boundary

These are the questions in G320–328, mapped here to D163 and the current [state record](LLS_CHARACTER_STATE_LEDGER.md). They identify limits of the episode. They do not assign findings to later episodes.

| G | What it leaves open | Treatment through this episode |
|---|---|---|
| 320 | Final and more time together | Qualification is secure. The call is an aim, D142–145. |
| 321 | Keke’s course and family approval | Retain her S3E06 Beijing statement and the subsequent wish to perform. The van scene does not say what happens. |
| 322 | Ren’s plans | Probable conjecture by Kanon at E306. No declaration by Ren here, D113. |
| 323 | Tomari’s own dream and a creature’s name | A small design like her sister’s and a message with a different ambition do not give either answer, D100. |
| 324 | Family test, response to solicitude and departure | Margarete states a plan. Her attachment to the school and reception of advice cannot settle the earlier conditions or her eventual choice, D038–041,107–109. |
| 325 | What Kanon and others have yet to communicate | Earlier questions retain their earlier scope. This disclosure at the van has its own timing, D114. |
| 326 | Secretary on the page | Legible in the insert. Career history, intention and adaptation of a draft are separate, D123. |
| 327 | Leadership of the club | Keep council office, lyric commission, stage center and answering a call apart, D120,126,145,161. |
| 328 | Distribution of council work | Nothing yet establishes who will share the daily tasks, D097,161. |

**Exit.** A01–24 have decisions. No accepted claim depends on an outstanding required observation. The exact personal share in musical creation (D156) and the continuing questions (D163) remain OPEN. Local qualifications include a covered hand, readings of a page, a brief vowel, heavily mixed voices, precise sources of sound and what happened offscreen. Do not reconstruct omitted speech in the text. The separate independent run remains frozen. Retain the supporting observations, comparison, decisions, manifests, clocks and reproduction instructions. Release only expendable viewing and measurement copies and inspection sheets after publication and verified readback.

### Recovering the reading before comparison

The first account is preserved in the episode file. Its last 84,913 bytes, including the final LF, are the original analytical body. SHA-256 `6c01e25be5ec9c3ce412aa342ba37cd262d29432c6426a8cbab020b5de08ba2e`. To recover the full frozen candidate, put the following header (restore the archive suffix by appending a period and lowercase zip immediately after the final s in the source_bundle value), terminated by two LF bytes, before those bytes. Use UTF-8 without a BOM. Together they have 87,064 bytes and SHA-256 `f89f0243cca4c3ffa251479fee1a28f3008e3f18fb9ead2e7dd27313e9b9218a`. The header records that stage alone.

```yaml
---
series: LLS
artifact_type: deep_reading
artifact_role: DEEP_READING
scope: S3E10
generation: V2.4
status: draft_noncurrent
source_boundary: Japanese-audio TV S1E01-S3E10
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
mutable_in_place: false
season: 3
episode: 10
episode_title_japanese: 桜小路きな子
episode_title_source: F238 and F245
artifact_id: LLS_S3E10_DEEP_READING_V2
analysis_mode: prospective GPT continuation with independent contributions and internal review
source_bundle: LLS_s03e10_screenshots
source_sha256: 9ec7f0b22dc1c802b351a362c86665083271595b1f4b326d4e5c61d133d4bbc1
source_bytes: 172492430
source_language: Japanese audio and corrected Japanese SRT with aligned WEBRip SDH text
semantic_evidence_boundary: S1E01-S3E10
future_semantic_evidence_used: false
entered_from: accepted through S3E09 at b3a1661b17b22a46d9c2655ed0d60a35dfb69f43
analysis_method: LoveLiveSuperstar_Analytical_Method_V2.md v2.4
architecture_protocol: LoveLiveSuperstar_Multi_Document_Architecture_V2.md v2.4
inspection_lanes: [VIDEO_FULL_EPISODE_ESCALATION, CONTINUOUS_AV, JT, AF, AM]
retained_frames: 950
contact_sheets_reviewed: 0
program_audio_duration_seconds: 1422.09
audio_preflight_status: verified original Japanese stream 1 and complete bundle audio
audio_sha256: eadbf6dfe2157c49d99b9b117fde6a0ced01cf88c5e5f505e08887bdfe3c5f82
audio_codec: mp3
audio_sample_rate_hz: 48000
audio_channels: 2
acoustic_audit_status: original stereo and complete derivative checked at GPT freeze
auditory_perception_mode: timed program sound with sampled pictures and focused replays
source_lifecycle: owner originals retained externally
model_ledgers_updated: false
local_cleanup_status: private working material retained pending verification
retained_local_derivatives: calibrated viewing copy and supporting analysis records at freeze
transaction: LLS-AV-GPT-AUDIT-REC-01-S3E10
observation_freezes: 54ae39a47c899ebfedfa6299174f3e7ce788524fcf13d328bb84edd1f1d40323
blind_order_achieved: true
blind_order_scope: source roles through individual seals and this reading before its corresponding comparison
pending_av: A01-A24
---
```

<a id="s3e11-source-note"></a>

## S3E11 source and reconciliation record

[Prospective GPT reading](../02%20Episode%20Deep%20Readings/Season%203/LLS_S3E11_DEEP_READING_V2.md) · [Reconciliation](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S3E11_GPT_AUDIT_RECONCILIATION_V2_4.md) · [Decisions](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_07.md#s3e11-accepted-source-specific-records) · [Music](LLS_MUSICAL_DRAMATURGY_LEDGER_VOLUME_02.md#s3e11-musical-dramaturgy)

### Admission and sources

The [music readback](../07%20Audits%20and%20Manifests/LLS_GPT_AUDIT_RECONCILIATION_STATUS.md#music-continuation-release) cleared the continuation hold before S3E09. This third new reading started on `78381b9da710735efb6e68b109f3e5cd39b4d313` after its [audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/49462941538) and [unchanged housekeeping](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/49464071684). [PR 963](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/963) still open at entry. Prior gate `b5cc6199cc82dd78f5b1821753b2d3c8a1ed88be6fdc87c0d2af7ad8ea955d22`, title tree `14702f792b59c6485e1c8f6d8cd4bfa358d00d6b`. Byte checks against the run baseline preserve all 74 frozen witnesses. Thirty earlier projections checked, including the two administrative warnings in season two held out of the reading contexts. No corresponding historical GPT episode to audit. The independent interpretation remains separate pending review.

| Source | Checks |
|---|---|
| Japanese program | neoDESU S03E11 Blu-ray, 546,058,250 bytes, SHA-256 `2a5937155028db9e236728f598441c92086883743e26d19df3ece8eec5185fd5`. HEVC stream 0, Japanese opus stream 1 (48000 Hz, 2 channels). Duration 1,423.098 s. |
| Bundle | 178,437,395 bytes, SHA-256 `57cc79eb183b654045bbea2ca4c940f58f8ecbb1fcf5f4640b2705d8ed16468a`. 864 primary matches among 928 files, including 862 retained pictures. F is the original frame number. NS indexes the retained list from 1. 87 references excluded. 3 of 4 matching Phase 0 rows have complete identity fields. No inferred fields. |
| Corrected Japanese | SRT, 33,953 bytes, SHA-256 `2dbe3525d717ee5ffab3cd0d92a886367c2b07093e008364dd2691be05acf376`. E1–417, L00001–L01829, 417 distinct time intervals. E counts overlapping and nonverbal events. |
| Broadcast | WEBRip S3E11, member SHA-256 `b12138e61bbfe2895b42a439504ec5a13d09698fed5cff226000a36775f37d19`. Apply -1.720 s to this file. B numbers preserved. 416 intervals retained. 335 fit anchors. B1–416 match E1–416 in normalized body with both ends within 6 ms. The last extra E417 music sign matches the text of B416 again by nearest retained start. No second timing match. The captions are related evidence. |
| Complete audio | MP3 28,463,393 bytes, SHA-256 `69a1f1f632c4c7c552b023efa7da82cc1411e3708b41248c35d77183e04fcebd`. Strict decode passed. At 18, 700, 1350 s compare 40000 samples per window at 8000 Hz. Maximum absolute lag 0.0 s. Normalized correlations 0.99968, 0.99951, 0.99900. A local clock check only. |
| Joint viewing | Private 960 × 540 H.264/AAC, SHA-256 `06b7df37c65367edadc8bd820c7af71ba9f2462ce0c932b5855d609231394ff3`. RTX 3080 Ti CUDA decode and scaling, NVENC encode. 34,120 pictures from 0.0 to 1423.047 s. Maximum picture clock drift 0.0 s. All 68,308,320 original stereo frames retained before encoding. Ignore the 672 additional decoded AAC frames. The first-party tool reports 1423.09 s. Sound returns at 24 kHz with timed picture samples. Hashing and acoustic work on CPU. |

Three complete historical Phase 0 records independently bind the ZIP. One CSV record omits hash, CRC, duration, cue count and frame count. No values inferred. Use the Blu-ray clock from zero. Maximum difference of picture timestamps from nominal ordinal about half a millisecond. Excluded broadcast row 417 at 1422.975–1436.555 crosses the boundary and is withheld, as are broadcast rows 418–419 beyond it. E417 begins at the same time and ends at 1423.098, eight milliseconds past program sound. Text inspected through its printed end. The filename identifies a WEBRip. No independent broadcaster attribution. The additional labels serve as aids in a turn, never sole authority over a disputed sound or movement. No English subtitle repair.

### Personal encounters

`LLS-AV-GPT-AUDIT-REC-01-S3E11`, Q001–004. One repository-aware coordinator and integrator outside four separate GPT contexts. P principal, whole-unit reading, visual form and acting. L language, voice, behavior and relationship conditioning. M musical dramaturgy, sound, score and dance. C independent critical inspection. Requested gpt-6.3-astra, extra high P, M and C, high L. The exposed GPT-6 family description does not establish served variant or effort. Scripts handled mechanical checks. Timed pictures and actual sound via first-party Video Understanding. Detail through original images. No new external commission.

Each first distinguished Japanese in writing and speech, read small symbols, followed a moving disk, challenged a mismatch of image and speech and located a late sound in yellow on unrelated controls. All four heard two short mock pulses where measurement shows three. C also found a very short star in green and checked its timing at 24/s. The other three did not report it at survey rates. The coordinator checked against the synthetic reference. Use specific returns and deterministic measurement for precision. The episode landmarks below put corresponding compositions and sound in reach at about half a second at the checks. Allow the actual coarser grid elsewhere. No native-frame motion claim from a still.

| Reviewer and personal landmarks | Inspected material before discussion |
|---|---|
| Q001 P · P01 at 0–8, F72/684/705/707/1262 | S01–18d, 52 ordered survey windows at 0.208–0.5 pictures/s, 422 survey pictures with 61 contiguous sound blocks. With the probe and R01–62, 115 requests over 135 pages, 1,184 pictures, 130 sound blocks and eleven native stills. Up to 3/s. R02 page entries restored from the emitted headers after a writing collision. |
| Q002 L · P01–03 at 70,714,1132, F113/675/1043 | Japanese first throughout. AV at 37–97, 192–252, 281–586, 590–638, 645–1020, 1052–1144, 1283–1336. Distinct 993 s in 61 requests, 91 pages, 709 of 710 pictures, 90 sound blocks, three native stills. R12 lost the picture at 636 and R35 returned to it. Up to 2/s. Outside these intervals, text only. |
| Q003 M · P01–03 at 0,724,1379, F11/681/1330 | S01–15 at 0.2/s, 285 survey pictures, 71 contiguous sound blocks. With three probes and R01–50, 68 requests over 168 pages, 1,168 pictures, 137 sound blocks and nine native stills. Up to 5/s. |
| Q004 C · P01–03 at 39,726,1119, F75/682/1027 | Text in blocks, including result text before concert AV. AV at 31–98, 189–263, 344–450, 478–599, 645–809, 828–1001 and 1046–1423.09. Distinct 1082.09 s. 58 requests over 123 pages, 1,063 pictures, 101 sound blocks and ten native stills. Up to 6/s. |

P and M each followed the complete 34,154,160 samples at 24 kHz from zero to 1423.09. All cursors checked. Continuous sound with sampled pictures. Picture and sound page boundaries can differ. The four read the entire E stream. P compared all verbatim event bodies in sequence, L checked the raw data against the corrected table, M and C made focused original line checks. All consulted the shifted text. All had administrative notice of a resumption, a merge and an earlier hold. Only P saw earlier analytical material, a filtered account through S3E10 under `2d29b6b90ac1afc178edd05c03d3f923f2d15cb762b14ae59372936109df6fe7`. No complete prior ledgers or later findings. Distinct contexts until the four source seals. Ordinary name familiarity is possible. The preview supplies no later plot.

P sealed sixteen ordered captures at 05:07:16 UTC on 15 December 2026 under `d07d3a3aaa1acab94db965b3f2a5215751b9f7af820fa1371be03fc71e1f63a7`. The question moved from attention to the new president, through the cost of a trip and what could be made without one member, to whose answer could reach her. The first synopsis followed at 05:23:20 UTC. The first round of returns stayed within reached material, later R18–62 before peer exposure. No other reader's retrospective encounter substitutes for that order.

Coordinator W1–13 and W15 cover the sound with pictures at 0.14–0.17/s. W14 delivered at a context change and excluded, W15 covers 1298–1423.09 afresh. W16–53 check local problems up to 6/s. Native F449/466. Exclude five suppressed pictures at W22 and use W23. Exclude W27 images past 585.111, W28 beyond its opening sample, W33 from 770, W34's missing first page and W39 pictures after 971. W30/36/37 and the other readers provide separate samples. Use W34 for sound across a short page split on W37. W30's drink attribution is disputed. Delivery counts do not override reports of omissions.

### Coverage and reading guide

E ranges include adjacent uncaptioned material. P1 means S3E11-P-O001, and likewise for L, M and C. R marks that reviewer's returns. P's capture numbers are separate. M19–32 give the focused event studies. The middle column gives overlapping evidence and context. It includes text outside personal AV ranges. A row does not imply that every named reviewer repeated the entire passage. W locates the additional pass.

| Japanese | Survey and independent observations | Issue |
|---|---|---|
| E1–11 | W1/W17, P1, L1, M1/19 R01/R06, C1 | Who retells the lyric assignment and the route into nationals? |
| E12–20 | W1/W17, P2–3 R01, L1, M1/19 R01–02/R06, C1 R01 | Kinako in public and at school. A request for a second victory. |
| E21–32 | W1–2/W17, P3 R18–19, L2, M1 R02–03, C2 R02 | Two kinds of listening. What has Kanon agreed to? |
| E33–44 | W2/W18, P4 R20, M2/20 R03–05 | Changing focus in the opening. A missing pursuit. |
| E45–60 | W2–3, P4 R21, M2/20 R05/R07–09 | Promise after a cut to a runner. Editorial or story audience? |
| E61–73 | W3/W19, P5–6 R02, L3 R01, M3 R08, C3 R03 | New Year. What changes hands before Keke says last? |
| E74–92 | W3/W20/W52, P6 R03, L3 R02, M3 R10, C3–4 R04 | Seven names and the scattered wishes cut together. |
| E93–106 | W3–4, P7 R22–23, L4 R03, M3–4 R10 | Kanon's disappearing figure, a remote listener and a school representative. |
| E107–117 | W4, P7 R23, L4 R04, M4/21 | A private need, a public face, the new visitor's accommodation. |
| E118–127 | W4–5/W21–22, P8–9 R04/R24, L5 R05, M4/21 R11, C5 R05–06 | Chisato's exercise in naming the cold. Who can know the result? |
| E128–129 | W5/W22–24, P10 R04–05, L5 R05, M4 R11, C6 R06 | Chinese speech, Japanese on the picture and more than one destination. |
| E130–140 | W5/W22/W25, P11 R06, L6 R06–07, M4, C7 R07 | Approach and refusal before recognition. Ren addresses a photograph. |
| E141–158 | W5–6/W26, P12–13 R25, L7, M5/22 R12, C8 R08 | Judging a new field. Making something for eleven. |
| E159–172 | W6, P14 R25–27, L8 R08–09, M6/23 R12–13, C9 R08–09 | Household labor, conflicting reports and a turn to listen. |
| E173–183 | W6–7/W27, P15–16 R27–29, L9 R09–11, M6/23 R14, C9 R09–10 | Position, obligation and a personal appeal. |
| E184–197 | W7/W28/W30, P17 R30–31, L10 R12/R35, M7 R14/R16–17, C9–10 | Confidence in public, a slap and the prospect of solitude. |
| E198–203 | W7–8/W28/W30, P18 R31–32/R62, L11 R13, M7–8/22 R17–18, C10 R11 | Drink and request. Who is curious about the new group? |
| E204–214 | W8, P19 R33, L11–12 R14, M8/22 R18, C10 | Consultation proposed. Two objections to counting. |
| E215–222 | W8/W29, P19–20 R07/R33, L12 R15, M9/22 R18–20, C10–11 | The failed experiment and the pleasure Kinako can already name. |
| E223–229 | W8/W29/W31, P20 R07–08, L12 R15–16, M9/24 R20–21, C11 R12–13 | Hearing, successive contributions and a reference to Kanon's beginning. |
| E230–237 | W8–9/W29/W32–33/W36/W51, P21–22 R08–09, L13 R17, M10/25 R21–24, C12 R14–15 | What the phone actually delivers. One attack and an interruption. |
| E238–249 | W9/W33/W36, P23–24 R10–11, L13 R18, M11/28 R24, C12–13 R15–16 | Rain, laugh and waking. One friend asks for the other's news. |
| E250–255 | W9/W34/W37, P25 R12/R34, L14 R19, M12 R15, C13 R17 | A secret for the camera. Weakness, cuteness and strength. |
| E256–266 | W9–10/W35, P25–26 R34–35, L15 R20–21, M12/23 R15, C14 R18 | A decision already disclosed to one member. Terms of discretion. |
| E267–281 | W10/W38, P27 R36, L16 R22–24, M12–13/26, C15 R19–20 | Holiday care, choosing a present and testing a possible misunderstanding. |
| E282–293 | W10–11/W39, P28–29 R37, L17 R25, M13/26, C16 R21 | Coming early to reassure someone who is there to reassure you. |
| E294–307 | W11/W39, P30–31 R38–39, L18 R26, M13/26–27 R25–26, C17 R22 | Trading secrets on the run. A spectator imagines the pleasure of effort. |
| E308–319 | W11–12/W40–41, P31–32 R13/R39–40, L19 R27–28, M13–14/27 R26–28, C18 R23–24 | Arrival by edit. Family spectators, old competitors and a broken name. |
| E320–326 | W12/W16/W41–42, P33 R14–15, L19 R28–30, M14/27 R28–29/R32, C19 R24–26 | Intake, hands and eleven individual counts. The fourth speaker. |
| E327–336 | W12/W16/W43, P34–35 R15/R41–43, L20 R31–32, M15/28 R29–31/R33, C20 R26–28 | A return with an invitation missing from the text. Who shares the response? |
| E337–342 | W12/W43, P36 R43–46, L21 R32, M16/29 R31/R33–35, C20–21 R27–29 | Eleven profiles, the sound of a joint attack, movement across the city. |
| E343–350 | W12–13, P37 R46–49, L21, M16/29 R35–37, C21 R29–30 | Changing lead colors, answers, separate enclosures. |
| E351–358 | W13/W44, P37–38 R49–51, L21, M16/29 R37–39, C22 R30–31 | A protagonist in the audience and a center on stage. Successive groups. |
| E359–367 | W13/W44, P39 R51–54, L21, M16/29 R39–41, C22 R31–32 | Thinning for gratitude, return for enjoyment and one high address. |
| E368–372 | W13/W45/W53, P40 R54–56, L21, M16/29 R41–42, C23 R32–33 | Wind returns. A change in pronoun and the low interval after release. |
| E373–378 | W13/W15/W45–46/W49/W53, P40–42 R56–58, L21 R33, M17/30 R42–44, C23–24 R33–34 | Cheering, lifting linked hands, returning thanks and a tentative assessment. |
| E379–387 | W15/W46–47/W49–50, P42–43 R16/R58–59, L21 R33–34, M18/30–31 R44–46, C24 R34–35 | School verdict and prizes. The voice through the notice. |
| E388–404 | W15/W47–48, P44 R59–60, L21, M18/31 R46–48, C24–25 R35 | Serial exchanges, physical play and the work under an ending. |
| E405–415 | W15, P44 R17/R60–61, L21, M18/31 R47/R49–50, C25 R36–37 | Refrain and the distribution by year inside the picture. |
| E416–417 | W15, P45 R17, L21, M18/32 R50, C25 R37 | A spoken trailer, black and an extra music mark. No further story imported. |

Source envelopes P `9ee3d5012384ff850759b9c3458f52dd651a4f77671f2ec8937df3488622df53`, L `918f5899cb432d7f2662ae5d63d65e02e0ed7d269fdc111b8ca1e0619cbcf90b`, M `2af49f175f17ddb00bc97dea95715a550657b87c6213607a89f7e4269951be43`, C `a4c8a3587ae4cdf6ed901de936af73b10cc767d12cec9a91a21bf11694590d52`. All digests SHA-256. Checked supporting files, audio spans, page and cursor counts and native references. The 105 records were sealed together at 05:31:38 UTC on 15 December 2026 under `034826b17d1add107e48a7e2d269fb190f160e5766158e102bf52d8875feff5b` before exchange. A hash fixes an account and its dependencies. It cannot establish what was perceived.

### Internal review before comparison

The principal's draft followed the ordered observations. After four personal seals, P considered the other accounts and the coordinator's objections. L and M tested the draft against their own evidence, then C reviewed these returns with the proposed character entries and music studies. P received that critique for a further revision. Internal exchange was documentary. A judgment after reading colleagues adds no new sight or sound.

- **Sequence and knowledge.** Amend P and C from F449. A viewer can learn of Chisato's success before the conversation with Kanon. Assign the admiring line in the street exchange to Chisato. Retain the initial report about returning after the competition as information passed on by Kinako, distinct from the later station declaration. Chisato's question at E248 and the unfinished answer matter. The cut cannot tell us what she learned.
- **Words and reactions.** Accept L's distinctions of address, speaker turns inside a printed line and explicit consent to discretion. Tomari’s addition about herself matters in relation to the argument she has just made about the others. Mei and Shiki check a misunderstanding before celebrating how well they understand one another. The stronger exact wording of the child's invitation remains a listening claim within the printed time for E332. Leave the unnamed drinker, a neighbor near the curtain and the first numerical proposal to verification. W30 still says Kinako, despite a later description of it as a correction. The original allocations at E207 conflict even after the two reviewers reconsider. Withdraw the dog in the snow and any unqualified contact around 811 or 1239.
- **Music.** Accept M's distinct screen audience. Treat recurring presentation as supportive in isolation and diagnostic for the specific opening and ending comparisons. Two proposed M3 events among twelve full studies. Four people hearing a possibility changes the work they can attempt. Eleven make it public. The paired wishes, preparing to perform, counting in year order, the return to the child and the graduation transition retain separate force. Three song credits, eleven names each, no cast list for the fictional labor. End the individual replies at E376 through 1292.771 before treating the rivals' exchange through 1299.446.
- **Competing interpretation.** C's familiar showcase is a real alternative. Counting, giving individuals a part and becoming a group were available before the new idea. The evidence for an answer here lies in the order of the creative problem, the sound the four actually hear and what the performers then make possible for a public. Leave the audience free to be following concert custom. It has not certified a method of composition. The win fulfills the expressed wish of two people in result. Nobody has commissioned or delivered a cure for solitude. The time the story spends with Kanon after the count cannot measure a delay in the room.

The principal's revised manuscript is fixed at `0ddba4379b5ed46fe1b66e1f333d80dcf57a2bbcbe6b01324308b1fb6128f2f6`. The coordinator retained it and made seventeen recorded changes in preparing the reading. These qualify, among other things, the hidden party to a call, the reason to travel, a period of study, the attack near the wishes, the scope of an assurance, the relation between spectators and competitors, an acoustic interval and the terminal boundary. The state and music proposals incorporate the relevant criticisms separately. No earlier version was overwritten.

### Source and bundle sound

FFmpeg 8.1.1. Complete Opus stereo and gapless bundle MP3 both yield 68,308,320 stereo frames at 48 kHz. Decode from zero to interleaved f32le, cast to double for power. At matching positions in disjoint 2 s blocks with source RMS above 0.0005 and nonzero derivative, the aligned left and right vector cosine has minimum, fifth percentile and median 0.96321, 0.99174, 0.99861 across 710 blocks. No lag search here. Strong correspondence, different encodings.

All 95 source and bundle windows, measurement SHA-256 `710d488f7a67a192340829b9e1d4810e02fc2af4fc64ad473a7fbc06290fdbd8`. Half-open seconds, nearest sample, dBFS relative to full scale. Square then average channels. Apply 10 log10 to overall mean power, largest single-frame power, and median of full 100 ms mean powers from the left boundary, with linear interpolation on power. Last column is overall bundle level. A floor is zero power at the specified statistic.

| Seconds | Original | Peak | Block median | MP3 |
|---|---:|---:|---:|---:|
| 0–31.06 | -24.55 | -6.68 | -26.40 | -24.99 |
| 31.06–56 | -25.12 | -6.70 | -27.89 | -25.56 |
| 56–65 | -28.52 | -9.02 | -30.31 | -28.96 |
| 65–87 | -31.89 | -12.13 | -55.76 | -32.33 |
| 87–97.8 | -25.65 | -8.41 | -30.11 | -26.09 |
| 97.8–119.9 | -20.54 | -7.76 | -20.42 | -20.96 |
| 119.9–140.7 | -23.00 | -9.87 | -24.39 | -23.43 |
| 140.7–185.4 | -20.47 | -9.67 | -20.39 | -20.89 |
| 185.4–194.1 | -27.35 | -11.18 | -30.43 | -27.79 |
| 194.1–213.6 | -29.45 | -10.93 | -33.41 | -29.89 |
| 213.6–235.1 | -27.14 | -9.37 | -28.30 | -27.59 |
| 235.1–254.5 | -28.49 | -6.79 | -37.67 | -28.94 |
| 254.5–265 | -26.85 | -12.39 | -28.21 | -27.29 |
| 265–279 | -25.93 | -7.69 | -29.87 | -26.37 |
| 279–299 | -25.41 | -8.57 | -26.88 | -25.86 |
| 299–326 | -30.93 | -10.08 | -37.32 | -31.37 |
| 326–340 | -28.86 | -7.65 | -34.80 | -29.30 |
| 340–354 | -31.70 | -10.16 | -40.87 | -32.14 |
| 354–368 | -27.30 | -9.01 | -29.58 | -27.75 |
| 368–383 | -32.95 | -8.89 | -42.04 | -33.39 |
| 383–404 | -28.31 | -8.75 | -34.21 | -28.75 |
| 404–431 | -26.31 | -7.13 | -29.02 | -26.75 |
| 431–445 | -32.73 | -10.60 | -41.40 | -33.17 |
| 445–474 | -27.61 | -8.58 | -29.81 | -28.05 |
| 474–495 | -26.46 | -6.44 | -28.78 | -26.90 |
| 495–514 | -27.70 | -10.21 | -28.35 | -28.14 |
| 514–530 | -27.25 | -8.89 | -29.44 | -27.69 |
| 530–543 | -28.46 | -11.21 | -33.94 | -28.90 |
| 543–564 | -27.96 | -10.22 | -32.36 | -28.41 |
| 564–572.1 | -27.31 | -9.57 | -32.15 | -27.75 |
| 572.1–574.7 | -59.82 | -47.97 | -59.70 | -60.27 |
| 574.7–587.3 | -32.87 | -10.91 | -54.80 | -33.32 |
| 587.3–612 | -29.77 | -10.78 | -34.81 | -30.21 |
| 612–636 | -31.41 | -8.93 | -39.29 | -31.85 |
| 636–644 | -41.97 | -23.49 | -43.69 | -42.42 |
| 644–663 | -27.59 | -7.51 | -30.31 | -28.03 |
| 663–707 | -27.19 | -5.68 | -30.08 | -27.63 |
| 707–724 | -25.16 | -6.88 | -28.23 | -25.60 |
| 724–730.94 | -33.52 | -13.42 | -49.34 | -33.96 |
| 730.94–742 | -31.58 | -12.44 | -42.01 | -32.00 |
| 742–752 | -29.42 | -8.14 | -41.44 | -29.86 |
| 752–763 | -37.63 | -9.17 | -45.04 | -38.07 |
| 763–770 | -38.30 | -17.82 | -44.74 | -38.74 |
| 770–780 | -32.61 | -12.17 | -42.31 | -33.05 |
| 780–794 | -29.31 | -5.47 | -38.22 | -29.72 |
| 794–808 | -38.84 | -12.94 | -45.69 | -39.27 |
| 808–828 | -26.64 | -7.02 | -30.77 | -27.08 |
| 828–852 | -27.32 | -8.83 | -30.76 | -27.76 |
| 852–865 | -27.46 | -9.84 | -30.71 | -27.90 |
| 865–895 | -28.52 | -9.28 | -32.94 | -28.96 |
| 895–911 | -30.06 | -10.58 | -34.05 | -30.50 |
| 911–918 | -34.47 | -16.28 | -42.87 | -34.90 |
| 918–926 | -30.74 | -9.72 | -37.35 | -31.18 |
| 926–940 | -31.63 | -10.95 | -48.18 | -32.08 |
| 940–957 | -28.65 | -9.71 | -33.31 | -29.09 |
| 957–976 | -28.06 | -8.74 | -33.50 | -28.50 |
| 976–1003 | -27.04 | -7.95 | -29.89 | -27.48 |
| 1003–1008 | -25.39 | -11.32 | -26.24 | -25.82 |
| 1008–1020 | -26.47 | -10.16 | -27.31 | -26.91 |
| 1020–1036 | -28.24 | -10.30 | -29.71 | -28.67 |
| 1036–1040 | -24.64 | -8.23 | -26.13 | -25.07 |
| 1040–1050 | -16.87 | -3.86 | -17.35 | -17.31 |
| 1050–1058.5 | -21.94 | -4.54 | -23.52 | -22.38 |
| 1058.5–1081 | -23.68 | -6.43 | -27.79 | -24.13 |
| 1081–1087.75 | -28.49 | -10.67 | -30.88 | -28.92 |
| 1087.75–1091.6 | -22.08 | -8.62 | -22.43 | -22.52 |
| 1091.6–1101.45 | -26.30 | -8.09 | -38.43 | -26.74 |
| 1101.45–1103.8 | -63.98 | -51.91 | -64.64 | -64.42 |
| 1103.8–1112 | -48.18 | -23.87 | -47.65 | -48.55 |
| 1112–1118.2 | -43.04 | -30.84 | -43.55 | -43.44 |
| 1118.2–1121.8 | -31.70 | -12.17 | -32.77 | -32.14 |
| 1121.8–1129.45 | -23.94 | -5.55 | -26.57 | -24.38 |
| 1129.45–1131.46 | -25.64 | -7.99 | -30.69 | -26.08 |
| 1131.46–1133.72 | -53.45 | -36.22 | -62.96 | -53.89 |
| 1133.72–1137 | -37.07 | -12.92 | -59.60 | -37.48 |
| 1137–1142.5 | -20.44 | -1.49 | -24.10 | -20.89 |
| 1142.5–1152.5 | -22.37 | -4.92 | -25.03 | -22.80 |
| 1152.5–1161 | -20.43 | -9.46 | -21.11 | -20.86 |
| 1161–1188 | -21.58 | -9.23 | -22.65 | -22.02 |
| 1188–1204 | -20.11 | -9.03 | -20.39 | -20.54 |
| 1204–1221 | -20.07 | -9.23 | -20.37 | -20.50 |
| 1221–1234 | -22.98 | -9.63 | -25.07 | -23.42 |
| 1234–1245 | -19.89 | -9.11 | -20.02 | -20.31 |
| 1245–1258.6 | -20.36 | -9.41 | -20.44 | -20.79 |
| 1258.6–1267.5 | -20.26 | -9.22 | -19.82 | -20.69 |
| 1267.5–1271 | -26.80 | -10.55 | -76.00 | -27.25 |
| 1271–1284 | -17.27 | -2.89 | -17.83 | -17.70 |
| 1284–1299.2 | -19.72 | -2.02 | -21.62 | -20.16 |
| 1299.2–1324 | -21.96 | -4.33 | -25.14 | -22.41 |
| 1324–1327.4 | -31.99 | -16.68 | -33.05 | -32.40 |
| 1327.4–1335.85 | -21.04 | -5.17 | -22.45 | -21.48 |
| 1335.85–1368.4 | -21.08 | -8.81 | -21.34 | -21.51 |
| 1368.4–1379 | -21.75 | -10.02 | -21.54 | -22.18 |
| 1379–1413 | -20.35 | -9.63 | -20.29 | -20.77 |
| 1413–1423.09 | -30.50 | -6.11 | -529.55 | -30.93 |

For checks at a finer scale, 25 additional original windows, SHA-256 `32d1801480d13a87deac22eefe07a7e5378e77ec3577863107fd943929ca36b8`. RMS uses the full interval. Peak gives the start of the strongest complete 20 ms block from the left edge, floor −180 dBFS in this table alone. The last column counts frames with both channels zero.

| Seconds | Original | Peak block start | Zero pairs |
|---|---:|---:|---:|
| 239.16–240.46 | -32.59 | 239.54 | 0 |
| 570–576 | -34.11 | 570.44 | 0 |
| 572–574.2 | -59.89 | 572.88 | 0 |
| 723–733 | -32.10 | 723 | 0 |
| 776–780 | -33.76 | 776 | 0 |
| 838–845 | -26.77 | 842.46 | 0 |
| 923.5–940.5 | -30.93 | 936.06 | 0 |
| 956–975 | -28.06 | 974.54 | 0 |
| 1086–1093 | -24.26 | 1090.12 | 0 |
| 1100–1108 | -34.87 | 1100.36 | 0 |
| 1102–1103.7 | -65.36 | 1102.1 | 0 |
| 1125–1137.2 | -27.05 | 1126.42 | 0 |
| 1128.8–1135.8 | -30.48 | 1130.46 | 0 |
| 1140–1154.6 | -21.09 | 1141.24 | 0 |
| 1144–1148.8 | -26.56 | 1147.02 | 0 |
| 1151–1155.8 | -19.83 | 1152.12 | 0 |
| 1219.2–1236 | -22.02 | 1232.46 | 0 |
| 1217.8–1221 | -19.47 | 1218.24 | 0 |
| 1222.2–1225.4 | -26.67 | 1222.64 | 0 |
| 1229.6–1232.8 | -21.96 | 1232.46 | 0 |
| 1261–1273 | -20.15 | 1272.3 | 0 |
| 1266–1268 | -20.02 | 1266.04 | 0 |
| 1269.5–1271 | -94.08 | 1269.5 | 0 |
| 1271.6–1273.6 | -14.39 | 1272.3 | 0 |
| 1322–1337 | -22.76 | 1328.26 | 0 |

Simultaneous decoded zero spans of at least 10 ms in the original, in seconds, with stereo frame counts. 0–1.4985 (71,928), 98.0735–98.5385 (22,320), 187.6335–188.4785 (40,560), 782.7935–783.4885 (33,360), 1415.5135–1417.311 (86,280), 1418.1135–1418.476 (17,400), 1419.8735–1423.09 (154,392). Blocks bound changes in the supplied mix. They cannot identify a musical source, a speaker, a listener’s response or the state of a room.

### What the freeze leaves to verify

The queue includes all twelve proposed M2/M3 studies. These evidentiary obligations remain pending at this freeze. Accept a claim only after checking the clock, return, support, sampling, counterexample and consequence. No vote on the strength of agreement.

Use `SUBTITLE_DIVERGENCE_SUSPECTED` for missing material or a possible conflict. The pressure points include the phrase at E38, greeting E63, defective E85, split telephone and scout turns E103–104 and E134–135, family calls at 385–403 and 1051–1059, E172, E219, singing under E223–229, the announcement and title break near E230–238, E252–254, E275, E299, E319, E323–324, the invitation inside E332 and the spoken tag before E416–417. At E396 the coordinator withdrew an early doubt on listening again. The text and its relatives can all omit the same thing. Keep heard sense separate from verbatim captions and from Japanese seen in the picture.

No further episode source work before reading the existing independent account. No next unit or claim of closure. The local evidence records and calibrated viewing copy remain available at this freeze.

### Audiovisual questions at the GPT freeze

A question first goes to the existing independent account. Many already have provisional answers in the source records. Verify the specific observations, test the rivals and retain the limit where the stronger reading has no support. No exact interval or physiological claim follows from an impression.

| ID | Inspection and consequence |
|---|---|
| A01 | 0–60, E1–22. Music 01 M2. Who retells the Tokyo assignment? Reconcile 一時は断った with the earlier decision. Check screen, chair, shape of thanks, music ownership, school and spectator roles. |
| A02 | 56–99, E21–33. Set the absent end of the call beside the words heard and the printed Wien. Distinguish agreement to go, school formalities and panic over luggage. Check transition to the song. |
| A03 | 98–195, E33–64. Music 02 M2. Confirm separate episode and song titles, credited performers, changing leads, E38 omission, hands above Ren, running cut and release. Compare recurrence to the warranted extent. |
| A04 | 188–226, E61–77. Check early greeting, living arrangements, warmer, broom and small reply. Who can call this a last contest while still expecting growth? |
| A05 | 223–271, E76–93. Separate the two wishes, Margarete's certainty, Chisato's response, sharp sound, hands, settings and animal. Does the later seven-person greeting allocate the preceding request? |
| A06 | 267–347, E93–117. Resolve the two voices and phone perspective, what the friend can see, self-description, earlier recognition and the exchange at the hotel door. How far does musical accompaniment persist? |
| A07 | 345–384 and 803–834, E118–128,240–250. Evaluate the temperature experiment, first readable result and announcement, whose information changes, early and later hand positions, the interrupted answer about Margarete. |
| A08 | 384–405 and 1049–1059, E128–129,312. Use the Japanese in the picture with Chinese speech, identify the speakers and audience, books, cropped item and family response. How far can attendance settle plans? |
| A09 | 404–451, E130–141. Follow card and face, the paired voices, grounds and timing of recognition, desk and photograph. Distinguish reports and projection from agreements. |
| A10 | 449–500, E141–158. Music 03 M2. Verify rival display and evidence of assessment. Who takes responsibility, who answers and who adds the eleven-person condition around 495–499? Consider scope of だけで. |
| A11 | 498–544, E159–173. Music 04 M2. Whose report? Check actual work, competing demands and direction of attention, musical withdrawal, interruption versus rapid adjacency at E172 and change of address. |
| A12 | 540–588 and 852–890, E172–183,255–266. Music 04. Compare audible wait, body positions, who speaks the personal addition, reaction, later reply about membership and the terms of any further offer. Who explicitly agrees to discretion? |
| A13 | 587–650, E184–198. Check prospective status, audience for self-command, phone and nocturnal turn. W30 contradicts P, L and C on the drink. Resolve the first sound and visible person separately. |
| A14 | 645–704, E198–215. Music 03. What have the second years actually asked for? Who refers to the future, suggests first-year input and proposes each numerical design at 674–689? Weigh L and M's conflicting initial E207 assignments. |
| A15 | 698–726, E213–223. Music 03. Force, running order, breathing, attribution of the admission of failure, fatigue, E221 first voice versus envy and the benefit claimed for the run. |
| A16 | 722–748, E222–230. Music 05 M3. Check source and sound of singing, listening order, candidate speaker near 736 and the three completions. Test any asserted musical quotation against 1143–1153 and 1251–1267. Does the hearing change what can be attempted? |
| A17 | 746–783, E230–237. Music 06 M2. Confirm written exchange and any file, sequence of noticing, exact change to 歌える and relation of hand, sound and graphic. Is more than one musical gesture recoverable? |
| A18 | 833–856, E250–256. Check the sound unrepresented in E252–254, who threatens exposure and who resists, what the phone is shown to do and where the wish for strength is heard. |
| A19 | 890–942, E267–282. Music 07 M2. Establish household inquiry, animal care, who introduces which part of a gift, E275 split, gestures, timing of the repair and effect of the thinning accompaniment. |
| A20 | 940–980, E282–294. Music 07. Confirm the title Kinako uses, reason for early arrival, when Ren says she could relax, addressee, embarrassment, pledge and score. Compare the standard at E156. |
| A21 | 978–1037, E294–309. Music 07. Resolve Shanghai exchange and E299 stage promise, heard feet and training groups, family view, wind, count of figures in the edit, relation to the opening. What work can the montage establish? |
| A22 | 1035–1085 and 1292–1300, E309–320,377–379. Music 08 M2 and 10 M3. Establish fanfare and possible source, parental spectators, earlier competitors' turns, damaged E319 and degree of commitment at E378. |
| A23 | 1080–1108, E320–328. Music 08. Resolve the disputed figure beside Kanon, hand layering and score release. Check all eleven calls including E323–324. Distinguish duration in the edit from an observed hold by others. |
| A24 | 782–806 and 1102–1144, E238–240,327–336. Music 09 M2. Compare rain, glasses, laugh and voice ages. Locate the extra invitation inside E332, quiet echo, lead calls and group answer. Check any proposed identity of sound or claim about shared access. |
| A25 | 1142–1195, E336–351. Music 10 M3. Verify title and billing, space before entry, supporting sound, split profiles, backing onset, enclosures and first relay. Compare picture and probable voice roles. Is it specifically a choral answer? |
| A26 | 1192–1252, E350–368. Music 10. Check convergence, the listener's place, shifting front groups, contraction and return, hand alignment and exposed high line. What warrants identification of a lead or any privileged center? |
| A27 | 1250–1300, E367–379. Music 10. Check return of opening figure, end distribution, release, gap and cheer against stereo. Establish lower and raised linked hands, direction of thanks through E376, conditional judgment through E378. |
| A28 | 1298–1338, E378–388. Music 10 M3 and 11 M2. Verify school, awards, notice, ceremony date, graduation overlap, which age speaks, what guitar can be heard and what voices belong to the new accompaniment. |
| A29 | 1335–1423.09, E387–417. Music 12 M2. Check ending and separate insert credits, lead changes, replies, gestures and framed cohorts, E396 heard unit, boundary of the song, spoken tag and terminal music signs against original zeros. |

### Admission to comparison

All times here on 15 December 2026 UTC. The four source records are bound at `034826b17d1add107e48a7e2d269fb190f160e5766158e102bf52d8875feff5b`. After internal criticism the complete reading, evidence and coverage, dispositions, D001–090, A01–29 and proposals in the five model homes were sealed at 06:06:34. Receipt `25a0bf06000e375474ec1cdff163e69e48eb62677388f67708a500b430ba1516`, proposal `58fa12219b5f74b92da80fcd4e6f60862355bbdebd183d95a2288ce2b4c1a3c3`. Recoverable first account below.

**Documentary release.** Only then were the [independent account](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S3E11_INDEPENDENT_AV_DEEP_READING_V2_4.md) G1–540 and the [prior index](LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX.md) I72,243–245 released. Receipt `e104f8c8ea34aad3811f093a086523e3068b77e5dfd2eb60ac2257bdeb490247`. The 147,324 bytes of G have SHA-256 `d6657d0da1862d2224ee3168916a3e0ed41bba0cc1d8f25c84a3fde7dff14fe1` and Git blob `cd6c1565c998d3d5aeb576d1178ac16b29886f28`. The adjudication in Japanese, G76–522, 130,843 bytes at [6560,137403), matches `a42f23c897581659bf01bd9aba309ef26df5bcaede310de196b1fd08572c9dc5`. The English précis at G526–540 is another representation of the same reading. Episode, corrected text, archive and audio hashes agree. No status change to LLS-V24-IND-AV-01.

G66–72 record seven first contexts (c756c26f, 56db705d, 531f41b6, 62a2e5c4, 66a8572a, 757ada01, 7bac066e), inherited Gemini 4 Neon, individual effort unconfirmed. Separate pilot references, six overlapping 720p parts with pictures about one second apart, additional stills and a separate MP3 analysis. G72 dates the critical return to 07:39:37 UTC on 2 December, G483 refers to 07:36:52. Retain both reports. Check the later account of five major challenges, three smaller ones and two additions at G489–498 against the actual claims. No separate recovery of any of the nine working-record prefixes in the 27 scoped documentary candidates or Git objects of the completed run. No access to those reviewers. The available observations include the three integrated groups at I243–245, beginning at 37.2, 643.7 and 1091.6. Use the reported viewing and coverage as evidence of that run. No independent attestation of each worker's encounter.

G reports 881 pictures, including 19 additional materializations. The current 862 images and 87 shared references (61 opening and 26 ending) count different things. Of 100 distinct six-digit picture candidates under 1500 in the reading, 98 resolve in the local set. Two range ends at G370 and G200, 001045 and 001362, do not. Use the timed program for those passages. No imputation of local inspection of the missing IDs. No inference of a break in the video from a numbering gap.

The principal, language and music readers returned comparisons with this release and their own earlier work. P `70e8ef4e4c57e652209d59d6fc38aba0b1b578eba18865b2367b55b14ac7f432`, L `1f4b7ef83d7209fd9808b317903b2be6ff6c822f7478207eaf3e0a814884d218`, M `dcc09a17bdbe96976c23874a2e2175420f982521c1c9488497f15367aae95f3e`. These were documentary returns. The coordinator read all three and the complete reading and mapped their findings against the frozen claims, including which questions still required the source. Bound at 06:31:31, `1e60e4ca1a83b3148a8627b5f872ffa6fb79898ed80f7fe9de63ca30a5947dce`. No additional external commission. The [reconciliation](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S3E11_GPT_AUDIT_RECONCILIATION_V2_4.md) and [claim decisions](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_07.md#s3e11-accepted-source-specific-records) give the findings, changes of view and remaining limits.

### Source returns after that review

The coordinator, now exposed to both accounts, used the same Japanese sound and sampled picture route. The middle column after seconds gives requested pictures per second, resolution parameter and number of returned pictures. Audio page headers give adjoining limits at 24 kHz, from the indicated start to end in every delivery. **Exclude W60 and the first page of W61** because their displays could not be recovered in context. W61 contributes only four pictures at 1077.618–1081.147 and no sound. W62–63 and the surrounding earlier visits supply evidence in their place. A delivery count alone confers no credit.

| Return | Seconds | Sampling | Point to test |
|---|---|---|---|
| W54 | 641.7–653 | 1.1 / 222 / 13 | A13 D034. Pin first sound to bed or cup and identify the drinker. W30 conflicts with P, L and C. |
| W55 | 653–665.5 | 1.1 / 248 / 14 | A14 E202. Dress and mouth vs Shiki, Chisato and Ren. F637 precedes the line. |
| W56 | 672–693.5 | 1.5 / 228 / 33 | A14 D037. Speaker of the two different suggestions and their answers. One still cannot decide the intervening turns. |
| W57 | 1024.6–1044.3 | 0.65 / 210 / 13 | A21–23. Gate line, spectator perspective, bridge from darkness. Test one continuous cue vs close and new swell. |
| W58 | 1078.8–1094.3 | 1.2 / 236 / 19 | A23 D065. E319 into waiting figures and count. Compare flanks in opposed views and relation to release. |
| W59 | 489.3–499.2 | 1.2 / 216 / 12 | A10 E157 and E158. Separate group assent from addition. G omits an owner. |
| W60 | 711–726.9 | 0.85 / 220 / 14 | Excluded. A15 E219–222. Punctuation, first remark before envy, and music at discovery. |
| W61 | 1063.5–1081.65 | 0.85 / 218 / 16 | Use four pictures only, no audio. A22 E316 speaker and corrupt E319. G names one without an explicit tag. |
| W62 | 716.2–725.9 | 1.15 / 210 / 12 | A15. W60 excluded. Settle first remark vs envy. |
| W63 | 1064–1079.2 | 1.1 / 208 / 17 | A22. W61 retains four pictures. E316 and E319 audio/delivery. |
| W64 | 187–195.9 | 1.3 / 186 / 12 | A03–04. Compare bell to later one, title and exact greeting on keyword at E63. |
| W65 | 249–275 | 0.6 / 206 / 16 | A05–06. Who reacts to Vienna, second bell and wings vs aircraft, six and seven. |
| W66 | 52.2–62.9 | 0.76 / 170 / 9 | A01–02. G217 cut vs music through rest. |
| W67 | 310.7–326 | 0.68 / 182 / 11 | A06. G224 absence claim, high plucked sounds and change at door. |
| W68 | 370.5–386.9 | 0.68 / 186 / 12 | A07–08. Test bridge and G340 reaction vs E126, away from absolute silence. |
| W69 | 524–545.5 | 0.72 / 194 / 16 | A11. G292 vs onset of the retreat, shared E172 and direction of gaze. |
| W70 | 568.7–586.8 | 0.7 / 214 / 13 | A12. Check G153 boundaries, tail and breath vs reaction, direction, personal coda. |
| W71 | 723.9–746.7 | 0.7 / 218 / 16 | A16. Filter claim and wind link, fourth completion, E226 and relative end of accompaniment. |
| W72 | 746.6–766.2 | 0.7 / 226 / 14 | A17. PA destination versus reported gate. Sender, response and case before sound. |
| W73 | 775.9–784 | 1.2 / 220 / 10 | A17. Entry and tail through graphic vs asserted attack time and eyecatch. |
| W74 | 838.3–852.75 | 0.9 / 188 / 14 | A18. Check mock exposure and wish crossing edit, compare G346–347 wording against W34. |
| W75 | 908.2–940.6 | 0.36 / 166 / 12 | A19. Sparse attacks or complete withdrawal, question and turn. G underplays the repair. |
| W76 | 960–976 | 0.7 / 154 / 12 | A20. G241/242 cue boundary vs reassurance, embarrassment and pledge. |
| W77 | 978.6–1006.8 | 0.5 / 174 / 15 | A21. E295 and E299 switch vs evasion, feet and first gate. |
| W78 | 783–802.8 | 0.76 / 198 / 16 | A24. First rain POV and sounds at release, compare with misgivings about a nightmare. |
| W79 | 1103.4–1121.8 | 0.9 / 202 / 17 | A24. Second glasses claim, movement and onset of music around the laugh. |
| W80 | 1141.4–1155.7 | 0.87 / 200 / 13 | A25. Test entry against a claim for complete absence of low support. |
| W81 | 1177.2–1196.1 | 0.87 / 212 / 17 | A25. Short replies and Tomari, terminal layers, transition and feather. |
| W82 | 1236.6–1252.2 | 0.8 / 202 / 13 | A26. Contact vs alignment. E367 exposed vs blanket unison. |
| W83 | 1256.6–1272.5 | 0.94 / 216 / 15 | A27. Later call and release vs exclusive Kanon and proposed arch. |
| W84 | 1323.2–1339.7 | 0.85 / 196 / 15 | A28–29. What overlaps. Compare words, accompaniment, guitarist and first full ED shot. |
| W85 | 692.1–703.2 | 1.15 / 244 / 13 | E212, A14–15 test bipartite line and impact plus contextual room ownership at F659. W8 first notes provisional. |

**Additional pictures.** 117 local still views including repeats at 106 distinct numbers after comparison through D179, followed by another full-size visit to F1310 for D182. At 1369.827 the original 1920 × 1080 retained image (NS831, SHA-256 `f82ad2a7966e2ea8e21dbb13f3809d5f103ede2acd58bac4cf9c891089c155b2`) gives 涌井良昌 for theme and insert mixing. This exposed coordinator observation occurred after the targeted seal and before review. Its separate digest `077f1f9d387b95f03bdba2e47680748cd795b3f5635e514f4ad1a300a5c89fec` was registered after the return and bound with final dispositions. Earlier returns within the horizon include nine S2E04 pictures at 640.473–661.035 s in the collection sequence and nine S2E06 pictures at 349.808–372 s. See D100 and D118 for correspondences.

**Movement and text.** Thirty-one bounded sequences from CUDA batch decodes of the same video. Every native presentation step retained in each span. Inclusive endpoints below. The 3,040 positions include overlapping visits. Viewed in order on 77 sheets, reduced to the indicated display widths in pixels. Codes are a letter and a word. In this notation F-solo is a sequence and F1198 is a single retained picture. Use the sheets for order and contact in combination with the stills for detail and the timed visits for sound. This does not establish continuous full-rate picture perception between the specified ranges.

| Group | Seconds | Positions | Sheets / width |
|---|---|---:|---|
| A-straw | 643.184–650.066 | 166 | 4 / 688 |
| A-future | 657.073–661.035 | 96 | 2 / 688 |
| A-ask | 674.382–677.886 | 85 | 2 / 688 |
| A-verse | 677.260–683.933 | 161 | 4 / 956 |
| A-rotate | 685.268–689.397 | 100 | 3 / 956 |
| B-term | 494.577–498.873 | 104 | 3 / 638 |
| B-envy | 719.844–724.474 | 112 | 3 / 638 |
| B-human | 734.776–738.571 | 92 | 2 / 638 |
| B-finite | 1066.983–1072.947 | 144 | 3 / 638 |
| B-flank | 1080.204–1087.670 | 180 | 4 / 612 |
| C-vienna | 254.087–260.010 | 143 | 3 / 648 |
| C-intro | 143.435–145.979 | 62 | 2 / 648 |
| C-run | 157.532–161.328 | 92 | 2 / 648 |
| C-ride | 998.414–1002.793 | 106 | 3 / 648 |
| C-ten | 1026.734–1031.197 | 108 | 3 / 612 |
| D-window | 376.710–379.879 | 77 | 2 / 624 |
| D-smile | 581.623–586.753 | 124 | 3 / 624 |
| D-strum | 777.151–779.988 | 69 | 2 / 624 |
| D-sign | 947.238–949.574 | 57 | 2 / 624 |
| D-ours | 992.283–996.579 | 104 | 3 / 624 |
| E-drop | 1116.907–1121.412 | 109 | 3 / 606 |
| E-reply | 1183.265–1187.603 | 105 | 3 / 606 |
| E-feather | 1190.272–1194.110 | 93 | 2 / 606 |
| E-hands | 1238.446–1240.156 | 42 | 1 / 606 |
| E-high | 1247.580–1251.208 | 88 | 2 / 606 |
| F-solo | 1260.801–1264.180 | 82 | 2 / 618 |
| F-posture | 1266.557–1269.727 | 77 | 2 / 618 |
| F-raise | 1277.526–1280.696 | 77 | 2 / 618 |
| F-paper | 1318.067–1321.862 | 92 | 2 / 618 |
| F-student | 1327.076–1329.328 | 55 | 2 / 618 |
| F-exit | 1335.042–1336.585 | 38 | 1 / 618 |

The targeted record, D001–090 revisited and D091–179 proposed, was sealed at 07:22:55, `3a8c99990aaa1aa4bbf0903a86babb1765f14164fb3d24aa630a2d36b404475f`. D180–182 were added to the assembled proposal before the critic’s return to test prior references, subject and credit. The following measurements are part of the targeted record.

### Testing the sound reports

**Whole mix.** Both complete stereo decodes from zero as at admission. Half-open seconds rounded to the nearest 48 kHz sample. Each entry gives stereo RMS averaging power across channels, then mid and side RMS, then largest absolute sample on either channel, in dBFS. Mid and side are the half-sum and half-difference. Locators name test windows, including competing choices of limits. In particular sa–sj follow the ten cuts proposed for the insert at G271–280. Music 10 independently follows nine movements. Measurement record `78bf7deaecc97d59e7d4df11290e0f2f3812f113abf3d8151379a6e82a9cd3b1`.

| Window | Seconds | Original Japanese | Supplied MP3 |
|---|---|---|---|
| g1 | 1–55.5 | −24.68 / −24.95 / −36.82 / −5.71 | −25.12 / −25.40 / −37.24 / −6.49 |
| b1 | 55.5–59.5 | −27.63 / −27.73 / −43.93 / −9.67 | −28.06 / −28.17 / −44.37 / −10.11 |
| s1 | 56.5–97.4 | −28.61 / −28.65 / −49.56 / −6.50 | −29.05 / −29.09 / −49.96 / −6.90 |
| clue | 78.4–81.38 | −35.36 / −35.36 / −72.73 / −15.58 | −35.81 / −35.81 / −73.17 / −16.01 |
| op | 98.54–187.48 | −21.02 / −21.76 / −29.07 / −6.81 | −21.45 / −22.20 / −29.43 / −7.06 |
| bell | 188.49–192.22 | −25.93 / −25.95 / −50.42 / −11.09 | −26.38 / −26.39 / −50.84 / −11.53 |
| bell2 | 263.5–266.74 | −25.31 / −25.31 / −58.66 / −12.64 | −25.75 / −25.76 / −59.10 / −13.07 |
| door | 311.5–323 | −35.53 / −35.75 / −48.61 / −15.38 | −35.97 / −36.19 / −49.06 / −15.68 |
| snow | 347–373.5 | −29.23 / −29.26 / −50.13 / −8.98 | −29.67 / −29.71 / −50.52 / −9.50 |
| news | 373.5–383.3 | −31.71 / −31.75 / −52.11 / −8.79 | −32.16 / −32.20 / −52.55 / −9.24 |
| reaction | 378.9–379.6 | −31.16 / −31.21 / −51.09 / −8.79 | −31.60 / −31.64 / −51.52 / −9.24 |
| phot | 434–449.4 | −31.36 / −31.49 / −46.44 / −9.52 | −31.80 / −31.94 / −46.88 / −9.94 |
| club | 451–498.8 | −26.88 / −26.97 / −43.60 / −6.42 | −27.32 / −27.41 / −44.03 / −6.86 |
| cafe | 499–532.5 | −27.67 / −27.69 / −50.47 / −8.83 | −28.11 / −28.14 / −50.90 / −9.26 |
| bare | 532.5–586.5 | −28.92 / −28.92 / −67.32 / −9.57 | −29.36 / −29.36 / −67.75 / −9.92 |
| hold | 570.78–574.86 | −59.88 / −59.89 / −84.44 / −41.21 | −60.33 / −60.34 / −84.89 / −42.21 |
| school | 587–643.5 | −31.10 / −31.39 / −42.92 / −8.85 | −31.54 / −31.83 / −43.36 / −9.01 |
| roof | 644–667.2 | −28.11 / −28.11 / −62.16 / −7.50 | −28.55 / −28.55 / −62.58 / −8.07 |
| room | 668–702.8 | −26.75 / −26.77 / −49.28 / −5.62 | −27.19 / −27.22 / −49.71 / −6.23 |
| running | 703–726.2 | −25.86 / −25.93 / −44.29 / −6.69 | −26.31 / −26.37 / −44.73 / −7.13 |
| wind | 726.7–746.6 | −30.22 / −30.32 / −46.66 / −8.03 | −30.66 / −30.76 / −47.11 / −8.46 |
| wind1 | 726.7–728.47 | −54.02 / −55.42 / −59.61 / −39.88 | −54.46 / −55.86 / −60.06 / −40.41 |
| wind2 | 730.7–733.18 | −39.29 / −39.57 / −51.37 / −19.73 | −39.73 / −40.00 / −51.80 / −20.23 |
| wind3 | 733.3–735.5 | −45.09 / −47.63 / −48.63 / −28.93 | −45.54 / −48.08 / −49.08 / −29.05 |
| gate | 746.6–777.76 | −35.95 / −36.02 / −53.63 / −9.13 | −36.39 / −36.46 / −54.04 / −9.58 |
| strum | 777.76–779.6 | −32.97 / −32.98 / −65.59 / −17.40 | −33.42 / −33.42 / −66.00 / −17.87 |
| rain1 | 783.5–798 | −38.54 / −40.52 / −42.91 / −11.13 | −38.85 / −40.87 / −43.14 / −11.56 |
| awake | 800.8–802 | −63.91 / −64.56 / −72.48 / −51.41 | −64.35 / −65.00 / −72.90 / −51.88 |
| meet | 809.5–888.5 | −27.34 / −27.39 / −46.66 / −6.99 | −27.78 / −27.83 / −47.10 / −7.63 |
| lab | 909.5–939.5 | −31.99 / −32.04 / −51.49 / −9.68 | −32.43 / −32.48 / −51.94 / −10.10 |
| office | 940–968 | −28.76 / −28.77 / −58.49 / −9.68 | −29.21 / −29.21 / −58.93 / −10.13 |
| decs | 968.5–978.25 | −26.87 / −26.89 / −49.17 / −7.92 | −27.31 / −27.34 / −49.61 / −8.33 |
| rush | 978.25–1019.5 | −26.72 / −27.08 / −37.68 / −8.64 | −27.16 / −27.52 / −38.11 / −9.11 |
| arrival | 1020–1091 | −22.24 / −23.34 / −28.72 / −1.18 | −22.67 / −23.78 / −29.15 / −1.68 |
| before | 1034–1039.8 | −26.44 / −27.46 / −33.23 / −7.17 | −26.87 / −27.89 / −33.66 / −7.62 |
| entrance | 1040–1048 | −16.65 / −18.50 / −21.23 / −1.18 | −17.08 / −18.94 / −21.65 / −1.68 |
| count | 1091.6–1102 | −26.54 / −26.58 / −46.95 / −8.07 | −26.98 / −27.02 / −47.38 / −8.54 |
| trough | 1102–1104.06 | −65.77 / −68.74 / −68.81 / −51.24 | −66.21 / −69.18 / −69.25 / −51.64 |
| rain2 | 1107.5–1117.5 | −44.89 / −47.26 / −48.64 / −25.70 | −45.28 / −47.68 / −49.01 / −26.18 |
| rain3 | 1104.2–1114.7 | −47.09 / −48.76 / −52.05 / −23.63 | −47.47 / −49.17 / −52.35 / −24.02 |
| shine | 1118.5–1132.8 | −25.67 / −26.95 / −31.60 / −5.35 | −26.11 / −27.39 / −32.05 / −5.72 |
| reply | 1133.85–1136.87 | −36.80 / −36.81 / −60.51 / −12.86 | −37.20 / −37.22 / −60.90 / −12.92 |
| mass | 1137–1142.6 | −20.34 / −20.36 / −43.51 / −1.38 | −20.78 / −20.80 / −43.96 / −1.88 |
| z5 | 1143.35–1144 | −40.70 / −41.11 / −51.20 / −18.52 | −41.14 / −41.55 / −51.62 / −18.72 |
| song | 1144–1268.7 | −20.86 / −21.45 / −29.81 / −7.53 | −21.29 / −21.89 / −30.19 / −8.07 |
| sa | 1144–1152.3 | −23.13 / −23.83 / −31.45 / −7.53 | −23.57 / −24.26 / −31.85 / −8.07 |
| sb | 1152.3–1166.1 | −20.51 / −21.13 / −29.28 / −8.38 | −20.94 / −21.56 / −29.66 / −8.74 |
| sc | 1166.1–1172.9 | −22.44 / −22.63 / −36.08 / −8.91 | −22.88 / −23.08 / −36.46 / −9.07 |
| sd | 1172.9–1187 | −21.73 / −22.06 / −32.99 / −8.70 | −22.16 / −22.50 / −33.41 / −9.14 |
| se | 1187–1193.3 | −20.08 / −20.62 / −29.44 / −8.40 | −20.52 / −21.06 / −29.84 / −8.77 |
| sf | 1193.3–1207.2 | −20.29 / −20.99 / −28.59 / −8.40 | −20.72 / −21.43 / −28.98 / −8.53 |
| sg | 1207.2–1221.2 | −19.90 / −20.49 / −28.86 / −8.64 | −20.33 / −20.93 / −29.23 / −8.87 |
| sh | 1221.2–1235 | −22.92 / −23.40 / −32.71 / −8.13 | −23.35 / −23.84 / −33.10 / −8.78 |
| si | 1235–1251.6 | −19.95 / −20.65 / −28.23 / −8.25 | −20.37 / −21.08 / −28.60 / −8.22 |
| sj | 1251.6–1268.7 | −20.47 / −21.15 / −28.81 / −8.57 | −20.89 / −21.59 / −29.20 / −8.91 |
| intro | 1143.6–1149.7 | −26.62 / −27.46 / −34.18 / −8.99 | −27.06 / −27.91 / −34.59 / −9.37 |
| high | 1247.75–1251.2 | −20.58 / −21.12 / −29.93 / −9.31 | −21.01 / −21.55 / −30.33 / −9.67 |
| z6 | 1268.95–1271.31 | −76.82 / −79.77 / −79.88 / −53.48 | −77.27 / −80.24 / −80.33 / −53.93 |
| z6small | 1269.5–1271 | −94.08 / −95.15 / −100.69 / −78.11 | −95.35 / −96.77 / −100.92 / −78.06 |
| stands | 1271.31–1299.4 | −18.40 / −19.79 / −24.05 / −0.80 | −18.83 / −20.22 / −24.46 / −0.99 |
| peak | 1271.31–1274 | −14.85 / −16.73 / −19.37 / −0.80 | −15.26 / −17.16 / −19.77 / −0.99 |
| late | 1283–1299.4 | −19.80 / −20.45 / −28.38 / −1.31 | −20.24 / −20.89 / −28.80 / −1.89 |
| play | 1299.5–1327.3 | −22.40 / −22.93 / −31.84 / −3.70 | −22.85 / −23.38 / −32.27 / −4.31 |
| word | 1323.5–1327.26 | −31.93 / −33.93 / −36.25 / −13.94 | −32.34 / −34.35 / −36.65 / −14.67 |
| you | 1327.38–1336.016 | −21.04 / −21.26 / −34.20 / −5.15 | −21.48 / −21.70 / −34.55 / −5.61 |
| ed | 1327.38–1415.5 | −20.97 / −21.43 / −31.00 / −5.15 | −21.40 / −21.86 / −31.35 / −5.61 |

**What becomes quiet.** Compare 80, 81 and 82 s, one second each. MP3 mid −52.93, −60.80, −29.82. At 93 and 96, −21.58 and −21.96. The loud family call is still in Japan. The reaction during the phone call is smaller. The music leaves room after the bed takes Kanon's weight but has an audible tail (D094). In the café, W69 and the side values through 532.5–534.1 support a thinning texture. Across 532.5–586.5, side/mid RMS about .012 in the MP3, against .107 for 909.5–939.5 in the lab and .033 for 940–968 in the office. A centered voice can dominate a ratio. These are neither tests of mono encoding nor a clock for the last audible pitched sound. The café pause is conspicuous even at a threshold of −55 dBFS (MP3 stereo, consecutive 20 ms blocks at 570.78–574.86). It precedes the answer of obligation.

**Voice tests.** Mid RMS, retained / possible frames and four frequencies in Hz. At 12 kHz after polyphase decimation use 50 ms windows every 10 ms. Subtract the mean, apply a symmetric Hann and normalize autocorrelation by the zero-lag value. Strongest positive local peak at lags 13–120, three-point parabolic refinement. Require at least .64 correlation and unwindowed AC level above −48 dBFS. First three frequencies are the quartiles among retained frames. Last is median using the shortest local peak lag reaching .86 of the strongest. Includes other voices and music. No isolated tracks.

| Window | Seconds | Original Japanese | Supplied MP3 |
|---|---|---|---|
| vquestion | 81.5–82.6 | −30.6 · 30/106 · 260.9 / 295.2 / 350.2 / 295.2 | −31.0 · 30/106 · 260.9 / 295.3 / 350.3 / 295.3 |
| vcall | 92.5–97.6 | −23.3 · 314/506 · 509.1 / 640.6 / 744.3 / 692.0 | −23.7 · 314/506 · 508.3 / 635.8 / 742.6 / 690.1 |
| vkeke | 207.326–211.731 | −28.4 · 248/436 · 243.5 / 281.6 / 327.6 / 287.0 | −28.8 · 249/436 · 242.6 / 281.1 / 326.6 / 287.8 |
| vthanks | 205.29–207.326 | −33.0 · 109/199 · 275.6 / 309.2 / 386.0 / 316.2 | −33.4 · 109/199 · 275.4 / 309.1 / 386.1 / 316.3 |
| vhigh | 412.2–415 | −25.3 · 151/276 · 381.5 / 457.5 / 551.9 / 493.8 | −25.8 · 150/276 · 380.0 / 456.7 / 552.4 / 495.0 |
| vlow | 421–423.1 | −28.3 · 84/206 · 284.2 / 327.3 / 350.0 / 327.5 | −28.7 · 83/206 · 283.1 / 317.1 / 349.9 / 317.1 |
| vt1 | 540.406–552.084 | −27.9 · 521/1163 · 236.6 / 284.8 / 318.0 / 285.1 | −28.4 · 520/1163 · 236.5 / 284.8 / 318.2 / 285.1 |
| vt2 | 552.084–559.858 | −28.5 · 287/773 · 276.8 / 313.5 / 368.9 / 313.5 | −28.9 · 287/773 · 276.8 / 313.5 / 369.9 / 313.5 |
| vask | 559.858–572.003 | −27.1 · 584/1210 · 270.6 / 316.4 / 372.6 / 327.1 | −27.6 · 584/1210 · 270.4 / 316.1 / 372.6 / 326.8 |
| vowed | 574.205–578.081 | −31.7 · 96/383 · 219.8 / 244.3 / 265.9 / 244.3 | −32.2 · 96/383 · 219.8 / 244.3 / 265.9 / 244.3 |
| vlater | 578.081–581.515 | −30.8 · 105/339 · 228.8 / 275.7 / 305.6 / 275.7 | −31.2 · 105/339 · 228.8 / 275.8 / 305.6 / 275.8 |
| vprivate | 581.515–583.851 | −34.1 · 83/229 · 237.5 / 259.2 / 285.0 / 259.2 | −34.5 · 83/229 · 237.6 / 259.2 / 285.1 / 259.2 |
| vroof | 648.955–654.561 | −29.1 · 251/556 · 222.3 / 231.1 / 243.8 / 231.1 | −29.6 · 252/556 · 222.3 / 230.8 / 243.8 / 231.1 |
| vschool | 622.76–626.86 | −26.1 · 139/406 · 296.6 / 397.3 / 503.0 / 431.6 | −26.6 · 137/406 · 300.6 / 399.7 / 503.4 / 439.4 |
| vbefore | 610.679–614.179 | −29.6 · 161/346 · 218.7 / 334.9 / 424.1 / 338.5 | −30.0 · 162/346 · 218.0 / 327.8 / 422.8 / 338.9 |
| vcry | 620.825–622.76 | −35.2 · 123/189 · 207.5 / 222.2 / 235.0 / 224.2 | −35.7 · 123/189 · 207.3 / 222.2 / 235.0 / 224.6 |
| vnight | 633.569–637.769 | −35.5 · 129/416 · 229.5 / 260.5 / 293.6 / 266.2 | −36.0 · 120/416 · 228.4 / 255.8 / 293.1 / 260.4 |
| vstay | 858.206–867.917 | −27.7 · 523/967 · 250.1 / 295.9 / 329.1 / 312.9 | −28.1 · 519/967 · 250.8 / 296.0 / 329.1 / 313.8 |
| vfinal | 1261.508–1263.443 | −23.5 · 74/189 · 371.2 / 378.4 / 439.8 / 422.1 | −23.9 · 74/189 · 371.1 / 377.5 / 438.7 / 422.2 |
| vhi | 216.537–218.472 | −27.3 · 91/189 · 344.0 / 572.6 / 664.9 / 642.2 | −27.8 · 90/189 · 343.9 / 580.2 / 666.1 / 642.7 |
| vreply | 69.75–81.497 | −33.3 · 297/1170 · 288.4 / 337.7 / 389.1 / 337.7 | −33.7 · 296/1170 · 288.2 / 337.5 / 389.6 / 337.5 |
| vcontact | 285.508–299.989 | −25.0 · 1004/1444 · 364.8 / 543.6 / 660.6 / 591.0 | −25.4 · 999/1444 · 364.8 / 544.2 / 661.0 / 591.1 |
| v1 | 45.725–47.66 | −25.3 · 86/189 · 340.2 / 396.4 / 431.4 / 400.9 | −25.8 · 85/189 · 339.7 / 396.4 / 429.8 / 399.5 |
| v2 | 484.413–489.385 | −25.7 · 255/493 · 322.2 / 377.8 / 413.5 / 383.9 | −26.1 · 255/493 · 322.1 / 377.8 / 413.6 / 383.8 |
| vraise | 523.256–530.665 | −27.3 · 346/736 · 257.1 / 321.1 / 438.1 / 332.1 | −27.8 · 344/736 · 259.6 / 321.7 / 437.4 / 332.9 |
| vthink | 773.82–777.557 | −29.7 · 128/369 · 261.1 / 284.0 / 313.3 / 284.0 | −30.1 · 128/369 · 261.1 / 284.0 / 312.9 / 284.0 |
| vyes | 932.417–935.221 | −35.6 · 65/276 · 196.3 / 209.7 / 219.3 / 209.9 | −36.0 · 63/276 · 196.3 / 209.3 / 217.8 / 209.6 |
| vjoy | 1133.728–1137.062 | −37.2 · 7/329 · 221.1 / 241.8 / 322.7 / 241.8 | −37.6 · 7/329 · 221.0 / 242.8 / 322.8 / 242.8 |

The mid mix drops about 7 dB from vask to vprivate. The longer interval includes a pledge and trailing quiet. This compares two windows of different content, alongside an audible change of delivery. Compare the two parts of her account (vt1 and vt2) and the contrast between Margarete’s obligation and her later announcement (vowed and vstay). The latter includes Tomari’s response at E257 and stops before the boast. Its median near 296 Hz cannot replicate G173’s 305.1 near E261–263. Sumire’s very high response at the arcade agrees in direction with G’s contrast to the shrine. Her polite withdrawal there is much closer to her thanks in the cold. Shiki’s request has a narrow central half. One short turn cannot establish the least variable member. Kinako’s thanks to the chair at 45.725–47.66 and demand around 484 differ much less than some turns with the same person. The text test at E284,286 is decisive against a categorical room rule. Only seven frames survive for the quiet echo after the child. Even when coverage is much better, octave choices and pitched backing can undermine a speaker inference. D113,132–133,171 use speech and image evidence independently.

### Exact zero, decay and reply

Maximal runs longer than 10 ms in the five indicated neighborhoods with both channels zero. Seconds and duration. In addition to float, compare a signed 16-bit decode of the entire MP3 with that float stream multiplied by 32768, rounded to nearest even integer at ties and saturated. The two integer routes agreed sample for sample on all sixteen test windows. Record `a91d4f3b3c6ee28b21ce98a9bdaafeb44c6f5e8210398cf8eb8d3b9fb66fb167`.

| Place | Original float | MP3 float | MP3 signed 16-bit |
|---|---|---|---|
| z1 | 0–1.4985 (1.4985) | 0–1.477 (1.477) | 0–1.5035208 (1.5035208) |
| z2 | 98.0735–98.5385 (0.465) | 98.0749792–98.529 (0.4540208) | 97.8942708–97.9046667 (0.0103958), 97.9054167–98.5355 (0.6300833) |
| z3 | 187.6335–188.4785 (0.845) | 187.6429792–188.449 (0.8060208) | 187.4758333–188.4808542 (1.0050208) |
| z4 | 782.7935–783.4885 (0.695) | 782.7949792–783.477 (0.6820208) | 782.5023542–783.4922292 (0.989875) |
| end | 1415.5135–1417.311 (1.7975), 1418.1135–1418.476 (0.3625), 1419.8735–1423.09 (3.2165) | 1415.5189792–1417.285 (1.7660208), 1418.1229792–1418.465 (0.3420208), 1419.8749792–1423.09 (3.2150208) | 1415.3451667–1417.3150417 (1.969875), 1417.916375–1418.48025 (0.563875), 1419.673625–1423.09 (3.416375) |

G’s first .9 s are covered. Around the opening, 97.70–98.54 still contains 6,873 sample pairs with at least one nonzero value in the integer decode. On the way out, 187.48–188.48 is entirely inside its run. The apparent .99 s before the first rain is credible by duration on that decode, but 783.50 runs past its end. E238 starts at 782.997 before the zero run ends at 783.4885. Compare E337 at 1143.503 with the rise near 1144.3 and E373 at 1271.179 with the roar around 1271.31. Both terminal music signs come after the two spoken stretches. On the original, decoded stereo is zero from 1419.8735 to 1423.09. Every available sample under E416 (1421.040) and E417 (1422.975) is silent. The last eight milliseconds of E417 extend beyond the recording. No later story, universal digital floor or fixed gap across decoders follows.

In the Japanese and MP3 float decodes the café hold, 1141–1146 and 1268–1272 contain no such zero sample pair. Use a level criterion for the following comparisons. Complete nonoverlapping stereo blocks unless marked. MP3. Record `27408e31361ac93b224f6b15b823a66a9aa12dc15b66e1f84d423314847e8347`.

- Count to answer, D145. At 1102–1104.06 mid −69.18. A run below −60 starts at 1101.40 and reaches 1104.75 in 50 ms blocks. A different 20 ms test is below −60 through 1132.30–1133.80. The candidate 1132.80–1134.02 already includes new sound.
- Shout to song, D145–147. At 1143.35–1144 the tail gives −41.14. Below −60 from 1143.65 to 1144.30 and below −85 only from 1144 to 1144.30 in 50 ms blocks. The 100 ms trough at **1144.2** is −99.73. Listen again at 1144.3.
- Song to roar, D157. The 2.36 s bracket includes decay. The lowest full 20 ms sliding by one sample reaches −97.99. Both versions have 1.93 s below −85 in 10 ms blocks from 1269.38. This measures our soundtrack, with no timing of a first spectator's response.
- Comparing peaks, D158–159. Rank 100 ms bins by absolute channel sample and keep starts at least four seconds apart in descending order. For 1272.1,1040.6,1141.2,1284.6 the MP3 gives −.989, −1.682, −1.884, −1.894. Original stereo gives −.803, −1.176, −1.384, −1.314. A change of roughly seven dB between peaks in song and stands differs from the 2.46 dB change of MP3 RMS. The latter includes talking. The greatest 100 ms RMS of either version is at 1141.2, −13.35 original, −13.77 MP3. The last huddle response has its own claim to prominence.

### Musical comparisons by ear and by measurement

**Density and pulse.** The first voices in 10 sound remarkably exposed. The 40 to under 200 Hz share of total power in 250 ms Hann windows, stepped 62.5 ms on both channels, goes from .23% over 1144–1151.2 to 12.81% with the same start and an end at 1152.3. Then 50.41% through 1166.1. The change agrees with hearing support coming in under the extended title, without separating that support from vocal fundamentals. For the pulse, use polyphase decimation by four on the mid signal, giving 12 kHz. Apply the SciPy short-time Fourier transform without padding, Hann 600 samples every 60. Sum positive successive changes of log(1 + 500 times STFT magnitude) over 40 to under 5400 Hz. Subtract mean, autocorrelate and divide by zero-lag value. Local maxima across lags 55–180. Over 1144–1268.7 the 87-step lag (.435 s) gives .4822. At 174 and 131 steps, .4699 and .4668. In the middle third 131 even exceeds 87. A recurring rate around 138 per minute helps describe the motion. No unique metrical analysis follows.

**Competing pitch profiles.** Stereo mean power with a symmetric Hann in the 250 ms windows above. Assign each bin to the closest equal-tempered semitone at A440, remove octave distinctions, normalize each frame by its in-band sum before averaging. Compare by Pearson correlation against all rotations of Krumhansl–Kessler major and minor profiles. Each cell gives best match and coefficient with 65–1760 Hz amplitude, then power, then 130–3520 Hz amplitude. Lowercase m for minor. This tests the stability of a hearing across treatments of the same mix. It gives no score, separated line or identified singer. Record `7ce5a65fc095ecf11124a3d083fc132de6e6be92cff29b56b644afc8efed0651`.

| Window | Seconds | Original Japanese | Supplied MP3 |
|---|---|---|---|
| sa | 1144–1152.3 | B 0.947 / B 0.953 / B 0.921 | B 0.945 / B 0.953 / B 0.921 |
| sb | 1152.3–1166.1 | B 0.783 / B 0.773 / B 0.791 | B 0.782 / B 0.772 / B 0.790 |
| sc | 1166.1–1172.9 | F# 0.681 / D#m 0.705 / F# 0.736 | F# 0.678 / D#m 0.704 / F# 0.733 |
| sd | 1172.9–1187 | F# 0.744 / D#m 0.751 / F# 0.807 | F# 0.742 / D#m 0.751 / F# 0.805 |
| se | 1187–1193.3 | F# 0.680 / F# 0.737 / F# 0.747 | F# 0.679 / F# 0.737 / F# 0.744 |
| sf | 1193.3–1207.2 | F# 0.689 / F# 0.696 / C# 0.751 | F# 0.687 / F# 0.695 / C# 0.750 |
| sg | 1207.2–1221.2 | B 0.641 / C# 0.663 / B 0.706 | B 0.638 / C# 0.663 / B 0.703 |
| sh | 1221.2–1235 | F# 0.852 / F# 0.786 / F# 0.874 | F# 0.852 / F# 0.785 / F# 0.874 |
| si | 1235–1251.6 | B 0.669 / G#m 0.606 / B 0.749 | B 0.667 / G#m 0.607 / B 0.748 |
| sj | 1251.6–1268.7 | B 0.898 / B 0.922 / B 0.918 | B 0.898 / B 0.923 / B 0.917 |
| song | 1144–1268.7 | B 0.789 / B 0.815 / B 0.800 | B 0.787 / B 0.815 / B 0.798 |
| ed | 1327.38–1415.5 | E 0.778 / E 0.902 / G#m 0.792 | E 0.777 / E 0.901 / G#m 0.791 |
| word | 1323.5–1327.26 | E 0.701 / B 0.762 / B 0.812 | E 0.700 / B 0.763 / B 0.809 |
| you | 1327.38–1336.016 | E 0.738 / E 0.684 / E 0.787 | E 0.738 / E 0.684 / E 0.786 |
| ending | 1336.016–1415.5 | E 0.770 / E 0.898 / G#m 0.792 | E 0.768 / E 0.898 / G#m 0.792 |
| on | 1327.4–1336 | E 0.738 / E 0.686 / E 0.787 | E 0.737 / E 0.686 / E 0.786 |
| cl | 1266.7–1268.68 | B 0.870 / B 0.820 / B 0.837 | B 0.870 / B 0.820 / B 0.836 |
| gtr | 777.79–778.99 | E 0.808 / E 0.752 / E 0.803 | E 0.808 / E 0.752 / E 0.803 |
| drop | 1325.9–1327.25 | E 0.669 / E 0.678 / E 0.795 | E 0.668 / E 0.677 / E 0.792 |
| wind | 726.7–735.5 | D# 0.887 / D# 0.897 / D# 0.787 | D# 0.887 / D# 0.897 / D# 0.787 |
| windlate | 737.5–745.1 | Am 0.492 / Am 0.429 / Am 0.537 | Am 0.492 / Am 0.428 / Am 0.535 |
| attack | 1144–1151.2 | B 0.961 / B 0.958 / B 0.938 | B 0.960 / B 0.958 / B 0.938 |
| finalintro | 1251.5–1261.4 | B 0.794 / B 0.760 / B 0.847 | B 0.795 / B 0.761 / B 0.846 |

D148 and D166 take the changes between columns seriously. A broadly B-centered return with passages near F sharp suits the two hearings of the wind line within the insert. A minor alternative in sc and sd changes with the weighting. Similar E color around the guitar and the entrance of the ending is most plausible over the shorter windows. At 1323.5–1327.26 B already competes. No exact cadential progression, modulation, relation of keys to a character or fixed ensemble precision inferred. A further check at the photograph, 433.5, 433.6 and 434 to 449.4, favors F throughout even under the other weightings. The whole 726.7–746.6 favors E flat or B flat while a shorter late span weakly favors A minor. Speech contributes too. Leave the actual keys there unassigned (D170). Additional test `596d433c372ce86753c660e1d46df811ee6f130d6dd9071181389006fba2c4ed`.

**Attacks.** Complete left-aligned 5 ms stereo power on the original. Local peaks above −80 dBFS at least 7 dB prominent and 55 ms apart. Compare 239.545 with the earlier 20 ms value and the two pictures on either side. Four comparable positions at 646.02, 646.53, 647.01 and 647.50 precede the louder release at 648.235. At 777.855 and 777.925 two closely spaced peaks belong with one visible pick stroke. The MP3 across 777.8–779.58 has prominent peaks at 164.8, 209.1, 248.3, 330.7 and 372.1 Hz (single symmetric Hann, 262144 point FFT, power averaged across channels). E with an added ninth is reasonable. No claim of an open-string voicing. Additional original mid tests of the bell, room and rain use the same transform size on each specified window. The grid precision exceeds the frequency resolution of these short passages. Record `2af334933a255a24026000418ce88afad7cd689d76f36eb9ee25c7789033030a`.

**Where the chorus is.** Over wind1, wind2 and wind3 the MP3 power above and including 2 kHz is about 2.76%, 10.64%, 20.12%, with power centroids at 949, 749, 1305 Hz respectively. Sum across channels and complete 50 ms symmetric Hann intervals from each left edge. The middle interval includes a response. Even as the singing becomes much easier to hear, two backs and distant letters fail to put singers at a particular microphone or behind a wall. Neither a filter nor a live source can be reconstructed from these differences.

**The two rains.** For 783.5–798 and 1107.5–1117.5, first resample the exact excerpts using polyphase filtering. Measure the mid with one full symmetric Hann per excerpt for power and, separately, mean magnitude centroid over 2048 samples stepped 512. Include DC. The direction is stable across bandwidths and treatments. The numerical values change. The latter calculation approaches G311–312 more closely.

| Signal | Mid RMS dBFS | Side/mid RMS | Power above 3 kHz | Power centroid Hz | Mean magnitude centroid Hz |
|---|---|---|---|---|---|
| MP3 44100 | −40.87 to −47.67 | .770 to .857 | 39.64% to 23.68% | 3651 to 2180 | 5689 to 3850 |
| MP3 22050 | −41.22 to −47.70 | .765 to .858 | 35.05% to 23.04% | 2974 to 2096 | 4125 to 3319 |
| Original 44100 | −40.51 to −47.26 | .759 to .853 | 38.93% to 23.23% | 3640 to 2152 | 6142 to 3972 |

By 1113.5–1114.9 there are already prominent pitches around 831, 416, 277 and 554 Hz, still evident as the laugh approaches. The ratio of side to mid can exceed two in the held-drop view. It neither dates the end of the rain nor measures its intensity on its own. See D140–144 for the visual and vocal evidence.

### What actually returns

**Procedure and correction.** Original Japanese against complete bundle MP3, including same-episode comparisons. Half a second of extra context where available. Polyphase resample to 8 kHz. Find the largest Pearson correlation of each window with all possible reference starts, mid and side separately. Lags below are added to current time. Reject the preliminary comparison for S3E10 and S3E11 in full. Subtraction of nearly equal values in quiet reference intervals gave a coefficient above one near 176.47 s of S3E10. The reported reruns reject inputs below −80 dBFS AC RMS and check each best match by a direct centered dot product and norms in double precision to within .00001. Use only the checked runs `cbb5e6d1b04858d5ffb719267a7aeb924b71f48bb290ec0b4f5ff2e466505f6e` and `89b9cbac34d1ad64944b4b1055a25b53249b9a584947b027ba023fbbd7d562c0` and the separate earlier ending tests.

- Opening. 99–187 against 85–180 of S3E10. All 175 one-second windows at half-second steps align at −11.011 s on both components. Median .992 and .949. Compare the changing picture after the white car in W2 and W77. Similarity in a running scene need not imply repeated sound.
- Bell. 188.44–193 against 260–270, .4 s every .1. At 188.64 mid .952 at +74.61625. Peaks around 119 and 308 Hz in both 188.54–190.68 and 263.15625–265.29625 support the return. Neither specifies a physical bell.
- Water. 783.46–797.46 against 1100–1123, .6 s every .15. Of 90 visits, 75 mid and 58 side give a best match within .4 ms of +320.06975 at r above .38. Mid .609 at 790.36, side .572 at 789.46. Compare the laugh separately, 791–801 against 1114–1126, .35 s every .05. Mid .800 at 798.6, lag +320.304625. The common sound bed and the high laugh have different placements in the two passages.
- Weaker parallels. Best mid .303 and .165 for 726.5–745 and 726.5–737.5 versus 1142–1160 and 1250–1268 respectively (1 s every .25). Best mid .330 for 157.5–161.5 versus 997–1008 (.4 every .1), .135 for 777.7–779.4 versus 1322–1337 (.5 every .1). No compelling shared waveform in those tests. A verbal or musical relation can hold without identical sound.
- Ending. Against S3E10, 1326.5–1332 versus 1316–1341 (.25 every .125). Already at 1326.5 the side gives .866 at −1.001 while the mid gives .387. At 1327.5 mid .974 and side .901 at −1.001. A secure marker, not an estimate of the first common sample. In the .5 s test starting at 1334.5 (.125 steps from 1326 against 1316–1340) .989 and .838. Compare 1327.5–1335.9 to the music around each of the nine earlier ending markers, twelve seconds before to 1.5 after, .6 every .2. The first side maxima for S3E01–09 are .954, .843, .960, .947, .906, .894, .961, .284 and .943. In S3E08 the early signal is less clear, but the mid has .985 at 1335.3 and lag −1.001. The matching S3E08 interval ends at 1334.899, before its 1334.98 marker. This supports shared material ahead of the usual picture. Timing and dramatic work still have to be judged episode by episode. In this one the graduation letters are there before the guitarist and through part of the new accompaniment.

### Decisions after the second critical review

The same C returned after both accounts were open. C examined the complete proposed edition, Japanese cues and comparisons, verified the 61 bound returns, checked selected measurements and recovered the two hashes of the earlier reading. C had the filtered entering report for earlier history. This was an exposed review of documents after a context renewal, with no new listening or viewing. The later full-size credit inspection was the coordinator’s. The reviewed proposal (`33f509f3d17d95f1a2b451d782345b9764653b146ded21266c530675a0ce06db`), challenge (`2766a3343c9cf0be31b5e310a6c42bfc00fbaa09451b0abb03e6ffa810b0f95f`), dispositions (`a3796f49e865f321fad8c20466a591b7a044f134b4a8c8440a83bede6adb57b9`) and additional credit observation were bound at 08:07:44 UTC on 15 December 2026 under `30354b8a1015e5a755a9a49b2d9b7aa5ad2dd3a9bcdd843b8bd6c6df5f8d5677`. The [reconciliation](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S3E11_GPT_AUDIT_RECONCILIATION_V2_4.md) and [decisions](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_07.md#s3e11-accepted-source-specific-records) include the amendments.

**Reading the earlier locators.** F is a retained picture identifier. F449 is at 378.628 seconds. NS counts the retained list from one. Neither is a video frame ordinal. The 87 exclusions concern shared references counted separately from 864 primary matches among 928 archive files. The 235–267 and 783–806 passages in the first account have context beyond the printed limits. E92 begins at 267.958 and E241 at 808.991. Use W3 and W9 for those continuations. Apply the correction of −1.720 s to the additional WEBRip text only. Its broadcaster is unconfirmed.

- **Both requirements were there already.** C’s strongest objection concerned the first paragraph after the links in the proposed introduction. E158 asks for a fitting last song and one possible precisely with eleven. E204 repeats the first requirement. After the two ideas fail, Natsumi returns to the second and Kinako identifies whose last song this is. G147 has both. W85 supplies evidence for E212 which W56 cannot. Keep Shiki’s question, the failure to agree on a design and Kinako’s pleasure in the company. Whether Shiki means to tease her is less secure.
- **A question can conceal an assumption.** Keep the difference between a guess and an explanation in the lab. The date Ren gives belongs to her own trust. Four different contributions to the Vienna conversation need not mean four different states of knowledge. The edit leaves out an answer. That is less evidence for deliberate withholding than an express request for secrecy or a refusal to tell someone yet. G394 and G460 already reserve a destination and a six-member future. D107 and D175 preserve these reservations. D127 rejects the implication of G534’s heading. The body and the longer account support the decision.
- **What the musical readings explain.** A conventional showcase could still give everyone a turn. It explains less about four people hearing a continuing phrase differently, and less about how even a foregrounded voice can admit an answering part. Retain both M3 readings. G274 and G279 already identify the two replies and the two verbal changes. The doubts concern isolation of parts and the extent of unison. Compare one call apiece in the count with the much less even distribution in song. G316’s protective grouping is a productive visual reading. D156 adds the two lifts on opposite sides of the break.
- **Precision and the limits of the returns.** D131 accepts the reported musical entry within E291 and rejects the English claim of pure silence. D142 strengthens G495’s separate results at two bandwidths. The measurements are of mixes. W79 ends before the later bare-eyed face, E-reply begins after the first sung answer, W83 ends before the later individual audience calls and F-student ends before the guitar emerges. Use the later or more extensive windows identified with the events. The two final music signs have no audible counterpart in the available samples.

**Names and earlier references.** I checked the claims against the episode’s address forms, labels and turns, using the picture to separate people who share a cue. I checked the eight new behavior identifiers against the earlier headings. All are new. The five earlier targets each identify one entry, including two for Margarete. The objection to Natsumi’s camera is LLS-BHV-WIEN-S3-013, the plan she gave Kinako is LLS-BHV-WIEN-S3-014. The new decision revises the latter. Keep Margarete distinct from Vienna and the sister on the visit distinct from the school’s authority. An unlabeled scout, people in transit and unlocated singers may be described by role. Do not transfer one title to another responsibility. The school chair, the club president, the present and incoming council presidents and the proposed musical center do different work.

**What remains unresolved in G.** Read these alongside D176, the one OPEN transition here. They limit what can be carried forward. Earlier decisions retain their own historical scope.

| G | Limit at this exit | Current decisions |
|---|---|---|
| 424 | A date and terms for attending. Neither actual attendance nor a parting scene follows from the notice. | D081,083,162–163 |
| 425 | The council succession has evidence. The club offices and the distribution of work remain separate questions. | D057–058,132,175 |
| 426,506 | Kanon’s visit is over. Her concern about living alone has no recorded settlement. We have Margarete’s report of speaking to her, without the scene. The edit cannot tell us all that Chisato knows. | D032–034,047–048,103,105,127 |
| 427,507 | A promise about the stage, an earlier Beijing intention, a present question about Shanghai and evidence for both parents in the stands. No settled destination or parental position. | D018–019,059–060,063,106–107,133,137 |
| 428 | Ren’s confidence concerns the school. Sumire reports several approaches. Neither gives her next address. | D020–022,108–109 |
| 429 | Margarete announces a decision. Only a limited circle is known to have heard it. Neither final enrollment nor the response in Vienna is supplied. | D051–053,127–129,180 |
| 430 | Tomari states a desire to pursue a dream with her sister. She also makes an offer to someone else. The extent of her own plans and the earlier question about a third jellyfish remain open. | D028–031,128,176 |
| 503–505 | The match to Kuromitsu and the match to Mei’s shelf both improve through comparison with earlier episodes. No local naming in either case. No distribution of actual creative labor follows from the production credits. | D012,042,100,118–119,146,168 |

**Exit.** The accepted account includes answers to A01–29. G474–477 remain prospective for that reader alone. The independent account and the first reading retain their own evidence limits. No accepted finding depends on resolving an unseen conversation or an optional attribution. Keep the observations, checks, dispositions, return manifests and reproduction instructions. Release only temporary viewing and measurement copies and inspection sheets after verified readback.

### Recovering the reading before comparison

The first account is preserved in the episode file. Its last 82,027 bytes, including the final LF, are the original analytical body. SHA-256 `c888870baabaedf29aa44e30e9077ef231d14a584de71890e72a64120f2c1cc7`. To recover the full frozen candidate, put the following header (restore the archive suffix by appending a period and lowercase zip immediately after the final s in the source_bundle value), terminated by two LF bytes, before those bytes. Use UTF-8 without a BOM. Together they have 84,209 bytes and SHA-256 `95424fd42a399a3ffdfb8557886c1723cb52dd19cbc91c0b2c71321eed4a6b21`. The header records that stage alone.

```yaml
---
series: LLS
artifact_type: deep_reading
artifact_role: DEEP_READING
scope: S3E11
generation: V2.4
status: draft_noncurrent
source_boundary: Japanese-audio TV S1E01-S3E11
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
mutable_in_place: false
season: 3
episode: 11
episode_title_japanese: unverified at freeze
episode_title_source: A03 queued for picture-text identification
artifact_id: LLS_S3E11_DEEP_READING_V2
analysis_mode: prospective GPT continuation with independent contributions and internal review
source_bundle: LLS_s03e11_screenshots
source_sha256: 57cc79eb183b654045bbea2ca4c940f58f8ecbb1fcf5f4640b2705d8ed16468a
source_bytes: 178437395
source_language: Japanese audio and corrected Japanese SRT with aligned WEBRip SDH text
semantic_evidence_boundary: S1E01-S3E11
future_semantic_evidence_used: false
entered_from: accepted through S3E10 at 78381b9da710735efb6e68b109f3e5cd39b4d313
analysis_method: LoveLiveSuperstar_Analytical_Method_V2.md v2.4
architecture_protocol: LoveLiveSuperstar_Multi_Document_Architecture_V2.md v2.4
inspection_lanes: [VIDEO_FULL_EPISODE_ESCALATION, CONTINUOUS_AV, JT, AF, AM]
retained_frames: 862
contact_sheets_reviewed: 0
program_audio_duration_seconds: 1423.09
audio_preflight_status: verified original Japanese stream 1 and complete bundle audio
audio_sha256: 69a1f1f632c4c7c552b023efa7da82cc1411e3708b41248c35d77183e04fcebd
audio_codec: mp3
audio_sample_rate_hz: 48000
audio_channels: 2
acoustic_audit_status: original stereo and complete derivative checked at GPT freeze
auditory_perception_mode: timed program sound with sampled pictures and focused replays
source_lifecycle: owner originals retained externally
model_ledgers_updated: false
local_cleanup_status: private working material retained pending verification
retained_local_derivatives: calibrated viewing copy and supporting analysis records at freeze
transaction: LLS-AV-GPT-AUDIT-REC-01-S3E11
observation_freezes: 034826b17d1add107e48a7e2d269fb190f160e5766158e102bf52d8875feff5b
blind_order_achieved: true
blind_order_scope: source roles through individual seals and this reading before its corresponding comparison
pending_av: A01-A29
---
```

<a id="s3e12-source-note"></a>

## S3E12 source and reconciliation record

[Prospective GPT reading](../02%20Episode%20Deep%20Readings/Season%203/LLS_S3E12_DEEP_READING_V2.md) · [Reconciliation](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S3E12_GPT_AUDIT_RECONCILIATION_V2_4.md) · [Decisions](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_07.md#s3e12-accepted-source-specific-records) · [Music](LLS_MUSICAL_DRAMATURGY_LEDGER_VOLUME_02.md#s3e12-musical-dramaturgy)

### Admission and sources

The [music readback](../07%20Audits%20and%20Manifests/LLS_GPT_AUDIT_RECONCILIATION_STATUS.md#music-continuation-release) verified the S3E03–08 backfill and its integration. The [earlier release](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/commit/41affdc18e17bc3afcd98af6f50ec70dcc628b24) cleared the historical V2 S3E09 continuation hold under the owner’s conditional instruction. G483 preserves the state at the end of the independent run. This episode neither releases a hold nor authorizes further work. This fourth reading started on `143fb9d06f8ecc6a9f58c682abdc534cb1d92cb5` after the [integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/49496108130) and [unchanged housekeeping](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/49497519100). [PR 966](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/966) was open at entry. Its [audited](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/49498873007) integration head e459cf4927004ac080cebf87c1ae69283fa6f6bc and merge 3eca2bdd232f1fbc6e166eccb589c46ddb74d60d retain the same title tree `9dceaa1211d4812a7d64a498a6b141205a79babf`. The checkout advanced through that merge to c05e2075a60ed089d377d5ac4a6c233d9b2781d5 before the proposal freeze. The character registry changed on main, leaving the title tree intact. Earlier checkpoint `ce7bfcd480a18af6f634b044f69fe6b1bb3f43721933eed0504c379954c6d2c8`. All 74 locked witnesses preserved on entry. Thirty-one earlier projections checked. The two season two administrative warnings remain outside the prospective contexts. No historical GPT episode to audit here. The corresponding independent interpretation was withheld until the GPT reading was sealed.

| Source | Checks |
|---|---|
| Japanese program | neoDESU S03E12 Blu-ray, 367,731,437 bytes, SHA-256 `c3540662f1bed9ca42f66b9eef630ad30e5ab18dd4f18627c1f28a76758491bc`. HEVC stream 0, Japanese opus stream 1 (48000 Hz, 2 channels). Duration 1,422.098 s. |
| Bundle | 155,626,725 bytes, SHA-256 `e9263ecb7cbb123f6eda89e695bed188101bc8fbd7936c0ec784a6b725e39bff`. 729 primary matches among 782 files, including 727 retained pictures. F is the original frame number. NS indexes the retained list from 1. 0 references excluded. 3 of 4 matching Phase 0 rows have complete identity fields. No inferred fields. |
| Corrected Japanese | ASS, 77,408 bytes, SHA-256 `05018d2baea8a6318e1fc394ada8383a5a67a5bb8fb9c6f1151dfea6a133aae6`. E1–590, L00016–L00605, 393 distinct time intervals. E counts overlapping and nonverbal events. |
| Broadcast | NHK E S3E12, member SHA-256 `956f67c34e3bde780b8c703b9ef37dcc39949ba7661bd8d2d57ad4f3e82b8c8c`. Apply −0.170 s once to the original file. B records here are already shifted. B numbers preserved. 392 intervals retained. Of 393 Japanese time groups, 392 match distinct B intervals with a maximum endpoint difference of 5 ms. After NFKC and removal of spacing and style marks, 373 match as whole groups and 19 by ordered subsets of simultaneous lines. E590 repeats a music symbol. The nearest retained cue B392 begins 24.996 s earlier. Exclude that false match and the three broadcast intervals that cross or follow the program boundary. The two texts can share a source. |
| Complete audio | MP3 28,443,131 bytes, SHA-256 `fcb1319bc1f63b93a7eb7b11bf4f74fc5d38de4b72a517c13f49bdba447ae12b`. Strict decode passed. At 18, 700, 1350 s compare 40000 samples per window at 8000 Hz. Maximum absolute lag 0.0 s. Normalized correlations 0.99986, 0.99984, 0.99938. A local clock check only. |
| Joint viewing | Private 960 × 540 H.264/AAC, SHA-256 `ca515003eab336a3d403b347b2a586983bb3ba459078f31b74ccc75590b16283`. RTX 3080 Ti CUDA decode and scaling, NVENC encode. 34,096 pictures from 0.0 to 1422.046 s. Maximum picture clock drift 0.0 s. All 68,260,320 original stereo frames retained before encoding. Ignore the 544 additional decoded AAC frames. The first-party tool reports 1422.09 s. Sound returns at 24 kHz with timed picture samples. Hashing and acoustic work on CPU. |

Three complete Phase 0 records bind the ZIP. One CSV row lacks hash, CRC, duration and cue and frame counts. No imputation. The program uses clock zero, with nominal picture ordinal within about 0.5 ms of PTS. The additional subtitle source is labeled NHK E. The shift is specific to this file, with 310 fit anchors and a reported 5 ms 95th percentile residual. The alignment test includes both ends. Broadcast row 393 at 1420.116–1465.094 crosses the boundary. Withhold it and rows 394–395. E590 prints 1420.12–1422.10. Preserve its text through the printed end, two milliseconds beyond container duration and ten beyond the sound. Related Japanese witnesses can share omissions. No reliance on English caption repair.

### Personal encounters

`LLS-AV-GPT-AUDIT-REC-01-S3E12`, Q001–004. One repository-aware coordinator and sole integrator outside four fresh contexts. P principal reader, whole episode, visual form and acting. L performed voice, Japanese, behavior and relationships. M musical dramaturgy, dance, environment, score and sound. C independent source criticism. Requested gpt-6.3-astra, extra high for P, M and C, high for L. GPT-6 family exposed, precise serving and effort unconfirmed. Scripts for technical work, first-party Video Understanding for Japanese sound with timed pictures, original stills for detail. No external commission.

The four first tested Japanese sense and writing, small image codes, speech, a mismatch of sound and picture, moving disk, changes in the field and a late tone. In a mock with three measured bursts P and L heard two, M and C three. A brief star appeared once to P, twice to L on a sample grid and escaped the sparse M and C passes. There was one original picture of it. The coordinator had the synthetic reference and earlier returns, and rechecked the mock. This is a reason to inspect a specific place again, measure precision separately and avoid giving a survey sample the force of an original frame.

| Reviewer and episode landmarks | Inspected before exchange, including repeated pictures |
|---|---|
| Q001 P · P01–04 at 0,703,1393,1419.5 · F4/490/1093 and final black | S01–16 at 0.25/s then 0.5/s, 364 pictures over 60 survey pages. Four probes, R01–39 and survey total 59 requests, 145 pages, 1,120 pictures, 123 sound blocks and eight original stills. Up to 5/s. P04 row restored from the receipt after simultaneous log writes. No reported display loss. |
| Q002 L · P1–4 near 38,718,1039,1041 · F25/498/770 | A1–12 with probes and returns through R27. 1,095.09 distinct seconds. AV except 263–269, 315–354, 503–539, 655–663, 754–790, 990–1009 and 1212–1395. 43 requests, 102 pages, 618 of 682 pictures, 85 sound blocks, three original stills. Up to 5/s. Display losses on R17–20. R21 retested 1120–1125 and R22–24 replaced R18–20. |
| Q003 M · P1–3 near 0.5,709.8,1380.5 · F3/495/1059/1070/1092/1093 | S1–20 at 0.2/s, 297 pictures and 60 pages. The last sound block of S1 at 72–96 was supplied to the ear by R1. Through R36 with probes and survey, 59 requests, 162 pages, 1,134 of 1,218 pictures, 134 sound blocks logged, six original stills. Up to 4/s. Missing pictures on R9–10, R22 and R29–31 addressed at R12, R23 and R32–34 with possible grid changes. |
| Q004 C · P01–03 at 0,688,1333 · F8/489/1074 among eleven originals | 1,169.09 distinct seconds. AV except 264–291, 475–549, 568–590, 659–688, 734–800, 834–844 and 987–1012. Through R51, 84 requests, 129 pages, 1,037 pictures, 116 sound blocks. Up to 6/s. Japanese in advancing groups sometimes ahead of AV, interleaved arrivals within adjacent intervals. |

Both P and M accounted for the full sound, 34,130,160 samples at 24 kHz, with the reported repair. All episode cursors checked. Picture and sound page edges may differ. The whole Japanese stream was read by each person. P read in cue-start order with the verbatim Japanese, checked all 590 stripped bodies for agreement and used selected styling checks. The others also checked raw lines at material sites. All used aligned B text. The episode checks support navigation to about half a second near matching landmarks. The wider survey grid is much coarser. No native-rate viewing claim.

The administrative resumption notice named the title, a checkpoint, an earlier integration and the hold. Before the four source seals, P alone saw a filtered analytical account through S3E11, SHA-256 `c72c5824f893a350f7ede3f6c6ff44fb56ccfbb44eba8762c913af08ed759208`. C read that same packet during the internal exchange after the seals. No complete earlier ledgers. No evidence of current interpretation exchanged before the source seals. General name familiarity possible. P had 24 seconds of opening text with the first 12-second probe, then chronological inspection and sixteen captures before the synopsis. The capture freeze at 08:51:33 UTC on 15 December 2026 has SHA-256 `60759c6392fdd1476b1c4058abc867771817a36fea5ab56340539a737d220cbf`. Checked all sixteen hashes and their order. The first synopsis followed at 09:19:17 UTC. Returns include a short leap missed on the credit survey. Other reviewers’ retrospective checks cannot replace this prospective record.

W1–16 give the coordinator’s sound survey with pictures at 0.125–0.2/s. W3 restores the last 48 seconds of W2 sound. W17–49 are local checks up to 8/s. Use W13 across the last 82 ms of W28. Exclude 19 lost pictures on W46 after 713.76, retaining 737.57. W49 revisits the critical corridor passage from 714.94. Original F39/42/321/736/1087/1093/1095. Treat delivery totals and perceived detail separately.

### Coverage and reading guide

E ranges include neighboring uncaptioned material. P1 means S3E12-P-O001, likewise L, M and C. P32 comes from the post-capture returns, still before exchange. R identifies a return by that reader. The middle column gives overlapping support and context, including text outside the narrower AV scopes. It does not claim that each observer repeated every moment. W identifies the additional pass.

| Japanese | Survey and independent observations | Issue |
|---|---|---|
| E1–10 | W1/W42, P1, L1, M1, C1 R05 | Café entrance, umbrellas, packed case, claim about sleep. |
| E11–26 | W1, P2 R01, L1 R1, M1, C1–2 R01 | Yesterday’s advice and a newcomer’s own experience. |
| E27–36 | W1/W18/W41, P2 R01, L1 R1, M1, C2 R01–02/R04 | Whose assent follows the qualification? Open arms, voices and the owl. |
| E37–50 | W1–2/W18, P3–4 R01–02, L2, M2 R1, C3 | Counter card, particular drink, relief expected, attention already taken. |
| E51–68 | W2, P4 R02, L2, M2 R1, C3 R03 | Pencil under the voice. Two wishes and an impossible request. |
| E69–78 | W2–3, P5, L2 R2, M3, C3–4 | Permission to see a friend, a split screen, a promise to call back. |
| E79–90 | W2–3, P5–6, L3, M3–4 R5, C4 | Two people at the assembly point. Who says she passed? |
| E91–114 | W2–4, P6 R03, L3, M4 R5–6, C4 R06 | Two returns, stage and study, who proposes crossing Asia. |
| E115–135 | W4/W19–21, P7 R04/R39, L3 R3, M4 R6/R36, C4 R07–08 | Faster plans than agreement. Final language switch. |
| E136–155 | W4–5/W20, P7–8 R04–05/R39, L4 R3, M5 R2/R6/R36, C5 R08–09 | The cat, café shifts, refusal of a visit, application to the adviser. |
| E156–167 | W5/W22, P9 R05–06, L4, M6 R2–4, C5 R10–11 | Chords around April, profile, back and front, end and interruption test. |
| E168–175 | W5–6/W22, P10 R06, L4, M6 R4/R7, C5–6 R11 | Apology, location of the phone and reasons for going to school. |
| E176–193 | W6, P10 R07, L5, M6–8 R7, C6–7 R12 | Fatigue, two authors of a regimen, one observer at the edge. |
| E194–209 | W6/W23, P11 R07–08, L5 R4, M8 R7–8, C6 R12–13/R17 | Shiki uses the title, Mei orders more and then asks who holds office. Shiki reports an earlier choice. |
| E210–225 | W6/W23/W47, P11 R08, L5 R5, M8 R8, C6–7 R13–14 | The camera, the condition, the answer and two more offers. |
| E226–236 | W6–7/W47, P11–12 R09/R37, L5–6 R6–7, M8–9 R8, C7 R15 | Another written goal. The ambush and first outside judgment. |
| E237–249 | W7, P12–13 R09, L6 R7, M9–10 R9 | Credit for the gathering, claim to know by ear. A door and wind. |
| E250–267 | W7/W24, P13 R10, L7, M10 R9–10/R12 | Cold, stamina, trust without grounds and what effort owes it. |
| E268–276 | W7/W24, P13–14 R10, L7 R8, M10 R10/R12, C7 R16 | Stopping and wanting to flee. Leaving room for someone else. |
| E277–296 | W8, P14 R11, L7 R9, M11–12 R10–11, C8 R18 | Supper, exception, anticipated work, nickname and proposed office. |
| E297–316 | W8, P15–16 R12, L7, M12 R11, C9 R19–20 | Three suggestions, timing, venue and a wish about listeners. W43 picks up the following break. |
| E317–332 | W8–9/W43–45, P16 R13, L7–8, M12–13 R11, C9 | Title call, school signage, other pupils, the four in tears. |
| E333–345 | W9/W45–46, P16–17 R13, L8 R10, M13, C10 R21 | Incoming council president. Optional attendance, two accounts. |
| E346–369 | W9/W46/W49, P17–18 R14, L8, M13 R13, C10 R22 | Reliance on Kinako tested under cries. Steps, flowers and reply. |
| E370–384 | W9–10/W25, P18–19, L9, M14 R13, C11 | Course groups, calls and a sob during applause. |
| E385–400 | W10/W25, P19–20 R15, L9 R11, M14–15 R14, C11 R23 | Personal alteration at the microphone. Short replies. |
| E401–420 | W10–11/W26, P20 R16, L10 R12, M16 R14–15, C12 R24–25 | Kinako’s range, the lowered paper, witness to the aftermath. |
| E421–439 | W11/W26, P21–22, L11 R12, M16 R15–16, C11–12 R25–26 | Ren addresses the school. Framed portrait, students and path. |
| E440–460 | W11–12/W27, P22 R17, L11 R13, M16 R16, C12 R27 | Mistakes and continuing work. Whose steps give whom strength? |
| E461–472 | W12/W27, P23 R18–19, L12 from 1009, M17 R16–18, C13 from 1012 | Who sets up the shot and who gives the call? Larger grouping, laughter and sobs. |
| E473–486 | W12–13/W28, P23–24 R19–20, L12 R14–15, M17–18 R18, C13–14 R28–29 | Complaint about tears, the task and its unstated object. |
| E487–494 | W13/W28, P24 R20, L12 R15–16, M18 R18, C14 R29–30 | Where the ribbon goes. An afterthought and a second charge. |
| E495–510 | W13/W48, P25 R21–22, L13 R16, M18 R18–19, C15 R31 | Physical absence, the assurance and the first turn. |
| E511–522 | W13/W29–30/W48, P25 R22–23, L13–14 R17/R21, M19 R19–20, C15–16 R31–32 | One call with different endings, two exchanges across a cut. |
| E523–531 | W13/W29–31, P25–26 R23/R38, L14 R18/R22/R27, M19 R20–21, C16 R33–35 | Mouth test. Two further pairs, then the sisters and the book. |
| E532–538 | W13–14/W30/W32, P26 R23–24/R38, L15 R18–19/R22–23, M19 R21–23, C17 R36–37 | Another view of leaving. Goodbye, wait and invitation. |
| E539–545 | W14/W32–34, P26–27 R24–26, L15 R19–20/R23–24, M19–20 R22–26, C17–18 R37–40 | City, field, announcement, hand contact, light and first crossings. |
| E546–553 | W14–15/W34–35, P28 R26–27, L15, M20 R26, C19 R40/R51 | Opening leads, lower center, answers in looks and fingers. |
| E554–559 | W15/W35–36, P28 R27–28, L15, M21 R26–27, C19 R41/R51 | Foreground changes and the board under the vocal build. |
| E560–566 | W15/W36–37, P29 R28–30, L15, M21 R27–28, C20 R41–42 | Refrain. Who is credited in pairs, who shares the frame? |
| E567–572 | W15/W37–38, P29 R30–31, L15, M21 R28–29/R32, C20 R42–43/R50 | Possibility, reforming the line, hands of the six, the exposed answer. |
| E573–581 | W15–16/W38–40, P30 R31–32/R35–36, L15, M21–22 R29–30/R32–33, C20–21 R43–45/R48 | A title in the middle. The question and two phrases change owners. |
| E582–588 | W16–17/W40, P30–32 R32–34, L15 R25, M22 R30–31/R33–35, C21–22 R46/R49 | Gate and another picture. The broadened answer and one figure. |
| E589–590 | W16–17, P31 R33, L15 R25–26, M22 R31/R34, C22 R47 | Billing, sustained decay, final black and the clock boundary. |

Source envelopes P `b9e16b29090f7e2948c37e343a2c56673976979858b191879ca6c7e7b7ad814c`, L `e6239dda79b82e83d2d8c6875d0370c026b0445d01b529ac652be11edff41b2f`, M `b109a611dca6704cff1a56e115b66aed806bf98477d4134b68f63dec1e57fa07`, C `51ebb75ced954f114bca144bed228250d7f7a834d135b814257f44f1f2ff1515`. All digests SHA-256. Supporting files, page and cursor counts, sound intervals and native references checked. The 107 records were sealed together at 09:28:27 UTC on 15 December 2026 under `689fe69598e9653f41e55d01b1cf7779434f1961e8073e65bbe80c24a884d42c` before exchange. A hash fixes an account and its dependencies. It cannot establish what was perceived.

### Internal review before comparison

P reconsidered the chronological account after four independent freezes. L and M challenged the first reading from their own evidence. C then reviewed those returns, the revised P draft, preliminary character changes and proposals for the music. P received the criticisms before the final exposition. This exchange supplied counterarguments and locators, no fresh listening.

- **Initiative.** Accept C’s objection to a general loss of the right to seek help. Ordinary availability is at issue. Kanon asks, Keke gets the others together, Chisato values the result. Sumire’s quite different answer to unsolicited help matters. Put Keke’s whole intervention between Sumire’s admission of defeat and her challenge. Withdraw two initial readings that placed Keke’s university in Shanghai. L and C each corrected this after checking the clauses. Keep the heard Mandarin invitation distinct from the language label.
- **Power.** The title precedes the order for an extra set. Recognition follows the order. The proposal to reconsider falls short of a veto, a decision by everyone has a conspicuous limit and there is no demonstration of continued filming against a prohibition. Correct W6 on Tomari’s arms with W23. Retain both Mei’s condition and Shiki’s acceptance. Distinguish that office from the one Natsumi invokes with Kinako. Three kinds of inscription matter. The private page, a club goal and the much later board of affection do different work. No established authorship of the last.
- **Ceremony.** A special evening in return for prospective work gives insufficient grounds to claim a family privilege. Treat the chair’s adjustment as speech. Keep the uncertainty over the small word in it and the earlier one about Sumire’s styling. Include the upward return of Kinako’s paper. Ren’s public account of continuing gives those who came later a large part in making the school. Keep Kanon’s contrary experience of actual stops. Include people beyond the club in the photograph and leave the act of triggering the shutter unassigned.
- **A question before an answer.** Tomari initiates the gift request. Only afterward does Kanon name the group in a request of her own and then extend it to Margarete. C now limits the visible result to transfer and loops at hand or wrist. Distinguish Kinako’s early plea, the rooms she will no longer find the others in and the fuller assurance about memory in that order. Accept L’s cautions on a single mixed call, variable mouth evidence, the two sisters’ endings and the short farewell.
- **The musical test.** Accept M’s scope for professional and practice preparation, the declined rehearsal, proposal at supper, public vocal performance and gate. Keep the camera call at M1. The room song is complete enough to hear its release. No proof it drew a call. For the last event keep C’s rival reading of a graduation concert followed by a commemorative credit arrangement. Nothing in the proposed succession depends on the credits. The M3 judgment concerns something that would disappear without them. The listener can hear the younger members share a question and the older pairs exchange material. We cannot put that experience into the minds of the audience on the field.

The final principal submission, SHA-256 `71996871991b1fed5a8c6a44fef34c3acc15c01b953c4e20c6b283cc8113b069`, includes a separate private response to the criticism. The coordinator retained that submission intact. The reading has 32 recorded editorial operations, including separation of the private response, heading changes, clarification of subjects, sequence, role, what is seen and heard, and interval and caption locators. Corresponding cumulative proposals were reviewed separately. The comparison was still withheld.

### Source and bundle sound

FFmpeg 8.1.1. Complete Opus stereo and gapless bundle MP3 both yield 68,260,320 stereo frames at 48 kHz. Decode from zero to interleaved f32le, cast to double for power. At matching positions in disjoint 2 s blocks with source RMS above 0.0005 and nonzero derivative, the aligned left and right vector cosine has minimum, fifth percentile and median 0.98413, 0.99478, 0.99908 across 710 blocks. No lag search here. Strong correspondence, different encodings.

All 112 source and bundle windows, measurement SHA-256 `47e99c7f56c9f3cb2347dca8768ba217a9ed0ff5509830565c36c758876cbbe9`. Half-open seconds, nearest sample, dBFS relative to full scale. Square then average channels. Apply 10 log10 to overall mean power, largest single-frame power, and median of full 100 ms mean powers from the left boundary, with linear interpolation on power. Last column is overall bundle level. A floor is zero power at the specified statistic.

| Seconds | Original | Peak | Block median | MP3 |
|---|---:|---:|---:|---:|
| 0–1422.09 | -23.61 | -0.56 | -27.40 | -24.05 |
| 0–5.2 | -36.91 | -14.21 | -44.67 | -37.37 |
| 5.2–24 | -24.44 | -6.39 | -28.49 | -24.88 |
| 24–45 | -25.95 | -7.86 | -27.87 | -26.40 |
| 45–58.2 | -28.29 | -8.02 | -38.16 | -28.73 |
| 58.2–64 | -21.28 | -2.89 | -23.02 | -21.73 |
| 64–67.5 | -31.90 | -12.36 | -43.26 | -32.34 |
| 67.5–76.1 | -27.84 | -7.36 | -29.55 | -28.28 |
| 76.1–88.2 | -26.82 | -9.66 | -28.41 | -27.27 |
| 88.2–113.1 | -28.66 | -8.13 | -34.37 | -29.10 |
| 113.1–134.7 | -27.84 | -8.70 | -30.21 | -28.28 |
| 134.7–149.9 | -26.38 | -7.93 | -27.55 | -26.82 |
| 149.9–164.6 | -27.72 | -9.12 | -36.41 | -28.16 |
| 164.6–190.98 | -24.78 | -6.27 | -26.72 | -25.23 |
| 190.98–200.7 | -25.02 | -9.31 | -25.77 | -25.46 |
| 200.7–217.4 | -26.30 | -8.50 | -28.31 | -26.74 |
| 217.4–252.2 | -24.98 | -5.95 | -28.11 | -25.43 |
| 252.2–259.7 | -23.47 | -5.89 | -26.90 | -23.92 |
| 259.7–279.5 | -32.21 | -8.89 | -36.73 | -32.66 |
| 279.5–297.7 | -26.30 | -8.69 | -27.48 | -26.74 |
| 297.7–315.5 | -29.04 | -8.64 | -39.06 | -29.48 |
| 315.5–324.2 | -37.53 | -15.56 | -44.35 | -37.97 |
| 324.2–327.2 | -31.63 | -15.35 | -36.30 | -32.09 |
| 327.2–339.5 | -23.42 | -8.28 | -23.83 | -23.86 |
| 339.5–351.8 | -22.58 | -8.49 | -22.90 | -23.03 |
| 351.8–358.4 | -27.40 | -9.95 | -27.47 | -27.84 |
| 358.4–376.5 | -24.98 | -7.30 | -29.43 | -25.42 |
| 376.5–400.1 | -24.72 | -3.28 | -27.40 | -25.16 |
| 400.1–424.1 | -24.35 | -5.53 | -26.87 | -24.79 |
| 424.1–438 | -23.08 | -6.36 | -24.58 | -23.53 |
| 438–444.6 | -26.48 | -7.52 | -32.38 | -26.93 |
| 444.6–454.4 | -30.80 | -12.48 | -36.25 | -31.24 |
| 454.4–465.6 | -34.82 | -12.88 | -42.15 | -35.26 |
| 465.6–497.4 | -25.57 | -6.04 | -27.37 | -26.01 |
| 497.4–516.4 | -29.93 | -9.86 | -42.76 | -30.37 |
| 516.4–528.3 | -27.65 | -8.68 | -32.26 | -28.09 |
| 528.3–542.5 | -26.95 | -7.17 | -28.65 | -27.40 |
| 542.5–555.1 | -29.06 | -9.42 | -41.12 | -29.51 |
| 555.1–568 | -28.34 | -8.95 | -36.09 | -28.79 |
| 568–585.7 | -22.51 | -3.66 | -27.00 | -22.95 |
| 585.7–613.8 | -25.17 | -5.66 | -26.95 | -25.61 |
| 613.8–634 | -24.36 | -6.92 | -26.15 | -24.80 |
| 634–650.8 | -25.69 | -7.35 | -29.46 | -26.14 |
| 650.8–655.2 | -22.98 | -3.91 | -41.69 | -23.41 |
| 655.2–664.6 | -29.71 | -11.91 | -30.79 | -30.15 |
| 664.6–692.3 | -24.10 | -6.40 | -26.80 | -24.54 |
| 692.3–711 | -27.78 | -8.69 | -31.46 | -28.22 |
| 711–736.2 | -25.80 | -9.43 | -27.57 | -26.25 |
| 736.2–750 | -25.93 | -6.21 | -33.08 | -26.38 |
| 750–755 | -42.53 | -30.94 | -43.13 | -42.98 |
| 755–760.5 | -25.66 | -5.57 | -27.45 | -26.11 |
| 760.5–775.3 | -28.02 | -5.84 | -28.91 | -28.46 |
| 775.3–792.8 | -26.42 | -4.18 | -27.34 | -26.86 |
| 792.8–806.4 | -26.94 | -5.26 | -30.49 | -27.39 |
| 806.4–812.6 | -30.93 | -3.27 | -43.48 | -31.37 |
| 812.6–819.7 | -26.40 | -8.13 | -30.45 | -26.85 |
| 819.7–827.4 | -26.88 | -8.76 | -28.14 | -27.32 |
| 827.4–833 | -35.60 | -9.91 | -53.78 | -36.04 |
| 833–842.4 | -24.21 | -3.96 | -39.88 | -24.66 |
| 842.4–866.8 | -24.92 | -2.91 | -33.41 | -25.37 |
| 866.8–883.7 | -24.99 | -6.48 | -27.71 | -25.44 |
| 883.7–900.4 | -22.99 | -5.29 | -25.91 | -23.44 |
| 900.4–926 | -24.72 | -7.14 | -27.47 | -25.16 |
| 926–941 | -25.18 | -9.14 | -28.24 | -25.63 |
| 941–955.1 | -25.93 | -7.91 | -28.89 | -26.38 |
| 955.1–971.9 | -24.34 | -7.81 | -25.16 | -24.78 |
| 971.9–984.7 | -20.76 | -3.87 | -22.38 | -21.20 |
| 984.7–1003.3 | -22.31 | -0.56 | -25.17 | -22.75 |
| 1003.3–1014.1 | -23.04 | -4.58 | -23.00 | -23.48 |
| 1014.1–1030.7 | -26.97 | -7.92 | -36.36 | -27.41 |
| 1030.7–1046.9 | -29.05 | -9.01 | -47.76 | -29.49 |
| 1046.9–1070.9 | -30.06 | -8.13 | -53.75 | -30.50 |
| 1070.9–1083.5 | -23.13 | -6.22 | -31.52 | -23.57 |
| 1083.5–1098.9 | -27.74 | -7.75 | -33.37 | -28.19 |
| 1098.9–1110.6 | -24.32 | -5.44 | -25.07 | -24.76 |
| 1110.6–1113.5 | -21.61 | -2.37 | -37.61 | -22.05 |
| 1113.5–1118.8 | -22.37 | -3.21 | -28.44 | -22.81 |
| 1118.8–1125 | -24.43 | -7.19 | -26.45 | -24.87 |
| 1125–1130.2 | -22.00 | -5.72 | -23.55 | -22.45 |
| 1130.2–1135.1 | -23.46 | -5.10 | -25.76 | -23.90 |
| 1135.1–1141.9 | -23.94 | -4.93 | -32.12 | -24.38 |
| 1141.9–1156.4 | -29.56 | -13.87 | -30.14 | -30.00 |
| 1156.4–1171.7 | -27.25 | -7.75 | -31.74 | -27.69 |
| 1171.7–1188.1 | -25.49 | -9.50 | -26.88 | -25.93 |
| 1188.1–1204.3 | -25.52 | -6.00 | -29.27 | -25.95 |
| 1204.3–1209.8 | -24.05 | -2.48 | -48.79 | -24.50 |
| 1209.8–1225.3 | -20.79 | -7.64 | -20.46 | -21.22 |
| 1225.3–1237.2 | -22.97 | -7.23 | -23.79 | -23.40 |
| 1237.2–1249.1 | -19.18 | -6.20 | -19.76 | -19.61 |
| 1249.1–1260.6 | -19.53 | -6.47 | -20.14 | -19.96 |
| 1260.6–1274.3 | -17.94 | -5.98 | -18.34 | -18.37 |
| 1274.3–1285.8 | -16.91 | -6.29 | -16.92 | -17.33 |
| 1285.8–1291.9 | -17.56 | -6.96 | -17.55 | -17.99 |
| 1291.9–1297.7 | -17.61 | -7.02 | -17.78 | -18.03 |
| 1297.7–1315 | -18.31 | -7.36 | -18.48 | -18.72 |
| 1315–1318.4 | -18.77 | -8.03 | -18.66 | -19.19 |
| 1318.4–1321.7 | -20.78 | -9.20 | -20.70 | -21.22 |
| 1321.7–1333.3 | -20.11 | -9.27 | -20.22 | -20.55 |
| 1333.3–1337.8 | -20.89 | -8.23 | -25.08 | -21.33 |
| 1337.8–1341.2 | -24.48 | -11.33 | -24.19 | -24.92 |
| 1341.2–1346.9 | -19.79 | -6.93 | -20.39 | -20.23 |
| 1346.9–1350.3 | -17.19 | -6.67 | -17.56 | -17.63 |
| 1350.3–1354.1 | -17.42 | -6.81 | -17.60 | -17.86 |
| 1354.1–1356.4 | -18.43 | -7.32 | -18.91 | -18.87 |
| 1356.4–1361.1 | -17.67 | -6.73 | -17.83 | -18.11 |
| 1361.1–1381.6 | -17.06 | -6.84 | -17.12 | -17.50 |
| 1381.6–1384.5 | -17.44 | -7.62 | -17.53 | -17.88 |
| 1384.5–1389.3 | -17.30 | -7.32 | -17.42 | -17.74 |
| 1389.3–1395.1 | -18.66 | -7.10 | -19.07 | -19.11 |
| 1395.1–1416 | -19.12 | -6.83 | -18.83 | -19.56 |
| 1416–1420.12 | -23.68 | -11.72 | -23.66 | -24.12 |
| 1420.12–1422.09 | floor | floor | floor | floor |

For checks at a finer scale, 14 additional original windows, SHA-256 `ba7e9205e21ee1a6b4c86600c40c9fc0653c2815a6821855c946ef917d0189a7`. RMS uses the full interval. Peak gives the start of the strongest complete 20 ms block from the left edge, floor −180 dBFS in this table alone. The last column counts frames with both channels zero.

| Seconds | Original | Peak block start | Zero pairs |
|---|---:|---:|---:|
| 749–762 | -28.15 | 760.16 | 0 |
| 805–835 | -27.70 | 807.02 | 0 |
| 437–447 | -27.10 | 440.76 | 0 |
| 75–81 | -26.24 | 75.28 | 0 |
| 312–327.2 | -36.12 | 324.78 | 0 |
| 349–364 | -24.58 | 363.16 | 0 |
| 253–261 | -24.45 | 258.42 | 0 |
| 648–657 | -24.53 | 654.4 | 32400 |
| 1050–1059 | -35.26 | 1050.68 | 0 |
| 1098.9–1115 | -23.91 | 1111.82 | 0 |
| 1199–1219 | -23.14 | 1205.26 | 0 |
| 1314–1325 | -19.80 | 1317.44 | 0 |
| 1380–1397 | -17.65 | 1395.42 | 0 |
| 1413–1422.09 | -25.84 | 1416.6 | 115992 |

Simultaneous decoded zero spans of at least 10 ms in the original, in seconds, with stereo frame counts. 0–0.496 (23,808), 654.8935–655.5685 (32,400), 1419.6735–1422.09 (115,992). Blocks bound changes in the supplied mix. They cannot identify a musical source, a speaker, a listener’s response or the state of a room.

### What the freeze leaves to verify

All nine M2/M3 proposals remain subject to the evidence checks below. A question can have a strong provisional answer and still need comparison, verification of anchoring, sampling and scope, and an explicit decision. Precision and optional extensions are separate.

Retain the supplied Japanese. Use `SUBTITLE_DIVERGENCE_SUSPECTED` at possible mismatches or omissions. Check E135 language and hearing, the voiced graphic between E316 and E317, the small endings or repairs at E365 and E387, color and overlap around E513–515 and E523–531, and E590 against the silent tail. An oral supplement and a word-for-word conflict with print require different decisions. The conditional at E160 is clear in this print. It cannot amend another episode’s text.

No further source inspection before reading the existing independent episode and checking its supporting evidence against these questions. A freeze settles neither the disputed points nor acceptance. The originals and private verification material remain available.

### Audiovisual questions at the GPT freeze

A question first goes to the existing independent account. Many already have provisional answers in the source records. Verify the specific observations, test the rivals and retain the limit where the stronger reading has no support. No exact interval or physiological claim follows from an impression.

| ID | Inspection and consequence |
|---|---|
| A01 | 0–35, E1–22. Verify the two items, pillow reversal, source of yesterday’s advice and arrangements versus inability to name a contact. No medical or travel diagnosis. |
| A02 | 35–67, E22–37. Return to the two voices on the small qualification and assent, the change after it, arms, owl and title. Establish what survives the cut. |
| A03 | 64–135, E37–68. How particular is the drink? Locate the pencil, extent of visible writing, its maker and relation to the later board. Test a reading of resentment. |
| A04 | 134–169 and 364–376, E69–90,172–175. Who calls whom, what is interrupted, what could be heard and what each proposes. Establish sign, setting and asymmetry of the two agency statements. |
| A05 | 164–217, E88–115. Music 01 M2. Shanghai, Beijing record, studies, parental discussion, ambition and shared start. Who supplies the wider claim and when does Sumire issue her challenge? |
| A06 | 216–254, E115–134. Music 01. Number of visible transfers, kinds of plans, score and protest. Test signed bookings, management, acceptance and action on the instruction. |
| A07 | 251–264, E131–136. Check the exposed Mandarin hearing, change in accompaniment, lip and gloss evidence. Keep E135/B80 as printed. |
| A08 | 260–315, E136–155. Where is the music relative to the headphones, the street and Aria? Cat, tableware, shifts and the change in the foreground when advice comes back to its giver. |
| A09 | 312–364, E156–171. Music 02 M2. Instrument, attacks, internal changes, conditional wording and earlier fragment. What can be seen of accompaniment, curtain, final release and phone? Distinguish time alone from a test of a career. |
| A10 | 364–420, E169–206. Music 03 M2. Verify invitation, direction of sight, ownership of the routine, state of the participants, title and response order and force of reconsideration. |
| A11 | 412–454, E202–225. Music 03. Test vote, recording, objection, the conditional terms, breathing room and face on the answer. Who endorses, who offers and who is looking? |
| A12 | 448–498, E222–248. Door and board, fright and different judgments on distress. Test Keke’s account of detecting a need by ear against the phone and the observed listener. |
| A13 | 497–568, E248–276. Music 04 M2. Cold, open side of the roof, vocal ownership around E260–268, musical entrance and changes over pauses, useful assurance and scope of the refusal. |
| A14 | 568–614, E277–296. Music 05 M2. Check the size and use of the room, report of permission, plans, basis for access, nickname and putative job. |
| A15 | 613–652, E297–316. Music 05. Locate the creative initiative, rejected wording, counterproposal and challenges. What work, credits, intended audience and occasion are fixed at this table? |
| A16 | 650–692, E316–336. Voiced title and sound break, ceremony sign and group. Who is visibly or audibly affected, what does Kinako intend and what does she actually do? |
| A17 | 692–737, E337–361. Who is required to attend? Who is on duty? Who clings, worries and makes a testable prediction? Check clothing and step sounds against other cues. |
| A18 | 732–756, E360–371. Check styling, the reaction and possible heard でしょ versus printed デス, the next answer and the drop before a public voice. |
| A19 | 750–816, E370–386. Music 06 M2. Separate processional, course and class, applause, commands, certificate number, timing and possible source of the music. |
| A20 | 810–846, E383–401. Music 06. Compare いや and いえ, repair and naming, breath owner, congratulations, calls and replies. Test document versus spoken change. |
| A21 | 843–901, E400–421. Music 07 M2. Paper movement and noises, framing, catches, register, two-year witness, extent of pledge and effect on Keke’s prediction. |
| A22 | 900–990, E421–461. Music 07. Who is included in the reply? Hear the two emphases on persistence, score changes, listeners and sight down the aisle. Test portrait identity. |
| A23 | 988–1032, E461–479. Confirm camera, cue sequence, size of group and contact, shutter and laughter. Separate the other pictures and revisit denial of tears. |
| A24 | 1029–1072, E478–495. Music 08 M2. Test morning task, repeated speech, object of admiration, where the ribbon goes, grounds of a charge and order of agreement. |
| A25 | 1071–1114, E495–515. Music 08. Establish the two rooms, concession, basis of permanence, steps, call endings and number of visible hands joined. |
| A26 | 1113–1143, E516–531. Music 08. Each edited exchange, speakers versus reaction shots, closed smile and colored space at E523, overlapping replies and worn object. No untested succession map. |
| A27 | 1141–1174, E532–539. Music 08 to 09. Test departure movement, farewell speaker, wait across the younger faces, renewed invitation and relation to the location that follows. |
| A28 | 1171–1226, E539–546. Music 09 M3. Establish what kind of live this is, listeners, setting, color order, approach of hands, boundary on lastness, collective declaration and initial movement. |
| A29 | 1224–1276, E546–560. Music 09. Track actual lead evidence, additional voices, responsive gestures, six listeners and the five at the dark board. Who can see the message? Who made it? |
| A30 | 1273–1326, E560–573. Music 09. Pair allocation and bodies, possibility and hand figures, different chains, voice and backing at E572, movement and end of the field view. |
| A31 | 1324–1396, E573–589. Music 09. Does the music stop? First re-entry versus title and roll. Compare every renewed allocation with the original. Test continuity of the show, changed accompaniment and the extent of in-story access. |
| A32 | 1381–1422.09, E585–590. Music 09. Check the third picture, solo movement, distinct production credits, coda and last music sign against stereo, terminal text and frame limits. Identify any separate presentational or story event. |

### Admission to comparison

15 December 2026, UTC. Four source records bound at 09:28:27, `689fe69598e9653f41e55d01b1cf7779434f1961e8073e65bbe80c24a884d42c`. After internal review, seal at 10:07:48, `7f7061947dcb16d6cd99c9aa371fb8cf94b0912a9df902db143f58fee61749d4`. That seal covers the full reading, coverage, criticism and dispositions, D001–106, nine musical events, A01–32 and proposals in five homes. Proposed record `4c5592072dfd38a3d97baab3c46224d067282f0260df9096b6c884a195411ed6`. See the recovery note below for the reading itself.

**Documentary release.** Only then the [existing independent account](../02%20Episode%20Deep%20Readings/Independent%20AV%20V2.4/LLS_S3E12_INDEPENDENT_AV_DEEP_READING_V2_4.md) G1–493 and the [earlier index](LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX.md) I73,246–248. Release `a9fc9e7c467ff3bf1c2c0b3256747b19d32f5006d35dbc181f118e1892cf0c57`. G is 154,636 bytes, SHA-256 `167c90b1d1f7e0bbbf8889ee7e02f3d5c37580de8d565f2fcef4a0987b506ef7`, Git blob `62d4f31b92be67af6329b4e7a85d8c9aa86f14f8`. Its Japanese adjudication G76–477 is exactly 139,107 bytes at [6673,145780), `346e4d48afb343731efcf3fae43265711e837ed0beff4857262ea9a7eabaea39`. Shared episode, bundle, Japanese text and audio digests match. The English account at G481–493 abbreviates G and in places strengthens it. The local status in the Japanese text leaves the document as a whole `draft_noncurrent`.

G66–72 give seven first contexts (2254d9bc, 8c4bbfb5, 648b5e1b, 3e5f2b46, 63337c4a, 7b0a4b74, b1e9bdf6), inherited Gemini 4 Neon with individual effort unconfirmed and references to the initial pilots. First records reported 2 December 08:15:12 to 08:41:39, synthesis 08:54:47, challenge 09:07:38 and adjudication 09:17:27. No separate match for any of nine working record prefixes in the 39 scoped documentary candidates or completed-run Git object search. No access to the original contexts. Retain the integrated observations, rechecks and reasons for revision. A published statement of resolution or lack of dissent is evidence of the run’s decisions. Our support for a substantive claim comes from the specified source encounter.

The reported survey uses six overlapping 720p sections, pictures at about one second intervals with Japanese sound, returns including parts 2 and 5, selected 1080p frames, 727 entries in the picture index, 590 Japanese cue rows and separate MP3 measures. All 68 distinct six-digit number candidates from 000001 through 001500 in G using word boundaries resolve in our retained list. This tests availability alone. Treat the prior grouped cue numbers as aids to navigation. I246–248 preserve O001, O007 and O012. The range in I247 does not exhaust the ceremony. Keep the orphaned music sign separate from a later broadcast cue even if both bear an apparent group number 393.

**Second reading of the records.** P `39547a5d1ae96c2ca34aabb9b56ea36670f0939b3cb95e3cd167aaaace0dab95`, L `67a107ba80fd202019e2309d5ac602a66420f5a3a38e798f759c8a4e33fb627f`, M `e90c7a8a50702be2fac8a53b2f6b106f8059cdc7e2833d9a45db6d3f0b583b84`. These three comparisons were documentary. The coordinator read their returns, all of G and the relevant I records, mapped them to the frozen questions and identified which could stand on existing observations. Bound at 10:21:00, `6e81239441ff9d4f0870f8b4a9856d18060bcbd7313e472c3968ab4e5247e0b6`. No new external review. See the [reconciliation](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S3E12_GPT_AUDIT_RECONCILIATION_V2_4.md) for the comparison and [decisions](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_07.md#s3e12-accepted-source-specific-records) for the effect on each claim.

### Targeted returns after review

**Japanese sound and sampled picture.** The coordinator had now seen both accounts. Requested limits in seconds, then pictures per second, resolution parameter and returned picture count. Sound headers give contiguous intervals at 24 kHz on W50–77. Exclude W58–59, whose presentation was lost, in favor of W60–61. W70 sound received, last two picture samples at 1129.933 and 1130.600 unavailable on display. Use F834–835 and the other visits for that end. W78 is pictures alone. This leaves 26 usable listening visits with picture support. A request alone has no evidential weight.

| Visit | Seconds | Sampling | Question and reason |
|---|---|---|---|
| W50 | 58.4–82.6 | 0.74 / 174 / 18 | A02–03. G118/122 against W41 and W18 owl eyes and score past card, track the last audible bed under the drink. |
| W51 | 135.5–157.7 | 0.64 / 174 / 15 | A04. G127 and M, compare interrupted phone perspective to discovery and music at turn. |
| W52 | 344.9–360.45 | 0.8 / 180 / 13 | A09 SD02. Printed punctuation at E164 vs heard phrase, ending breath and room against claimed 2.35 s. |
| W53 | 381–389.8 | 1.2 / 198 / 11 | A10 SD04. Stretched cry, preceding and next speaker, body pose vs named exercise. |
| W54 | 403.2–415.1 | 1.3 / 220 / 16 | A10–11 SD03. Surprise vowel vs other reply, title, order and realization. |
| W55 | 352.4–357.3 | 0.8 / 874 / 4 | A09. G199/433 fingering at the close. F234 precedes the change visible at W52. |
| W56 | 517.9–533.4 | 0.78 / 194 / 13 | A13. G’s piano only on Ren vs earlier possible pitched sound. Locate entry amid speech. |
| W57 | 554.4–581.1 | 0.55 / 178 / 15 | A13–14. G140 eight seconds without score against the bridge at W8, boundaries around use, simmer and cheer. |
| W58 | 735.4–751.6 | 1.24 / 208 / 21 | A18. P’s E365 variant vs G269 and defense, score vs step timing. |
| W59 | 756.4–772.7 | 0.8 / 202 / 14 | A19 SD06. First piano vs clapping and voices in order, visibility of source. |
| W60 | 735.4–751.6 | 1.24 / 208 / 21 | Replacement delivery. A18. P’s E365 variant vs G269 and defense, score vs step timing. |
| W61 | 756.4–772.7 | 0.8 / 202 / 14 | Replacement delivery. A19 SD06. First piano vs clapping and voices in order, visibility of source. |
| W62 | 787.6–813.2 | 0.58 / 192 / 15 | A19 SD06/07. Which sounds end when, jacket sight line, commands and name, departure of ceremony cue. |
| W63 | 815.35–833.5 | 0.93 / 206 / 17 | A20. Divergent E387, pause and repair, breath and handover timing vs G146. |
| W64 | 832.85–846.6 | 1.1 / 200 / 16 | A20–21 G146–148. Call spacing, pressure, change of sound at fourth reply and adults into speech. |
| W65 | 934.6–956.6 | 0.65 / 178 / 15 | A22. G148/183 thinning during detours, sound changes vs unbroken span. |
| W66 | 998.34–1026.25 | 0.54 / 180 / 16 | A23–24. G183/152 vs lingering support, laughter through the next complaint and first exposed sound. |
| W67 | 1049–1067.5 | 1 / 220 / 19 | A24. Handling vs exact source of rustle and spacing before assent. G’s claim of silence and a 22.5 dB rise. |
| W68 | 1070.4–1091.25 | 0.9 / 204 / 19 | A25 SD09. Distinguish G’s scoreless period ending on piano at 1083.15 vs M's earlier possible bed and W48 bird. |
| W69 | 1107.86–1116.47 | 1.7 / 226 / 15 | A25. W29 vs G153, breaks in music around shared call and feet, what differs in polite endings. |
| W70 | 1118.6–1130.84 | 1.5 / 224 / 19 | A26 SD08. Compare Shiki's response vowel to Keke's, then E523 speaker with shut smile and next answer. |
| W71 | 1137.27–1150.2 | 1.2 / 222 / 16 | A26–27 SD09. Sisters' overlapping endings, worn item and first steps vs withdrawal timing. |
| W72 | 1153.1–1168.35 | 1.34 / 208 / 21 | A27. Speaker at E533. One voice, intervening faces, continued hold and next invitation. |
| W73 | 1193.67–1215.5 | 0.91 / 218 / 20 | A28. Approach vs touch, last words, two dips vs white, logo, sound onset and pulse. |
| W74 | 1237.3–1254.4 | 1.2 / 220 / 21 | A29 SD10. E552–553 extra attack vs G name and number, mouth evidence and change into next lead. |
| W75 | 1313.83–1325.1 | 1.65 / 222 / 19 | A30 SD10. Check contact order and harmony vs exposure, rear view at the orchestral change. |
| W76 | 1329.5–1345 | 1 / 190 / 16 | A31 SD11. Bridge end, first returned voice, second voice and jointly taken question vs lettering. |
| W77 | 1386.12–1395.8 | 1.18 / 222 / 12 | A32. Matched fear phrase vs steps and last human motion held over the invitation. G fence clearance vs flight. |
| W78 | 1396–1415 | 0.64 / 380 / 13 | A32 G168 gives a cooperation line beyond the song. Locate and distinguish from evidence of filming, access or booking. |

**Still checks.** 102 returns including repeats. Exclude the first presentation of F434, F511, F521, F548 and F574 and count their recovered presentations. The 92 distinct numbers after comparison follow. Numbers 735 and 861 do not occur in the retained projection. Use the nearby views and the original time sequence where identified.

1, 37, 39, 62, 64, 74, 95, 96, 160, 162, 179, 180, 207, 208, 212, 234, 318, 319, 321, 384, 404, 434, 511, 521, 548, 574, 626, 627, 661, 662, 734, 737, 738, 739, 740, 741, 742, 778, 779, 784, 802, 805, 806, 807, 810, 828, 829, 831, 832, 834, 835, 846, 847, 848, 852, 859, 860, 862, 863, 864, 999, 1001, 1055, 1056, 1058, 1059, 1061, 1063, 1065, 1067, 1069, 1070, 1071, 1072, 1073, 1074, 1075, 1076, 1077, 1078, 1080, 1081, 1082, 1083, 1084, 1085, 1086, 1089, 1090, 1091, 1092, 1094.

**Order and contact.** Batched CUDA decode of the same original. Native presentation steps on ordered sheets, inclusive first and last picture times below. Count 1,759 positions, 1,611 distinct times including overlaps, 48 sheets in 20 sets. The last column gives sheet count and display width parameter in pixels. E-callout framed trees. Exclude it for articulation and use F-callline instead, leaving 19 useful sets. A name such as F-callline denotes a sequence. F860 denotes one retained picture. Use the timed visits for hearing and the pictures for order, register and detail. The ordered samples do not amount to native-rate motion playback.

| Sequence | Seconds | Positions | Sheets / width |
|---|---|---:|---|
| A-owl | 59.768–62.938 | 77 | 2 / 2048 |
| A-repair | 818.526–821.696 | 77 | 2 / 1040 |
| A-document | 827.326–833.166 | 141 | 3 / 1120 |
| A-guest | 842.133–844.594 | 60 | 2 / 1040 |
| B-ribbon | 1051.092–1058.349 | 175 | 4 / 1008 |
| B-gate | 1109.358–1113.946 | 111 | 3 / 1030 |
| B-smile | 1124.790–1128.502 | 90 | 2 / 1512 |
| B-sisters | 1138.387–1142.141 | 91 | 2 / 980 |
| B-farewell | 1155.446–1159.533 | 99 | 3 / 1000 |
| C-touch | 1193.651–1196.612 | 72 | 2 / 940 |
| C-star | 1203.869–1208.791 | 119 | 3 / 940 |
| C-more | 1241.407–1246.036 | 112 | 3 / 940 |
| C-join | 1315.147–1319.151 | 97 | 3 / 1010 |
| C-near | 1320.945–1324.573 | 88 | 2 / 1010 |
| D-leap | 1389.221–1392.725 | 85 | 2 / 970 |
| D-dark | 1418.917–1420.419 | 37 | 1 / 970 |
| E-callout | 1156.155–1157.615 | 36 | 2 / 2560 |
| E-encourage | 1124.957–1128.085 | 76 | 3 / 1176 |
| F-callline | 1156.155–1157.615 | 36 | 2 / 2320 |
| G-placard | 1356.981–1360.276 | 80 | 2 / 1700 |

The coordinator’s observations `1c91aa60beec8e23979a477f408c6c2dba70e77407643d073bc09945e3229556`, delivery record `cf9829e5b5f5d60f133bfb4cae2e10c3a5e29b3a98b68e108f490992976991ba`, preliminary decisions `9000efe2fa750f229eb1604ae30b9950a34865841fc073453d94d6c4eb5ffbe1` and supporting tests were sealed at 11:01:13, `0ab12c348d08726477a53fcd238ca6fe27879df9d2d200dddeac7b6ba094e828`. D001–106 reconsidered, D107–197 proposed. The assembled revision refines grouped B and W locators and the implications in the five homes before criticism.

### Checking the earlier acoustic measurements

**Which sound?** Both complete stereo decodes from zero at 48 kHz. Same content alignment and length as at admission. The listening route and the numerical tests are separate. Tables here use unclipped float audio and double precision for estimates. Intervals are half open, rounded to the nearest sample. Energy in dBFS is ten times the base-ten logarithm of mean square across samples and channels. No weighting by audibility. Side and mid are the half-difference and half-sum. The peak is the largest absolute individual sample on either channel. P10 uses the tenth percentile of linear powers over consecutive complete 100 ms blocks aligned at the left. The minimum uses a 200 ms window at every sample. The last pair gives full-window Pearson correlation between channels and side to mid RMS ratio. All columns after the first level pair are for the original. Display precision can hide small differences. Window names are local handles. Even “dry” and “cloth” denote whole selections, including surrounding speech and any other sound.

Measurement record `1e8c3f84d0ae8aae141dd13f66ed0be8b57876710935b6b86b692461929eb258`. D111–114, D119, D122–125, D132–134, D137, D143–147, D149, D153, D157–162, D167–168, D171, D177–182, D189 and D193 give the principal consequences.

| Window | Seconds | Japanese / MP3 | Side / peak | P10 / minimum | r / ratio |
|---|---|---|---|---|---|
| vhelp | 34.832–38.235 | −24.11 / −24.56 | −44.66 / −7.74 | −36.67 / −40.51 | 0.98 / 0.09 |
| vcase | 45.909–50.147 | −25.29 / −25.73 | −50.67 / −9.63 | −40.00 / −47.16 | 0.99 / 0.05 |
| table | 63.8–153.5 | −27.76 / −28.20 | −56.91 / −7.34 | −52.00 / −59.72 | 1.00 / 0.03 |
| start | 63.8–73.8 | −29.25 / −29.69 | −50.27 / −12.12 | −51.00 / −59.72 | 0.98 / 0.09 |
| scratch | 102.5–109.5 | −28.61 / −29.05 | −69.86 / −11.02 | −54.34 / −55.68 | 1.00 / 0.01 |
| vtwo | 118.582–123.754 | −28.37 / −28.82 | −68.01 / −12.02 | −50.02 / −52.14 | 1.00 / 0.01 |
| phone1 | 134–149 | −26.32 / −26.76 | −59.84 / −7.93 | −51.50 / −55.58 | 1.00 / 0.02 |
| call | 138.969–140.971 | −25.25 / −25.69 | −58.14 / −9.46 | −52.26 / −53.34 | 1.00 / 0.02 |
| return | 143.7–146.043 | −26.29 / −26.73 | −70.28 / −10.54 | −42.77 / −48.37 | 1.00 / 0.01 |
| glass | 149–156 | −31.74 / −32.19 | −50.06 / −9.45 | −51.39 / −53.40 | 0.97 / 0.12 |
| offer | 217.414–220.751 | −27.65 / −28.10 | −42.78 / −10.58 | −46.11 / −62.43 | 0.94 / 0.18 |
| vzh | 257.054–259.69 | −25.14 / −25.58 | −57.87 / −5.86 | −65.69 / −66.48 | 1.00 / 0.02 |
| mand | 255.9–259.69 | −26.71 / −27.15 | −56.51 / −5.86 | −65.78 / −66.48 | 1.00 / 0.03 |
| street | 259.69–313.59 | −28.47 / −28.91 | −42.66 / −8.51 | −41.80 / −52.54 | 0.92 / 0.20 |
| brush | 315.4–319.38 | −43.04 / −43.48 | −67.90 / −24.59 | −58.93 / −62.60 | 0.99 / 0.06 |
| vapr | 319.383–324.221 | −35.57 / −36.01 | −53.78 / −15.53 | −62.49 / −63.17 | 0.97 / 0.12 |
| air | 324.2–327.1 | −31.50 / −31.96 | −38.20 / −13.78 | −41.25 / −45.20 | 0.57 / 0.52 |
| song | 327.1–356.8 | −23.40 / −23.84 | −37.23 / −7.97 | −31.45 / −53.97 | 0.92 / 0.21 |
| close | 355–357 | −30.05 / −30.50 | −46.03 / −17.12 | −54.84 / −56.64 | 0.95 / 0.16 |
| rest | 356.8–358.8 | −37.20 / −37.66 | −44.08 / −12.81 | −66.03 / −66.20 | 1.00 / 0.51 |
| z3 | 356.8–359.15 | −30.79 / −31.24 | −37.62 / −9.32 | −65.96 / −66.20 | 1.00 / 0.51 |
| phone2 | 367–376.54 | −25.42 / −25.86 | −57.12 / −9.55 | −59.97 / −64.30 | 1.00 / 0.03 |
| recv | 370.73–373.737 | −29.48 / −29.93 | −52.52 / −9.55 | −47.56 / −49.39 | 0.99 / 0.07 |
| out | 373.737–376.54 | −28.11 / −28.55 | −65.34 / −9.55 | −60.23 / −60.73 | 1.00 / 0.01 |
| vnut | 383.647–385.582 | −20.12 / −20.57 | −44.86 / −7.58 | −33.98 / −34.15 | 0.99 / 0.06 |
| vcall | 403.433–405.368 | −27.72 / −28.14 | −42.49 / −10.31 | −35.46 / −36.85 | 0.93 / 0.19 |
| vshock | 412.14–413.643 | −23.48 / −23.93 | −44.59 / −5.83 | −36.48 / −40.93 | 0.98 / 0.09 |
| vme | 438.034–444.574 | −26.45 / −26.89 | −43.87 / −7.49 | −48.64 / −58.96 | 0.96 / 0.14 |
| vyes | 444.574–448.178 | −28.85 / −29.29 | −47.65 / −12.47 | −45.25 / −46.76 | 0.97 / 0.12 |
| bell | 437–465 | −30.17 / −30.61 | −45.64 / −7.49 | −47.70 / −58.96 | 0.94 / 0.17 |
| roof | 497–527.1 | −29.03 / −29.47 | −61.13 / −8.66 | −55.54 / −57.19 | 1.00 / 0.02 |
| lift | 527–567.1 | −27.89 / −28.33 | −50.96 / −7.17 | −54.77 / −62.17 | 0.99 / 0.07 |
| pot | 568–576 | −20.24 / −20.68 | −43.21 / −3.61 | −40.10 / −44.60 | 0.99 / 0.07 |
| salute | 572.74–576.41 | −18.20 / −18.64 | −42.20 / −3.61 | −28.46 / −36.24 | 0.99 / 0.06 |
| id | 651–655.1 | −22.67 / −23.11 | −28.97 / −2.85 | −109.66 / — | 0.53 / 0.55 |
| vkina | 675.071–678.441 | −20.24 / −20.68 | −41.72 / −6.23 | −24.98 / −26.83 | 0.99 / 0.08 |
| vtask | 707.237–710.974 | −28.22 / −28.67 | −38.90 / −10.63 | −36.61 / −38.93 | 0.83 / 0.31 |
| vplease | 719.983–722.8 | −22.60 / −23.05 | −41.12 / −9.23 | −31.76 / −33.56 | 0.97 / 0.12 |
| vlook | 743–745.51 | −25.95 / −26.39 | −41.56 / −10.65 | −37.57 / −37.79 | 0.95 / 0.17 |
| hall | 750.5–760.5 | −28.19 / −28.64 | −44.87 / −5.50 | −45.36 / −47.88 | 0.96 / 0.15 |
| entry | 760.5–792.5 | −27.05 / −27.49 | −33.58 / −3.33 | −31.97 / −39.55 | 0.56 / 0.53 |
| walk | 792.7–810.5 | −27.38 / −27.83 | −37.91 / −2.95 | −40.22 / −47.26 | 0.82 / 0.31 |
| vren | 806.75–807.9 | −23.97 / −24.41 | −37.43 / −2.95 | −35.88 / −36.39 | 0.91 / 0.22 |
| dry | 810.5–844 | −26.79 / −27.23 | −50.22 / −3.95 | −56.31 / −58.63 | 0.99 / 0.07 |
| vform | 812.609–816.946 | −26.63 / −27.07 | −50.23 / −8.61 | −54.24 / −57.54 | 0.99 / 0.07 |
| vrep | 819.649–821.684 | −36.82 / −37.27 | −57.18 / −18.58 | −57.36 / −57.60 | 0.98 / 0.10 |
| vmother | 821.684–827.357 | −25.67 / −26.11 | −49.26 / −8.76 | −39.78 / −56.91 | 0.99 / 0.07 |
| vbreath | 827.357–829.292 | −41.80 / −42.25 | −58.50 / −22.33 | −56.69 / −57.56 | 0.96 / 0.15 |
| vcongr | 829.292–832.996 | −34.18 / −34.62 | −54.86 / −9.86 | −56.68 / −57.38 | 0.98 / 0.09 |
| vchi | 834.25–835.465 | −25.20 / −25.65 | −50.25 / −6.34 | −50.67 / −53.55 | 0.99 / 0.06 |
| vsu | 836.83–838.034 | −24.54 / −24.98 | −50.32 / −3.95 | −53.19 / −53.45 | 0.99 / 0.05 |
| vkan | 839.24–840.37 | −25.78 / −26.22 | −50.99 / −5.14 | −51.11 / −54.10 | 0.99 / 0.05 |
| vkek | 841.55–842.972 | −23.52 / −23.98 | −47.72 / −6.10 | −50.66 / −52.10 | 0.99 / 0.06 |
| bridge | 844–1014 | −23.76 / −24.20 | −34.46 / −0.49 | −41.58 / −63.09 | 0.83 / 0.31 |
| vformalk | 846.176–851.047 | −23.74 / −24.18 | −42.81 / −2.84 | −42.21 / −43.37 | 0.98 / 0.11 |
| vformal2 | 858.288–860.99 | −23.65 / −24.10 | −47.02 / −5.41 | −46.50 / −47.67 | 0.99 / 0.07 |
| vfinalk | 896.125–900.396 | −21.26 / −21.70 | −36.92 / −5.06 | −34.35 / −35.52 | 0.95 / 0.17 |
| vreply | 900.396–905.602 | −25.07 / −25.51 | −34.45 / −7.28 | −36.05 / −39.73 | 0.77 / 0.36 |
| hush | 943–945 | −28.77 / −29.21 | −42.47 / −12.84 | −58.53 / −62.87 | 0.91 / 0.21 |
| applause | 984.647–988.484 | −21.26 / −21.68 | −24.78 / −6.88 | −23.72 / −25.25 | 0.11 / 0.89 |
| foto | 988.484–1014 | −22.77 / −23.22 | −30.92 / −0.49 | −33.30 / −38.20 | 0.69 / 0.43 |
| sobs | 1014–1026 | −27.01 / −27.46 | −46.81 / −7.86 | −44.93 / −50.83 | 0.98 / 0.10 |
| gate | 1014–1083.1 | −26.98 / −27.42 | −52.54 / −6.19 | −56.08 / −59.19 | 0.99 / 0.05 |
| vbow | 1035.398–1038.935 | −28.13 / −28.58 | −59.06 / −9.71 | −52.57 / −53.45 | 1.00 / 0.03 |
| vlike | 1041.404–1044.073 | −29.81 / −30.26 | −60.65 / −10.97 | −53.83 / −54.14 | 1.00 / 0.03 |
| cloth | 1051–1053.5 | −33.66 / −34.10 | −62.33 / −13.52 | −54.72 / −55.18 | 1.00 / 0.04 |
| breath | 1061.958–1064.093 | −36.83 / −37.28 | −62.90 / −8.11 | −58.20 / −58.11 | 1.00 / 0.05 |
| vagree | 1064.093–1066.028 | −25.62 / −26.07 | −62.27 / −8.82 | −57.34 / −57.50 | 1.00 / 0.01 |
| vcry | 1070.9–1074.871 | −27.27 / −27.72 | −62.52 / −10.26 | −57.34 / −58.65 | 1.00 / 0.02 |
| vsee | 1079.909–1083.479 | −20.82 / −21.26 | −49.51 / −6.19 | −51.17 / −52.84 | 1.00 / 0.04 |
| gkey | 1083.15–1083.75 | −51.34 / −51.80 | −57.40 / −40.72 | −52.57 / −52.73 | 0.51 / 0.57 |
| answer | 1083.15–1141.8 | −24.17 / −24.61 | −37.56 / −2.32 | −45.65 / −55.48 | 0.91 / 0.22 |
| vsure | 1083.479–1087.283 | −29.96 / −30.42 | −57.50 / −12.16 | −53.95 / −55.48 | 1.00 / 0.04 |
| jump | 1110.606–1113.509 | −21.62 / −22.05 | −43.51 / −2.32 | −48.77 / −51.54 | 0.99 / 0.08 |
| vpledge | 1116.412–1118.748 | −20.11 / −20.56 | −38.95 / −3.08 | −34.91 / −38.50 | 0.97 / 0.12 |
| vheart | 1122.485–1125.021 | −24.69 / −25.12 | −40.64 / −7.34 | −36.98 / −38.44 | 0.95 / 0.16 |
| steps | 1141.8–1146.8 | −44.38 / −44.82 | −47.96 / −25.53 | −50.57 / −54.75 | 0.12 / 0.88 |
| night | 1146.8–1201.8 | −26.06 / −26.49 | −32.52 / −5.56 | −34.99 / −43.69 | 0.55 / 0.54 |
| vbye | 1156.385–1159.288 | −25.49 / −25.95 | −32.27 / −7.61 | −29.16 / −29.52 | 0.59 / 0.52 |
| field | 1171.7–1201.8 | −25.16 / −25.60 | −31.51 / −5.56 | −31.07 / −34.29 | 0.54 / 0.55 |
| z4 | 1201.95–1204.85 | −47.22 / −47.65 | −50.17 / −26.77 | −73.97 / −78.38 | −0.02 / 1.02 |
| joint | 1204.85–1205.95 | −17.09 / −17.54 | −26.72 / −1.86 | −23.00 / −19.93 | 0.79 / 0.35 |
| z5 | 1205.95–1207.7 | −56.41 / −57.01 | −66.13 / −27.35 | −104.47 / −106.33 | 0.80 / 0.35 |
| z5b | 1205.8–1207.8 | −28.71 / −29.12 | −37.68 / −4.39 | −104.65 / −106.33 | 0.76 / 0.38 |
| early | 1207.7–1213 | −35.81 / −36.25 | −47.81 / −14.40 | −48.78 / −50.07 | 0.87 / 0.26 |
| part1 | 1207.7–1321.7 | −18.95 / −19.38 | −26.80 / −5.46 | −25.57 / −50.07 | 0.67 / 0.44 |
| p11 | 1207.7–1274.3 | −19.90 / −20.33 | −28.50 / −5.54 | −29.48 / −50.07 | 0.72 / 0.40 |
| p12 | 1274.3–1321.7 | −17.89 / −18.31 | −25.16 / −5.46 | −20.47 / −31.42 | 0.63 / 0.48 |
| p1b | 1274.303–1321.684 | −17.89 / −18.31 | −25.16 / −5.46 | −20.47 / −31.42 | 0.63 / 0.48 |
| p1a | 1242.47–1249.14 | −18.63 / −19.06 | −28.05 / −5.73 | −22.02 / −22.67 | 0.77 / 0.36 |
| p1f | 1318.38–1321.68 | −20.80 / −21.24 | −25.94 / −8.50 | −29.61 / −31.42 | 0.39 / 0.66 |
| cross | 1321.7–1333.3 | −20.11 / −20.55 | −24.53 / −7.92 | −21.84 / −22.73 | 0.28 / 0.75 |
| part2 | 1333.3–1420 | −18.40 / −18.84 | −23.49 / −5.55 | −24.74 / — | 0.38 / 0.67 |
| p21 | 1333.3–1361.1 | −18.93 / −19.37 | −25.08 / −6.07 | −26.61 / −31.97 | 0.51 / 0.57 |
| p22 | 1361.1–1395.1 | −17.37 / −17.80 | −22.33 / −5.55 | −19.84 / −25.80 | 0.36 / 0.68 |
| p2b | 1333.295–1389.32 | −17.94 / −18.37 | −23.30 / −5.55 | −23.33 / −31.97 | 0.42 / 0.64 |
| p2f | 1384.48–1389.32 | −17.31 / −17.75 | −22.43 / −6.46 | −18.39 / −18.77 | 0.39 / 0.67 |
| late | 1333.3–1395.1 | −18.00 / −18.44 | −23.36 / −5.55 | −23.11 / −31.97 | 0.42 / 0.64 |
| coda | 1395.1–1419.5 | −19.50 / −19.94 | −23.74 / −6.03 | −33.90 / −66.07 | 0.25 / 0.78 |
| zend | 1419.5–1422.09 | −143.11 / −143.40 | −146.17 / −115.01 | — / — | 0.06 / 0.99 |

**Independent arithmetic check.** Before these tests M used the previously sealed levels alone. For disjoint selections add duration times ten raised to dBFS divided by ten. Divide by the duration in question and take ten times the base-ten logarithm. For the private song G199 gives −21.08. All the MP3 energy in 324.2–358.4 allocated to 327.1–356.8 would allow only about −23.78. Conversely, the contents of 1209.8–1321.7 and 1333.3–1416 divided by G207’s longer durations already give lower bounds near −19.38 and −18.90 against −19.96 and −19.93. Direct measurement agrees with M’s limits. A different convention may be involved. Keep the effect of the much more exposed first statement about fear and the much fuller answer (p1f, p2f). Compare the almost equal means of p1b and p2b over the larger matched passages. Do not transfer that equality to part1 and part2. For breadth compare part1, cross, late and coda. Also hear the re-entry within that sequence and compare applause. Correlation and perceived fullness can diverge.

**Periodic content of the mix.** The v windows above locate these tests. Mid at 12 kHz by polyphase decimation, centered 50 ms frames every 10 ms with the frame mean removed. Symmetric Hann, zero pad to twice the frame, autocorrelation divided by lag zero. Strongest local peak at lag 13–120 samples, three-point parabolic refinement within half a sample. Require the mean-removed frame before windowing to exceed −48 dBFS and peak correlation at least .64. Alternate uses the shortest local-peak lag reaching 86% of the maximum on these same frames. Frequencies in Hz. The last column uses the first method on the derivative. No source mask. Counts are overlapping windows, not independent observations.

| Window | Passed / tested | Q1 / median / Q3 | Alternate median | MP3 median |
|---|---:|---|---:|---:|
| vhelp | 193 / 336 | 362 / 478 / 523 | 478 | 478 |
| vcase | 229 / 419 | 224 / 255 / 360 | 255 | 255 |
| vtwo | 243 / 513 | 236 / 270 / 372 | 277 | 270 |
| vzh | 98 / 259 | 418 / 522 / 563 | 522 | 522 |
| vapr | 79 / 479 | 227 / 231 / 287 | 231 | 231 |
| vnut | 131 / 189 | 344 / 543 / 643 | 631 | 541 |
| vcall | 38 / 189 | 196 / 206 / 242 | 206 | 200 |
| vshock | 44 / 146 | 344 / 493 / 579 | 515 | 493 |
| vme | 218 / 650 | 277 / 332 / 403 | 399 | 332 |
| vyes | 202 / 356 | 187 / 235 / 246 | 242 | 235 |
| vkina | 280 / 333 | 309 / 492 / 573 | 549 | 494 |
| vtask | 258 / 369 | 195 / 274 / 331 | 308 | 275 |
| vplease | 228 / 277 | 407 / 633 / 682 | 653 | 633 |
| vlook | 157 / 247 | 395 / 407 / 462 | 409 | 407 |
| vren | 32 / 111 | 197 / 197 / 431 | 197 | 197 |
| vform | 200 / 429 | 170 / 239 / 261 | 244 | 238 |
| vrep | 31 / 199 | 136 / 141 / 193 | 141 | 141 |
| vmother | 338 / 563 | 184 / 209 / 241 | 217 | 209 |
| vbreath | 4 / 189 | 691 / 693 / 705 | 693 | 693 |
| vcongr | 31 / 366 | 182 / 185 / 191 | 185 | 185 |
| vchi | 13 / 117 | 477 / 520 / 546 | 520 | 520 |
| vsu | 18 / 116 | 498 / 517 / 573 | 531 | 517 |
| vkan | 17 / 109 | 526 / 554 / 576 | 554 | 554 |
| vkek | 33 / 138 | 325 / 664 / 679 | 670 | 663 |
| vformalk | 256 / 483 | 249 / 338 / 357 | 352 | 336 |
| vformal2 | 179 / 266 | 264 / 323 / 353 | 325 | 323 |
| vfinalk | 206 / 423 | 406 / 450 / 479 | 461 | 450 |
| vreply | 282 / 516 | 232 / 271 / 334 | 319 | 271 |
| vbow | 101 / 349 | 327 / 433 / 459 | 436 | 432 |
| vlike | 82 / 262 | 334 / 361 / 383 | 361 | 361 |
| vagree | 73 / 189 | 271 / 326 / 385 | 335 | 326 |
| vcry | 157 / 393 | 318 / 421 / 438 | 421 | 421 |
| vsee | 177 / 353 | 475 / 554 / 732 | 626 | 548 |
| vsure | 108 / 376 | 262 / 321 / 440 | 349 | 321 |
| vpledge | 181 / 229 | 512 / 592 / 629 | 593 | 593 |
| vheart | 129 / 249 | 234 / 350 / 395 | 392 | 362 |
| vbye | 43 / 286 | 311 / 313 / 440 | 429 | 313 |

**Limits of the pitch evidence.** Compare vhelp, vtwo, vapr and vsure with L’s register observations and S3E11 D033. There the wish to go home has the 222.2 Hz estimate. A later line is about being alone in bed. Here the thought of April comes before a song. Compare vkina and vplease with vformalk, vformal2 and vfinalk, then vpledge. A shift of register in the words and delivery has considerably more support than any single numerical change for all of Kinako’s address. The four passing windows in vbreath are a particularly poor basis for assigning a pitch or speaker to the intake. Listen to the turn order instead.

**Fine timing.** Use consecutive stereo RMS blocks from the stated grid origins. Values are threshold crossings rounded at that resolution, with the end exclusive. Compare the W visits and Japanese turns before drawing a conclusion about a speaker.

- At 25 ms from 345, the last higher block before the hold ends about 356.425. The next above −49 begins at 358.675. At 356.8–358.6 M obtained −61.86 with 20 ms blocks. A block at 358.76 is already at −22.79. The larger z3 selection contains the beginning of the call.
- At 10 ms from 816 and −48, the institution’s phrase runs to around 819.22. The short repair at 820.07–820.43 is followed by the new subject in a passage from about 821.95 to 827.24. A much smaller sound around 827.76–828.38, congratulations around 829.74–830.35, then handling from about 831.05. Compare vmother to vcongr, then just the .61 s run at about −26.4. The reported 3.57 dB difference is sensitive to which silence and handling are admitted.
- On that grid at −39, bridging gaps of up to .06 s within a turn, successive name ends and answer starts are approximately 834.18 to 834.80, 836.79 to 837.40, 839.24 to 839.82 and 841.68 to 842.19. RMS over .42 seconds from each answer start is about −20.6, −20.0, −21.5, −18.5. Check the different ordering by sample peak in vchi, vsu, vkan and vkek. No reaction-time precision beyond the choice of threshold.
- At 20 ms from 1035 and −39 dBFS, the first cluster of Tomari’s request spans about 1035.94–1036.34, with internal dips. The next begins near 1037.80. The quiet interval below threshold is about 1.46 s. The starts are about 1.86 s apart. At −46 a breath-like pair around 1062.28–1062.52 and 1062.62–1062.76, then an assent around 1064.04–1064.74. About −43.3 and −21.7 on the enclosing selections. The stronger attack comes a little before the E491 boundary at 1064.09. At 20 ms from 1074 and −35, a strong final clause around 1082.36–1083.10. Compare the simultaneous pitched trace below.

**Exact zero versus a rest.** Searched for at least one millisecond of consecutive paired zeros near the start (0–1.5), title break (651–657), guitar release (356.8–359.15), stage call (1199–1219) and close (1418–1422.09). On the original the runs are 0–.496, 654.8935–655.5685 and 1419.6735–1422.09. MP3 frame pairs [0,23280), [31435151,31466736), [68144783,68260320). Neither track has a single paired zero in the guitar or stage selections. On the original z4 and z5 the respective 20 ms sliding minima are −80.38 and −108.23. M’s independently aligned ten-block minima at 1201.96–1204.84 and 1205.96–1207.70 are −78.27 and −106.26, comparable to the 200 ms sliding figures above. G434’s wider second selection also admits some of the group call. The stars still show at 1419.960. Native decoded picture extrema change from 109–955 in 10-bit luma to 58–71 at 1420.002 and remain within 57–71 to the end. By E590 there is neither further music nor a preview. See D189 for the distinction from E589.

### Pitch, position and rhythm

**Where music could still be heard.** Compare mid and side with 250 ms symmetric Hann windows every .1 s. Meter in dBFS. Spectral peaks quoted below are bins at multiples of 4 Hz in the range from 80 up to 1440 Hz, chosen among the ten strongest local maxima. A location is the start of a window, not necessarily an attack. Scans in seconds at 63–83, 565–580, 757–766, 787–812, 817–847, 938–952, 1007–1027, 1070–1093, 1107–1117, 1138–1153. Record `8fdcb6c95f249ad9ecb3a34100c61d8a8c7e2ac9bbb163610c74b71236cf7a5e`.

An additional check compares the same 250 ms of original and MP3 at 44 starts. Mid and side separately give r of at least .97057, including side at 1074.8 (.99951), 1082.8 (.99996) and 1141.8 (.99958). No good reason in these selections to explain the differences of hearing by a change in the derivative. This does not certify the delivery of sound across another worker’s route. Record including the terminal picture check `15074333f61451d54a932df90e934c62f025bf04e7da5f7db3945e0e4fad527c`.

- **Cup and supper.** Side at 70.4 has 1316, 880 and 1044 Hz. At 76.4, 1320, 880 and 1048, retreating sharply by 78.4. W50 hears the figure under the drink. G122’s quieter conversation becomes much more persuasive later in the exchange. The call over the pot masks the music well enough to make a break quite plausible on W57. Yet at 567.7 the side has 416, 836 and 332. At 568.3, 368, 992 and 496, then 372, 744 and 1116 at 569.8. Further peaks near 372 at 571, 572.8, 574.6 and 576.7. Stronger evidence for carry than for eight seconds without support. The join could still be edited.
- **Assembly.** W61 piano by about 760.65. W62 movement of pitch after the crowd retreats, with 196 and 248 still prominent in side near 810.8. W64 return of a high line by the last cutaway, 440 and 292 near 843.5. W65, side receding from −37.90 at 943.4 to −54.65 at 944.2 and −67.51 at 944.8 before new piano-like detail near 946.3. A long span of score can include local articulation.
- **Gate.** Even in the highly centered interval from 1014 to 1083.1, listen for the bright answer to the tears. Side peaks around 352, 264 and 176 at 1022, 700 and 880 at 1023.8 and 1024.7. The little piano-like attacks in W68 have counterparts near 660 and 348 at 1074.8, 440 at 1076.4 and 588 and 332 at 1081.2. There is a side peak at 392 Hz near −47 in 1082.8–1083.05 (all side power around −45). A fading pitch near 394 with birds in the next interval. Good support for hearing the note G describes. It already has company before Kanon answers.
- **Departure.** Side at the leap thins, a high ring near the change of view, 392 by 1113.7. At 1141.8 the side has 1176, 392 and 588, at 1143.3 it has 1184, 592 and 788. Short clatter about 1144.8, then 392, 784 and 1168 at 1146.3. Hear this with W71 and the swell by 1147.8. G’s −47.3 for this interval is close to a measure of side alone. Its account of spare footsteps locates a genuine contraction. The pitched suspension is quite audible.
- **Competing silences.** An absence of other accompaniment over guitar, a small sound between words, a withdrawal of musical weight under the chair and very low levels before the arch carry different implications. The first makes room for playing. The second can make the waiting itself audible. The third lets a public speaker be heard reconsidering her words. The fourth magnifies the entrance. Neither a reproducible rule for absence of score nor an exhaustive set of nonoverlapping intervals supports a sum of 279.6 s (19.7%) on these observations. Keep the reported categories SIL00–09 and Z01–06 as questions.

**Frequency bands.** Record `07e066149ac59240ed3d5ef2b5128ba6d91bc3254cfd0697ddb8832744f4e3a5` also covers the profile and long-window tests below. Percentages of one-sided stereo power in bins below 300, 300 through 3400 and from 4000 Hz. The omitted strip is deliberate. Consecutive complete 100 ms Hann blocks with window energy compensation, first all blocks then those at or below the lower quartile of unwindowed stereo power.

| Window | Seconds | All | Quieter quarter |
|---|---|---|---|
| call | 138.969–140.971 | 32.69 / 60.39 / 4.25 | 87.94 / 11.11 / 0.76 |
| return | 143.7–146.043 | 0.34 / 87.89 / 9.81 | 3.75 / 78.80 / 12.45 |
| recv | 370.73–373.737 | 15.13 / 82.01 / 2.70 | 69.55 / 29.82 / 0.47 |
| out | 373.737–376.54 | 0.08 / 96.53 / 2.90 | 62.55 / 37.13 / 0.26 |
| dry | 810.5–844 | 15.74 / 78.27 / 3.97 | 89.69 / 9.61 / 0.48 |
| cloth | 1051–1053.5 | 0.43 / 96.54 / 2.31 | 54.35 / 40.79 / 3.84 |
| hall | 750.5–760.5 | 6.98 / 86.77 / 3.02 | 90.93 / 8.87 / 0.19 |
| gate | 1014–1083.1 | 2.76 / 92.74 / 3.07 | 54.79 / 40.21 / 4.14 |
| z4 | 1201.95–1204.85 | 15.86 / 75.09 / 5.91 | 20.48 / 75.13 / 2.20 |
| z5 | 1205.95–1207.7 | 0.42 / 91.19 / 7.89 | 32.10 / 67.40 / 0.19 |
| distant | 367.55–370.57 | 0.01 / 94.27 / 4.00 | 0.23 / 93.90 / 5.14 |
| onground | 374.1–376.15 | 0.19 / 96.23 / 3.17 | 66.18 / 33.54 / 0.22 |
| side1 | 142.56–143.42 | 0.62 / 88.70 / 5.92 | 88.55 / 10.82 / 0.56 |
| side2 | 144.01–146 | 0.30 / 87.90 / 9.64 | 2.93 / 83.07 / 10.08 |
| look | 1033–1034 | 29.43 / 61.82 / 6.86 | 40.61 / 46.78 / 10.75 |
| post | 843–844 | 85.42 / 14.55 / 0.02 | 83.64 / 16.30 / 0.04 |

The change across call and return and then recv and out agrees with a marked change of space at each phone. The high part of the cloth selection includes speech. G’s .45 share would require another selection or calculation. During the quieter quarter of dry, 120 Hz is at −70.16, 110 and 130 at −73.15 and −74.79. Another low sound near 100 is available too. Keep the impression of a room around a microphone. The equipment and origin of the noise are unidentified.

**Tonal alternatives.** 48 kHz original, complete 250 ms Hann frames every 62.5 ms. Average channel powers at each bin. Nearest equal-tempered class with A at 440, unit sum in each frame, average over time. Pearson fit to rotated Krumhansl–Kessler major and minor profiles. Columns one and two use 65–1760 Hz inclusive with square root of power and power, three uses 130–3520 with square root. Highest fit per test. Last column repeats the selections for the MP3. Sharp names are numerical spelling only. Short passages and spoken voices can produce strong and mutually contradictory fits.

| Window | Seconds | One | Two | Three | MP3 leaders |
|---|---|---|---|---|---|
| start | 63.8–73.8 | C 0.611 | Dm 0.517 | Am 0.765 | C / Dm / Am |
| brush | 315.4–319.38 | Cm 0.824 | G# 0.817 | Cm 0.851 | Cm / G# / Cm |
| air | 324.2–327.1 | F 0.784 | C 0.626 | F 0.806 | F / C / F |
| song | 327.1–356.8 | F 0.821 | F 0.815 | F 0.827 | F / F / F |
| close | 355–357 | F 0.798 | F 0.782 | F 0.817 | F / F / F |
| pot | 568–576 | G#m 0.283 | G#m 0.312 | G#m 0.332 | G#m / G#m / G#m |
| entry | 760.5–792.5 | E 0.866 | E 0.937 | E 0.907 | E / E / E |
| walk | 792.7–810.5 | G 0.754 | G 0.787 | G 0.762 | G / G / G |
| dry | 810.5–844 | G 0.491 | G 0.743 | D 0.374 | G / G / D |
| gkey | 1083.15–1083.75 | G 0.749 | G 0.719 | G 0.752 | G / G / G |
| steps | 1141.8–1146.8 | G 0.726 | G 0.696 | D 0.836 | G / G / D |
| night | 1146.8–1201.8 | Gm 0.808 | Gm 0.827 | Gm 0.853 | Gm / Gm / Gm |
| early | 1207.7–1213 | F 0.601 | F 0.596 | F 0.665 | F / F / F |
| part1 | 1207.7–1321.7 | C 0.690 | F 0.795 | C 0.763 | C / F / C |
| p11 | 1207.7–1274.3 | C 0.670 | F 0.737 | C 0.738 | C / F / C |
| p12 | 1274.3–1321.7 | F 0.635 | F 0.752 | F 0.724 | F / F / F |
| cross | 1321.7–1333.3 | F 0.919 | F 0.954 | F 0.902 | F / F / F |
| part2 | 1333.3–1420 | F 0.892 | F 0.917 | F 0.906 | F / F / F |
| p21 | 1333.3–1361.1 | F 0.775 | F 0.807 | F 0.783 | F / F / F |
| p22 | 1361.1–1395.1 | F 0.848 | F 0.885 | F 0.887 | F / F / F |
| p2b | 1333.295–1389.32 | F 0.767 | F 0.805 | F 0.793 | F / F / F |
| late | 1333.3–1395.1 | F 0.821 | F 0.856 | F 0.847 | F / F / F |
| coda | 1395.1–1419.5 | F 0.924 | F 0.918 | F 0.932 | F / F / F |
| attack | 315.4–317.9 | Cm 0.834 | G# 0.795 | Cm 0.866 | Cm / G# / Cm |
| last | 354.7–356.8 | F 0.805 | F 0.787 | F 0.820 | F / F / F |
| faint | 356–357 | Fm 0.714 | F 0.725 | F 0.763 | Fm / F / F |
| pots | 568.1–572.5 | B 0.392 | D#m 0.457 | B 0.332 | B / D#m / B |
| floor | 775–788 | E 0.829 | E 0.913 | E 0.854 | E / E / E |
| field2 | 1180–1200 | Gm 0.703 | Gm 0.733 | Gm 0.750 | Gm / Gm / Gm |
| voice1 | 1225–1249 | F 0.830 | F 0.888 | C 0.839 | F / F / C |
| voice2 | 1249–1274.3 | G# 0.618 | G# 0.637 | G# 0.777 | G# / G# / G# |
| last2 | 1384.48–1389.32 | F 0.818 | F 0.786 | F 0.852 | F / F / F |

A second test takes local peaks of stereo mean power in a Hann transform of the whole selection, padded to the next power of two with a minimum length of 262,144, over 60–3000 Hz. The first brush has strong components near 104.55, 155.46, 262.94 and 311.65. A flat fits, C minor also fits. The guitar close has 87.16, 350.28 and 700.38. In test two the shares of F, C and A are .570, .186 and .021. The corresponding major and minor fits for F are .782 and .747. This supports the weight on F much better than a categorical choice of a third or what a finger is doing. The opening of the procession and Ren’s steps differ in their leading fits, with applause changing too. Compare S3E11 D166 at 1325.9–1327.25 and 1327.4–1336 for the earlier E evidence. The relation between guitar and final refrain remains possible even though a profile of part1 as a whole would lead two of the tests toward C.

**Rhythm check.** Mid decimated as above. Hann transform at 12 kHz, 600 samples every 60, no padding. Within each band sum positive frame differences in the natural log of one plus 500 times the absolute spectrum (SciPy STFT spectrum normalization). Center, autocorrelate and divide by lag zero. Highest local peak in 55–180 hops, in milliseconds with correlation. Bands are half open in Hz. Last column reruns the middle band on three successive thirds of the excerpt.

| Window | 40–250 | 40–5400 | 1600–5400 | Thirds |
|---|---|---|---|---|
| part1 | 365 (0.3765) | 365 (0.6915) | 365 (0.6639) | 365 / 365 / 365 |
| p11 | 365 (0.4185) | 365 (0.6847) | 365 (0.6620) | 365 / 365 / 365 |
| p12 | 365 (0.3064) | 365 (0.5216) | 365 (0.4439) | 730 / 365 / 365 |
| p2b | 305 (0.1653) | 430 (0.5118) | 430 (0.4791) | 425 / 430 / 430 |
| late | 305 (0.1651) | 430 (0.5377) | 430 (0.5056) | 425 / 430 / 430 |
| p22 | 305 (0.0694) | 430 (0.4895) | 430 (0.4761) | 860 / 430 / 425 |

The .365 and .430 second lags correspond to about 164 and 140 per minute. The first thirds of p12 and p22 also give doubled lags of .730 and .860, respectively. In the low band the late selection gives .305. The slowing is more secure than the beat division. In the table p1b uses both B ends (B366–376), 47.381 s. For p2b the B378 start and E587 end give 56.025 s. Using the B390 end at 1389.318 gives 56.023 s. The E ranges alone give 47.38 and 56.02 s. About 18.2% longer and about 15.4% lower rate for equivalent material. The vocal turns and sustained ends differ. Viewers can now hear the people who were listening on the field take a turn. Whether those six hear the return is another question.

### Decisions after the second critical review

C returned after reading both accounts. C compared the proposed edition with the sealed source work, the other three comparisons, the two stages of documentary review and the new observation reports. The critic checked the timing calculations against the retained measurements, the cue and broadcast counts, selected picture references and both digests of the first reading. Earlier evidence available to C ended with the entering packet. The later view and sound checks belonged to the coordinator. No second independent hearing by C is implied.

15 December 2026. Reviewed proposal `a114f4caf0b4e71a22eda902b54b0a7d2bd7ea1bdc31770a5ee7af5195f86556`, challenge `6e5c689bd6c5522c34a7faa390eb2cfae4cd060e15a3e2710d46bc8a9dba6f54`, dispositions `72ea54ba04670c83e1899af900b39bdc7793559151d6a78afd683a397e10af04`. Bound at 11:40:17 UTC under `0acb2f54944c90940b8801afee92ddbee241bd71b6dbc2727e53319f72a71bf2`. The [episode account](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S3E12_GPT_AUDIT_RECONCILIATION_V2_4.md) and [claim decisions](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_07.md#s3e12-accepted-source-specific-records) incorporate the corrections.

**Corrections that change the sense of an action**

- The living room is where Kanon left the phone. Aria calls from out of view. The words of the request to meet give Keke a reason to call back separate from her reported ability to hear a change in a friend’s voice. G429 rightly reserves external causation. Kanon also has the idea of performing for someone by supper. Kinako’s fear of being parted can help explain the timing of the later invitation.
- Shiki uses the title, Mei calls for more and only then asks who. The flip in Mei’s voice follows her own name. The next speakers are Kinako and Tomari. Shiki then reports an earlier choice. Mei’s condition for serving is that Shiki take the deputyship. Read Q64 and Q304 with D032–036 and D127–129. Natsumi’s volunteer bid in G329 and G370 gives her a claim to initiative. Mei’s reaction tests how far she can take it.
- The chair changes the grammatical subject to a person, then speaks more softly over a view of the hall. What reaches each member of the assembly is unknown. Kinako’s personal example and Ren’s answer concern the school. G357–358 gives the earlier loss two live readings. Neither requires Kinako’s presence at the result. Kinako speaks first here and follows Ren in council office.
- Use W27, P R18 and M R17 for the count before the shutter, particularly the split between approval and invitation inside one text interval. L and C have the text and later parts of the scene. Ranges next to a group of cues identify support within it and at its edges. For the ribbon, C had already allowed the palm alongside the wrist. The closer check favors the palm. Do not date the next request from a presumed release of the fingers.
- The 1.46 seconds measure the quiet between attempts. Kinako’s plea already has some of the music that prepares **Kanon’s** answer. Kinako grants the possibility of visiting a room. Kanon’s answer grants two sensory losses and the passage into adulthood. G153 quotes that later answer. The three written endings at the jump offer fewer distinctions by ear. G277’s reading of the shared declaration survives.
- In the final number the earlier pairs share different words on their return. G215 gives the groups. Compare the earlier assignments to hear the change. The doubled lags and exact ends above qualify the account of pacing. G207 gets the two percentages right. The later spread follows a local contraction. Correlation is a measure of the mix. Applause gives a counterexample to an absolute maximum of width. A concert as a gift and a commemorative ending remain a good explanation of the decisions in the story. The changed opportunity to ask the question within the continuing score earns the higher grade for what viewers hear.

**Names and prior references.** I checked the Japanese turns and labels against the pictures, including the reply associated with Sumire, the two sisters’ overlapping endings and the center mouth when Kanon calls back. I reread the same two credit pictures after the review. Both F1092 at 1392.22 and F1093 at 1395.12 give the title and authors. F1093 shows all eleven names. W78 starts later. No speaker attribution from an empty span of color, an unnamed role or the mere sound of a group. The nine new behavior IDs were unused and the six earlier targets each identified one entry. The earlier book, Beijing intention and invitation are at S3E04, S3E06 and S3E08 respectively. The prior voice measure belongs to the wish to go home in S3E11. For the comparisons at the earlier ending use its D157 and D164–167. The common-sound test is specific to those ten earlier chapter markers.

**Exit.** A01–32 have decisions. The readings of three small sounds (D055,059,164), the keyboard’s source (D057), the portrait and guests (D066,148), the agency name (D115), Tomari’s omitted object (D073), one edited voice and one added attack (D081,090), and unshown outcomes (D196) limit stronger claims. They leave the agency decision, the exchange of the ribbon, the offices, the two addresses and the change in sung participation intact. Preserve the source records, proposals, observations, measurements and recovery instructions. Only temporary inspection material can be released after verified readback.

### Recovering the reading before comparison

The first account is preserved in the episode file. Its last 75,835 bytes, including the final LF, are the original analytical body. SHA-256 `5c1cbe942abfd00684970f2a5f62b9d11e357db31fbe53ca39b1292a3d33f015`. To recover the full frozen candidate, put the following header (restore the archive suffix by appending a period and lowercase zip immediately after the final s in the source_bundle value), terminated by two LF bytes, before those bytes. Use UTF-8 without a BOM. Together they have 78,023 bytes and SHA-256 `65d8a71c945b7695d86683aedb57437a8c6076b3e711801ba78aec97e6469215`. The header records that stage alone.

```yaml
---
series: LLS
artifact_type: deep_reading
artifact_role: DEEP_READING
scope: S3E12
generation: V2.4
status: draft_noncurrent
source_boundary: Japanese-audio TV S1E01-S3E12
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
mutable_in_place: false
season: 3
episode: 12
episode_title_japanese: ずっと ずっと！
episode_title_source: F39 at 63.981 s with P and coordinator readings
artifact_id: LLS_S3E12_DEEP_READING_V2
analysis_mode: prospective GPT continuation with independent contributions and internal review
source_bundle: LLS_s03e12_screenshots
source_sha256: e9263ecb7cbb123f6eda89e695bed188101bc8fbd7936c0ec784a6b725e39bff
source_bytes: 155626725
source_language: Japanese audio and corrected Japanese ASS with aligned NHK E captions
semantic_evidence_boundary: S1E01-S3E12
future_semantic_evidence_used: false
entered_from: accepted through S3E11 at 143fb9d06f8ecc6a9f58c682abdc534cb1d92cb5
analysis_method: LoveLiveSuperstar_Analytical_Method_V2.md v2.4
architecture_protocol: LoveLiveSuperstar_Multi_Document_Architecture_V2.md v2.4
inspection_lanes: [VIDEO_FULL_EPISODE_ESCALATION, CONTINUOUS_AV, JT, AF, AM]
retained_frames: 727
contact_sheets_reviewed: 0
program_audio_duration_seconds: 1422.09
audio_preflight_status: verified original Japanese stream 1 and complete bundle audio
audio_sha256: fcb1319bc1f63b93a7eb7b11bf4f74fc5d38de4b72a517c13f49bdba447ae12b
audio_codec: mp3
audio_sample_rate_hz: 48000
audio_channels: 2
acoustic_audit_status: original stereo and complete derivative checked at GPT freeze
auditory_perception_mode: timed program sound with sampled pictures and focused replays
source_lifecycle: owner originals retained externally
model_ledgers_updated: false
local_cleanup_status: private working material retained pending verification
retained_local_derivatives: calibrated viewing copy and supporting analysis records at freeze
transaction: LLS-AV-GPT-AUDIT-REC-01-S3E12
observation_freezes: 689fe69598e9653f41e55d01b1cf7779434f1961e8073e65bbe80c24a884d42c
blind_order_achieved: true
blind_order_scope: source roles through individual seals and this reading before its corresponding comparison
pending_av: A01-A32
---
```

<a id="late-caption-reach"></a>

## When a name in a caption changes the reading

15 December 2026. This is a dated correction to the episode and season records at the S3E12 edition. Use the [nineteen decisions](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_07.md#late-speaker-decisions) with the contemporary accounts. The only story evidence for each change comes from its own episode. Neither the date of arrival of the broadcast captions nor the date of the new listening gives the first readers access to either.

B numbers here count blocks in the supplied NHK E Japanese subtitle member. Add the signed offset once to get approximate BD seconds. C numbers index the corrected Japanese dialogue for Season 1. E numbers in Season 2 use the local episode's convention. Match words and their neighbors before attaching a name. A single speaker can continue over a break, two speakers can share a block and the two written witnesses may be related. Offsets and the 95th percentile of absolute residuals describe retrieval, not lip synchronization. No retiming of a master or replacement of its wording.

| Episode | Seconds added | Anchors | 95th percentile in s | Member SHA-256 |
|---|---:|---:|---:|---|
| S1E07 | −6.657 | 186 | 0.620 | `1caf107f134fd1dd4ce6c278355f7184f2d726d0a10021c251c03ecc6df0dba1` |
| S1E08 | −4.831 | 184 | 0.621 | `0861ed7d2eef5c6ac51c08ed31aa28e4165502b7d083b0ba9ea67c1c3b3e9d9d` |
| S1E09 | −6.979 | 184 | 0.622 | `72278ab9aaebd21678a23cb2fa1024f1c1e42047bcf1635242d15eac3935a6d7` |
| S1E10 | −7.520 | 206 | 0.592 | `0fb0a020f7d034472767f6b3e2dbe190704a1a4069b1201f06749bbc1ea25a51` |
| S1E12 | −4.331 | 187 | 0.651 | `7a786fb969e3c9c955007ae85967b7bf69762d4119af199ad30a1afa55912968` |
| S2E03 | −35.579 | 374 | 0.005 | `493b01b58e83e83e04a578372bbe116a937815396eb9fbf64f03d3dd4c505855` |
| S2E06 | −37.395 | 379 | 0.005 | `af247d084c38e15f5388a1010be5b9c8d8ff1de11c0dca640b719f637b4211a0` |
| S2E08 | −37.443 | 399 | 0.005 | `d67fcac534e8387a0a9b0de5f177285a145e1175a8357e0696fc69b651efa4f7` |

**Where the text suffices.** In S1E08 B378 puts the five names next to ソングフォーオール. That is a documentary reason to prefer the earlier heard form over the longer C360 on the question of performance. B377 leaves two earlier calls together without naming the middle caller. The picture opens from the huddle to the school grounds across this passage. Its exact timing against the words cannot be read off a caption. In S1E09 B277 gives four names for the stare at Kanon. It assigns an ensemble joke to the four watchers, leaving individual audible participation and headcount untested. In S1E10 B248 names Sumire on the answer and Chisato and Kanon on the startled response, without naming the preceding reader or the next speaker. These refinements need no second performance pass.

Elsewhere a name stops short of an answer. B360 in S1E07, B390 in S1E09 and B361 in S2E03 leave a remark about the house, the running proposal and the reaction to the center proposal without a personal credit. The five who laugh in B363 do not solve the earlier exclamation. B367 in S2E06 marks the hesitation as 鬼. B368–369 leave the reassurance after the contract question open between the earlier readings. Keep the existing observations, including dissent, at their own strength. No new listening is claimed for these episodes.

<a id="late-s1e12"></a>

### S1E12 · Two decisions on the roof and two apologies after the result

Read with the [episode reconciliation](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S1E12_GPT_AUDIT_RECONCILIATION_V2_4.md) and [Season 1 delta](../03%20Season%20Checkpoints/LLS_SEASON1_GPT_AUDIT_RECONCILIATION_DELTA_V2_4.md), especially the latter's L145 and L201–202 at this edition. CR4425–4433 revise the actor limits and the account of cleanup. O and G below are the original GPT and independent Gemini episode readings. The old decisions remain the record of what their sources then supported.

**Who knows when to stop?** The title plays across the stair landing. We hear a count, corrections to Keke’s breathing and Sumire’s stopping place, then the door and the practice dismissal. Chisato's voice comes into the foreground with her body. She looks back. On the reverse view three are already down. Sumire brings her head up to complain. The instructor, who has just sounded so cheerful, seems to wonder if she got carried away. B22 names Chisato on the count and B23 and B25 identify the answers. The continuing voice and its emergence support O303 and G128 on the coach. No view of either fault, no allocation of individual breaths from the mix. B25 includes the startled pickup missing from C5. Keep C11's printed leg complaint alongside a less certain hearing of the ending (SUBTITLE_DIVERGENCE_SUSPECTED). The useful contrast is with Kanon wanting more running.

When snow falls, Chisato finishes relaying a message, still large in the foreground. **Behind her**, Sumire bends with Keke across her back and suggests helping. Keke lifts her head to agree. B258–259 sorts the start of this exchange. A lower, more measured voice observes the snow. Ren’s name is on that observation. The voice and her mouth movement continue through the advice to put health first and finish early (C253, B260). Kanon turns during the advice. Ren lowers her arms during Kanon’s answer. Kanon proposes going to help after a review of the choreography and Ren welcomes the plan. B262 contains both speakers. G165 identifies Ren correctly. O546 allows Chisato to support shortening practice. Supporting a plan is different from voicing the proposal. The pupil who wanted extra sets can propose how to limit them. The same group can need correction from its coach and from one another.

**Who failed whom?** Nanami calls to Kanon (C308, B363). Kanon herself gives the short, halting report and apology. A braided pupil demurs and thanks her. Another, with shorter hair, says she was proud and moved. We hear a distinct wavering apology over three performers listening. B367 names **Yae** on C314. This supplies the missing name and supports G188 on the helpers’ side of the exchange. O83 puts the longer line on the wrong side and too early. The causative in 勝たせてあげられなくて concerns helping somebody else to win. It does not specify a defect in stage construction. Keep the direction of the apology stronger than a match to a particular back-turned figure, exact addressee or ownership of the following breath.

The pupils have work left. One calls for cleanup, another remembers it and a third mentions thanking the town. Ren addresses Kanon and starts わたくしたちも…. B370 places her name before what reads like a single sentence. The earlier return also heard one continuing voice but did not verify the final phrase against a speaking mouth. At the closer return, Ren stops, Keke turns and articulates the predicate as a brighter voice offers to clear up. Prefer a shared sentence, with Keke on C319. Keep the earlier hearing as the serious alternative. B369 has just put two visible speakers in one block. No interruption or assent from Kanon need be invented.

Kanon's quiet recognition does not name the thing she has just understood. Chisato checks on her. The address to Chii, the admission of frustration and the repeated reference to the help received give the account a direction. The second formulation adds the pain of the opportunity having ended. Small reactions at B373 and B375 probably belong to Chisato. The helpers have already said they received something. Kanon feels she returned nothing. Admitting a counter-apology makes the sense of reciprocal failure more concrete, without making that one utterance a sufficient explanation of her decision. Keep CR0850 on accompaniment at its earlier precision.

**Who offers another attempt?** Keke probably calls Kanon's name (C328). Sumire moves out beside Kanon and articulates the invitation to give it everything again (C329, B381). Ren answers from the far left (C330, B382). The projected invitation differs from the airier response. The printed names and successive mouth changes outweigh a guess from the polite ending. Correct O1140 and the allocation at G191, including the erroneous positive assignment of the assent to Keke retained in CR0854. Neither the invitation nor the assent yet specifies winning.

A quieter wish, a projected first-person repetition, the smiles of the people here, the wish to celebrate together, then three ways of naming the song. Kanon reaches 優勝したい, revises it with いや, catches and offers 優勝しよう. A wish has become something the others can answer. Sumire treats it as obvious, Keke insists on a future, Chisato claims an intention from the outset and Ren affirms the school. C339–342 rest on voice and picture changes, without four personal caption credits. Preserve reciprocity as a powerful reason to want this outcome, the possibility of pressure and the different things people bring to the new offer. Neither pleasure in the work nor competitive ambition has to be born at this instant.

<a id="late-s2e08"></a>

### S2E08 · One more sleeper

[Episode reconciliation](../04%20Retrospective%20Music%20and%20Performance/episode_addenda/LLS_S2E08_GPT_AUDIT_RECONCILIATION_V2_4.md) L58 and CR1990, now with CR4436–4437. After the room brightens during Keke’s presentation, Kinako raises her head and asks if it's morning. Mei points at her in disbelief. Shiki, previously sitting with arms crossed, stretches. Her mouth opens and rounds during two long sounds. Mei breaks off her pointing gesture and turns. The switch of attention is the joke. Shiki volunteers to be counted in too.

“Me too” is the best reading. The earlier water-like hearing is intelligible. Even before seeing the words, a fresh listener heard something like みーずー but preferred the English answer in context. Nothing in the exchange prepares for or acts on a request for water. E0116–117 (L141–142) and B75 both give 四季 the English and メイ a brief reaction. Treat these as related written evidence. The moving mouth helps identify the speaker but cannot decide the consonant. A short catch overlaps and Mei's open-mouth pose comes a little late for it. Keep the captioned reaction stronger than the allocation of that particular sound. The text stays unchanged, with the earlier SUBTITLE_DIVERGENCE_SUSPECTED retained as dissent. Neither actual sleep nor a rule about every English utterance follows.

This check concerns S2E08 alone. In [S2E12](LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX.md) the owner's direct report places Kinako after Keke, Sumire and Ren, then Mei on 私も, Shiki in English and Natsumi after her. At the later rally CR3731 separately supports Shiki answering Mei’s mounting excitement. The higher sound underneath remains less certain. The sound and the meaning of one answer need no borrowing from the other episodes.

### Source and review record for the corrections

The new questions followed the existing GPT audits, Gemini comparisons and available bounded returns. These returns concern new checks of the caption evidence. No matching original reviewer was available to resume on the present surface. S1E12 had a reported cleanup continuation, conflicting allocations after the loss and no earlier targeted return on the coaching and weather exchange. S2E08 had a repeated hearing by one observer. The new evidence raises specific questions about turns crossing the limits of a caption and the apparent disagreement over the English. Each received one new independent GPT inspection on the first-party video surface, frozen before the new textual comparison. No new Gemini inspection. The integrator was exposed to the prior readings, labels and owner guidance. Selected checks on the same route do not add independent witnesses.

Source SHA-256 and stream identity, neoDESU BD, 1920 × 1080 HEVC video 0 and Japanese stereo AAC at 48 kHz. Technical identity and cue mapping were checked again against the episode records. The S1E12 Japanese stream is 2 and S2E08 is 1, both starting at zero.

| Episode | Video file | Corrected Japanese ASS |
|---|---|---|
| S1E12 | `5e3835dbc844aea8fa2bc9ab5e2a71572a35e42f588e7d2d3631319aea7c40ad` | `323ac359bd597237eae77be3cd496b825162e38fb0bf0b58f11203b127724c1a` |
| S2E08 | `bfd752916b457febd93cdda74beb708af8a4ad02ec1ed102c195018d6d347830` | `467cecb5142d554c04949d44a71d6bccd27e8abf4c359cb9a6496bb613b839a3` |

GPU decode, resize and H.264 viewing copies, 1280 × 720. Picture PTS relative to the left endpoint, explicit ordinal samples from the Japanese stream to the exclusive right endpoint, no other audio, subtitles or chapters. Decoded source sample slices and copy compared at zero lag by second. The coefficients below test transport only. All picture packet times matched within 1.01 ms. These checks do not turn the tool’s picture sampling grid into native frames or establish the physical origin of a sound.

| BD seconds | Pictures | Lowest normalized correlation | Copy SHA-256 |
|---|---:|---:|---|
| S1E12 89–112 | 552 | 0.99183 | `d50190593166b9cfc03300541f51e3f83720a0f135526365b967249408069701` |
| S1E12 784–807 | 551 | 0.99867 | `e1cb1870a70f738e535616564c6a2fadffd807cc3e988147453897f0b1c37b1e` |
| S1E12 1187–1291 | 2494 | 0.99820 | `9c487d5bb4a3542a67de08b093a8afa7431587e8a09d156b2fcf63098961ec38` |
| S2E08 209–223 | 336 | 0.99978 | `f13351d98f8704c9db12c60a36189e158621c7e5c6c3c09331330988740071c0` |

Actual Japanese mixed sound and sampled pictures were available together in each case. Windows below are local seconds from each copy's start. The observers consumed the continuation pages, rechecking areas affected by image display limits. Sampling and even the last audible fraction vary with the delivered window. No cut-, consonant- or speaker-isolation claim rests on a nominal edge.

* **Opening and snow.** A fresh reader saw and heard both copies without texts, then opened the C and B extracts. Each had a 0–23 s pass at 0.5 fps. A closer look at 10.5–23 at 4 fps followed the dismissal and objection. Snow checks included 0–3.5 and 6.5–11.75 at 4 fps, 2.45–7.7 at 2 fps and 11.5–21 at 3 fps, with additional short picture and sound checks. The integrator heard and saw 0.8–20.8 at 1 fps, 6.5–20.9 at 0.8 fps and 10–20.56 at 2 fps in the relevant copies. First report `ae1dab731884f09fd5399643ad9ebbbd2b145380354cb770b217ae2ec9c7a143`, comparison `13c25bbc27726047dbaa8055de87cbec313ab41945c4cfcc1e879b7fec30847e`.
* **Result and recommitment.** A separate reader had the local C308–342 text for navigation, without the broadcast credits, readings or hypotheses. Windows spanning 0–104 at 0.5–4 fps with overlapping returns, notably 13.6–20.6 at 3, 28.75–33.25 at 5, 39.8–47.8 at 2, 59.5–67.5 at 3, 60–65 and 61–67 at 4, 92.8–95.2 at 4. The integrator checked 4.7–21 at 1, 28–33.8 at 3 and 61–65.4 at 4. C328 relies primarily on the first reader. First report `eb47b0209dcc8122243ca3b2c5db3b03ea8dfc99e64c37cc4dcc313c402cb0c2`, comparison `4d02089934b904c2289c661212055aa091f818ae54d0df5d4ac6f10abb8f429d`.
* **Projection.** A third fresh reader assessed 0–14 at 1 fps without texts, then examined the exchanges at 2.5–8 fps including 4.8–7.8 at 6, 7.55–9.8 at 8, 8.1–10.1 and 9.45–11.7 at 6. Overlap, a final 9.3–9.8 picture return and shorter sound checks separate the long answer from the possible catch. The integrator checked 3.55–11.55 at 1.5 and 7.55–10.05 at 4. First report `300f56d45e2a4c640d5f51ab5b3e91851bcf9ae5bb5fa2a0086e39a161b58838`, comparison `fc465836d321f8dc8110d795af71fa18d1542258006db0c6e7ef0bfb2fed3514`.

Two other readers challenged the proposals against Japanese excerpts before weighing the supplied observational evidence. They had text and reports, no fresh sound or picture claim. One tested the late S1E12 sequence and the all-Ren alternative and earlier speaker hypotheses. The other checked the remaining caption comparisons, retaining distinct offscreen, acoustic and label limits. Its objection about missing support for Sumire's C329 in that packet is answered only by the separate result review. Both advised against extending names beyond their local force. GPT 6.3 Astra by requested inheritance, high effort requested for these observations and reviews. Exact serving variants and effective effort unverified. The sole integrator checked the differences against the Japanese and the corresponding earlier records. All media, full texts and working reports stay private.

<a id="season-three-review"></a>

## Season 3 · Testing the two accounts of graduation

[GPT checkpoint before comparison](../03%20Season%20Checkpoints/LLS_SEASON3_FROZEN_CHECKPOINT.md) · [Season comparison and accepted changes](../03%20Season%20Checkpoints/LLS_SEASON3_GPT_AUDIT_RECONCILIATION_DELTA_V2_4.md) · [CR4438–4800](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_07.md#season-three-decisions) · [Independent checkpoint](../03%20Season%20Checkpoints/Independent%20AV%20V2.4/LLS_SEASON3_INDEPENDENT_AV_CHECKPOINT_V2_4.md)

### Evidence and order of reading

The season comparison uses the Japanese television episodes through S3E12. It starts from the twelve episode reconciliations at `aec4f8522e4b19a882c48e72271a66455f07b30d`, title tree `0e89653fb4a87d6af874c9d427a991b175b75fe1`. That edition contains two distinct kinds of reading. Episodes 01–08 have historical GPT accounts with audits. Episodes 09–12 have new GPT readings frozen before their respective comparisons. All twelve have already encountered their independent episode accounts through reconciliation. **The separation here is from the independent season interpretation.** The separate series retrospective and supplemental material stayed outside the comparison.

The controlled edition contained Japanese cue text, the episode addenda, State, Behavior, Voice, Relationships, Music, claim decisions and evidence entries for 01–12, plus the prior Season 2 reconciliation. The episode entries specify the pictures, clocks, listener reports and measurements behind each audiovisual proposition. A cue search cannot check a speaker’s timbre. A returned observation does not confer first-person hearing on a later reader. No one undertook a fresh continuous audiovisual season pass. The new season-specific checks used text, previously retained pictures and direct comparisons of existing measurement records. The additional earlier-episode listening work has its own [source and review record](#late-caption-reach).

The coordinator was the sole integrator, with repository and accepted episode context. The four working contributions had distinct functions. P, C and M were separate, bounded GPT contexts. Requested deployment by inheritance was GPT 6.3 Astra, with extra-high effort requested for P and C, high for M and the two later display reviewers. The surfaced identification was Codex based on GPT-6. Exact service model, variant and effort could not be independently confirmed. No configuration claim is evidence for an audio or image channel.

| Reader | Inputs before release and actual work | Limit and test that survived |
|---|---|---|
| Coordinator | Accepted episode accounts, prior exit tests, selected Japanese, claim and ledger returns. Ten tests fixed before integrating P, M and C. | Exposed to earlier work. Tested who could alter an assignment, what the absence of a founder actually cost, the difference between choosing and announcing, and which earlier predictions still lack an adverse case. |
| P · checkpoint_p | Access to accepted records from the start. All twelve addenda read through, including returns to clipped joins. Prior delta, final State, Behavior and Relationships, selected earlier entries and Japanese contexts across the season. | A season reading with inherited episode evidence. No blind source claim. The two answers to Kinako and the inability to find someone in the same room again became the opening and closing test. |
| M · checkpoint_m | Selected Japanese music, response and making passages in all twelve before accepted evidence. First observations sealed. Then all twelve Music sections with a return to the third, episode checks and selected decision, evidence and other ledger passages. | Text and existing observation records. Tested when a performance changes the listener’s options, who can initiate a creative choice, the timing of a response, the distinction between the in-story audience and the viewer. |
| C · checkpoint_c | Japanese dialogue across all twelve, omitting marked music lines, before accepted evidence. First observations sealed. Then prior tests, evidence, character and decision records, first challenge, followed by separate review of the three other inputs. | Text and attributed episode findings. Pressed the cases of imposed help, the cost of being a messenger and the occasion of a change in address. No automatic assignment of speaker, cause or listener by adjacency. |

On 15 December 2026 UTC the input manifest was sealed at 11:56, the contribution record at 12:09, the pre-comparison reading and its evidence at 12:26:01 and the release of the season witness at 12:26:28. These are the SHA-256 receipts. The checkpoint is published with its original wording, including the three reservations or errors corrected in CR4454, CR4784 and CR4530. The new judgments belong to the delta and the receiving ledgers.

| Record | SHA-256 |
|---|---|
| Controlled inputs | `e3851898af7502daf79b2f34b992471fedff3a9fdd5610f1b15e2f5d9594e365` |
| Coordinator’s ten tests | `f3c2450cb0d2ab32c48dd011409b2a135e2e6fcfb05f72f959f77d46dc5c7d29` |
| P season reading | `5b57df1386396a50c4fe49a695e2d629eadf21f12f5efe0cc0f18b07f4f7256e` |
| M text first | `64a583e7881ffddf6cafb41556f674ca5f0f6fbfd4cb1f66cd3c8545e641505a` |
| M music reading | `761090bd2c5e6ea13655129ca2f270cbe978e532b6e17518f4bc7c617bfd4244` |
| C text first | `ee2d3bfebae21d27163f2bd37164adbe9d0fe5f8b991ae1eb1c54154719f715b` |
| C first challenge | `aaef779a70b3545e0401bd7cc36cf32a3e52e09297c9cd43407581db7ebbfa68` |
| Contributions before cross-reading | `62b3c1c07f4036df3c7ad271d04712be345939b2228af25ea5718302a80d24a4` |
| C review of the candidates | `3edccff6b29cd4b3fe9e4be5e832ac768b3c302b783f191586f3691735f5bb8e` |
| Pre-comparison decisions | `62c57ef3c65bada8050b8588cdcf250bb4d6377daf1a8b6c2df9bb9a74dba6db` |
| GPT Season 3 reading, 62,843 bytes | `1c01ae9212d82a75a8143bb05fe1bbdf530337a660c34b1881d4a6af8caa8b8a` |
| Pre-comparison seal | `28a988b7edd5150d3bb896cc99b7c6a415efa0797a5b5869da7b248bae01a7b1` |
| Release for comparison | `96ed74d74121b63d72f0821f2949d62e2f3bfe7f260fb20ffbe6af353cf41e22` |

**What changed before the freeze.** The challenge put the promise to continue before the gate announcement and kept a real opportunity for Ren to offer an alternative to Shiki. It separated Tomari’s answer about a smile from a later request, restored the right of the two first-years to respond in different ways, distinguished the argument between Keke and Sumire from the fragment heard again at the bench and returned the decision about disagreement with Ren to Kinako. The changed support in the stretch, the order of the rehearsal and the proposed appointments, who can report news of a song, the two chains of hands and the redistribution in the last credit entered with episode evidence. The strongest surviving objection was the power to arrange a nominally free choice.

**Pending at release.** The missing words of the two private exchanges in 07, the relation between the playing and the recording in 08, the effect of the lesson on reused choreography in 09, authorship shares in 10, the place and personnel of the singing heard outdoors in 11 and the exact distribution of several short or blended parts in 12 were all withheld. In 12 this included E521, E523, the start of the listeners’ joining of hands at F1058, the prominent sound at E572 and access to the return from E574. Questions about measurement precision and wording differences retained their episode qualifications. None was counted as established in order to open the comparison.

### Independent account and cross-review

G here counts physical lines in the published independent Season 3 checkpoint, 253,002 bytes, `b0df37507d4e0728ccdc3f097441bbd03d9ff476f7065bd6f580c6936fc22483`. Lines 37–671 with final LF reproduce the declared 241,449 bytes, `67cf596c124d316422db5bfb799f692fc5690b136695e7e4dcf36690e26d3fbe`. The English material following that text was checked in its own right. The [first index](LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX.md) records the earlier independent principal d14bcb39 and critic 066712f8, inherited Neon with extra-high effort, earlier draft and checklist prefixes 48268484 and d55c3267, review 98f276d9 and reported separation before exchange. Its season inputs included the previous independent checkpoints alongside episode readings. Zero internal dissent in the earlier account is a fact about that report. It cannot close a disagreement with a source.

| Reader after release | G coverage | Proposed groups and review | SHA-256 of the proposed decisions |
|---|---|---|---|
| P | 51–215, 675–694, including the English formulations and previous tests | 124, challenged by M | `18b097d3e99bb0bc97e7aa01f92024647bae281ace79c1ba654a7844236f8405` |
| C | 216–385, 406–418, including voices, minor characters and changes of address | 101, challenged by M | `82fcfd6cb8cb227a28a1e249baa6e43421ce55864d6dd0d091f938ebca9fbcca` |
| M | 440–518, 539–542, including all twelve episodes, recurring endings and the sound rival | 87, challenged by C | `cf2ece2a7bf0973b1926a1172e1b11911eefaf25636333651e4fedf0d64f1a2d` |
| Coordinator | 1–50, 386–405, 419–439, 519–538, 543–674, including the wrapper, eleven relationships, rival and open groups, earlier review and audit claims | 54, challenged by C | `9f804d7a8a770690a30520293f34b25435f119376bdb558e089b3dbc76c7d5ec` |

The second review brief `542b8334fed91ae580468da9c7abe51132f2c820728201140a32b316a3cbbc3a` released the other proposals only after the respective comparison submissions. These were exposed critiques. M tested the P and C prose and 225 proposed groups, `075319d1d8505dbb6e07da2cb0f174e5f041434b1024a0b01fee72f1938dd547`. C tested the M material and the coordinator’s decisions, 141 groups, `f7e85c7748f9e89eb90ef9e3685a6827374c516d0bcf460135e72cd1361483bc`. The coordinator checked the proposals and objections against the episode and season evidence. One decision on the secretaryship absorbs two additional proposals and the school photograph absorbs a second. Thus 366 proposals yield **363 decisions**. Of these, 32 preserve, 76 strengthen, 183 revise, 36 downgrade, 27 reject and nine leave a specified issue open. The nineteen [earlier caption decisions](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_07.md#late-speaker-decisions) are separate.

* M’s challenge preserved the immediate consequence of Keke singing for people looking for her, the difference between a welcome and an apology, and the position of Keke’s hands in Ushiku. It corrected the chronology of naming, the school petition and the three jobs. For the public reply in 08, “can” is decisive. An obligation has fallen away. Keep the competition risk and the pressure of an audience in the same account. [CR4465,4470,4486–87,4495,4530,4626–27,4649]
* C’s challenge restored Aria’s suggestion and Kanon’s refusal before a later visit, the child’s reassurance and present Kanon’s probable lead, who knew about staying before the station conversation and where to find the challenge over allegiance. It distinguished the right shoulder after the concert, the two sides of Natsumi’s hand chain, the tank transition before the borrowed address, and the different steps in the picture and ribbon sequences. Keep guest identities, workplace names, private approval and future appointments at the level of actual evidence. [CR4466,4504,4511,4526,4604,4694,4712–15,4773–79,4797]
* The independent account makes a strong case for experience in office and for a large increase in subscribers. Both warranted specific checks after existing results were compared. The reaching hand after thanks, the voice count before nationals and the farewell order have sufficiently close episode checks already. Compare 09 D106 and CR3844, 11 CR4178, 12 CR4378–80. Returning to those records changes judgments without repeating the physical inspections.

### What needed another look

These were targeted returns after the comparison, with earlier season or episode coverage retained where sufficient. Newly seen pictures establish visible detail only. Timestamps are episode-local seconds. None of the season checks generated a new Gemini review.

**The lectern and an earlier office.** At 10 F1093, 1156.614, a hand covers part of an inverted sheet. I checked the visible secretary phrase and recommendation against E358–370, W14–15,27 and CR3997–98. This is a discrepancy between a page and the speech. The page alone cannot supply a missing clause in the audio. The point that exceeded those observations was historical. S2E08 corrected Japanese ASS E26–27, L51–52, from 37.85, has the chair name the student council secretary and Kinako respond. NHK E B14–15 after the −37.443 s adjustment spans 37.847–42.986. E29 identifies Nanami as treasurer, E35–39 supply reasons and E48 identifies Kanon as vice president. Compare CR1982 and Season 2 delta L108. The office was attested before the later speech. This corrects the exclusion of a previous post in 10 and GPT142, while retaining the two descriptions of accession, the missing text and the limits on inferring a deliberate departure. [CR4496,4602,4784]

**The room and the portrait.** The difference between a personal archive and a club decoration matters to G598. Compare 11 F659 and W85, CR4157–58 with the retained shelf details in S2E04. The best attribution is Mei. In a separate picture I checked directly, 12 F321 at 462.212, the objective 目指せ Liella! 三連覇 is at left. At right two beach figures partly occluded by a chair fit Sunny Passion. I leave the red grouping at left unidentified. In 12 F1087 at 1386.9, the portrait of eleven has Mei with a fist out on the viewer’s left, Margarete and Kinako forward, Kanon between the latter two in depth. The portrait is distinct from the much larger school picture. It permits a reading of three prominent younger members, without giving out posts or specifying an exact center. The last stride still changes who commands the picture. The retained picture check including F1093 is sealed under `c632797273d135b13718a5f89dd0933d5f0a450894cc658dfb6c5e1a7289b672`. [CR4537–38,4764,4771,4797]

**What the numbers count.** The episode records left a question about which fields to compare. Two layouts and a competing figure for plays made it unsafe simply to subtract the numbers in G609. I checked S2E06 F435 at 427.135 and S3E04 F995–996 at 1147.813 and 1148.668 with F1000 at 1156.874. Both headers label the figure チャンネル登録者数. The earlier page gives 3657人 with 50 on the item. The later one gives 6.78万人. The beret portrait, surviving name and smoothie and medley material support the same channel. This is strong evidence of substantial growth to a displayed approximation of 67,800. There is no observation here of a specific signup, the course or cause of growth, earnings or a change of heart by Tomari. [CR1710,1785,3145,4463,4613]

A new bounded visual reader, display_comparison, had only the question of comparability, selection and four images for this observation. The juxtaposition itself was a cue. No proposed number, candidate reading or earlier interpretation preceded the observation `8c7d917e15535fab0f90b020120f0602fd0a4df089d3d63eeba6c29bde84400c`. The separate critic check_pair then saw both readings, G597,604,609 and the relevant Japanese contexts. That exposed challenge `30fee9caa0a35bbbf3f5337ecd0222d63b90b715bb4d4bd12fb2a0c513b9d306` added no firsthand pictures or hearing. It supported the header comparison and opposed a grammatical census or motive for the jacket. The coordinator’s additional picture and text checks are sealed under `eacb51002e0410ed6a793db89117912e2850090b8925736a6a4002135f3e4572`.

**Ren’s earlier turns and choice of dress.** Direct text checks at S1E08 C324, L366, 18:49.02 and S2E07 E678, L696, 21:45.78 recover different constructions. Speaker confidence comes from CR0610 and the S2E07 reconciliation L110,133. The latter identification remains probable. Neither bare print nor a viewer’s impression of closeness changes the grammar. At S1E09 C60–61, L102–103 compare CR0712 on the chair’s proposal. The choice that permits a difference of dress cannot explain a particular navy jacket at graduation. See the [voice comparison](LLS_CHARACTER_VOICE_MODEL_LEDGER.md#season-three-answers).

<a id="season-three-crosswalk"></a>

### Review crosswalk for the independent account

Each line maps one of G594–615 to a decision below. The independent account reports adopting sixteen changes and retaining six confirmations. These are separate adjudications of their substance, including the implications of G619–631, the naming and exposure statements at G635–671 and the English restatement.

| G and review item | Current disposition and decisive check | CR |
|---|---|---|
| 594 · MAJOR-01 | Accept the correction to Kinako’s office on the earlier announcement. Page and delivery differ. Neither a complete script nor a change of mind at the microphone follows. | 3997–98,4602,4784 |
| 595 · MAJOR-02 | Restore the story question about the second-years. In 08 E347–363 they lead the eight’s answer. Giving direction, teaching and the idea for nationals add evidence for their contribution. Keep independent proficiency and the future six as harder tests. | 3702,4484,4505,4794 |
| 596 · MAJOR-03 | Separate a proposed internal +7 semitones from comparisons between versions. The independent 10 L185 gives .9043 for +3 and .9407 for +8. Preserve dependence on alignment, pooling and excerpt. The recorder material returns before the board material. | 4027,4029,4704,4799 |
| 597 · MAJOR-04 | うれしい can close a clause, いい歌 is a noun phrase, 知らない modifies はず and 大勢いる can end Ren’s thought while she retains わたくし. Margarete’s pointed 01 E27 for Kanon precedes narration about Chisato at 02 E12–13 in a recap beginning at E6. Keep G’s cue numbering separate. | 2547,2691,4559,4598,4626–27 |
| 598 · MAJOR-05 | Accept removal of the clubroom attribution at 11 F659. Prefer Mei on the shelf and lighting comparison. Keep 12 F321 separate. | 4157–58,4764,4789 |
| 599 · MAJOR-06 | Record the revisions to route notation as editorial history. A marker cannot show that a particular eye, ear or meter covered a whole passage. | 4438,4798 |
| 600 · MINOR-01 | Restore Kanon’s reach. Compare the eight’s aim, her role in organizing the stream and the force of her response to Margarete in 09. Margarete retains the decision about center. No emotional diagnosis from a frequency. | 2808,3832,4454,4542,4566 |
| 601 · MINOR-02 | Keep strain alongside trust. Nanami names the time cost and proposes a personal approach. Several people will help short of becoming president. Chisato learns the dance result before sharing it, Kanon tells her little about the cost of Vienna. See 10 E82–104,175–187 and 11 E241–249. | 3960,3971,4144,4546,4751–52,4780 |
| 602 · MINOR-03 | 11 F449 already shows success before F767. An audition result establishes no job. At 12 E389–393 the softer congratulation is over a wide view. Window levels cannot identify a synchronized whisper or isolate a public address system. | 4143–44,4367,4515,4528,4757 |
| 603 · MINOR-04 | 06 E245 exposed, sound rising by E246, Vienna over music at E249. Earlier 我 and a difference between Japanese and Mandarin qualify the new resolve. The later appeal leaves education open. | 3375,3404,3471,3476,4472,4688 |
| 604 · MINOR-05 | Keep Ren’s workplace 母 in 10 E92 and the later shift by audience. S1E09 gives institutional context for 12 F548. A personal reason remains open. | 0712,3887,4363,4596,4786 |
| 605 · MINOR-06 | Separate the earlier hair change, ceremonial flowers and tubes, bags and the gifted neck ribbon. In 08 heed the exposed advice, Kinako’s model, the notes by the tank near 676.84 and only then Shiki’s 姉者 at E225. | 3686–87,4376,4694,4743 |
| 606 · MINOR-07 | The mother offers cake in 04 E231–236. The overlapping rebuke around 603 s has no secure speaker. In 08 F1285–86 preserve the printed grouping of eight and three under one artist. | 3058,3064,3719,4766,4800 |
| 607 · ADDITION-01 | Keke’s fantasy divides the team name between her imagined interlocutors. Compare 03 E107–126, likely Kanon lead in 06 E272 and her explicit use in 07 E411–414. Tomari denies dislike. Leave ordinary self-naming by the two open. | 2958,3406–07,3603,4457,4772 |
| 608 · ADDITION-02 | Keep uneven knowledge. Chisato supplies a reason for delay at 10 E308–312. A secret from a friend, care not to distract her and an unseen adjudication are different relations. | 3988,4501,4782 |
| 609 · ADDITION-03 | 03 E554–558 gives Tomari’s report of hearing about a very early purchase, with no sales record. Accept the increase in displayed subscribers on the four pictures above. | 2911,4463,4613,4674 |
| 610 · CONFIRMATION-01 | Accept the published structure and scope as recorded. The longer list of inputs in the body matters. Keep provenance distinct from authority. | 4438,4798 |
| 611 · CONFIRMATION-02 | Trace the named previous tests individually. Preserve the order of the promise and result, the distinction between consideration and the newer offer, and unresolved earlier identities. See the delta’s earlier-question table. | 4441,4544–56,4792–93 |
| 612 · CONFIRMATION-03 | The eight solo and duet endings through Tokyo cover each singer once. Including trio and eight changes that count. All eleven follow nationals. The beat often precedes the classroom by about 8½ seconds. Shared sound can start earlier. The final gift has a different ending. | 4022,4720,4725–29 |
| 613 · CONFIRMATION-04 | Revise the ceiling. 05 Music 08 has an M3 consequence for the search, M2 for what the performance shows about Keke’s prospects. Keep 07 distinct. In 12 retain one event with a five-person gift and an expanded return, with a visible answer from the six before the change in voices. | 4470,4477,4533–35,4663,4681,4720–23 |
| 614 · CONFIRMATION-05 | Retain particular observations with their limits. The wording in 06 differs, purple emerges under blue in 08, both gloves belong to Kinako in 10, F38 locates a gate in 11 and the two rain passages differ. At graduation keep ribbon, school picture of about two dozen, later portrait of eleven and eleven empty views on the stated counting convention. | 3375,3705,4014,4163,4181,4743,4746,4755,4797 |
| 615 · CONFIRMATION-06 | Retain all eight rival questions. Correct Mao’s response, the challenge preceding the chart, the unearned first-hand reading of the early loss and the limits on the agency plan. The delta tests both sides of each question. | 4765,4774–83 |

### Where the independent summary and the episode checks part company

* **G622–624.** The full-span A-major fit in *Special Color* survives more than one test. Keep .9374 and the .7378 phone comparison with the earlier independent conditions. The 1196–1284 s checks in 03 CR3023 give .93657 on the MP3 and .89480 on the original mid signal. A pooled fit cannot diagnose the exact error in an earlier estimate. The question about the four belongs with the story. On the roof in 07 the extra WEBRip B246 at −1.620 s gives the same unlabeled 770.140–772.540 interval. Neither Kinako nor Natsumi can be certified on that basis. [CR3586,4790,4794,4799]
* **G625–626.** In 09 the 1.43 s transition does not time a redesign discussion. Compare the independent episode L169–170 with W54–55, CR3837–40,3847. A 1.145 s run of paired zeros occurs inside black. Footfalls and faint sounds elsewhere matter. In 10 the independent episode L151,156,218,376 distinguishes 1202.71479–1206.60785 before the stage from 1414.25523–1416.37333 after the ending. The 2.118 s stretch cannot be an inner part of the 3.893 s one. Compare original floating-point results of about 2.710 and 1.855 s in that order. In 11 the relative change across the rain survives changes of bandwidth better than the absolute centroid. At 12 W73 a very low floor still leaves signal. [CR4001,4024,4181,4392,4795–96]
* **G627,631 and the closing summaries.** Retain the reported hearing of は in 12 and cite を at E521 with the two texts and later hearing. Keep Sumire probable at E523. The neighboring speech’s chronology concerns the object of 見てきました. Retain what Kinako could have seen. The joined hands are there by F1058. Several mouths and one prominent sound at E572 do not name every singer. The return supplies no corresponding evidence that the six hear these new parts from across the field. [CR4371,4385–86,4397–98,4404–08,4783,4791]

The checks close the season at the strength of the observations above. Disputed readings remain visible where they change a claim. No remaining accepted season inference requires the missing words, isolated performances, private procedures or subsequent events. The [music ledger](LLS_MUSICAL_DRAMATURGY_LEDGER_VOLUME_02.md#season-three-listeners) preserves the episode-level differences in what a number can accomplish.

## Phase A · Source checks for the television edition<a id="tv-source-returns"></a>

The same Japanese television sources through S3E12. This part of the index distinguishes a new inspection from the reuse of one. T and I identify the research files where the returns were recorded. Those files preserve the evidence and the decisions then proposed. For the disposition in this edition use the claim rows below. An event number is local to its track and counting convention. C and E below refer to file order on the corrected Japanese track unless a different convention is stated. F is a bundle manifest frame, with the program clock in seconds. Sampling a face can test competing speaker assignments. A cutaway can show the listener.

### Returns already made in production

The integrator knew the prior analyses (`blind_order_achieved: false`). Questions 01, 02, 03, 06 and 07 also had a separate observer before release of the disputed claims. These use Japanese text, stills and separate listening. Where applicable, native or reduced samples of a locked video supplement the retained stills. These are TEXT, STILL_IMAGE and BUNDLE_MEDIATED checks with additional access as indicated in the records. They neither amount to continuous playback nor establish frame-precise synchrony. The table links the actual inspections and boundaries.

| Passage | What the check can distinguish | Limit |
|---|---|---|
| [LLS-A-TV-S1E06-Q01](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/c619bf35bb91f06fc2050fc8719ac144734b3630/series/love-live-superstar/05%20Specialist%20Synthesis/TV%20reading/LLS_ACCEPTANCE.md?plain=1#L1307) · C282–284, 954.33–961.42 | A host, probably Mao, expresses surprise. Sumire mentions one night. Keke promises a further improvement. Japanese stream 2 and the face samples distinguish successive turns. S1E05 C107–108 helps identify the host. | Withhold exact addressee, duration of work and sole credit. |
| [LLS-A-TV-S3E05-Q02](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/c619bf35bb91f06fc2050fc8719ac144734b3630/series/love-live-superstar/05%20Specialist%20Synthesis/TV%20reading/LLS_ACCEPTANCE.md?plain=1#L1330) · E305–311, 592.86–604.08 | Margarete carries the suggestion through the proposal to improve. Kanon begins to reply. Compare E296–304 and E336–343. | A plural pronoun alone cannot give Tomari a speaking part. Use CR3241 separately for the day in question. |
| [LLS-A-TV-S1E05-Q03](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/c619bf35bb91f06fc2050fc8719ac144734b3630/series/love-live-superstar/05%20Specialist%20Synthesis/TV%20reading/LLS_ACCEPTANCE.md?plain=1#L1814) · C153–158 | Keke proposes the practice place. Sumire agrees. The picture of Sumire at F499 falls between clauses. | Who took the visitors there and who could authorize the use of the site remain open. |
| [Q04 · A-T-S1E08-01](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/c619bf35bb91f06fc2050fc8719ac144734b3630/series/love-live-superstar/05%20Specialist%20Synthesis/TV%20reading/LLS_ACCEPTANCE.md?plain=1#L1816) · C001–028 | Ren reports an invitation to live abroad together and says she declined, C013–014. Text only. | The report does not establish every intention of the father. |
| [Q05 · A-T-S1E08-02](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/c619bf35bb91f06fc2050fc8719ac144734b3630/series/love-live-superstar/05%20Specialist%20Synthesis/TV%20reading/LLS_ACCEPTANCE.md?plain=1#L1816) · C241–270 | The printed time for C259 ends at 14:29.30. C260 begins at 14:32.55. Distinguish the reading from Kanon’s application of it to the courses. | Text only. The image near 14:31 comes from the earlier inspection. |
| [Q06 · LLS-A-TV-S2E12-Q06](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/c619bf35bb91f06fc2050fc8719ac144734b3630/series/love-live-superstar/05%20Specialist%20Synthesis/TV%20reading/LLS_ACCEPTANCE.md?plain=1#L4142) · E175–183, E188–199 | The retort at E195 is very likely Kanon’s. Compare Aria’s identified voice and the changing mouth outlines on Kanon. Aria is there for that exchange. | A daughter’s form of address alone cannot select a speaker. Aria’s presence at E274–275 remains uncertain. |
| [LLS-A-TV-S3E06-Q07](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/c619bf35bb91f06fc2050fc8719ac144734b3630/series/love-live-superstar/05%20Specialist%20Synthesis/TV%20reading/LLS_ACCEPTANCE.md?plain=1#L1839) · E225–237 | Margarete and Tomari remain with Mengmeng. Kanon has left the sampled field by 905.000. At 905.446, F874, the scene is different. | Uncertain second caller, who heard what and who may have followed. |
| [Q08 · A-T-S2E09-01](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/c619bf35bb91f06fc2050fc8719ac144734b3630/series/love-live-superstar/05%20Specialist%20Synthesis/TV%20reading/LLS_ACCEPTANCE.md?plain=1#L1822) · E414–421 | Text and seven stills distinguish Kanon’s yellow wristband and Keke’s purple one. Compare F844–845 with F847–849 and F852–853. | No continuous path or proof of a threat. |

Further checks on the written Japanese distinguish an unassigned objection from Kinako’s argument ([A-T-S2E06-01](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/c619bf35bb91f06fc2050fc8719ac144734b3630/series/love-live-superstar/05%20Specialist%20Synthesis/TV%20reading/LLS_ACCEPTANCE.md?plain=1#L1577), E36–58), Tomari’s question from Margarete’s hypothetical refusal ([A-T-S3E11-01](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/c619bf35bb91f06fc2050fc8719ac144734b3630/series/love-live-superstar/05%20Specialist%20Synthesis/TV%20reading/LLS_ACCEPTANCE.md?plain=1#L1583), E260–265) and Mei’s protest from Shiki’s answer ([A-T-S3E12-01](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/c619bf35bb91f06fc2050fc8719ac144734b3630/series/love-live-superstar/05%20Specialist%20Synthesis/TV%20reading/LLS_ACCEPTANCE.md?plain=1#L1587), E198–222). The reports supply any claim beyond the written text.

At S3E08 the petition cover has separate majority statements for each year. [A-I-S3E08-01](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/b34c7792550de57765759706f3d1bdd27f5918bb/series/love-live-superstar/05%20Specialist%20Synthesis/Independent%20AV%20V2.4/LLS_ACCEPTANCE.md?plain=1#L1443) and [A-T-S3E08-01](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/c619bf35bb91f06fc2050fc8719ac144734b3630/series/love-live-superstar/05%20Specialist%20Synthesis/TV%20reading/LLS_ACCEPTANCE.md?plain=1#L1556) both use F1150 at 1258.924, one and the same picture. T also includes F1154. No vote totals. At S3E09 [A-I-S3E09-01](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/blob/b34c7792550de57765759706f3d1bdd27f5918bb/series/love-live-superstar/05%20Specialist%20Synthesis/Independent%20AV%20V2.4/LLS_ACCEPTANCE.md?plain=1#L1499) distinguishes the spoken criticisms, Kanon’s condition and the view of the chart. Compare the corrected Japanese SRT 0268–0290 with F690 and F695. It cannot date the drawing itself or Kanon’s first knowledge of it.

### A-C-S2E12-01 · Before Mao speaks of the distance<a id="source-a-c-s2e12-01"></a>

Rechecked the order for CR2318 and CR2371, the S2E12 reconciliation at line 96, Relationships at line 2628 and Music II at line 1833. The order matters for identifying what Yuna responds to. The integrator checked E438–452 in the corrected ASS, native F822, F825 and F826 and heard the Japanese audio separately from 988 to 1003 seconds on 22 December 2026. Prior exposure as above. The captions place the short exclamation, Yuna’s offer and the thanks together at 990.01–993.21, then the remark on distance at 993.21–996.51. A higher voice offers, a lower one thanks and speaks of the stage, the higher one teases and calls for support. E442–443 identify the first pair of voices. The assignments of thanks, distance, teasing and support also depend on context.

Yuna stands with two lights at 990.281. Mao is sitting with her hands together. On 26 December 2026 the integrator revisited the native F822 still after the question about posture arose in review. The file matches the member at 00:16:30.281 in the locked episode archive byte for byte (SHA-256 of the image · cf07b5f94a96d313de3e41d05c2e392f146d0a2ee54c5aa33a816b5037714c43). The picture confirms the contrast in posture. The other observations here use the earlier inspection. At 992.700 and again at 993.210 each holds one. Taken together these place the offer and thanks before the remark. Yuna’s declaration that she’ll cheer comes after it. That can be heard as an invitation. The spare could simply be part of a plan to cheer together. The sequence gives no reason to assume Yuna already knew what Mao would say. No contact frame, private intention, measurement of vocal identity or new musical finding is claimed.

<details>
<summary>A-C-S2E12-01 · source identity</summary>

TEXT, STILL_IMAGE, BUNDLE_MEDIATED. Separate audio from the Japanese stream 1 mix, ordinary playback, mono 16 kHz. The locked BD bundle matched the recorded size and modification stamp. Its SHA-256 is from the earlier full check. The other digests identify the material in this return.

| Evidence | SHA-256 |
|---|---|
| Bundle | `19a40e30f02f8d4a704992f88e6c607171e533eba1b8654ae8f29c7684f09609` |
| Japanese ASS | `e370d960ac6da4819ae46dd9aa8e32accc0873fff6b2794a98863c8b1903350e` |
| F822 | `cf07b5f94a96d313de3e41d05c2e392f146d0a2ee54c5aa33a816b5037714c43` |
| F825 | `26c0d756e6382caef6e8bf319126fb596040ae150ea6f21ef4ae1318b6182ebe` |
| F826 | `5cee3497a8f2678a472023ea37bc3bba3533107c04eafe9d34a2c2ef4d019298` |
| MP3 | `4f8d4c0619719efd43eab45a8df14c5fa740e32f6ae41d07cdae7198da4151c9` |
| Listening copy | `6785eddad75ca8c14788f5f6ecbb6f86c836c68966d0a5c145e14b3819e1debe` |

</details>

### A-C-S2E03-01 · Yuna’s first guess<a id="source-a-c-s2e03-01"></a>

At S2E03 D166 the Japanese caption attributes the question to Yuna. The critical term in 恋の話？ (“A question about romance?”) is audible as *koi*. The written character alone could also represent Ren’s name. The intervening higher voice asks about love, and Kanon denies that suggestion and names Liella! as her subject (D165–168). This supports the light reading of Yuna’s question in her portrait and the full-series essay. It gives no grounds for an inference about Kanon’s romantic interests.

<details>
<summary>A-C-S2E03-01 · source identity and limits</summary>

The integrator inspected D163–173 in the corrected Japanese ASS by file order and separately heard 289–297 seconds from the Japanese program mix on 26 December 2026, 03:58 UTC for playback. TEXT, BUNDLE_MEDIATED, separate audio, ordinary speed, mono 16 kHz from the complete Japanese MP3 for source stream 1. The caption interval for D166 starts at 04:51.02. The same interval includes Kanon’s answer. No new picture, speaker identification by acoustic measurement, isolated track or exact synchronization. The reader knew both possible readings and the earlier interpretation (`blind_order_achieved: false`). The locked bundle matched its size and modification stamp. The bundle digest is from the prior full check, the others from this return.

| Evidence | SHA-256 |
|---|---|
| Bundle | `ffaf60a6d1ec7765b5c30e8436d648ff9c78c2503e30321ce13e6c84336cc26e` |
| Japanese ASS | `3159d10e9c9b8f921f1220b43cc182da77d94bcea02d76d55d18e59eb826bc7b` |
| MP3 | `8061bfa2d86bee0f9e92b2024e659d7e99be72a836d1218f02faea047dcd904d` |
| Listening copy | `47386cf0132c8cd652c224f2f0e737af868a35e9b028b4329e45d9efad3e3961` |

</details>

### A-C-S1E06-01 · The place on the phone<a id="source-a-c-s1e06-01"></a>

On 22 December 2026 the integrator checked the phone in native F542 at 617.534 against C181–194 and C362–364 in the corrected Japanese ASS. The specific question was what the print can establish about Chisato's part. Prior exposure to both studies, TEXT, STILL_IMAGE and BUNDLE_MEDIATED. Readable title 常夏☆サンシャイン (“Endless Summer Sunshine”). The first line looks pink, the second tan-orange. The third changes color within the line. A parenthesis and more pink and tan-orange words follow. The lower text is partly obscured. No legend or singer names visible. Chisato’s appraisal and the later match in wording secure an early connection. They give no way to settle the vocal question. CR0392 and CR0409 stand. No renewed listening or motion claim. See CR4801.

The locked Japanese BD bundle matched the earlier file information. Its prior SHA-256 is `e6e1d53f5f6cdd7a1a522572cce709b7651d0f24c221d23ed32c9b6a55bd076a`. ASS `1e1dc5a5e04af5f593236b57f137f1a5f5c7f9b09b70be7ad4eb1a6c755b74ec`. F542 `5bc69433c333d5d859d00ebdfa91ebf69371548301b912891edccf5439748d04`.

### What changed at the island demonstration

LLS-A-TV-S1E06-Q01 · CR4804, CR4805. Use the production return above for the three turns. Where the two exclamations beginning with こんな (“such”) have been combined under Sunny Passion, restore the change to Sumire at C283. Where Keke has been made the witness to a night’s labor, separate her answer at C284. The direct review of C280–287 for this edition confirms the wording. The speaker decision rests on the reported Japanese audio and the samples in that earlier check. This is its application to CR0398, the S1E06 reconciliation L106, and the cumulative histories.

### A-C-S2E12-01 · Consequence for the two competitors

CR4807 governs the order wherever the encounter is compressed. By the beginning of the caption about distance (E445), Mao already has the light in the checked pictures. CR4808 distinguishes Yuna’s spoken intention from the interpretation of it as an invitation. The earlier review at T REVIEW L176,192,1745,3462,3557 and I’s individual Yuna model R07 each give reasons for caution. The new check above tests the precise order against the actual distribution in the three stills.

### LLS-A-TV-S1E06-Q09 · The answer to Keke

**REQUIRED · Individual attribution and visible participation · ANCHORED at line and picture level.** See [Q09 and the inspection record](../07%20Audits%20and%20Manifests/LLS_ACCEPTANCE.md#q09) for coverage, the independent freeze, prior exposure, section IDs, tests and SHA-256. S1E06 950–973, C279–288. Four people identifiable. F825 and F829 distinguish Keke’s phone from Sumire’s contact with an oval. The voice after ザ・チャラ　デス (“we’re square”) and the sampled contrast within C288 identify Sumire. Her answer does not name the creditor or secure agreement. CR4809 governs the entry at Music L189. CR4810 extends the account in CR0398 to the reply. The earlier, more detailed Q01 controls C282–284.

### LLS-A-TV-S3E12-Q10 · Reports in the gym

**REQUIRED · Speaker and force of the report · ANCHORED at line level.** [Q10 and the inspection record](../07%20Audits%20and%20Manifests/LLS_ACCEPTANCE.md#q10) give the coverage, independent freeze, exposures, observation IDs and SHA-256. S3E12 E288–291, 592.79–605.70, context 586–611. Ren’s report of permission, Sumire’s account of likely involvement in running Yuigaoka from spring and Ren’s stated purpose in studying are separately attributable. Compare the two voices with F390–391, F393 and interior samples. Treat the caption edge at the end of E291 cautiously. CR4812 adds a name to the peer report in CR4356. No office follows.

### A-C-S3E06-01 · Time for tea<a id="source-a-c-s3e06-01"></a>

**S3E06 · Targeted identity check · CR4815.** Post-exposure still inspection by the integrator on 22 December 2026. BUNDLE_MEDIATED, STILL_IMAGE. Japanese television bundle c89dc2d46214f021aafb508054147a930e3017687877b6669d9dc3d14d956e30. Size and unaltered modification stamp against the earlier full hash. Native files at F82, F84, F86–88 (49.549–56.744 s) and F383, F385, F393, F421 (359.818–396 s). Key comparison, time and SHA-256 follow.

| Image | Seconds | SHA-256 |
|---|---|---|
| F84 | 51.551 | ea7922e97be72f68fcf6155f3561b2b5949ec24f7ebab284ac863fbb43b00eb5 |
| F87 | 56.062 | 74e43d59c56f5b0a0d68c6c4f93f9c132ea2dc82f292a6080755b934cff714a7 |
| F383 | 359.818 | 362b54c7b9071deffe03f9bf28855f0c211eecefccb22067ed3a1f965584bb92 |
| F393 | 370.000 | 607dbe323e6963239f62bddacf3966dfe6ec2ad267b818945045c78583293fdd |
| F421 | 396.000 | 1440ffd748f87cb96e5fa31c01875c5a35fb372519f0123b28f0b0623f6e5bd1 |

Keep two encounters. The pupil’s profile, fringe and high ties in dark violet hair agree across them. The reverse at F87 adds the orange of the fastening seen again at F383 and F393. Less rests on school colors or bag. F393 has a drink each, F421 has the companion bent down with two. Also seen from the other side at F397 (374 s). Strong visual match with room for reuse of design. No name, continuous route, new voice comparison or dating of the visits. For what they say, what happens to the cup and what comes back on the soundtrack use CR3379, CR3382, CR3427 and CR3467. The result for qualification is the same even if there were two different pupils.

### LLS-A-TV-S2E07-Q11 · The café

**REQUIRED · Audible or absent · ANCHORED as a sound.** CR4824. [Q11 and receipts](../07%20Audits%20and%20Manifests/LLS_ACCEPTANCE.md#q11) give the checks, controls, independent observation order and hashes. E0094 at 185.96–188.76. Phrased humming in Japanese stream 1 survives the intervening clatter. F209–215 give no clear source. Keep CR1886 on attribution. Alongside this check, a text search of the eight Japanese tracks cited in I Retro L160 found written indications at S2E02 E0183, S2E04 E0205 and S2E07 E0094. The terms and the limits on this test are given with CR4825.

### LLS-A-TV-S3E06-Q12 · The companion in the street

**REQUIRED · Identity · ANCHORED for the design.** Compare [Q12 and receipts](../07%20Audits%20and%20Manifests/LLS_ACCEPTANCE.md#q12) with A-C-S3E06-01. The separate reviewer also favors a recurring pupil, especially comparing F84, F87 to F383, F393, F397 and F421. The early eye color is weak corroboration. Keep the name and continuity of time open. Preserve both encounters under the stronger and weaker readings. See CR4815.

### S2E07 · A recollection with two levels of speech

CR4846. Q13 in the Phase A inspection record gives the Japanese text and audio route and the set of sixteen stills with their identities. Use E265–278 for the earlier return of Ren’s narration and E286–299 for the message from her father and the arrival of games. At 553.09–555.86 s E292–293 and E294 share a time interval. F510 catches a presenter smiling, F513 another device and F516–517 the open mouth of the recipient. The audible overlay is stronger evidence for two levels of telling than the position of the caption break. Keep the individual assignments qualified. The check preserves the narrower statement of motive in CR1897 and limits how to use CR2484. It supplies no continuous or isolated voice track.

### LLS-A-TV-S2E06-Q14 · Two returns of a first refrain

**REQUIRED · Specific sound and timing · ANCHORED for the match.** CR4849 and CR4850. S1E12, S2E01 and S2E06. The Japanese program mixes give two sustained correspondences near the first statement of the refrain of *Starlight Prologue*. In S2E06 a faint match to later material survives during the spoken question about aims, even after the music becomes hard to hear. [Q14, listening, measurements and hashes](../07%20Audits%20and%20Manifests/LLS_ACCEPTANCE.md#q14). Preserve CR1613, CR1616, CR1700 and CR1817 for the limits on source and for the alternative hearings.

### LLS-A-TV-S3E07-Q15 · A count on a display

**REQUIRED · Location · ANCHORED for the count.** CR4851. F949 at 1101.809 s. Nine figures at the second display. The group identification depends on the conversation before it. [Q15, pictures examined and evidence identities](../07%20Audits%20and%20Manifests/LLS_ACCEPTANCE.md#q15). Keep the separate sound findings in CR3595 and CR3596.

### The spectator, the speaker and the tower

- CR4855. Q16, S3E11 F940, E310–311, design comparison back to S3E10 F439 and S2E07 F510.
- CR4856. Q17, S2E05 D463–468, heard turns and still samples in the discussion before the earlier check of the replies.
- CR4857. Q18, S1E09 C295–306 and the pictures of the desk, room and bed, including the successive poses beyond the desk.

### Two empty seats

CR4858 · S2E04 · F1007–1011 and F1065. Mei stands to object. CR4859 · S3E06 · F881–895. A low, wide view clarifies the distance between Keke and Kanon. The disagreements concern new accounts of the body in these scenes. The earlier readings had already settled the name of the speaker in the first and the order of the questions in the second.

<details>
<summary>Checks on posture · samples, access and SHA-256</summary>

A-C-S2E04-01 and A-C-S3E06-02 · Who is on the bench?<a id="source-a-c-s2e04-01"></a><a id="source-a-c-s3e06-02"></a>

22 December 2026, 09:24 UTC. Integrator, targeted corroboration of existing descriptions during comparison. TEXT, STILL_IMAGE and BUNDLE_MEDIATED. Five native images consulted after the two accounts, blind_order_achieved: false. Checked bundle metadata against prior full hashes and image bytes against the members. No replay of sound or continuous motion. No estimate of eye line, no synchronization or first instant of standing. Clocks in seconds. IDs and hashes below in viewing order.

* S2E04 Japanese television BD a503fa4cde9fa884dbda329f9934d5afa6a3454f558cdfd76e2e5a69e9b9653d. F1007 1081.122, Mei sitting forward with her head down and Kanon on the steps. F1009 1082.498, much more upright, head turned. F1011 1085.660, standing in front of the bench, arm bent, fist to her side, mouth open. F1065 1149.023, Kanon smiling, the two upright and facing, hands meet at the lower edge where part of the contact is cropped. Use I S2E04 L179–181 for the sudden rise on being addressed, remaining up and taking the two hands, CR1351, CR1357 and CR2383 for the substance. A seated conversation would lose Mei's answer in the body and the interval before Kanon reaches her.
* F1007 6568e59f303591f8124caa276e935b9a341f0012177e68effb8ca250083d2a6d, F1009 f0460cd99812c5bde29d17ac190a49366679b90ce87b21323de5c7a95b3e4256, F1011 1b09507c85ddcc1fb7990e5eabddecf8ae76b7e68cd204e5d17b460072a3b737, F1065 1b66062b679daef6081410dcc9227f0707ff503f7040a0e160630a90b18c92d4.
* S3E06 Japanese television BD c89dc2d46214f021aafb508054147a930e3017687877b6669d9dc3d14d956e30. F895 942.114, 525f27bcea8c58056b057fb3023c4b7a449ee8781272c19de9632ef548627cda. Low view, bare bench on left. Keke standing there with head inclined, hands closed at her sides, Kanon standing apart on the right. Distinguish Keke alone earlier, these two face to face and the later embrace. I S3E06 L198–200, E233–250 and CR3401–3404. No inference about what Kanon might have heard before reaching Keke.

A-C-S3E06-02 · Further check at E241

22 December 2026, 09:27–09:28 UTC, same integrator, source and access as above. Direct Japanese SRT E233–247, SHA-256 274dedbadd1941f3bc5a763453b7ea15cf875b8c46c489920b2c1f2865a2b490. The accusation is printed at E241, 931.469–933.805. At F881 Kanon runs toward the camera with Keke's back in the foreground. At F882 Keke appears upright. F883–884 favor Kanon catching her breath below the level of Keke’s head and looking up. F887 frames Keke facing her. F890 shows Kanon and F891 Keke with eyes shut. Her body below the waist is out of view in these samples. A standing exchange already by E241 is likely (I M-KEKE L303). Give F895, under E244 by the printed clock, as the direct check on both positions. The captions support the order of the challenge, protest, expectation of understanding and returned question. No claim of audible or picture synchrony.

| Picture | Seconds | SHA-256 |
|---|---|---|
| F882 | 918.59 | 9784d9d9b0a24106558ffca9a15be3fc37b8c6adfc8bef249c84e218d6f33584 |
| F887 | 926.217 | dd82ccba2031b51562001c450b9cdc8dd2744448faee1cf5b7bf91db9e25f183 |
| F890 | 931.222 | cf4431f41085d620efb5db302fdcc49abbc20fb1d62585fbc498400a08ac9259 |
| F891 | 933.805 | e9483643ae1878f8cb79009a2cc7cd31f272d19cc4008dd2ed05d6121923ee46 |
| F881 | 916.771 | 3da41ba93d158be88f1b394bf2e14a809b071ceca1fdd7342d9727ca970055a1 |
| F883 | 920.128 | 2f7f642cd9003cf40a665247f44e273f9a3e503f948e3077aaa7d31afd26a9ad |
| F884 | 921.293 | aec4f6b780f9958e53ca952189042e5392471a1bd8f1ab720f4dd7eae6896f9e |

</details>

### The tiara across Sumire’s face

CR4860 · S1E10 Q19. F1287 with the ornament still high, F1290 with its reverse facing the camera. The gap matters. On the way up Sumire’s gloves are empty. On the way down the flower gets in the way. P35–40 show her looking down. Her lips are hidden. At P41–43 the rounded mouth is clear. Sumire’s eyes close during the reach, open again by P26 and stay open at P35–40. At P44–46 they close again with the flower already down. This gives a positive correction to one account at I S1E10 L203 and preserves the open question of contact in CR0763. See the inspection record for picture times, controls and receipts.

### Q20 · The bag and the applause

LLS-A-TV-S1E09-Q20 checks the doorway, the plate and the open loop (F1041–1048 and F1064, F1066, CR4867, CR4868). LLS-A-TV-S3E12-Q20 distinguishes applause from the later hand at the eye and corrects the description of the adjacent man’s posture (F45, F51, F574 and pictures on either side, CR4869, CR4870). See the acceptance record for both sequences, control pictures and the native detail that resolved a disagreement about the man’s hands. STILL_IMAGE, BUNDLE_MEDIATED. No sound, continuous viewing or claim to exact synchronization. Keep CR0713 and CR4369 on the absent transfer and open identity.

### How much fits in a single view?

CR4896 · S2E01–02. Two neighboring seats, a room seen from opposite ends. CR4897 · S2E04. The place Mei can see a friend occupying before the steps begin. CR4898 · S2E07. The difference between a place to sit and a place to watch. CR4899 · S3E03. Additional pictures strengthen the case for identifying the voice.

<details>
<summary>Four checks on Mei, Shiki and Keke · samples, access and SHA-256</summary>

A-C-S2E02-01, A-C-S2E04-02 and A-C-S2E07-01 · Which seat?<a id="source-a-c-s2e02-01"></a><a id="source-a-c-s2e04-02"></a><a id="source-a-c-s2e07-01"></a>

22 December 2026, 11:13–11:18 UTC. Integrator, Japanese television BD. Targeted check of competing descriptions after reading both (blind_order_achieved: false). TEXT, STILL_IMAGE, BUNDLE_MEDIATED. Thirteen full-size stills from four verified bundles. Position within the image observed, identity by costume and hair at high confidence. No sound, movement, continuous view or synchronization test. No claim about a change of seats.

**In class.** S2E01 F681 shows Mei to the left of Shiki in the image against the board with papers at the back of the room. F903 puts Mei facing Kinako by the windows. F907 isolates Shiki near the back, with a desk between her and the door. Neither single supplies the whole arrangement. S2E02 F565 helps with the window side. F586 has Mei and Shiki against different parts of the back wall. Use the wide view from the front at F604 and the overhead view from behind at F616 together. The last row puts Mei by the corridor door, Shiki one place farther in. Kinako approaches Mei’s desk. Natsumi is over by the windows. Reversing the camera changes left and right. The door stays on Mei’s side of the pair. S2E04 F77 is compatible from the side, less decisive alone. Sitting at adjoining desks in early views reveals little about how the two see their friendship.

**At practice.** S2E04 F458 has Shiki and Keke seated facing each other, stretching. At F505 Kanon and Chisato flank Shiki. Count the seven in the reverse views F513–514. From the left the order is Keke, Ren, Chisato, Shiki, Kanon, Kinako and Sumire. At F514 Mei lies across the threshold. Fourth of seven gives a precise sense to Shiki’s position in the trial. The place carries neither a promise to stay nor a formal center assignment.

**At Ren’s.** S2E07 F1085 puts Natsumi in a purple chair, Ren and Keke together on the green sofa, Kanon in a chair on the other side. Four people hold controllers. Behind them Mei and Shiki are upright next to each other. Their legs are obscured. Sumire leans on the back, Chisato and Kinako are upright at the right. This view gives Shiki a good place to see the game. It gives her neither a seat beside Mei on the sofa nor a turn with a controller.

S2E01 · Bundle SHA-256 fb01f64b67234a59d860e32bbda2101ef717f6aa8b9dce744e44dbb690ec4199

S2E02 · Bundle SHA-256 ba05d45d79d6b6d5bbc16441a80aef66054439f6eaf5fc8bb688f49699871d74

S2E04 · Bundle SHA-256 a503fa4cde9fa884dbda329f9934d5afa6a3454f558cdfd76e2e5a69e9b9653d

S2E07 · Bundle SHA-256 13ed4318d43eae64006d647b0a00343b4ba7cafc3882a02f818cae22951753ac

| Episode | Picture | Seconds | SHA-256 |
|---|---|---|---|
| S2E01 | F681 | 762.000 | 172225ad2392628adfedf53f66e1906bcaa3e3c7bc8254c164ddab86c6a4f59d |
| S2E01 | F903 | 1008.007 | a1d74eb9d79bb66c1ef11f504b2a3a85daa32504f0651830afcd9beb6586a5a1 |
| S2E01 | F907 | 1016.940 | 0425b9feed78f4f382442470ef4355f91e45b4408cbc0b92467fe1fc0a1b80a9 |
| S2E02 | F565 | 560.000 | 9d666940a425e1f1621d8608d6dbb69cffc1b520800059b7946c06295d6bf9a7 |
| S2E02 | F586 | 579.037 | ff770c098276c8f5db93cb3bc8c4c858ed9d865df132d3e49c733572445de183 |
| S2E02 | F604 | 593.802 | 39376660a9abe993528c804e7e4a3fe66ca711ef66ee974d68dc37ec679b4a82 |
| S2E02 | F616 | 602.400 | b84d22ddf039cd92589512a1fe65a6407ad43b475287c0a53bbf88b5b7f35fb6 |
| S2E04 | F77 | 53.303 | 058b1a5cd20d1efc12c7412be2c4afcbe93d64e5f829a876672115ea2d0fa90c |
| S2E04 | F458 | 492.420 | b2d4f92cac423f6a291ea7c9b74cdeb82a6f1f626a87b0a012e8fce9452a2e18 |
| S2E04 | F505 | 532.741 | 2d73d77e9ea3ea7510af6d20a0931ffb7eb4a45d12752705cacb26898b6f7d07 |
| S2E04 | F513 | 538.788 | d5e52a000192276287c68616165c86518a5da24fa8c60876060c3d666998edf1 |
| S2E04 | F514 | 539.330 | c2f1e6cca6a9cfedf2df4329ec9b12318fd69876feff07358a7a2c0dde5b1015 |
| S2E07 | F1085 | 1159.200 | 63cc1c9271bf6e0750ce98fc40452bb94fe32d5749471b6c146912de80699d97 |

A-C-S3E03-01 · Shikkī<a id="source-a-c-s3e03-01"></a>

22 December 2026, 11:23–11:25 UTC. Integrator corroboration after seeing I S3E03 L238 (blind_order_achieved: false). Compare the independent observation under cue 0204 with the corrected Japanese ASS, E307 in file order, 598.95–601.09. The subtitle gives シッキーが (“Shikkī”, a nickname for Shiki) as the subject of an unfinished thought about ゆいがおー (“Yuigaō”, the mascot), without a speaker label. The spellings in Latin letters here are project transliterations. The difference between referring to Shiki and addressing her matters here.

The doll is on the bed. The integrator heard a soft “Shikkī ga” (“Shikkī”, subject), an audible break and “Yuigaō ni” (“into Yuigaō”, a possible change left unfinished) before the sharp incredulous rejoinder. The sparse native views are a poor guide. At F644, 600.000, both Mei in front and Keke behind her have their mouths shut. In the closer sequence, from 599.182 to about 600.77 the contours of Keke’s mouth vary repeatedly between wide, narrow and closed. Mei’s stay closed. The cropped pairs numbered from zero include a closure at 5, an opening at 9, a closure at 12, a smaller opening at 16 and a larger one at 18. Sumire comes into view with a different series of changes while Keke’s mouth is closed. Keep Keke for the nickname with high confidence. Separate the later comic sounds behind Mei (I S3E03 L409). Shiki is missing from the bed. Nothing requires her to have heard the nickname, welcome it, use one back or be greeted this way routinely.

TEXT, STILL_IMAGE, BUNDLE_MEDIATED. Separate listening, Japanese stream 1 mix via the complete audio, mono 16 kHz, 591–608.9 seconds of the 591–609 excerpt. Native bundle stills and additional sampling from video stream 0 of the rehashed Japanese BD. The 48 reduced views start from a seek to 598.6 s, sampled at eight per second in three 4 × 4 sheets. The 56 pairs at source rate start from a seek to 599.15 s, relative PTS 0.032–2.326. Each pair shows 140 × 96 at (820,480) and (1250,584), two 5 × 6 sheets with four blank cells at the end. Read across each row. Measured clocks describe the samples, with no continuous playback, lip synchronization measurement or identification of an actor.

| Sample | SHA-256 |
|---|---|
| Bundle | d764af25f9ce46c5ea9b7a05d027851e51089b2172ac9705ea9a3ad707ca985b |
| Japanese ASS | 65b03929d54e343ef2272fbc90b5903887deef7cadf0660b5d4609c745e35642 |
| Complete audio | b864d2145a93529b0704e300e77d7b4a16d607207778c2efb494ff9168e9f0f6 |
| Listening copy | e26d4f8819131c8f0d1c979df6908580077b220206eb318807f0232d5a5bc5f0 |
| F643 · 598.95 | cf919da87e75f23418af7965521af6f4695be216a0bab7ca54f237de87b70270 |
| F644 · 600.0 | fa6f2bf7af481a6ea586f12a62e1b9b474cc66589610f298131e3b49ebe194bb |
| F645 · 601.09 | 66dd3addd07c121ac15798f5393431658894f3502fe39c4c607dba50a00dcdf9 |
| F646 · 601.81 | 302ef4d6d6fda0de8ff8b5c2220be335c9af39e9480ef8dd4e22a6f7e46a78d8 |
| BD | 6a05a7db2cca85464836f678821b937c48205cde28873288726a10c926a93e7a |
| View 1 | 4769b4002f94d7566b35db97a38d63617fdae34080b9e1e0f84903f565001bb5 |
| View 2 | a63f2eb7c7439e311b54b2a60a7c30c1a4f5f1f58e5d61c80787180951d2327a |
| View 3 | b4586ccee89d5659988572d7e99aa60e22662854c0c8b3d681641d9397ca2cac |
| Pair 1 | a865fb15a9ded4f121c058f495c7367e12cc15c2ae5f9053078b8aefc33fc3be |
| Pair 2 | fd0992cae24893018db28431a4dba178e74a327359ecc05aa5f92fd6bc2b76c2 |

</details>

### A remark over a repair

CR4900 S3E07. The judgment at E200 depends on following the changes between the two most informative stills. The earlier check below included separate listening. The present comparison uses its written return.

<details>
<summary>A-C-S3E07-01 · inspection and SHA-256</summary>

A-C-S3E07-01 · Who has the wrench?<a id="source-a-c-s3e07-01"></a>

22 December 2026, 11:45–11:47 UTC. Integrator after the portraits and reviews (blind_order_achieved: false). TEXT, STILL_IMAGE, BUNDLE_MEDIATED. Japanese television BD. The corrected SRT names Aria and Kanon’s mother around the remark about their father. It gives no name at E200 (619.170–623.880). In the Japanese mix the protest about the relevance of a humanities education is sharp. After a gap the integrator heard what sounded like the same speaker letting the opening vowel run on, a much less emphatic observation about Dad and a long wondering end. A change of speaker at the gap would fit the family conversation.

The nearest stills are poor evidence on that point. At F567 only the top of Kanon’s head shows. At F569 she’s facing Aria, who points toward herself. At F572 Kanon holds a wrench, eyes shut. Mother appears at the right. In that view she’s the one with her mouth open. Take samples between the last two views. Numbering from zero, Aria’s mouth alternates between open and closed near samples 2–11. Kanon has a series of changes at 16–24, a break at 25–27 as her eyes close and another long series at 28–61. In that last series compare 32–38 and 48–50. Aria turns but her mouth stays shut. This strongly favors **Kanon** at E200. The next admission of difficulty and thanks by name belong to her mother. No date for the start of the father’s absence or evidence of what Aria can repair follows.

Separate listening, 606–630.4 s of Japanese stream 1 via the complete audio, mono 16 kHz working excerpt 606–631. Three native stills. One GPU pass over 615.75–624.75 of video stream 0 of the rehashed source, eight samples per second, crop 580 × 246 requested at (590,155), scaled to width 416. Three sheets, each read across six rows of four. These clocks locate samples. No continuous viewing, synchronization measurement or actor identification.

| Sample | SHA-256 |
|---|---|
| Bundle | bd3843f006ee6de382ce0e32008710c79f83ad5391dfd4c3c28c761a7473af6b |
| Japanese SRT | 33e3d3bf83c90b34cffb61b7cf0fb18593a8583b9bde68a48e690c7aa9c71068 |
| Complete audio | e6935fd045805711e3620bd5d1e6c8cefaf788783241cc98306a4e0cf81b11f3 |
| Listening copy | 5d720fb8784a51cf96bd1e40323e2b9893c0355f22b1f42473fd7af318cbf14e |
| F567 · 614.739 | dce442862c133b3a47cc2a05fbce148c814f8a65f9273e712cd943d597a8bfbd |
| F569 · 617.655 | 3e02d886fee23549e6166bcad8b9b8b22f192098afb3611a83c352a5abc26b3b |
| F572 · 623.88 | 318a56cef4e0e6b51b9013101389a6658641f39739193d4825d3949c6ec8610c |
| BD | 03484cd46380fc1b4343f6def91bf1171e4fc19bce9620a2d6e7b2808c35a000 |
| Detail 1 | 207c0f2c8e034388efda3bf8da949d6e98a9111ba5571d546260171e7c71a025 |
| Detail 2 | 9cfd909398967a9c39ef87dfd949adf4bb905fa9ba90b23f6f9a5db03ba58c52 |
| Detail 3 | 9f767e0e0d0f9052849b94db8629d9de8b1b22a9fc7a9982f949440c60d0be70 |

</details>

### A change of neighbors

CR4903 S3E06. The following return fixes positions in three views. For the intervening hand movement use the earlier CR3435 and CR3488 separately.

<details>
<summary>A-C-S3E06-03 · inspection and SHA-256</summary>

A-C-S3E06-03 · On either side of Keke<a id="source-a-c-s3e06-03"></a>

22 December 2026, 10:33 UTC. Integrator, Japanese television BD S3E06. TEXT, STILL_IMAGE, BUNDLE_MEDIATED. Corroboration of I S3E06 L219, CR3423 and CR4686 after reading the claims (blind_order_achieved: false). No listening, continuous movement or synchronization decision. Direct reading of E333–345 and three original stills from the verified bundle. Positions anchored. Identities inferred with high confidence from costume, hair and arrangement.

Seen from the audience, Chisato, Keke and Sumire in positions five to seven in both wide views. Keke’s lowered eyes on the big screen at F1199, the open eyes at F1204. All three long skirts together at the left end. The first view falls at the printed change from E338 to E339. Allow it to illustrate the address without assigning a still to the sound of a name. At F1274, from behind, Sumire, Keke and Kanon at five to seven, joined hands up. One long dress beside Keke and two at the end. Reversing the view does not by itself explain the change. Chisato is now next to Kanon. A single common performance can have more than one arrangement of the people closest to Keke. These pictures supply no invitation by the family, sectional change within the song or timetable for bringing the rival groups together.

Bundle SHA-256 c89dc2d46214f021aafb508054147a930e3017687877b6669d9dc3d14d956e30 · Japanese SRT SHA-256 274dedbadd1941f3bc5a763453b7ea15cf875b8c46c489920b2c1f2865a2b490.

| Picture | Seconds | SHA-256 |
|---|---|---|
| F1199 | 1261.924 | a1338d2655d2f222b2a9e0a959a150623a907529e0e1fb8e54af1c4c0b6c673b |
| F1204 | 1268.0 | e39c4bf5667f428d28a6fc5014892cee07a83e04d1c3dc0f8147affe7d442d71 |
| F1274 | 1330.431 | 59c9d0527819137625d948fb7c9479f04bbde329d9d1597d4d8925c07ce921e6 |

</details>

### What the cut leaves out

CR4908 · A-C-S2E07-02 · S2E07. In the music room Mei urges Ren to speak honestly (E541). A key hangs beside Ren’s face from a pink strawberry tag. Two hands appear to hold different parts of the same object. A view of Mei smiling excludes both hands. When both girls are visible again, Ren has the matching tag at her chest and Mei’s visible hand is down. The pictures strongly support a return. The release itself stays out of view. A shot of Kanon beside the files falls between two views of the key. The account of her work for Ren gives this image its context. Nothing here shows Kanon witnessing the return (E536–548, I S2E07 L157–159, CR1919).<a id="source-a-c-s2e07-02"></a>

<details>
<summary>Framing, access and SHA-256</summary>

26 December 2026 · 02:53–02:55 UTC. Integrator after both accounts, `blind_order_achieved: false`. Targeted JT and FR inspection of the locked Japanese television edition. TEXT, STILL_IMAGE, BUNDLE_MEDIATED for the corrected Japanese event text and five retained pictures. Additional still samples taken directly from video stream 0, HEVC 1920 × 1080 at about 23.98 frames per second, original file 400,303,558 bytes, 1423.082 seconds. Japanese AAC stream 1, two channels, 48 kHz, was not played. No new hearing, continuous viewing, synchrony test or claim about the precise instant of contact.

Samples decoded on the GPU. First selection from 1006 s for 20 s at six frames per second, scaled to 432 × 244. Sheets 3–6 of six reviewed, four columns of five rows read across. Second selection from 1026 s for 48 s at three per second, 320 × 180. Sheets 1–3 of six reviewed, six columns of four rows. On sheet 1 a key appears at the right of Ren’s face. Files and Kanon intervene. On sheet 2 the tag is held from above. Sheet 3 puts Ren on the left with the object in her hand.

For the detail, 60 consecutive frames from the seek at 1040 s, no rate conversion. One sheet scaled to 236 × 132 per sample, read across in eight columns from zero. At 22–28 one hand pinches the tag from above and the lower fingers appear curled around the key’s square head. The surrounding pictures favor Mei above and Ren below. The crop omits the full arms. At 29–58 the framing excludes the hands. At 59 the two appear together. F975, F976 and F979 resolve the matching tag at Ren’s hand. The shaft and teeth are no longer clear. An independent reader inspected the same thirteen sheets and stills before seeing the proposals, then rechecked the key after disclosure. Both readings support a return. Both depend on the same pictures. The lower edge of F971 differs from that of the second selection at nominally 1040 s. Times locate the visual samples. No dialogue timing was inferred from a change of shot.

| Witness | SHA-256 |
|---|---|
| Television file | a228596a9ac22f76054a57f930e1fcfb1634268756cace9dad7ad90f5f7a3e29 |
| Locked bundle | 13ed4318d43eae64006d647b0a00343b4ba7cafc3882a02f818cae22951753ac |
| Corrected Japanese text | e9102cffc33c27275f3921e259e609c59882e15e50ef003f223edb38067486d3 |
| F971 · 1040.000 | 7294485c55961aed073609f2629e7b5c6e0ab63b30a46db5f94f463332ea8101 |
| F973 · 1041.249 | 767593d1ad0b127b086b55418175a887a71255c0d1dffbd43d6acb6c4de6fbae |
| F975 · 1042.500 | 56a0e2dcbcc0907e2bbf2453bdd073acd1f1bc4d522bc09d5503edbbc764f226 |
| F976 · 1044.000 | 9eafed46e49b31e66fcfbb52a262edd716dfff97302d6ed4e92b90a1aad308de |
| F979 · 1048.000 | bce8c84dc5c4e6499144bafdeb2f345eeaac0d00b509968e56c64df6fb28d339 |
| First selection, sheet 3 | f84496e3890989e70462db8eaf606545cb03e807a2db6289e7faf0e94efbd032 |
| First selection, sheet 4 | 110edf8cdb5a167a5e1f7ea7479917a8d5106951d51259f5bd7576964178859e |
| First selection, sheet 5 | f43915453fe71d65b62d46c414729d704bb217218e179d718e1fcf37f8c0ba0a |
| First selection, sheet 6 | 3df44edbbfaf5fe0ac3573c1c5e79d01c8e562170219459d04b3d16dadb7ffd9 |
| Second selection, sheet 1 | c6c442998daf63b10b9c4f02d480dd36bd6a7d8084948f8e05314ba06a9bbbad |
| Second selection, sheet 2 | 9a3f01d53b1dde8666a1765b2b5715adaeb4d3928265bc88344e80df2b579522 |
| Second selection, sheet 3 | 3740abda063d45d876bcb2081a1e9ff83d7902320820e6e09a12c9076a90a57e |
| Detail at the cut | 6bcecc14cfadcd4d35274736f36578148bdb98f35a4fc0bbb52f327498f49530 |

</details>

### A-C-S2E11-01 · Two holds on the street<a id="source-a-c-s2e11-01"></a>

When Chisato asks about studying abroad she has already stopped Margarete once. At F1087 an outstretched arm and the edge of the jacket make the point of contact hard to place. At F1089 the view past the sole of Chisato’s shoe shows her hand around Margarete’s sleeve just above the cuff. At F1091 the hand is again visible on the sleeve. At F1092 hands are out of view. The corrected captions first give Margarete’s claim to have heard the answer at 1134.960 (E540–541). The question at E545 follows that claim. Correct the impression in Relationships L2439 that Chisato waits for the claim to stop her (CR4919).

At F1108 Margarete’s arms are across her body and Chisato stands behind her with both hands down, clear of her. By F1109 Chisato has her by the waist. The first hold and this one are separate. The view from behind Margarete at F1089 favors her right arm over the left in I S2E11 L256. Chisato’s fingers close on the dark sleeve just above Margarete’s cuff. F1107 leaves one of Chisato’s hands hidden. F1108 and F1109 both fall within E546 on the caption clock, before Chisato’s condition at E547. No argument here depends on which arm or the instant of release. The sounds of the struggle and the sequence of voices come from CR2260. At E562 Margarete asks Chisato to let go. Neither observation establishes how willingly she talks.

On 26 December 2026 the integrator checked the retained Japanese bundle pictures below at full size and the timing of the corrected Japanese text E535–551 against the claims (TEXT, STILL_IMAGE, BUNDLE_MEDIATED, `blind_order_achieved: false`). The question arose in the source review of the two accounts. No new hearing, continuous viewing or synchronization test. The event windows mark the captions. The clock in seconds is for navigation. The archive was checked against the existing lock, size and modification record. The Japanese text, manifest and retained pictures were checked by digest. No new edition or video derivative.

Japanese television S2E11 · Bundle `6c243ceb228261d512357ba2be2c453a9ea10793c60ce86f96fbe8cf5feca041` · Manifest `919f71a27937bbd73642c4dfabe3de21cd0c5d635249586bccde0b39149635bd` · Corrected Japanese ASS `d0af239b4771f75711508008f573e966d3b8ba8a1be7d9f37bb2eef722f95851`.

| Still | Seconds | Bytes | SHA-256 |
| --- | --- | --- | --- |
| F1087 | 1132.631 | 192581 | `7340acc9a29ae49dc386c5124e8db29f1b794c95c27b8195b44fca3b4265249e` |
| F1089 | 1133.591 | 186498 | `455d36070348f530d18bcf0aed0a3edbf879fd68646d80268908a6a980cea1b3` |
| F1091 | 1134.675 | 179114 | `27225624b1e0815572ae1df1fdf0d6a05d3a67f9f466cd245c334c303d076fae` |
| F1092 | 1134.960 | 176316 | `e7df6e9cdae99e93a5ee91bb7a6a27edc800491278512d94ef6637c328b43bb9` |
| F1107 | 1147.438 | 197491 | `e8dbb296b6e0f964306cbd5a1d794be14b3d1fa105e778ca11ed927879c22452` |
| F1108 | 1148.000 | 208339 | `c53d7596edba5d3f44f5e966e4fe3fab169fd786de372f0bf4303241c66957b1` |
| F1109 | 1150.000 | 205362 | `3730d0b6a7c0549712668a3c5a18c7f7e445c8193725ac6ba70a503a6d1e67f2` |

### A-C-S2E09-01 · Who gets in touch first?<a id="source-a-c-s2e09-01"></a>

On the phone identified as Kanon’s in I S2E09 L130, F266 at 249.708 shows Yuna’s 久しぶりーー (“Long time no see!”). Mao’s 後で 連絡くれる？ (“Could you get in touch later?”, line break rendered as a space) is legible below it in sheet 02, samples 11–17. By F269 at 252.961 the screen is loading. Keep both writers and correct the second locator (CR4922). On the video call the idea Mao credits to Yuna is こっちから連絡した方がいいって (“that we should get in touch first”, E146–148). “First” conveys initiative from their side. No particular respondent or form of reply is specified in the chat. Who chose video and who placed the call remain open.

On 26 December 2026 the integrator read corrected Japanese ASS events E138–152 in file order, inspected the two bundle stills and checked the intervening print against the Japanese BD picture. A sample every sixth of a second from 249 to 254, stream 0, crop 1120 × 846 at (392, 130) scaled to width 632. Of the 3 × 3 sheets the integrator read sheet 02, samples 9–17 counting from zero. At 9 the greeting alone, at 10 a faint second entry, at 11–17 both messages legible (about 250.83–251.83). E139–143 give readings for both names. The frame locator and the scope of the proposed contact were the questions at issue.

Both this check and the next used TEXT, STILL_IMAGE and BUNDLE_MEDIATED access after exposure to the studies and source reports (`blind_order_achieved: false`). Video files verified against their locked digests, bundles against size and modification stamp with earlier bundle digests retained. The Japanese tracks, stills and new sample sheets are separately identified below. Times for resampled pictures are nominal. A second reader inspected the same text and pictures for both questions and recorded observations before seeing the analytical claims. The reviewer knew the scope of the questions. No continuous viewing, new listening or claim of frame-accurate synchronization.

<details>
<summary>A-C-S2E09-01 · source identity</summary>

| Evidence | SHA-256 |
|---|---|
| Japanese BD video file | `3803738996db2bdf2557965f4eeb77ee9b940830ff7d3d0429b68fec3fcba2c6` |
| Prior bundle | `b873d0924a0eba40c594974eb79c94d94c8daac54c71c63fbc0c0387f39b468c` |
| Bundle manifest | `b7ce98e74e8dc86add037b73c1ea2bf836e6fd3c4e7b55e96ef869d1be818f4d` |
| Corrected Japanese ASS | `2ca0db53d608fd57043a1eca99aa5820d1aca861c3df7895bf49b8511ed9a44e` |
| F266 at 249.708 | `49dfa37a6767faed416e2419339b0d9e42747e3aaa01688945b573278ee8a832` |
| F269 at 252.961 | `9dca720a38c1b4a3e5c7d88710700e2a7cb53ec4acede0426b6129a5e48a018c` |
| Sample sheet 02 | `154adb826064dbac08dd438ed3356162693ab0cc5aa79458ada138706d9713ae` |

</details>

### A-C-S3E08-01 · When the picture returns outside<a id="source-a-c-s3e08-01"></a>

The picture shows Tomari at the tank during part of Shiki’s account of why Tomari cannot bear to see Natsumi hurt (E223–224). The subjects go unstated here. E212–214 helps supply them. Shiki’s own concern could also find expression in the words. By the start of E225 the picture is back outside. The earlier listening reports give Shiki both 姉者 (“elder sister”, Tomari’s distinctive address for Natsumi) and the encouragement after Natsumi reacts (I S3E08 L160–161,379, CR3687). Kinako’s demonstration of how to smile comes earlier. Shiki smiles too. Nothing establishes that Tomari heard this exchange or sent Shiki with a message (CR4923).

On 26 December 2026 the integrator checked corrected Japanese SRT events E212–226 in file order and native stills F565 (680.534, Tomari and jellyfish), F569 (684.398, Shiki against leaves) and F571 (685.560, Natsumi facing Shiki). The question was which girl is in view at the address. All six 5 × 4 sheets from 651 to 691 seconds inspected, video stream 0, three pictures a second, whole image scaled to 384 × 216. Shiki’s slight smile around 653–660 is easy to miss beside Kinako pointing at her own cheek in samples 64–67 (counting from zero). By 75 Natsumi looks down. The blue room in 78–99 gives way to Shiki at 100. Shiki’s mouth is open in 102–103. These positions support the attribution at E225. The separate reviewer found no clear second opening in the reduced samples near 688 seconds. The attribution at E226 rests on the earlier listening reports. No syllable is timed to a cut here, and Natsumi’s response leaves assent open.

<details>
<summary>A-C-S3E08-01 · source identity</summary>

| Evidence | SHA-256 |
|---|---|
| Japanese BD video file | `ee90aa1913362a4d77270095f7bdd1e2cb751378708738ad624727f1c90c5151` |
| Prior bundle | `dc985b4bcae1c85d6e15892c620fd56d104efeb79d9accb037549eacd826a8dd` |
| Bundle manifest | `dd17ac90fca9e15d9bc30523ceb883b9720e3948a56f716fcdf719dd7fde76e2` |
| Corrected Japanese SRT | `2e8bc4651bf6289801dc61a48395a6a48469832ace6c7b3ef533cbbda54a3cb1` |
| F565 at 680.534 | `be8a0bcccbff89c38c9d5cc393ce1050174a056dfb8e0426e5e9d348fa108058` |
| F569 at 684.398 | `355ffa79f0a29db0f432bb9f5b3fb47cef5cfe864edd74f725c1bd1c858fbf74` |
| F571 at 685.560 | `62bc5c8394b22398971e5b61db575ff330f4017a2d3d2e4f921e929b6665ad3e` |
| Sample sheet 01 | `d556d2229d3543ec90d4ad7340910f8c26cba0048eecc7b5be814430004d3ba1` |
| Sample sheet 02 | `4c18fe731d5285d9e70bcddcc4fe9ddaff356f0d0d9a0fff88ed97170b2c19f4` |
| Sample sheet 03 | `54c0df5e83d1add9583c0daa4c7f3523c04deda909dbd1cde2b8c1b09450680a` |
| Sample sheet 04 | `21c37356bfdf3968192664e9b335907c6d1bd8f8e636fce38d429ac8e27a573b` |
| Sample sheet 05 | `d99f092d35c682dccef5bfd786cc371a0518701d1b3b80c8fc67194fc1eb5b2c` |
| Sample sheet 06 | `e96a4f6d82fecdfbab1221ce13cf204db103808cfb634745630fa88c22086229` |

</details>

### A-C-S2E10-01 · Two catches<a id="source-a-c-s2e10-01"></a>

The same word twice, 大漁 (“a big catch”), with no owner specified in the Japanese. The listener first hears an excited call, then the much quieter word as Sumire holds up her catch. Keke wonders why nothing is biting for her. Sumire teases her about her conduct. A splash near the end of the reply, then the word again, clipped and clear. This time Shiki holds two rods. Sumire and Keke react together according to E432. The audio alone leaves the number of people making the sound uncertain. Only the second remark caps the exchange (CR4924).

Shiki is the likely speaker the first time. Sumire would be plausible from the catch alone. In the closer samples Shiki’s profile changes at the mouth around 781.8–782.2. Sumire’s smile stays closed and Keke’s mouth looks unchanged. In F660 Keke faces her rod with brows drawn and mouth open. In F663 there are five fish on each of Shiki’s lines, one rod in either hand. Her mouth looks closed there and open a little later in the second whole-image sheet, row three, columns five and six. The attribution to Shiki is strong for the second report. I S2E10 L135,213,248 associates the compact utterance with Shiki and links the two rods with a time near 13:01. The corrected Japanese ASS puts E426 at 781.79–784.06 and E431 at 788.30–791.24. Leave the earlier pitch report unassigned between these instances.

On 26 December 2026 the integrator checked the Japanese ASS in file order, listened to 775.8–791.8 from the bundle’s complete Japanese MP3, stream 1 at source, mono 16 kHz listening copy, and inspected F660 and F663 and two samples of video stream 0. Whole image at 320 × 180, four pictures a second from 779 to 791, two 6 × 4 sheets. Crop 1472 × 410 at (224, 42) scaled to width 736, ten pictures a second from 781.3 to 783.3, two 2 × 5 sheets. Times nominal. Both sets read in full. Original video digest freshly verified. Bundle size and modification stamp checked against the lock, earlier bundle digest retained.

TEXT, STILL_IMAGE, BUNDLE_MEDIATED and separate Japanese listening. The integrator had read both accounts, the proposed count and the reviewer’s objection (`blind_order_achieved: false`). A separate reader knew the three people, scene and two event numbers, recorded a hearing before opening the images and captions and recorded a second judgment before seeing the reports and proposal. Both listeners heard the word twice. The reader also considered a lower voice from Sumire. The pictures weigh against that alternative. Neither pass establishes exact lip synchronization, a new pitch measurement or a continuous audiovisual inspection.

<details>
<summary>A-C-S2E10-01 · source identity</summary>

| Evidence | SHA-256 |
|---|---|
| Japanese BD video file | `5631c48fbb981c3e987a5e67ba9c3629a17bc23c27615be1115ad33b59648f7e` |
| Prior bundle | `dd2a99010effd2c90809ad6bb8aca96b487668d03d0d90ab8641d5475a867652` |
| Corrected Japanese ASS | `fe1058a7e7db7998a81b899c60706fa254fe53b7a5d2ec2c9454b638bf55da01` |
| Japanese mix MP3 | `9fd03f79a69edb43ce70e17f43dfd46a42c81be5809266f0bdcebf8bdc95caaf` |
| Listening copy | `d26eae6c747c2f3db97e938590a9725791655421d5f1bb3b64fbc42594d2de4d` |
| F660 at 783.950 | `2568666987fcea4f1549f87442e2d0b77419fb121064f30e1274465d28216e90` |
| F663 at 788.300 | `e1224604bc34a3b1032a46fe13011c6b4654cb624c347aabb361855146bb43e9` |
| Whole image · sheet 01 | `f3c8e33b9bbd829773ed344db2fd8cfa891e784f86eab9d9cf673811529efd16` |
| Whole image · sheet 02 | `d863b98bb8dfe250ec4dd4fe104a747ae701bf344c72b7ad10b943197e2cb496` |
| Faces · sheet 01 | `412ff14e550dee23e9c8292e71cdf56226b00a3f3267cc97a8d384b07b9795d7` |
| Faces · sheet 02 | `6b9cec11a93f4486a73950fb2b3c88cc71ad9cf0b572f0265574cba501dfb3d4` |

</details>

Decisions affecting this record · [CR4801](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4801) · [CR4804–4805](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4804) · [CR4807](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4807) · [CR4809–4810](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4809) · [CR4812](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4812) · [CR4815](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4815) · [CR4824](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4824) · [CR4846](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4846) · [CR4849–4851](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4849) · [CR4855–4860](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4855) · [CR4867–4870](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4867) · [CR4896–4900](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4896) · [CR4903](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4903) · [CR4908](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4908) · [CR4919](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4919) · [CR4922–4924](LLS_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER_VOLUME_08.md#cr4922)
