---
title: "The Rose of Versailles — depicted history, framing and page form"
series: the-rose-of-versailles
artifact_id: ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER
artifact_type: historical_context_and_visual_form_ledger
generation: ROV-G1
version: "1.1"
status: canonical
authority_scope: "Depicted-history, chronology, narration, account, action, framing, disclosure, page-form, monologue, rendering, lettering and pattern schemas and records through volume 01"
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
| Outside-context notes | 0 | No outside historical knowledge supports a claim |
| Chronology and historical-narration records | 10 / 8 | Dates and ages as printed; narration kept apart from character knowledge |
| Account records | 12 | Each account stays with its source |
| Action records | 4 | What the page shows, and what it reports |
| Framing records | 7 | No single work-level stance is claimed |
| Disclosure and prolepsis records | 6 | Narrated anticipation earns the analyst no credit |
| Page layout, reading order and colour verified | Volume 01: right to left, facing pages; colour only on i0001–i0004 and i0195 | Edition-specific; volumes 03–08 are checked at admission |
| Inspected form, monologue and rendering instances | 14 | Selected instances, not a census |
| Motif or imagery patterns, including roses | 4 | Counter-instances recorded with each |
| Historical accuracy | OUT_OF_SCOPE | No accuracy finding is ever made |
| Anime, film, stage, reception or summary comparison | OUT_OF_SCOPE | No external event, line, costume, motive, outcome or stance claim |

This ledger keeps linked kinds of evidence retrievable together: what history the pages name and show and through which channel; when each scene is set and how the narration presents history; what accounts, rumours and documents claim and how they agree or differ; what crowds, fights and executions the pages show; how the work frames the court, the monarchy, the revolution, class and gender roles; and the page devices, monologue and rendering registers that carry each depiction and disclosure. Full reading or study prose owns the explanation; a row cannot make an event, an account, a stance or a pattern true by naming it. If the first-volume review finds no historical narration or little depicted action, those schemas stay sparse, the decision is recorded in the history table, and the ledger continues with the rest.

## Historical-context boundary

Named history is page evidence of what the work depicts. A depicted-history record states what the page names or shows and the channel that carries it; it never states whether the depiction is historically accurate, and no field exists for that. General historical knowledge an analyst used to frame a question is recorded as an outside-context note, linked to the question it framed, and is never cited as support for a claim. A real person named on the page is recorded as the work's figure. Where the pages themselves dispute a rumour, a public account or an official version, that dispute is an in-world account conflict, recorded as such. Historical narration captions are the work's presentation of history and are recorded as NARRATOR_PRESENTATION, never as verified fact and never as a character's knowledge.

## Record schemas

