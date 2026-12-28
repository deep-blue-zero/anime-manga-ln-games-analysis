---
title: "IDOL x IDOL STORY! — strip form, depicted performance and idol work"
series: idol-x-idol-story
artifact_id: IXIS_STRIP_FORM_AND_PERFORMANCE_LEDGER
artifact_type: visual_form_ledger
generation: IXIS-G1
version: "1.3"
status: canonical
authority_scope: "Strip-form, page-form, depicted-performance and idol-work schemas, with observations at the V02 horizon"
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
| Strip/panel structure verified | V01: continuous pages of one to ten panels, no four-panel strip. V02: continuous pages of one to thirteen panels, no four-panel strip | Strip fields stay empty; recheck each volume |
| Page layout, reading order and colour verified | V01: right to left; spreads i0010–i0011 and i0066–i0067; colour i0001, i0003–i0006, i0066–i0067, i0200–i0201. V02: right to left; no two-page spread recorded; colour i0001, i0003–i0004, the jacket and the character sheets; printed folio equals image number minus two | Edition-specific; V03–V12 unverified |
| Inspected form instances | 43 | Consequential instances only |
| Depicted performance records | 18 | Poses, lettering and listeners; no heard quality |
| Lettering / assertion / audience records | 24 / 24 / 12 | Selected; not a full transcription |
| Idol-work event records | 28 | As the pages state them |
| Running-gag or motif patterns | 14 | Assessed within V01 and V02 |
| Audio, adaptation or other-franchise comparison | OUT_OF_SCOPE | No heard-sound, adaptation or cross-franchise claim |

This ledger preserves strip-level and page-level form, page-based performance evidence and depicted idol-work events. Full reading or study prose owns the explanation of effect; a row cannot make a pattern true by naming it. If inspection shows no strip format, the strip fields stay empty and the decision is recorded in the history table.

<a id="current-index"></a>

## Current index

State at V02 i0191. The index routes to the latest records so that a later reading need not load the whole ledger. It carries no evidence of its own, and it does not replace the rows, histories or limits below.

| Pattern | Subject | Latest result | Open point for the next volume |
|---|---|---|---|
| IXIS-FP-0001 | An object contradicts a spoken evasion | Recurs at V02 | Whether later evasions are exposed by things or by persons |
| IXIS-FP-0002 | Unchanged framing around a decision | Supported as timing at V02 | None |
| IXIS-FP-0003 | Faces withheld and returned | Mixed at V02 | Whether the face of the Futaba sisters' mother is ever shown |
| IXIS-FP-0004 | The offered hand | Recurrence supported; no single meaning | None |
| IXIS-FP-0005 | Smile or joke at the moment of wanting more | Manner recurs at V02 without cancelling a wish | OPEN: what happens when others refuse what Mimi wants (IXIS-C0001) |
| IXIS-FP-0006 | The air of a room | Not supported in V02 | OPEN: whether 空気 ("air, mood") returns in that sense (IXIS-C0030) |
| IXIS-FP-0007 | Triumph followed at once by a lapse | Supported as rhythm at V02 | None |
| IXIS-FP-0008 | A wish named, tested or asked for by another | Three dissimilar cases, LOW to MODERATE | OPEN: recurrence, and cases in which asking fails (IXIS-C0031) |
| IXIS-FP-0009 | Help of which the helper is not told | Supported at V02 | OPEN: whether Mimi learns of it (IXIS-C0032) |
| IXIS-FP-0010 | 納得 ("acceptance") from verdict to decision | Recurrence HIGH; design OPEN | OPEN |
| IXIS-FP-0011 | Lattice of light behind a performer | General sign; no private link | Which performers receive it on the stage of the team test |
| IXIS-FP-0012 | センター ("centre") as contested, unclaimed or lost | OPEN | OPEN: the part in Mimi's team; Yuri's lost place (IXIS-Q0026, IXIS-Q0027) |
| IXIS-FP-0013 | Adults cut at the head | Supported as recurrence at V02 | None |
| IXIS-FP-0014 | Self-measure by kind of person | Supported as recurrence at V02 | Whether Mimi restates the verdict on her gift (IXIS-Q0017) |

