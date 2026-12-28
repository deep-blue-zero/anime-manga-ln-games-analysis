---
title: "IDOL x IDOL STORY! — strip form, depicted performance and idol work"
series: idol-x-idol-story
artifact_id: IXIS_STRIP_FORM_AND_PERFORMANCE_LEDGER
artifact_type: visual_form_ledger
generation: IXIS-G1
version: "1.2"
status: canonical
authority_scope: "Strip-form, page-form, depicted-performance and idol-work schemas, with observations at the V01 horizon"
source_boundary: "Run IXIS-RUN-20261228-V01-V12: Japanese collected volumes V01-V12; each volume admitted at its own frontier; see the entrypoint for the committed high-water mark"
canonical_home: series/idol-x-idol-story/IXIS_STRIP_FORM_AND_PERFORMANCE_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Strip form, depicted performance and idol work

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Strip/panel structure verified | V01: continuous pages of one to ten panels, no four-panel strip | Strip fields stay empty; recheck each volume |
| Page layout, reading order and colour verified | V01: right to left; spreads i0010–i0011 and i0066–i0067; colour i0001, i0003–i0006, i0066–i0067, i0200–i0201 | Edition-specific; V02–V12 unverified |
| Inspected form instances | 22 | Consequential instances only |
| Depicted performance records | 9 | Poses, lettering and listeners; no heard quality |
| Lettering / assertion / audience records | 14 / 14 / 7 | Selected; not a full transcription |
| Idol-work event records | 14 | As the pages state them |
| Running-gag or motif patterns | 7 | Assessed within V01 only |
| Audio, adaptation or other-franchise comparison | OUT_OF_SCOPE | No heard-sound, adaptation or cross-franchise claim |

This ledger preserves strip-level and page-level form, page-based performance evidence and depicted idol-work events. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it. If inspection shows no strip format, the strip fields stay empty and the decision is recorded in the history table.

## Record schemas

