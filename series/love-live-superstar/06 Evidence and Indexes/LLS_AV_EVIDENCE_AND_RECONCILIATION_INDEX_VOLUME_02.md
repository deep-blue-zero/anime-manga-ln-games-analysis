---
title: Love Live! Superstar!! — Audiovisual Evidence and Reconciliation Index, Volume 02
series: LLS
artifact_id: LLS_AV_EVIDENCE_AND_RECONCILIATION_INDEX_VOLUME_02
artifact_type: evidence_index
generation: V2.4
status: active_provisional
source_boundary: prospective GPT and reconciled evidence through S3E09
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