| Record type | Records at V02 | Where to look first |
|---|---|---|
| Page form | IXIS-F-0023 to IXIS-F-0043 | Time marked by lettering IXIS-F-0042; voice over another's picture IXIS-F-0023; screen to room IXIS-F-0032 |
| Depicted performance | IXIS-DP-0010 to IXIS-DP-0018 | Karin 0010, 0011; Hitoe 0012; Ritsu 0013; the thirteen others 0014; Anon 0015; Shuri 0016; Suzu 0017; Mimi on a screen 0018 |
| Lettering and lyrics | IXIS-L-0015 to IXIS-L-0024 | The one lyric of "Hoshimichi" 0015, 0016 |
| Assertions and responses | IXIS-PA-0015 to IXIS-PA-0024; IXIS-AR-0008 to IXIS-AR-0012 | Karin IXIS-PA-0015, 0016; Shuri and Anon IXIS-PA-0019, IXIS-AR-0011; the two set songs IXIS-PA-0024 |
| Idol work | IXIS-W-0015 to IXIS-W-0028 | Rules of the team test IXIS-W-0020 to 0022; hidden condition IXIS-W-0018; Tsumugi's staying IXIS-W-0028 |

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
| IXIS-FH-003 | 2026-12-28 | Recorded V02 inspection, repeating for V02 the checks of IXIS-FA-001 to IXIS-FA-003, and appended the V02 records | All 217 images inspected at native size, i0192–i0217 as paratext. V02 is continuous-page manga; the fixed-frame pages i0117–i0118 are a depicted camera and not a strip. Strip fields stay empty. V03–V12 NOT_INSPECTED. No performance quality is certified |

## Record tables

The witness is IXIS-JP-V01-W01, strip NONE; all image locators in the rows below belong to V01. Section marks (§) refer to the [V01 reading](readings/IXIS_V01_DEEP_READING.md). Quotations were read at native size by the principal; line breaks and punctuation width are normalised. English renderings are the analyst's. Later volumes append rows to the same tables and name their volume in the locator.

