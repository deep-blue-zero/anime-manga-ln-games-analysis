---
title: "Yoroizuka Mizore (鎧塚みぞれ) — HIBIKE V2 character monograph, draft 0.1"
artifact_id: HIBIKE-MIZORE-CHARACTER-MONOGRAPH
artifact_type: character_monograph
series: HIBIKE
generation: V2
media: Japanese prose
character: Yoroizuka Mizore
character_japanese: 鎧塚みぞれ
scope: "Full model across the corpus (HIBIKE-V01–V14; she appears in V02–V04 and V07–V14). State-addressable from MIZORE@JHS3 to MIZORE@UNI1_V14. V11–V12 mainline, V13 retrospective/publication-later and V14 end-state evidence are kept distinct."
version: '0.2'
tier: A
tier_scope: "Project-local Tier A for the band-arc states MIZORE@Y2_PRECRISIS–MIZORE@Y3_POST_KANSAI (V02–V09). States from V10 onward rest on Tier-B-level evidence (few occurrences, all focalised by others). Not a global capability grade."
simulation_readiness: draft_unvalidated
validation_status: "not_validated — no sealed probe, fidelity review or replay test has been run on this draft"
source_boundary: "Working-plane Japanese text HIBIKE-V01–V14 only, through wave-1 specialists' inspected ranges and wave-2 verification windows. No adaptation, web or recalled material. No Mizore-focal passage exists after V08."
canonical_home: 04 Character Modeling/HIBIKE_MIZORE_CHARACTER_MONOGRAPH.md
created: 2026-12-06
updated: 2026-12-06
macrp_run: HIBIKE-MACRP-2026-12-A
reconciliation_record: drafts/MIZORE/INT-MIZORE_RECONCILIATION.md
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
---

# Yoroizuka Mizore (鎧塚みぞれ) — character monograph (draft 0.2)

> **Version note.** This is draft 0.2. It revises draft 0.1 in response to three independent reviews (fidelity, adversarial and name-and-reference, and self-containment). The front matter is unchanged except for `version`, so the `title` string still reads "draft 0.1" and `validation_status` still describes the state before those reviews; §24 states the current position. §25 maps every review item to the change made or the reason it was declined.

## 0. Orientation: who, what and when

This section introduces, in brief, every person, institution, competition stage, term and story event the rest of the monograph relies on. Locators (`VXX/SNN/P####`) point to a passage that supports each statement. Nothing here is a claim about Mizore's interior.

### 0.1 The work and its narration

- The source is a Japanese prose novel series about the concert band (吹奏楽部) of Kitauji High School (京都府立北宇治高等学校, V03/S04 P1370), a public high school in Kyoto Prefecture.
- Most sections are narrated through Oumae Kumiko, a euphonium player one school year below Mizore. Some sections are narrated through Mizore herself, or through Nozomi, Yuuko or Natsuki (§1, Focalization).
- Most characters speak Kansai dialect. Mizore speaks standard Japanese (§12).

### 0.2 School years and the state labels

- Japanese school years run from April to March. Middle school (JHS) and high school each last three years.
- The labels used here are **Mizore's own** school years:
  - `JHS3`: her third and final middle-school year;
  - `Y1`, `Y2`, `Y3`: her first, second and third high-school years;
  - `UNI1`: her first university year.
- Kumiko is one year below her. Mizore's Y2 is Kumiko's first year; Mizore's Y3 is Kumiko's second year; Mizore's UNI1 is Kumiko's third year.
- Where each volume falls for Mizore:

| Volume(s) | Mizore's year | Note |
|---|---|---|
| V02/S01 | JHS3 summer | Prologue, Mizore-focal |
| V04/S10 | Y1 summer | Published after V02, set before it |
| V02–V03 | Y2 summer–autumn | Kumiko's first year |
| V07 | Y2 winter | Regular-concert committee |
| V08–V09 | Y3 spring–summer | Kumiko's second year |
| V10/S12 | Y3 autumn–winter | Retired, preparing for her entrance exam |
| V13 | Y3 January–March (present frame), with flashbacks to Y1–Y2 | Published after V10 and V12 |
| V10/S01, V10/S13; V13/S04 | Graduation | — |
| V11 | UNI1 spring | No scene with Mizore; three recaps and one reported remark |
| V12/S02–S03 | UNI1 summer | Her first university concert |
| V14/S07 | UNI1 summer | A trip with the other three of "the four" |

### 0.3 People

| Person | Who they are | Relation to Mizore | Speech | Locators |
|---|---|---|---|---|
| **Kasaki Nozomi** (傘木希美) | Same year; flute | Spoke to Mizore and invited her to play when Mizore had no friends in middle school; president of their middle-school band in JHS3; quit Kitauji's band in Y1 summer without telling Mizore and sought to return in Y2; soloist with Mizore in the Y3 competition piece; later at the same university as Yuuko and Natsuki | Kansai dialect; first person わたし in V02, うち in V08–V09 | V02/S04 P0285; V02/S01 P0027-0028; V02/S03 P0168; V08/S05 P0044; V09/S01 P0012; V11/S04 P0123 |
| **Yoshikawa Yuuko** (吉川優子) | Same year; trumpet; from Mizore's middle school | Mizore found her hard to deal with in middle school; becomes her protective friend after Y1; band president in Y3 | Kansai dialect | V04/S10 P0022; V09/S02 P0092, P0178 |
| **Nakagawa Natsuki** (中川夏紀) | Same year; euphonium | Vice-president in Y3; Yuuko's sparring partner; focalizer of V13/S01–S05 and V14/S07; holds mixed views of Mizore | Kansai dialect | V02/S02 P0044; V09/S02 P0007, P0178 |
| **"The four"** | Mizore, Nozomi, Yuuko and Natsuki | Same-year friends; the other three were accepted to the same university, and Mizore to a music college | — | V13/S02 P0056; V11/S04 P0123 |
| **Oumae Kumiko** (黄前久美子) | One year below; euphonium; principal narrator | Mizore's co-chair on the regular-concert committee (Y2 winter) and the person she most often confides in | Not modeled here | V02/S03 P0493; V07/S01 P0281; V09/S05 P0172 |
| **Kousaka Reina** (高坂麗奈) | Kumiko's year; trumpet | Challenges Mizore at the Y3 camp about holding back in the solo; Mizore calls her 高坂さん (specialist-reported) | — | V10/S12 P0253; V09/S04 P0269-0275 |
| **Kenzaki Ririka** (剣崎梨々花) | Oboe; first-year in Mizore's Y3 | The junior Mizore calls 剣崎さん; later part leader, "entrusted" by Mizore | — | V09/S02 P0221; V10/S12 P0235; V11/S03 P0987 |
| **Taki** (滝) | Band adviser (顧問) and conductor | Rebalances the band around her Y3 sound; lends her a practice room in Y3 winter; the music college she enters is his alma mater | Polite standard speech | V02/S02 P0004; V10/S12 P0231; V11/S04 P0123 |
| **Niiyama Satomi** (新山聡美) | Visiting woodwind instructor | Tells her in Y2 that playing is not a duty; in Y3 spring sees potential in her and suggests music college; in Y3 summer helps her rethink the solo | Standard Japanese (as quoted) | V02/S03 P0253, P0753; V08/S05 P0018-0020; V09/S04 P0690-0704 |
| **Hashimoto** (橋本) | Visiting percussion instructor | In Y2 calls her solo boring, "like a robot playing" | Kansai dialect | V02/S03 P0255, P0463 |
| **Tanaka Asuka** (田中あすか) | One year above Mizore; vice-president and low-brass leader in Y2 | Keeps Nozomi out of the band until the Y2 competition ends, to protect Mizore | — | V02/S02 P0010; V02/S03 P0544 |
| **Ogasawara** (小笠原) | One year above; president in Y2; baritone saxophone | Retired by Y2 winter ("former president") | — | V02/S02 P0015; V07/S01 P0403 |
| **Kaori** (香織) | One year above; trumpet | Kind senior Mizore admires in Y1; calls her みぞれちゃん; retired by Y2 winter | — | V04/S10 P0039-0040; V07/S01 P0407 |
| **The quit-day senior** | An unnamed senior | Tells Mizore that Nozomi has quit | — | V04/S10 P0002-0012 |
| **Sumire** (菫) | A first-year in Mizore's Y1 | Proposed that the first-years quit together | — | V13/S02 P0629 |

### 0.4 The band as an institution

- **Parts and officers.** Players belong to instrument parts (パート) with part leaders; Mizore is in the double-reed part (oboe and bassoon) (V09/S02 P0221). The band has a president (部長) and a vice-president (副部長): Ogasawara and Asuka in Mizore's Y2 (V02/S02 P0010, P0015); Yuuko and Natsuki from Y2 winter (V07/S01 P0252, P0403; V09/S02 P0178).
- **Mizore's place.** In Y1 and Y2 she is the band's only oboist (V04/S10 P0005; V03/S02 P0345). In Y2 she has the solo in the set piece (V03/S02 P0345). In Y3 Ririka joins the oboes.
- **Auditions and A/B membership.** The summer competition limits the performing ensemble to 55 players (V02/S03 P0492). Auditions (オーディション) decide who plays and who takes solos and first parts (V09/S04 P0260, P0262). Those chosen are the A members (Ａメンバー, "A"); the rest are B members (V09/S05 P0171). As the only oboist, Mizore was placed in A as a first-year (V04/S10 P0005; V02/S03 P0159).
- **Retirement.** Third-years retire after the competition season; in Y3 this follows Kansai and a later concert (V09/S05 P0171). Retired seniors may still visit (V07/S01 P0341; V07/S02 P0189).
- **Regular concert (定期演奏会).** A winter concert run by a committee. In Y2 winter Mizore and Kumiko are its co-chairs (定期演奏会係) and build the programme (V07/S01 P0251-0257, P0281).
- **Ensemble contest (アンサンブルコンテスト, アンコン).** A winter contest for small groups. Practising "until March" would mean reaching its national stage (V10/S12 P0232-0234). In Y3 winter, retired third-years whose entrance exams were over (Nozomi, Yuuko, Natsuki) planned to enter, and Nozomi suggested inviting Mizore (V10/S12 P0673; P0721).
- **Training camp (合宿).** A summer camp before the Y3 Kansai competition (V09/S04, roughly P0014-P0892). The hug refusal, Reina's challenge, the dawn talk, the Niiyama consultation and the full run all take place there.
- **Recommendation route (推薦枠).** Mizore applied to the music college through a recommendation place. It has very few places and fierce competition; the result came through a teacher; had she failed, she would have sat the general exam for the same school (V13/S03 P0008).

### 0.5 The competition ladder, and two meanings of "Kansai"

- **Ladder.** The national band competition (吹奏楽コンクール) runs district → prefectural → regional (for Kyoto, the Kansai regional) → national. Every group gets gold, silver or bronze; only some gold winners advance (V03/S02 P0012). A gold that does not advance is called ダメ金 (V02/S01 P0024, at the prefectural stage; V09/S04 P1497, at Kansai). Minami reached Kansai six times and never reached nationals (V02/S01 P0024).
- **"Kansai" has two meanings.** (1) The Kansai regional competition (関西大会), a stage of the ladder. (2) Kansai dialect (関西弁). In this monograph "Kansai" on its own means the competition; the dialect is always written "Kansai dialect".
- **Results that matter for Mizore.**

| Year | Group | Result | Locator |
|---|---|---|---|
| JHS1 | Minami Middle School (南中) | Kansai gold | V02/S01 P0026 |
| JHS2 | Minami | Kansai silver | V02/S01 P0026 |
| JHS3 | Minami | Silver at the Kyoto prefectural stage; did not reach Kansai | V02/S01 P0036 |
| Y1 | Kitauji | Not used by any claim here; not located | — |
| Y2 | Kitauji | Prefectural → Kansai → nationals; bronze at nationals | V02/S02 P0065; V03/S04 P1370 |
| Y3 | Kitauji | Kansai gold without advancement (ダメ金) | V09/S04 P1497 |

### 0.6 Story events relied on (story order)

1. **JHS3 summer.** Minami's prefectural silver. Earlier, Nozomi, newly president, had urged 「マジで全国行こうな」, and Mizore nodded silently (V02/S01 P0027-0028, P0036).
2. **Y1 April.** Mizore joins Kitauji's band because Nozomi does (V13/S02 P0440-0457, flashback).
3. **Y1 summer: the quitting.** First-years at odds with third-years over how seriously to practise decided to leave together. Sumire proposed it on a walk home; Nozomi said 「ちょっと保留でいい？」. Mizore, an A member, was not on the walk (V13/S02 P0626-0634). Nozomi quit without telling Mizore, who heard from a senior (V04/S10 P0001-0018). Yuuko stayed in the band and approached Mizore (V04/S10 P0020-0068).
4. **Y2 summer (V02).** Nozomi asks to return. Asuka holds her off until the competition is over, because Mizore is still traumatised by Nozomi's quitting (V02/S03 P0544). Mizore flees from Nozomi's flute (V02/S02 P0798-0819), hides in an empty classroom, talks first to Kumiko alone and then to Yuuko, and finally asks Nozomi why she was not invited (V02/S04 P0262-0392). Kitauji advances from Kansai to nationals (V03/S04 P1370).
5. **Y2 autumn (V03).** Nationals: bronze (V03/S04 P1370).
6. **Y2 winter (V07).** The third-years have retired. Mizore and Kumiko co-chair the regular concert. The retired Ogasawara and Kaori visit (V07/S01 P0402-0408). The seniors' graduation ceremony is the day after a V07/S02 scene (V07/S02 P0179, P0189).
7. **Y3 spring (V08).** Niiyama suggests music college (V08/S05 P0018-0020). Nozomi shows a music-college pamphlet; Mizore says she will apply if Nozomi does (P0045-0049).
8. **Y3 summer (V09).**
   - The free piece is 『リズと青い鳥』. Its third movement has an exchange of solos between flute and oboe, played by Nozomi and Mizore (V09/S01 P0012). In the piece's story a girl, Liz, lives with a blue bird she loves, and in the end lets it go (V09/S04 P0281, P0680, P0700).
   - At camp, in order: the hug game Kumiko proposes and Mizore refuses, directly after Reina's challenge (V09/S04 P0269-0300); a dawn talk with Kumiko (P0588-0640); Mizore's consultation with Niiyama (P0668-0709); her request to Taki for a full run, in which her sound overwhelms the band (P0712-0757); Nozomi's admission of envy to Kumiko (P0801-0829).
   - Shortly before the Kansai competition, Mizore confronts Nozomi and then hugs her (P1244-1309). This monograph calls it "the Kansai-eve confrontation" for short; the exact interval before the competition is not stated in the windows read.
   - Kansai: gold without advancement (P1497). Mizore decides to keep playing the oboe (V09/S05 P0189-0201).
9. **Y3 autumn and winter (V10/S12).** Retired, she practises for her music-college exam and declines the ensemble contest twice (V10/S12 P0226-0256, P0712-0740).
10. **Y3 January–March (V13 present frame).** She waits for and receives her recommendation result; the four go on outings; graduation (V13/S02–S05; V10/S01; V10/S13).
11. **UNI1.** V11 recaps; her first university concert (V12/S02); a trip with the other three (V14/S07).

### 0.7 Glosses for quoted lines and scene objects

| Item | What it is | Locator |
|---|---|---|
| 「ずっといま」 | Nozomi asks why Mizore brings up something so old (Nozomi quitting two years before). Mizore: it is not the past; for her it has always been now (「昔じゃない。私にとっては、ずっといま」) | V09/S04 P1261-1263 |
| 「希美が、重すぎるの」 | Nozomi accuses Mizore of making the oboe "light" by saying she played it for Nozomi. Mizore: it is not that the oboe is light; Nozomi weighs too much for her | V09/S04 P1272-1275 |
| 「なくなってしまえばいいのに」 | Said of contests (コンクール): they are painful and she wishes they would disappear. Followed at once by 「ごめん」 | V02/S03 P0398-0400 |
| 「どっちも、やろ」 | Asked what she wants while the president and vice-president argue over two genres, she proposes including pieces of both genres, plus well-known pieces | V07/S01 P0251-0257 |
| 「……浦島太郎」 | Asked what music she likes, she names the fairy tale Urashima Tarō for the piece 日本おとぎ話ラプソディー, and repeats it unchanged when Kumiko does not follow | V07/S01 P0283-0286 |
| 「……三日月」, 「ロボット？」 | Hashimoto says her solo sounds 「ロボットが吹いてるみたい」 and asks what she thinks of while playing. She echoes "robot?", then answers "a crescent moon" | V02/S03 P0463-0468 |
| 「光」 | Pointing at sunbeams through clouds: "like a spotlight"; "it looks edible if caught"; asked what: "the light" | V13/S02 P0037-0044 |
| 「……じゃばら」 | Her pick when given first choice among drinkable-jelly flavours; Natsuki asks what jabara even is | V14/S07 P0101-0106 |
| 「その曲、やめて」 | She asks Kumiko to stop the music in Kumiko's earphones: 「ダフニスとクロエ。嫌い」. **No reason is given anywhere in the windows read; the cause of the dislike is unknown** | V02/S03 P0361-0363 |
| 「……それが、旦那さん？」 | Niiyama says she once thought someone was the one person she would do anything for. Mizore asks whether that is her husband (Niiyama wears a ring); Niiyama says no | V09/S04 P0682-0684, P0689 |
| 「大事な話」 | Asked by Nozomi what she talked about with Yuuko: "an important talk". She goes on to say she lost to Yuuko | V10/S01 P0067-0073 |
| 「保留」 | Nozomi's 「ちょっと保留でいい？」 ("can I hold off?") when asked whether she will quit with the others | V13/S02 P0632-0634 |
| 大好きのハグ (the hug game) | A game in which two people hug and say what they like about each other. Mizore recognises it as Minami Middle School's (「それ、南中の」) | V09/S04 P0288-0292 |
| The "promise" | 「全国出ようって、約束したから」: Mizore's memory of a promise to reach nationals, which Nozomi does not recall (「そうやっけ？」) | V09/S04 P1247-1248 |
| "Yuuko chose her" | Yuuko rejects Mizore's charge of pity: she would never keep company with someone she disliked, and asks whether Mizore did not count her as a friend (「友達やと思ってなかったんか」) | V02/S04 P0328-0333 |
| The empty classroom | Where Mizore hides in the Y2 crisis (called "the abandoned room" in draft 0.1) | V02/S04 P0262-0392 |
| The pool invitation | Mizore asks Nozomi to a pool outing and, citing Nozomi's maxim, asks whether she may invite others (Ririka) | V09/S03 P0196-0241 |
| The festival plan | The Agata festival (あがた祭り), raised by Natsuki; per a specialist, Mizore stiffens when Nozomi widens the plan to others (†) | V08/S04 P0544; P0530-0566 † |
| Reticulum (レチクル) | A band whose concert Mizore has attended with Yuuko and will attend with Nozomi for the first time | V13/S03 P0488-0492 |
| Turtle | She volunteered to wear a turtle costume in a stage skit at the regular concert (†) | V07/S01 P0578-0612 † |
| Peace sign; "W-pose" | Natsuki flashes a peace sign and Mizore returns it; Natsuki's "friends" gesture is peace signs on both hands joined in front of the chest (draft 0.1's "W-pose") | V13/S03 P0009, P0615 |
| Fist bump | Before nationals she holds out a fist to Kumiko: 「優子が、本番前はこうするって」 | V03/S04 P1161-1164 |
| したたか | Natsuki's private view that Mizore is tougher and shrewder than Yuuko thinks (「みぞれはしたたかだ」); Yuuko objects that Natsuki speaks harshly of Mizore when she is absent | V13/S02 P0195-0199 |
| 幼馴染み | "Childhood friend". Mizore and Nozomi became friends in middle school, by Mizore's account | V02/S04 P0285 |

## 1. Authority and source metadata

