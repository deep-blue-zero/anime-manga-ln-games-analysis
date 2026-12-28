---
title: "The Rose of Versailles — depicted history, framing and page form"
series: the-rose-of-versailles
artifact_id: ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER
artifact_type: historical_context_and_visual_form_ledger
generation: ROV-G1
version: "1.6"
status: canonical
authority_scope: "Depicted-history, outside-context, chronology, narration, account, action, framing, disclosure, page-form, monologue, rendering, lettering and pattern schemas, controls, corrections, history and rose tables through volumes 01-03; the records are in ledgers/"
source_boundary: "Japanese volumes 01-03 accepted; nothing later admitted"
canonical_home: series/the-rose-of-versailles/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Depicted history, framing and page form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Setting named by the pages | French royal court from 1770, with Vienna and Paris | No revolution is shown to V03/i0208; the narration names the French Revolution ahead of the story (V02/i0059, V03/i0167); dates and names stand as the work presents them |
| Referent of ばら established | OPEN after volume 03; ばら names no person in volume 03, and V02/i0097, quoted flattery, remains the one place that says it of a person, Antoinette | Open question ROV-Q-0001; the title and adaptations are not evidence |
| Depicted-history records | 35 | What the pages name or show, by channel |
| Outside-context notes | 4 | No outside historical knowledge supports a claim |
| Chronology and historical-narration records | 34 / 35 | Dates and ages as printed; narration kept apart from character knowledge |
| Account records | 63 | Each account stays with its source |
| Action records | 20 | What the page shows, and what it reports |
| Framing records | 27 | No single work-level stance is claimed |
| Disclosure and prolepsis records | 25 | Narrated anticipation earns the analyst no credit |
| Page layout, reading order and colour verified | Volumes 01–03: right to left, facing pages, even images on the right; colour on V01/i0001–i0004 and i0195, V02/i0001–i0005 and i0192, V03/i0001–i0003 | Edition-specific; volumes 04–09 are checked at admission |
| Inspected form, monologue and rendering instances | 46 | Selected instances, not a census |
| Motif or imagery patterns, including roses | 17 | Counter-instances recorded with each |
| Historical accuracy | OUT_OF_SCOPE | No accuracy finding is ever made |
| Anime, film, stage, reception or summary comparison | OUT_OF_SCOPE | No external event, line, costume, motive, outcome or stance claim |

This ledger keeps linked kinds of evidence retrievable together: what history the pages name and show and through which channel; when each scene is set and how the narration presents history; what accounts, rumours and documents claim and how they agree or differ; what crowds, fights and executions the pages show; how the work frames the court, the monarchy, the revolution, class and gender roles; and the page devices, monologue and rendering registers that carry each depiction and disclosure. Full reading or study prose owns the explanation; a row cannot make an event, an account, a stance or a pattern true by naming it. The first-volume review of 2026-12-28 kept every home: chronology is confirmed with an order basis, historical narration and account are revised, and the action home is limited to armed force, crowds under control, beatings, arrests and deaths.

## Historical-context boundary

Named history is page evidence of what the work depicts. A depicted-history record states what the page names or shows and the channel that carries it; it never states whether the depiction is historically accurate, and no field exists for that. General historical knowledge an analyst used to frame a question is recorded as an outside-context note, linked to the question it framed, and is never cited as support for a claim. A real person named on the page is recorded as the work's figure. Where the pages themselves dispute a rumour, a public account or an official version, that dispute is an in-world account conflict, recorded as such. Historical narration captions are the work's presentation of history and are recorded as NARRATOR_PRESENTATION, never as verified fact and never as a character's knowledge.

## Record schemas

