---
title: "The Rose of Versailles — depicted history, framing and page form"
series: the-rose-of-versailles
artifact_id: ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER
artifact_type: historical_context_and_visual_form_ledger
generation: ROV-G1
version: "1.2"
status: canonical
authority_scope: "Depicted-history, outside-context, chronology, narration, account, action, framing, disclosure, page-form, monologue, rendering, lettering and pattern schemas and records through volume 01"
source_boundary: "Japanese volume 01 accepted; nothing later admitted"
canonical_home: series/the-rose-of-versailles/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Depicted history, framing and page form

## Control state and responsibility

| Control | Current state | Limit |
|---|---|---|
| Setting named by the pages | French royal court from 1770, with Vienna and Paris | No revolution has been shown or named at the volume 01 boundary; dates and names stand as the work presents them |
| Referent of ばら established | OPEN after volume 01; one simile in narration (i0177) points nearest to Antoinette and names nobody | Open question ROV-Q-0001; the title and adaptations are not evidence |
| Depicted-history records | 9 | What the pages name or show, by channel |
| Outside-context notes | 1 | No outside historical knowledge supports a claim |
| Chronology and historical-narration records | 10 / 10 | Dates and ages as printed; narration kept apart from character knowledge |
| Account records | 15 | Each account stays with its source |
| Action records | 4 | What the page shows, and what it reports |
| Framing records | 7 | No single work-level stance is claimed |
| Disclosure and prolepsis records | 7 | Narrated anticipation earns the analyst no credit |
| Page layout, reading order and colour verified | Volume 01: right to left, facing pages; colour only on i0001–i0004 and i0195 | Edition-specific; volumes 03–08 are checked at admission |
| Inspected form, monologue and rendering instances | 14 | Selected instances, not a census |
| Motif or imagery patterns, including roses | 4 | Counter-instances recorded with each |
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

## Records

### Depicted history records

| ID | What the page names or shows | Channel | First locator, horizon | Who asserts it | Label only? | Related records |
|---|---|---|---|---|---|---|
| ROV-H-0001 | French and Austrian royal courts: Habsburg and Bourbon rivalry, a marriage alliance, handover on the Rhine, wedding of 16 May 1770 | narration captions; dialogue of Kaunitz and Maria Theresa | i0016-i0019; i0037-i0047; i0053-i0055 | narration; Kaunitz to the Empress | referents established by the pages | ROV-T-0003; ROV-T-0004; ROV-HN-0003 |
| ROV-H-0002 | Rule of first address and order of rank among court ladies | dialogue of Noailles; confirmed by court ladies | i0064-i0066; i0091 | Noailles as instructor; ladies as common knowledge | established by use at i0071 and i0089-i0095 | ROV-C0006; ROV-PO-0007 |
| ROV-H-0003 | Commoners’ festivity: palace garden opened to the people of Paris, hope of alms, prices and hunger drawn in a poor room | dialogue and drawing | i0033; i0055-i0058; i0080 | townspeople by hearsay; Jeanne | places partly named (Paris; the i0033 street unnamed) | ROV-FR-0002 |
| ROV-H-0004 | Schönbrunn palace as the Empress's seat; exchange of express letters with Versailles | Caption, dialogue | i0098, i0125; V01 | Narration label; Mercy, Kaunitz | No | ROV-PO-0010, ROV-PO-0016 |
| ROV-H-0005 | The Austria–France alliance and the danger of its breach | Dialogue, thought | i0125, i0138, i0147; V01 | Mercy; Louis XV | No | ROV-A-0009, ROV-C0012 |
| ROV-H-0006 | French Foreign Ministry summoning the Empress's envoy to a mistress's rooms | Dialogue | i0133; V01 | A ministry official; Mercy reads its meaning | No | ROV-FR-0004 |
| ROV-H-0007 | Dearth in Paris: bread queue, slump, dismissals, dearer bread, eggs and meat | Dialogue, thought | i0100, i0170–i0171; V01 | Rosalie; the woman of the lodging house | No cause beyond 不景気 (“slump”) is named | ROV-FR-0006, ROV-C0022 |
| ROV-H-0008 | First official visit of the Dauphin and Dauphine to Paris, Tuesday 8 June 1773; Notre-Dame to the Tuileries; 400,000 people | Narration | i0174; V01 (route: ledger only) | Narration; Oscar says 200,000 at the balcony (i0178) | No | ROV-T-0009, ROV-HN-0005 |
| ROV-H-0009 | Masked ball at the Opéra, night of 30 January 1774 | Dialogue, narration | i0188, i0192; V01 | Antoinette; narration | No | ROV-T-0010 |

### Outside context records

| ID | Outside knowledge used | Why it was used | Question framed | Analyst | Supports no claim |
|---|---|---|---|---|---|
| ROV-OC-0001 | General knowledge of the period, of this famous work and of its adaptations, declared at entry; by it the analyst recognizes 14 printed names as those of historical persons (the rows flagged ANALYST_RECOGNIZES_NAME in the person ledger). For ROV-P0017 the page prints only ジャンヌ (“Jeanne”), so nothing on the page supports the recognition | To mark where outside biography or a known outcome could enter unnoticed | ROV-Q-0013; ROV-Q-0014; the name flags frame no question | Principal of the V01 run | It supports no claim, identity, event or outcome |