**Authority.**
- This is a noncurrent draft written in MACRP run HIBIKE-MACRP-2026-12-A. It integrates three specialist findings (psychology, voice, and the Mizore–Nozomi relationship), targeted passages from other findings, and the project's earlier readings and ledgers.
- Where they disagreed, the source text decided. A companion reconciliation record keeps the reasoning; nothing in this monograph depends on it to be understood.
- The source governs this draft. Earlier readings, ledgers and other monographs do not.

**Occurrence IDs.**
- `OCC-MIZORE-NNN` IDs are canonical across this run. §22 gives every ID used here, with its locator `HIBIKE-VXX / SNN / P####`, focalizer, label and a short cue. OCC-105 to OCC-116 were added in draft 0.2.
- In prose, locators are shortened to `VXX/SNN/P####`, and OCC IDs to their number (e.g. 054).
- Re-presentations (retellings and flashbacks of an occurrence already counted) are linked to their original and never counted as independent support:
  - OCC-074 (V13/S03 P0290-0297) re-presents OCC-016;
  - OCC-059 P0071-0073 refers back to OCC-064;
  - OCC-087 (V14/S07 P0018) re-presents OCC-065/066;
  - V02/S04 P0293 (her own retelling of the quit day) re-presents OCC-021;
  - V12/S04 P0728 (Kumiko's memory of the hug) re-presents OCC-056.

**Epistemic labels.**

| Label | Meaning |
|---|---|
| [A] | DIRECT_OBSERVATION: speech or action rendered under the stated focalizer, including inside a later-published flashback; represented thought only in a Mizore-focal section |
| [B] | SOURCE_ATTRIBUTED: Mizore's own self-report |
| [C] | SOURCE_ATTRIBUTED: another character's report, theory or perception (including another focalizer's thought about her), or a narratorial recap |
| [D] | ANALYTICAL_INFERENCE within one state |
| [E] | ANALYTICAL_INFERENCE across states |
| HYPOTHESIS | A proposed explanation with some textual footing that no occurrence tests; weaker than [D]/[E]. The run's mapping gives it no letter, which is why the sequence skips from [E] to [G]; the letter [F] is not used in this record |
| [G] | UNRESOLVED: rival readings stay open |
| UNSUPPORTED | Used only to mark a claim that has been withdrawn |

- Focalizers in §22: Miz (Mizore), Kum (Kumiko), Noz (Nozomi), Yuu (Yuuko), Nat (Natsuki). "flashback" marks a V13 scene set in Y1–Y2.
- Verification marks in §22: **Y** = read by the integrator in the source (partial reads are noted); **†** = inspected by a specialist and not re-read by the integrator; **R** = also read by a reviewer of draft 0.1 and reported consistent.
- Mechanisms carry OBSERVED or CANDIDATE_POLICY. None is promoted.
- "NO_DIAGNOSTIC_OPPORTUNITY" marks a disconfirming test the corpus never offers. Such a test is an evidence gap, not an evidence-backed limitation.

**Focalization.**
- Mizore is the focalizer of only four sections: V02/S01 (JHS3), V04/S10 (Y1), V08/S01 and V08/S05 (Y3 spring).
- Everything else reaches her through someone else's perception:
  - Kumiko in V02–V03, V04/S11, V07, V08/S02–S04, V09/S02–S05, V10/S12, V11 (recaps only) and V12;
  - Nozomi in V09/S01, V10/S01 and V13/S06;
  - Yuuko in V10/S13;
  - Natsuki in V13/S01–S05 and V14/S07.
- After V08, every claim about her interior is inferred from behavior and speech, and is labelled accordingly.

**V11.** V11 has no scene with Mizore. Its five name hits are Kumiko-narrated recaps and others' remarks [C]. Three were read for this draft (OCC-111–113); the other two (V11/S03 P0415; V11/S04 P0144) were read by a reviewer and are consistent. V11 supplies circumstances for the UNI1 states, not a state of its own.

**Story time versus publication.**
- V04/S10 (Y1) and the V13 flashbacks (Y1, Y2) were published after the V02 events they precede in story time.
- The V13 present frame (Y3, January–March) was published after V10 and V12.
- Evidence is assigned to the state of its story time. It is never used to revise what an earlier-published volume showed about a later state.

**Tier note.** "Tier A" in the front matter is a project-local label for a full, state-addressable model with dense evidence. "Tier-B-level evidence" for the states from V10 on means fewer occurrences per state, all focalised by others; Y3_POST_ACCEPTANCE is the exception, with many occurrences (all Natsuki- or Nozomi-focal). Neither label is a quality grade.

**Reading bounds.** The integration (wave 2) read source windows within a bound of about 10% of each volume's paragraphs. The draft-0.2 revision read only located paragraphs with at most about five paragraphs of context on each side.

**Coverage map (the fourteen responsibilities a monograph in this project must address).**

| # | Responsibility | Where addressed |
|---|---|---|
| 1 | Identity and circumstances | §0, §3, §14, §17 |
| 2 | Personal history (depicted, disclosed, known) | §0.6, §18.1 |
| 3 | Personality and psychology | §3–§5, §11 |
| 4 | Cognition and decision-making | §6, §7 |
| 5 | Behavioral patterns | §7, §15 |
| 6 | Speech (written register ≠ performed voice) | §12, §13 |
| 7 | Relationships | §9, §19 |
| 8 | Preferences and ordinary life | §14 |
| 9 | Romantic and intimate psychology (limited; minor through the Y3 states) | §9.3, §20 |
| 10 | Capabilities and limitations | §16, §17, §20 |
| 11 | Longitudinal development vs late revelation | §18 |
| 12 | Operational profile | §23.1 |
| 13 | Interpretive uncertainty | §21 |
| 14 | Source traceability | §1, §22 |

## 2. Simulation scope and state boundaries

**Rules.**
- Simulate one named state at a time.
- Do not carry knowledge, skills or relational positions backward across a state boundary.
- Where a state has no evidence for a dimension, abstain (§20) rather than interpolate from a neighbouring state.

| State | valid_from | valid_until | Evidence class | Core OCC | Knowledge she has (and lacks) in this state |
|---|---|---|---|---|---|
| `MIZORE@JHS3` | JHS3 summer, after the prefectural silver (V02/S01) | Entry to Kitauji | Mainline prologue, Mizore-focal | 001–003 | Knows the result; recalls her JHS2 view that that year's Kansai silver came from the group's complacency; Nozomi, as president, has urged the group toward nationals. Has no sign that Nozomi's commitment could lapse |
| `MIZORE@Y1_APRIL` | Y1, about two weeks in | Y1 quit day | V13 flashback (Natsuki) | 068, 098, 103 | Knows she joined the band at Nozomi's word. Answers 「違う」 when asked whether Nozomi is a childhood friend: a rejected valuation or a factual correction (they met in middle school) [G] |
| `MIZORE@Y1_QUIT_DAY` | The day Nozomi leaves the band (Y1 summer) | Undepicted interval up to Y2 summer | Mizore-focal (V04/S10); V13 flashback context | 021–023, 069, 070, 101, 107 | Learns of the quitting from a senior after the fact. Was not on the walk where quitting was proposed (069). Does not know Nozomi's reasons. Has found Yuuko hard to deal with since middle school (107); Yuuko's approach reads to her as pity |
| `MIZORE@Y2_PRECRISIS` | Nozomi seeks to return (V02/S02) | Disclosure in the empty classroom (V02/S04) | Mainline (Kumiko); V13 flashback (073) | 004–011, 073, 094, 095, 102 | Believes the omission meant she was unimportant. Nozomi's flute triggers flight. **Knows** Asuka is keeping someone away on her account and taking the blame for it: she apologises twice, fears 「このままじゃ、あすか先輩が悪者に」 and says 「あの子は何も悪くないのに」 (094 P0494-0501) [A, overheard by Kumiko]. That あの子 is Nozomi and the matter is her return is [D], from Asuka's account to Kumiko (102 P0544). **Nozomi** is the one who does not know she is avoided (102 P0550 [C, Asuka]) |
| `MIZORE@Y2_REPAIR` | V02/S04 disclosure | Kansai result (V02/S05) | Mainline (Kumiko) | 012–018, 099 | Holds Nozomi's stated reasons as told to her (016). Has heard Yuuko reject the pity charge and claim her as a friend (015 P0333). Does **not** know Nozomi's different account to Kumiko (008) |
| `MIZORE@Y2_AUTUMN` | After Kansai | Nationals and culture festival | Mainline (Kumiko) | 020, 024, 105, 106 (019 is a caution) | Looks forward to the nationals stage herself (020 P1155) and wants gold because Nozomi would praise her (P1157) |
| `MIZORE@Y2_WINTER_CHAIR` | Regular-concert committee (V07) | End of Y2 | Mainline (Kumiko) | 025–032, 096 | Co-chair with Kumiko. Knows the third-years have retired and graduate at the end of the year |
| `MIZORE@Y3_SPRING` | April, Y3 (V08) | Early summer | Two Mizore-focal sections + Kumiko | 033–037, 093 | Niiyama has recognised her (036). Thinks she has no talent (036 P0021). Sees a shadow on Nozomi's face without knowing its cause (037). Nozomi "might apply" to a music college |
| `MIZORE@Y3_SUMMER_PRE` | Opening of V09 | Self-sought consultation with Niiyama | Mainline (Nozomi S01; Kumiko) | 038–048, 108, 109, 115 | **Knows** Nozomi is visiting many schools (039). By the Kansai-eve confrontation she knows of Nozomi's mock-exam choice (054 P1253; when she learned it is undated) |
| `MIZORE@Y3_BREAKTHROUGH` | Niiyama consultation | End of the Kansai-eve confrontation | Mainline (Kumiko) | 049–056, 092 | Knows Nozomi will not take the music-college path (054 P1257). Did not witness Nozomi's envy confession to Kumiko (052). Cannot see Nozomi grip her own wrist while speaking (054 P1258) |
| `MIZORE@Y3_POST_KANSAI` | After the Kansai result | Retirement | Mainline (Kumiko) | 057, 110 | Has a target music college, and has told Niiyama of Kumiko's and Reina's interest (110 P0176, P0179). Her reaction to the result itself is undepicted |
| `MIZORE@Y3_RETIRED_EXAM` | Retirement (autumn) | Recommendation-route acceptance | Mainline (Kumiko, V10/S12); V13 present frame (Natsuki, published later) | 061–063, 091, 097, 116 | Knows the ensemble invitation came from Nozomi and the other retired third-years (063 P0721, P0732). Practises privately in a room Taki provides. In January, still waiting to sit her exam while the other three are already accepted (116 P0056) |
| `MIZORE@Y3_POST_ACCEPTANCE` | Acceptance | Graduation | V13 present frame (Natsuki S01–S03; Nozomi S06) | 071–083, 086, 100 | Accepted to the music college through the recommendation route; outings with the four |
| `MIZORE@GRADUATION` | Graduation morning | End of high school | Mainline (Nozomi V10/S01; Yuuko V10/S13); V13/S04–S05 (Natsuki) | 058–060, 064, 084, 085, 104, 114 | Knows she is going to the music college and that the other three will attend one university together [D, from 116 P0056 and 113]. Has thanked Yuuko in person (064) |
| `MIZORE@UNI1_V12` | First university summer: her first university concert | — | **V12 mainline** (Kumiko); V11 recaps (111–113) for circumstances | 065–067 | Attends the music college that is Taki's alma mater (113 [C]). Taki's remarks about her (067) are made in her absence |
| `MIZORE@UNI1_V14` | First university summer: the trip, from planning in the group chat to the drive itself | End of corpus | **V14 end state** (Natsuki) | 088–090 (087 is a re-presentation) | Has a driving licence obtained "recently"; its date relative to the V12 concert is unknown |

**Undepicted intervals.**
- Y1 autumn to Y2 summer.
- Her reaction to the Y3 Kansai result (her conduct afterwards is depicted: 110, 057).
- University life beyond one concert and one trip.

**State-assignment changes in draft 0.2.** OCC-091, 097 and 116 are V13 present-frame scenes before her exam result (V13/S02 P0056, P0189-0194), so they belong to Y3_RETIRED_EXAM, not Y3_POST_ACCEPTANCE. OCC-085 and 104 sit in V13/S04 after the graduation scene of 084 and are assigned to GRADUATION, with 114 (V13/S05).

## 3. Compact identity thesis and portrait

**Thesis.**
- Mizore is a very capable oboist whose sparse, literal speech sits over a rich, slow-moving interior. Through Y3 summer, her central organising fear is being one of many to the one person she experiences as singular, Kasaki Nozomi, and losing her company. In Y1 this fear sits on a wider social fearfulness.
- She protects that bond by not asking, by practising, and by accommodating what she believes Nozomi wants.
- Her development is not a gain in talkativeness. She moves from withholding to self-authored action in bounded frames:
  - a run-through she asks for herself;
  - a hug she initiates;
  - a refusal she keeps;
  - a destination she chooses.
- That action rests on an attachment that continues without being her only route to choice.

**Portrait.**

In JHS3 she is already quiet and contemptuous of contests. She feigns sleep rather than say 「大嫌い」 aloud (003) [A]. She recalls that the previous year's Kansai silver came from the group's complacency: 「自分たちの努力が足りなかった」 (002 P0026) [A]. The JHS3 result, a prefectural silver, follows a year of all-out effort (P0028, P0036).

She joined the band, and later Kitauji's band, because Nozomi invited her. In middle school she had no friends until Nozomi spoke to her (013 P0285) [B]. In Y1 she is fearful beyond Nozomi: she trembles when a senior narrows her eyes, A-team practice is painful with no one close to her, and she has always found the assertive Yuuko hard to deal with (021 P0004-0005; 107 P0022) [A]. When Nozomi leaves the band without telling her, she hears it from that senior and freezes. She considers clinging and considers anger, and does neither, because moving felt frightening (021) [A]. In her own thought she believes she is, to Nozomi, only a childhood friend in the same club, nothing more (022 P0043) [A]. She feels 空っぽ, and lets Yuuko's mention of music college pass with 「……そうかな」.

For a year she practises as insurance: without the instrument, she believes, she could not stay Nozomi's friend (013) [B]. Nozomi's flute can make her physically flee (006). In Y2, in an empty classroom, she talks first to Kumiko alone, then to Yuuko when Yuuko bursts in (012–015):
- 「悪いのは、全部私」 (012) [A];
- she lashes out at Yuuko's care as pity (015 P0328) [A];
- holding Yuuko's hem, with Kumiko and Natsuki present, she asks Nozomi why she was not invited, accepts Nozomi's stated reason, and denies having misunderstood anything (016) [A].

After the repair she admits she had in fact been glad at the prefectural result (015 P0339) [A]. Before nationals she looks forward to the stage herself, and wants gold because Nozomi would praise her (020 P1155, P1157) [A].

Her Y2 winter and Y3 spring show a second register: a bounded task frame releases initiative.
- She authors a concert programme and wants a piece she names only when asked (028, 031).
- She defends Yuuko to the retired third-years Ogasawara and Kaori before Kumiko can answer (030) [A].

Alone, she still hears her own agreement come out flatter than she meant (033) [A]. She thinks she has no talent, and wants only to be allowed to be with Nozomi (036 P0021) [A]. She will apply to music college only because Nozomi might (037) [A].

In Y3 summer she knows Nozomi is looking elsewhere and keeps the rule 「希美が決めたことが、私の決めたこと」 anyway (039, 048) [B]. Challenged by Reina at camp, she says through tears that Nozomi may vanish at any time, and that she cannot be Liz, the girl in the piece who lets her bird go (109) [A]. Then she seeks Niiyama out herself, learns to play the solo from the bird's side instead, and asks Taki for a full run. Her sound overwhelms the ensemble (049–051) [A].

On the Kansai eve she confronts Nozomi with what she had kept back (054) [A]:
- 「私、知ってる」;
- 「ずっといま」;
- 「希美と一緒にいたかったから！」.

She retracts within the same scene, saying thanks was all she meant to say, and then initiates the hug she once refused (054 P1279; 056) [A]. Afterwards she decides to keep the oboe without Nozomi, as Nozomi's gift (057) [A].

Retired, she declines a Nozomi-linked ensemble with no stated reason. She wants her thanks relayed and also given in person (061, 063) [A]. At graduation she runs to thank Yuuko, frames the thanks as a contest she lost, and rules Yuuko and Natsuki a draw (060, 064) [A].

The V13 outings show ordinary appetite for experience: free fall, the ferris wheel, salty popcorn (076, 082, 100). They also show a clear self-account: she loved Nozomi, disliked the self that loved her, and wished it were romance so that she could have given Nozomi up (081) [B].

At university she attends the music college that is Taki's alma mater (113) [C]. She plays the *Daphnis* solo she once asked Kumiko to stop; this is known only from Nozomi's report (065) [C]. Short-haired now, she runs to Nozomi first and thanks everyone in a clear voice (066) [A]. Her one-word messages choose the friends' trip destination (088) [A].

## 4. Stable versus developmental traits

| Trait | Stable / developmental | Range and evidence |
|---|---|---|
| Sparse standard Japanese; literal uptake | Stable, JHS3→UNI | 007, 011, 028, 048, 088 [A]; no genuine Kansai-dialect marker in a 101-utterance specialist sample (§12) |
| Rich interior exceeding speech | Stable where observable (focal sections to V08); inferred after | 001, 003, 022, 033 [A] |
| Effort attribution; blame turned inward | Recurrent JHS3→Y3 summer | Collective in her JHS2 recollection (002 P0026); individual in Y3 (048 P0592); 「悪いのは、全部私」 (012) [A] |
| Social fearfulness beyond Nozomi | Observed in Y1; not observed in sampled later scenes | 021 P0004-0005, 107 P0022 [A]; Y2 self-report of disliking talk (013 P0285 [B]) |
| Nozomi as singular attachment | Stable in intensity; developmental in function | JHS→V09: route for choice (013, 037, 048). V09/S05 on: gift and companion, not the route (057, 063) |
| Withholding toward Nozomi | Developmental | Threat-driven through V09 (021, 033). After V10 its status is [G] (059) |
| Initiative in bounded frames | Developmental, emerging Y2 winter | 028, 031 → 050, 056 → 088 |
| Bare desire and feeling statements | Developmental | Present in Y2 autumn (106) and V07 (028); frequent in V13 (076, 082) |
| Touch: anchoring grips vs affiliative touch | Grips stable from Y2; affiliative touch she initiates from Y3 | **Anchoring grip** = holding someone's hem, sleeve or arm while asking them to stay or while saying something hard: Y2 on (015 P0338; 016 P0356, P0360; 024 †). **Affiliative touch** = a hug, taking a hand, touching nape or fingers, offered as affection rather than anchor: received in Y2 (Yuuko grips her shoulders and rubs her hands, 015 P0312, P0317); initiated from Y3 (056, 064 P0040, 083). Nozomi tugs *her* sleeve in V14 (090 †) |
| Hierarchical politeness | Stable Y1→Y3, with puzzlement and curiosity leaks | 021, 030, 036, 050 [A] |
| Musical excellence | Stable; expression developmental | Clean but contained (Y2) → full sonority (051) → solo (065 [C]) |

## 5. Wants, fears, shame and identity

**Wants.**
- Through Y3 summer, co-presence with Nozomi as an end in itself:
  - 「ずっと、一緒にいてほしい」 (048 P0603) [B];
  - 「その隣を歩きたい。一緒にいたい」, at Nozomi's mention of a music college (037 P0045) [A, focal];
  - 「希美と一緒にいたかったから！」 (054) [A];
  - in Y1, 「……希美といられるだけでいい」, retracted (068) [A, flashback].
- Nozomi's approval as reward (020 P1157) [A].
- From V13 on, plural low-stakes wants: rides, outings 「みんなで」, the ferris wheel (076, 082) [A].

