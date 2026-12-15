---
title: Love Live! Superstar!! — Audiovisual Evidence and Reconciliation Index, Volume 02
series: LLS
artifact_id: LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX_VOLUME_02
artifact_type: evidence_index
generation: V2.4
status: active_provisional
source_boundary: prospective GPT and reconciled evidence through S3E10
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
mutable_in_place: true
logical_entrypoint: LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX.md
---

# Audiovisual Evidence and Reconciliation Index · Volume 02

This volume continues the [same evidence index](LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX.md) with the prospective GPT readings. The earlier volume holds the historical audits, common protocol and independent-run receipts. Each entry distinguishes the first inspection, comparison and later checks.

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