### Chronology records

| ID | Locators | Depicted time, marker and layer | Elapsed time | Ages shown | Recollection and teller | Marking device | Ambiguity | Order basis |
|---|---|---|---|---|---|---|---|---|
| ROV-T-0001 | i0005-i0009 | 1755; 2 November 1755 for Antoinette; caption | — | newborns | none | boxed captions | Fersen is drawn adult | DATED |
| ROV-T-0002 | i0015-i0025 | Antoinette about 11, Dauphin turning 12; dialogue | anecdote of her at 7 (i0015) | about 11; Oscar about 11 by the 1755 caption | Mozart anecdote at 7 | caption | Oscar’s age is inferred | INFERRED |
| ROV-T-0003 | i0026-i0037 | nearly 13 (i0026); 1769 and age 14 (i0033); two months before parting (i0036); April 1770 (i0037) | about two years pass between i0023 and i0026 without a caption | nearly 13; 14 | remembered child at i0035 | captions; dialogue | 14 is given for 1769 without a month | DATED |
| ROV-T-0004 | i0038-i0055 | 21 April 1770; 16 May; captions | about three and a half weeks | 14 | none | captions | meeting at i0048-i0049 undated | DATED |
| ROV-T-0005 | i0055-i0097 | festival season 1770; King says barely 15 at i0092 | months, not captioned | 14; 15 | Jeanne’s and her mother’s account of the Valois house | dialogue only | order of Jeanne’s departure against the court scenes is by placement | PAGE_ORDER |
| ROV-T-0006 | i0098–i0139 | Undated, before July 1771 by position; bystanders say months of silence (i0110); “next day” (i0122); an express to Vienna and an answer (i0125–i0127) | Weeks at least | Antoinette 15 (i0092) | None | Labels and column transition | Order against Jeanne's training not fixed | PAGE_ORDER |
| ROV-T-0007 | i0140–i0147 | July 1771, narration | — | 15 by birth date | None | Box | The failed evening and the King's cry are taken as consecutive | DATED |
| ROV-T-0008 | i0148–i0153 | 1 January 1772, narration | About two years since her arrival, narration's rounding | 16 (i0153, i0169) | None | Box; result told before the scene | — | DATED |
| ROV-T-0009 | i0174–i0179 | Tuesday 8 June 1773, narration | About a year and a half after the last dated scene | Louis 18, Antoinette 17 (narration) | None | Boxes over sunburst | Rosalie's dismissal and Fersen's arrival stand before it, undated | DATED |
| ROV-T-0010 | i0188–i0193 | Night of 30 January 1774, narration on i0192 | Between seven and eight months after the Paris visit | Antoinette 18 by birth date, not restated | None | Date box after the unmasking | Jeanne's reception and the attack on Rosalie fall between, undated; 2–3 years of training (i0180) | DATED |

### Historical narration records