| Record / key | Required fields |
|---|---|
| Depicted history `ROV-H-nnnn` | What the page names or shows (court, office, institution, event, date, place, document, policy, unit, real person); channel (narration caption, dialogue, account, letter or document, map or genealogy, apparatus, image only); first locator and horizon; who in-world asserts it and with what knowledge; LABEL_ONLY where a name is applied without the page establishing what it refers to; related chronology, account, action, framing and claim records. No accuracy field |
| Outside context `ROV-OC-nnnn` | The general historical or other outside knowledge used; why it was used; the question it framed (question ID); the analyst who supplied it; statement that it supports no claim. Never cited as evidence |
| Chronology `ROV-T-nnnn` | Exact locator range; depicted time and its markers with source layer (caption date, dialogue, document, apparatus, inferred); elapsed-time or time-skip marker; ages shown; flashback or recollection with its teller and depicted time; device that marks the shift; ambiguity |
| Historical narration `ROV-HN-nnnn` | Exact caption region; what the narration asserts about history; date markers; relation to the adjacent scene (frames, summarizes, bridges, comments); whether it anticipates a later outcome (prolepsis, with what it anticipates); whether any character on the page shares that knowledge; quote status; related depicted-history and disclosure records |
| Account `ROV-A-nnnn` | Source (named person, rumour, letter, pamphlet, newspaper, decree, petition, song); audience; what is claimed; source's basis (WITNESSED, HEARD, DOCUMENT, INFERRED, UNSTATED); stated and possible motives; what the page shows of the matter (SHOWN_AS_TOLD, SHOWN_DIFFERENTLY, REPORTED_ONLY); omissions marked by the page; agreement or conflict with other accounts (IDs), preserved unharmonized; locators; related person, knowledge, vital-status and claim records |
| Action `ROV-X-nnnn` | Who, in which unit, household or group as named; orders or demands and who gave them, as shown or told; what the page shows of the crowd, fight, duel, arrest or execution; outcome SHOWN or REPORTED_BY; locators; related person, vital-status, page-form and framing records |
| Framing `ROV-FR-nnnn` | What is framed (a ruler, the court, aristocracy, the people, poverty and privilege, a revolt, an execution, loyalty, duty, gender roles, love, death); channel (character speech or thought with the holder named, narration or caption, apparatus, page form or rendering register); the proposed framing, stated descriptively; rival readings of the same material; counterexamples; whether the record concerns a character's view, the narration's presentation or a candidate work-level pattern; analyst EVALUATION, if any, in its own field and never merged with description |
| Disclosure `ROV-D-nnnn` | What is disclosed; to whom (named character, reader only, both); channel (dialogue, account, letter or document, flashback, narration, page turn, apparatus); first locator and horizon; earlier details now read as preparing it, each marked PROSPECTIVELY_FLAGGED (with its freeze reference) or RETROSPECTIVE; REVEALED_NOT_NEW where it concerns the past; affected knowledge, vital-status, account and claim records |
| Page/sequence form `ROV-F-nnnn` | Witness/image/panels or spread; literal description; structural feature (panel shape and count, borderless or bleeding panel, figure inset, montage, crowd or battle composition, reaction close-up, silent panel, repeated composition, page turn, spread, in-panel document, flashback marker, colour page); proposed effect and evidence label; confidence; rival account; related disclosure/person/action/framing/claim IDs; full reading anchor |
| Monologue/caption `ROV-M-nnnn` | Exact region; attribution and confidence; placement (inside balloon, floating, boxed, over image); interior thought versus narration versus letter voice; addressee if any; relation to shown action; rival attribution |
| Rendering register `ROV-R-nnnn` | Exact locator; register (ordinary, heightened, decorative background, floral or sparkle field, rose imagery, darkened ground, detailed costume or architecture, simplified comic, abstract); literal description first; proposed framing effect; whether the register breaks the work's own convention; no literal-event, symbolic, accuracy, endorsement or diagnostic inference by default |
| Lettering `ROV-L-nnnn` | Exact region; source-language form, script, ruby and quote status; class (speech, thought, caption, letter, diary, decree, pamphlet, sign, printed matter, title, foreign-script text, sound or state effect); attribution as supported; date or place stated in the lettering; minimal excerpt and gloss; channel limits |
| Pattern `ROV-FP-nnnn` | Proposed relation; witness scope; occurrence IDs; checked counter-instances; variation; competing account; supported effect or OPEN; related claims |

Quote status is EXACT_VERIFIED/WORKING_TRANSCRIPTION/PARAPHRASE. OCR, low-confidence handwriting, remembered adaptation lines and remembered outside descriptions are not exact verification. Ruby is recorded with its base text, never in place of it. French names, titles and words are recorded in their katakana or ruby source form with a descriptive gloss; a restored French spelling is never presented as the page's wording. Sound and state effects can describe manner or atmosphere rather than audible events. Decorative rendering, rose imagery and detailed costume drawing are described first; any psychological, symbolic, historical or political meaning remains inference until recurrence or clear dramatic alignment supports it.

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
| ROV-H-0008 | First official visit of the Dauphin and Dauphine to Paris, Tuesday 8 June 1773; Notre-Dame to the Tuileries; 400,000 people | Narration | i0174; V01 | Narration; Oscar says 200,000 at the balcony (i0178) | No | ROV-T-0009, ROV-HN-0005 |
| ROV-H-0009 | Masked ball at the Opéra, night of 30 January 1774 | Dialogue, narration | i0188, i0192; V01 | Antoinette; narration | No | ROV-T-0010 |

### Chronology records