| Record / key | Required fields |
|---|---|
| Depicted history `ROV-H-nnnn` | What the page names or shows (court, office, institution, event, date, place, document, policy, unit, real person); channel (narration caption, dialogue, account, letter or document, map or genealogy, apparatus, image only); first locator and horizon; who in-world asserts it and with what knowledge; LABEL_ONLY where a name is applied without the page establishing what it refers to; related chronology, account, action, framing and claim records. No accuracy field |
| Outside context `ROV-OC-nnnn` | The general historical or other outside knowledge used; why it was used; the question it framed (question ID); the analyst who supplied it; statement that it supports no claim. Recognition of a printed name as historical is recorded here and nowhere as evidence. Never cited as evidence |
| Chronology `ROV-T-nnnn` | Exact locator range; depicted time and its markers with source layer (caption date, dialogue, document, apparatus, inferred); elapsed-time or time-skip marker; ages shown; flashback or recollection with its teller and depicted time; device that marks the shift; ambiguity; order_basis: DATED (a printed date), PAGE_ORDER (place in the volume only) or INFERRED (reckoned from ages or other printed facts) |
| Historical narration `ROV-HN-nnnn` | Exact caption region; what the narration asserts about history; date markers; relation to the adjacent scene, one or more of DATES, SUMMARIZES (covers events in place of scenes), INTERPRETS (judges or explains), ANTICIPATES (looks ahead), BRIDGES (joins two scenes) and DIFFERS_FROM_SCENE (says something other than the scene shows), the main one first; relation_note for commentary; whether it anticipates a later outcome (prolepsis, with what it anticipates); whether any character on the page shares that knowledge; quote status; related depicted-history and disclosure records |
| Account `ROV-A-nnnn` | Source (named person, rumour, letter, pamphlet, newspaper, decree, petition, song); audience; issued_in_the_name_of; actual_author, as the pages show or leave it open; what is claimed; source's basis (WITNESSED, HEARD, DOCUMENT, INFERRED, SELF_REPORT, UNSTATED), where SELF_REPORT is a person's own thought or statement about himself or herself and the lead row stands in the person ledger; stated and possible motives; what the page shows of the matter (SHOWN_AS_TOLD, SHOWN_DIFFERENTLY, REPORTED_ONLY); omissions marked by the page; agreement or conflict with other accounts (IDs), preserved unharmonized; locators; related person, knowledge, vital-status and claim records |
| Action `ROV-X-nnnn` | Only armed force, crowds under control, beatings, arrests and deaths; other conduct belongs to the person ledger. Who, in which unit, household or group as named; orders or demands and who gave them, as shown or told; what the page shows of the crowd, fight, duel, arrest or execution; outcome SHOWN or REPORTED_BY; locators; related person, vital-status, page-form and framing records |
| Framing `ROV-FR-nnnn` | What is framed (a ruler, the court, aristocracy, the people, poverty and privilege, a revolt, an execution, loyalty, duty, gender roles, love, death); channel (character speech or thought with the holder named, narration or caption, apparatus, page form or rendering register); the proposed framing, stated descriptively; rival readings of the same material; counterexamples; whether the record concerns a character's view, the narration's presentation or a candidate work-level pattern; analyst EVALUATION, if any, in its own field and never merged with description |
| Disclosure `ROV-D-nnnn` | What is disclosed; to whom (named character, reader only, both); channel (dialogue, account, letter or document, flashback, narration, page turn, apparatus); first locator and horizon; earlier details now read as preparing it, each marked PROSPECTIVELY_FLAGGED (with its freeze reference) or RETROSPECTIVE; REVEALED_NOT_NEW where it concerns the past; affected knowledge, vital-status, account and claim records |
| Page/sequence form `ROV-F-nnnn` | Witness/image/panels or spread; literal description; structural feature (panel shape and count, borderless or bleeding panel, figure inset, montage, crowd or battle composition, reaction close-up, silent panel, repeated composition, page turn, spread, in-panel document, flashback marker, colour page); proposed effect and evidence label; confidence; rival account; related disclosure/person/action/framing/claim IDs; full reading anchor |
| Monologue/caption `ROV-M-nnnn` | Exact region; attribution and confidence; placement (inside balloon, floating, boxed, over image); interior thought versus narration versus letter voice; addressee if any; relation to shown action; rival attribution |
| Rendering register `ROV-R-nnnn` | Exact locator; register (ordinary, heightened, decorative background, floral or sparkle field, rose imagery, darkened ground, detailed costume or architecture, simplified comic, abstract); literal description first; proposed framing effect; whether the register breaks the work's own convention; no literal-event, symbolic, accuracy, endorsement or diagnostic inference by default |
| Lettering `ROV-L-nnnn` | Exact region; source-language form, script, ruby and quote status; class (speech, thought, caption, letter, diary, decree, pamphlet, sign, printed matter, title, foreign-script text, sound or state effect); attribution as supported; date or place stated in the lettering; minimal excerpt and gloss; channel limits |
| Pattern `ROV-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |
| Rose tally and written rose words (tables without IDs) | For each volume: story pages with drawn roses, each page once under its main bearer (Antoinette; another person, named; object or setting; uncertain, shared or unnamed), with page lists; and every written word for a rose with script, speaker and referent |

A horizon is written `VNN/iNNNN`; in the volume 01 rows “V01” beside a locator means V01/i0193. From volume 02 one lead row describes an event, and every other row gives the lead row's ID and only what its own schema adds; volume 01 is not rewritten for this. A material fact that stands in a ledger and not in the reading is marked “ledger only”. Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR, low-confidence handwriting, remembered adaptation lines and remembered outside descriptions are not exact verification. Ruby is recorded with its base text, never in place of it. French names, titles and words are recorded in their katakana or ruby source form with a descriptive gloss; a restored French spelling is never presented as the page's wording. Sound and state effects can describe manner or atmosphere rather than audible events. Decorative rendering, rose imagery and detailed costume drawing are described first; any psychological, symbolic, historical or political meaning remains inference until recurrence or clear dramatic alignment supports it.

## Partitions

The records stand in one file per volume. A row stays in the file of the volume that wrote it, under its first ID and horizon; a later volume adds rows of its own. Counts and ID ranges are generated from the rows.

| Volume | Rows | Rows by table, first and last ID |
|---|---|---|
| [V01](ledgers/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER_V01.md) | 84 | depicted history 9 (ROV-H-0001 to ROV-H-0009); outside context 1 (ROV-OC-0001); chronology 10 (ROV-T-0001 to ROV-T-0010); historical narration 10 (ROV-HN-0001 to ROV-HN-0010); account 15 (ROV-A-0001 to ROV-A-0015); action 4 (ROV-X-0001 to ROV-X-0004); framing 7 (ROV-FR-0001 to ROV-FR-0007); disclosure 7 (ROV-D-0001 to ROV-D-0007); page and sequence form 8 (ROV-F-0001 to ROV-F-0008); monologue and caption 2 (ROV-M-0001 to ROV-M-0002); rendering register 4 (ROV-R-0001 to ROV-R-0004); lettering 3 (ROV-L-0001 to ROV-L-0003); pattern 4 (ROV-FP-0001 to ROV-FP-0004) |
| [V02](ledgers/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER_V02.md) | 145 | depicted history 17 (ROV-H-0010 to ROV-H-0026); outside context 2 (ROV-OC-0002 to ROV-OC-0003); chronology 14 (ROV-T-0011 to ROV-T-0024); historical narration 13 (ROV-HN-0011 to ROV-HN-0023); account 29 (ROV-A-0016 to ROV-A-0044); action 7 (ROV-X-0005 to ROV-X-0011); framing 13 (ROV-FR-0008 to ROV-FR-0020); disclosure 11 (ROV-D-0008 to ROV-D-0018); page and sequence form 11 (ROV-F-0009 to ROV-F-0019); monologue and caption 7 (ROV-M-0003 to ROV-M-0009); rendering register 4 (ROV-R-0005 to ROV-R-0008); lettering 8 (ROV-L-0004 to ROV-L-0011); pattern 9 (ROV-FP-0005 to ROV-FP-0013) |
| [V03](ledgers/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER_V03.md) | 90 | depicted history 9 (ROV-H-0027 to ROV-H-0035); outside context 1 (ROV-OC-0004); chronology 10 (ROV-T-0025 to ROV-T-0034); historical narration 12 (ROV-HN-0024 to ROV-HN-0035); account 19 (ROV-A-0045 to ROV-A-0063); action 9 (ROV-X-0012 to ROV-X-0020); framing 7 (ROV-FR-0021 to ROV-FR-0027); disclosure 7 (ROV-D-0019 to ROV-D-0025); page and sequence form 6 (ROV-F-0020 to ROV-F-0025); monologue and caption 3 (ROV-M-0010 to ROV-M-0012); rendering register 1 (ROV-R-0009); lettering 2 (ROV-L-0012 to ROV-L-0013); pattern 4 (ROV-FP-0014 to ROV-FP-0017) |

## Rose tables

### Rose tally

From page notes, not a recount of every page. Story pages only; each page is counted once, under its main bearer. Roses on the edition's own pages (i0001–i0003, i0194, i0195) are left out.

| Volume | Antoinette | Another person, named | Object or setting | Uncertain, shared or unnamed bearer | Total pages |
|---|---|---|---|---|---|
| V01 | 22: i0008, i0010, i0013, i0015, i0029, i0042, i0044, i0046, i0055, i0067, i0068, i0069, i0071, i0073, i0074, i0106, i0108, i0175, i0177, i0179, i0189, i0191 | 5: i0018 (Maria Theresa, with a crown); i0113, i0134, i0135, i0157 (du Barry; on i0157 a rose-shaped knot) | 8: i0037 (frame of the bridal procession); i0043 (garland over the caption of the handing-over); i0104 (spray near the Marquise and Jeanne); i0114 (pillar); i0131 (hall; also an unnamed lady); i0137 (urn); i0167 (over Louis's couch); i0180 (garlands above the ladies who praise Jeanne) | 5: i0023 (between Oscar and Antoinette); i0086 (rosettes on unnamed ladies); i0092 (hat and fan, wearer not shown); i0129 (an unnamed lady's hair); i0141 (a skirt, wearer not noted) | 40 |
| V02 | 15: i0007, i0072, i0073, i0092, i0093, i0094, i0095, i0097, i0098, i0110, i0155, i0156, i0157, i0158, i0159 | 6: i0039, i0043 (du Barry); i0111, i0178, i0179 (the Countess de Polignac); i0132 (Jeanne) | 4: i0100, i0104 (a bunch before two guests), i0120, i0134 | 7: i0010 (a bowing man’s coat), i0033, i0059, i0070 (between Oscar and Antoinette, as on V01/i0023), i0102, i0112, i0140 | 32 |
| V03 | 6: i0039, i0040, i0044, i0046, i0105, i0116 | 11: i0014 (Rosalie); i0028, i0029, i0030, i0031, i0032 (the Countess de Polignac, her gown); i0057, i0158 (Jeanne); i0159 (Oliva, handing a rose to Rohan); i0160, i0161 (Rohan) | 2: i0138 (wall and cut roses under a caption); i0149 (beside two voices) | 10: i0019 (a bank of roses between Oscar and Rosalie); i0068, i0072, i0107, i0140, i0165, i0171, i0180, i0182, i0189 (unnamed ladies, dress or hair) | 29 |

On i0008 the roses at Antoinette's profile also touch an unnamed uniformed figure; on i0055 they frame Antoinette and Louis together. The Antoinette column joins roses worn by her with roses drawn round her. The supplementary review also saw a rose on her bodice on i0014; the page notes do not record it, so it is not counted.

### Written words for a rose

| Volume | Locator | Written form and script | Speaker or channel | Referent | Standing |
|---|---|---|---|---|---|
| V01 | i0177 | 紅バラ (“crimson rose”): kanji 紅 with ruby べに, バラ in katakana | narration, caption | petals, in a simile for the colour of Antoinette's skin | story; the only entry in the story of V01 |
| V01 | i0001 | ばら (“rose” or “roses”) in ベルサイユのばら (“The Rose of Versailles”), hiragana | title of the edition | not stated | apparatus; the title returns on i0194, i0196 and i0198 |
| V01 | i0002–i0003 | “Roses” in “Les Roses de Versailles I”, PRINTED in Latin letters, plural | French title of the edition | not stated | apparatus; settles nothing |
| V02 | i0097 p1 c2 | ばら (“rose”) in 「ベルサイユの妖精ばら……」 (“Fairy rose of Versailles ……”), hiragana | Antoinette’s thought, quoting court nobles | Antoinette | story; epithet of flatterers, quoted; “fairy” and “rose” may be two epithets |
| V02 | i0093 p3 | ローズ (Rose) in ローズ・ベルタン (Rose Bertin, PROJECT_FORM), katakana | a servant’s announcement | the dressmaker | story; a given name on whose meaning nobody remarks |
| V02 | i0139 p4 | ローズ (Rose) in 「王妃様御用商 ローズ・ベルタンの店」 (“By appointment to the Queen. Rose Bertin’s shop”), katakana | shop sign | the dressmaker | story; a given name on whose meaning nobody remarks |
| V02 | i0141 p3 c2 | ローズ (Rose) in 「わたしローズ・ベルタンの店ではたらくのよ あしたから！」 (“I am going to work at Rose Bertin’s shop, from tomorrow!”), katakana | Rosalie, calling aloud | the dressmaker | story; a given name on whose meaning nobody remarks |
| V02 | i0001 | ばら (“rose” or “roses”) in ベルサイユのばら (“The Rose of Versailles”), hiragana | title of the edition | not stated | apparatus; the title returns on i0193 and i0194 |
| V02 | i0002–i0003 | “Roses” in “Les Roses de Versailles II”, PRINTED in Latin letters, plural | French title of the edition | not stated | apparatus; settles nothing |
| V03 | i0027 c3 | ばら, hiragana (“roses”) | narrator, caption | roses in a list with diamonds, splendid music and laughter, for the years at court between Fersen’s leaving and return | names no person; no rose is drawn on that page |
| V03 | i0158 p1 b2 | バラ, katakana, in 「このバラの花」 (“this rose”) | Jeanne to Oliva | the flower to be handed to Rohan | story; a token in the Queen’s name, false |
| V03 | i0159 p4 b1 | バラ, katakana, in 「このバラをわたくしめに!?」 (“This rose, for me!?”) | Rohan to Oliva, whom he takes for the Queen | the same flower | story |
| V03 | i0161 p1 b3 | 紅[べに]バラ (“crimson rose”), kanji with ruby and katakana | Rohan | the same flower, as proof of the Queen’s heart | story; the narrator’s word for the colour of Antoinette’s skin at V01/i0177 |
| V03 | i0161 p1 b5 | バラ, katakana, in 「このバラはたいせつに額ぶちにいれて」 (“I shall put this rose carefully in a frame”) | Rohan | the same flower, as an heirloom | story |
| V03 | i0161 p1 b6 | 〝バラの小道を〟 (“Path of Roses”), katakana, the closing mark printed after を | Rohan | a path he will have laid out in his garden | story; a name for a place; “to commemorate this”, by his own word |
| V03 | i0001 | ばら (“rose” or “roses”) in ベルサイユのばら (“The Rose of Versailles”), hiragana | title of the edition | not stated | apparatus; the title returns on i0210 and i0211 |
| V03 | i0002–i0003 | “Roses” in “Les Roses de Versailles III”, PRINTED in Latin letters, plural | French title of the edition | not stated | apparatus; settles nothing |

## Channel and update rules

Every claim separates what the page shows, what a speaker, account, document or narration caption asserts and what the analyst infers. An account is its source's; it becomes SHOWN only where the page shows the matter independently of the telling, and a scene drawn inside a telling remains the teller's version unless the page marks it otherwise. Conflicting accounts stay side by side with their sources and horizons. A framing record states whose view it is; a work-level stance claim needs a pattern across channels, its counterexamples and its strongest rival. A clue receives prospective credit only if it was flagged in a freeze made before the disclosure and without outside knowledge of the outcome, including knowledge of a real person's fate; otherwise it is RETROSPECTIVE. Patterns start only after recurrence; a familiar shōjo or historical-drama device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Correct or reclassify with `correction_id | prior_record | date | old/new | source_basis | affected_claims`, with IDs `ROV-HC-nnn`, keeping the original description. A changed witness or packaging group invalidates unverified form claims until mapped. At each checkpoint, test whether an adaptation, general history, reception or an outside summary has shaped any depicted-history, account, action, framing, disclosure, monologue or form claim; confirm that no accuracy judgment has entered and that outside-context notes remain labelled and non-evidential; reread chronology, account and disclosure records at their own horizons; and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| ROV-HA-001 | No pages, panels, lettering, script or ruby inspected | NOT_INSPECTED at the start; 2026-12-28: V01 INSPECTED, all 198 images; V02 INSPECTED, all 194 images; V03 INSPECTED, all 211 images, i0209 last, after the exit freeze; V04–V09 NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| ROV-HA-002 | Setting, historical narration, account structure and depicted action unverified | NOT_ASSESSED at the start; 2026-12-28: ASSESSED for V01. Chronology confirmed with an order basis; historical narration and account revised; action limited to armed force, crowds under control, beatings, arrests and deaths | First-volume review confirms, revises or simplifies the chronology, historical-narration, account and action schemas |
| ROV-HA-003 | Referent of ばら unknown | OPEN_QUESTION; 2026-12-28: still open after V03 (ROV-Q-0001) | Established from inspected pages only, or recorded UNRESOLVED_AT_BOUNDARY |
| ROV-HA-004 | Layout, facing pages and colour of both packaging groups unverified | NOT_ASSESSED at the start; 2026-12-28: V01 VERIFIED, right to left, facing pages, colour on i0001–i0004 and i0195; V02 VERIFIED, right to left, facing pages, colour on i0001–i0005 and i0192; V03, first volume of the second group, VERIFIED, right to left, even images on the right (i0042–i0043, i0142–i0143; title spread), colour on i0001–i0003; V04–V09 NOT_ASSESSED | Verify before any spread, page-turn or colour claim, separately for each group |
| ROV-HA-005 | Historical accuracy | OUT_OF_SCOPE | Never assessed inside the project |
| ROV-HA-006 | Anime, films, stage productions, general history, reception and summaries not admitted | SOURCE_SCOPE_LIMIT | No external event, line, costume, motive, outcome, stance or correction; a side-story lane would be separately governed |

| Correction ID | Prior record | Date | Old / new | Source basis | Affected claims |
|---|---|---|---|---|---|
| ROV-HC-001 | ROV-HA-001 to ROV-HA-004 | 2026-12-28 | States said that nothing was inspected; now dated V01 states, initial conditions kept | Architecture review, finding 1; V01 source inventory | None |
| ROV-HC-002 | ROV-X-0001 to ROV-X-0004 | 2026-12-28 | Open action home; now limited to armed force, crowds under control, beatings, arrests and deaths. The four rows stand | Architecture review, finding 1 | None |
| ROV-HC-003 | ROV-T-0001 to ROV-T-0010 | 2026-12-28 | No order basis; now given. ROV-T-0006 “Undated”; now undated, before July 1771 by position | Dates printed on i0005, i0033, i0037, i0140, i0148, i0174, i0192 | None |
| ROV-HC-004 | ROV-HN-0001 to ROV-HN-0008 | 2026-12-28 | Relation in free words; now listed values with a note. ROV-HN-0001 gains i0005 p2. ROV-HN-0004 to ROV-HN-0008 PARAPHRASE; now quoted in part and verified | Page notes i0005, i0148, i0169, i0173, i0174, i0177, i0179 | ROV-C0010, ROV-C0012, ROV-C0015, ROV-C0019 |
| ROV-HC-005 | ROV-A-0001 to ROV-A-0012 | 2026-12-28 | No field for the name used and the author; now two fields. ROV-A-0008 basis WITNESSED; now SELF_REPORT with ROV-PO-0014 as lead row | Architecture review, finding 4 | ROV-C0023 |
| ROV-HC-006 | ROV-FP-0001 | 2026-12-28 | Scope to i0097; now to i0193, with later occurrences (i0177 among them) and counter-instances (i0180 among them); i0092 “dress”, now hat and fan; still OPEN | Rose tally, from the page notes | None |
| ROV-HC-007 | ROV-R-0002 | 2026-12-28 | i0113–i0115 and i0134–i0137; now only the pages with roses, since the notes record none on i0115 and i0136. i0092 “a dress”; now a hat and fan | Page notes i0092, i0113–i0115, i0134–i0137 | None |
| ROV-HC-008 | ROV-X-0001, ROV-H-0008 | 2026-12-28 | Checked against the page notes and confirmed: sword at du Barry's breast (i0161); route from Notre-Dame to the Tuileries (i0174). Marked ledger only: ROV-X-0001, ROV-H-0008 | Architecture review, finding 17; page notes | ROV-C0017 |
| ROV-HC-009 | ROV-X-0004, ROV-FP-0004 | 2026-12-28 | The unmasked man without a key; now ROV-P0029. ROV-FP-0004 now cites ROV-A-0013 and ROV-A-0015 | The rows named | None |
| ROV-HC-010 | New rows ROV-OC-0001, ROV-HN-0009 to ROV-HN-0010, ROV-A-0013 to ROV-A-0015, ROV-D-0007; rose tally; written words for a rose | 2026-12-28 | Absent; now recorded | Architecture review, findings 4, 6, 8 and 14; page notes | None |
| ROV-HC-011 | ROV-A-0002, ROV-T-0005 | 2026-12-28 | The mother as the source of the Valois story; now Jeanne tells it and the mother confirms part | Supplementary review, V01 (A8); i0057–i0058 | ROV-C0007 |
| ROV-HC-012 | ROV-R-0001, ROV-R-0004 | 2026-12-28 | “Tearful smile”; now a small smile with glints that may or may not be tears. “Used for a deceit”; now followed within the page by a denial | Supplementary review, V01 (A7, B5); i0042, i0182 | None |
| ROV-HC-013 | ROV-FP-0002 | 2026-12-28 | “Wording” as a ground, with i0025 and i0080 among the occurrences; now three quoted passages whose words differ, the other two under variation | Supplementary review, V01 (A6); i0031, i0035, i0056 | ROV-C0007 |
| ROV-HC-014 | ROV-FR-0002, ROV-FR-0006, ROV-F-0006 | 2026-12-28 | Commoners “enjoy” the feast; now look forward to it. “The people” hope; now one voice. Registers “by rank”; now the tellers' ranks are not certain | Supplementary review, V01 (A1, B4, B15); i0056, i0146, i0171, i0177 | ROV-C0022 |
| ROV-HC-015 | ROV-A-0002, ROV-D-0005 | 2026-12-28 | Continued with V02: ROV-A-0002 Agreement or conflict; ROV-D-0005 Related records | ROV-A-0002: i0145–i0146; ROV-A-0035; ROV-D-0005: i0145–i0146 | None |
| ROV-HC-016 | ROV-A-0002, ROV-A-0035 | 2026-12-28 | Continued with V03: ROV-A-0002 Agreement or conflict; ROV-A-0035 Agreement or conflict | ROV-A-0002: i0087; i0153–i0154; ROV-A-0035: i0083–i0087 | ROV-C0064 |
| ROV-HC-017 | ROV-FP-0001 | 2026-12-28 | Occurrences lacked i0010, i0013 and i0074 and counted i0037 and i0043 as hers; now the 22 pages of the rose tally | Page notes V01 and rose tally | None |
| ROV-HC-018 | ROV-HA-001, ROV-HA-003, ROV-HA-004 | 2026-12-28 | States stood at V01; now dated through V03 | Transactions and volume maps of V02 and V03 | None |
| ROV-HC-019 | ROV-FP-0003, ROV-FP-0004 | 2026-12-28 | Continued with V03-checkpoint: ROV-FP-0003 Occurrences, Scope, Counter-instances; ROV-FP-0004 Occurrences, Scope | ROV-FP-0003: V03/i0079, i0094, i0111–i0112 and i0145–i0146: the pattern had been continued only where Antoinette is concerned; for V02 the knowledge and disclosure rows were searched and no further case was found; as in Occurrences; V02/i0061–i0063, i0145–i0146; V03/i0076, i0103–i0104 and i0130: the column stopped at volume 01; ROV-FP-0004: V02/i0088–i0089 and V03/i0057–i0060, i0096–i0097, i0158–i0161 and i0191–i0193: the same device stood in action, account and framing rows and not in this pattern row; as in Occurrences | ROV-C0060 |

| History ID | Date | Operation | Result |
|---|---|---|---|
| ROV-HH-001 | 2026-12-11 | Initialized depicted-history, outside-context, chronology, historical-narration, account, action, framing, disclosure, page-form, monologue, rendering-register, lettering and pattern schemas | No history, account, action, framing, disclosure or form finding |
| ROV-HH-002 | 2026-12-28 | V01 records | Records appended through volume 01; totals in the control table |
| ROV-HH-003 | 2026-12-28 | Architecture review repairs | Narration and account homes revised, order basis added, action home limited; 7 rows, a rose tally and a list of written rose words added; rows aligned with the supplementary review. Corrections ROV-HC-001 to ROV-HC-014 |
| ROV-HH-004 | 2026-12-28 | V02 records | Records appended through volumes 01–02; totals in the control table |
| ROV-HH-005 | 2026-12-28 | Division by volume | Rows of volumes 01–02 moved unchanged into `ledgers/`, one file per volume; IDs, wording and horizons as before. Schemas, controls, corrections, history and current state stay here |
| ROV-HH-006 | 2026-12-28 | V03 records | Records appended through volumes 01–03; totals in the control table |
| ROV-HH-007 | 2026-12-28 | Semantic checkpoint after V03 | Cells corrected as the checkpoint lists |