| ID | Caption region | What it asserts | Date markers | Relation to scene | Relation note | Anticipates outcome? | Shared by a character? | Quote status | Related records |
|---|---|---|---|---|---|---|---|---|---|
| ROV-HN-0001 | i0005 p1 c2 (the meeting); i0005 p2 (Fersen) | three people born who will have a fateful meeting at Versailles; Fersen will one day stir the hearts of ladies | 1755 | ANTICIPATES; DATES | frames the whole | yes: the meeting; Fersen’s effect | no | EXACT_VERIFIED | ROV-D-0001 |
| ROV-HN-0002 | i0008 c2; i0015 p3 | Antoinette is the queen of tragedy; her charm lasts until just before her death | none | ANTICIPATES; INTERPRETS | comments on comic scenes from outside | yes: tragedy and death, without date or cause | no | EXACT_VERIFIED | ROV-C0010 |
| ROV-HN-0003 | i0037 c4; i0055 | festivities that decide the greatest turn of fate in her life; she becomes one of the French royal house at 14 | April 1770; 16 May | SUMMARIZES; DATES; ANTICIPATES | summarises ceremony in place of scene | i0037 only, unspecified | no | EXACT_VERIFIED | ROV-T-0003; ROV-T-0004 |
| ROV-HN-0004 | i0148 boxes | On 1 January 1772, about two years after the arrival, 「はじめてデュ・バリー夫人は最初のことばをかけてもらったのである！」 (“Madame du Barry was for the first time given her first word!”); receiving verb, introduced by なんと (“would you believe it”) | 1 January 1772 | ANTICIPATES; DATES; INTERPRETS | Announces the outcome before the scene and takes an attitude to it; nothing is told of the interval since July | Only by one page | The court will | EXACT_VERIFIED for the quoted words; the rest PARAPHRASE | ROV-C0012 |
| ROV-HN-0005 | i0169 boxes | 「16歳の少女の胸にあらたに生まれた自尊心とほこり」 (“the self-respect and pride newly born in the breast of a girl of sixteen”) had become firm; she needed nobody's favour to obtain jewels | Sixteen | INTERPRETS | Interprets a wordless exit; speaks of jewels and others' power only and names no cause | No | First clause is given as her knowledge | EXACT_VERIFIED for the quoted words; the rest PARAPHRASE | ROV-C0015 |
| ROV-HN-0006 | i0173 captions | Fersen's studies; 「宿命的なであい」 (“fated meeting”) of Antoinette, Oscar and Fersen is close at hand | “Soon” | BRIDGES; SUMMARIZES; ANTICIPATES | Bridges to a later scene | Yes: the meeting (reached in part on i0190–i0193) | None of the three | EXACT_VERIFIED for the quoted words; the rest PARAPHRASE | ROV-D-0004 |
| ROV-HN-0007 | i0179 captions | If Antoinette had never forgotten the emotion, happiness and people's love of this day, 「彼女は悲劇の王妃にならずにすんだかもしれなかった……!!」 (“she might not have had to become the queen of tragedy …!!”) | “This day”: 8 June 1773 | ANTICIPATES; INTERPRETS | Breaks a glad scene | Yes: tragedy, now tied to forgetting; doubly hedged | None | EXACT_VERIFIED for the quoted words; the rest PARAPHRASE | ROV-C0019 |
| ROV-HN-0008 | i0174, i0177 captions | 「40万の群衆」 (“a crowd of 400,000”, i0174); her walk, lip and complexion like petals of a crimson rose on milk | Tuesday 8 June 1773 | DATES; INTERPRETS | Frames and praises | No | The people voice similar praise | EXACT_VERIFIED for the quoted words; the rest PARAPHRASE; simile quoted at ROV-L-0003 | ROV-L-0003, ROV-Q-0001 |
| ROV-HN-0009 | i0019 captions | At the same time Louis XV and a courtier were considering the same match as Maria Theresa, with an Antoinette 「ひとつ年下の」 (“one year younger”) | None; “at the same time” as i0018 | DIFFERS_FROM_SCENE; BRIDGES | Credits the plan to Maria Theresa and leaves out Kaunitz, who proposed it while she objected (i0017); she took it up on i0018, so the caption simplifies and does not contradict | No | Louis XV and the courtier, by the caption | EXACT_VERIFIED for the quoted words; the rest PARAPHRASE | ROV-H-0001, ROV-P0024 |
| ROV-HN-0010 | i0122 box | The next day the palace was full of talk of 「マリー・アントワネットのデュ・バリー夫人に対する第1番目の勝利」 (“Marie Antoinette's first victory over Madame du Barry”) | “The next day” | INTERPRETS; BRIDGES | Names a victory in the court's terms, beneath Oscar's vow to a mother in distress; the box reports palace talk | “First” hints at more | The palace | EXACT_VERIFIED for the quoted words; the rest PARAPHRASE | ROV-FR-0004, ROV-E-0017 |

### Account records

| ID | Source | Audience | Issued in the name of | Actual author | Claim | Basis | Motive | What the page shows | Omissions marked | Agreement or conflict | Locators | Related records |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ROV-A-0001 | narration citing a surviving episode | reader | narration | not stated; “an episode survives” | Mozart proposed marriage to Antoinette when she was 7 | DOCUMENT or tradition, unnamed | shows her charm | drawn as a scene; marked as anecdote (エピソードものこっている) | none marked | none | i0015 | ROV-HN-0002 |
| ROV-A-0002 | ROV-P0017 Jeanne tells it; ROV-P0018 (the mother) confirms part | each other; ROV-P0016 Rosalie listens | own name | each source for her own part | Jeanne: their father was the last noble of Valois, the royal line before the Bourbons, and she and Rosalie are its last survivors. The mother: she was a maid in the failing house, its head loved her, he died soon after their birth and the house ended | HEARD for Jeanne; WITNESSED for the mother, by her own claim | Jeanne: a claim to rank; the mother: tenderness; an old family tale | REPORTED_ONLY; no document | no name for him; the mother lets the story stand and does not herself speak of royal blood | Jeanne repeats it to the Marquise as an orphan’s claim (i0081) | i0057-i0058 | ROV-C0007 |
| ROV-A-0003 | ROV-P0015 (the aunts) | ROV-P0001 | own name | the source | du Barry was born low, was a harlot, and is the King’s mistress | UNSTATED | grievance over their father; use of Antoinette | mistress status consistent with i0078-i0079; the rest REPORTED_ONLY | their interest is shown by grins | harlotry repeated by court gossip (i0092) | i0075; i0077 | ROV-A-0005 |
| ROV-A-0004 | ROV-P0015 (the aunts) | ROV-P0001 | own name | the source | du Barry made a paper marriage and poisoned Count du Barry the next day; takes bribes, names ministers | UNSTATED | as above | REPORTED_ONLY; boxed captions with the aunts’ sentence endings over a pen, a document and her portrait | no source named | poisoning not repeated by the gossip of i0092-i0093; influence supported by i0079 and i0091 | i0076 | ROV-F-0002; ROV-C0011 |
| ROV-A-0005 | court gossip, in part boxed | the court; perhaps du Barry’s report to the King | nobody | unnamed speakers; frame ambiguous | du Barry is a commoner from the harlots and cannot hide low birth | HEARD | contempt of rank | REPORTED_ONLY | frame ambiguous between du Barry’s report and the narration | agrees with ROV-A-0003 on origin | i0092-i0093 | ROV-A-0003 |
| ROV-A-0006 | rumour in France | ROV-P0009, then ROV-P0002 | nobody | unnamed; passed on by ROV-P0009 | Antoinette’s beauty has the Austrian court turned upside down | HEARD | — | SHOWN_AS_TOLD in comic form at i0011-i0015 | — | agrees with narration on her charm | i0022 | ROV-K-0003 |
| ROV-A-0007 | ROV-P0015 the King's daughters | ROV-P0001 Marie Antoinette | own name | the source | Du Barry petitions for Oscar's mother in order to win Oscar's popularity | HEARD | Hatred of du Barry; possession of Antoinette | SHOWN_AS_TOLD (i0113) | — | Same boxed form as their poisoning story, which stays unconfirmed | i0115–i0116 | ROV-C0023 |
| ROV-A-0008 | ROV-P0008 Madame du Barry | Herself (thought) | own name | the source | Low birth, title, castles, power acquired | SELF_REPORT | Pride | REPORTED_ONLY | Silent on harlotry, paper marriage and poisoning | Confirms part of the daughters' account (i0075–i0076) | i0129 | ROV-PO-0014 (lead row) |
| ROV-A-0009 | ROV-P0012 Mercy | ROV-P0001 Marie Antoinette | own name, as interpreter of ROV-P0007 | the source; poison and war are his additions to the words of i0136 | The court uses a traceless poison; the King would not shrink from war | UNSTATED for poison; own inference for war | To win her consent; sincere fear for the alliance | SHOWN_DIFFERENTLY: the King's words on i0136 name neither; he cries war on i0147 | The King had hinted only at her safety (身の安全, “personal safety”); Mercy does not report his actual wording | Poison echoes i0076 | i0137–i0138 | ROV-C0023 |
| ROV-A-0010 | ROV-P0008 Madame du Barry | Those present | own name | the source | The wine brought by Oscar's mother was poisoned at Antoinette's or her own instigation | WITNESSED as to the collapse | Revenge; INFERENCE, HIGH that she arranged it | SHOWN_DIFFERENTLY | The false order | Oscar calls it a play (i0161) | i0157–i0161 | ROV-X-0001 |
| ROV-A-0011 | ROV-P0020 Nicolas de La Motte | ROV-P0016 Rosalie | own name, citing ROV-P0017 | the source; her exact order is not shown | Jeanne asked for the beating and said he might kill her | HEARD from Jeanne | Boast and threat | REPORTED_ONLY as to killing | — | Jeanne's “lesson” (i0187) confirms the sending; her 「そのとおり……」 (“just so …”) may answer Rosalie's charge of attempted killing or her words about being in the way (i0186) | i0184–i0185 | ROV-C0021 |
| ROV-A-0012 | ROV-P0019 Marquise de Boulainvilliers | Society guests | own name | the source | Jeanne lived in a country castle; is a distant relation | INFERRED or invented | Credit of her house | SHOWN_DIFFERENTLY (i0080–i0083) | Begging and the street | Jeanne reuses the castle on i0182 | i0103–i0104 | ROV-C0020 |
| ROV-A-0013 | Letter of instruction from Vienna | ROV-P0001 Marie Antoinette, through ROV-P0012 Mercy | ROV-P0014 Kaunitz: 「総理大臣カウニッツの訓令という形にして…」 (“in the form of an instruction from Prime Minister Kaunitz …”) | Written by ROV-P0014 at the order of ROV-P0005 Maria Theresa | To insult a person whose company the King keeps is to insult the King | INFERRED | To save the alliance without her mother having to ask for courtesy to a mistress | SHOWN: the order on i0126, the message given on i0127 | Antoinette is not told who ordered it | Same argument as du Barry's on i0123 | i0126–i0127 | ROV-K-0008, ROV-E-0012, ROV-FP-0004, ROV-C0013 |
| ROV-A-0014 | Book of precepts, 心得書 (“precepts”) | ROV-P0001 Marie Antoinette | ROV-P0005 Maria Theresa | Not stated; she calls it her gift | Contents unknown; to be reread on the 21st of every month | UNSTATED | To stand in for her as adviser | SHOWN as an object given; text never shown | Its text | Remembered and neglected on i0107 | i0039, i0107 | ROV-Q-0007, ROV-E-0003, ROV-E-0013 |
| ROV-A-0015 | Order brought by an elderly attendant (ROV-P0022) | ROV-P0010 Oscar's mother | ROV-P0001 Marie Antoinette | Not shown; ROV-P0008 du Barry by INFERENCE, HIGH | The Dauphine orders her to carry wine to du Barry's private room | UNSTATED | To bring her there as bearer of the wine; INFERENCE | SHOWN_DIFFERENTLY: no visit by Antoinette is shown, and she has sworn off contact (i0152) | Who sent the attendant | Du Barry repeats that Antoinette was there (i0156) | i0154, i0156 | ROV-X-0001 (lead row), ROV-K-0009, ROV-FP-0004 |

### Action records

| ID | Who | Orders and source | What the page shows | Outcome and source | Locators | Related records |
|---|---|---|---|---|---|---|
| ROV-X-0001 | ROV-P0008 du Barry, ROV-P0010 Oscar's mother, ROV-P0021 the candle girl, ROV-P0002 Oscar | False order in Antoinette's name; du Barry tells the girl to drink | The girl drinks and collapses; du Barry accuses; Oscar enters sword in hand, draws it and puts it to du Barry's breast | Collapse SHOWN; death UNCONFIRMED; no inquiry | i0154–i0162 (sword at her breast, i0161: ledger only) | ROV-V-0005, ROV-C0017 |
| ROV-X-0002 | ROV-P0002 Oscar and the Guards, Paris crowd | Antoinette: do not strike the people | Oscar shouts the crowd back; no blow is drawn | SHOWN | i0175–i0176 | ROV-S-0014 |
| ROV-X-0003 | ROV-P0020 La Motte, ROV-P0016 Rosalie | Sent by Jeanne; licence to kill by his account | Whips Rosalie, who bleeds and escapes | SHOWN | i0184–i0186 | ROV-A-0011 |
| ROV-X-0004 | ROV-P0029 the unmasked man, ROV-P0001 Antoinette, ROV-P0002 Oscar | None | He takes off her mask without leave; Oscar's sword at his breast | SHOWN; unresolved at the volume break | i0192–i0193 | ROV-E-0027 |

### Framing records

| ID | What is framed | Channel and holder | Proposed framing | Rival reading | Counterexamples | Whose view | Analyst evaluation |
|---|---|---|---|---|---|---|---|
| ROV-FR-0001 | female competence as exception | narration i0010; Noailles i0049; Oscar herself i0087 | 女ながら and 女とはいえ mark ability or office as standing against sex | each phrase may be a set idiom of praise | General Jarjayes makes no exception (i0006) | narration, a character and self-report; not a work-level stance | none offered |
| ROV-FR-0002 | splendour and poverty | page layout i0055; i0085; Jeanne’s thought i0058 | palace and poor room set side by side by cuts, without caption | contrast may serve plot parallel more than judgment | commoners look forward to the festivity (i0033, i0056), though Jeanne’s family is not shown going | candidate work-level pattern by layout | none offered |
| ROV-FR-0003 | court opinion and favour | Oscar i0088, i0097; nobles i0096 | the court is a body of people calculating profit | Oscar’s view is partisan and includes amusement | Noailles and the ladies also show real admiration (i0068, i0073) | character’s view, with scenes that match it | none offered |
| ROV-FR-0004 | The quarrel at court as contest and theatre | Narration (勝利, i0122), court gossip (wager i0110, セリフ i0141), Oscar (観戦 i0097, 芝居 i0161) | Private conduct is watched, bet on and scripted by all ranks | Comedy for its own sake | Both principals treat it as recognition and dignity (i0123, i0130) | Candidate work-level pattern | — |
| ROV-FR-0005 | Life without rank inside a contest of rank | Scene (i0157–i0160), Oscar's sentence | The candle girl is used by du Barry, named as used by Oscar, and then passes out of the story | The omission is mere economy of plot | Rosalie's half loaf gives the unranked a scene of their own (i0172) | Candidate; whether the work marks the omission is OPEN | — |
| ROV-FR-0006 | Poverty and privilege | Dialogue of the poor; Fersen's remark (i0173); adjacency of sums (5,000 and 700,000 livres against one loaf) | Hardship is shown beside court expense and no voice joins them | Adjacency is ordinary scene alternation | One voice in the crowd links a happy age, easy to live in, to Antoinette (i0177); Rosalie looks to Jeanne (i0171) | Candidate work-level pattern by arrangement | — |
| ROV-FR-0007 | Antoinette's tragedy | Narration i0179 | Conditional consequence of forgetting the people's love | Rhetorical close of a glad scene | Narration elsewhere speaks of fate (i0005, i0173) | Narration's presentation | — |

### Disclosure records

| ID | What is disclosed | To whom | Channel | First locator | Earlier details (prospective / retrospective) | Revealed not new? | Related records |
|---|---|---|---|---|---|---|---|
| ROV-D-0001 | Three births lead to a meeting at Versailles | reader only | narration caption | i0005 | none; outcome announced by narration | not applicable | ROV-T-0001; ROV-HN-0001 |
| ROV-D-0002 | Du Barry is the King’s mistress | Antoinette and reader | dialogue of the aunts | i0075 | deference noticed by Antoinette at i0072, RETROSPECTIVE | REVEALED_NOT_NEW | ROV-K-0005; ROV-A-0003 |
| ROV-D-0003 | Antoinette’s trick on her four teachers | teachers and reader | dialogue; page turn | i0014 | her solitary laugh at i0013, RETROSPECTIVE | REVEALED_NOT_NEW | ROV-C0009 |
| ROV-D-0004 | The promised meeting of Antoinette, Oscar and Fersen | Reader only | Narration | i0173; reached by inference i0190–i0193 | i0005 promise PROSPECTIVELY stated by narration; i0004 apparatus | — | ROV-C0024 |
| ROV-D-0005 | A statement about Rosalie is begun and broken off | Reader; Rosalie hears without understanding | Dialogue | i0102 | Mother's shock on i0101 | Would concern the past if completed | ROV-K-0007, ROV-Q-0008 |
| ROV-D-0006 | Louis loves Antoinette and is ashamed of himself | Mercy, reader | Dialogue | i0167 | King's remark on i0135; RETROSPECTIVE | REVEALED_NOT_NEW | ROV-S-0020 |
| ROV-D-0007 | Antoinette is queen at eighteen, Louis king at nineteen; Fersen meets Antoinette at a masked ball at the Paris Opéra | Reader only | apparatus (character introductions) | i0004; accessions beyond V01; the meeting reached by inference on i0190–i0193 | None; printed before the story and credited to nobody | Not applicable | ROV-P0001, ROV-P0006, ROV-C0024, ROV-D-0004, ROV-PR-0010 |

### Page and sequence form records

| ID | Locators | Description | Structural feature | Proposed effect, label | Confidence | Rival account | Related records |
|---|---|---|---|---|---|---|---|
| ROV-F-0001 | i0053 p1 | the ordered first kiss drawn borderless with petals and closed eyes beside a thought of feeling nothing | decorative ground against interior text | ornament follows the occasion; INFERENCE | HIGH | irony may be local to this scene | ROV-C0005 |
| ROV-F-0002 | i0076; i0092 p4 | boxed captions carry the aunts’ and the gossips’ words | caption box without narrator | the account borrows the form used for narrated fact; INFERENCE | HIGH | a convenience for long speech | ROV-A-0004; ROV-A-0005 |
| ROV-F-0003 | i0055; i0079-i0080; i0085 | cuts between palace and poor room, without caption, the second after a shared phrase たまるものか and たまるもんか | juxtaposition by layout and wording | links the wishes of Jeanne, du Barry and Antoinette; INFERENCE | MODERATE | ordinary alternation of plots; stock phrase | ROV-FR-0002; ROV-C0007 |
| ROV-F-0004 | i0099, i0133, i0140, i0156 | Full-height or full-width black starred column | Transition and pressure device | Joins Vienna to Paris; stands by Antoinette's forced consent and Oscar's run (INFERENCE) | MODERATE | Tone technique without fixed meaning | Earlier instances i0040–i0042 |
| ROV-F-0005 | i0116 | Oscar at full length, arms wide, over the faces of both women and the aunts | Figure inset of an absent person | Shows her as the object of two bids (INFERENCE) | MODERATE | Conventional dramatic stance | ROV-E-0019 |
| ROV-F-0006 | i0146–i0147 | Oscar and three groups of laughing tellers on the right page, the King's cry for war on the left | Facing pages | One event in two registers (INFERENCE); a man is the first teller and the tellers' ranks are not certain | MODERATE to HIGH | Ordinary scene change | ROV-FR-0004 |
| ROV-F-0007 | i0179 | Sunrays and leaf-framed captions running out into a solid black block | Light to dark in one tier | Carries the conditional prolepsis (INFERENCE) | HIGH | — | ROV-HN-0007 |
| ROV-F-0008 | i0187 | Cut inside one page from Jeanne to Oscar's bedroom, without caption | Unmarked change of arc | Sets two hidden women side by side (INFERENCE) | MODERATE | Ordinary cross-cutting | ROV-C0020 |

### Monologue and caption records

| ID | Region | Attribution, confidence | Placement | Thought / narration / letter | Addressee | Relation to action | Rival attribution |
|---|---|---|---|---|---|---|---|
| ROV-M-0001 | i0032; i0053; i0065; i0068 | Antoinette/HIGH | floating text outside balloons over faces | interior thought | none | contradicts or outruns the shown occasion | none for these places |
| ROV-M-0002 | i0153 | ROV-P0002 Oscar; HIGH | Burst balloon and unballooned text | Interior thought | None | Over the embrace; Antoinette does not hear | Murmured aloud |

### Rendering register records

| ID | Locators | Register | Description | Proposed framing effect | Breaks convention? |
|---|---|---|---|---|---|
| ROV-R-0001 | i0042 | decorative background with roses | full page, black ground, white rays, open white roses, small smile, glints under the eyes that may or may not be tears, arms opened | presents the title as a poster image after the tears of i0041 | no; same register as i0030 and i0069 |
| ROV-R-0002 | i0018, i0092, i0108, i0113, i0114, i0134, i0135, i0137 | Rose imagery | Roses beside Maria Theresa and a crown, on a hat and fan whose wearer is not shown, on Antoinette's gown, on du Barry's bodice, a pillar and an urn; a selection | Ornament of court dress and setting; no fixed bearer | Breaks any rule that roses belong to Antoinette |
| ROV-R-0003 | i0160, i0169, i0173 | Decorative flowers | Large open stamened or poppy-like flowers behind Oscar, then Antoinette, then Fersen, Oscar and Antoinette together | Marks heightened moments of the three leads without roses | No fixed value stated |
| ROV-R-0004 | i0182 | Decorative flowers | Five-petalled blossoms round Jeanne's embrace of Rosalie | Convention of tenderness, followed within the page by a denial | Shows that flowers do not certify feeling |

### Lettering records

| ID | Region | Form, script, ruby, quote status | Class | Attribution | Date or place stated | Excerpt and gloss | Limits |
|---|---|---|---|---|---|---|---|
| ROV-L-0001 | i0054 | Latin handwriting: “Marie Anton…”, “Josephe Jeann…”; blot | signature on a marriage certificate | Antoinette | 16 May by the preceding caption | PRINTED fragments | cut by the frame |
| ROV-L-0002 | i0041 | 美しき泉 with ruby シェーンブルン | thought or speech in a box | Antoinette by content | — | (“beautiful spring”, read “Schönbrunn”) | box form otherwise used by narration |
| ROV-L-0003 | i0177 | 紅バラ, ruby べに for 紅, バラ in katakana; EXACT_VERIFIED | caption | Narration | — | 「ミルクに紅バラの花びらをうかべたような」 (“as though petals of a crimson rose had been floated on milk”) | Simile for complexion; not a name; script differs from the title |

### Pattern records

| ID | Proposed relation | Scope | Occurrences | Counter-instances | Variation | Competing account | Supported effect or OPEN | Related claims |
|---|---|---|---|---|---|---|---|---|
| ROV-FP-0001 | Drawn roses gather about Antoinette’s person and title | V01 i0005–i0193; page lists in the rose tally | i0008; i0015; i0029; i0037; i0042-i0044; i0046; i0055; i0067-i0069; i0071; i0073; i0106; i0108; i0175; i0177; i0179; i0189; i0191 (i0037 frames her procession without her) | i0023 lies between Oscar and Antoinette; i0018 beside Maria Theresa and a crown; i0092 hat and fan with uncertain wearer; high moments without roses at i0027, i0035, i0053, i0151, i0153, i0169; du Barry’s bodice (i0113, i0134, i0135), a pillar (i0114), an urn (i0137), hall and ladies (i0129, i0131), Louis’s couch (i0167), the Marquise’s house (i0104, i0180); see ROV-R-0002. The leads also have large flowers that are not roses (ROV-R-0003) | display, title, grief and private tea | routine ornament for the most decorated figure | OPEN | ROV-Q-0001 |
| ROV-FP-0002 | Two play-loving daughters scolded by mothers | V01 i0001-i0097 | i0031 「このなまけもののおてんば娘！」 (“you lazy tomboy of a girl!”); i0035 「おてんばで遊び好きな」 (“tomboyish, play-loving”), Maria Theresa’s thought; i0056 「遊ぶことばっかり考えて！」 (“thinks of nothing but play!”) | Rosalie; Oscar is trained and not scolded for play | the words differ; rank and hunger differ; the reproof of i0025 is a teacher’s and that of i0080 is for theft | stock comedy of naughty girls | likeness of two comic scoldings in different words, by placement; MODERATE | ROV-C0007 |
| ROV-FP-0003 | What most concerns a person is told to someone other than the person concerned | V01, i0098–i0193 | i0126 (Maria Theresa to Kaunitz), i0153 (Oscar, thought), i0163 (Antoinette to Oscar), i0167 (Louis to Mercy) | i0140: Antoinette states her motive to Mercy as messenger; i0152: Antoinette tells Oscar of her defeat; i0165: she does complain to Louis | Speech to a third person, or thought | Confidants are a plot convenience | Supported at MODERATE | ROV-C0018 |
| ROV-FP-0004 | Orders issued under a name that hides their author or intention | V01, i0098–i0193 | i0126 (Kaunitz for the Empress, ROV-A-0013), i0145 (King's name used by Adélaïde), i0154 (false order in Antoinette's name, ROV-A-0015) | i0120: the order worded as free choice is openly the King's; i0124: the warning names the King plainly | Politic, partisan and criminal uses | Ordinary court procedure | Supported at MODERATE | ROV-C0023 |

### Rose tally

From page notes, not a recount of every page. Story pages only; each page is counted once, under its main bearer. Roses on the edition's own pages (i0001–i0003, i0194, i0195) are left out.

| Volume | Antoinette | Another person, named | Object or setting | Uncertain, shared or unnamed bearer | Total pages |
|---|---|---|---|---|---|
| V01 | 22: i0008, i0010, i0013, i0015, i0029, i0042, i0044, i0046, i0055, i0067, i0068, i0069, i0071, i0073, i0074, i0106, i0108, i0175, i0177, i0179, i0189, i0191 | 5: i0018 (Maria Theresa, with a crown); i0113, i0134, i0135, i0157 (du Barry; on i0157 a rose-shaped knot) | 8: i0037 (frame of the bridal procession); i0043 (garland over the caption of the handing-over); i0104 (spray near the Marquise and Jeanne); i0114 (pillar); i0131 (hall; also an unnamed lady); i0137 (urn); i0167 (over Louis's couch); i0180 (garlands above the ladies who praise Jeanne) | 5: i0023 (between Oscar and Antoinette); i0086 (rosettes on unnamed ladies); i0092 (hat and fan, wearer not shown); i0129 (an unnamed lady's hair); i0141 (a skirt, wearer not noted) | 40 |

On i0008 the roses at Antoinette's profile also touch an unnamed uniformed figure; on i0055 they frame Antoinette and Louis together. The Antoinette column joins roses worn by her with roses drawn round her. The supplementary review also saw a rose on her bodice on i0014; the page notes do not record it, so it is not counted.

### Written words for a rose

| Volume | Locator | Written form and script | Speaker or channel | Referent | Standing |
|---|---|---|---|---|---|
| V01 | i0177 | 紅バラ (“crimson rose”): kanji 紅 with ruby べに, バラ in katakana | narration, caption | petals, in a simile for the colour of Antoinette's skin | story; the only entry in the story of V01 |
| V01 | i0001 | ばら (“rose” or “roses”) in ベルサイユのばら (“The Rose of Versailles”), hiragana | title of the edition | not stated | apparatus; the title returns on i0194, i0196 and i0198 |
| V01 | i0002–i0003 | “Roses” in “Les Roses de Versailles I”, PRINTED in Latin letters, plural | French title of the edition | not stated | apparatus; settles nothing |

## Channel and update rules

Every claim separates what the page shows, what a speaker, account, document or narration caption asserts and what the analyst infers. An account is its source's; it becomes SHOWN only where the page shows the matter independently of the telling, and a scene drawn inside a telling remains the teller's version unless the page marks it otherwise. Conflicting accounts stay side by side with their sources and horizons. A framing record states whose view it is; a work-level stance claim needs a pattern across channels, its counterexamples and its strongest rival. A clue receives prospective credit only if it was flagged in a freeze made before the disclosure and without outside knowledge of the outcome, including knowledge of a real person's fate; otherwise it is RETROSPECTIVE. Patterns start only after recurrence; a familiar shōjo or historical-drama device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Correct or reclassify with `correction_id | prior_record | date | old/new | source_basis | affected_claims`, with IDs `ROV-HC-nnn`, keeping the original description. A changed witness or packaging group invalidates unverified form claims until mapped. At each checkpoint, test whether an adaptation, general history, reception or an outside summary has shaped any depicted-history, account, action, framing, disclosure, monologue or form claim; confirm that no accuracy judgment has entered and that outside-context notes remain labelled and non-evidential; reread chronology, account and disclosure records at their own horizons; and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| ROV-HA-001 | No pages, panels, lettering, script or ruby inspected | NOT_INSPECTED at the start; 2026-12-28: V01 INSPECTED, all 198 images; V02–V09 NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| ROV-HA-002 | Setting, historical narration, account structure and depicted action unverified | NOT_ASSESSED at the start; 2026-12-28: ASSESSED for V01. Chronology confirmed with an order basis; historical narration and account revised; action limited to armed force, crowds under control, beatings, arrests and deaths | First-volume review confirms, revises or simplifies the chronology, historical-narration, account and action schemas |
| ROV-HA-003 | Referent of ばら unknown | OPEN_QUESTION; 2026-12-28: still open after V01 (ROV-Q-0001) | Established from inspected pages only, or recorded UNRESOLVED_AT_BOUNDARY |
| ROV-HA-004 | Layout, facing pages and colour of both packaging groups unverified | NOT_ASSESSED at the start; 2026-12-28: V01 VERIFIED, right to left, facing pages, colour on i0001–i0004 and i0195; V02–V09 NOT_ASSESSED | Verify before any spread, page-turn or colour claim, separately for each group |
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

| History ID | Date | Operation | Result |
|---|---|---|---|
| ROV-HH-001 | 2026-12-11 | Initialized depicted-history, outside-context, chronology, historical-narration, account, action, framing, disclosure, page-form, monologue, rendering-register, lettering and pattern schemas | No history, account, action, framing, disclosure or form finding |
| ROV-HH-002 | 2026-12-28 | V01 records | Records appended through volume 01; totals in the control table |
| ROV-HH-003 | 2026-12-28 | Architecture review repairs | Narration and account homes revised, order basis added, action home limited; 7 rows, a rose tally and a list of written rose words added; rows aligned with the supplementary review. Corrections ROV-HC-001 to ROV-HC-014 |