| ID | Locators | Depicted time, marker and layer | Elapsed time | Ages shown | Recollection and teller | Marking device | Ambiguity |
|---|---|---|---|---|---|---|---|
| ROV-T-0001 | i0005-i0009 | 1755; 2 November 1755 for Antoinette; caption | — | newborns | none | boxed captions | Fersen is drawn adult |
| ROV-T-0002 | i0015-i0025 | Antoinette about 11, Dauphin turning 12; dialogue | anecdote of her at 7 (i0015) | about 11; Oscar about 11 by the 1755 caption | Mozart anecdote at 7 | caption | Oscar’s age is inferred |
| ROV-T-0003 | i0026-i0037 | nearly 13 (i0026); 1769 and age 14 (i0033); two months before parting (i0036); April 1770 (i0037) | about two years pass between i0023 and i0026 without a caption | nearly 13; 14 | remembered child at i0035 | captions; dialogue | 14 is given for 1769 without a month |
| ROV-T-0004 | i0038-i0055 | 21 April 1770; 16 May; captions | about three and a half weeks | 14 | none | captions | meeting at i0048-i0049 undated |
| ROV-T-0005 | i0055-i0097 | festival season 1770; King says barely 15 at i0092 | months, not captioned | 14; 15 | the mother’s account of the Valois house | dialogue only | order of Jeanne’s departure against the court scenes is by placement |
| ROV-T-0006 | i0098–i0139 | Undated; bystanders say months of silence (i0110); “next day” (i0122); an express to Vienna and an answer (i0125–i0127) | Weeks at least | Antoinette 15 (i0092) | None | Labels and column transition | Order against Jeanne's training not fixed |
| ROV-T-0007 | i0140–i0147 | July 1771, narration | — | 15 by birth date | None | Box | The failed evening and the King's cry are taken as consecutive |
| ROV-T-0008 | i0148–i0153 | 1 January 1772, narration | About two years since her arrival, narration's rounding | 16 (i0153, i0169) | None | Box; result told before the scene | — |
| ROV-T-0009 | i0174–i0179 | Tuesday 8 June 1773, narration | About a year and a half after the last dated scene | Louis 18, Antoinette 17 (narration) | None | Boxes over sunburst | Rosalie's dismissal and Fersen's arrival stand before it, undated |
| ROV-T-0010 | i0188–i0193 | Night of 30 January 1774, narration on i0192 | Between seven and eight months after the Paris visit | Antoinette 18 by birth date, not restated | None | Date box after the unmasking | Jeanne's reception and the attack on Rosalie fall between, undated; 2–3 years of training (i0180) |

### Historical narration records

| ID | Caption region | What it asserts | Date markers | Relation to scene | Anticipates outcome? | Shared by a character? | Quote status | Related records |
|---|---|---|---|---|---|---|---|---|
| ROV-HN-0001 | i0005 p1 c2 | three people born who will have a fateful meeting at Versailles; Fersen will one day stir the hearts of ladies | 1755 | frames the whole | yes: the meeting; Fersen’s effect | no | EXACT_VERIFIED | ROV-D-0001 |
| ROV-HN-0002 | i0008 c2; i0015 p3 | Antoinette is the queen of tragedy; her charm lasts until just before her death | none | comments on comic scenes from outside | yes: tragedy and death, without date or cause | no | EXACT_VERIFIED | ROV-C0010 |
| ROV-HN-0003 | i0037 c4; i0055 | festivities that decide the greatest turn of fate in her life; she becomes one of the French royal house at 14 | April 1770; 16 May | summarises ceremony in place of scene | i0037 only, unspecified | no | EXACT_VERIFIED | ROV-T-0003; ROV-T-0004 |
| ROV-HN-0004 | i0148 boxes | On 1 January 1772, about two years after the arrival, du Barry “received” her first word (receiving verb, introduced by なんと, “would you believe it”) | 1 January 1772 | Announces the outcome before the scene and takes an attitude to it; nothing is told of the interval since July | Only by one page | The court will | PARAPHRASE | ROV-C0012 |
| ROV-HN-0005 | i0169 boxes | Self-respect and pride newly born in the girl of sixteen had become firm; she needed nobody's favour to obtain jewels | Sixteen | Interprets a wordless exit; speaks of jewels and others' power only and names no cause | No | First clause is given as her knowledge | PARAPHRASE | ROV-C0015 |
| ROV-HN-0006 | i0173 captions | Fersen's studies; the fated meeting of Antoinette, Oscar and Fersen is close at hand | “Soon” | Bridges to a later scene | Yes: the meeting (reached in part on i0190–i0193) | None of the three | PARAPHRASE | ROV-D-0004 |
| ROV-HN-0007 | i0179 captions | If Antoinette had never forgotten the emotion, happiness and people's love of this day she might not have had to become the queen of tragedy | “This day”: 8 June 1773 | Breaks a glad scene | Yes: tragedy, now tied to forgetting; doubly hedged | None | PARAPHRASE | ROV-C0019 |
| ROV-HN-0008 | i0174, i0177 captions | Crowd of 400,000; her walk, lip and complexion like petals of a crimson rose on milk | Tuesday 8 June 1773 | Frames and praises | No | The people voice similar praise | PARAPHRASE; simile quoted at ROV-L-0003 | ROV-L-0003, ROV-Q-0001 |