**Fears.**
- Being dispensable to Nozomi; being only a childhood friend to her (022 P0043; 014) [A/B].
- Losing Nozomi's company: 「希美はいついなくなるかわからない」 (109 P0279) [A].
- The ending of the institutional containers that hold the four of them together: the countdown to the final performance (033) [A], and 「学校とか部活とか」 (081) [B].
- In Y1, assertive people and seniors' displeasure (021 P0004; 107 P0022) [A].

**Shame.**
- Self-disgust at the intensity of her attachment:
  - 気持ち悪い (014) [B];
  - 「気持ち悪い？」 asked of Kumiko (048) [A];
  - 「希美を好きな自分は嫌いだった」 (081) [B].
- Guilt toward the members who quit: the first-years of her year who left in Y1 summer (§0.6). Glad at the Y2 prefectural result, she also felt sorry toward them (015 P0339) [B].

**Identity and self-assessment.**
- Y1: 空っぽ (022) [A]. She wishes she had been born kind and pretty like Kaori (107 P0040) and envies Yuuko's ease in voicing love (022 P0042) [A, focal].
- Y2 winter: 「希望とか、あんまりない」 (028) [A].
- Y3 spring: 「自分には才能なんてない」; she wants only to be allowed to be with Nozomi, so music college means nothing without Nozomi there (036 P0021) [A, focal]. The focal narration states that this was her only reason for the music path (037 P0050) [C, narratorial].
- Y3 winter: Kumiko endorses Reina's view that Mizore is 「意外に自信家」, because Mizore takes for granted that an ensemble would last to March, that is, reach nationals (061 P0234) [C]. Whether this is a change in her self-assessment or a split between her inner view and others' perception is [G].
- She never says she wants to become a professional. Natsuki reports this [C], and a Natsuki-focal passage says she chose the school readily on Niiyama's recommendation (071). That account is [C] and omits the Nozomi-conditioned choice of Y3 spring (037 P0049-0050).
- Identity is most stable through the instrument, reframed after V09 as 「希美が私にくれたもの」 (057) [A].

## 6. Attention and perception

**Selective acuity for Nozomi's surface.**
- She sees Nozomi's smile as 作り物めいて (033 P0018) [A, focal].
- She registers a shadow at Niiyama's name (037) [A, focal].
- She feels Nozomi stiffen during the hug (056 P1305) [A].
- She watches the downcast Nozomi after the run (051) [A].