| Record / key | Required fields |
|---|---|
| Strip/page form `IXIS-F-nnnn` | Witness/image/strip/panels or spread; literal description; structural feature (setup, turn, payoff, reaction panel, silent panel, grid break, caption strip, full-page or spread, colour page); proposed effect and evidence label; confidence; rival account; related person/edge/claim IDs; full reading anchor |
| Depicted performance `IXIS-DP-nnnn` | Exact locator; performers and setting as source-established (stage, lesson room, street, broadcast, event); visible bodies, poses, costumes, props and rendered lighting; action endpoints shown; omitted motion; uncertainty; no inferred continuous choreography or vocal technique |
| Lettering/lyric `IXIS-L-nnnn` | Exact region; source-language form and quote status; class (speech, thought, lyric, song title, call or chant, sign or screen text, sound effect, notation); attribution as supported; minimal excerpt and gloss; channel limits |
| Performance assertion `IXIS-PA-nnnn` | Speaker or narrator; exact claim about voice, dance, skill or appeal; knowledge and reliability; distinction from direct hearing or seeing; corroborating or contrary page evidence |
| Audience response `IXIS-AR-nnnn` | Observer and subject; visible or reported response (cheers, lights, votes, rankings, reviews, sales); rival causes; no automatic quality conclusion |
| Idol-work event `IXIS-W-nnnn` | Exact locator; event class (lesson, rehearsal, audition, job, unit formation or change, ranking, contract, schedule, fan event, media appearance, other); participants and institution as named on the page; stated rules or decisions and who states them; consequence shown; related person/edge/claim IDs |
| Pattern `IXIS-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR and remembered lyrics are not exact verification, and lyrics from any recording are not on-page evidence. Sound effects can describe manner or state rather than audible events. Exaggerated or abstract rendering is described first; any psychological meaning remains inference. An idol-work event records what the pages show of the story's institutions; real-world industry practice and other franchises' rules are not evidence of them.

## Channel and update rules

Every claim separates what the page shows, what a participant asserts and what the analyst infers. No record can certify pitch, timbre, tempo, vocal delivery, choreography as continuous motion or technical execution from still pages and absent audio. A ranking, vote or audience response is the depicted verdict of a depicted institution or crowd, not the analyst's judgment of quality. Patterns start only after recurrence; a familiar gag or a genre convention may be routine design rather than development.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or render invalidates unverified form claims until mapped. At each checkpoint, test whether another idol franchise, real-world industry knowledge or any adaptation has shaped a form, performance or idol-work claim and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| IXIS-FA-001 | No pages, strips, lettering, performances or idol-work events inspected | V01 INSPECTED (2026-12-28), all 203 images at native size; V02–V12 NOT_INSPECTED | Closed for V01; repeats for each volume |
| IXIS-FA-002 | Strip grammar and use of full-page performance sequences unverified | V01 ASSESSED (2026-12-28): no strips; continuous pages; performances use broken grids, tall panels, full pages and near-wordless runs | Locator grammar confirmed with strip NONE; the ledger continues as a page-form ledger |
| IXIS-FA-003 | Layout, facing pages and colour of the digital edition unverified | V01 ASSESSED (2026-12-28): two spreads and the colour pages listed above verified; printed folio equals image number minus two at i0034 and i0046 | Page-turn claims limited to V01 facing order; repeat for each volume |
| IXIS-FA-004 | Audio, adaptations and other idol works not supplied | SOURCE_SCOPE_LIMIT | No heard-performance, adaptation or cross-franchise claim; any expansion separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| IXIS-FH-001 | 2026-12-11 | Initialized form, performance, lettering, assertion, audience, idol-work and pattern schemas | No form, performance-quality or institutional finding |
| IXIS-FH-002 | 2026-12-28 | Recorded V01 inspection: closed IXIS-FA-001 to IXIS-FA-003 for V01 and appended the first records | V01 is continuous-page manga. Under the rule stated above, strip fields stay empty and the ledger continues as a page-form ledger. No performance quality is certified |

## Record tables

The witness is IXIS-JP-V01-W01, strip NONE; all image locators in the rows below belong to V01. Section marks (§) refer to the [V01 reading](readings/IXIS_V01_DEEP_READING.md). Quotations were read at native size by the principal; line breaks and punctuation width are normalised. English renderings are the analyst's. Later volumes append rows to the same tables and name their volume in the locator.

### Page form

| ID | Locator | Literal description | Structural feature | Proposed effect; label and confidence | Rival account | Related IDs; reading |
|---|---|---|---|---|---|---|
| IXIS-F-0001 | i0003–i0004 | A singer is cropped at the lips; the first complete face is Mimi's in the crowd; Ibuki's face follows on the next page | Colour page; withheld face | Places radiance under a watcher's description before showing its owner. INFERENCE, MODERATE | Ordinary build-up to a star's entrance | IXIS-C0002; §5.1 |
| IXIS-F-0002 | i0010-0011 / spread / whole | Stage screen, curtain and audience run across the gutter; logo and invitation | Spread | Gives the announcement the scale of an event. INFERENCE, MODERATE | Plain use of space for a title | IXIS-W-0001 |
| IXIS-F-0003 | i0018 P5–i0019 P2 | A child's wink and raised fingers, the same pose on a stage, the same image on a telephone held by Ibuki | Match cut across pages | Links wish, career and a later watcher without words. INFERENCE, HIGH | None strong | IXIS-C0025; §11 |
| IXIS-F-0004 | i0024–i0025, i0032–i0033, i0166 | Black gutters and page ground behind past scenes | Ground as time marker | Marks memory. OBSERVATION, HIGH for the correlation | The completed memory at i0056 has a blank white ground; break memories at i0151 and i0161 have no mark | IXIS-C0026; §16 |
| IXIS-F-0005 | i0033, i0044 P3, i0046 P4, i0055 P5 | Remembered speech set in a lighter typeface than present speech | Lettering as time marker | Lets a past sentence enter a present scene. INFERENCE, HIGH | House lettering habit | IXIS-C0026; §16 |
| IXIS-F-0006 | i0025 P5–P6 | Two near-identical frames of Mimi's fixed smile over a thought about the members' faces | Repeated frame | Times the decision to give up the request. INFERENCE, MODERATE to HIGH | Comic pause | IXIS-FP-0002, IXIS-C0003; §16 |
| IXIS-F-0007 | i0039 P1–P4 | Four equal upright panels of the same running profile in different seasons, in grey grain | Repeated frame; silent panels | Turns 'every day' into visible labour. INFERENCE, MODERATE | Conventional training shorthand | §16 |
| IXIS-F-0008 | i0047 | Ibuki's street set and the sisters' game alternate | Cross-cut | Presents them as simultaneous. INFERENCE, HIGH | Loose succession | §16 |
| IXIS-F-0009 | i0056 | Fan Ibuki and Mimi joined by the hands, no frame, no ground | Full page | Completes a memory cut off at i0033 and isolates its sentence. INFERENCE, HIGH | Emotional splash of a usual kind | IXIS-C0008; §5.4 |
| IXIS-F-0010 | i0057 P1–P4 | Four stacked wordless panels: Ibuki singing with an open hand extended (P1); Mimi shaded and staring, eyes shut, then frontal with clenched teeth and the shade gone (P2–P4) | Silent panels; page-turn hold | Shows a decision before the act, after a hand has been held out. INFERENCE, HIGH; whether the hand is already for Mimi UNRESOLVED | Lighting change at the scene | IXIS-C0001; §5.4 |
| IXIS-F-0011 | i0060 P4 | Street and crowd removed; two figures with arms extended toward each other and fingertips apart | Ground removal | Presents mutual attention at the line about loving to sing. INFERENCE, MODERATE | Emphasis only | IXIS-C0007; §5.4 |
| IXIS-F-0012 | i0066-0067 / spread / whole | Sixteen figures in slanted panels crossing the gutter, colour on black | Colour spread | Discloses the finalists and introduces them by daily life, not by stage. OBSERVATION, HIGH; effect INFERENCE, MODERATE | Cast advertisement | IXIS-W-0009; §2 |
| IXIS-F-0013 | i0081 P4–P6 | Three identical frames; two seated figures, two bottles | Repeated frame | Consolation by presence; an unfinished 'so' waits for its conclusion. INFERENCE, MODERATE to HIGH | Comic timing | IXIS-FP-0002; §6 |
| IXIS-F-0014 | i0117 P3 with i0110 P3 | The same bib held to the viewer, first as a number, then as a rank | Repeated object | Changes meaning without changing the image. OBSERVATION, HIGH | None strong | IXIS-C0016; §8.1 |
| IXIS-F-0015 | i0128 P1–P3 | Ibuki's standing figure overlaps three tiers in which listeners react | Grid break | Performer outside the grid, listeners inside it. INFERENCE, MODERATE | Standard feature figure | IXIS-DP-0003; §16 |
| IXIS-F-0016 | i0151 P7–i0152 | A hand pushed into the hair in the corridor becomes the opening pose on stage | Match cut at a page turn | Shows the borrowed character as made, then used. INFERENCE, HIGH | None strong | IXIS-C0020; §16 |
| IXIS-F-0017 | i0162 P3 against i0165 P3 | The hall from behind Mimi, first with faces, then in grey grain with every face blank | Paired set-up | Gives Mimi's loss of contact at the thought that it is no fun. INFERENCE, HIGH | Shorthand for a crowd; other blank figures exist (i0174 P1) | IXIS-C0017, IXIS-FP-0003; §9, §16 |
| IXIS-F-0018 | i0164 against i0058, i0060 P4 and i0061 P1 | P1 repeats the crossed hands of i0058; P2 repeats one hand on the chest and one palm held out, frontal as at i0061 P1 and in profile at i0060 P4. In the later page the brows are drawn down, the hair hangs straight and no partner or listener appears | Paired layout | Fits a posture copied without its state, which the words of i0165 establish. INFERENCE, MODERATE | i0061 P1 also draws no partner; the differences are ordinary variation | IXIS-C0017; §9 |
| IXIS-F-0019 | i0167 with i0169 P1 | A lattice of light behind the admired idol and then behind Mimi | Full page; shared ground | Relates Mimi's new manner to what she admires. INFERENCE, LOW to MODERATE; no other instance of the lattice is recorded in the page notes (not rechecked natively) | Stock glitter; imitation of Ibuki; or recovery of her own manner at i0019 P1 | IXIS-C0018; §9 |
| IXIS-F-0020 | i0168 against i0164–i0165 | Slanted gutters begin when Mimi takes back the microphone | Border change | Marks the choice to abandon the copy. INFERENCE, MODERATE | General build to a climax; slant is used for Shuri as well (i0138) | IXIS-C0017; §16 |
| IXIS-F-0021 | i0178 P3–P4 | The result is told in a caption over toothpaste | Anticlimax | Refuses a triumph scene. INFERENCE, MODERATE | Economy after a known outcome | §10 |
| IXIS-F-0022 | i0196 P3–P4 | The same face twice, the second lowered with set jaw | Repeated frame | Times the decision after Karin names the cost. INFERENCE, HIGH | She may have decided at i0194 P6 | IXIS-FP-0002, IXIS-C0022; §10 |

### Depicted performance

| ID | Locator | Performers and setting | Visible bodies, poses, props and light | Action endpoints shown | Omitted | Uncertainty; reading |
|---|---|---|---|---|---|---|
| IXIS-DP-0001 | i0058–i0061 | Mimi in the crowd, Ibuki with a cabled microphone; Shinjuku street | Eyes shut, brow drawn, hands crossed on chest (i0058); then eyes open and one arm stretched out (i0060 P4, i0061 P1); bystanders turn; Ibuki's palm crosses the gutter (i0059 P2) | Start, exchange of gestures, end bow or thanks | Song, duration, sound and all transitions | No title, lyric or note is printed; §5.4, §14 |
| IXIS-DP-0002 | i0083–i0084 | Mimi; karaoke booth | Microphone at the lips, hand on the diaphragm; score screen | One sung phrase; score | Everything between | Song unidentified; §14 |
| IXIS-DP-0003 | i0127–i0132 | Ibuki, bib 01; hall stage | Feet together, both hands on the microphone; tear; extended hand; petals drawn over the hall; bow, panting | Opening, turn of the refrain, close | Tempo, voice, full lyric | Petals have no source in the hall; whose tears is open; §14 |
| IXIS-DP-0004 | i0135 P1 | Ibuki; hall stage | One arm raised, smiling | One pose | The whole dance | No comparison with Shuri is possible; §14 |
| IXIS-DP-0005 | i0135 P8–i0141 | Shuri, bib 05; hall stage | Song: tight brows, sweat. Dance: hand over shoulder, lunge with open hand, planted shoe, head snapped down, hand to temple, spread hands | Endpoints of each gesture | Genre, tempo, precision, continuity | Superiority is asserted by Mimi and shown in faces; §14 |
| IXIS-DP-0006 | i0152–i0155 | Koyuki, bib 49; hall stage | Forearm over the head, one eye hidden, hard glare; blank eyes at the lapse; hand on brow at re-entry | Opening pose, lapse, recovery | Length of the lapse; the missing words | Forgetting is inferred; accompaniment continues; §8.3, §14 |
| IXIS-DP-0007 | i0162 P4–i0165 | Mimi, bib 50; hall stage; first version | Microphone laid on the floor; hands crossed; palm toward the viewer; no listener drawn during the lyric page | Opening poses | Movement between poses; audibility | Nothing in the drawing marks it as faulty; §9 |
| IXIS-DP-0008 | i0168–i0171 | Mimi; hall stage; second version | Microphone seized; open smile; wink and grin; arm raised toward the screen | Change of manner, closing gesture | Whether the song pauses; the dance | No stop is drawn; §9 |
| IXIS-DP-0009 | i0175 | Mimi; hall stage | Arms wide, one knee raised; then face down over the monitors | Start and fall | The dance between | No injury shown or denied; §9 |

### Lettering and lyrics

| ID | Region | Source form with translation | Quote status | Class | Attribution | Limits; related IDs |
|---|---|---|---|---|---|---|
| IXIS-L-0001 | i0004 P1–P2 | 「そんな輝きとは縁のない普通の人間」 ("an ordinary person with no tie to that radiance") | EXACT_VERIFIED | Caption, first person | Mimi, HIGH | IXIS-C0002; §5.1 |
| IXIS-L-0002 | i0127, i0131 P1 | 「また桜が散るよ」, then with a full stop 「また桜が散るよ。」 ("the cherry blossoms are falling again") | EXACT_VERIFIED | Lyric | Sung by Ibuki; song untitled | Refrain returns composed and tearless; §14 |
| IXIS-L-0003 | i0130 P1 | 「忘れないよ」 ("I won't forget") | EXACT_VERIFIED | Lyric | Sung by Ibuki | Minimal excerpt |
| IXIS-L-0004 | i0152 | 「世界は輝いてるね」 ("the world is shining, isn't it") | EXACT_VERIFIED | Lyric | Sung by Koyuki; song untitled | Not a statement by Koyuki; §14 |
| IXIS-L-0005 | i0155 P2 | 「タフな私を見せつけてやる。」 ("I'll show off a tough me.") | EXACT_VERIFIED | Lyric | Sung by Koyuki | Persona line; IXIS-C0020 |
| IXIS-L-0006 | i0164 P1–P2 | 「この出会いは偶然なんかじゃないよ」 ("This meeting is no accident") | EXACT_VERIFIED | Lyric | Sung by Mimi, first version | Heavy serif type; §9 |
| IXIS-L-0007 | i0170 P1 | 「笑われたってかまわないでしょ」 ("It doesn't matter if you're laughed at, does it") | EXACT_VERIFIED | Lyric | Sung by Mimi, second version | Answers i0025 only as a reader's link; §14 |
| IXIS-L-0008 | i0169 P5 | 「これが私の歌だ————!!!!」, with 歌 ("song") glossed ライブ ("live") ("This is my song————!!!!") | EXACT_VERIFIED | Shout or thought in a jagged balloon | Mimi; voiced or not UNRESOLVED | IXIS-Q0008; §9 |
| IXIS-L-0009 | i0162 P4 | 「コト」 ("tok") | EXACT_VERIFIED | Sound effect | Microphone laid on the floor | Under-reports what Aria calls unpleasant (i0174 P5); §9 |
| IXIS-L-0010 | i0175 P8 | 「落ちた…!」 ("I fell…!", also "I failed…!") | EXACT_VERIFIED | Speech or thought | Unmarked; Mimi most likely | Pun resolved at i0178; §9 |
| IXIS-L-0011 | i0084 P3 | 74.537点 ("74.537 points") | EXACT_VERIFIED | Screen text | Karaoke machine | IXIS-PA-0004; §14 |
| IXIS-L-0012 | i0065 P5 | 「…これは私達の物語」, with 物語 ("story") read ストーリー ("story", English loanword) ("…This is our story") | EXACT_VERIFIED | Caption | Narrating voice, Mimi by INFERENCE, HIGH | First plural narrator; §16 |
| IXIS-L-0013 | i0100–i0198 (selected) | OTOBOSHI MUSIC; Super Star Ship!; STELLA (i0056) | EXACT_VERIFIED | Diegetic writing | Company page, logo, tote bag | Official in-story Latin forms |
| IXIS-L-0014 | i0168 P1 | 「私はこんな歌が歌いたいんじゃない!」「その時その時で違って当たり前」 ("This isn't the kind of song I want to sing! / It's only natural for each time to be different") | EXACT_VERIFIED | Unballooned thought | Mimi, HIGH | Gives her reason for leaving the copy; IXIS-C0018; §9 |

### Performance assertions

| ID | Locator | Speaker | Claim | Knowledge and reliability | Corroborating or contrary evidence |
|---|---|---|---|---|---|
| IXIS-PA-0001 | i0060 P1 | Mimi | Her voice is not coming out, pitch is unstable, perhaps her worst ever | Self-assessment by an experienced singer | A hedged thought (かも, "may"). Contrary: Aria (i0124 P6, i0172 P4: "sang well"; i0121 P6 says only that the pair moved her). IXIS-C0019 |
| IXIS-PA-0002 | i0065 P3 | Aria's colleague (attribution MODERATE) | The other girl does not seem very good | From inside a car; hearing not shown | Agrees with Mimi; Aria doubts it. IXIS-C0019 |
| IXIS-PA-0003 | i0063 P2 | Ibuki | "My number one" | Devoted admirer | A personal ranking, no technical claim |
| IXIS-PA-0004 | i0084 P1–P4 | Mimi; the machine; Ibuki | Pitch steadier; 74.537; it had got better and scores are not to be relied on | Self, device, friend | Aria later finds surface technique only (i0122) |
| IXIS-PA-0005 | i0094 P1 | Shinobu | Likes Mimi's singing voice | Fellow idol; how she heard it is unstated | First favourable outside judgement of the voice as such |
| IXIS-PA-0006 | i0121 P2–i0122 P5 | Aria | On video alone Mimi would rank higher; the summer radiance is absent; she has acquired only surface technique and, far from growing, has lost appeal | Judge; heard the street concert | Reasoned; not checkable from the page; compares a live duet with a solo video. IXIS-C0015 |
| IXIS-PA-0007 | i0128–i0129 | Mimi | Ibuki changed to a song of bereavement that ends in recovery, and rode the mood on purpose | Expert listener; intention inferred | Ibuki's tearless refrain fits (i0131) |
| IXIS-PA-0008 | i0133 P1–P4 | Aria; Ibuki | A former cornered urgency has cleared; Ibuki credits telling her former colleagues | Judge with earlier footage; self-report | IXIS-C0011 |
| IXIS-PA-0009 | i0135 P6–P9 | A whispering contestant; Mimi | Shuri is too weak for fifth; the level dropped | Listeners using the rank as a yardstick | Aria: solidly improved (i0136). IXIS-C0016 |
| IXIS-PA-0010 | i0139 P4 | Mimi | Shuri's dance is a completely different level | Same judge as above | Faces of others agree (i0137) |
| IXIS-PA-0011 | i0156 P1–P2 | Aria | Surprised; a completely different face from the first round | Judge | Measures change. IXIS-C0015 |
| IXIS-PA-0012 | i0165 | Mimi | Her own first version is no fun and mechanical | Self-report in thought | Aria's smile (i0165 P1) and later statement (i0172) |
| IXIS-PA-0013 | i0169 P2–P3 | Ibuki; Koyuki | Different from then; but cute | Ibuki knows the original, Koyuki does not | No verdict |
| IXIS-PA-0014 | i0172–i0174 | Aria | A re-creation was the day's standard; Mimi went beyond it; the microphone noise was unpleasant | Judge | The only claim about heard effect in the number. IXIS-C0017 |

### Audience response

| ID | Locator | Observer and subject | Response shown | Rival causes and limits |
|---|---|---|---|---|
| IXIS-AR-0001 | i0032 P2 | STELLA's audience to Mimi | Raised arms, roar | Sample only; size of house not shown; Mimi's own memory |
| IXIS-AR-0002 | i0054 P1, i0058 P2, i0062 | Street listeners to Ibuki and Mimi | About a dozen stop and clap; at least half a dozen turn to Mimi (two native counts of i0058–i0059 differ: five or six, and at least seven); one wipes an eye | Surprise, the visible reunion or Ibuki's song may account for it |
| IXIS-AR-0003 | i0131–i0132 | Contestants to Ibuki | Uneasy faces, then applause | Threat as well as admiration |
| IXIS-AR-0004 | i0137, i0141 | Contestants and Aria to Shuri | Open mouths; Aria smiles unsurprised | Contrast with the low expectation just formed |
| IXIS-AR-0005 | i0156 P1, i0158 P1 | Aria and contestants to Koyuki | Aria surprised; applause | Relief after the lapse |
| IXIS-AR-0006 | i0169 P2–P4, i0171 | Ibuki, Koyuki, Shuri, one unnamed contestant and Aria to Mimi | Alarm, delight, parted lips, wet eyes; Aria closes her eyes and thanks her | Friends are partial; no applause is lettered |
| IXIS-AR-0007 | i0117, i0178 P4, i0186 P1 | The institution's verdicts | Fiftieth in round one; passes round two; Koyuki and Shuri pass | Staff reasons for the second result are not given |

### Idol-work events

| ID | Locator | Event class | Participants and institution | Stated rule or decision | Consequence shown | Related IDs; reading |
|---|---|---|---|---|---|---|
| IXIS-W-0001 | i0008–i0011 | Media appearance; audition announced | Aria; company staff | Survival audition; the aim is girls who should be in the light | Leads Ibuki, then Mimi, to enter | IXIS-C0008; §13 |
| IXIS-W-0002 | i0012–i0014 | Fan event | Sugar Smile; Ibuki; Mimi | Instant photographs with fans | Recognition and flight | §5.1 |
| IXIS-W-0003 | i0024–i0025 | Rehearsal; unit dissolution | STELLA; Mimi as leader | Dissolves on a 30 July after three years; reason cropped | Mimi leaves idol work | IXIS-Q0001; §5.2 |
| IXIS-W-0004 | i0041–i0043, i0080–i0081 | Unit change | Ibuki; Shinobu | Leader suggests that leaving may be better (Ibuki's report) | Ibuki leaves Sugar Smile | IXIS-C0011; §6 |
| IXIS-W-0005 | i0046–i0062 | Job outside an agency: street concert | Ibuki; Mimi | Held in secret, perhaps her last | Aria is present by chance and is moved (i0121) | IXIS-C0019, IXIS-C0023; §5.4 |
| IXIS-W-0006 | i0070–i0071 | Audition rules, as reported | Ibuki | Three rounds; filmed for television and online | Training begins | Ibuki's account; numbers are guess and rumour; §13 |
| IXIS-W-0007 | i0074–i0084, i0103 | Lesson and entry video | Mimi; Ibuki; Misora | Two weeks to the deadline | Both pass round one (i0105) | §5.5 |
| IXIS-W-0008 | i0091–i0093, i0099 | Unit after a departure | Sugar Smile | Less friction, less practice | Shinobu rallies the group | IXIS-C0014; §7 |
| IXIS-W-0009 | i0066–i0067, i0116, i0187–i0188 | Selection numbers | Aria; narration | 13,532 applicants; Tokyo 5,213 to 50; nation 160 to 16; five debut | Sets the stakes | IXIS-C0015; §13 |
| IXIS-W-0010 | i0117–i0118, i0123 | Ranking | Aria | Bib number is first-round rank; experienced contestants' online footage counts | Mimi fiftieth, Koyuki forty-ninth, Shuri fifth, Ibuki first | IXIS-C0016; §8.1 |
| IXIS-W-0011 | i0119, i0134, i0136, i0175 | Second screening procedure | Aria; fifty contestants | Rank order; introduction, one chorus, comment, dance | Mimi performs last | §8 |
| IXIS-W-0012 | i0124 | Criteria | Aria | Rough gem; imaginable future; growth since round one; not technique | Mimi receives a public question | IXIS-C0015; §8.2 |
| IXIS-W-0013 | i0177–i0188 | Third round: residential camp on a ship | Aria; the sixteen; staff | Tests every few weeks reduce the number | Leave from university and school | §13 |
| IXIS-W-0014 | i0189–i0197 | First camp task | Aria; the sixteen | Rank yourselves by discussion in two hours; no criterion | Unresolved at the end of the volume | IXIS-C0022, IXIS-C0028; §10 |

### Patterns

| ID | Proposed relation | Scope | Occurrences | Counter-instances | Competing account | Effect; related claims |
|---|---|---|---|---|---|---|
| IXIS-FP-0001 | An object contradicts a spoken evasion | V01 | i0016 (photograph); i0022 P4 (name tag); i0037 P4 (running shoes) | Later evasions (i0049, i0090 P4–P5, i0145) are exposed by a person, not an object | Convenience of plotting | Supported for Episode 1; OPEN afterwards |
| IXIS-FP-0002 | Unchanged framing repeated before or during a decision | V01 | IXIS-F-0006, IXIS-F-0013, IXIS-F-0022; also i0120 P1–P3, i0160 P2–P3 | i0017 P1–P2 is comic delay; i0027 P3–P4 times Ibuki's response to praise | A general timing device | Supported as timing; gravity depends on context |
| IXIS-FP-0003 | Faces withheld and returned | V01 | IXIS-F-0001, IXIS-F-0017; i0064 P5–i0065 P4 (Aria); i0171 (faces return) | i0174 P1, i0066 (faceless companions) | Economy of drawing | Supported where a matched view exists |
| IXIS-FP-0004 | The offered hand | V01 | i0012–i0013, i0033, i0055–i0059 (across the gutter at i0059 P2), i0060 P4, i0061 P1, i0104, i0149 P5, i0159 P1, i0164, i0180, i0182 P7 | Many conversations have no such gesture | Common gesture of the genre | Recurrence supported; no single meaning |
| IXIS-FP-0005 | Smile or joke at the moment of wanting more | V01 | i0025 P5–P8, i0029 P3, i0030 P3 (Ibuki), i0045 P4, i0145 P5, i0173 P1 | i0083 P2 and i0168 P3: smiles that cover nothing; i0197: no smile | Plain cheerfulness | IXIS-C0001, IXIS-C0003 |
| IXIS-FP-0006 | The air of a room (空気, "air, mood") | V01 | i0025 P5, i0042 P6, i0081 P1, i0125 P6, i0128 P3, i0193 P4–P5 | Outside groups the word is absent; in her spoken argument on the ship Mimi says 視線 ("eyes, gaze") (i0196 P1) | Everyday idiom | IXIS-C0009, IXIS-C0030; design LOW to MODERATE |
| IXIS-FP-0007 | Triumph followed at once by a lapse | V01 | i0073–i0074, i0174 P5, i0175 | i0061–i0064: no lapse follows | Comic rhythm | Supported as rhythm |