### Account records

| ID | Source | Audience | Claim | Basis | Motive | What the page shows | Omissions marked | Agreement or conflict | Locators | Related records |
|---|---|---|---|---|---|---|---|---|---|---|
| ROV-A-0001 | narration citing a surviving episode | reader | Mozart proposed marriage to Antoinette when she was 7 | DOCUMENT or tradition, unnamed | shows her charm | drawn as a scene; marked as anecdote (エピソードものこっている) | none marked | none | i0015 | ROV-HN-0002 |
| ROV-A-0002 | ROV-P0018 (the mother) | Jeanne and Rosalie | their father was the last noble of Valois; he loved her, a maid, and died soon after a birth | WITNESSED by her own claim | tenderness; an old family tale | REPORTED_ONLY; no document | no name for him | Jeanne repeats it to the Marquise as an orphan’s claim (i0081) | i0057-i0058 | ROV-C0007 |
| ROV-A-0003 | ROV-P0015 (the aunts) | ROV-P0001 | du Barry was born low, was a harlot, and is the King’s mistress | UNSTATED | grievance over their father; use of Antoinette | mistress status consistent with i0078-i0079; the rest REPORTED_ONLY | their interest is shown by grins | harlotry repeated by court gossip (i0092) | i0075; i0077 | ROV-A-0005 |
| ROV-A-0004 | ROV-P0015 (the aunts) | ROV-P0001 | du Barry made a paper marriage and poisoned Count du Barry the next day; takes bribes, names ministers | UNSTATED | as above | REPORTED_ONLY; boxed captions with the aunts’ sentence endings over a pen, a document and her portrait | no source named | poisoning not repeated by the gossip of i0092-i0093; influence supported by i0079 and i0091 | i0076 | ROV-F-0002; ROV-C0011 |
| ROV-A-0005 | court gossip, in part boxed | the court; perhaps du Barry’s report to the King | du Barry is a commoner from the harlots and cannot hide low birth | HEARD | contempt of rank | REPORTED_ONLY | frame ambiguous between du Barry’s report and the narration | agrees with ROV-A-0003 on origin | i0092-i0093 | ROV-A-0003 |
| ROV-A-0006 | rumour in France | ROV-P0009, then ROV-P0002 | Antoinette’s beauty has the Austrian court turned upside down | HEARD | — | SHOWN_AS_TOLD in comic form at i0011-i0015 | — | agrees with narration on her charm | i0022 | ROV-K-0003 |
| ROV-A-0007 | ROV-P0015 the King's daughters | ROV-P0001 Marie Antoinette | Du Barry petitions for Oscar's mother in order to win Oscar's popularity | HEARD | Hatred of du Barry; possession of Antoinette | SHOWN_AS_TOLD (i0113) | — | Same boxed form as their poisoning story, which stays unconfirmed | i0115–i0116 | ROV-C0023 |
| ROV-A-0008 | ROV-P0008 Madame du Barry | Herself (thought) | Low birth, title, castles, power acquired | WITNESSED | Pride | REPORTED_ONLY | Silent on harlotry, paper marriage and poisoning | Confirms part of the daughters' account (i0075–i0076) | i0129 | ROV-PO-0014 |
| ROV-A-0009 | ROV-P0012 Mercy | ROV-P0001 Marie Antoinette | The court uses a traceless poison; the King would not shrink from war | UNSTATED for poison; own inference for war | To win her consent; sincere fear for the alliance | SHOWN_DIFFERENTLY: the King's words on i0136 name neither; he cries war on i0147 | The King had hinted only at her safety (身の安全, “personal safety”); Mercy does not report his actual wording | Poison echoes i0076 | i0137–i0138 | ROV-C0023 |
| ROV-A-0010 | ROV-P0008 Madame du Barry | Those present | The wine brought by Oscar's mother was poisoned at Antoinette's or her own instigation | WITNESSED as to the collapse | Revenge; INFERENCE, HIGH that she arranged it | SHOWN_DIFFERENTLY | The false order | Oscar calls it a play (i0161) | i0157–i0161 | ROV-X-0001 |
| ROV-A-0011 | ROV-P0020 Nicolas de La Motte | ROV-P0016 Rosalie | Jeanne asked for the beating and said he might kill her | HEARD from Jeanne | Boast and threat | REPORTED_ONLY as to killing | — | Jeanne's “lesson” (i0187) confirms the sending; her 「そのとおり……」 (“just so …”) may answer Rosalie's charge of attempted killing or her words about being in the way (i0186) | i0184–i0185 | ROV-C0021 |
| ROV-A-0012 | ROV-P0019 Marquise de Boulainvilliers | Society guests | Jeanne lived in a country castle; is a distant relation | INFERRED or invented | Credit of her house | SHOWN_DIFFERENTLY (i0080–i0083) | Begging and the street | Jeanne reuses the castle on i0182 | i0103–i0104 | ROV-C0020 |