A row whose locator begins with "V02" belongs to IXIS-JP-V02-W01, strip NONE, and every image locator in it is of V02 unless V01 is named; in the pattern table the scope column decides. Section marks written "V02 §n" refer to the [V02 reading](readings/IXIS_V02_DEEP_READING.md). The V02 quotations were read at native size by the principal and compared by script with the page notes.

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
| IXIS-F-0023 | V02 i0019 P3–P4; i0104 P2–P4; i0170 P3 | One person's words are laid across the picture of another whom they concern: the mother's on talent over Karin, Hitoe's praise of Anon over Shuri's face and hands, the doctor's report over the waiting sisters | Voice and image from two places or addressees | Lets the reader see whom a sentence touches. INFERENCE, HIGH for the binding; the first and third subjects cannot hear | Economical montage | IXIS-C0035, IXIS-C0039; V02 §7.1, §10.1, §20 |
| IXIS-F-0024 | V02 i0021 P1–P2 | Karin's profile at a microphone, then the same profile at six with an ice cream; P3 pulls back to a film studio | Match cut; reveal | Opens the memory and shows delight as a performance. INFERENCE, MODERATE | Plain transition; the pages that follow show warm praise and a private reason for acting (V02 i0022–i0023) | IXIS-C0035; V02 §7.1 |
| IXIS-F-0025 | V02 i0048 P5–i0051 P3 | A hand stopped over the cards alternates with the monitor room | Crosscut; page turn after i0051 P4 | Makes one choice wait on two decisions. INFERENCE, HIGH | Suspense device | IXIS-W-0017, IXIS-W-0018, IXIS-C0034; V02 §6.1, §20 |
| IXIS-F-0026 | V02 i0040; i0054–i0055 | Thirteen tilted cells, one for each remaining performer; then upright cells of equal size, one for each rank | Grid of equal cells | Compresses, and gives each entrant the same space at the moment of being ranked. INFERENCE, MODERATE | Economy with a large cast | IXIS-DP-0014; V02 §5.5, §18 |
| IXIS-F-0027 | V02 i0055 end–i0056 P2 | Aria's silent profile stands between "fifteenth" and the name Suzu | Inserted reaction panel at a page turn | Joins the wait to the person who set the condition. INFERENCE, HIGH | Ordinary delay | IXIS-C0034; V02 §20 |
| IXIS-F-0028 | V02 i0065 P1–P2 | One doorway scene divided by a gutter, Mimi and Tsumugi on one side, Ibuki and Yuri on the other | Gutter through a continuous scene | Enacts the parting. INFERENCE, MODERATE to HIGH | Ordinary division of a wide view | IXIS-W-0019; V02 §6.2 |
| IXIS-F-0029 | V02 i0069 P1–P4 | Eight people shouting below; a quiet cabin above, with Ibuki small behind balcony glass, palm on the pane | Crosscut between decks | Sets company below against solitude above. OBSERVATION of composition; effect INFERENCE, MODERATE | Karin stands turned away below; not a claim about happiness | IXIS-FP-0011; V02 §6.2 |
| IXIS-F-0030 | V02 i0072 P4; i0079 P4 | Koyuki on black ground, hand at her chest, in the disclosure and again at the hedged relief | Repeated ground and gesture | Ties the relief to the earlier pain. INFERENCE, HIGH | General shorthand for inward states | IXIS-C0037; V02 §8 |
| IXIS-F-0031 | V02 i0087 P4; i0090 P1–i0091 P1 | Karin frontal with "I came here to win"; Mimi on her feet with "our team", completed over a page turn; stacked cells of alarmed faces beside her | Paired declarations; page turn | Sets a singular subject against an unasked plural. OBSERVATION of wording; pairing INFERENCE, MODERATE to HIGH | Two ordinary climaxes | IXIS-C0045; V02 §9.1 |
| IXIS-F-0032 | V02 i0095 P2–P3 | A circle of four from above on a monitor, then the same circle directly | Screen to room | Passes from the watchers' view into the scene. INFERENCE, MODERATE | Convenient scene change | IXIS-C0028; V02 §16, §20 |
| IXIS-F-0033 | V02 i0109 P3–P4 | The name Mimisuke in Ibuki's thought, then in Koyuki's voice in an empty room below | Bridge by a word | Two people turn to one person at the same moment. INFERENCE, MODERATE to HIGH | Scene bridge only | IXIS-C0039; V02 §20 |
| IXIS-F-0034 | V02 i0117–i0118, then i0119 P1 | Two pages of four equal wide cells on black, Suzu facing out; after the page turn, a huge present-tense cry | Fixed frame of a depicted camera; page turn | Shows the making of a self-presentation and sets hope against the present. INFERENCE, HIGH. Not a four-panel strip | None strong | IXIS-PP-0008, IXIS-C0038; V02 §11.1, §20 |
| IXIS-F-0035 | V02 i0123 P2–P6 | Mocking words in ragged black blots without tails beside four faces with closed mouths | Balloon form; narrow cells | Presents what Suzu hears in the faces. INFERENCE, MODERATE to HIGH; the snicker of P2 UNRESOLVED | Some of it was really whispered | IXIS-L-0018, IXIS-C0038; V02 §11.1 |
| IXIS-F-0036 | V02 i0134 P4–i0135 P1 | Ibuki's thought about girls with black hair, a large sneeze, and Mimi wiping her nose on the next page | Bridge by a gag across a page turn | Links the thought to Mimi by arrangement and not by words. INFERENCE, HIGH | Idiom of being talked about | IXIS-C0040; V02 §12, §20 |
| IXIS-F-0037 | V02 i0137 P5–i0141 P6 | Suzu in shade and Mimi in light, with a visible edge between them at i0139 P2; the shade lifts in i0141 P1 and is gone at P6 | Light as division | Supports a change already given in words. INFERENCE, MODERATE | Position of the lamps | IXIS-C0038; V02 §20 |
| IXIS-F-0038 | V02 i0138 P2–P3 | Mimi winking on a telephone screen, then Mimi in the room with loose hair and a quiet smile | Match by smile | Places performer and person together for Suzu. INFERENCE, HIGH | Contrast of glamour and fatigue only | IXIS-DP-0018, IXIS-C0038; V02 §11.3, §18 |
| IXIS-F-0039 | V02 i0025 P2–P3; i0155 P2–P4; i0177 P1–P3; i0185 P1–P2 | Near-identical cells of one face or bed | Repeated frame | Draws waiting on an answer or a relief. INFERENCE, HIGH as timing | General timing device | IXIS-FP-0002; V02 §20 |
| IXIS-F-0040 | V02 i0168; i0179 P4; i0188 P3–i0189 | Standing adults are cut at the head: the sisters' mother in memories, Karin's mother and Yuri around the seated Tsumugi | Cropped figures | Keeps the weight on the child or on the one who crouches. INFERENCE, MODERATE | Framing by the height of the child | IXIS-FP-0013; V02 §20 |
| IXIS-F-0041 | V02 i0182 P3 | Yuri's very large silent face, one side in slanting shadow | Silent panel | Holds a reaction without naming it. OBSERVATION, HIGH; its content UNRESOLVED | None | IXIS-C0042; V02 §13.2 |
| IXIS-F-0042 | V02 i0186 P3–i0190 | After the team's promise a memory follows, first on white ground in serif lettering, then on black ground | Order of telling; lettering as time marker | Sets a promise against a warning given before it. OBSERVATION of order, HIGH; effect INFERENCE, HIGH | A reader may take it for the next event | IXIS-C0042, IXIS-C0026; V02 §13.3, §20 |
| IXIS-F-0043 | V02 i0190 P1–P2 | Yuri as a child holding back tears, then the grown Yuri's quiet smile over her sister's shoulder | Matched faces across time | Offers the old loss as a ground for the present hold. INFERENCE, MODERATE | Simple return from memory | IXIS-C0042; V02 §13.3 |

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
| IXIS-DP-0010 | V02 i0020 | Karin; lounge stage | Hand open at her chest, hair spread to both sides, a lattice of white light; four listeners in a strip below | One singing pose | Song, words, sound, everything between | No lyric, note or caption is printed; V02 §18 |
| IXIS-DP-0011 | V02 i0028 | Karin; lounge stage | P1 frontal, arms raised behind the head, eyes left white, faint smile; P2 turned away, one leg lifted, hair flung | Two poses in two tall wordless panels | The dance between them; the audience | Skill is asserted by watchers only; V02 §18 |
| IXIS-DP-0012 | V02 i0033–i0034 P4 | Hitoe; lounge stage | Crossed spread hands before the face; an open hand thrust at the reader; notes bursting out in jagged balloons; later an open mouth before a lattice of light | Three poses | Order of dance and song beyond her request to dance first | The notes are a listener's impression made visible (V02 i0034 P3); V02 §18 |
| IXIS-DP-0013 | V02 i0039 P1, P4 | Ritsu; lounge stage | Singing with open eyes and small bursts of light; one dance pose | Two poses | Everything between | Skill is asserted by peers; V02 §18 |
| IXIS-DP-0014 | V02 i0040 | The thirteen other entrants; lounge stage | One tilted cell and one caption each; Suzu bent, eyes shut | One pose each | Whole performances | A compression; nobody comments on Mimi's or Ibuki's; V02 §18 |
| IXIS-DP-0015 | V02 i0106 P1 | Anon; terrace of the upper deck | Eyes shut, mouth wide, arms a little apart; three round-edged balloons, the last very long | One singing pose with three lines | Sound | The last line ends in a full stop; V02 §18 |
| IXIS-DP-0016 | V02 i0107 P4–i0108 P2 | Shuri; as above | One hand on her belly; profile with stretched mouth and speed lines; last line in a burst balloon; coughs over an empty panel | Start, climax, coughs | Sound | Draws strain on the last line, which is printed complete, and coughs after it; shows nothing about pitch; V02 §18 |
| IXIS-DP-0017 | V02 i0123 P1–i0124 P1 | Suzu; second screening, Sendai (past) | Cut greeting; body small and shaking across narrow cells; an open mouth with broken syllables | Beginning of the greeting; voice failing | Whether she performed afterwards | The pages do not say how the turn ended; V02 §11.1 |
| IXIS-DP-0018 | V02 i0138 P2 | Mimi in STELLA, on a telephone screen (past) | Wink, V-sign at the eye, microphone, star earrings, white ruffled costume; two members at the edges | One still | The performance itself | The only image of her performing in V02 outside the grid; V02 §18 |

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
| IXIS-L-0015 | V02 i0106 P1 | 「止まらないこの想いが」「止められないこの憧れが」「途を照らすよ――。」 ("This feeling that won't stop / this longing that can't be stopped / will light the way——.") | EXACT_VERIFIED | Lyric | Sung by Anon; song 星途 (Hoshimichi) by INFERENCE, HIGH | The only lyric quoted in V02; V02 §10.1, §18 |
| IXIS-L-0016 | V02 i0108 P1–P2 | 「途を照らすよ――」 ("will light the way——"), burst balloon, no full stop; then 「ケホッ」 (a cough) twice | EXACT_VERIFIED | Lyric; sound effect | Sung by Shuri; the coughs are hers by sequence | Drawn strain, no verdict; IXIS-DP-0016 |
| IXIS-L-0017 | V02 i0091 P3 | 「トクン」 ("ba-dump") | EXACT_VERIFIED; reading of the handwriting MODERATE to HIGH | Sound effect, handwritten | Koyuki's heart, by position | Being moved or smitten; no ground for a romance label; V02 §8, §14 |
| IXIS-L-0018 | V02 i0123 P2–P6 | 「友達いなさそう」 ("Looks like she's got no friends"), with others of the same kind | EXACT_VERIFIED | Unattributed words in tailless blots | Heard by Suzu; spoken by nobody shown | Echoes in other words what she cut from her video, 「私友達いなくて」 ("I have no friends, so") (i0117 P2); IXIS-F-0035; V02 §11.1 |
| IXIS-L-0019 | V02 i0092, i0116, i0144, i0166 | 「オフショット」 ("off-shots") in the first post; four posts in all | EXACT_VERIFIED | Diegetic writing, official account | Signed by Aria, Hibana, Shuri and Suzu | Public layer; no reader comments are shown; IXIS-W-0027; V02 §16 |
| IXIS-L-0020 | V02 i0062 P1, P3 | 白星組 ("White Star group"), 黒星組 ("Black Star group") | EXACT_VERIFIED | Group names in speech | Aria | Aria glosses the groups as 勝者 ("winners") and 敗者 ("losers"); that white and black stars mark a win and a loss in sumo is general knowledge and is not stated on the page; IXIS-W-0019; V02 §6.2 |
| IXIS-L-0021 | V02 i0188 P2 | 「ダメな子なんだから」 ("because you're a hopeless child"), dots of emphasis beside ダメ ("no good") | EXACT_VERIFIED | Speech, serif lettering | Yuri, HIGH | The emphasis is printed; its tone is not; IXIS-C0042; V02 §13.3 |
| IXIS-L-0022 | V02 i0139 P3 | 「助けて」「ミミ助」 ("Help me / Mimisuke") | EXACT_VERIFIED | Thought, large caption | Suzu | The character 助 ("help") stands in both; design INFERENCE, MODERATE to HIGH; V02 §11.3 |
| IXIS-L-0023 | V02 i0142 P2 | 「そっちの様子はどう?」 ("How are things over there?"), with 17:29 beside it and no read mark; the item before it is marked 既読 ("read") 7:54 | EXACT_VERIFIED | Screen text | Sent by Ibuki; no addressee shown | Mimi by INFERENCE, HIGH; IXIS-Q0024; V02 §12 |
| IXIS-L-0024 | V02 i0175 P4 | 「おうぼ」 ("apply") | EXACT_VERIFIED | Handwritten board | Tsumugi, for Yuri | Comic persistence; V02 §13.2, §21 |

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
| IXIS-PA-0015 | V02 i0045 P1–P5 | Hibana; Ibuki | Karin's song and dance are accurate and she has looks and flair, but she seems not to look at them; it feels like being left behind | Fellow contestants acting as judges; Ibuki completes Hibana's sentence | Agrees with Mimi's earlier thought (i0029). Contrary: she faces her listeners at i0027 and looks out of the page at i0028; Aria wanted to support her (i0018). IXIS-C0036 |
| IXIS-PA-0016 | V02 i0029 P2–P4 | Mimi (MODERATE to HIGH) | Accurate, visibly the fruit of effort; as if she cannot see us; for whom is she dancing? | Thought of an experienced performer | The reader knows an answer (i0024–i0027). IXIS-C0036 |
| IXIS-PA-0017 | V02 i0034 P2–P4, i0035 P1 | Mimi | Hitoe is not merely accurate; sound seems to come from her body; she looks as if she is having fun; ready to debut | Thought and speech of a listener who calls it an illusion | The mother calls her "our ace" (i0032 P1) |
| IXIS-PA-0018 | V02 i0039 P2 | Hibana | Astonished that the company's trainees are at such a high level | Peer | Said of Ritsu's performance |
| IXIS-PA-0019 | V02 i0044 P1–P4 | Ibuki; Mimi | On dance alone Shuri would be first, on singing alone Anon; Shuri's singing has improved a great deal | Fellow contestants acting as judges | Fits i0106–i0108 in part: Anon keeps the centre |
| IXIS-PA-0020 | V02 i0030 P2–P4 | Karin's mother | Aria at fourteen was a star before her debut; everything about it is different | Former manager (INFERENCE); one overwhelming case | Aria: it is fine to be different (i0031 P1) |
| IXIS-PA-0021 | V02 i0019 P1 | Aria | Even top-level song and dance are ruined if the performer has no appeal | Judge, defending a decision | Beside growth and an imaginable future at V01 i0124. IXIS-C0015 |
| IXIS-PA-0022 | V02 i0114 P4–i0115 P1 | Max Takeyama | The Black Stars are there because they lack the basics; copying choreography goes only so far | Trainer; comic delivery | The judges ranked on other grounds (i0046, i0061); he praises them all afterwards (i0135 P2) |
| IXIS-PA-0023 | V02 i0104 P1–P4 | Hitoe | Anon's voice gives assurance for the most visible part | Leader and trainee | Later compared by a test of her own choosing (i0105 P5) |
| IXIS-PA-0024 | V02 i0084 P4–i0085 P2 | Aria | "Pepper Berry" is lower in difficulty; "Hoshimichi" needs high notes and dance technique, and will probably be rated highly if the singing is mastered | Organiser | A forecast with でしょう ("probably"); the songs are not yet performed |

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
| IXIS-AR-0008 | V02 i0020 P2, i0027 P2, i0029 | The three judges and Mei to Karin | Open mouths, a level look, applause; then stiff faces and doubt | Admiration and distance together; four listeners only |
| IXIS-AR-0009 | V02 i0035 P2–P3 | Karin to Hitoe | Face in tone, brows knit, lips drawn tight | Envy, shame or resolve; no words |
| IXIS-AR-0010 | V02 i0053–i0058 | The sixteen to the ranking | Pride, surprise, relief, dismay; no opinion when asked (i0057 P1–P3); Karin's outburst at Koyuki | Order of announcement; most faces shown once |
| IXIS-AR-0011 | V02 i0107 P1, i0108 P3–P4 | The team to Anon and to Shuri | All three clap for Anon; only Anon is drawn clapping for Shuri | Politeness; no verdict is spoken |
| IXIS-AR-0012 | V02 i0102 P2–P3 | Mei to Karin and Urara | Admires them for their numbers of followers and asks how to shine like that | Follower count is her measure; she plays down her own stage experience |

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
| IXIS-W-0015 | V02 i0006–i0015 | Selection procedure | The sixteen; Ritsu as chair | Three judges of their own number (eight votes), against lots (five) and a vote by all (three) | Mimi, Ibuki and Hibana become judges | IXIS-C0022; V02 §5 |
| IXIS-W-0016 | V02 i0017–i0041 | Performance session run by contestants | The sixteen; staff watch by monitor | Self-introduction, song and dance; Mimi renames the "judging" | Material for the ranking; all names become known | IXIS-DP-0010 to IXIS-DP-0014; V02 §5.3, §18 |
| IXIS-W-0017 | V02 i0042–i0057 | Ranking | Mimi, Ibuki, Hibana | Skill, and also whether a performance reaches those who watch | Order from Hitoe to Koyuki; the judges eighth, tenth and twelfth | IXIS-C0033; V02 §5.4, §5.5 |
| IXIS-W-0018 | V02 i0050–i0051 | Rule changed in private | Aria; Karin's mother objects | If there is favouritism, the last is eliminated, as a "matching pain" for a group that wants a cosy arrangement; eliminations had been planned to begin with the next stage | Condition not met; contestants not told | IXIS-C0034; V02 §6.1 |
| IXIS-W-0019 | V02 i0062–i0068 | Assignment of quarters | Aria; Karin's mother as guide | First to eighth on the upper floors (White Stars); ninth to sixteenth on floors one to five (Black Stars), in one room | Two pairs are parted; the Black Stars cannot use the Wi-Fi they detect, and a contestant, most probably Hibana, infers that the White Stars can (i0081 P5–P7), a rule that no staff member is shown stating | IXIS-C0031; V02 §6.2 |
| IXIS-W-0020 | V02 i0082–i0084 P3 | Rules of the next test | Aria | Four teams of four before about 700 of the public; audience vote for teams, then staff assessment for individuals; last eliminated; members of the first team exempt | Fear of elimination; ties safety to a team | IXIS-C0031, IXIS-C0015; V02 §6.3, §17 |
| IXIS-W-0021 | V02 i0084 P4–i0085 P2 | Set songs | Aria | "Pepper Berry" and "Hoshimichi", with stated demands | Mimi's choice carries a risk | IXIS-PA-0024, IXIS-C0045; V02 §9.1 |
| IXIS-W-0022 | V02 i0085 P3–i0094 P1 | Leaders, rights, teams | Aria; Hitoe, Ritsu, Karin, Mimi | First and ninth choose members, second and tenth the song; two weeks | Karin takes 11 to 13; Mimi has 14 to 16 and chooses "Hoshimichi"; Hitoe takes 4, 7 and 8 | IXIS-C0035, IXIS-C0045; V02 §7.3, §9.1 |
| IXIS-W-0023 | V02 i0103–i0109 | Division of parts; internal test | Hitoe's team | Part A is the centre and singing comes first, though the dancing stands out in many places too (Hitoe, i0104 P5) | Anon keeps it, by INFERENCE, HIGH; Shuri weeps | IXIS-C0039, IXIS-C0043; V02 §10.1 |
| IXIS-W-0024 | V02 i0095 P3–P4, i0110–i0113 | Division of parts | Mimi's team | Mimi asks for wishes; nobody claims part A; she offers to take it | Unsettled when the trainer enters | IXIS-Q0026; V02 §9.3 |
| IXIS-W-0025 | V02 i0113–i0115, i0119–i0121, i0128–i0136, i0141 P1, i0161 | Lessons | Max Takeyama; vocal trainer; White-side trainer | Foundation lesson every day (Mimi's report); first learn the choreography each in her own way (Hitoe) | Suzu falls; Shuri teaches | V02 §17 |
| IXIS-W-0026 | V02 i0121 P4–i0125 P1 | Second screening, Sendai (past) | Suzu; Aria | Ten entrants; ranked by first round | First-ranked Suzu freezes and passes without a stated reason | IXIS-C0038; V02 §11.1 |
| IXIS-W-0027 | V02 i0092, i0116, i0144, i0166 | Publicity | Official account; Aria, Hibana, Shuri, Suzu | Off-shots of candidates; requests invited (Aria) | Public faces before the public vote | IXIS-PP-0008, IXIS-PP-0009; V02 §16 |
| IXIS-W-0028 | V02 i0170–i0183 P2 | Decision on an illness | Aria; Karin's mother; doctor; the Futaba sisters | Known asthma would have prevented an invitation; no elimination if she wishes to go on; she must tell her team herself | Tsumugi stays | IXIS-C0044, IXIS-C0042; V02 §13.2, §17 |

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
| IXIS-FP-0008 | A wish is voiced or a decision reached after another person names it, tests it or asks for it | V02 | i0105 P1 (Ibuki names Shuri's wish); i0140 P4 (Mimi asks Suzu whether she could be at peace with quitting); i0179 P3 and i0181 P1 (Aria asks Tsumugi what she wants) | An examiner asks Karin and gets no answer (i0026 P5–P6); nobody asks Yuri, who acts; Mimi binds her team without asking (i0090); Shuri keeps the role she had | Plot convenience; persons already inclined to the change | Three dissimilar cases; recurrence and design INFERENCE, LOW to MODERATE. IXIS-C0031, IXIS-CR-0025 |
| IXIS-FP-0009 | Help reaches something of which the helper is not told | V02 | i0079 (Koyuki); i0141 (Suzu); i0182 P1 (Tsumugi) | Ibuki is told and thanked (i0133); Mimi knows that she comforts Tsumugi later (i0185) | Dramatic irony of a usual kind | Supported. IXIS-C0032 |
| IXIS-FP-0010 | 納得 ("acceptance", being satisfied that something is right) passes from verdicts of others to a decision about oneself | V01–V02 | V01 i0120 P5, i0194; V02 i0058 P1 and P6, i0080 P4, i0088 P6, i0140 P4 | Koyuki's acceptance is calm and not a lack of will | Common word | Recurrence HIGH; design OPEN. IXIS-C0038 |
| IXIS-FP-0011 | A lattice of light stands behind a performer who holds a listener's attention | V01–V02 | V01 i0167, i0169 P1; V02 i0020 P1 (Karin), i0034 P4 (Hitoe) | Anon's chorus has sky and sea instead (i0106) | Stock glitter | Removes its value as a private link between Ibuki and Mimi. IXIS-C0018, IXIS-F-0019 |
| IXIS-FP-0012 | センター ("centre") marks a wish that is contested, unclaimed or lost | V02 | i0103–i0109; i0112 P4; i0189 P1 | The word is also plain team vocabulary (i0104 P1) | No character draws the link | OPEN. IXIS-Q0026, IXIS-Q0027 |
| IXIS-FP-0013 | Adults whose decision weighs on a child are cut at the head | V02 | i0168; i0188 P3–i0189; i0179 P4 | Karin's mother has a full face in most scenes; the groom at i0072 P3 is faceless for another reason | Framing by height | Supported as recurrence. IXIS-F-0040 |
| IXIS-FP-0014 | Self-measure by kind of person | V01–V02 | V01 i0045 P4; V02 i0119 P3 and i0124 P2 (Suzu); i0174 P4 (Yuri); i0176 (Tsumugi, by her body); i0148 P3 (Hitoe, by character) | Suzu turns 私みたいな ("like me") into a reason to go on (i0141 P5); Mimi says "yet" (i0111 P1) | Modest idiom | Supported as recurrence; the reversal at i0141 is the informative case. IXIS-C0038 |

#### Check of the V01 patterns on V02

The V01 rows IXIS-FP-0001 to IXIS-FP-0007 stand as written; this table adds what V02 shows. All locators are of V02.

| Pattern | V02 occurrences | V02 counter-instances | Result at V02 |
|---|---|---|---|
| IXIS-FP-0001 | i0163 P5–i0165 (a dropped inhaler after "I'm all right"); i0060 P1–P4 (the list that Aria does not need) | i0128 P2 (Suzu's "I'm fine") and i0134 P3 (Ibuki's "it's nothing") are never exposed | Recurs; no longer confined to V01 Episode 1 |
| IXIS-FP-0002 | i0025 P2–P3, i0155 P2–P4, i0177 P1–P3, i0185 P1–P2 | i0130–i0131: a silent look prepares a question without a repeated frame | Supported as timing |
| IXIS-FP-0003 | i0015 P2 (Mimi's hidden face during the vote, by the rule of i0009 P5); i0024 P1 (the mother's uncovered face) | i0168, i0188 P3–i0189: the sisters' mother is never given a face | Mixed; withholding without return now occurs |
| IXIS-FP-0004 | i0008 P3 (Hibana), i0125 P2–P4 (Mimi to Suzu), i0177 P6 (the sisters), i0179 P1 (Aria) | i0140: Mimi offers a question and no hand | Recurrence supported; no single meaning |
| IXIS-FP-0005 | i0052 P4, i0098 P1, i0112 P4 (Mimi) | i0091 P1, i0140 P4: she says what she wants or asks without a smile | The manner recurs; in V02 it does not cancel the wish. IXIS-C0001 |
| IXIS-FP-0006 | None: 空気 ("air") occurs in the literal sense (i0172 P5) | i0105, i0136: they act on one person and not on a room | Not supported in V02. IXIS-C0030, IXIS-CR-0034 |
| IXIS-FP-0007 | i0122–i0124 (Suzu's conceit, then her frozen voice); i0059 P3–i0060 (Aria's return, then her slip) | i0091: no lapse follows the vow at once | Supported as rhythm |