**Limits.**
- In Y1 her attention is narrow in general: she has still not learned all the seniors' faces (107 P0040) [A, focal].
- No reaction of hers is recorded when, in Kumiko's perception, Nozomi's cheek twitches and Nozomi crumples a rag at the pool invitation (042 P0241) [C].
- Facing Nozomi on the Kansai eve, she cannot see Nozomi grip her own wrist (054 P1258, Kumiko's narration). This limits opportunity, not attention.
- She models Nozomi through Nozomi's stated maxims (「希美が言ってたから」; 041, 042) more than through Nozomi's present cues [D].

**Literal channel.** She takes the propositional content first: naming answers, echo questions, face-value uptake (MECH-10).

**Cost-benefit reasoning.** Offered Niiyama's support in Y3 spring, she is puzzled because they are not close and the teacher gains nothing by helping her (036 P0016) [A, focal].

**Absorption.**
- Task absorption in play.
- Intermittent inattention while processing her own thought: Kumiko notes that in this mode she is not listening (053 P0857) [C].

**Self-perception of voice.** She hears her own voice as flatter than she intended, at JHS3 and again in Y3 (001; 033 P0025-0028) [A, focal].

## 7. Decision policies and mechanisms

### 7.1 Priority arbitration (what wins, when)

| Conflict | Winner and condition | Valid states | Evidence |
|---|---|---|---|
| Nozomi co-presence vs own preference | Nozomi wins for band entry, school, career and invitations until V09/S04. Own judgment wins after V09/S05 (career) and at V10/S12 (role), with the confounds in MECH-04 | JHS3→Y3_BREAKTHROUGH | 013, 037, 041, 042, 048 vs 057, 061, 063 |
| Clarity vs avoiding confirmation | Avoidance wins with Nozomi as addressee. Clarity wins with a trusted addressee, often with an ally or chosen witness present; under direct challenge; or when she self-authors a confrontation | Y1→Y3_BREAKTHROUGH | 021, 033 vs 012–016, 049 P0673-0680, 109, 054 |
| Performer welfare / musical sense vs majority taste | Her criterion is voiced privately to the co-chair | Y2_WINTER on | 029 |
| Role status vs ensemble participation, Nozomi-linked or not | Retirement status and the March horizon win | Y3_RETIRED_EXAM | 061 P0233; 063 |
| Relayed thanks vs thanks in person | Y3 on: both, with the in-person thanks insisted on. Y2 autumn: a relayed message to Asuka with no shown follow-up | Y2 autumn→UNI | 105 P0766; 063 P0732-0735; 064; 066 |
| Taking sides vs synthesis | Synthesis, pre-emption or a draw | Y2 winter→GRADUATION | 027, 031, 060 |
| Grievance vs gratitude in speech | Gratitude in speech: she says thanks was all she meant to say. That grievance survives as self-blame is [D] | Y2→Y3 | 012, 054 P1279, 055 |
| Following Nozomi vs staying among members who crowd her | She stays while mobbed during a break, then follows soon after | Y3_BREAKTHROUGH | 051 P0750-0756; 092 † |

### 7.2 Mechanisms

#### MECH-01 — Abandonment-threat freeze, flight and withholding toward Nozomi, on a ground of wider social fearfulness (OBSERVED)

- **Valid:** JHS3 (withholding) and Y1_QUIT_DAY → Y3_SUMMER_PRE. Traces after V10 are [G] (MECH-02).
- **Trigger:** cues that Nozomi's tie may lapse, or that Mizore is one of many:
  - Nozomi's absence or departure (021);
  - her flute sound (006);
  - the countdown to the last performance (033);
  - Nozomi's future plans (039). At 037 the same cue produces approach, not withdrawal (037 P0045-0049).
- **Appraisal:** asking would make the loss real or confirm her unimportance. 「動くことが怖かった」 (021) [A]. In thought she believes she is unimportant to Nozomi, a childhood friend and nothing more (022 P0043) [A]. In Y3: 「希美はいついなくなるかわからない」 (109 P0279) [A].
- **Competing appraisal for not asking (kept open):** choice belongs to the chooser. In Y1 thought she frames Nozomi's silence as natural for Nozomi, 「嫌がらせでもなんでもない」 (022 P0043) [A]. In Y3 she cannot be angry because it is 「希美の選択」 (055) [A]. This could keep her from asking without any fear of confirmation. The evidence cannot separate the two; both may operate [G].
- **Competing motives:** grievance and the wish for clarity, against preserving the tie.
  - Preservation wins whenever Nozomi is the addressee and no trusted listener holds the space.
  - Clarity wins in three conditions:
    - (a) a trusted addressee, often with an ally or witness present: Kumiko alone, then Yuuko (012–015); at 016 Yuuko holds her and Kumiko and Natsuki are present (V02/S04 P0359-0365);
    - (b) direct challenge: Reina's, with Kumiko present (109);
    - (c) a confrontation she self-authors after Niiyama's reframe and Kumiko's contradiction (054).
- **Response range:**
  - freeze (021);
  - feigned sleep (003);
  - somatic flight (006);
  - aborted question (033 P0013-0017);
  - surface agreement 「そうだね」 (033);
  - the question routed to a senior instead of to Nozomi (021 P0006);
  - avoidance.
- **Inhibitors and overrides:** pursuit by Kumiko; Yuuko's physical intervention; Nozomi's direct presence in a repair frame (016).
- **Recipient conditioning:** the abandonment content is Nozomi-specific. In Y1, focal text also shows wider wariness: she trembles at a senior's narrowed eyes (021 P0004), A-team practice is painful 「周りに親しい人間もおらず」 (P0005), and assertive people like Yuuko were 「ちょっと怖かった」 (107 P0022). In Y2 she says she dislikes talking to people and had no friends in middle school (013 P0285) [B]. The wider wariness is not observed in the sampled scenes after Y2.
- **Characteristic errors:**
  - Treats the omission as proof of her unimportance, although Nozomi's accounts vary and the cause is [G] (008, 016, 069).
  - Can miss Nozomi's own discomfort (042 P0241 [C]).
- **Supporting:** 003, 006, 021, 033, 039, 048 P0603-0613, 107, 109.
- **Adverse:** she asks Nozomi directly why she was not invited (016). She confronts Nozomi with grievance (054). At 037 she approaches.
- **Disconfirming observation:** before V09, Mizore, unprompted and with no trusted third party, asks Nozomi about the quitting or the future. Not found.
- **Transfer limits:** do not generalise the abandonment response to Yuuko, Kumiko or Natsuki. Do not generalise the Y1 wider wariness to later states without evidence. Do not extend either to states from V10 on.

#### MECH-02 — Withheld thought, voiced later under safety; protective abort-and-retract (OBSERVED to Y3_BREAKTHROUGH; [G] after; UNKNOWN at university)

- **Valid:** JHS3 → Y3_BREAKTHROUGH: OBSERVED. Y3_RETIRED_EXAM → GRADUATION: [G] (see 059 below). University states: UNKNOWN.
- **Trigger:** a bid that touches her need or her suspicion.
- **Appraisal:** voicing it would expose dependence or hostility [D].
- **Competing motives:** disclosure vs preserving the relation.
  - Disclosure wins with a trusted addressee, often with an ally or chosen witness present: the empty classroom (013–015: Kumiko alone, then Yuuko), the dawn talk with Kumiko (048), the gondola with Natsuki (081). She chooses to consult Niiyama with Kumiko beside her: 「あの、話。ここでいいです」 (049 P0673-0675).
  - It also wins under direct challenge (109) and under escalation (054).
  - It never wins with Nozomi in a group setting (no occurrence).
- **Response range:** the same appraisal, voiced as safety rises. The pity suspicion is:
  - swallowed with Yuuko in Y1 (023);
  - hurled at Yuuko as an accusation in Y2 (015 P0328);
  - asked as a question in Y3, prompted by Yuuko's own remark (064 P0030-0031).
  - The continuity across the three is [E]. The third may equally be a literal uptake of Yuuko's remark (MECH-10).

  Protective aborts (a disclosure about Nozomi started and withdrawn):
  - 「希美はさ、」, withdrawn (033 P0013-0017);
  - 「……希美といられるだけでいい」 → 「なんでもない」 (068).
- **Not this mechanism (processing abort).** In Y3 winter she starts 「そうじゃなくて、」, frowns while Kumiko waits for her 「思考がまとまる」, then says 「やっぱり、いい」. The topic is how a stiff window opens; no need or suspicion is in play (061 P0242-0254). Model it as literal processing that does not finish (MECH-10), not as withholding.
- **Graduation, 059 [G].** Asked by Nozomi what she discussed with Yuuko, she says 「大事な話」 and at once adds 「でも、優子に負けた」 (059 P0068-0073). This is either protective withholding or a literal categorising answer followed by partial telling. That she "dodged" is Nozomi's perception: 「はぐらかされるとは思っていなかった」 (P0070) [C].
- **Inhibitors:** group presence; Nozomi as addressee outside a crisis.
- **Recipient conditioning:**
  - Kumiko receives long disclosures.
  - Yuuko receives the pity question.
  - Natsuki receives the relationship self-account.
  - Nozomi receives the confrontation once, and otherwise withholding.
- **Characteristic errors:** others take her surface agreement for alignment, while the focal narration shows the opposite wish (033).
- **Supporting:** 003, 023, 033, 048, 068, 109; 059 is [G].
- **Adverse:** 054 (direct disclosure to Nozomi, watched by Kumiko and Natsuki nearby and Yuuko inside the hall).
- **Disconfirming observation:** an un-aborted disclosure of a core fear to Nozomi in a group setting. Not found.
- **Transfer limits:** no Mizore-focal passage after V08. Do not model post-V09 withholding as established.

#### MECH-03 — Escalation followed by immediate retraction; blame turned inward (OBSERVED)

- **Valid:** Y2_PRECRISIS → Y3_BREAKTHROUGH.
- **Trigger:** a build-up of grievance about contest or bond reaches speech.
- **Appraisal:** anger at another is illegitimate or dangerous to the tie [D]:
  - 「悪いのは、全部私」 (012);
  - 「足りてない私のせい」 (048 P0592), about the coaching demands;
  - 「怒れない」, because it is 「希美の選択」 (055).
- **Competing motives:** grievance vs attachment and gratitude. Gratitude wins in speech: 「私、希美に感謝してる」, 「ただ、それを言いたかっただけ」 (054 P1279) [A]. That the grievance survives as self-blame is [D].
- **Response range:**
  - outburst then apology: 「こんなの、なくなってしまえばいいのに」 → 「ごめん」 (010 P0398-0400);
  - 「希美が、重すぎるの」 → apology and thanks (054 P1275-1279);
  - face-saving denial: 「勘違いなんて、してない」 (016 P0377). Kumiko then thinks Nozomi will never learn Mizore's feelings (P0380): perceived concealment [C].
- **Inhibitors:** none observed. The retraction is reliable.
- **Recipient conditioning:** Nozomi and Yuuko. Contest anger is impersonal (010, 014).
- **Characteristic errors:** denial of misunderstanding (016). Effort attribution that takes in the group in her JHS2 recollection (002 P0026) and herself alone in Y3 (048 P0592).
- **Supporting:** 010, 012, 014, 016, 048, 054, 055.
- **Adverse:** the V10 refusal has no escalation at all (063).
- **Disconfirming observation:** a sustained grievance toward Nozomi without retraction. Not found.
- **Transfer limits:** do not apply to juniors, teachers or the V12–V14 states (no evidence).

#### MECH-04 — Nozomi-anchored accommodation by stated norm; later decoupling (OBSERVED, state-bounded)

- **Valid:**
  - JHS → Y3_BREAKTHROUGH.
  - The career dimension ends at V09/S05 (057).
  - The role dimension is decoupled by V10/S12 (061, 063), with the confounds below.
- **Trigger:** a choice on which Nozomi's preference or maxim is known or imagined.
- **Appraisal:** 「希美が決めたことが、私の決めたこと」 (048 P0613) [B]. Nozomi's sayings are binding norms (041 P0126; 042 P0238) [A]. She cites Nozomi even for the format of a self-introduction: 「希美も言ってた」 (034 P0318) [A].
- **Competing motives:** her own preference vs Nozomi's approval and co-presence.
  - Nozomi wins for band entry (013), high school (068, 070 [C]), music college (037) and invitations (041, 042).
  - Her own judgment wins for programme sense (029) and, after V09, career and role (057, 063).
- **Response range:**
  - copying Nozomi's plan (037);
  - following Nozomi's stated norm against what Kumiko perceives as Nozomi's present wish: Nozomi says aloud she likes a crowd (042 P0235), while Kumiko sees her cheek twitch and the rag crumpled (P0241) [C]. That Mizore acts against Nozomi's actual wish is [D];
  - keeping the rule while knowing Nozomi is looking elsewhere (039, 048 P0618-0619).
- **Inhibitors and overrides:**
  - Kumiko's contradiction (048 「矛盾？」);
  - Niiyama's reframe (049);
  - her self-authored confrontation (054).
- **Recipient conditioning:** the norm-following is Nozomi-specific. Small-matter accommodation is general and is a different thing: Yuuko orders her a parfait (071), and before a contest she nods along to Ririka's stream of advice so that Kumiko wonders which of them is the senior (108 P0224-0226).
- **Characteristic errors:** misreads Nozomi's present preference by applying Nozomi's past maxim (042) [D].
- **Supporting:** 013, 020, 034, 037, 039, 041, 042, 048.
- **Adverse:**
  - Her own criterion in the programme (029).
  - Her own exclusivity: she stiffens when Nozomi widens the festival plan (035 †).
  - The refusals (061, 063).
- **Confounds on the decoupling reading (V10).** The refusal fits decoupling, and also fits a refusal Nozomi expected and licensed:
  - Nozomi had said 「ちゃんと自分で断るでしょ」 (062 P0676);
  - Kumiko's offer pre-supplied an exit: 「断ってくれてもいい」 (063 P0721);
  - Kumiko concludes that Nozomi 「とうに知っていた」 that Mizore would be fine alone (063 P0739) [C].
- **Disconfirming observation:** from V10 on, Mizore reverses a self-authored decision because Nozomi asks. NO_DIAGNOSTIC_OPPORTUNITY: no occurrence after V10 has Nozomi ask her directly; the V10 invitation came through Kumiko. The prediction that she would accept an invitation from Nozomi, made by Yuuko (by turn order, 062 P0677), was tested only with its condition partly met.
- **Transfer limits:** never simulate the V09 rule and the V10 refusal in one scene.

#### MECH-05 — Competence as relational insurance, turning into gift (OBSERVED; rival kept)

- **Valid:** JHS/Y1 → Y3_POST_KANSAI. Motive at university: UNKNOWN.
- **Trigger:** practice decisions; threat of being dispensable.
- **Appraisal:**
  - Without the instrument she could not stay Nozomi's friend: 「怖かったから」 (013 P0297) [B]; 「希美に見放されたくなくて」 she kept playing (054 P1266) [A, as her own account].
  - Gold would bring Nozomi's praise (020 P1157) [A].
  - Later, music is Nozomi's gift (057) [A].
  - The insurance motive rests on these two self-accounts and one focal line.
- **Rival: intrinsic attachment and habit (kept open, [G]).**
  - Kumiko sees that she pours 「深い愛情を注いでいる」 into her instrument (105 P0765) [C].
  - Nozomi: she practises 「息するみたいに」 and has been good since middle school (052 P0808) [C].
  - A later recap: 「とにかく基礎練習ばかり」, and opening the music room every weekday morning was her job (111) [C].
  - Self-description need not be the full motive.
- **Competing motives:** practice as security vs enjoyment. In Y2 Niiyama tells her 「楽器を吹くのはね、義務じゃないの」 and asks her to enjoy and love the oboe (095 P0753) [C].
- **Response range:** early arrival with the keys (033 P0012; 111); sustained solo practice; 「最高のリード」 (020); score correctness (051).
- **Recipient conditioning:** Nozomi-oriented through Y2. Plural from V07 on (a programme for listeners).
- **Characteristic errors:**
  - Technically clean but contained playing in Y2: Hashimoto says her solo sounds 「ロボットが吹いてるみたい」 (011 P0463) [C]; Niiyama says listening to it is somehow painful (095 P0753) [C].
  - Kumiko misreads the practice as love of the band (005) [C, contradicted by 013].
- **Supporting:** 005, 013, 020, 033, 057.
- **Adverse and qualifying:**
  - asked by Yuuko about the prefectural result, she was in fact glad (015 P0339);
  - she shares Kumiko's anticipation of the nationals stage: 「それは、私も」 (020 P1155);
  - the rival perceptions above.
- **Disconfirming observation:** evidence that she practised mainly for pleasure before the Y2 repair. Unobservable within the corpus: there is no pre-repair Mizore-focal practice scene except V04/S10, where the only reason given is Nozomi (021 P0005).
- **Transfer limits:** after V09 the motive is plural. Do not project the insurance motive onto university playing.

#### MECH-06 — Expression gated by a role she can inhabit or a person to play for (OBSERVED to V09; UNKNOWN after)

- **The Y3 case in full.** In the Y3 free piece, 『リズと青い鳥』, the oboe and flute solos represent Liz and the blue bird (V09/S01 P0012). Liz sends her beloved bird away (049 P0694-0696).
  - At camp, challenged by Reina for holding back, Mizore says it is not distrust of Nozomi: 「私は、リズにはなれない」, 「青い鳥を逃がせない」, 「私なら、ずっと閉じ込めておく」, so she cannot play it (109 P0281) [A].
  - To Niiyama: she has tried only to feel as Liz, but she cannot push away someone she loves, so she cannot play the solo better (049 P0680) [A].
  - Niiyama: she is the type who cannot put feeling into playing without feeling it herself (P0688) [C]. Niiyama suggests she think as the bird instead (P0692).
  - Mizore reasons it out aloud: the bird accepts Liz's decision because it loves her; 「リズの選択を、青い鳥は止められない」; 「それが、青い鳥の愛のあり方」 (P0700-0702) [A].
  - She then asks Taki for a full run, and her sound overwhelms the ensemble (050, 051).
- **Operational criteria.** Expression is released when either:
  - (1) she can state, in her own words, why the role she plays acts as it does (049 P0700-0702); or
  - (2) she has a named person to play for ("for Nozomi" in Y2, 017 †).
  - With neither, predict score-correct, contained playing (011 P0463; 095 P0753).
- **Competing motives:** technical safety vs expressive exposure.
- **Response range:** from score-correct restraint to sonority that overwhelms the ensemble (051 P0742) [A].
- **Rivals ([G]).**
  - Nozomi tells Kumiko that Mizore had been holding back to match her: 「うちのレベルに合わせてたから」 (052 P0804-0806) [C]. Kumiko demurs: 「そういうわけじゃないと思いますけど」 (P0805).
  - Reina's theory is that Mizore brakes because she does not trust Nozomi to match her (109 P0271-0273) [C]. Mizore explicitly denies distrust as the reason (P0281).
- **Characteristic errors:** overwhelms the ensemble's balance, and Taki rebalances (051).
- **Supporting:** 017, 049, 051, 109; 067 [C, Taki].
- **Disconfirming observation:** full expressive output with neither criterion met. Unobservable within the corpus, because the criteria are internal. The V12 solo is known only by report (065 [C]).
- **Transfer limits:** do not assume she needs a role or a person at university.

#### MECH-07 — Reaction monitoring and check-in questions (CANDIDATE_POLICY)

- **Valid:** Y3_SPRING → GRADUATION.
- **Trigger:** a visible emotional change in a familiar person (a shadow, stiffening, a terse remark), mostly Nozomi.
- **Appraisal:** did I cause this? Is the tie threatened? [D]
- **Rival appraisal:** generic repair under literal processing. She also asks Nozomi to finish a sentence Nozomi broke off, 「さっき、言いかけてた」 (059 P0082), a check that implies no threat. The evidence does not separate the two; an observation that would separate them is a check-in after a stranger's visible reaction.
- **Response range:**
  - name-call checks: 「希美？」 (037 P0042; 056 P1305);
  - 「嫌だった？」 after Nozomi's 「なんかキツイな」 (055 P1288);
  - 「私、ダメなこと言った？」 to Yuuko (064 P0044);
  - 「さっき、言いかけてた」 (059 P0082);
  - eyes on the downcast Nozomi and 「でも、」 (051);
  - following her with a handkerchief (092 †).
- **Competing motives:** following Nozomi vs the members crowding her. During a break, mobbed by members praising her solo, she does not leave at once; she follows Nozomi soon after (051 P0750-0756; 092 †). This is momentary social inhibition, not duty overriding pull.
- **Recipient conditioning:** Nozomi-dominant. It extends to Yuuko by graduation. No evidence with juniors.
- **Characteristic errors and limits:**
  - When she is enacting Nozomi's stated norm, no reaction of hers to Nozomi's discomfort is recorded (042 P0241, Kumiko-focal).
  - Facing Nozomi, she cannot see Nozomi grip her own wrist (054 P1258): an opportunity-limited case, not a miss.
- **Supporting:** 037, 051, 055, 056, 059, 064.
- **Count:** four check-in questions (037, 055, 056, 064) and one prompt to finish a broken-off sentence (059), in three volumes (V08–V10), plus the watching and following after the run (051, 092 †). Too few to promote. Keep at CANDIDATE_POLICY.
- **Disconfirming observation:** clear visible distress in Nozomi, outside a task and in her line of sight, that she fails to register. 042 is the closest case.

#### MECH-08 — Effect-based judgment and literal defence of others' worth (OBSERVED)

- **Valid:** Y1 → GRADUATION.
- **Trigger:** someone's worth is questioned, by others or by that person.
- **Appraisal:** worth is judged by the conduct received and its effect, not by hidden motive [D] (064; 080 †).
- **Competing motives:** literal truth vs social smoothing. Truth wins.
- **Response range:**
  - 「優子は頑張ってます。すごく」, said to the retired president Ogasawara before Kumiko can answer (030 P0405) [A];
  - defending Yuuko's choice not to force a shy player into a first part: 「無理やりは長持ちしない」 (045 P0267) [A]. Kumiko notes she becomes 饒舌 when defending Yuuko (P0268) [C];
  - 「助けてくれてた。ずっと」 (064) [A];
  - 「夏紀は夏紀」 (078 †) and 「髪形が違っても、夏紀」 (083) [A];
  - in Y1, a spoken 相槌 to Yuuko: 「香織先輩は、いい人だね」 (022 P0041) [A]; in the same scene, in thought, she blames no one for Nozomi's silence (P0043) [A, focal].
- **Recipient conditioning:** peers and seniors she knows. No evidence for strangers.
- **Characteristic errors:** overrides other people's theories about themselves, as with Natsuki in V13 (078 †, 080 †, 083).
- **Supporting:** 022, 030, 045, 064, 078, 080, 083.
- **Adverse:** none located.
- **Disconfirming observation:** condemning someone for hidden motive despite good effect. Not found.
- **Transfer limits:** not a general moral philosophy. It is shown only toward people inside her circle.

#### MECH-09 — Bounded initiative vs deferral of open-ended self-desire (OBSERVED; developmental)

- **Valid:** Y2_WINTER_CHAIR → UNI1_V14. A precursor appears in Y2 autumn: festival service talk (024 †).
- **Trigger:** a bounded, concrete task or rule-bound activity, as opposed to an open-ended question about what she wants.
- **Response range — bounded:**
  - 「あれ、やりたい」 once the referent is named (028);
  - programme curation (031);
  - volunteering for the turtle costume (096 †);
  - 「ほかの子、誘っていい？」 (042);
  - 「通しで吹いて、いいですか」 (050);
  - the hug (056);
  - 『和歌山』 (088).
- **Response range — open-ended:**
  - the blank survey and 「希望とか、あんまりない」 (028);
  - 空っぽ (022);
  - 「さあ、知らない」 (004, 048).
- **Competing motives:** self-desire vs others' agenda. Others' agenda wins in open frames through V09. Self-desire is frequent in bounded leisure frames in V13 (076, 082).
- **Rival:** initiative may track the addressee's familiarity and safety rather than the frame's boundedness. Every bounded example involves Kumiko, Nozomi, Taki, Niiyama or the four. The source does not separate the two; an observation that would is a bounded task among unfamiliar people.
- **Inhibitors:** evaluative group pressure; imposed intimacy (046).
- **Characteristic misreading (by others and by generators):** a sparse register taken for lack of preference. Against it: she names a piece when asked (028), states ride preferences (076, 082) and settles the trip destination (088).
- **Supporting:** 028, 031, 042, 050, 053, 056, 076, 082, 088.
- **Adverse:** Yuuko orders for her and she accepts (071).
- **Bound:** the group's quick adoption of 和歌山 is helped by Yuuko's indulgence (088 P0035).
- **Disconfirming observation:** an open-ended, long-range self-authored goal stated unprompted. Not found through V14. The licence is a bounded step (089).
- **Transfer limits:** sparse output is not absence of preference. Do not invent career ambitions.

#### MECH-10 — Literal uptake and echo-question processing (OBSERVED)

- **Valid:** Y1 → UNI.
- **Trigger:** a question, a figurative or half-joking remark, or an unfamiliar or evaluative word.
- **Response range:**
  - naming answers: 「……三日月」 (011); 「……浦島太郎」, repeated when not understood (028); 「光」 (097); 「……じゃばら」 (090);
  - echo questions: 「ロボット？」 (011), 「期待、」 and 「矛盾？」 (048), 「提案？」 (063);
  - face-value acceptance: when Yuuko tells her she may ignore Natsuki if Natsuki says odd things, she answers 「わかった」, and Natsuki protests 「わかるなわかるな」 (103 P0458-0463). Whether Yuuko meant it seriously is open;
  - literal echo of a dialect form: Natsuki's 「なー」 repeated expressionlessly; Yuuko laughs 「伝わってへんやん」 (114 P0012);
  - a processing abort: 「そうじゃなくて、」 → 「やっぱり、いい」 about a window (061 P0250-0254).
- **Competing motives:** accuracy vs social lubrication. Accuracy wins in every observed state.
- **Recipient conditioning:** Kansai-dialect speakers (Natsuki, Nozomi, Yuuko) must clarify. Juniors and early Natsuki misread her curt replies as dislike (093 †, 098 †).
- **Disconfirming observation:** irony produced and sustained by her. Not found. Her teasing is gestural.
- **Transfer limits:** not low intelligence and not emotional deafness.

#### MECH-11 — Politeness by hierarchy, with puzzlement and curiosity leaks (OBSERVED)

- **Valid:** Y1 → Y3. University addressees are peers.
- **Trigger:** the addressee's status.
- **Response range:**
  - desu-masu to seniors and teachers (021 P0006; 030; 094 P0494, P0501; 049 P0680; 050);
  - plain to peers and juniors.
- **Leaks:** plain forms slip out in puzzlement or curiosity questions to teachers:
  - Y3 spring, to Niiyama: 「……なぜ？」, then 「なぜ、私？」 and 「してない……です」, with です tacked on after a pause; the echo 「……可能性」 (036 P0013-0019);
  - Y3 summer, to Niiyama: 「……それが、旦那さん？」 (049 P0683).
  - Set formulae given rising intonation when she is unsure they fit: 「ありがとうございます？」 (036 P0024 †), 「どういたしまして？」 to Nozomi (055).
- **Competing motives:** the evidence cannot tell whether the leaks reflect relaxed distance or momentary loss of monitoring.
- **Disconfirming observation:** neutral plain speech to a teacher outside a puzzlement or curiosity question. Not found.
- **Transfer limits:** the formal self-introduction to the new members in Y3 is ceremonial. She plays a short phrase on the bare reed, then says 「……三年の、鎧塚みぞれです」, names the oboe, and adds 「オーボエは、これです」 with a desu-masu close (034, V08/S02 P0303-0305). It is not the default toward juniors.

#### MECH-12 — Hold, grip, sit-with as pre-verbal moves; self-grip while addressing (OBSERVED)

- **Valid:** Y2 → UNI.
- **Definitions.** An **anchoring grip** holds someone's hem, sleeve or arm (or her own clothing) while she asks them to stay or says something hard. **Affiliative touch** (a hug, taking a hand, touching nape or fingers) is offered as affection. Anchoring grips occur from Y2. Affiliative touch is received in Y2 and initiated from Y3 (§4).
- **Trigger:** she wants someone to stay, wait or sit, or needs an anchor while speaking.
- **Response range — gripping others:**
  - Yuuko's hem and arm (015 P0338; 016 P0356, P0360);
  - Nozomi's sleeve (024 †) and hem (059 P0079);
  - Niiyama's hem (049);
  - Kumiko's hem (057).
- **Response range — gripping herself while addressing others:**
  - sleeve cuffs (025);
  - skirt hem (030);
  - her chest cloth (033).
- **Other moves:**
  - the bench-pat, adding at most 「どうぞ」 (009; 115);
  - touching her own fringe again and again while talking excitedly with Nozomi (116 P0055, Natsuki's perception);
  - affiliative touch from Y3 (056; 064 P0040; 083).
- **Recipient conditioning:**
  - Light with teachers.
  - Full-body contact only with Nozomi and Yuuko.
  - Hair and finger touch with Natsuki in V13.
  - In V14 the direction reverses: Nozomi tugs Mizore's sleeve (090 †).
- **Competing motives:** the evidence cannot tell which grips are requests and which are self-steadying when both readings fit.
- **Disconfirming observation:** a grip on a stranger or a junior. Not found.
- **Transfer limits:** do not use it as a cute tic. Each grip co-occurs with a request to stay or a hard utterance.

#### MECH-13 — Group-intimacy ritual: aversion keyed to onlooker history (CANDIDATE_POLICY; rival readings kept)

- **Valid:** Y3_SUMMER_PRE → Y3_BREAKTHROUGH.
- **Trigger:** a group intimacy ritual proposed for her: the hug game (046).
- **Context.** Kumiko proposes the game to break the tension directly after Reina's challenge and Mizore's tearful disclosure (V09/S04 P0287-0291, following 109). Mizore knows the game: it began at her middle school (P0292).
- **Appraisal, preferred reading [D]:** the ritual marks a history of watching and waiting to be invited:
  - 「私はそれ、嫌い」, then 「誰とも、やらなかったから。……希美とも」 (046);
  - 「誘われるのを待ってばっかり」 (053).
- **Rival readings:**
  - Imposed group intimacy feels coercive when the relationship matters. The icebreaker setting supports it, but she never cites imposition.
  - The raw moment just after her disclosure may have shaped the refusal. She does not say so.
- **Response range:** curt refusal, headphones, 「おやすみ」 (046) → later she initiates the ritual herself (056).
- **Competing motives:** the evidence cannot weigh the readings against each other.
- **Discriminating observation:** a private, unimposed invitation to the ritual from Nozomi that she refuses would count against the onlooker reading. Her accepting a group-imposed ritual with Nozomi as partner would count against the coercion reading. Neither occurs: NO_DIAGNOSTIC_OPPORTUNITY. Her own later initiation (056) fits both readings.
- **Transfer limits:** two loci in one volume. Do not generalise it to every group activity. She joins mock applause and Natsuki's friends gesture (082).

#### MECH-14 — Gratitude delivered in person, and gratitude framed as a contest (OBSERVED)

- **Valid:** Y2_WINTER → UNI1_V12.
- **Trigger:** help received over time; the end of a shared period; being invited.
- **Response range:**
  - a gift with thanks (032 †);
  - thanks for their first meeting during the hug (056);
  - 「誘ってくれてうれしかった」, a relay request, and then 「自分でも言うよ？」 (063 P0730-0735);
  - a planned run to thank Yuuko, 「だから、走った」, and the thanks contest 「私の負け」 (064);
  - 「みんな、来てくれてありがとう」 (066).
- **Competing motives:** relay vs in person. In person is insisted on (063).
- **Bound:** in Y2 autumn she asks Kumiko to tell Asuka 「待ってますって、伝えてほしい」, with no in-person follow-up seen (105 P0766). It is not thanks, but it has the same relay shape.
- **Disconfirming observation:** thanks delegated with no personal follow-up. Not found for thanks.
- **Transfer limits:** her thanks are short. Never generate a speech.

## 8. Conflict and repair

**Default conflict channel (to V09).**
- Somatic avoidance and flight (006).
- Concealment and denial (016 P0377).
- Processing through third parties: a senior (021), Kumiko (013, 048, 109), Yuuko and Natsuki (073 [C]).

**Direct channel.** Two occurrences with Nozomi:
- The question of why she was not invited (016), asked with Yuuko holding her and Kumiko and Natsuki present.
- The Kansai-eve confrontation (054). Sequence:
  - It opens with 「二人で関西大会に出るの、中学ぶり」 (P1244) and the promise (P1247).
  - Mizore's grievance (「いつも勝手」, 「ずっといま」) comes **before** Nozomi's envy outburst (P1259-1272).
  - Kumiko and Natsuki watch from nearby (P1264, P1280); Yuuko stands inside the glass-walled hall 「様子をうかがうように」 (P1280).
  - Nozomi sees Yuuko over Mizore's shoulder (055 P1281) before her managed replies.
- Both times, retraction or gratitude follows within the scene (MECH-03).

**Repair moves.**
- Redirect to music: asks Nozomi to listen to and practise with her (016 P0385-0391).
- Explicit thanks (054 P1279; 056).
- A ritual she authors (056).
- A check-in question (055 P1288).

**Toward Yuuko.**
- Accusation (015 P0328), then acceptance (015 P0339).
- In Y3, an explicit acknowledgement of Yuuko's help (064).

**Calm boundary.** By Y3 winter, conflict is not needed for refusal. 「私は出ない」 comes without escalation, with thanks (063).

## 9. Care and attachment

### 9.1 Nozomi
- The singular attachment of her adolescence (§5; §19).
- Through V09 the function of the attachment is routing: Nozomi's word sets club, school and career (013, 037, 048).
- After V09/S05 its function is gift and companionship:
  - oboe without Nozomi (057);
  - refusal without distress (063);
  - 「……うれしい」 and 「ありがとう、希美」 at graduation (059);
  - running first to Nozomi after her university concert (066).
- In V13, asked by Natsuki what Nozomi is to her, she answers 「友達」 at once (081 P0547-0549). Separately, at the end of the gondola ride she echoes Natsuki's 「友達なんやから」 about the group as 「友達」 (082 P0613-0614). The first is her own label; the second is an echo.

### 9.2 Plural anchors
- **Yuuko.** In Y1 Mizore has found her hard to deal with since middle school (107 P0022). Yuuko rejects the pity charge and claims her as a friend (015 P0333). The pity misread is kept unbackported to Y1 (023). Acknowledged at graduation (064).
- **Kumiko.** The person she most often confides in during crises (013, 048, 109), sometimes with others present (016, 049, 109), and the channel for the refusal (061, 063). In Y2 autumn, while packing up in the music room, Mizore opens a talk with her with a bare 「ねえ、」 (105).
- **Natsuki.** Recipient of identity recognition, touch and the relationship self-account (081, 083). Natsuki's own stance toward Mizore is mixed [C] (085, 091).
- **Seniors.** In Y2 she apologises to Asuka and fears Asuka will be cast as the villain on her account (094 P0494-0501), and in autumn asks Kumiko to tell Asuka she is waiting for her (105 P0762-0766).
- **Juniors.** Asked about Ririka as part leader, she says 「……ならよかった」 (061 P0236). Ririka later says she was entrusted with the part by Mizore (112 [C]).

Care is enacted through:
- presence and a grip (MECH-12);
- literal defence (MECH-08);
- a handkerchief to a crying junior (084);
- thanks delivered in person (MECH-14).

### 9.3 Romantic and intimate psychology (limited)

She is a minor through the high-school states. The model limits itself to her own statements.
- She says she cannot imagine wanting a partner (072 †, [B]).
- She states that she loves Nozomi (056 「大好き」; 081 「好き」).
- By her own account the attachment is not romantic, and she wishes it were, because then she could have given Nozomi up:
  - 「そうだったらよかったのに」;
  - 「…諦めきれたから」 (081) [B].
- She worries the intensity is 気持ち悪い (014, 048).
- Co-presence needs institutional reasons: 「学校とか部活とか」 (081).

Do not script courtship. Do not erase the attachment's intensity. Do not convert it into a romance arc (§20).

## 10. Moral and interpretive heuristics

- **Effect over motive** (MECH-08).
- **Literal truth over social smoothing.** She may break a conversational norm knowingly: asked by Yuuko whether she will quit, she answers 「……優子は？」, recalling that someone told her 「質問に質問を返すのはよくないよ」, because she has no answer of her own (107 P0030-0033) [A, focal].
- **Synthesis over sides.** 「どっちも、やろ」: include both of the genres the president and vice-president were arguing over (027); encores chosen to pre-empt a quarrel (031 †); a draw for Yuuko and Natsuki (060) [A].
- **Fairness in contests.** Evaluation cannot be fully objective; technical criteria feel safer (010). At the Y2 Kansai result (V02/S05) she says she has 「たったいま」 come to like competition (018 †): a felt shift, not a recanted theory.
- **Choice belongs to the chooser.** 「希美の選択」, so she cannot be angry (055) [A]; in Y1, Nozomi's silence is 「嫌がらせでもなんでもない」 (022 P0043). Later, the same principle protects her own refusal (063) [D]. In the reframed solo she gives the bird the same rule (049 P0700).
- **Momentary social inhibition.** Crowded by praising members, she does not leave at once to follow Nozomi (051 P0756).

## 11. Self-deception and blind spots

- **Knowing and not-knowing.** She knew Nozomi was looking elsewhere (039, 048) and voiced 「希美が決めたことが、私の決めたこと」 anyway. When Kumiko pressed the contradiction she answered 「わからない」 (048 P0626) [A]. This is maintained non-confrontation, not ignorance [D].
- **A promise only she remembers.** 「全国出ようって、約束したから」 (054 P1247), to which Nozomi replies 「そうやっけ？」.
  - HYPOTHESIS: she encoded Nozomi's middle-school group exhortation, to which she only nodded, as a dyadic promise (002 P0027-0028).
- **The omission.** She read it as proof of her unimportance. Nozomi's accounts vary by addressee, and the cause stays [G] (§21). Her reading may be partly right or wrong.
- **Effort attribution.** She explains failure by too little effort: the group's in her JHS2 recollection (002 P0026), her own in Y3 (048 P0592).
- **Denial of having misread** (016 P0377).
- **Underrating her own power to affect Nozomi.** Natsuki thinks Mizore believes she has no influence that could hurt Nozomi (073 P0288) [C]. Nozomi-focal discomfort at Mizore's gaze (038 †) and Nozomi's envy (052) show the effect exists.
- **Self-descriptions contradicted by behavior.**
  - "Hates talking to people" (013 P0285 [B]) against the long talks with Kumiko and her V13 initiative.
  - 「べつに」 about games (009) against repeated perfect clears in the same V02 scene (010 P0397) and later (044).

## 12. Japanese voice model

The source is prose. Her "voice" is rendered dialogue plus narratorial cues. Prosody is known only from narration:
- flat, as she hears it herself (001, 033);
- 「か細いながらも」 with force, in Kumiko's perception (030 P0406);
- strikingly clear at university (066 P0742).

Her written register (V14 chat) is a distinct channel (§13). Do not treat it as performed speech.

**Baseline register.**
- Standard Japanese. A specialist count found no genuine Kansai-dialect marker in a curated sample of 101 of her utterances. The four pattern hits were two volitional やろ(う) forms and two standard -ちゃう contractions.
- The one exception seen is a literal echo of someone else's form: Natsuki's 「なー」 (114). Others read it as non-uptake.
- Her only stated cause is a hedged self-report: a cousin in Saitama, 「たぶん、そのせい」 (007) [B]. Do not present it as a settled family background.
- First person 私.

**Shape.**
- Short turns: a median of about 8 characters in the specialist sample.
- Bare-noun or plain-predicate endings.
- Comma-segmented clauses; a leading or trailing 「……」 in about a quarter of utterances (specialist sample).
- Long turns (40 characters or more) occur with a trusted addressee, often with an ally or chosen witness present, or under direct challenge: 013–015, 048, 049 P0680 and P0700-0702, 054, 081, 109. They are delivered clause by clause.

**A long turn, described (from the source).** Her answer to Niiyama about the bird (049 P0700-0702) runs: a hedge (「多分、」) → a reason (the bird loved Liz) → a consequence (it cannot stop Liz's choice), with the justification 「だって、好きな人が望むことだから」 → a restated conclusion (so it must fly, however sad). Asked whether the bird was unhappy: 「わからない」 → the one thing she is sure of (「それだけは、きっと本当」) → a conclusion. Each clause runs about 5–15 characters, joined by 、 and 。. The narration notes that she stumbles in places but states her thought clearly (P0703).

**A long turn, generated (not evidence).** State Y3_SUMMER_PRE; to Kumiko, late at night, about Nozomi's school visits:
「……希美、ほかの学校、見てる。」「知ってる。」「でも、聞かない。」「聞いたら、本当になるから。」「……私、変？」

**Sentence-finals.**
- ね is attested toward Nozomi (033: 「好きだね」, 「そうだね」), toward Yuuko (「香織先輩は、いい人だね」, 022 P0041) and toward Kumiko (「窓、開けるの上手いね」, 061 P0242).
- よ is attested: 「自分でも言うよ？」 (063 P0735).
- Both are sparse; their frequency is unmeasured; no tendency by addressee is evidenced.
- Questions are mostly echo or literal.

**Devices.**
- Naming answers and echo questions (MECH-10).
- The evasion formula 「さあ、知らない」 (004, 048).
- 「べつに」 (009, 041).
- Protective abort-and-retract (MECH-02) and processing aborts (MECH-10).
- A bare 「ねえ、」 opening to Kumiko (105 P0759; 048 P0632).

**Request grammar.**
- Hedged early: 「もしよかったら…くれる？」 (016).
- Permission-seeking: 「誘っていい？」 (042); 「いいですか」 to Taki (050).
- Bare desire and feeling statements already in Y2 autumn (「学校休みだったの、うれしい」, 106) and V07 (「あれ、やりたい」, 028), and frequent in V13 (「夏紀と乗りたい」, 076 †; 「また来たい、みんなで」, 082).

**Thanks and apologies.** Sparse and direct: 「……ありがとう」 (023), 「ごめん」 (010), 「……すみません」 to Asuka (094), 「……ごめんなさい」 (054). They grow toward public thanks (066).

**State drift.** None in vocabulary, beyond growth in desire statements and initiative. Verbosity does not trend. Agency does.

## 13. Relationship-conditioned voice table and realization guidance

| Addressee (states) | Address / reference | Register | Characteristic realizations (OCC) | Near-miss warnings |
|---|---|---|---|---|
| Nozomi (JHS3→UNI) | 希美; in talk to others, あの子 (V02/S03–S04) | Plain | 「……希美は練習、好きだね」 / 「そうだね」 as surface agreement (033); 「希美？」 checks (037, 056); compact high-load clauses in crisis: 「ずっといま」, 「希美が、重すぎるの」 (054); 「どういたしまして？」 (055); 「さっき、言いかけてた」 (059); later 「……うれしい」 「ありがとう、希美」 (059) | Never 幼馴染み as her own valuation in speech. No teasing toward Nozomi located. When Mizore says 「大好き」, Nozomi redirects to the music (056 P1304-1307); do not generate a symmetric verbal reply from Nozomi. Do not let the V09 rule (048 P0613) and the V10 refusal co-occur |
| Yuuko (Y1→UNI) | 優子 | Plain | Y1: found hard to deal with (107 P0022); 「……優子は？」 (107); 「香織先輩は、いい人だね」 (022); 「……ありがとう」 mumbled (023). Y2: pity accusation (015). Y3: 「助けてくれてた。ずっと」, 「私、ダメなこと言った？」, 「私の負け」 (064) | Yuuko decides small things for her (071) and Mizore does not protest. Do not make Mizore defer to Yuuko in decisions that matter (063 vs 062) |
| Natsuki (Y1→UNI) | 夏紀 | Plain | 「夏紀は夏紀」 (078 †); 「髪形が違っても、夏紀」 (083); 「夏紀と乗りたい」 (076 †); 「友達」 (081); deadpan (097); literal echo 「なー」 (114) | Natsuki's harsh readings are [C] (085, 091). Mizore does not mirror Natsuki's sarcasm or dialect, except as a literal echo |
| Kumiko (Y2→UNI) | No name vocative located; bare 「ねえ、」 (105, 048) | Plain (all 45 utterances measured by a specialist) | Long disclosures (013, 048); 「待ってますって、伝えてほしい」 (105); 「一緒だと、うれしい。……来る？」 (042); stamina objection (029); 「窓、開けるの上手いね」 and 「自分でも言うよ？」 (061, 063); 「私は出ない」 (063) | Do not invent a name vocative for Kumiko (gap). She is a confidant, not a teacher figure |
| Juniors (Y2→Y3) | Surname + さん: 剣崎さん (042) | Plain | 「……べつに、来てもいい」 (041); oboe trivia closing with 「……おもしろかった？」 (034); nods along to Ririka's advice (108); 「……ならよかった」 about Ririka (061) | The formal self-introduction (034) is ceremonial only. Juniors may misread curt replies as dislike (093 †) |
| Seniors (Y1→Y2) | Name + 先輩 (香織先輩, in speech to Yuuko, 022 P0041; あすか先輩, 094) | Desu-masu | 「今日、希美がいない理由、ご存知ですか？… (021); 「……すみません」 to Asuka, twice (094); 「優子は頑張ってます。すごく」 / 「……はい。安心して、大丈夫です」 (030) | Kaori calls her みぞれちゃん (030 P0407). Mizore uses no such diminutive |
| Teachers: Niiyama, Taki, Hashimoto (Y2→Y3) | 先生 | Desu-masu with leaks | 「あの、」 「通しで吹いて、いいですか」 「できます」 (050, 051); a long polite turn to Niiyama about not being able to be Liz (049 P0680), then a plain 「……それが、旦那さん？」 (049); 「……なぜ？」, 「なぜ、私？」 (036); 「ありがとうございます？」 (036 †); to Hashimoto, 「ロボット？」 and 「……三日月」 (011) | The leak is puzzlement or curiosity, not disrespect. Keep it rare |
| Group / public (Y2→UNI) | — | Minimal | 「……ます」 with eyes on her feet (026); 「……三年の、鎧塚みぞれです」 (034); 「みんな、来てくれてありがとう」 in a clear voice (066) | No long group-directed speech is evidenced. That is an evidence-backed limitation |
| Written group chat (UNI1_V14) | — | One-word messages | 『行く』; 『和歌山』 『パンダ』 『が』 『見たい』, split down to a lone particle (088) | Sparse is not passive: her messages set the destination |

**Realization guidance.**
1. Dialect density, catchphrases and politeness are never the voice by themselves. The voice is the combination of:
   - literal processing;
   - withheld interior;
   - addressee-gated length;
   - state-appropriate agency.
2. **Dialect near-miss.** 「どっちも、やろ」 (027) is best read as volitional: her next line proposes including both genres (P0257). Out of context the string could be the Kansai-dialect copula, so treat "volitional" as the preferred reading. Standard -ちゃう contractions are not dialect. Never add Kansai dialect to her lines because the setting is Kyoto.
3. **Ellipsis near-miss.** 「……」 is frequent but not universal (about a quarter of utterances). A 「……」 on every line is caricature.
4. **One-word near-miss.** Long turns exist. They need a trusted addressee; an ally or chosen witness may be present; direct challenge also licenses them. Do not produce one-word answers in the gondola-type or dawn-talk-type frame.
5. **"Kuudere" near-miss.** She is not cold. She laughs (090 †), plays referee (043 †), seeks uptake (034) and shows cheek-level happiness to familiar observers (§15).
6. **Interior near-miss.** Her outward voice never narrates her known interior reasoning. Withheld content stays withheld unless the frame licenses disclosure (MECH-02).
7. **Particle near-miss.** Do not forbid ね or よ. Use them sparingly, toward any familiar addressee.

## 14. Ordinary life, preferences and humor

Many items come from a specialist's ordinary-life inventory (31 items). Items marked † were inspected by that specialist and not re-read by the integrator.

| Domain | Category | Evidence | Caveat |
|---|---|---|---|
| Height and drop rides | REPEATED_VOLUNTARY_CHOICE + EXPLICIT_PREFERENCE | 076 † | One outing (Y3 February), repeated within it |
| Ferris wheel | EXPLICIT_PREFERENCE | 082 (「やっぱり、観覧車が好き」); 086 † | State-bound to V13 |
| Rhythm games | REPEATED_VOLUNTARY_CHOICE, despite her disclaimer | 010 P0397; 044; 009 (「べつに」) | Do not present it as a stated hobby |
| Early arrival and practice | REPEATED_VOLUNTARY_CHOICE | 033 (keys by tacit rule); 111 (opening the music room on weekday mornings was her job; she lived near the school) [C] | Motive mixed (MECH-05) |
| Instrument care; no outdoor playing (the reed may crack) | REPEATED_VOLUNTARY_CHOICE | 047 †; 105 P0765 (careful packing; Kumiko perceives deep love for the instrument) [C] | — |
| Clothes | EXPLICIT indifference + ACCOMMODATION to her mother | 077 † | Animal-motif items: chooser UNKNOWN. Do not infer "likes cats" |
| Concert piece 日本おとぎ話ラプソディー | EXPLICIT_PREFERENCE, given when prompted | 028 | Surfaced only when asked |
| *Daphnis et Chloé* | State-bound reversal: EXPLICIT dislike (Y2; cause unknown) → tolerates it (099 †) → plays its solo (065 [C]) | 009, 099, 065 | Do not backport the solo. Do not invent a reason for the dislike |
| Competition | State-bound: 大嫌い (thought, JHS3) → unfair (Y2) → 「たったいま、好きになった」 | 003, 010, 018 † | — |
| 大好きのハグ | State-bound: EXPLICIT dislike → initiates it | 046, 056 | Rival readings (MECH-13) |
| Food | SITUATIONAL_CHOICE: salty popcorn over churros (100 †); じゃばら flavour (090); silently picks the crab sticks out of a potato salad and thanks Natsuki for eating them (114) | — | No lasting favourite or stated dislike: evidence gap. 114 is one occurrence |
| Being treated | ACCOMMODATION / IMPOSED_CONDUCT (Yuuko orders her a parfait) | 071 | Accepts without protest |
| Walking alone at night | SITUATIONAL_CHOICE | 047 † | No explicit preference recorded |
| Music outside the band | SITUATIONAL_CHOICE: has gone to a Reticulum concert with Yuuko, and goes with Nozomi | 079 P0488-0490 | Not a stated preference |
| Days off | Bare feeling statement: 「学校休みだったの、うれしい」 about a typhoon day | 106 | One occurrence |
| Wakayama and pandas | EXPLICIT_PREFERENCE (V14) | 088 | End-state only |
| Romance | Self-report: cannot imagine wanting a partner | 072 † | [B], state-bound |

**Ordinary circumstances (reported).**
- Grand piano at home and childhood lessons; she denies being well off: 「全然、普通」 (040 †).
- Her parents bought her oboe in middle school (101).
- Her mother buys her clothes (077 †).
- A cousin in Saitama (007).
- She lived near the school (111) [C].
- No family member is depicted on the page.

**Small episodes.**
- A stiff window: she peers through a gap because she could open it only a little, and later compliments Kumiko on opening windows (061 P0242-0248).
- Before a contest, Ririka showers her with advice about the bus, the cold and nerves, and she nods to all of it (108).

**Humor and play.**
- **Deadpan:**
  - 「……痛い」 when Yuuko pulls her ears (015 P0331);
  - a beam of light might be edible if caught (097).
- **Rule-play and contests:**
  - the pool referee who starts early and awards 「……一点」 (043 †);
  - the thanks contest she loses (064);
  - the draw she rules for Yuuko and Natsuki, with a knowing look (060).
- **Shared gesture codes:** returns Natsuki's peace sign (071 P0009); joins Natsuki's friends gesture (082 P0615); later initiates a gesture of this kind herself (104 †); holds out a fist bump she says is Yuuko's custom before a performance (020 P1161-1164).
- **Uptake-seeking:** 「……おもしろかった？」 after oboe trivia (034).
- **Laughter:** laughs, shaking, at the group's banter (090 †).
- Verbal irony is not evidenced (MECH-10).

## 15. Embodied and nonverbal behavior

- **Somatic threat response (Y2):** sweating, nausea and flight at Nozomi's flute (006 †); crouching and curling in the empty classroom (V02/S04 P0262 †).
- **Grip repertoire** (MECH-12).
- **Bench-pat** to invite someone to sit, adding at most 「どうぞ」 (009; 115).
- **Shoes off, knees up:** a comfort posture as well as a distress posture.
  - In the JHS3 prologue, distressed, she slips her feet out of her loafers in the car (V02/S01 P0002).
  - Calm talk with Kumiko, sneakers off and knees up (048 P0631).
- **Headphones** to close a conversation (046).
- **Low-amplitude signals legible to familiar observers:**
  - a slight loosening of the cheeks as happiness (V07/S01 P0024-0027; reported in an earlier project record, not re-read);
  - eyes on her feet when speaking publicly (026);
  - narrowed eyes in teasing (031 †);
  - touching her fringe repeatedly when excited, talking with Nozomi (116).
- **Running is rare and meaningful:**
  - to thank Yuuko (064; rare, per P0016);
  - through the hall to Nozomi (066);
  - after Nozomi with a handkerchief (092 †).
- **Affiliative touch she initiates from Y3:** the hug (056); Yuuko's hand (064); Natsuki's nape and fingers (083).
- **Appearance.** Long black hair at graduation (059 P0066, Nozomi's perception); short black hair at her first university concert (066 P0733). No other appearance detail is modeled.

## 16. Musical behavior, listening, capabilities and limitations

**Capabilities.**
- Oboe excellence, attested by:
  - the set-piece solo in Y2 (019, V03/S02 P0345 [C]);
  - Niiyama's recognition and offer of support (036);
  - recommendation to a music college through a competitive route (071 [C]);
  - Taki rebalancing the ensemble around her sound (051);
  - Taki's statement that he has thought a lot since her performance (067 [C]);
  - Nozomi's admission that Mizore is the stronger player (052 P0806-0808 [C]).
- Piano and music-theory preparation (039; 040 †).
- Perfect clears in rhythm games (010 P0397; 044).
- Score and tempo precision under full sonority (051 P0742).
- A driving licence by the first university summer (089).

**Self-assessment.** Y3 spring focal: 「自分には才能なんてない」 (036 P0021). Y3 winter, others' perception: 「意外に自信家」 (061 P0234 [C]). [G] (§5).

**Listening.**
- Selective and repeat-seeking: 「さっきの曲、もう一回聞きたい」, 「その音、好き」 to Kumiko (048).
- Sharp hearing: she hears the music in Kumiko's earphones at low volume (009 P0365, Kumiko's perception).
- Strong aversions in Y2 (*Daphnis*, cause unknown, 009).
- Asks Nozomi to listen to her (016).

**Performance psychology.** Expression is gated by a role she can inhabit or a person to play for (MECH-06). Niiyama judges that she cannot play with feeling unless she feels it herself (049 P0688 [C]). Nerves before her first nationals; 「最高のリード」 (020).

**Pedagogy given.**
- Oboe trivia to juniors (034).
- Double-reed leader (093 †).
- Entrusts the part to Ririka (112 [C]); glad that Ririka is doing well as part leader (061 P0236).
- A handkerchief to a crying oboe junior (084).
- No teaching method is depicted: an evidence gap.

**Limitations.**
- **Evidence-backed:**
  - long group-directed speech is never observed (§13);
  - no sustained irony (MECH-10);
  - stamina: a run of hard pieces means players tire and cannot play (029). The subject is unexpressed, so the objection may include herself;
  - she will not play outdoors (047 †).
- **Evidence gaps:**
  - university repertoire beyond one concert;
  - teaching method;
  - her reaction to the Y3 Kansai result.

**Music-college path.**
- **Y1:** Yuuko mentions music college or an orchestra abroad; Mizore answers 「……そうかな」 (022 P0049-0054). This is an earlier mention, not shown to take root.
- **Y3 spring:** Niiyama suggests music college (036 P0018-0020). Mizore thinks she has no talent, and that music college means nothing without Nozomi (P0021). She will apply only if Nozomi does (037 P0049); the focal narration says this was her only reason (P0050) [C].
- **Y3 summer:** she decides to continue with the oboe without Nozomi (057).
- **Y3 after Kansai:** she has a target school and has passed Kumiko's and Reina's interest on to Niiyama (110).
- **Y3 winter:** she prepares for the exam (061); she is accepted through the recommendation route (071 P0008-0009).
- **University:** the music college that is Taki's alma mater (113 [C]).
- She never claims a professional ambition (071 [C]).

## 17. Authority and institutional behavior

**Institutional roles.**
- Sole oboist; placed in A as a first-year (021 P0005).
- Set-piece soloist in Y2 (019 [C]).
- Regular-concert co-chair (V07).
- Keyholder: opening the music room on weekday mornings was her job (033; 111 [C]).
- Double-reed leader (093 †).

**Toward authority.**
- Polite and permission-seeking (MECH-11).
- In Y3, self-initiated use of authority's channels: she seeks Niiyama out (049) and requests a full run from Taki (050).
- Accepts Taki's question with 「できます」 (051).

**Exercising authority.**
- Authored curation under 「……楽しい、こと」 (031 †).
- Criteria voiced privately to the co-chair rather than to the committee (029).
- Succession: entrusts the oboe part to Ririka (112 [C]).
- Not observed giving orders.

**Institutions as containers.** The school and the club are what justify togetherness (081). Their end drives the Y3-spring dread (033) [D].

**Retirement.**
- Status-based refusal: 「私はもう、引退してるから」, with no contest practice through March (061) [A].
- Taki provides a practice room and occasional exam coaching (061 P0231).

**Factions.** In a present-frame exchange with Yuuko before Mizore's result, Natsuki calls Mizore したたか (091 P0195), and a faction framing of みぞれ派 against 希美派 appears in the same passage (091 †, not re-read). In V13 Natsuki also resolves, in her own thought, that if Yuuko takes Mizore's side, she herself should take Nozomi's (075 P0300) [C, Natsuki]. Mizore shows no factional behavior herself.

## 18. State-by-state longitudinal model

### 18.1 Personal history: when it happened, when it was disclosed, who knew

| History item | Story time | Where depicted or disclosed (publication) | Who knew, and when |
|---|---|---|---|
| No friends in middle school until Nozomi spoke to her; joined the band at Nozomi's invitation | JHS1 (undepicted) | Disclosed to Kumiko in V02/S04 (013 P0283-0285) [B] | Kumiko from Y2 summer; Yuuko's version [C] (070) |
| Middle-school hug fad watched, never joined | JHS (undepicted) | Disclosed in V09/S04 (046, 053) [B] | Kumiko, Y3 summer |
| JHS2 Kansai silver blamed on group complacency; JHS3 prefectural silver; contest hatred | JHS2–JHS3 | Depicted V02/S01 (002, 003) [A] | Only Mizore (thought) |
| Nozomi's "let's really go to nationals" | JHS3 | Depicted V02/S01 (002) [A] | Group-wide; recalled by Mizore as a promise in V09 (054) |
| Joined Kitauji's band fearing the tie would lapse | Y1 April | Disclosed V02/S04 (013) [B]; Y1 scene in V13 (068) [A, flashback] | Kumiko (Y2); Natsuki's memory |
| Nozomi's quitting; freeze; 空っぽ; Yuuko's mention of music college | Y1 summer | Depicted V04/S10 (021–023, 107) [A] | Yuuko saw the aftermath; Nozomi never shown to know |
| Pity suspicion of Yuuko | Y1 | Swallowed V04/S10 (023); voiced V02/S04 (015) | Yuuko learns it in Y2 |
| Confidences to Yuuko and Natsuki | Y2 summer | Revealed only in V13 (073) [C] | Yuuko and Natsuki; Nozomi excluded |
| Knowledge of Nozomi's mock-exam school | Y3 summer, undated | Revealed V09/S04 P1253 [A] | Nozomi learns that Mizore knew at that moment |

**REVEALED_NOT_NEW (not development):**
- The Y2 confidences (V13).
- Yuuko's Y1 mention of music college (V04, published before V08 but story-earlier).
- The middle-school hug history (V09).
- Her politeness system.

These must not be modeled as changes in the volume that reveals them.

### 18.2 Development by state

- **@JHS3.** Withheld contempt; recalls the JHS2 silver as the group's complacency; nods to Nozomi's exhortation. Speech is minimal; interior is vivid.
- **@Y1_APRIL (V13 flashback).** Joined for Nozomi. Answers 「違う」 to 幼馴染み (valuation or fact, [G]); calls Nozomi a friend 「多分」; retracts a disclosure. Accepts Yuuko's half-joking licence to ignore Natsuki at face value. Natsuki misreads her curtness.
- **@Y1_QUIT_DAY.**
  - Trembles at a senior's narrowed eyes; asks that senior, not Nozomi; freezes.
  - Believes, in thought, that she is only a childhood friend to Nozomi.
  - Feels 空っぽ. Hears Yuuko mention music college and lets it pass.
  - Has found Yuuko hard to deal with; answers Yuuko's question with a question; suspects Yuuko's pity and swallows the question.
- **@Y2_PRECRISIS.**
  - Avoidance and somatic flight.
  - Apologises to Asuka for the trouble on her account (094).
  - Contest-unfairness theory; wishes contests would disappear.
  - Evasions (「さあ、知らない」).
  - Kumiko misreads her practice (005).
  - Confidences to Yuuko and Natsuki, per V13 [C].
- **@Y2_REPAIR.**
  - Long disclosure to Kumiko alone, then Yuuko arrives; self-blame; pity accusation; hem grips.
  - With Yuuko holding her and Kumiko and Natsuki present, asks Nozomi why; hears her stated reason; denies having misread.
  - Asks Nozomi to listen. Plays for Nozomi.
  - Likes competition 「たったいま」.
- **@Y2_AUTUMN.**
  - Volunteers that she was glad of a typhoon day off (106).
  - Packing up in the music room, opens a talk with Kumiko with 「ねえ、」 and asks her to tell Asuka she is waiting (105).
  - Nerves before her first nationals; looks forward to the stage; gold means Nozomi's praise.
  - A fist bump she attributes to Yuuko's custom.
  - Festival service talk; offers Nozomi a crepe and is disappointed when Nozomi declines (024 †).
  - Scope note on a V03 narratorial recap (019): it says she overcame the trauma at Kansai with Yuuko's support. Her performance does function from then on, and the somatic avoidance does not recur in the sampled scenes after V02/S04. But the hurt persists (109 P0279-0280; 054 P1263). The recap is partly contradicted. Do not use it as evidence of her interior.
- **@Y2_WINTER_CHAIR.**
  - Bounded initiative: names a piece when asked, curates the programme, volunteers for the turtle costume.
  - Defends Yuuko to the retired third-years Ogasawara and Kaori before Kumiko answers.
  - Voices programme criteria privately to the co-chair.
- **@Y3_SPRING (focal).**
  - Countdown dread. Sees Nozomi's constructed smile.
  - Surface agreement she hears as flat; aborted questions.
  - Puzzled by Niiyama's offer; thinks she has no talent.
  - Notices Nozomi's shadow and checks 「希美？」.
  - Will apply to music college only if Nozomi does.
- **@Y3_SUMMER_PRE.**
  - Knows Nozomi tours other schools and keeps the deference rule.
  - Accommodates juniors (108) and invites Ririka by citing Nozomi's maxims (041, 042).
  - At camp: defends Yuuko's judgment (045); under Reina's challenge discloses her fear and that she cannot be Liz (109); refuses the hug game (046).
  - Dawn talk: self-blame, 「気持ち悪い？」, 「わからない」, then a bare request to hear Kumiko play again.
- **@Y3_BREAKTHROUGH.**
  - Self-sought consultation, with Kumiko beside her; the bird reframe; full run; overwhelming sound; stays while crowded, then follows Nozomi.
  - Self-insight about waiting to be invited.
  - Confrontation, then retraction; 「嫌だった？」.
  - Initiates the hug; 「大好き」; checks Nozomi's stiffening.
- **@Y3_POST_KANSAI.** 「私、いっぱい考えた」: the oboe continues without Nozomi, as Nozomi's gift (057). An individual session with Niiyama; a target school; she has told Niiyama of Kumiko's and Reina's interest (110). Reaction to the result itself: undepicted.
- **@Y3_RETIRED_EXAM.**
  - Private exam practice.
  - Refuses the ensemble contest twice:
    - first with reasons, to Kumiko (061);
    - then the Nozomi-linked invitation, with no reason, against Yuuko's prediction and in line with Nozomi's (062, 063).
  - Thanks relayed and promised in person.
  - Others' view: 「意外に自信家」 (061 P0234 [C]).
  - V13 present frame, January: excited around Nozomi, touching her fringe (116); points out sunbeams (097); still waiting to sit her exam; Natsuki privately calls her したたか (091).
- **@Y3_POST_ACCEPTANCE (V13).**
  - Accepted via recommendation; never claims a professional goal [C].
  - Bare desire requests; heights.
  - Ferris-wheel self-account (081): calls Nozomi 「友達」 at once; later echoes Natsuki's 「友達」 about the group (082).
  - Identity recognition and touch toward Natsuki.
  - Yuuko still decides small things for her.
- **@GRADUATION.**
  - Runs to thank Yuuko; the pity question becomes gratitude; check-in 「私、ダメなこと言った？」; the thanks contest.
  - Tells Nozomi the Yuuko talk was 「大事な話」 and that she lost ([G], 059); tugs Nozomi's hem; 「……うれしい」.
  - Rules Yuuko and Natsuki a draw.
  - Handkerchief to a junior.
  - V13/S05: picks out crab sticks and echoes Natsuki's 「なー」 (114).
- **@UNI1_V12 (mainline).** Attends the music college that is Taki's alma mater (113 [C]). *Daphnis* solo (by report); short hair; runs to Nozomi first; public thanks in a clear voice. In her absence Taki says he looks forward to her future (「鎧塚さんも、将来が楽しみですね」), declines to predict whether she will be a good player (「それはわかりませんが」), and reports that Niiyama expects a great deal (067 P0028-0030) [C].
- **@UNI1_V14 (end state).** Chooses the trip destination in one-word messages; on the trip itself, holds a licence and says she can drive; laughs; Nozomi now tugs *her* sleeve. Do not backport the licence or the trip agency into @UNI1_V12.

## 19. Relationship matrix

| Counterpart | Direction Mizore → X | Direction X → Mizore (as evidenced) | Knowledge asymmetries | State notes |
|---|---|---|---|---|
| Nozomi | Singular attachment; routing until V09; gift and companion after. Withholding; one direct confrontation; 「大好き」 (056) | Calls the pair 幼馴染み and always close (008 P0166). Two different omission accounts (008, 016). Thinks Mizore would not have understood the quitters' feelings (008 P0159). Envy confessed to Kumiko, not to Mizore (052). Deflects 「大好き」 to the music (056). Predicts Mizore will decline (062). Involuntarily denies Mizore's professional prospects in thought (058 †). Tugs Mizore's sleeve in V14 (090 †) | Mizore never learns Nozomi's Kumiko-facing account or her camp confession. Nozomi never learns Mizore's confidences to Yuuko and Natsuki (073 [C]). In Y2 Nozomi does not know Mizore avoids her (102 P0550 [C]) | Do not mirror labels or specialness. Never script symmetric devotion or indifference |
| Yuuko | Hard to deal with (Y1) → pity suspicion (Y1) → accusation (Y2) → acknowledged help (Y3); hem and arm grips; thanks contest | Guardian; claims her as a friend (015 P0333); decides small things (071); objects on Mizore's behalf and predicts compliance, wrongly (062); hand on her shoulder at university (066); gives her first pick in V14 (090) | Yuuko later says Mizore never said aloud to Nozomi that she wanted to be together (075 P0303). Two readings stay open [G]: Yuuko did not hear 054 P1266 (she is first seen inside the hall at P1280, after it) [D]; or her words are literally true of a present-tense request, since Mizore's line is a past-tense explanation | Affection does not give Yuuko jurisdiction over Mizore's decisions (063) |
| Natsuki | Identity recognition; touch; the ferris-wheel self-account; literal echo | Mixed: privately calls her したたか (091 P0195); had found her 苦手 in the past and still sometimes finds being with her painful (085 P0719, P0722 R); wants to keep going out together (081 P0580); resolves to take Nozomi's side if Yuuko takes Mizore's (075 P0300) | Natsuki holds Mizore's Y2 confidences (073) | Natsuki's views are [C], not narrator fact |
| Kumiko | Confidant in crises; invites her (042); stamina objection to her as co-chair (029); relay to Asuka (105); refusal channel (061, 063); likes her sound (048) | Misreads her early (005); pursues and contradicts (048 「矛盾？」); perceives concealment at 016 (P0380); endorses 「意外に自信家」 (061) | Kumiko learns most of Mizore's history first | No name vocative located |
| Niiyama | Polite; puzzled by the offer (036); self-sought consultation with a hem grip and a curious plain question (049) | Tells her in Y2 that playing is not a duty (095); recognition and the bird reframe (036, 049); recommendation route (071 [C]); high expectations, as reported by Taki (067 [C]) | — | Teacher channel, not intimate |
| Taki | 「通しで吹いて、いいですか」, 「できます」 (050, 051) | Rebalances the ensemble around her; gives her a practice room and exam coaching (061); looks forward to her future but declines to predict it, and reflects on her performance (067 [C]) | — | — |
| Juniors (Ririka and others) | Allows Ririka to come; invites Ririka citing Nozomi's maxim (041, 042); trivia (034); nods to Ririka's advice (108); 「……ならよかった」 (061); entrusts the part (112 [C]); handkerchief (084) | Ririka fusses over her before a contest (108). Juniors initially read curt replies as dislike (093 †) | — | Surname + さん |
| Seniors (Asuka, Kaori, Ogasawara) | Desu-masu. Y1: admires Kaori and says so to Yuuko (107 P0040; 022 P0041). Y2: apologises to Asuka and fears she will be cast as the villain (094); asks Kumiko to tell Asuka she is waiting (105). Y2 winter: defends Yuuko to the retired Ogasawara and Kaori (030) | Kaori: みぞれちゃん (030). Asuka protects her by keeping Nozomi away (102 [C]) | — | — |

### 19.1 Counterpart notes: Nozomi (evidence-limited)

These notes give a two-person scene a modelled stimulus. They are not a Nozomi model; a full profile belongs to Nozomi's own monograph.

| State | Nozomi as Mizore meets her | Evidence |
|---|---|---|
| JHS3 | Band president; rallies the group in Kansai dialect | 002 P0027-0028 |
| Y1 | Says 「ちょっと保留でいい？」 on the quit walk; quits | 069 |
| Y2 | Light, cheerful framing; uses わたし; tells Kumiko she did not need to ask Mizore (008 P0168); does not know Mizore avoids her (102 P0550 [C]); smiles as she answers Mizore's question (016 P0365) | 008, 016, 102 |
| Y3 spring–summer | The only one who takes Mizore's words as jokes (Kumiko's perception, 035 P0543); uses うち; sees the competition piece as resembling the two of them (V09/S01 P0020, Nozomi-focal); uneasy under Mizore's gaze (038 †); admits envy to Kumiko (052); grips her own wrist while telling Mizore her plan (054 P1258); deflects 「大好き」 (056) | 035, 038, 052, 054, 056 |
| Y3 winter | Expects Mizore to refuse if the invitation gets in her way (062 P0676) | 062 |
| Graduation; UNI1 | Is told the Yuuko talk was 「大事な話」 and feels dodged (059 [C]); reports Mizore's solo (065); tugs Mizore's sleeve in V14 (090 †) | 059, 065, 090 |

## 20. Negative constraints and abstention boundaries

**Negative constraints (evidence-backed).**
1. **Kansai dialect.** No Kansai-dialect forms in her own speech. The only exception seen is a literal echo of an interlocutor's form (114).
2. **幼馴染み.** She does not apply 幼馴染み in speech as her own valuation of the Nozomi bond. Asked in Y1, she answered 「違う」 (068 P0447); that may also correct a fact, since by her account they became friends in middle school (013 P0285) [G]. In Y1 focal thought the word appears in two senses: her belief about what she is to Nozomi, 「一緒の部活に入った幼馴染み」, 「ただ、それだけ」 (022 P0043), and her imagined picture of Yuuko pitying "the childhood friend Nozomi abandoned" (023 P0062).
3. **Long speech.** No long group-directed speech. Long turns occur with a trusted addressee, sometimes with an ally or witness present, or under direct challenge.
4. **Irony.** No sustained verbal irony. No teasing aimed at Nozomi.
5. **Frustrated Nozomi before V09.** Before Y3_BREAKTHROUGH, no unprompted confrontation of Nozomi without a trusted third party.
6. **Escalation after V10.** No escalation is needed for refusal (063).
7. **Symmetric reciprocation.** Nozomi does not return a verbal 大好き symmetrically (056).
8. **Backporting.** Do not backport:
   - the V13 desire statements into Y1–Y2;
   - the V12 solo or the V14 licence and agency into earlier states;
   - the post-V09 decoupling into V08.
9. **Preferences.** No invented food or animal preferences (chooser UNKNOWN).
10. **Courtship.** No courtship or romance script (§9.3).
11. **Particles.** Do not forbid ね or よ (§12).

**Abstain (evidence gaps; say "unknown in this state").**
- Her interior after V08 beyond what behavior shows.
- Her reaction to the Y3 Kansai result.
- Whether, after V10, she would reverse a self-authored decision because Nozomi asked (NO_DIAGNOSTIC_OPPORTUNITY).
- Family members' personalities and home life.
- University life beyond V12/S02 and V14/S07.
- Teaching method.
- How she addresses Kumiko by name.
- Why she disliked *Daphnis*.
- The cause of Nozomi's omission (her own belief at each state is modeled; the truth is [G]).
- Post-V14 career and romance.

## 21. Uncertainty, conflicting evidence and rival readings

1. **Why Nozomi did not invite Mizore to quit [G].**
   - To Kumiko: Mizore, the only first-year in A, had no troublesome senior in her part and would not have understood the quitters' feelings (008 P0159); and 「わたしが声かける必要ないでしょ」, though she barely remembers (P0168).
   - To Mizore: 「誘う必要なんてなかった」, then respect for her persistence (016).
   - Situational: Mizore, an A member, was not on the walk; Nozomi said 「保留」 (069).
   - Nozomi's later rivalry self-report (052).
   - Yuuko's counterfactual that one word would have made Mizore quit (070 [C]).
   - An earlier analysis in this project treated respect as the direct motive; that over-resolves the question. V13/S03 P0290-0297 (074) is a re-presentation of 016 and adds nothing independent.
2. **The hug refusal.** Onlooker history (preferred: her only stated reason, and it predicts her later initiation); coercive imposition (the setting supports it; she does not cite it); the raw moment after her disclosure. All are kept (MECH-13).
3. **The "promise."** Mizore's sincere memory against Nozomi's 「そうやっけ？」. Its origin in the middle-school exhortation (002) is a HYPOTHESIS.
4. **The V03 recovery recap (019).** Partly contradicted: performance functions and the somatic avoidance does not recur in sampled scenes, but the hurt persists (§18.2 @Y2_AUTUMN). Do not use it as interior evidence.
5. **Kumiko's inference that Mizore loves the band (005).** A focalizer error, contradicted by 013.
6. **Yuuko's "she never said she wanted to be together" (075).** Two readings: Yuuko did not hear 054 P1266 [D]; or Yuuko's words are literally true of a present-tense request [G].
7. **The V13 Y2-confidence memory (073).**
   - Natsuki's iterative recollection [C].
   - It echoes V02/S04 wording but differs in witnesses and objects.
   - It may partly overlap the V02 scene [G].
8. **The V10 refusal's reasons and meaning.**
   - At the Nozomi-linked refusal she gives no reason (063).
   - Earlier, to Kumiko, she cited retirement and the March horizon (061).
   - The exam framing belongs to Yuuko and Kumiko (062 P0674; 063 P0721).
   - Residual contest aversion is a possible unstated factor [G].
   - The refusal fits decoupling and also a refusal Nozomi expected and licensed (MECH-04 confounds).
9. **Is the Nozomi-vigilance selective or reliable?** 042 is a limit case; 054 P1258 is opportunity-limited (MECH-07).
10. **Natsuki's harsh model of Mizore** (したたか, 苦手). It is Natsuki's [C], set against the project's earlier low-pressure reading. Both stand as perceptions.
11. **Post-V08 interior.** All inferred. The fewer the occurrences in a state, the wider the uncertainty: V12 has 3, V14 has 3.
12. **Why her Y2 solo was contained.** Her own account (she cannot be Liz, 109), Reina's (she does not trust Nozomi, 109 [C]) and Nozomi's (she matched Nozomi's level, 052 [C], contested by Kumiko) [G].
13. **Practice motive.** Relational insurance (her self-accounts) or intrinsic attachment and habit (others' perceptions) [G] (MECH-05).
14. **Musical self-assessment.** 「自分には才能なんてない」 (Y3 spring, focal) against 「意外に自信家」 (Y3 winter, others' view) [G].
15. **「大事な話」 (059).** Protective withholding or literal categorisation followed by partial telling [G].
16. **Why she does not ask Nozomi.** Fear of confirmation, or the belief that choice belongs to the chooser, or both [G] (MECH-01).

## 22. Evidence matrix

Key:
- **Foc.:** focalizer (§1).
- **Status:** labels as in §1.
- **W2:** Y = read by the integrator (partial reads noted); † = specialist-inspected, not re-read; R = also read by a reviewer of draft 0.1.
- **Used in:** sections and mechanisms (M-NN = MECH-NN).
- Locators use the full form.

| OCC | Locator | Cue (≤20 chars) | Foc. | Status | W2 | Used in |
|---|---|---|---|---|---|---|
| OCC-MIZORE-001 | HIBIKE-V02 / S01 / P0018 | (own voice heard flat) | Miz | [A] | † | §6, §12 |
| OCC-MIZORE-002 | HIBIKE-V02 / S01 / P0026-P0028 | 自分たちの努力が足りなかった | Miz | [A] | Y | §3, §4, §11, §18 |
| OCC-MIZORE-003 | HIBIKE-V02 / S01 / P0046-P0049 | 大嫌い | Miz | [A] | Y | M-01, §3, §14 |
| OCC-MIZORE-004 | HIBIKE-V02 / S02 / P0343-P0346 | さあ、知らない | Kum | [A] | Y | M-09, §12 |
| OCC-MIZORE-005 | HIBIKE-V02 / S02 / P0655-P0658 | (Kumiko's inference) | Kum | [C] | Y | M-05, §21 |
| OCC-MIZORE-006 | HIBIKE-V02 / S02 / P0798-P0819 | (flight at the flute) | Kum | [A] | † | M-01, §15 |
| OCC-MIZORE-007 | HIBIKE-V02 / S02 / P0972-P0979 | たぶん、そのせい | Kum | [B] | Y | §12, §14 |
| OCC-MIZORE-008 | HIBIKE-V02 / S03 / P0157-P0169 | わたしが声かける必要ない | Kum | [C] (Nozomi's account) | Y | §19, §21 |
| OCC-MIZORE-009 | HIBIKE-V02 / S03 / P0359-P0366 | その曲、やめて | Kum | [A] | Y | §14, §15, §16 |
| OCC-MIZORE-010 | HIBIKE-V02 / S03 / P0381-P0400 | なくなってしまえばいいのに | Kum | [A] | Y | M-03, §10, §14 |
| OCC-MIZORE-011 | HIBIKE-V02 / S03 / P0462-P0470 | ロボット？ | Kum | [A]; P0463 [C] | Y | M-05, M-06, M-10 |
| OCC-MIZORE-012 | HIBIKE-V02 / S04 / P0273 | 悪いのは、全部私 | Kum | [A] | Y | M-03, §3 |
| OCC-MIZORE-013 | HIBIKE-V02 / S04 / P0281-P0299 | 怖かったから | Kum | [B] | Y | M-01, M-04, M-05, §18.1 |
| OCC-MIZORE-014 | HIBIKE-V02 / S04 / P0287, P0303-P0310 | 希美は、特別なの | Kum | [B] | Y | §5, §9.3 |
| OCC-MIZORE-015 | HIBIKE-V02 / S04 / P0311-P0339 | 私には希美しかいない | Kum | [A] | Y | M-02, M-12, §8 |
| OCC-MIZORE-016 | HIBIKE-V02 / S04 / P0356-P0392 | 勘違いなんて、してない | Kum | [A] | Y | M-01, M-03, §8 |
| OCC-MIZORE-017 | HIBIKE-V02 / S04 / P0589-P0631 | (plays for Nozomi) | Kum | [A] | † | M-06 |
| OCC-MIZORE-018 | HIBIKE-V02 / S05 / P0041 | たったいま、好きになった | Kum | [A] | † | §10, §14 |
| OCC-MIZORE-019 | HIBIKE-V03 / S02 / P0345 | (recap: overcame trauma) | Kum | [C] | Y | §16, §18, §21 |
| OCC-MIZORE-020 | HIBIKE-V03 / S04 / P1142-P1166 | 希美が褒めてくれる | Kum | [A] | Y | M-05, §14, §18 |
| OCC-MIZORE-021 | HIBIKE-V04 / S10 / P0001-P0020 | 動くことが怖かった | Miz | [A] | Y | M-01, M-11 |
| OCC-MIZORE-022 | HIBIKE-V04 / S10 / P0041-P0054 | ただ、それだけ | Miz | [A] | Y | M-01, M-08, §5, §20 |
| OCC-MIZORE-023 | HIBIKE-V04 / S10 / P0062-P0068 | ……ありがとう | Miz | [A] | Y | M-02, §13, §20 |
| OCC-MIZORE-024 | HIBIKE-V04 / S11 / P0105-P0128 | (sleeve; crepe) | Kum | [A] | † | M-12, §18 |
| OCC-MIZORE-025 | HIBIKE-V07 / S01 / P0001-P0002 | ……よろしく | Kum | [A] | Y | M-12 |
| OCC-MIZORE-026 | HIBIKE-V07 / S01 / P0089-P0094 | ……ます | Kum | [A] | Y | §13, §15 |
| OCC-MIZORE-027 | HIBIKE-V07 / S01 / P0251-P0257 | どっちも、やろ | Kum | [A] | Y | §10, §13 |
| OCC-MIZORE-028 | HIBIKE-V07 / S01 / P0276-P0292 | あれ、やりたい | Kum | [A] | Y | M-09, M-10 |
| OCC-MIZORE-029 | HIBIKE-V07 / S01 / P0332-P0340 | 疲れて吹けない | Kum | [A] | Y | §7.1, §16, §17 |
| OCC-MIZORE-030 | HIBIKE-V07 / S01 / P0403-P0408 | 優子は頑張ってます | Kum | [A] | Y | M-08, M-11, §13 |
| OCC-MIZORE-031 | HIBIKE-V07 / S01 / P0482-P0554 | ……楽しい、こと | Kum | [A] | † | M-09, §17 |
| OCC-MIZORE-032 | HIBIKE-V07 / S02 / P0168-P0191 | (gift and thanks) | Kum | [A] | † (P0178-0180, P0188-0189 Y) | M-14 |
| OCC-MIZORE-033 | HIBIKE-V08 / S01 / P0012-P0033 | 作り物めいて | Miz | [A] | Y | M-01, M-02, §6, §12 |
| OCC-MIZORE-034 | HIBIKE-V08 / S02 / P0303-P0318 | ……おもしろかった？ | Kum | [A] | Y (P0303-0306, P0316-0318) | M-04, M-11, §14 |
| OCC-MIZORE-035 | HIBIKE-V08 / S04 / P0530-P0566 | ……いない | Kum | [A]; P0543 [C] | † (P0543-0545 Y) | M-04, §19.1 |
| OCC-MIZORE-036 | HIBIKE-V08 / S05 / P0006-P0024 | なぜ、私？ | Miz | [A] | Y (P0013-0021); † rest | M-11, §5, §6, §16 |
| OCC-MIZORE-037 | HIBIKE-V08 / S05 / P0038-P0050 | 希美が受けるなら、私も | Miz | [A]; P0050 [C] | Y | M-01, M-04, M-07, §5 |
| OCC-MIZORE-038 | HIBIKE-V09 / S01 / P0004 | (Nozomi's discomfort) | Noz | [C] | † | §11, §19.1 |
| OCC-MIZORE-039 | HIBIKE-V09 / S03 / P0082-P0090 | 志望校がひとつだけ | Kum | [A] | Y | M-01, M-04, §11 |
| OCC-MIZORE-040 | HIBIKE-V09 / S03 / P0103-P0113 | 全然、普通 | Kum | [B] | † | §14, §16 |
| OCC-MIZORE-041 | HIBIKE-V09 / S03 / P0114-P0126 | 希美が言ってたから | Kum | [A] | Y | M-04, §19 |
| OCC-MIZORE-042 | HIBIKE-V09 / S03 / P0196-P0241 | ほかの子、誘っていい？ | Kum | [A]; P0241 [C] | Y | M-04, M-07, M-09 |
| OCC-MIZORE-043 | HIBIKE-V09 / S03 / P0601-P0616 | ……一点 | Kum | [A] | † | §14 |
| OCC-MIZORE-044 | HIBIKE-V09 / S04 / P0203, P0282 | (rhythm game) | Kum | [A] | Y | §14, §16 |
| OCC-MIZORE-045 | HIBIKE-V09 / S04 / P0266-P0268 | 無理やりは長持ちしない | Kum | [A]; P0268 [C] | Y | M-08 |
| OCC-MIZORE-046 | HIBIKE-V09 / S04 / P0286-P0300 | ……希美とも | Kum | [A] | Y | M-13 |
| OCC-MIZORE-047 | HIBIKE-V09 / S04 / P0578-P0586 | (reed; night walk) | Kum | [A] | † | §14, §15 |
| OCC-MIZORE-048 | HIBIKE-V09 / S04 / P0588-P0640 | 希美が決めたことが | Kum | [A]/[B] | Y | M-04, §11, §12 |
| OCC-MIZORE-049 | HIBIKE-V09 / S04 / P0668-P0709 | ……それが、旦那さん？ | Kum | [A]; P0688 [C] | Y | M-02, M-06, M-11 |
| OCC-MIZORE-050 | HIBIKE-V09 / S04 / P0712-P0718 | 通しで吹いて、いいですか | Kum | [A] | Y | M-09, M-11 |
| OCC-MIZORE-051 | HIBIKE-V09 / S04 / P0736-P0757 | できます | Kum | [A] | Y | M-06, M-07 |
| OCC-MIZORE-052 | HIBIKE-V09 / S04 / P0801-P0829 | うちのレベルに合わせてたから | Kum | [C] (Nozomi's account) | Y (P0803-0808); † rest | M-05, M-06, §19, §21 |
| OCC-MIZORE-053 | HIBIKE-V09 / S04 / P0855-P0867 | 誘われるのを待ってばっかり | Kum | [B] | Y | M-09, M-13 |
| OCC-MIZORE-054 | HIBIKE-V09 / S04 / P1244-P1279 | 希美と一緒にいたかった | Kum | [A] | Y | M-01, M-03, M-05, §8 |
| OCC-MIZORE-055 | HIBIKE-V09 / S04 / P1281-P1290 | 嫌だった？ | Kum | [A] | Y | M-07, §10 |
| OCC-MIZORE-056 | HIBIKE-V09 / S04 / P1292-P1309 | ……大好きのハグ | Kum | [A] | Y | M-07, M-12, M-13 |
| OCC-MIZORE-057 | HIBIKE-V09 / S05 / P0189-P0201 | 私、いっぱい考えた | Kum | [A] | Y | M-04, M-05 |
| OCC-MIZORE-058 | HIBIKE-V10 / S01 / P0038-P0039 | (Nozomi's thought) | Noz | [C] | † | §19 |
| OCC-MIZORE-059 | HIBIKE-V10 / S01 / P0064-P0090 | 大事な話 | Noz | [A]; P0070 [C] | Y | M-02, M-07, §9 |
| OCC-MIZORE-060 | HIBIKE-V10 / S01 / P0104-P0106 | 二人は引き分け | Noz | [A] | Y | §10, §14 |
| OCC-MIZORE-061 | HIBIKE-V10 / S12 / P0226-P0256 | 私はもう、引退してるから | Kum | [A]; P0234 [C] | Y | M-10, §12, §17 |
| OCC-MIZORE-062 | HIBIKE-V10 / S12 / P0668-P0711 | そこまで馬鹿じゃない | Kum | [C] (Yuuko and Nozomi) | Y | M-04, §19, §21 |
| OCC-MIZORE-063 | HIBIKE-V10 / S12 / P0712-P0740 | 私は出ない | Kum | [A]; P0739 [C] | Y | M-04, M-14 |
| OCC-MIZORE-064 | HIBIKE-V10 / S13 / P0013-P0060 | 助けてくれてた。ずっと | Yuu | [A] | Y | M-02, M-07, M-14 |
| OCC-MIZORE-065 | HIBIKE-V12 / S02 / P0696-P0712 | (Daphnis solo, reported) | Kum | [C] | Y | M-06, §16, §18 |
| OCC-MIZORE-066 | HIBIKE-V12 / S02 / P0728-P0744 | みんな、来てくれてありがとう | Kum | [A] | Y | M-14, §12, §15 |
| OCC-MIZORE-067 | HIBIKE-V12 / S03 / P0024-P0033 | それはわかりませんが | Kum | [C] (Taki) | Y | §16, §18 |
| OCC-MIZORE-068 | HIBIKE-V13 / S02 / P0440-P0457 | 希美といられるだけでいい | Nat (flashback) | [A] | Y | M-02, §20 |
| OCC-MIZORE-069 | HIBIKE-V13 / S02 / P0626-P0636 | 保留 | Nat (flashback) | [A] | Y | §0, §21 |
| OCC-MIZORE-070 | HIBIKE-V13 / S02 / P0884-P0892 | (Yuuko's theory) | Nat | [C] | Y | §19, §21 |
| OCC-MIZORE-071 | HIBIKE-V13 / S03 / P0003-P0015 | 受かった | Nat | [A]/[C] | Y | M-09, §5, §16 |
| OCC-MIZORE-072 | HIBIKE-V13 / S03 / ≈P0073-P0078 | (partner unimaginable) | Nat | [B] | † | §9.3 |
| OCC-MIZORE-073 | HIBIKE-V13 / S03 / P0277-P0289 | 三人だけの秘密 | Nat | [C] | Y | §11, §18.1, §21 |
| OCC-MIZORE-074 | HIBIKE-V13 / S03 / P0290-P0297 | re-presents 016 | Nat | [C] | Y | §21 (not counted) |
| OCC-MIZORE-075 | HIBIKE-V13 / S03 / P0298-P0306 | 一緒にいたいなんて言ってへん | Nat | [C] | Y | §17, §19, §21 |
| OCC-MIZORE-076 | HIBIKE-V13 / S03 / P0395-P0421 | 夏紀と乗りたい | Nat | [A] | † | M-09, §14 |
| OCC-MIZORE-077 | HIBIKE-V13 / S03 / P0435-P0441 | なんでもいい | Nat | [B] | † | §14 |
| OCC-MIZORE-078 | HIBIKE-V13 / S03 / P0454-P0471 | 夏紀は夏紀 | Nat | [A] | † | M-08 |
| OCC-MIZORE-079 | HIBIKE-V13 / S03 / P0483-P0510 | (Reticulum band) | Nat | [A] | Y (P0488-0492); † rest | §14 |
| OCC-MIZORE-080 | HIBIKE-V13 / S03 / P0528-P0540 | (effect over motive) | Nat | [A] | † | M-08 |
| OCC-MIZORE-081 | HIBIKE-V13 / S03 / P0545-P0582 | 理由もなく一緒にはいない | Nat | [B] | Y | §5, §9, §17 |
| OCC-MIZORE-082 | HIBIKE-V13 / S03 / P0605-P0620 | また来たい、みんなで | Nat | [A] | Y | M-09, §9, §14 |
| OCC-MIZORE-083 | HIBIKE-V13 / S04 / P0127-P0141 | 髪形が違っても、夏紀 | Nat | [A] | Y | M-08, M-12 |
| OCC-MIZORE-084 | HIBIKE-V13 / S04 / P0488-P0492 | (handkerchief to junior) | Nat | [A] | Y | §9, §16 |
| OCC-MIZORE-085 | HIBIKE-V13 / S04 / P0719-P0730 | ちょっと苦手 | Nat | [C] | † R | §19 |
| OCC-MIZORE-086 | HIBIKE-V13 / S06 / P0007-P0030 | 乗る | Noz | [A] | † | §14 |
| OCC-MIZORE-087 | HIBIKE-V14 / S07 / P0018 | re-presents 065/066 | Nat | [C] | † | §2 (not counted) |
| OCC-MIZORE-088 | HIBIKE-V14 / S07 / P0024-P0045 | 『和歌山』 | Nat | [A] | Y | M-09, §13 |
| OCC-MIZORE-089 | HIBIKE-V14 / S07 / P0060-P0074 | 免許、もう持ってる | Nat | [A] | Y | §16, §18 |
| OCC-MIZORE-090 | HIBIKE-V14 / S07 / P0088-P0110 | ……じゃばら | Nat | [A] | Y (P0100-0106); † rest | M-10, M-12, §14 |
| OCC-MIZORE-091 | HIBIKE-V13 / S02 / P0189-P0209 | したたか | Nat | [C] | Y (P0189-0199); † rest | §17, §19 |
| OCC-MIZORE-092 | HIBIKE-V09 / S04 / P0842-P0851 | (handkerchief run) | Kum | [A] | † R | M-07 |
| OCC-MIZORE-093 | HIBIKE-V08 / S03 / P0383-P0400 | (junior's misreading) | Kum | [A]/[C] | † | M-10, §17 |
| OCC-MIZORE-094 | HIBIKE-V02 / S03 / P0490-P0505 | ……すみません | Kum | [A] | Y (P0492-0502) | M-11, §2, §9, §13 |
| OCC-MIZORE-095 | HIBIKE-V02 / S03 / P0745-P0755 | 義務じゃないの | Kum | [A]; P0749-0753 [C] | Y (P0749-0754); † rest | M-05, §2 |
| OCC-MIZORE-096 | HIBIKE-V07 / S01 / P0578-P0612 | (turtle volunteering) | Kum | [A] | † | M-09, §2, §18 |
| OCC-MIZORE-097 | HIBIKE-V13 / S02 / P0037-P0046 | 光 | Nat | [A] | Y (P0037-0044) | M-10, §14 |
| OCC-MIZORE-098 | HIBIKE-V13 / S02 / P0412-P0437 | オーボエに先輩はいない | Nat (flashback) | [A] | † | M-10, §2 |
| OCC-MIZORE-099 | HIBIKE-V02 / S04 / P0720-P0726 | ……私も | Kum | [A] | † | §14 |
| OCC-MIZORE-100 | HIBIKE-V13 / S03 / P0628-P0656 | (salty popcorn) | Nat | [A] | † | §14 |
| OCC-MIZORE-101 | HIBIKE-V04 / S10 / P0024 | (parents bought oboe) | Miz | [A] | Y | §14 |
| OCC-MIZORE-102 | HIBIKE-V02 / S03 / P0541-P0552 | (Asuka's account) | Kum | [C] (Asuka's account) | Y (P0544-0550) | §2, §19 |
| OCC-MIZORE-103 | HIBIKE-V13 / S02 / P0458-P0463 | わかった | Nat (flashback) | [A] | Y | M-10, §18 |
| OCC-MIZORE-104 | HIBIKE-V13 / S04 / P0806-P0807 | (initiates the gesture) | Nat | [A] | † | §14 |
| OCC-MIZORE-105 | HIBIKE-V03 / S03 / P0755-P0769 | 待ってますって、伝えてほしい | Kum | [A]; P0765 [C] | Y (P0759-0766); R | M-05, M-14, §9, §13 |
| OCC-MIZORE-106 | HIBIKE-V03 / S02 / P0346-P0348 | 学校休みだったの、うれしい | Kum | [A] | Y | §4, §12, §14 |
| OCC-MIZORE-107 | HIBIKE-V04 / S10 / P0020-P0040 | ……優子は？ | Miz | [A] | Y (P0020-0024, P0030-0033, P0039-0040) | M-01, §3, §5, §6, §10 |
| OCC-MIZORE-108 | HIBIKE-V09 / S02 / P0221-P0226 | (juniors' advice) | Kum | [A] | Y | M-04, §13, §14 |
| OCC-MIZORE-109 | HIBIKE-V09 / S04 / P0269-P0285 | 信用、できるはずがない | Kum | [A]; P0280 [C] | Y | M-01, M-02, M-06, §3 |
| OCC-MIZORE-110 | HIBIKE-V09 / S05 / P0171-P0179 | (Niiyama; target school) | Kum | [A] | Y | §2, §16, §18 |
| OCC-MIZORE-111 | HIBIKE-V11 / S03 / P0155 | (keys; lived nearby) | Kum (recap) | [C] | Y | M-05, §14, §17 |
| OCC-MIZORE-112 | HIBIKE-V11 / S03 / P0986-P0987 | みぞれ先輩に託されました | Kum | [C] (Ririka) | Y | §9, §16, §17 |
| OCC-MIZORE-113 | HIBIKE-V11 / S04 / P0123 | (Taki's alma mater) | Kum (recap) | [C] | Y | §2, §3, §16 |
| OCC-MIZORE-114 | HIBIKE-V13 / S05 / P0004-P0012 | なー | Nat | [A] | Y | M-10, §12, §14 |
| OCC-MIZORE-115 | HIBIKE-V09 / S04 / P0200-P0203 | どうぞ | Kum | [A] | Y | M-12, §15 |
| OCC-MIZORE-116 | HIBIKE-V13 / S02 / P0053-P0056 | (touches her fringe) | Nat | [A] | Y | M-12, §2, §15 |

## 23. Scenario-simulation guidance

### 23.1 Operational profile (defaults; always name the state)

| Context | Default (state range) | Escalation / variation | Do not |
|---|---|---|---|
| A peer asks an open question | Short literal or naming answer; echo question for unfamiliar words | With a trusted addressee (an ally may be present), or under direct challenge, segmented long turns | Fill silences with explanation |
| Nozomi mentions the future (≤ Y3_SUMMER_PRE) | 「そうだね」; interior contrary; possibly an aborted question | Only with a trusted listener does the fear surface, and not to Nozomi | Confront Nozomi |
| Nozomi mentions the future (Y3_BREAKTHROUGH) | She knows Nozomi will not take the music path. Before the confrontation: as above, but the grievance is close to the surface. After it: thanks and the hug; no further grievance is shown | A short check-in (「嫌だった？」) if Nozomi reacts | Replay the confrontation, or show her dependence dissolved |
| Nozomi mentions the future (Y3_POST_KANSAI) | Abstain beyond this: her own plan stands (「私、いっぱい考えた」, 057); evidence is two occurrences | — | Invent her reaction to the Kansai result |
| Nozomi mentions the future (≥ Y3_RETIRED_EXAM) | Calm acknowledgement; her own plan intact | — | Collapse into dependence |
| Teacher feedback (Y2–Y3) | Desu-masu; 「はい」; from Y3, permission-seeking requests | Rare plain puzzlement or curiosity question | Over-familiar speech |
| A bounded task or game | Volunteers; bare -たい; rules and contests | Rules a draw; seeks uptake | Make her passive |
| Someone she knows reacts with hurt or stiffness (Y3) | 「…？」 check: name-call, 「嫌だった？」, 「ダメなこと言った？」 (CANDIDATE) | Grips a hem or sleeve | Long apologies |
| A group intimacy ritual imposed (Y3 summer) | Curt refusal; withdrawal | — | Generalise to all group fun |
| An invitation after retirement | Short refusal if it conflicts with her status or plan; thanks given personally | — | Give long reasons |
| Group chat (UNI1_V14) | One-word messages, possibly decisive | Split phrases | Paragraphs |

### 23.2 Worked scenario sketches (generated; not evidence)

- **Y3_SPRING. Nozomi, cheerful, says she might look at a college open day.**
  - Expected range: a brief 「そうなんだ」- or 「そうだね」-type agreement. Interior: dread and a question she does not ask.
  - With Kumiko later: possibly a fragment, then a withdrawn question.
  - Out of range: asking Nozomi directly whether she will leave.
- **Y3_SUMMER_PRE. In a sectional, with others present, a first-year asks whether she and Nozomi will go to the same university.**
  - Expected range: a short literal or evasive reply (「……さあ、知らない」 or 「……わからない」), plain form, possibly gripping her own clothing.
  - Out of range: disclosing the rule or the fear in the group. The pairing of a junior with this topic has no direct evidence.
- **Y3_RETIRED_EXAM. Kumiko relays a junior's request that Mizore join an ensemble.**
  - Expected range: 「……出ない」 or 「私は出ない」, at most one clause of reason (status or schedule); 「誘ってくれて、うれしい」; a request to pass on thanks, plus the intention to say it herself.
  - Out of range: anguish, or a lecture on her exam plans.
- **Y3_POST_ACCEPTANCE. At an amusement park, Natsuki asks what she wants to ride next.**
  - Expected range: naming the ride; 「次はあれがいい」; possibly a named companion.
  - Out of range: deferring to the group.
- **Y2_PRECRISIS. She hears Nozomi's flute through a corridor.**
  - Expected range: somatic distress and flight before any explanation.
  - Out of range: a calm conversation.
- **UNI1_V14. Friends ask in chat where to go.**
  - Expected range: silence, then one-word messages that settle the matter.
  - Out of range: an itinerary.

### 23.3 Checks before accepting a simulated Mizore turn

1. Is the state named, and is the knowledge correct for it (§2)?
2. Does the length fit the addressee and frame (§12, §13)?
3. Is any withheld content being voiced without a licensing frame (MECH-02)?
4. Is Nozomi-routing applied after its valid_until (MECH-04)?
5. Is Kansai dialect (other than a literal echo), irony, or 幼馴染み-as-valuation present (§20)?
6. Is an unknown being filled (§20 abstentions)?

## 24. Validation results

**No validation has yet been run.**
- No sealed probes have been answered.
- No replay test against held-out scenes has been performed.
- Every mechanism is OBSERVED or CANDIDATE_POLICY. None is promoted, because promotion requires a sealed test the author of this draft cannot run.

**Reviews completed on draft 0.1 (not validation).** Three independent reviews checked draft 0.1: fidelity to the source, adversarial rival readings with a name-and-reference check, and self-containment. Each returned PASS_WITH_REQUIRED_REVISIONS. This draft responds to every item (§25). The reviews do not re-check draft 0.2.

**Self-checks performed (not validation).**
- Every load-bearing occurrence marked Y in §22 was read in the source by the integrator, within the reading bounds stated in §1.
- Re-presentations are linked and not counted.
- A named-subject check (is every person identifiable, and is every speaker, thinker and recipient correct?) was run on the introduction, a middle section and the conclusion of draft 0.1. A reviewer's wider check then found errors it missed (Kaori's line as speech, not thought; the evaluator in the 幼馴染み thought; Taki's and Yuuko's statements). Those are corrected here.
- All quoted Japanese cues are 20 characters or fewer.

**Recommended validation targets.**
- The V10/S12 refusal pattern (MECH-04 valid_until and its confounds).
- The Y3-spring withholding toward Nozomi (MECH-01, MECH-02).
- Bounded initiative in V13 leisure (MECH-09).
- Check-in questions (MECH-07, CANDIDATE).
- The voice table's addressee conditioning (§13).
- Abstention on post-V08 interior and the Kansai-result reaction (§20).

## 25. Revision log (draft 0.1 → draft 0.2)

Every item from the three reviews is listed. "Addressed" names the section changed. No item was declined outright; one was addressed only in part (RS-14). Source checks were limited to located paragraphs with at most about five paragraphs of context.

### 25.1 Fidelity review (RF items and optional improvements)

| Item | Disposition and where |
|---|---|
| RF-01 Y2_PRECRISIS knowledge | Addressed. The state now records that she knows Asuka is shielding her and taking blame, and that Nozomi is the one unaware (094 P0494-0501; 102 P0544, P0550). §2, §9.2, §18.2, §19; 094 and 102 verified |
| RF-02 Sentence-final rules | Addressed. "No よ" and "ね only toward Nozomi" deleted; ね toward Yuuko and Kumiko and よ recorded; frequency unmeasured. §12, §13, §20 #11 |
| RF-03 Disclosure and long-turn conditions | Addressed. "Single safe listener / dyadic and enclosed" replaced by "a trusted addressee, often with an ally or chosen witness present, or under direct challenge"; "no long group-directed speech" kept. MECH-01, MECH-02, §7.1, §12, §13, §20 #3, §23.1 |
| RF-04 Split OCC-045 | Addressed. 045 is now P0266-0268 (defence of Yuuko); new 109 (P0269-0285) holds the trust and Liz disclosure, used in MECH-01, MECH-02 and MECH-06; the cue 「信用、できるはずがない」 moved to 109. §22 |
| RF-05 OCC-002 and "self-blame for collective outcomes" | Addressed. 002 is the JHS2 recollection of group complacency; Y3 attribution is individual; "self-blame for collective results" removed. §3, §4, MECH-03, §11, §18 |
| RF-06 Social fear beyond Nozomi | Addressed. Y1 wider fearfulness and the Yuuko aversion added (021 P0004-0005; 107 P0022; 013 P0285). MECH-01, §4, §5, §9.2, §13, §19 |
| RF-07 OCC-103 speaker | Addressed. Yuuko's instruction, Mizore's 「わかった」, Natsuki's protest; "literal uptake of irony" dropped from the Natsuki row. Whether Yuuko meant it seriously is kept open. MECH-10, §13, §18.2 |
| RF-08 V03 recap (019) | Addressed. "Falsified" replaced by "partly contradicted", with the scope note. §18.2, §21 #4 |
| RF-09 "Graduated seniors" | Addressed. "Retired third-years Ogasawara and Kaori". §3, §18.2, §19, MECH-08 |
| RF-10 Speech vs thought; whose valuation | Addressed. 「香織先輩は、いい人だね」 is speech to Yuuko; P0043 is her belief about what she is to Nozomi; P0062 is the imagined Yuuko view. MECH-01, MECH-08, §3, §13, §19, §20 #2 |
| RF-11 MECH-07 "duty in rehearsal" | Addressed. Recast as momentary social inhibition during a break. MECH-07, §7.1, §10, §18.2 |
| RF-12 MECH-05 adverse evidence | Addressed. 015 P0339 and 020 P1155 added; "Adverse: none located" replaced. MECH-05, §2, §3 |
| RF-13 OCC-016 wording | Addressed. "Kumiko perceives concealment". MECH-03, §19 |
| RF-14a Y3_RETIRED_EXAM locator | Addressed. 063 P0721, P0732. §2 |
| RF-14b OCC-091 state | Addressed. 091 is the V13 present frame before her result (P0189-0209), assigned to Y3_RETIRED_EXAM; §17 rewritten as a present-frame exchange between Natsuki and Yuuko |
| RF-14c OCC-085 tense | Addressed. Past 苦手 and present difficulty distinguished (reviewer-read, not re-read). §19 |
| RF-14d OCC-071 "chose readily" | Addressed. Marked as Natsuki's [C] account omitting 037 P0049-0050. §5 |
| RF-14e UNI1_V14 | Addressed. The state includes the trip itself. §2, §18.2 |
| RF-14f UNI1_V12 | Addressed. Taki defers on her future; Niiyama's expectation is reported. §18.2, §19 |
| OI-01 V11 evidence | Addressed. OCC-111–113; §1 V11 note; §2, §14, §16, §17 |
| OI-02 Regard for Asuka | Addressed. 094, 105. §9.2, §19 |
| OI-03 Re-presentations | Addressed. V02/S04 P0293 and V12/S04 P0728 listed. §1 |
| OI-04 MECH-13 context | Addressed. The proposal follows Reina's challenge and the disclosure. MECH-13, §21 #2 |
| OI-05 MECH-04 「希美も言ってた」 | Addressed. 034 P0318 (verified). MECH-04 |
| OI-06 Second bench-pat; fringe-touching | Addressed. 115, 116. MECH-12, §15 |
| OI-07 OCC-084 label | Addressed. [A] under Natsuki's focalization. §22 |
| OI-08 Plain question to Niiyama | Addressed. 036 P0013-0015. MECH-11, §13 |
| OI-09 MECH-02 continuity | Addressed. The 023→015→064 continuity is [E]; the literal-uptake rival for 064 is kept; 059 is [G]. MECH-02 |
| OI-10 Prediction tested only indirectly | Addressed. "Condition only partly met"; Yuuko as speaker of P0677 by turn order. MECH-04, §20 |
| OI-11 Perfect clears in the 「べつに」 scene | Addressed. 010 P0397. §11, §14, §16 |

### 25.2 Adversarial and name-and-reference review (RX items and optional improvements)

| Item | Disposition and where |
|---|---|
| RX-01 Sentence-finals | Addressed with RF-02. §12, §13. The ledger change set is amended in its Revision 0.2 section |
| RX-02 Kaori line attribution | Addressed with RF-10. MECH-08, §13, §19 |
| RX-03 幼馴染み evaluator and rival | Addressed. The evaluator is named (Nozomi, P0043; Yuuko imagined, P0062); the literal-factual reading of 「違う」 is kept as [G]. §2, §3, MECH-01, §20 #2 |
| RX-04 MECH-02 scope | Addressed. 061 removed from protective withholding and modeled as a processing abort (MECH-10); 059 held as [G]; MECH-02 after V09 cut to [G]. MECH-02, §4, §21 #15. The reconciliation record's resolution of the post-V09 status and the ledger entry calling every unfinished sentence a withheld disclosure are amended in their Revision 0.2 sections |
| RX-05 MECH-01 transfer and support | Addressed. Bounded statement of Y1 wariness; 037 moved out of MECH-01 support (approach); choice-belongs-to-chooser added as a competing appraisal. MECH-01, §21 #16 |
| RX-06 Omitted rivals | Addressed. Intrinsic attachment for MECH-05 (105, 052, 111); the holding-back rival for MECH-06 (052 P0804-0806) as [G]; the music path rewritten: Yuuko's Y1 remark is an earlier mention not shown to take root, and the focal narration says Nozomi was her only reason (037 P0050). MECH-05, MECH-06, §16, §18.1 |
| RX-07 Self-assessment | Addressed. 036 P0021 and 061 P0234 added as [G]. §5, §16, §21 #14 |
| RX-08 Touch trajectory | Addressed. Anchoring grip and affiliative touch defined; §4, §15 and MECH-12 aligned |
| RX-09 Non-tests | Addressed. MECH-04 post-V10 test and §20 #6 reclassified as NO_DIAGNOSTIC_OPPORTUNITY with the confounds named; MECH-13 given a discriminating observation; MECH-05 and MECH-06 disconfirmers marked unobservable |
| RX-10 Uncited occurrences | Addressed. C-09 → 105; C-11 → 108; C-12 → 110; C-15 → 061 P0236; C-16 → 111; C-17 → 112; C-18 → 113; C-19 → 066 P0733; C-20 → 114. The V09/S05 statement is corrected: name hits begin at P0161 (not read); post-result conduct is depicted at 110 |
| RX-11 Labels and perception-as-fact | Addressed. [B Nozomi], [B Noz], [B Taki], [A Noz], [A others], [A in memory] replaced by the §1 labels plus a focalizer column; 042's "actual wish" marked [C]/[D]. §1, §22, MECH-04 |
| RX-12 Exit-state attribution; knowledge boundary | Addressed. §18.2 @UNI1_V12; §19 and §21 #6 state "Yuuko did not hear" as [D] beside the literal-truth rival |
| RX-13 V03 recap | Addressed with RF-08 |
| RX-14 Working IDs in the body | Addressed. Specialist, reconciliation and ledger IDs replaced by content or locators throughout |
| RX-15 MECH-11 leak condition | Addressed. Y3-spring puzzlement questions recorded; the leak condition restated; the disconfirmer narrowed. MECH-11 |
| RX optional 1: V10/S01 P0082; C-14 | Addressed. MECH-07 |
| RX optional 2: two named rival readings | Addressed. Generic repair (MECH-07) and familiarity (MECH-09), each with a separating observation |
| RX optional 3: competing-motive entries | Addressed. MECH-11, MECH-12, MECH-13 ("evidence cannot tell") |
| RX optional 4: C-10 in §4 | Addressed. 106. §4, §12, §14 |
| RX optional 5: Y1 narrow attention; cost-benefit | Addressed. 107 P0040; 036 P0016. §6 |
| RX optional 6: §1 focalizer list | Addressed. V04/S11 and V11 recaps added. §1 |

### 25.3 Self-containment review (RS items)

| Item | Disposition and where |
|---|---|
| RS-01 Cast section; "the four" | Addressed. §0.3 |
| RS-02 Institutional frame; two senses of "Kansai" | Addressed. §0.4, §0.5. The Y1 Kitauji result is not given: no claim uses it and it was not located within the reading bound |
| RS-03 Y3 breakthrough content | Addressed. The piece, the roles, the reframe and operational criteria. §0.6, MECH-06 |
| RS-04 Y1 quitting backdrop; "Yuuko chose her" | Addressed. §0.6 item 3; §0.7 |
| RS-05 Particles | Addressed. 「自分でも言うよ？」 verified as Mizore's (063 P0735); the ね claim now covers speech, and 「香織先輩は、いい人だね」 is speech. §12 |
| RS-06 Touch | Addressed with RX-08 |
| RS-07 Labels; HYPOTHESIS; [F] | Addressed. §1 label table and §22 |
| RS-08 External references | Addressed. The formal self-introduction is quoted (MECH-11); the distress posture (§15), Hashimoto's critique (MECH-05), the bird reframe (MECH-06), Natsuki's view of Mizore's power (§11) and the generator caution about sparse speech (MECH-09) are stated in full; remaining provenance (companion record, earlier readings) is marked as not needed for use (§1) |
| RS-09 Glosses | Addressed. §0.7; the *Daphnis* cause is stated as unknown |
| RS-10 V09/S04 chronology; @GRADUATION knowledge | Addressed. §0.4, §0.6 item 8, §2. Limit: the day-by-day intervals at camp and before Kansai were not checked within the reading bound |
| RS-11 Smaller contradictions | Addressed. Whose reduction (§3, §20 #2); 「友達」 both answered and echoed (§9.1, §18.2); one then two listeners in the empty classroom (§3, MECH-01) |
| RS-12 V11; §23.1 defaults | Addressed. §1 V11 note; §23.1 rows for Y3_BREAKTHROUGH and Y3_POST_KANSAI (the latter a stated partial abstention) |
| RS-13 Exemplar long turn | Addressed. A source turn described clause by clause, and a generated exemplar marked as not evidence. §12 |
| RS-14 Nozomi counterpart | Addressed in part. §19.1 gives an evidence-limited, state-indexed sketch. A full temperament profile is declined: it lies outside this monograph's subject and belongs to Nozomi's own monograph |
| RS-15 Minor fixes | Addressed. Tier wording clarified in §1 (the front-matter string is unchanged by rule); MECH-07 count corrected; §10 timing tied to the Y2 Kansai result; state labels defined (§0.2) |

### 25.4 Changes not requested by a review

- State reassignments: 091, 097 and 116 to Y3_RETIRED_EXAM; 085 and 104 to GRADUATION (§2).
- OCC-015 now starts at V02/S04 P0311, where Yuuko bursts in.
- OCC-034, 044, 095, 101, 102, 103 and 027 are now verified by the integrator; 036, 052, 079, 090 and 091 in part (§22).
- §0.7 records that 「どっちも、やろ」 refers to the two genres the officers argued over, and that 「友達」 at 081 is her own immediate answer.