### Action records

| ID | Who | Orders and source | What the page shows | Outcome and source | Locators | Related records |
|---|---|---|---|---|---|---|
| ROV-X-0001 | ROV-P0008 du Barry, ROV-P0010 Oscar's mother, ROV-P0021 the candle girl, ROV-P0002 Oscar | False order in Antoinette's name; du Barry tells the girl to drink | The girl drinks and collapses; du Barry accuses; Oscar enters sword in hand, draws it and puts it to du Barry's breast | Collapse SHOWN; death UNCONFIRMED; no inquiry | i0154–i0162 | ROV-V-0005, ROV-C0017 |
| ROV-X-0002 | ROV-P0002 Oscar and the Guards, Paris crowd | Antoinette: do not strike the people | Oscar shouts the crowd back; no blow is drawn | SHOWN | i0175–i0176 | ROV-S-0014 |
| ROV-X-0003 | ROV-P0020 La Motte, ROV-P0016 Rosalie | Sent by Jeanne; licence to kill by his account | Whips Rosalie, who bleeds and escapes | SHOWN | i0184–i0186 | ROV-A-0011 |
| ROV-X-0004 | The unmasked man, ROV-P0001 Antoinette, ROV-P0002 Oscar | None | He takes off her mask without leave; Oscar's sword at his breast | SHOWN; unresolved at the volume break | i0192–i0193 | ROV-E-0027 |

### Framing records

| ID | What is framed | Channel and holder | Proposed framing | Rival reading | Counterexamples | Whose view | Analyst evaluation |
|---|---|---|---|---|---|---|---|
| ROV-FR-0001 | female competence as exception | narration i0010; Noailles i0049; Oscar herself i0087 | 女ながら and 女とはいえ mark ability or office as standing against sex | each phrase may be a set idiom of praise | General Jarjayes makes no exception (i0006) | narration, a character and self-report; not a work-level stance | none offered |
| ROV-FR-0002 | splendour and poverty | page layout i0055; i0085; Jeanne’s thought i0058 | palace and poor room set side by side by cuts, without caption | contrast may serve plot parallel more than judgment | commoners enjoy the festivity (i0033, i0056) | candidate work-level pattern by layout | none offered |
| ROV-FR-0003 | court opinion and favour | Oscar i0088, i0097; nobles i0096 | the court is a body of people calculating profit | Oscar’s view is partisan and includes amusement | Noailles and the ladies also show real admiration (i0068, i0073) | character’s view, with scenes that match it | none offered |
| ROV-FR-0004 | The quarrel at court as contest and theatre | Narration (勝利, i0122), court gossip (wager i0110, セリフ i0141), Oscar (観戦 i0097, 芝居 i0161) | Private conduct is watched, bet on and scripted by all ranks | Comedy for its own sake | Both principals treat it as recognition and dignity (i0123, i0130) | Candidate work-level pattern | — |
| ROV-FR-0005 | Life without rank inside a contest of rank | Scene (i0157–i0160), Oscar's sentence | The candle girl is used by du Barry, named as used by Oscar, and then passes out of the story | The omission is mere economy of plot | Rosalie's half loaf gives the unranked a scene of their own (i0172) | Candidate; whether the work marks the omission is OPEN | — |
| ROV-FR-0006 | Poverty and privilege | Dialogue of the poor; Fersen's remark (i0173); adjacency of sums (5,000 and 700,000 livres against one loaf) | Hardship is shown beside court expense and no voice joins them | Adjacency is ordinary scene alternation | The people link future ease to Antoinette (i0177) | Candidate work-level pattern by arrangement | — |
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

### Page and sequence form records

| ID | Locators | Description | Structural feature | Proposed effect, label | Confidence | Rival account | Related records |
|---|---|---|---|---|---|---|---|
| ROV-F-0001 | i0053 p1 | the ordered first kiss drawn borderless with petals and closed eyes beside a thought of feeling nothing | decorative ground against interior text | ornament follows the occasion; INFERENCE | HIGH | irony may be local to this scene | ROV-C0005 |
| ROV-F-0002 | i0076; i0092 p4 | boxed captions carry the aunts’ and the gossips’ words | caption box without narrator | the account borrows the form used for narrated fact; INFERENCE | HIGH | a convenience for long speech | ROV-A-0004; ROV-A-0005 |
| ROV-F-0003 | i0055; i0079-i0080; i0085 | cuts between palace and poor room, without caption, the second after a shared phrase たまるものか and たまるもんか | juxtaposition by layout and wording | links the wishes of Jeanne, du Barry and Antoinette; INFERENCE | MODERATE | ordinary alternation of plots; stock phrase | ROV-FR-0002; ROV-C0007 |
| ROV-F-0004 | i0099, i0133, i0140, i0156 | Full-height or full-width black starred column | Transition and pressure device | Joins Vienna to Paris; stands by Antoinette's forced consent and Oscar's run (INFERENCE) | MODERATE | Tone technique without fixed meaning | Earlier instances i0040–i0042 |
| ROV-F-0005 | i0116 | Oscar at full length, arms wide, over the faces of both women and the aunts | Figure inset of an absent person | Shows her as the object of two bids (INFERENCE) | MODERATE | Conventional dramatic stance | ROV-E-0019 |
| ROV-F-0006 | i0146–i0147 | Laughing servants on the right page, the King's cry for war on the left | Facing pages | One event in two registers by rank (INFERENCE) | MODERATE to HIGH | Ordinary scene change | ROV-FR-0004 |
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
| ROV-R-0001 | i0042 | decorative background with roses | full page, black ground, white rays, open white roses, tearful smile, arms opened | presents the title as a poster image after tears | no; same register as i0030 and i0069 |
| ROV-R-0002 | i0018, i0092, i0108, i0113–i0115, i0134–i0137 | Rose imagery | Roses beside Maria Theresa and a crown, on a dress, on Antoinette's gown, on du Barry's bodice, a pillar and an urn; a selection | Ornament of court dress and setting; no fixed bearer | Breaks any rule that roses belong to Antoinette |
| ROV-R-0003 | i0160, i0169, i0173 | Decorative flowers | Large open stamened or poppy-like flowers behind Oscar, then Antoinette, then Fersen, Oscar and Antoinette together | Marks heightened moments of the three leads without roses | No fixed value stated |
| ROV-R-0004 | i0182 | Decorative flowers | Five-petalled blossoms round Jeanne's embrace of Rosalie | Convention of tenderness used for a deceit | Shows that flowers do not certify feeling |

### Lettering records

| ID | Region | Form, script, ruby, quote status | Class | Attribution | Date or place stated | Excerpt and gloss | Limits |
|---|---|---|---|---|---|---|---|
| ROV-L-0001 | i0054 | Latin handwriting: “Marie Anton…”, “Josephe Jeann…”; blot | signature on a marriage certificate | Antoinette | 16 May by the preceding caption | PRINTED fragments | cut by the frame |
| ROV-L-0002 | i0041 | 美しき泉 with ruby シェーンブルン | thought or speech in a box | Antoinette by content | — | (“beautiful spring”, read “Schönbrunn”) | box form otherwise used by narration |
| ROV-L-0003 | i0177 | 紅バラ, ruby べに for 紅, バラ in katakana; EXACT_VERIFIED | caption | Narration | — | 「ミルクに紅バラの花びらをうかべたような」 (“as though petals of a crimson rose had been floated on milk”) | Simile for complexion; not a name; script differs from the title |

### Pattern records

| ID | Proposed relation | Scope | Occurrences | Counter-instances | Variation | Competing account | Supported effect or OPEN | Related claims |
|---|---|---|---|---|---|---|---|---|
| ROV-FP-0001 | Drawn roses gather about Antoinette’s person and title | V01 i0001-i0097 | i0008; i0015; i0029; i0037; i0042-i0044; i0046; i0055; i0067-i0069; i0071; i0073 | i0023 lies between Oscar and Antoinette; i0018 beside Maria Theresa and a crown; i0092 hat, fan and dress with uncertain wearer; high moments without roses at i0027, i0035, i0053 | display, title, grief and private tea | routine ornament for the most decorated figure | OPEN | ROV-Q-0001 |
| ROV-FP-0002 | Two play-loving daughters scolded by mothers | V01 i0001-i0097 | i0025; i0031; i0035; i0056; i0080 | Rosalie; Oscar is trained and not scolded for play | rank and hunger differ | stock comedy of naughty girls | comparison by wording and placement; MODERATE | ROV-C0007 |
| ROV-FP-0003 | What most concerns a person is told to someone other than the person concerned | V01, i0098–i0193 | i0126 (Maria Theresa to Kaunitz), i0153 (Oscar, thought), i0163 (Antoinette to Oscar), i0167 (Louis to Mercy) | i0140: Antoinette states her motive to Mercy as messenger; i0152: Antoinette tells Oscar of her defeat; i0165: she does complain to Louis | Speech to a third person, or thought | Confidants are a plot convenience | Supported at MODERATE | ROV-C0018 |
| ROV-FP-0004 | Orders issued under a name that hides their author or intention | V01, i0098–i0193 | i0126 (Kaunitz for the Empress), i0145 (King's name used by Adélaïde), i0154 (false order in Antoinette's name) | i0120: the order worded as free choice is openly the King's; i0124: the warning names the King plainly | Politic, partisan and criminal uses | Ordinary court procedure | Supported at MODERATE | ROV-C0023 |

## Channel and update rules

Every claim separates what the page shows, what a speaker, account, document or narration caption asserts and what the analyst infers. An account is its source's; it becomes SHOWN only where the page shows the matter independently of the telling, and a scene drawn inside a telling remains the teller's version unless the page marks it otherwise. Conflicting accounts stay side by side with their sources and horizons. A framing record states whose view it is; a work-level stance claim needs a pattern across channels, its counterexamples and its strongest rival. A clue receives prospective credit only if it was flagged in a freeze made before the disclosure and without outside knowledge of the outcome, including knowledge of a real person's fate; otherwise it is RETROSPECTIVE. Patterns start only after recurrence; a familiar shōjo or historical-drama device may be routine design rather than meaning specific to this work.

Append consequential records within the accepted volume transaction. Reclassify with `revision_id | prior_record | date | old/new | reason/source_basis | affected_claims`, keeping the original description. A changed witness or packaging group invalidates unverified form claims until mapped. At each checkpoint, test whether an adaptation, general history, reception or an outside summary has shaped any depicted-history, account, action, framing, disclosure, monologue or form claim; confirm that no accuracy judgment has entered and that outside-context notes remain labelled and non-evidential; reread chronology, account and disclosure records at their own horizons; and downgrade what the pages do not support.

| Administrative ID | Initial condition | State | Closure/limit |
|---|---|---|---|
| ROV-HA-001 | No pages, panels, lettering, script or ruby inspected | NOT_INSPECTED | Actual mapped STILL_IMAGE inspection |
| ROV-HA-002 | Setting, historical narration, account structure and depicted action unverified | NOT_ASSESSED | First-volume review confirms, revises or simplifies the chronology, historical-narration, account and action schemas |
| ROV-HA-003 | Referent of ばら unknown | OPEN_QUESTION | Established from inspected pages only, or recorded UNRESOLVED_AT_BOUNDARY |
| ROV-HA-004 | Layout, facing pages and colour of both packaging groups unverified | NOT_ASSESSED | Verify before any spread, page-turn or colour claim, separately for each group |
| ROV-HA-005 | Historical accuracy | OUT_OF_SCOPE | Never assessed inside the project |
| ROV-HA-006 | Anime, films, stage productions, general history, reception and summaries not admitted | SOURCE_SCOPE_LIMIT | No external event, line, costume, motive, outcome, stance or correction; a side-story lane would be separately governed |

| History ID | Date | Operation | Result |
|---|---|---|---|
| ROV-HH-001 | 2026-12-11 | Initialized depicted-history, outside-context, chronology, historical-narration, account, action, framing, disclosure, page-form, monologue, rendering-register, lettering and pattern schemas | No history, account, action, framing, disclosure or form finding |
| ROV-HH-002 | 2026-12-28 | V01 records | Records appended through volume 01; totals in the control table |
