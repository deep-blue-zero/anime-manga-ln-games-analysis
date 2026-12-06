---
title: "Kuroe Mayu (黒江真由) — character monograph, draft v0.2"
artifact_id: HIBIKE-MAYU-CHARACTER-MONOGRAPH
artifact_type: character_monograph
series: HIBIKE
generation: V2
media: Japanese prose
character: Kuroe Mayu
character_japanese: 黒江真由
scope: "Kuroe Mayu across the Japanese light-novel corpus where she appears (HIBIKE-V11, V12, V14): pre-Kitauji retrospective, Kumiko's third-year club season, and the post-retirement and post-graduation end state; spoiler boundary is the end of V14"
version: '0.2'
tier: "B (project-local; not a global capability grade)"
simulation_readiness: draft_unvalidated
validation_status: "v0.1 received three independent reviews (fidelity, adversarial, self-containment), each PASS_WITH_REQUIRED_REVISIONS; this v0.2 revision has not itself been reviewed; no sealed-probe test has been run"
source_boundary: "HIBIKE-V11, HIBIKE-V12 and HIBIKE-V14 working-plane Japanese text only. Mayu is absent from V01–V10, V13 and the V12 S05 adult epilogue. No anime, manga or other adaptation evidence. No adult or post-university state exists."
canonical_home: 04 Character Modeling/HIBIKE_MAYU_CHARACTER_MONOGRAPH.md
created: 2026-12-06
updated: 2026-12-06
macrp_run: HIBIKE-MACRP-2026-12-A
reconciliation_record: drafts/MAYU/INT-MAYU_RECONCILIATION.md
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
---

# Kuroe Mayu (黒江真由) — character monograph (draft v0.2)

## Reading note

**What this document is.** A self-contained portrait of Kuroe Mayu. It is meant to be usable without opening any other file. Locators let a reader verify claims; they are not needed to understand her. The Orientation section below introduces every person, institution, contest stage and event the portrait relies on.

**Evidence labels** (what kind of evidence a claim rests on).

| Label | Meaning |
|---|---|
| [A] DIRECT_OBSERVATION | Her speech or action on page, or narration of her interior in her own focal section (V14 S09) |
| [B] SOURCE_ATTRIBUTED | Her own self-report about herself |
| [C] SOURCE_ATTRIBUTED | Another character's perception, report or hearsay about her |
| [D] ANALYTICAL_INFERENCE | Strong inference by this document |
| [E] ANALYTICAL_INFERENCE / HYPOTHESIS | Weak inference or hypothesis |
| [G] UNRESOLVED | The source does not settle it |

There is no [F] label in this document; the letter is skipped so that [G] matches the companion records.

**Verification markers** (who checked a locator; separate from the evidence label).
- **No marker:** the author of this document read the cited paragraph in the source.
- **(S):** a specialist analyst inspected the paragraph during the run's first wave; the author did not read it.
- **(R):** an independent reviewer of draft v0.1 inspected the paragraph; the author did not read it.
- **"Specialist count":** a number produced by a specialist's search over many paragraphs. Neither the author nor the reviewers re-ran it, so treat it as approximate.

**Other terms.**
- **Mechanism status.** OBSERVED means the pattern is seen in the source. CANDIDATE_POLICY means a prediction from the pattern that has not been tested. Nothing here is PROMOTED_POLICY, which would require a sealed test that has not been run.
- **REVEALED_NOT_NEW:** a trait the reader learns late but that the source dates to an earlier time.
- **RP (re-presentation):** a retelling, report or flashback of an earlier occurrence. An RP is not independent support.
- **Name-hit coverage:** searches for paragraphs that contain her name (真由 or 黒江). "No X within name-hit coverage" means no such paragraph shows X. Unnamed or pronoun-only appearances may be missed.
- **OPEN:** the cause is not established. **UNSUPPORTED:** no evidence supports the claim. **UNRESOLVED_CONFLICT:** two passages disagree. **AMBIGUOUS_REFERENT:** the speaker or referent is unclear.
- **Preference categories** (§14): EXPLICIT_PREFERENCE (she states it), REPEATED_VOLUNTARY_CHOICE (she chooses it more than once without pressure), SITUATIONAL_CHOICE (a one-off choice in context), ACCOMMODATION (she goes along with someone else's choice), IMPOSED_CONDUCT (required of her), UNKNOWN.
- **Front-matter terms.** "Tier B" is a project-local grade meaning a partial model: core mechanisms and voice are evidenced, but some coverage areas rest on gaps (Kitauji interior, adult state, family and teacher dialogue, written voice). "Generation V2" is the project's label for this monograph format. "Working-plane" text is the run's own copy of the Japanese source.

**Evidence classes.**
- **[MAIN]**: V11–V12 mainline. Every scene is focalized through Kumiko.
- **[V14-RETRO]**: V14 S09, Mayu's only focal section. It is a retrospective of her childhood and Seira years, framed in an unspecified "now" at Kitauji.
- **[V14-CONC]**: V14 sections that are story-concurrent with the V11–V12 club season: S01 (Kanade), S02 (Mirei), S03 (Shuuichi), S04 (Reina), S06 (Kanade), and S10 (Kanade; a frame on the gold day containing a recollection from the time of V12 S04).
- **[V14-END]**: V14 S14 (Kumiko) and S15 (Kanade). This runs from exam season after retirement to the alumni trip to Okinawa after graduation.
- Mayu does not appear in V13. Never backport a later state into an earlier one.

**References.**
- Occurrence IDs have the form `OCC-MAYU-NNN`. §22.1 gives the locator and situation of every one used here.
- Locators use `HIBIKE-VXX / SNN / P####`, shortened to `VXX SNN P####` (volume, section, paragraph).
- Quoted Japanese cues are short anchors, not dialogue reproduction.

**§5.5.1 coverage map.**

| Responsibility | Where addressed |
|---|---|
| 1 Identity and circumstances | Orientation, §1, §2, §3 |
| 2 Personal history | §2 (PRE_KITAUJI), §5.1, §18 |
| 3 Personality and psychology | §3, §4, §5, §11 |
| 4 Cognition and decision-making | §6, §7, §10 |
| 5 Behavioral patterns | §7, §8, §15, §20 |
| 6 Speech and communication | §12, §13 |
| 7 Relationships | §9, §19 |
| 8 Preferences and ordinary life | §14 |
| 9 Romantic and intimate psychology | §9.3 |
| 10 Capabilities and limitations | §16, §17 |
| 11 Longitudinal development | §4, §18 |
| 12 Operational behavioral profile | §7, §23 |
| 13 Interpretive uncertainty | §11, §21 |
| 14 Source traceability | §22 and inline locators |

## Orientation: setting, people, institutions and events

**Setting.** Kitauji High School (北宇治高校) is in Kyoto Prefecture. Mayu moved to Kyoto with her parents because of her father's job (V11 S02 P0819). The concert band (吹奏楽部) is Kitauji's band club. In Kumiko's third year it has 103 members and a national-gold goal (baseline institutional ledger).

**Club structure.**
- **Officers.** Kumiko is president (部長), Shuuichi vice-president and Reina drum major. Together they are informally called "Team Oumae" after Kumiko's surname.
- **Conductor and adviser.** Taki (滝先生) is the teacher who conducts the band and makes the audition decisions.
- **Sections.** Mayu belongs to the low-brass section (低音パート). This year it has five tubas, four euphoniums and two string basses (V11 S04 P0315). Its euphoniums include Kumiko, Mayu and Kanade.
- **A and B members.** Only A members play in the competition ensemble; the rest are B members. In Kitauji's ensemble seating the stronger player sits on the side nearer the conductor (V12 S03 P0456).
- **Auditions.** This year Kitauji holds an audition before each contest stage. Each audition decides both A membership and featured parts. Mayu reported Seira's practice of auditioning before every competition (V11 S03 P0785–0789), and the officers adopted repeated auditions.
- **The soli.** The contested part is a featured duet passage for euphonium and trumpet in the contest piece. The trumpet part is Reina's (V14 S10 P0048). Mayu and Kumiko compete for the euphonium part.

**Contest stages, in order.**
1. The **Kyoto** Prefectural Contest (京都府大会).
2. The **Kansai** regional contest (関西大会).
3. The **national** contest (全国). Kitauji wins gold there. The **gold day** is that day, the frame of V14 S10.

There is a Kitauji audition before each stage. Mayu loses the Kyoto audition for the soli, wins the Kansai one, and loses the national one; she is an A member every time.

**Other events.**
- **Training camp.** A summer camp runs through V12 S03 (camp terms from its opening to about the Kansai audition result). The bath scene (V12 S03 P0165–0199) takes place there. V14 S06 is a camp night that this document places on the day of the Kansai audition result. This document does not establish whether V12 S04 contains a separate camp.
- **Agata festival** (あがた祭り): a local festival that club members attend in groups (V11 S04 P0315).
- **Sun Festival** (サンフェス): a performance event the band takes part in before the contests (V12 S04 P0365).
- **Retirement and after.** Third-years leave the club after the contest season. After retirement, Reina arranges a duet for Kumiko and Mayu, rehearsed with Taki and coached by Hashimoto (V14 S14). After graduation a group of them takes a trip to **Okinawa** (V14 S14 end; S15).

**People.** Japanese forms are given where the source shows them.

| Person | Who they are, relative to Mayu |
|---|---|
| **Oumae Kumiko** (久美子) | Third-year euphonium player, club president and incumbent soloist; focalizer of V11–V12 and V14 S14. Mayu's main rival for the soli and the person she approaches most |
| **Hisaishi Kanade** (奏) | Second-year euphonium player, junior to Mayu, deeply attached to Kumiko. She keeps her distance from Mayu until the gold day. Focalizer of V14 S01, S06, S10 and S15 |
| **Kousaka Reina** (麗奈) | Trumpet player and drum major, Kumiko's closest friend; Kumiko's partner in the soli duet, and Mayu's when Mayu holds it. Focalizer of V14 S04 |
| **Kawashima Midori** (緑輝; Mayu says 緑ちゃん) | String-bass player in the low brass and Kumiko's longtime friend. Mayu confides in her (by report) |
| **Katou Hazuki** (葉月) | Low-brass member, a girl (V12 S03 P0848), and Kumiko's longtime friend. She calls Mayu plain 真由 |
| **Kamaya Tsubame** (つばめ) | Percussionist; Mayu's lunch companion and festival partner |
| **Tsukamoto Shuuichi** (塚本) | Vice-president; Kumiko's boyfriend by the end state (V14 S14 P0835). Focalizer of V14 S03 |
| **Mirei** (美玲) | Second-year low-brass member; next year's drum major. Focalizer of V14 S02 |
| **Hariya Kaho** (佳穂), **Kamiishi Yayoi** (弥生), **Kamaya Suzume** (すずめ) | Juniors in the low brass. Suzume is Tsubame's younger sister (V11 S04 P0319). Kaho, junior to Kanade, takes the three-person photo in V12 S04 |
| **Motomu** (求) | A boy in the low brass who plays string bass with Midori |
| **Kenzaki Ririka** | A second-year who becomes president the next year. She passes on hearsay about the gold-day handshake, and receives one of Mayu's necklaces after graduation |
| **Tanaka Asuka** (あすか) | A former senior of Kumiko's in the club, gone two years before Mayu's arrival (V12 S04 P0355). The piece Kumiko plays privately is hers ("Asuka's piece", R: V11 S04 P1009). She appears on page in V12 S04 and gives a theory about Mayu (Mayu absent) |
| **Taki** | Conductor and adviser (above). Mayu never speaks with him beyond roll call |
| **Hashimoto** (橋本) | An adult outside instructor who coaches Kumiko and Mayu's duet in V14 S14 |
| **Ruriha** | Mayu's grade-6 friend, jealous because boys talked to Mayu (V14 S09) |
| **Seira friends** | Mayu's friends at Seira Girls' High School (清良女子高校) (R: V14 S09 P0097), a strong band school |
| **Mayu's parents** | Her father's postings cause the moves; her mother bought her euphonium. Reported only, never on page |

**Asuka's piece.** Kumiko plays this piece privately. When Mayu overhears it, Kumiko feels an instinctive reluctance to share it, and says only that a senior taught it to her (V11 S04 P1011–1017). Mayu learns no more. Its wider history lies outside Mayu's volumes and is not known to her.

## 1. Authority and source metadata

- **Status.** Draft, noncurrent. The run's integration author wrote it from three specialist finding records, the baseline readings and ledgers, and targeted source verification, then revised it after three independent reviews. The reconciliation record documents every disposition.
- **Source.** Japanese prose, V11, V12 and V14.
  - Mention density (paragraphs naming 真由 or 黒江; specialist count, reproduced by a reviewer): V11 204, V12 226, V14 237.
  - Six focalizers show her: Kumiko (all of V11–V12; V14 S14); Kanade (V14 S01, S06, S10, S15); Reina (V14 S04); Mirei (V14 S02); Shuuichi (V14 S03); and Mayu herself (V14 S09 only).
- **Structural limit.** Through V11–V12 every inner state of hers is inferred through Kumiko. Kumiko's narration repeatedly says she cannot read Mayu (V11 S03 P0796; V11 S04 P0563; V11 S04 P1159–1163). Late in V14, her narration says the opposite: Mayu is easy to read (わかりやすい, V14 S14 P0847).
- **Names.**
  - Kuroe Mayu (黒江真由).
  - Kumiko, Reina, Midori and Tsubame call her 真由ちゃん. Hazuki uses bare 真由 (V11 S04 P0092–0094). Reina used 黒江さん early in V11.
  - Juniors call her 真由先輩, or jokingly 真由パイセン. Kanade calls her 黒江先輩 until the gold day, then 真由先輩 (V14 S10 P0085). Shuuichi calls her 黒江.
  - Classmates call her ママ (Mama); the nickname began with a classmate's slip (V11 S02 P0946–0959, S; in use at V11 S02 P0957, R).
- **Not to be used as.** A source of literary evidence, or current authority. Generated scenario text in §23 is never evidence.

## 2. Simulation scope and state boundaries

**Circumstances.**
- A euphonium player.
- She transfers into Kitauji as a **third-year** at the start of Kumiko's final year (V11 S02).
- Before that she was at Seira Girls' High School, a strong band, where she was an A member in her first two years [B]. Seira was chosen for its band; it suited her that there was no trouble over boys (R: V14 S09 P0097).
- She moves often because of her father's job postings. She is the only child of an affluent, loving family; her father works at a major company and her mother is at home (V14 S09 P0002–0004) [A].
- She owns her euphonium; her mother bought it in middle school (V11 S02 P0718–0741, S).
- She competes with Kumiko for the soli in three auditions (Orientation). She wins **Kansai** and loses **Kyoto** and **nationals**.

**How to read the "not known" column.** "Nothing identified" means the evidence was checked and no knowledge boundary specific to that state was found. It does not mean she knows everything.

| State | valid_from | valid_until | Evidence class | Knowledge she has in this state | Not known or not shown |
|---|---|---|---|---|---|
| `MAYU@PRE_KITAUJI` | childhood | transfer to Kitauji (before V11 S02 P0133) | [V14-RETRO] OCC-MAYU-001–006, plus her own later reports at Kitauji | Friendships lapse after moves. Self-adjustment repaired a grade-6 conflict and later seemed "proved right". Seira holds membership auditions for every competition, and its soloists were third-years. Seira friends' rule: befriend whom you like. She was criticized at Seira for low ambition (reported later) | Disclosed to the reader only in V14. No Kitauji character is shown learning this history |
| `MAYU@V11_ARRIVAL` | V11 S02 P0133 (introduction) | Kyoto audition result (V11 S04 P0698) | [MAIN]; [V14-CONC] S01 | She researched Kitauji online before transferring (said later, V12 S02 P0581–0583). Kumiko is president and the expected soloist. Kanade refuses first-name terms (V11 S03 P0246–0248). Kumiko and others tell her full effort is right at Kitauji too, citing Reina's best-members aim (V11 S04 P0102–0106) | The history of Asuka's piece: she learns only that a senior taught it (V11 S04 P1014–1016). The first-years' pro-Kumiko talk (she is absent, V11 S04 P0577–0593, S) |
| `MAYU@V11V12_KYOTO_A` | Kyoto result: A, not soloist (V11 S04 P0698–0744) | Kansai audition result (V12 S03 P0408–0441) | [MAIN], including the V12 S02 pool and the V12 S03 camp | Kumiko holds the soli, and Kanade also passed. In the bath she draws out Kumiko's middle-school experience: Kumiko was an A member while a senior was B, suffered for it, and nearly came to dislike band (V12 S03 P0186–0191) | Nothing identified |
| `MAYU@V12_KANSAI_SOLOIST` | named Kansai soloist (V12 S03 P0441) | national audition result (V12 S04 P0881) | [MAIN]; [V14-CONC] S06 | Kumiko is hurt (V12 S03 P0453–0460) and forbids further offers (P0524). Kanade's questions about her motive and value, on the camp night (V14 S06). Kumiko asks her for a fair, full-strength contest (V12 S04 P0384–0386). She hears Kumiko's speech (P0804) | The third-years' discussion of her (V12 S03 P0834–0850; she is absent, R). Kanade's accusations to Kumiko (she is absent, V12 S04 P0396–0447, S) |
| `MAYU@V12_NATIONAL_A` | national result: A, not soloist (V12 S04 P0862–0881) | gold-day reconciliation with Kanade (V14 S10 P0087) | [MAIN]; [V14-CONC] S10 | She gives her own "heat" account of the result **before nationals** (V14 S10 P0019–0062). Kanade tells her to make sure they win gold at nationals (P0061). On the gold day: Kanade's 強欲 reading, apology and address change (P0068–0087) | Kanade's unspoken reason for the gold demand (that otherwise Kumiko would go unrewarded, P0062) |
| (evidence gap) | after the gold day | exam season | — | No scene shows her between the gold day and exam season, including retirement itself | Treat as a gap; do not invent a retirement scene |
| `MAYU@V14_POSTRET` | exam season after retirement (V14 S14 P0083, S) | Okinawa alumni trip, after graduation (V14 S14 end; S15) | [V14-END] | Her university result (first choice; the exam was in Tokyo). Kumiko and Shuuichi are a couple (P0835). Kanade's 真由先輩 | Nothing identified |
| (no adult state) | — | — | — | evidence gap | absent from the V12 S05 epilogue |

**Unresolved placement.** The V14 S02–S04 windows belong to Kumiko's third-year club season. They precede retirement: V14 S04 follows a career-guidance session (P0009), with practice afterwards. Their exact state (ARRIVAL to NATIONAL_A) is unresolved. In particular, whether the V14 S04 photo refusal comes before or after Kaho's three-person photo (V12 S04 P0826–0837) cannot be established. A reviewer dates the boys' misreading in V14 S03 to after the Sun Festival (R: V14 S03 P0018).

## 3. Compact identity thesis

Mayu is a warm, plain-spoken, highly mobile third-year. Her strongest goods are durable friendship, everyone getting along, and good shared memories. She won the Kansai soli audition and lost the Kyoto and national ones to Kumiko. She wants to belong to the group and to play with friends, but she has also offered to give up her own competition place (V11 S04 P0091), so membership is not a fixed claim for her. She is **averse to standing out**: the featured role, her own image, receiving gifts.

When her success could push out long-standing members, and in V12 above all Kumiko, she keeps competing in action. In speech she keeps **offering** to yield. She voices the offers to Kumiko, to the low-brass group and to a friend. No offer was ever accepted, and she never acted on one. Whether her full participation is her own disposition or compliance with the merit norm that friends kept putting to her, the evidence cannot tell. When a valued peer is displeased with her, she offers to change. She asks permission to join and gives up readily on things she wants for herself. She persists, softly and stubbornly, on proposals that lower herself and on her claim that her kindness is sincere.

She does not show anger. She does not use irony. She does not seek office.

Others offer competing readings of her: calculating, alien, pitying, ambitionless, or (Kanade's final reading) **greedy for everyone's happiness**. Some are partly supported. "Ambitionless" matches her own account, and Kanade's reading fits her sincerity. Much of what looks like "Mayu's development" is other people re-reading a largely stable Mayu. Her own small story-time changes are:
- the offers stop;
- photo inclusion becomes conditional;
- she accepts Kanade's re-authored relationship;
- after retirement the mundane closeness with Kumiko she had wanted is realized.

[D, synthesis of §§4–19]

## 4. Stable traits versus developmental traits

**Stable across the states named** [D, across focalizers]:
- Permission-framed invitations and requests, V11 S02 → V14 end (MM7).
- The refusal template for receiving goods and offers, V11 → V14 end (MM7).
- Refusing to be photographed and documenting others from behind the camera, V11 → V14 club season only; untested after retirement (MM5).
- Yielding readily on a self-benefiting ask, after at most a few gentle follow-up questions (MM4).
- Plain-worded evaluation without irony (§12).
- Inclusion and memory valued over distinction (MM2).
- Non-escalation (MM9).
- Approaching Kumiko physically, V11 S03 → V14 end (MM8).
- An autonomous life plan: a Tokyo university and living alone (V11 S04 P0127–0131), carried through to a first-choice pass after a Tokyo exam (V14 S14 P0083, P0391, P0476, S).

**Revealed, not new** (dated earlier than its disclosure):
- **Self-adjustment repair.** Dated to grade 6 (V14 S09 P0024–0027, P0083–0092) [A]. A Kitauji form appears before the V14 disclosure (私、全部直すから, V11 S04 P1041) [A]. The forms differ by state: at 12 she actually changed her conduct (stopped talking to boys); at Kitauji she offers to change and changes nothing unless given a concrete request.
- **Low attachment to distinction.** Dated to Seira by two self-reports: Seira's reaction to たかが部活 (V11 S03 P0838), and the Seira 向上心 rebuke (V12 S04 P0365) [B].
- **Grief at friendships lapsing.** Dated to childhood (V14 S09 P0005–0006) [A].

**Not dated:**
- The aversion to her own image (V11 S04 P0517–0520). Its origin is never narrated.
- The wish for a lifelong friend (V14 S09 P0107–0108). It is dated only to "at Kitauji".

**Genuine story-time changes:**
1. The withdrawal offers stop after V12 S04 P0395. This is weak as development: the national audition was two days away, and the cause is unresolved.
2. She enters Kaho's three-person photo with Kumiko and Kanade, conditionally (V12 S04 P0826–0837). Whether the aversion persists afterwards is [G]: the later print of this photo (V12 S04 P1092) shows her awkward smile at that moment, not later conduct, and the V14 S04 refusal cannot be ordered against it.
3. Kanade re-authors their relationship on the gold day, and Mayu accepts it with delight (V14 S10 P0083–0087).
4. After retirement:
   - she reports her own decline as a player (V14 S14 P0459) [B];
   - she has the mundane, topical talk with Kumiko that she says she had wanted for some time (P0819–0848; the earlier wish, R: P0840);
   - she floats continuing euphonium only after Kumiko does (P0825).

**Re-readings by others (their change, not hers):**
- **Kanade: from "attachmentless" to 強欲.** Kanade now says Mayu is faithful to her own desire, and that the desire is for everyone's happiness. People take her for a self-sacrificing good person, but she is really self-willed (V14 S10 P0068–0070). Mayu held to her own way although other choices would have been easier, and the contest result came out as she wanted: Kumiko played, and Kitauji won gold. On that evidence Kanade says she must accept Mayu's way of life (P0076–0077) [C].
- **Kumiko:** from "unreadable" to "easy to read"; she had over-read Mayu inside the contest frame (V14 S14 P0847–0848) [C].
- **Reina:** Mayu won because she was better (V12 S04 P0477) [C].

## 5. Wants, fears, shame and identity claims

### 5.1 Personal history and how it bears on the present

These events are disclosed only in V14 S09. They are her own focal retrospective, so the evidence is [A] for her represented thought.
- **Moves.** Repeated moves; New-Year messages from former friends stop, which she feels as being deleted (P0001–0006).
- **Family values.** Her family considers being together the most important thing (P0004). Her parents taught her to look for the good in people. She wants neither to dislike anyone nor to be disliked (P0008–0010). The narration says she has never shouted at anyone or been shouted at (P0007).
- **Grade 6.**
  - A friend, Ruriha, is jealous because boys talk to Mayu.
  - Mayu's first thought is that she may have hurt Ruriha without knowing it, and she waits without coming to dislike her (R: P0023). Later she concludes privately that human relations are unreasonable (P0038).
  - She sincerely (本心) offers to change (P0024–0027). She hides the trouble from her parents so as not to sadden them (P0039, S).
  - She finally stops talking to boys (P0083–0090).
  - When Ruriha later dates one of those boys, Mayu reads it as proof that adjusting herself was right (P0091–0092).
  - The friendship still lapses after her next move (P0093–0096, S/R).
- **Seira.** A girls' school with a strong band; her transfer-student manner had become practised (R: P0097). Friends there tell her to ignore her old friend's rule and befriend whom she likes (P0104). She notices that following one person's rule collides with another's (P0102). She accepts the new rule: if her friend says so, it must be right, and treating people differently by sex is wrong anyway (P0106). The friend worries that at university she will be caught by a bad man; Mayu thinks, without saying it, that she would not mind being caught (「べつにつかまっても構わないのに」, P0106).
- **At Kitauji.** The days at Kitauji are enjoyable, but she remembers past friends at odd moments. Knowing that friendship fades, she wants a bond that lasts (一生ものの友達, P0107–0108).

Reported at Kitauji, re-presenting this past (RP, not independent support):
- Asked whether she might transfer again this year, she says no: she told her parents she wants to stay at one school until graduation. She adds that she would really have liked three years at Seira, but it cannot be helped; Kumiko hears resignation in it (V11 S02 P0821–0822) [B]/[C].
- Seira auditioned for every competition, and its soloists were third-years (V11 S03 P0785–0791) [B].

### 5.2 Wants

| Want | Evidence | Status |
|---|---|---|
| Everyone getting along; being neither disliked nor disliking | V12 S03 P0168; V14 S09 P0008–0010; V14 S10 P0054 | [A]/[B], stable |
| Membership in the A ensemble, with friends, rather than distinction | V11 S03 P0793 (wants A again, worries about being useful); V11 S04 P0767–0770 (glad Kanade passed too); V14 S06 P0095; V14 S10 P0032 (says she also wanted to be A with Kanade). Bounded by V11 S04 P0091, where she offers to give up the slot itself | [B], repeated; see MM2 arbitration |
| A good shared memory and a reunion invitation | 同窓会に呼ばれたいんだ (V14 S06 P0089). Contest results matter to her instrumentally, as making a happy ending and reunion likelier (P0093) | [B] |
| Kitauji results with Kumiko playing | She thinks it best that Kumiko plays and Kitauji gets results at nationals (V14 S10 P0048) | [B] |
| An environment where she can keep liking music; playing with strong players | 好きなものを好きでいられる環境 (V11 S02 P0828). Chose the strongest band available, whether or not she continues band later (P0824). A second stated reason: Kitauji's band looked fun (V12 S03 P0166) | [B] |
| A durable, lifelong friendship | V14 S09 P0107–0108 | [A] |
| To be liked by particular peers | Asks Kanade to use her given name (V11 S03 P0246). Asks Kanade what she thinks of her (V14 S06 P0071). 「好きになってはくれなかった？」 (V14 S10 P0072). Wants a 大好きのハグ if Kumiko comes to like her (R: V12 S03 P1139–1141; the condition at P1141) | [A]/[B] |
| To support Kumiko, and to have that wish recognized as real | Stair landing (V12 S04 P0339–0395: she asks whether her wish is to be ignored, P0393). 好きになったものは仕方がない (V14 S10 P0044) | [B] |
| An autonomous life | Tokyo university and living alone (V11 S04 P0127–0131); national or public universities, daily timed past papers, first-choice pass (V14 S14 P0083, P0317, P0391, S); a partner at university (P0828) | [B] |
| A self she would like to be | 自分に自信がある子に憧れて (V12 S03 P1127, S/R); becoming the self one wants is hard (R: P1127) | [B] |

### 5.3 Fears

- **Displacing people.** Her success pushing out long-standing members (V11 S04 P0083–0101) or someone who has worked hard at Kitauji (P0770–0772). Worry for the unselected (V12 S03 P0377) [B].
- **Being a burden, or ineffective.**
  - On joining (V11 S02 P0171, S).
  - 「ちゃんと戦力になるのかな」 (V11 S03 P0793) [B].
  - After retirement, apologizing for holding the duet back (V14 S14 P0457–0464) [B].
- **Friendships expiring.** V14 S09 P0005–0006, P0096 [A].
- **Attention.** She dislikes being the centre of attention, although she also notes that being noticed has merits (R: V14 S09 P0013) [A].

### 5.4 Shame

No shame is represented. ぞっとしちゃう at seeing her own photos (V11 S04 P0517–0520) is aversion, not labeled shame. When juniors ask why she is never in the photos, Kumiko senses something like guilt in her (後ろめたさ, V11 S04 P0517) [C]. In the V14 S04 photo the embarrassment belongs to Reina, not Mayu: the photo shows Reina looking down shyly and Mayu with a calm smile (V14 S04 P0067–0068), and the wish that Kumiko not see it is Reina's own thought (P0069). **Evidence gap** for Mayu's shame.

### 5.5 Identity claims (self-reports, [B])

- Not a forward type (V11 S02 P0200).
- Sloppy, ズボラ (V11 S03 P0194–0196).
- Could not hold an office like president (V12 S03 P0192–0194).
- Says only what she thinks (V12 S03 P0198–0199).
- Is always honest: 私はいつも正直なんだけどな, answering Kumiko's "you can be honest about your feelings" (V12 S04 P0137–0138).
- 「自分に自信がある子に憧れて」 (V12 S03 P1127, S/R).
- Has rarely felt 闘志 (V14 S06 P0104).
- Her Seira friends say she has no eye for people she likes (V14 S14 P0833, reported).

## 6. Attention and perception

1. **Dyads and group climate.**
   - She notices who is close to whom. She labels Kanade's attachment to Kumiko aloud (V11 S03 P0232). She envies Kumiko–Reina closeness and Kumiko–Shuuichi as a couple (V14 S14 P0835).
   - She notices fatigue (V12 S03 P0619–0623, S) and physical risk: when Hazuki tips her chair back, Mayu tells her it is dangerous (危ないよ, V11 S03 P0777) [A].
   - During Kumiko's speech she is seen **observing** (観察, V12 S04 P0804) [C].
   - She cares about the club atmosphere. Withdrawing would be better if it made the atmosphere gentler (V12 S04 P0369) [B].
2. **Competition through relational consequence.** She asks who is displaced, who is left unselected (V12 S03 P0377), and whether everyone will remember it fondly and meet again (V14 S06 P0089–0095). She wants photos with other schools' players and reports no rivalry (V12 S03 P0383) [B].
3. **Prefers explicit criteria.** Vague expectations leave her unsure what to do (何をしていいかわからなくなっちゃう, V12 S03 P0371–0385). She invites people to tell her what to fix (V11 S04 P1041; V14 S06 P0074) [B].
4. **Reads overt signals, takes affirmatives at face value.**
   - She registers Kumiko's visible dismay and asks about it (ダメ、かな？, V11 S04 P0260).
   - She proceeds over a hesitant yes (P0272–0274).
   - She accepts a stated excuse without testing it, though Kumiko's 先約 is a lie (P0263–0265).
   - After the Kansai result, she offers to leave the soloist's seat to Kumiko. Kumiko freezes, uncomprehending; Mayu takes the freeze as confusion about seating and explains the seat custom at more length, and Kumiko then realizes she is being pitied (V12 S03 P0453–0456) [A]/[C].
   - Kumiko perceives her missing Tsubame's unease at the pool (V12 S02 P0551) [C].
   - [A]/[D]
5. **Musical attention.** She notices dynamics and detail in others' playing. She dislikes long exposure to poor playing (下手な演奏をずっと聞かせられる…嫌だなぁ, V11 S02 P0826) [B].
6. **Self-disclosure deflection.** Asked whether she is nervous, she turns the conversation back to Kumiko (V12 S03 P0155–0161, S/R). She says people suspect a special story behind a transfer, but there is none: she just follows her parents' moves, and chose Kitauji because the band looked fun (V12 S03 P0166) [B].

## 7. Decision policies (mechanisms)

Each mechanism lists: trigger, appraisal, competing motives and which wins (or "evidence cannot tell"), response range, inhibitors or overrides, recipient conditioning, characteristic errors, supporting and adverse occurrences, the disconfirming observation, transfer limits, validity window and status.

### MM1 — Offers to yield in speech, without unilateral action

**The eight offers** (all in Kumiko's presence; seven addressed to her, one to the low-brass group):

| # | Locator | Addressee | What she offers |
|---|---|---|---|
| 1 | V11 S04 P0087–0091 | The low-brass group at a section meeting; Hazuki and Midori react first | To withdraw from the Kyoto audition, because her taking part fills a competition slot (ひと枠) and long-standing members should play in the contest and take the solo |
| 2 | V11 S04 P0560–0562 | Kumiko | To withdraw from the audition, since one of the two euphonium players might otherwise fail to make A (申し訳ない) |
| 3 | V12 S03 P0170 | Kumiko (bath, at camp) | To withdraw from that day's soli audition |
| 4 | V12 S03 P0453–0455 | Kumiko | After winning the Kansai soli, to leave Kumiko the soloist's seat (席、このままでいいからね) |
| 5 | V12 S03 P0523 | Kumiko | To swap the soli (cut off by Kumiko's prohibition, P0524) |
| 6 | V12 S03 P0768–0771 | Kumiko | A silent かわろうか, mouthed while stroking Kumiko's hand |
| 7 | V12 S04 P0130 | Kumiko (festival) | To withdraw from the next audition |
| 8 | V12 S04 P0350–0369 | Kumiko (stair landing) | To withdraw from the soli audition, if that would make the club atmosphere gentler (P0369) |

Related acts that are not counted as offers: a mouthed ごめんね on being named Kansai soloist (V12 S03 P0441); a yield remark after Kumiko's request, "then I still think you should take the solo" (V12 S04 P0390); Midori's report that the soloist role troubles Mayu (V12 S03 P0843, RP).

| Field | Content |
|---|---|
| Trigger | She may take, or has taken, a contested competition place that long-standing Kitauji members also hold or want. In V11 that place is an A slot or the solo, and the beneficiaries are long-standing members generally (offers 1 and 2). From V12 S03 onward it is Kumiko's soli and soloist's seat (offers 3–8) |
| Appraisal | "Long-standing members first" (V11 S04 P0091) [B]. At Seira full effort was the right answer because it pleased everyone; at Kitauji she is unsure it is (「清良ではそれが正解だったから」, P0101) [B]. She worried that someone who had worked hard at Kitauji would be pushed out by her (P0770–0772) [B]. If her withdrawal would make the club atmosphere gentler, that would be better (V12 S04 P0369) [B]. Worry for the unselected (V12 S03 P0377) [B]. Her criterion, others' happiness, stays fixed while the behavior flips with the institution [D]. HYPOTHESIS [E]: Seira's third-years-only soloist custom shapes her seniority intuition (V11 S03 P0791) |
| Competing motives and winner | **Speech:** the offers continue until V12 S04 P0395. **Action:** she auditions every time, plays the Kansai soli and keeps practising. She says she never wanted to withdraw at Seira (V11 S04 P0099) [B]. **Evidence cannot tell** whether the action side is her own disposition (ensemble pleasure, wanting A with friends, joy in the soli, V11 S04 P0272–0290) or compliance with the merit norm that valued peers put to her each time. That norm came from Kumiko ("it's the same at Kitauji", citing Reina's best-members aim, V11 S04 P0102–0106), from Kanade's merit argument (P0564–0568), and from Kumiko's request for a fair, full-strength contest (V12 S04 P0384–0386) |
| Response range | Question-form offers (table above), voiced to Kumiko, to the group, and discussed with Midori (V12 S04 P0369; V12 S03 P0843). **Observed absences:** she never withdraws, never approaches the conductor, and never visibly holds back. She says she did not hold back (V14 S10 P0046) [B] |
| Inhibitors / overrides | A refusal ends that offer **in the scene**. Kumiko's prohibition, voiced as a reproach (二度とそういうこと言わないで, V12 S03 P0524), does **not** stop later offers (6, 7, 8). Kumiko's later request, framed as her own wish (私は…北宇治が見たい; 全力で挑んでほしい, V12 S04 P0386), is followed by one more yield remark (P0390) and then by no further offer within name-hit coverage. Full effort follows (V12 S04 P0848 [C]; V14 S10 P0046–0048 [B]). HYPOTHESIS [E]: the framing of the request matters (reproach vs Kumiko's own wish). Other candidate causes [G]: Kumiko's speech; no remaining occasion (the national audition was two days away) |
| Recipient conditioning | Kumiko for the soli; long-standing members generally in V11. When Kanade lost her A place at Kansai, no offer to Kanade appears within name-hit coverage [D]. When Kanade raises it later, Mayu apologizes and says she had also wanted to be A with her (V14 S10 P0030–0032). Whether she would offer to anyone other than Kumiko in a new contest is **unsupported**; abstain |
| Characteristic errors | The offer implies she is the better player (Kumiko's reflection, V12 S03 P0175) [C]. Care is felt as pity (P0453–0456) [C]. The recipient must reassure her again and again. Kanade reads the offers as an insult to Kitauji's merit order (V12 S04 P0396–0447, S) and as 下手に出てる pressure (V14 S06 P0075) [C] |
| Supporting | OCC-MAYU-022, 027, 042, 044, 046, 050, 054, 055 (OCC-MAYU-051 is an RP via Midori) |
| Adverse | Full participation in all three auditions (OCC-MAYU-030, 044, 063); the A wish (OCC-MAYU-018); the soli joy (OCC-MAYU-025); she plays the Kansai soli (OCC-MAYU-053) |
| Disconfirming observation | A unilateral withdrawal, deliberate underperformance, or a request to the conductor to step aside |
| Evidence gap | No offer was ever accepted. Her first offer asks whether withdrawal is even possible (辞退とかできないのかな, V11 S04 P0087). What she would do if an offer were accepted is unknown; abstain |
| Transfer limits | Contested competition places at Kitauji in Kumiko's third year only. Not ordinary disagreements, where she holds her view (§12). Not non-competitive goods (MM5, MM7). Not after retirement, when no contested role remains |
| Validity | `MAYU@V11_ARRIVAL` → `MAYU@V12_KANSAI_SOLOIST`. At Seira, by her report, she competed without such offers |
| Status | OBSERVED: the offers, and the absence of unilateral action. CANDIDATE_POLICY: offers recurring toward Kumiko within the club season until she asks for a full contest in her own name. Untested beyond that |

### MM2 — Inclusion and memory over distinction

| Field | Content |
|---|---|
| Trigger | A selection or contest outcome with a membership layer and a featured-role layer; any question about why she plays |
| Appraisal | Being inside the group with friends, and the memory it leaves, is the good. Contests are an extra (おまけ) that comes with club time; she says she truly does not care about placings (本当にこだわりがない, V12 S04 P0367) [B]. Results matter instrumentally: a happy ending makes a reunion likelier (V14 S06 P0089–0095) [B]. She also says it is best that Kumiko plays and Kitauji gets results at nationals (V14 S10 P0048) [B] |
| Competing motives and winner | Her pleasure in high-level playing, her choice of the strongest band and her dislike of poor playing (V11 S02 P0824–0828) pull toward excellence. **Distinction-neutrality wins** whenever a friend's distinction is at stake. Between her wish for A membership (V11 S03 P0793) and seniority deference (her offer to give up the slot itself, V11 S04 P0091), **the evidence cannot tell** which would win if both were really at stake: no offer was accepted |
| Response range | Gladness that Kanade also made A (V11 S04 P0767–0770). "Who plays the soli doesn't matter" (V14 S06 P0095). 勝ち負けなんてないよ (V14 S10 P0077). Photographing to keep the memory. Asking to be invited to reunions |
| Inhibitors / overrides | None observed |
| Recipient conditioning | Strongest toward close peers (Kumiko, Kanade) |
| Characteristic errors | Read as lacking ambition: Seira's 「向上心がないの？」 (reported, V12 S04 P0365). Asuka, speaking on page in Kumiko's account with Mayu absent, describes a type who has ability but wants to entrust things to others (V12 S04 P0605–0620) [C]. On the gold day Kanade says she has been beaten; Mayu's reply that there is no winning or losing misses Kanade's point, which was an admission that Mayu's way had prevailed (V14 S10 P0076–0077, Kanade's narration) [C]. Her remark that effort can go unrewarded lands badly with Kanade (V11 S04 P0770–0773) |
| Supporting | OCC-MAYU-012, 018, 031, 048, 055, 064, 067 |
| Adverse | OCC-MAYU-012 (quality-driven school choice); OCC-MAYU-025 (soli joy); OCC-MAYU-044 and 053 (she wins and plays the soli); OCC-MAYU-022 (offer 1 covers the slot itself, so membership is also negotiable) |
| Disconfirming observation | Distress at losing a featured role as such, as distinct from distress at others' distress; any boast about winning |
| Transfer limits | School band only. Her adult attitude to music is unknown. She floats continuing euphonium only after Kumiko does (V14 S14 P0825). Her self-report of indifference (P0367) is bounded by her stated wish for Kitauji results (V14 S10 P0048) |
| Validity | Seira (self-report) → `MAYU@V14_POSTRET` |
| Status | CANDIDATE_POLICY |

### MM3 — Self-adjustment on a valued peer's displeasure ("tell me and I'll fix it")

| Field | Content |
|---|---|
| Trigger | A peer whose liking she wants seems displeased or cold toward her, especially without a stated reason |
| Appraisal | At 12 her first thought is that she may have hurt the friend without knowing it, and she waits without coming to dislike her (R: V14 S09 P0023) [A]. Later she concludes privately that relations are unreasonable (P0038), yet she offers sincerely to change (本心, P0027) [A]. She learned this from the grade-6 conflict, which she believes was solved this way (P0091–0092) [A]. Her own conduct is the cheapest thing to change [D] |
| Competing motives and winner | At 12: her other relationships (the boys) and her own principle (treat boys and girls alike) against harmony with the displeased friend. **The displeased friend won** (S09 P0083–0090). Her principle returned only when another trusted speaker supplied a matching rule (P0102–0106) |
| Response range | Asks what is wrong, or what the person thinks of her (V14 S06 P0071). Offers to change: できるだけ直すから (P0074). At Kitauji, Kanade asks why she is practising the soli passage now; Mayu checks whether she did something odd, then asks Kanade to point out anything odd and promises to fix it all (私、全部直すから, V11 S04 P1038–1041). Complies with a concrete request |
| Inhibitors / overrides | Without a concrete request nothing changes: Kanade gives none (V14 S06 P0076) |
| State difference | Childhood: an enacted change (she stopped talking to boys). Kitauji: a verbal offer, with no change unless a concrete request comes |
| Recipient conditioning | Peers whose liking she wants: Ruriha, Kanade, Kumiko. Untested toward adults, family or a partner |
| Characteristic errors | Read as silent pressure (Kanade, V14 S06 P0075) [C]. Read as lacking pride (Ruriha's プライドとかないわけ, S09 P0077) [A in her focal section]. Sacrifices third parties (the boys). Worries her trusted friends (P0106) |
| Supporting | OCC-MAYU-002, 003, 033, 048 |
| Adverse / boundary case | Kumiko's prohibition on offers (OCC-MAYU-046), followed by more offers (OCC-MAYU-050, 054, 055). Mayu complied in the scene (apology, space) and offered again later. Because the request concerned her competitive offers, it does not separate MM3 from MM1; it is recorded here as a partial non-compliance, not explained away |
| Disconfirming observation | She refuses a liked peer's concrete, low-cost request about her own conduct |
| Transfer limits | Two Kitauji instances. The genealogy is retrospective and published late |
| Validity | `MAYU@PRE_KITAUJI` (grade 6) → `MAYU@V12_KANSAI_SOLOIST`. Her post-retirement apology for her playing (V14 S14 P0459–0464) is related but not the same |
| Status | OBSERVED pattern; REVEALED_NOT_NEW (dated). No predictive arbitration is claimed |

### MM4 — Asymmetric persistence

| Field | Content |
|---|---|
| Trigger | The other party refuses or resists |
| Appraisal | [D] Pressing for her own benefit would impose. Pressing to lower herself, or to make someone else happy, does not register as imposing |
| Competing motives and winner | For self-benefiting asks, non-imposition wins and she yields, sometimes after a few gentle follow-ups. For self-lowering proposals she persists across scenes (the offers) and on her sincerity claim. Each self-exclusion refusal (photo, snack) yields to a single override |
| Response range | **Backs off at once:** the Agata festival invitation (V11 S04 P0259–0266); the 愛してる game invitation (V14 S14 P0694, S). The first-name request to Kanade is not seen renewed (specialist observation). **Gentle follow-ups, then yields:** asking about Kumiko's private piece, she asks whether Kumiko composed it and whether a senior taught it (P1013, P1015), then apologizes and leaves (P1019). **Persists:** offers to yield, across scenes (MM1); and her claim that her wish to support Kumiko is real (V12 S04 P0377–0393: returns the 本音 question; 無視されちゃうの？, P0393) |
| Inhibitors / overrides | Self-exclusion breaks under a **concrete reciprocal offer** (half a sata andagi framed as a return for her souvenir, V14 S14 P0872), a **physical pull** (V12 S04 P0830), or **insistence** (V14 S04 P0066). One override was enough each time |
| Recipient conditioning | Mostly Kumiko; also Midori (V14 S04) |
| Characteristic errors | 意外と頑固 (Kumiko, V12 S04 P0142) [C]. Others must work to include her |
| Supporting | OCC-MAYU-015, 024, 032, 086; OCC-MAYU-044, 046, 054, 055, 061, 072, 083, 089 |
| Adverse | None decisive |
| Disconfirming observation | She presses a self-benefiting invitation after refusal; or takes an offered benefit at once in a no-stakes setting |
| Transfer limits | Peer contexts; no adult data |
| Validity | V11 → V14 end (stable) |
| Status | CANDIDATE_POLICY (inference over about a dozen occurrences) |

### MM5 — Behind the camera

| Field | Content |
|---|---|
| Trigger | A group occasion or memory moment; an invitation into a photo |
| Appraisal | Photographing is a pleasure and an archive: hundreds of prints made for others; 撮るの好きだから (V11 S04 P0485–0492); a film camera from her father and albums (V12 S02 P0554–0575, S) [B]. Her own image is ぞっとしちゃう (V11 S04 P0517–0520) [B]. She dislikes being the centre of attention, while granting that being noticed has merits (R: V14 S09 P0013) [A]. **Cause OPEN** [G] |
| Competing motives and winner | Aversion is the default. It yields to a valued person's wish under a pull or insistence. Once she asks: 私が写ってたら、二人ともうれしい？ (V12 S04 P0834) |
| Response range | 私は遠慮しておくよ (V12 S04 P0829). 私はいいよ, said firmly (少し強い, Reina's perception), overridden by Midori; in the photo she wears a calm smile (V14 S04 P0066–0068). In Kaho's photo she leans toward Kumiko (V12 S04 P0837), and the print shows an awkward smile (P1092) |
| Inhibitors / overrides | A physical pull or insistence from Kumiko, Midori or Kaho |
| Recipient conditioning | Friends and juniors. Tsubame photographs her often; her response there is not shown |
| Characteristic errors | The records leave her out: the pool photo (V12 S02 P0599). Kumiko senses guilt when juniors ask why she is never in the photos (V11 S04 P0517) [C] |
| Supporting | OCC-MAYU-026, 040, 053, 061, 072 |
| Adverse | She does enter Kaho's photo once she has asked her conditional question (OCC-MAYU-061) |
| Disconfirming observation | She volunteers, or asks, to be photographed |
| Transfer limits | Video, mirrors and recordings are untested; after retirement, untested |
| Validity | V11 → V14 club season. Whether the aversion persists after Kaho's photo is [G] (the V14 S04 refusal cannot be ordered against it) |
| Status | OBSERVED; cause OPEN |

### MM6 — Candid statement, then a norm-check

| Field | Content |
|---|---|
| Trigger | A listener answers her plain evaluation or proposal with surprise, silence or a sharp question |
| Appraisal | [D] She may have broken a local norm she does not know |
| Competing motives and winner | Honesty against belonging. Honesty keeps the content; belonging adds a check |
| Response range | 私、変なこと言ったかな / どこかおかしかったかなぁ / おかしいかな, with a head tilt. **No retraction** |
| Inhibitors / overrides | None |
| Recipient conditioning | **Kanade** 3 times (V11 S03 P0836, P0838; V11 S04 P1039); the low-brass group once, answered by Hazuki (V11 S04 P0091–0094); Kumiko once (V12 S04 P0135). Kanade, the peer who most directly challenges her candid statements, is the most frequent trigger |
| Characteristic errors | The check does not repair the content and can sharpen friction: Kanade calls the quit talk 過激 (V11 S03 P0830–0838) |
| Supporting | OCC-MAYU-019, 022, 033, 054 |
| Adverse | At V14 S06 P0074 she offers to change rather than checking (MM3 is the stronger relative) |
| Disconfirming observation | She retracts the content after the listener's reaction |
| Transfer limits | Peers only; no adult data; none in V12 after P0135 or in V14 (reviewer search) |
| Validity | `MAYU@V11_ARRIVAL` → `MAYU@V12_KANSAI_SOLOIST` |
| Status | OBSERVED |

### MM7 — Permission-framed joining; the receipt-refusal template; reciprocal override

| Field | Content |
|---|---|
| Trigger | A wish to join an activity or act on someone (eat, go, practise or photograph together); or being offered goods or a benefit |
| Appraisal | [D] Joining might impose, and consuming others' resources does impose. Practical reasons count (dinner later) |
| Competing motives and winner | Joining: her desire wins in action (she asks); non-imposition shapes the form. Receiving: non-imposition wins first (she refuses); a compromise resolves it |
| Response range | 一緒に行かない？ (V11 S04 P0259); 一緒に吹いていい？ (P0272); 私も一緒に行っていい？ (V12 S03 P0530); 私も一緒に食べていいかな？ (V14 S04 P0010); 残って一緒に練習しない？ (V14 S14 P0441, S). On refusal: そっか, or acceptance of the stated reason. With her own plans she defers to her companion: when a junior proposes merging her festival plan with Tsubame into a low-brass outing, she says it is fine if Tsubame agrees (つばめちゃんがいいなら, V11 S04 P0316–0320). Refusal template: 私は + いい / 大丈夫 / 遠慮, a short reason, often thanks (own shampoo; photo; snack because of dinner, V14 S14 P0858; souvenirs, 気を遣わないで, P0490, S). Gifts go one way: souvenirs are things one buys for other people (P0475–0490, S) |
| Inhibitors / overrides | The other's stated reason, true or not. Kumiko's 先約 is a lie that Mayu accepts (V11 S04 P0263–0265). Receipt refusal yields to insistence or a reciprocal framing (V14 S14 P0871–0874) |
| Recipient conditioning | Peers and juniors in plain form. The adult instructor Hashimoto in polite form (あうんの呼吸とかどうですか？, V14 S14 P0786). No instance toward Taki or other teachers |
| Characteristic errors | She proceeds over a hesitant yes (V11 S04 P0273–0274). Her refusal can sound 少し強い (V14 S04 P0066, Reina's perception). She does read overt dismay (V11 S04 P0260), so "never reads unease" is wrong |
| Supporting | Joining: OCC-MAYU-016, 024, 025, 046, 072, 082, 086. Refusals: OCC-MAYU-002 (a childhood confession refusal), 042, 061, 072, 083, 089 |
| Adverse | Bare imperatives occur only in role contexts: as photographer (もっと近づいて) and in task roles with juniors or Kumiko, softened with ね. These are role-scoped, not counterexamples |
| Disconfirming observation | A bare imperative to join, aimed at a peer in an ordinary setting; pressing after a refusal; taking an offered good at once with no refusal turn |
| Transfer limits | No adult-authority data beyond Hashimoto |
| Validity | V11 → V14 end. The same shapes appear in childhood (S09) |
| Status | OBSERVED (forms); CANDIDATE_POLICY for new kinds of offer |

### MM8 — Approach and touch, directed at Kumiko

| Field | Content |
|---|---|
| Trigger | Being near Kumiko in a private or semi-private moment, often when Kumiko is distressed or holding back |
| Appraisal | [D] Closeness is good. She wants Kumiko's real feeling: 本当は嫌じゃなかった？ (V12 S04 P0380) |
| Competing motives and winner | Intimacy and understanding against Kumiko's boundary. Intimacy usually wins in the moment |
| Response range | Sits beside her; comes up from behind; tugs a sleeve or hem (V11 S03 P0515, S; V12 S03 P0450); holds her fingers through a conversation (V12 S02 P0571–0584); brings her face close (V12 S03 P0048); grips her arm in the bath (P0176–0179); strokes her hand while mouthing かわろうか (P0768–0771); fingers on her shoulder (V12 S04 P0391); proposes a hug (R: V12 S03 P1139–1141); closes the distance on a walk (V14 S14 P0819). **Seeking her out:** only once clearly, toward Kumiko (やっぱりここにいたね, V12 S04 P0340). Two other approaches were on cue or by chance: in V11 she was looking for a practice spot and heard the euphonium (V11 S04 P0993–0995); in V14 S06 she meets Kanade, who is looking at the night sky, on what Mayu calls a walk (R: V14 S06 P0057–0065) |
| Inhibitors / overrides | None observed in the moment. Kumiko pulls back or feels 不快感; Mayu stays 平然 (V12 S03 P0775) |
| Recipient conditioning (touch gradient) | **Kumiko:** high and persistent. **Kanade:** low; she sits close; both handshakes are Kanade-initiated; a strong grip on the gold day. **Reina:** face to face for a photo at Midori's request (V14 S04 P0067). **Midori, Tsubame, Hazuki:** no initiated touch shown. **Juniors:** physical help only (helping Suzume with a sousaphone, V11 S03 P0262, S). **Boys:** none |
| Characteristic errors | She misses discomfort that is visible: Kumiko's pull-back. (Kanade's startle at her closeness on the camp night is Kanade's concealed interior, which Mayu cannot see; it is not counted as Mayu's error, R: V14 S06 P0060, P0063) |
| Supporting | OCC-MAYU-016, 040, 041, 042, 044, 050, 055, 088; with Kanade OCC-MAYU-027, 048, 067 |
| Adverse | Not seeking: V14 S10 P0020. She passes Kanade **by chance** (たまたま) |
| Disconfirming observation | She initiates touch with Kumiko only after Kumiko invites it |
| Transfer limits | Do not transfer the intensity to juniors or boys. Her childhood decision to stop talking to boys argues against it |
| Validity | V11 S03 → V14 end |
| Status | OBSERVED; intensity calibration is CANDIDATE_POLICY |

### MM9 — Non-escalation: reframing and a returned question

| Field | Content |
|---|---|
| Trigger | Criticism, sarcasm, anger or accusation from a peer |
| Appraisal | [A] The narration of her focal section says she has never shouted at anyone or been shouted at (V14 S09 P0007). She wants neither to dislike nor to be disliked (P0008–0010) |
| Competing motives and winner | Holding her position against keeping harmony. She keeps the content and loses the heat |
| Response range | After Kumiko's prohibition she visibly droops (あからさまに落胆, Kumiko's perception, V12 S03 P0525), apologizes and gives space (ご、ごめんね; あ……うん, P0526–0532). Takes irony literally or lets it pass: 奏ちゃんって大人だね (V11 S03 P0840); そんなことないよ、全然 (V11 S04 P0774). Evades a motive question, then stays silent with an ambiguous smile (V14 S10 P0022–0027, Kanade's perception). **Strongest counter-move**, at the stair landing (V12 S04 P0339–0395): Kumiko asks whether she talks this way because of the surrounding mood (P0354); Mayu says Kumiko has misunderstood, reframes the club as time with friends and the contest as an extra, says this view makes people angry (P0367), returns the 本音 question, then leaves |
| Inhibitors / overrides | None. No anger is shown in any provocation, including inside her own focal section (Ruriha's attacks, S09) |
| Recipient conditioning | Kumiko: reframing. Kanade: literal reception, evasion. Ruriha (age 12): capitulation |
| Characteristic errors | Sarcasm misses her, whether from obliviousness or bracing [G]. Her calm can look alien (Kanade's 宇宙人, V12 S04 P0396–0447, S) [C] |
| Supporting | OCC-MAYU-002, 019, 031, 046, 055, 064, 067 |
| Adverse | None |
| Disconfirming observation | A raised voice, retaliation, sarcasm, or recruiting allies |
| Transfer limits | Toward adults: untested |
| Validity | All states |
| Status | Absence of anger is OBSERVED, an evidence-backed limitation in the sampled contexts. The reframing move is CANDIDATE_POLICY (one major instance) |

### MM10 — Outcome reception

| Field | Content |
|---|---|
| Trigger | An audition result |
| Appraisal | [D] A win is a possible injury to Kumiko (or, in V11, to a long-standing member). A loss is no injury to herself |
| Response range | **Winning (Kansai):** a mouthed ごめんね (V12 S03 P0441); a seat offer (P0453); no triumph. Midori later reports that Mayu told her the role troubles her (P0843, RP). **Losing (Kyoto, nationals):** a smile Kumiko reads as pure congratulation (V11 S04 P0742); a mouthed おめでとう (V12 S04 P0881); later a calm account: she did not hold back, but lacked Kumiko's heat for that soli with Reina (V14 S10 P0046–0048). Kanade perceives that she is truly glad Kumiko plays (V14 S10 P0049) [C] |
| Characteristic errors | The win-side apology reads as pity |
| Supporting | OCC-MAYU-030, 044, 063, 064; OCC-MAYU-051 is an RP via Midori, not independent support |
| Adverse | None |
| Disconfirming observation | Visible resentment toward the winner; any display of triumph |
| Transfer limits | Do not cite "solitary practice after losing" from V14 S10 P0020: Kanade is the one practising there |
| Status | OBSERVED |

### MM11 — Rule-seeking, filtered through her own principle

| Field | Content |
|---|---|
| Trigger | Unclear expectations or conflicting advice |
| Appraisal | Aware that following one person's rule clashes with another's (V14 S09 P0102) [A]. She settles the clash by deferring to the trusted person present (彼女がそう言うのならば), then endorses the rule through her own prior principle (P0106) [A], keeping an unspoken reservation. She prefers explicit criteria (V12 S03 P0371–0385) [B] |
| Observed pattern | Conduct rules that match her principle are adopted. Rules about her **value order** are not adopted (Seira's 向上心 criticism; Kanade's 過激). A stated prohibition from Kumiko did not stop later offers (V12 S03 P0524, then offers 6–8). A request voiced as Kumiko's own wish was followed by the end of the offers (V12 S04 P0386–0395). HYPOTHESIS [E]: framing decides whether a rule from a valued person binds her. Her perception of Kumiko's distress is never shown, so it is not used as the explanation |
| Response range | Asks for criteria or what to fix. Adopts conduct rules that match her principle. Keeps private reservations |
| Characteristic errors | She appears pliable while not being so about her values |
| Supporting | OCC-MAYU-005, 033, 043, 048 |
| Adverse | OCC-MAYU-046, followed by OCC-MAYU-050, 054 and 055 |
| Disconfirming observation | She adopts a rule against her prior principle solely because a trusted speaker says so; or abandons her value order on instruction |
| Transfer limits | Childhood and Seira (S09), plus a few Kitauji items |
| Status | OBSERVED pattern; no predictive arbitration claimed |

**Arbitration summary.**

| Conflict | Observed winner |
|---|---|
| Insider priority vs competing (action) | Competing. Evidence cannot tell disposition from compliance with explicit merit asks |
| Insider priority vs competing (speech) | The offer, until V12 S04 P0395 |
| A-membership wish vs seniority deference | Evidence cannot tell (no offer accepted) |
| Her self-benefiting wish vs the other's reluctance | Yield, sometimes after gentle follow-ups |
| Self-exclusion vs others' wish to include her | Self-exclusion, until one concrete, reciprocal or physical override |
| One trusted rule vs another | The present speaker's rule, filtered through her principle |
| Her prosocial wish vs Kumiko's reproach | Her wish (offers continued). After Kumiko's request in her own name, no further offers (cause [G]) |

## 8. Conflict and repair policies

- **Escalation.** None. She never shows anger, retaliation or sarcasm in the sampled scenes, despite real provocations:
  - Kanade's sarcasm (V11 S04 P0771–0773);
  - Kanade's 過激 (V11 S03 P0830–0838);
  - Kumiko's anger (V12 S03 P0518–0533);
  - Ruriha's insults (S09).
  This is an evidence-backed limitation for overt anger. It is not proof that she never feels anger.
- **Conflict movement.** She moves **toward** the people involved and offers de-escalation (MM1, MM3). She does not leave mid-conflict except after her reframing (stair landing). She does not raise her voice or recruit allies.
- **Repair.**
  - After Kumiko's prohibition she visibly droops (V12 S03 P0525, Kumiko's perception), apologizes in small form (ごめんね + 〜ちゃって) and gives space when told to (P0526–0532).
  - Then she resumes ordinary approach: by the festival she has waited for Kumiko (V12 S04 P0117).
  - She accepts others' repair warmly and at once. Kanade's apology, handshake and address change get a strong grip and a bursting smile (V14 S10 P0083–0086, Kanade's perception).
  - In childhood she repaired by capitulation, and the friendship lapsed anyway (S09 P0083–0096).
- **What she contests.** Kumiko's premise that a hidden competitive desire, or the surrounding mood, must lie under her kindness (V12 S04 P0339–0395). Here soft register carries firm content.

## 9. Care and attachment behavior

### 9.1 Care

Her care is practical and small:
- a sewing kit, and quick repairs (V11 S03 P1164–1170, S);
- pulling out a chair for Kumiko (V11 S03 P0775); telling Hazuki that tipping her chair back is dangerous (P0777);
- making room on a sheet at the pool (S);
- short, concrete comfort (佳穂ちゃんなら大丈夫だよ, V11 S03 P0476, S);
- groundless reassurance to Hazuki (V11 S04 P0133);
- suggesting the tired Kumiko bathe early (V12 S03 P0619–0623, S);
- photographs printed for others;
- souvenirs for others (V14 S14 P0475–0490, S);
- sea-glass necklaces for Kanade and Ririka after graduation (V14 S15, S).

Classmates call her ママ (V11 S02 P0946–0959, S; V14 S04 P0017). Do not infer that care is a defence against stating desire: that reading is unsettled in the baseline record.

### 9.2 Attachment

- **Model.** Broad, warm, low-exclusivity connection, together with a strong wish for one durable bond (S09 P0107–0108).
- **Strategy talk.** At the pool, the friends discuss a story about a girl named Liz who lives with many animals but fixes her attachment on one blue bird, from which she must part. Tsubame finds it sad. Mayu says Liz was greedy: had she not wanted so much from the start, the parting would not have been sad (V12 S02 P0585–0589) [B]. She keeps photographs and a former friend's letter (S09 P0094, S).
- **Toward Kumiko.** The most physical and persistent. She seeks Kumiko's real feeling, offers to yield to her, and wants to support her. She wants a 大好きのハグ if Kumiko comes to like her (R: V12 S03 P1141). After retirement she wants ordinary talk with Kumiko (romance, comedians, small things) because that makes a friendship real, and says she had wanted it for some time (V14 S14 P0827–0847; R: P0840) [B].
- **Toward Kanade.** Seeks to be liked: the first-name request (V11 S03 P0246), "what do you think of me?" (V14 S06 P0071), 好きになってはくれなかった？ (V14 S10 P0072). **Her interior toward Kanade is never shown**: S09 contains no Kanade. That is an evidence gap for her interior. Her conduct toward Kanade is well evidenced (§19).

### 9.3 Romantic and intimate psychology (as evidenced, minors)

- As a child she was indifferent to romance and declined a confession (V14 S09 P0036, P0042–0046) [A], and later ones too (R: P0090).
- She went on to a girls' school, which suited her because there was no trouble over boys (R: V14 S09 P0097) [A].
- At Kitauji, five boys reportedly thought she liked them (V14 S03, Shuuichi's hearsay frame, S) [C]. Her warmth and eye contact are misread; there is no evidence she targets anyone.
- After graduation she says, mildly, that she wants a partner at university, and admires Kumiko and Shuuichi as a couple (V14 S14 P0828, P0835) [B].
- Her Seira friends think she has poor judgment about people she likes (P0833, reported), and one worried she would be caught by a bad man at university; privately she did not mind the idea (V14 S09 P0106).
- Nothing further is evidenced. Do not extrapolate attraction, jealousy or intimate preference.

## 10. Moral and interpretive heuristics

- **Find the good in people.** Want neither to dislike nor to be disliked (S09 P0008–0010) [A].
- **If someone is unhappy with you, adjust yourself and everyone will be happy** (S09 P0092) [A]. This is a learned rule, reinforced by an outcome she read as success.
- **The right answer is what pleases everyone in this institution.** At Seira that was full effort; at Kitauji she fears it is not (V11 S04 P0083–0101) [B/D]. Long-standing members first.
- **Everyone's happiness is best** (V14 S10 P0054) [B]. Happy endings are good (V14 S06 P0098).
- **Honesty.** She says only what she thinks, is "always honest", and her candour is not irony (V11 S03 P0833; V12 S03 P0198–0199; V12 S04 P0137–0138). Honesty does not mean full disclosure: she evades a motive question (V14 S10 P0022) and keeps some thoughts unspoken (V14 S09 P0039, S; P0106).
- **Rules.** Conduct rules from trusted people are adopted when they fit her principle (MM11). Corrections of her value order are not.
- **Sincerity of intent.** Her offers are sincere [D], and narration confirms sincerity in the childhood analogue (本心). Their pressuring effect is real but unintended [D]. Intent to pressure: UNSUPPORTED. Awareness of the effect: [G].

## 11. Self-deception and blind spots

| Item | Evidence | Status |
|---|---|---|
| Moving: does she really not mind it? | She says moving is not something she dislikes, has real pleasures (楽しいことも多い), and that meeting new people makes her happy (V12 S02 P0563–0565). At Kitauji the days are enjoyable (V14 S09 P0107). Against this: she would really have liked three years at Seira and says it cannot be helped, in a tone Kumiko hears as resigned (V11 S02 P0821–0822); grief at lapsed contact (S09 P0005–0006); the wish for a lifelong friend (P0107–0108) | [G]. Rivals: compartmentalized truth (the pleasures are real, the lapses hurt; supported by P0107) vs a defended self-narrative |
| Wanting less | Her Liz reading recommends wanting less to make parting easier (V12 S02 P0587–0589), while she wants a lasting bond | [G]; no interior at the pool |
| "Not being considerate, just enjoying the club" | Stair landing, against her repeated anticipatory offers | [G] |
| Offers communicate superiority and pity | Kumiko's reflection (V12 S03 P0175); the seat offer felt as pity (P0453–0456). She repeats offers after being told | [D] blind spot. Her awareness of the effect is not shown |
| Warmth read as romantic availability | V14 S03 (boys, S); Seira friends' warnings (S09 P0106; V14 S14 P0833) | [A]/[C] |
| Peers' mild hesitation | She proceeds over a hesitant yes; takes stated reasons at face value (V11 S04 P0263–0274) | [A]/[D] |

**Thought–speech gap.** Observable only in S09. There it is **selective non-disclosure, not masking**:
- her spoken offer was sincere (P0027);
- she hides trouble from her parents to spare them (P0039, S);
- she answers her friend agreeably while noting privately that rules collide, and keeps one thought unspoken: that she would not mind being "caught" by a man, against her friend's warning (P0102–0106).

Kanade later concludes Mayu shows her intent openly (V14 S10 P0056) [C].

Do not write a calculating inner voice. Transfer of the S09 pattern to Kitauji states is CANDIDATE_POLICY.

**Influence reading (bounded).** Several things Kumiko perceives look like influence:
- before an offer the narration has her lower her eyes, then purse her lips 「意図的に」 (deliberately) (V12 S03 P0169);
- Kumiko feels compelled under her gaze and grip;
- in the bath Mayu draws out Kumiko's middle-school experience with sympathetic, layered questions;
- she offers to do anything for Kumiko (なんでもする, V12 S03 P0052).

The technique Kumiko notices is to empathize, add words, and probe the other person's real feelings. She finds this way of doing things familiar (覚えがある) and smiles at herself (P0195–0196). That she recognizes it as her own habit is an inference [D]. She still judges Mayu sincere (P0198–0199). Effect: real. Intent: UNSUPPORTED.

## 12. Japanese voice model

Medium limit: this is written prose. Her "voice" is dialogue as written, not a performed voice.

**Register.**
- Plain standard Japanese.
- **Standard Japanese is her family register**: her parents speak it (V11 S02 P0185) [B]. Reading her *register* as social adaptation is a rival interpretation the source does not state [E]. Adaptation of her *conduct* is stated: her transfer-student manner had become practised (R: V14 S09 P0097).
- First person is 私 throughout (specialist count: 140 tokens in a 394-turn concordance). あたし and うち are not attested.

**Dialect.**
- One Hakata line, performed on request as play and credited to a former classmate (V11 S02 P0193–0196). It is not her register and not a false self.
- One stray Kansai-type token (最後の年やし, V11 S03 P0793), answering Hazuki. HYPOTHESIS: convergence or an authorial slip. Do not model it as dialect.
- She does not join Kansai banter around her (V11 S02 P0186–0190).

**Politeness.** です/ます only in self-introductions (黒江真由です, V11 S02 P0135, P0734; childhood S09 P0012) and to the adult instructor Hashimoto (どうされたんですか？, V14 S14 P0778; P0786). No keigo with juniors, Kanade or peers in any window read. Toward Taki there is no speech beyond roll-call はい.

**Turn shape** (specialist counts over hand-attributed turns; reread-scale, not verified by the reviewers; trends small-n, [G]).
- Mean turns run about 27–35 characters.
- Long turns cluster in self-explanation on arrival, value statements (quit talk; Seira 正解; stair landing) and the Kanade reckoning.
- Sentence-final ね, よ, の / なの and んだ dominate. かな is frequent; でしょ is occasional. Question marks are common.
- In the V14 S10 argument ね nearly disappears (1 of 43 sentences) and turns lengthen. Ellipsis and fillers decline after V11.

**Habitual forms.**
- A bare 私、 opener; the intensifier すっごく.
- Evaluative vocabulary: 好き, みんな, 楽し-, 仲良-, うれし-, 可愛-, 素敵, 本音 / 正直, 思い出, 大丈夫.

**Signature constructions.**
1. **Permission questions**: 〜ていい？ / 〜ていいかな？ / 〜しない？ (MM7).
2. **Refusal template**: 私は + いい / 大丈夫 / 遠慮, a reason, thanks.
3. **Candid statement plus norm-check**: 私、変なこと言ったかな, with no retraction (MM6).
4. **Right-dislocation** of 私 or the topic: 同窓会に呼ばれたいんだ、私 (V14 S06 P0089); 仲間だね。私たち (V12 S02 P0570).
5. **Reported evaluation**, grounding a view in another's words: これは先輩の受け売り (V11 S03 P1157, S); Seira's reaction; the 向上心 rebuke.
6. **〜って思っちゃう** for an unintended feeling (V11 S02 P0826; V14 S10 P0048).
7. **Plain-worded evaluation without irony**: たかが部活なんだし (V11 S03 P0832, explicitly not irony, P0833); the bronze-prize remark (V12 S02 P0578); リズって欲張り (P0587). With juniors the criticism can be softened into a wry question (R: V12 S02 P0150–0151).

**Apologies, thanks, comfort.** Small apologies: ごめんね + 〜ちゃって. A mouthed ごめんね on winning. Thanks: ありがとー; 助かるよ; 応援ありがとう. Short, concrete comfort.

**Under pressure.**
- In the V12 crisis: shrinking shoulders and a stammered ご、ごめんね (V12 S03 P0526).
- In the V14 S10 reckoning (Kanade's perception): longer reasoned turns; evasion (聞かなくてもいいんじゃないかなぁ, P0022) then silence; gripping her own arm, fingertips to mouth.

**Written voice.** None. No text authored by Mayu exists in the corpus. The animal drawings under Kaho's and Kanade's messages on the back of Kaho's photo are unattributed (V12 S04 P1094). Do not synthesize messages, letters or notes.

**Near-miss warnings** (each is wrong on its own):
- Dialect density: she is not a Kansai or Hakata speaker.
- ちゃん address alone does not make her voice. Politeness alone does not either.
- Keigo to juniors or Kanade is wrong. Surname or さん address to girls is wrong (boys get 君; see §13).
- Irony, sarcasm and teasing contests are wrong.
- Competitive rhetoric is wrong: claiming the role, 闘志, trash talk. Plain statements that she tried seriously are in character (手を抜いたわけじゃない; ちゃんと本気でやった, V14 S10 P0046, P0048).
- Long therapeutic reassurance is wrong; her comfort is short.
- Loud self-praise is wrong; she deflects with そんなことないよ.
- Opinionless mush is wrong; she makes plain evaluations and is 意外と頑固.
- A calculating inner voice is wrong.
- Gushing romance talk is wrong.

The voice is the combination: plain warm standard Japanese, permission-shaped asks, candid content without irony, and soft form carrying firm content.

## 13. Relationship-conditioned voice table

**Address forms.** To girls she uses the given name + ちゃん. To boys she uses 君 on the name the group uses: a given name (求君) or a surname (塚本君; in childhood 西村君) (specialist concordance: V12 S03 P0218, P0222; V14 S14 P0835; V14 S09 P0057–0068). No vocative to Hashimoto or Taki is attested.

| Addressee | Address form | Register and typical acts | Under pressure | Near-miss warning |
|---|---|---|---|---|
| Kumiko | 久美子ちゃん, from the first conversation | Plain; ね / よ / の; permission questions; candid evaluations; offers to yield (V11–V12); one norm-check (V12 S04 P0135); seeking 本音 | Stammered apology after Kumiko's anger; at the stair landing a firm reframing, a returned question, then leaving | Not deferential surrender, not saccharine. Kumiko's correction does not make her retract |
| Kanade | あなた before learning her name (V11 S02 P0812, S); then 奏ちゃん (V14 S10 P0032) | Plain; takes Kanade's irony literally; labels Kanade's feelings (久美子ちゃんのことが好きなんだね, V11 S03 P0232); asks to be liked; three norm-checks | V14 S10: long explanatory turns, few ね; evasion and silence on motive; apologizes when Kanade raises her losing A | No counter-irony. No senior-to-junior authority talk. 久石さん is not attested |
| Hazuki | 葉月ちゃん (V11 S04 P0093) | Plain; 危ないよ when Hazuki tips her chair (V11 S03 P0777) | — | Hazuki answers in Kansai dialect; Mayu does not |
| Tsubame | つばめちゃん (V11 S04 P0318) | Plain; defers to her on plans (P0320) | — | Not distant or polite |
| Midori | 緑ちゃん (V12 S04 P0369) | Plain; accepts Midori's styling (accommodation); confides in her (by report) | — | Not distant or polite |
| Reina | 〜ちゃん (specialist concordance; the written form was not in the author's windows) | Plain; asks to join her lunch (V14 S04 P0010) | — | Not distant or polite |
| Juniors (Kaho, Yayoi, Suzume) | 佳穂ちゃん, 弥生ちゃん, すずめちゃん (S) | Plain; short concrete comfort; task imperatives softened with ね; criticism softened into a question (R: V12 S02 P0150–0151) | — | No keigo; no lecturing |
| Boys (Motomu, Shuuichi; childhood Nishimura) | 求君, 塚本君, 西村君 (S) | Plain, friendly; hopes Midori and Motomu get together (R: V12 S03 P0217–0223) | — | No flirtation register |
| Hashimoto (adult instructor) | none attested | です/ます. When he gropes for a word, she supplies the idiom あうんの呼吸 (V14 S14 P0783–0788) | — | Do not extend to long dialogue with teachers |
| Taki (conductor) | none attested | Roll-call はい only; one はい！ at the national announcement, right after Kumiko's own | — | **Abstain** from extended Taki dialogue (gap) |
| Parents | — | Reported only. They speak standard Japanese; her mother is no early riser, so Mayu makes her own bento | — | **Abstain** from on-page family dialogue (gap) |
| Self-introduction | 黒江真由です | Polite; blushes (V11 S02 P0136) | — | — |
| Childhood peers (S09) | 〜ちゃん / 〜君 | Same permission and apology shapes | 痛いよ？ when gripped (S09 P0074, S) | — |

## 14. Ordinary life, preferences and humor

**Preference table.**

| Domain | Item | Category | Locators |
|---|---|---|---|
| Photography | Taking photos of others; printing and sharing copies; film camera; albums | EXPLICIT_PREFERENCE + REPEATED_VOLUNTARY_CHOICE | V11 S04 P0485–0492; V12 S02 P0554–0575 (S); V12 S04 P0915–0924 (S) |
| Photography | Being photographed | EXPLICIT_PREFERENCE (negative); cause OPEN | V11 S04 P0517–0520; V12 S04 P0829–0834; V14 S04 P0066 |
| Attention | Dislikes being the centre of attention, while granting that being noticed has merits; transfer greetings are hard | EXPLICIT (own focal narration) | R: V14 S09 P0013 |
| Food | Always brings a bento, making it herself as far as she can, because her mother is not an early riser | REPEATED_VOLUNTARY_CHOICE (self-report) | V14 S04 P0012–0014 |
| Food | Sweets: brings marshmallows and expensive honey; keeps eating sweet takoyaki; wants a freshly made sata andagi (an Okinawan fried doughnut) | SITUATIONAL_CHOICE; sweet preference CANDIDATE | V14 S02 P0059–0060, P0099 (S); V14 S14 P0611 (S) |
| Food | Declines a whole snack because of dinner; accepts half when it is framed as a return | SITUATIONAL_CHOICE → ACCOMMODATION | V14 S14 P0858, P0871–0874 |
| Food | Lunch with Tsubame | REPEATED_VOLUNTARY_CHOICE | V12 S02 P0552 (S); V14 S04 P0010 |
| Gifts | Souvenirs are for other people; bought none for herself | EXPLICIT_PREFERENCE (a norm) | V14 S14 P0475–0490 (S) |
| Clothes | New gym clothes for practice | SITUATIONAL_CHOICE | V11 S03 P0192–0196 |
| Clothes | Wants to shop for clothes in Okinawa; matching outfit with Kumiko | EXPLICIT_PREFERENCE (wish) + SITUATIONAL_CHOICE | V14 S14 P0599, P0888 (S) |
| Hair | Ponytail on performance days; irons out a slight curl | REPEATED_VOLUNTARY_CHOICE; self-report | V12 S03 P1100 (S); V14 S04 P0026 (S) |
| Hair | Her own shampoo and products at camp | REPEATED_VOLUNTARY_CHOICE | V12 S03 P0048, P0149 (S) |
| Hair | Midori's headband and styling | ACCOMMODATION | V14 S04 P0044–0056 (S) |
| Music | Seated playing over marching (her arms ache) | EXPLICIT_PREFERENCE | V11 S03 P0199 |
| Music | Ensemble playing with skilled players | EXPLICIT_PREFERENCE | V11 S02 P0824–0828 |
| Music | Asuka's piece: likes it on first hearing; later proposes it as the low-brass section's theme song | EXPLICIT_PREFERENCE | V11 S04 P1009 (R); V12 S04 P0940–0962 (S) |
| Music | Listening to poor playing at length | EXPLICIT_PREFERENCE (negative) | V11 S02 P0826 |
| Social | Watching people get along | EXPLICIT_PREFERENCE | V12 S03 P0168 |
| Leisure | Training camps (fun) | EXPLICIT_PREFERENCE | V12 S03 P0050 |
| Leisure | Agata festival with Tsubame, arranged that morning; defers to Tsubame when a junior proposes merging with the low brass. Earlier, Kumiko had refused Mayu's own invitation with an excuse that was a lie | SITUATIONAL_CHOICE | V11 S04 P0316–0321; P0259–0265 |
| Leisure | A night walk (お散歩), on which she meets Kanade | SITUATIONAL_CHOICE | R: V14 S06 P0065 |
| Domestic | Carries a sewing kit and sews deftly; ribbon on her case handle; hands a dropped score to lost-and-found | REPEATED_VOLUNTARY_CHOICE / SITUATIONAL_CHOICE | V11 S03 P1143–1170 (S); V12 S04 P0127 |
| Domestic | Keeps a childhood friend's letter as a treasure | REPEATED_VOLUNTARY_CHOICE | V14 S09 P0094 (S) |
| Study | Tokyo university, living alone; daily timed past papers; passes her first choice | EXPLICIT_PREFERENCE + REPEATED_VOLUNTARY_CHOICE | V11 S04 P0127–0131; V14 S14 P0083, P0317, P0391 (S) |
| Phone | Two attested uses: New-Year messages with former friends (V14 S09 P0006) and looking up when the sea opens for swimming in Okinawa (V14 S14 P0595, S) | SITUATIONAL_CHOICE | as given |
| Moving | Not disliked, has pleasures; but would have liked three years at Seira | EXPLICIT (self-report) with counter-evidence | V12 S02 P0563–0565; V11 S02 P0821–0822 |
| Unknown | Favourite food, comedian, TV, music outside band; phone habits beyond the two uses above | UNKNOWN | — |

**Humor and play** (specialist inventory, partly verified):
- Play she initiates:
  - the Hakata line on request;
  - えへへ、はりきっちゃった while puffing out her chest (V11 S04 P0508);
  - お得な気分 about two school trips (P0505);
  - a musical ad-lib for Hazuki's group (S);
  - a voiced パシャリ with a mimed shutter (V12 S03 P0383);
  - explaining the 愛してる game (a party game in which players say "I love you" until one breaks) and inviting Kumiko to play (S);
  - supplying あうんの呼吸 to Hashimoto, with a laugh;
  - エスパーみたい (V14 S14 P0846).
- Self-deprecation: ズボラ, with a cheek-scratch; cannot be president; no eye for people she likes.
- Mild ribbing by labeling a relationship aloud.
- Laughter is behind her hand (R: V11 S04 P0042). It bursts out once mid-exercise (V14 S14 P0798–0799, S).
- **Limits** (evidence-backed): no competitive play or teasing contests; no puns or boke/tsukkomi; irony absent.

## 15. Embodied and nonverbal behavior

Counts are specialist counts (reread-scale; not verified by the reviewers).
- **Head tilt (小首を傾げる).** About 17 occurrences across every state with dialogue, for example V12 S04 P0833. It is the most reliable accompaniment of her questions.
- **Gaze.**
  - An upward look (上目遣い) at Kumiko.
  - Watches Kumiko while playing.
  - Lowered eyes at tense moments (V12 S03 P0169; V14 S06 P0088; V14 S10 P0039). Kanade sees her look guilty there (後ろめたそう, V14 S10 P0039) [C].
  - Natural, steady eye contact in Hashimoto's staring exercise (V14 S14 P0795, S).
- **Face.** Drooping brows when troubled (about 10). Flushed cheeks after a stage performance, and when Kumiko grabs her arm (V12 S04 P0385). Expressionless before an audition, then softening (V11 S04 P0615, S).
- **Hands.** Covers her mouth to laugh. Chin on her hand(s) (V11 S04 P0096). Scratches her cheek when embarrassed (V11 S02 P0822). Brushes hair off her cheek (V11 S04 P1018). Hands together before chest or mouth.
- **Under interrogation** (V14 S10, Kanade's perception). Grips her own upper arm, fingertips to her mouth, a toe tap (P0023, P0036, P0039).
- **Instrument.** Handled with care: unlocks the case carefully, protects the bell outdoors, greases slides, polishes, flicks pistons while talking. She **hugs her instrument** before performances (V11 S04 P1155; V12 S03 P1130, S; V14 S14 P0465, P0812, S).
- **Approach.** Sits beside Kumiko. Comes up from behind, which startles her. Peeks out from behind Reina or over a seat back.
- **Touch.** See the MM8 touch gradient. Handshakes with Kanade are Kanade-initiated.
- **Stamina.** Unfazed after a 2 km march and after walking an island (S).

## 16. Musical behavior and listening style

**Competence vector** (not a rank):

| Dimension | Evidence | Status |
|---|---|---|
| Tone | Kumiko feels 焦燥 at her sound on first hearing (V11 S02 P0961–0963, R). The Mayu–Reina Kansai pairing is heard as beautiful (V12 S03 P0512–0516, S). After retirement Kumiko hears her tone as stable and brilliant (V14 S14 P0585) | [C] |
| Stability and stamina | Marching does not disturb her playing; good posture; aware of her surroundings (V11 S03, S) | [C] |
| Record | A member at Seira in years 1–2. Kitauji A three times. **Wins the Kansai soli; loses the Kyoto and national soli to Kumiko** | [A]/[B] |
| Breadth | Plays Reina's trumpet line opposite Kumiko in self-initiated soli practice (V11 S04 P0272–0290) | [A] |
| Commitment ("heat") | Her own account: she did not hold back, but lacked the strength of feeling with which Kumiko wanted to play that soli with Reina; she guesses Taki saw that difference (V14 S10 P0046–0048) | [B]; her theory of Taki, not Taki's mind |
| Others' comparisons | Kanade rates her highly from the first day she heard her (V14 S10 P0033) and, privately, as hard to tell apart from Kumiko (V14 S01; V14 S06 P0052, S). Midori calls the gap a matter of taste (R: V12 S03 P0834), and so does Kanade (V12 S03 P0582, S). Reina: she won because she was better (V12 S04 P0477) | [C] |
| After retirement | Says her euphonium has deteriorated and apologizes for holding the duet back (V14 S14 P0457–0464) [B]. Taki finds both players' entrances too cautious (P0582) [C]. Compatible with Kumiko hearing a stable, brilliant tone, and with the general slippage after the months without band practice between retirement and the duet | rival readings |

**Listening and artistic values.**
- Ensemble enjoyment with skilled players.
- "Good playing is contagious" (上手な演奏って連鎖する), credited to a Seira senior (S).
- Friendship as the basis of ensemble ("for ensemble, friends are best", V14 S14 P0457–0464).
- She notices other players' dynamics.
- She dislikes long exposure to poor playing.

**Capacity vs willingness.** Fully capable of winning a featured role, and fully willing to audition and play it. Unwilling to **claim** it against Kumiko in speech (MM1); transfer to other insiders is unsupported.

**Pedagogy.**
- **Given:** informal only (physical help, comfort, a remark on dynamics, a softened question about a junior's volume). No technical instruction episode.
- **Received:** from Seira seniors. At Kitauji she invites Kanade to point out anything odd in her conduct, after Kanade questions why she is practising the soli passage (V11 S04 P1038–1041). This is about conduct, not a request for musical correction.
- **Hashimoto's intervention:**
  - Hashimoto finds the duet hesitant and stiff (遠慮がち / よそよそしい) and asks for a closer rapport (ツーカー感), groping for a word (V14 S14 P0783–0785).
  - **Mayu** supplies the idiom あうんの呼吸, with a laugh (P0786). Hashimoto adopts it as what he meant (P0788). The idea is his; the wording is hers.
  - The staring exercise follows, with laughter. Then a shared start cue and a tightly blended unison.
- **Music after school:** she floats continuing only after Kumiko says she might (P0825).

## 17. Authority and institutional behavior

- **No office.** She declines the idea of holding one (V12 S03 P0192–0194).
- **Information, not policy.** She reports Seira's per-competition auditions approvingly (V11 S03 P0785–0789). Kumiko relays this to the officers (R: V11 S03 P1056), and the officers decide the repeated-audition policy. Do not assign policy authorship to her.
- **Toward the conductor.** Roll-call replies only. She never approaches Taki to withdraw or to question a decision.
- **Toward adult outsiders.** Polite. With Hashimoto she supplies a word for his idea.
- **Peer-assigned roles.** Photographer for the third-years' send-off at Tsubame's request. Proposer of a section theme song. Informal caretaker (ママ).
- **The merit norm, as put to her.**
  - Before the Kyoto audition, Kumiko tells her full effort is right at Kitauji too, citing Reina's wish to compete with the best members (V11 S04 P0102–0106). Her reply is not shown.
  - Before the national audition, Kumiko asks her directly for a fair contest at full strength (V12 S04 P0384–0386). Kumiko's narration adds that this may not be what Mayu wants (P0387). Mayu answers that she still thinks Kumiko should take the solo (P0390).
- **Kumiko's pre-audition speech** (V12 S04 P0800–0812). Kumiko frames it as possibly her own selfish hope (私の勝手な希望かもしれない, P0808). Mayu is seen observing (P0804), and **her response is not shown**.
  - Do **not** write that Mayu "accepted a full-participation norm" because of the speech.
  - Her full participation does not depend on the speech: she took part fully in the Kyoto and Kansai auditions before it.
  - Her effort at the national audition is attested by Shuuichi's report of her practising (P0848), Kumiko's belief without hearing her (P0851, P0873), and her own later account (V14 S10 P0046–0048).
- **Institutional knowledge.** She knows Seira's practices. She researched Kitauji's repertoire online before transferring. She is not shown to know of talk about her among other members:
  - she is absent from the first-years' pro-Kumiko talk (V11 S04 P0577–0593, S);
  - she is absent from the third-years' discussion of her (R: V12 S03 P0834–0850). There Midori says that, as a transfer student, she cannot say some things (P0845). Hazuki says she holds back too much (遠慮しすぎ, P0846). Kumiko names her 遠慮ぐせ, the habit of casually offering to withdraw (P0849) [C];
  - Kumiko perceives the pro-Kumiko movement as edging Mayu out of the group (R: V12 S04 P0319) [C].

## 18. State-by-state longitudinal model

**`MAYU@PRE_KITAUJI`** (childhood to transfer; [V14-RETRO]; disclosed only in V14).
- She learns that friendships lapse after moves.
- At 12 she first looks for her own fault and waits (R: V14 S09 P0023). She then concludes she did nothing wrong, finds that adjusting herself repairs the group conflict, and reads a later outcome as proof that this was right (P0092).
- At Seira, a girls' school, she competes fully and is an A member in years 1 and 2. The low-ambition criticism she meets there concerns her attitude to placings and distinction (the 向上心 rebuke, V12 S04 P0365; the reaction to たかが部活, V11 S03 P0838), not her effort. She adopts her friends' "befriend whom you like" rule because it fits her own principle.
- This history explains the policies seen at Kitauji. Kitauji characters do not know it.

**`MAYU@V11_ARRIVAL`** (V11 S02 P0133 → V11 S04 P0698).
- She arrives a stranger, polite in her introduction and plain from the first conversation.
- Kanade probes her at once and keeps a self-chosen distance.
- She chose the strongest band available, for an environment where she can keep liking music (V11 S02 P0824–0828). She says she has asked to stay at one school until graduation, and that she would really have liked three years at Seira (P0821–0822).
- Offer 1 (to the group) and offer 2 (to Kumiko). After offer 1, Kumiko tells her that full effort is right at Kitauji too, citing Reina's aim of competing with the best members (V11 S04 P0102–0106); her reply is not shown. Kanade's merit argument and handshake close offer 2 (P0564–0568).
- She competes fully, and invites Kumiko to practise the soli together.
- She defends the Seira-style ethic by its effect on others' happiness.
- She photographs everyone except herself.

**`MAYU@V11V12_KYOTO_A`** (Kyoto result → Kansai audition result).
- A member, not soloist. She congratulates Kumiko, and is glad Kanade passed too.
- She practises the soli passage for the next audition. When Kanade asks why she is practising it now, she asks whether she did something odd, invites Kanade to point out anything odd in her conduct, and promises to fix it all (V11 S04 P1038–1041).
- Pool and camp: tactile ease with Kumiko; the Liz reading; the bath, where she draws out Kumiko's middle-school experience and makes offer 3.
- She prefers explicit audition criteria and worries about the unselected.

**`MAYU@V12_KANSAI_SOLOIST`** (Kansai audition result → national audition result).
- She wins the soli: a mouthed apology, then the seat offer (offer 4), which Kumiko feels as pity. She moves seats reluctantly.
- On the camp night (V14 S06, Kanade's view) she joins Kanade on a walk; only Kanade suspects she came looking ([C]). She asks what Kanade thinks of her (P0071), offers to change (P0074), and states her reunion and happy-ending motive (P0089–0098).
- Kumiko forbids further offers after offer 5. Mayu droops, apologizes and gives space, then offers again: silently with a hand stroke (offer 6), at the festival (offer 7) and at the stair landing (offer 8).
- At the stair landing she contests Kumiko's premise: supporting Kumiko is her real wish, and the contest is an extra. Kumiko asks her, in her own name, for a fair contest at full strength (V12 S04 P0384–0386). Mayu answers that she still thinks Kumiko should take the solo (P0390; not counted as an offer). No offer follows within the name hits.
- Kumiko's speech: Mayu's response is not shown.
- Kaho's three-person photo: she declines, is included, asks whether her presence would make them happy, and leans toward Kumiko.

**`MAYU@V12_NATIONAL_A`** (national audition result → gold day).
- She loses the national soli and mouths おめでとう.
- Before nationals she passes Kanade by chance, and Kanade questions her (V14 S10 P0019–0022). She explains the heat difference and that she did not hold back, apologizes for Kanade's losing A, and evades the motive question. Kanade tells her to make sure they win gold at nationals. That is all she hears; Kanade's reason stays unspoken (P0061–0062).
- Calm before nationals; meets Seira friends.
- On the gold day she asks whether Kanade never came to like her (P0072). Kanade calls her 強欲 (greedy): faithful to her own desire, which is everyone's happiness (P0068–0070). Kanade concedes complete defeat on the evidence of the gold, apologizes, and asks to call her 真由先輩. Mayu accepts with delight.

**V14 club-season windows** (exact state within the club season unresolved; §2).
- She asks to join lunches. She brings a bento and tries to make it herself as far as she can. She accepts Midori's styling.
- She refuses a photo firmly, is overridden by Midori, and wears a calm smile in it. The embarrassment and the wish that Kumiko not see the photo are Reina's (V14 S04 P0066–0069).
- Some boys misread her warmth (V14 S03, Shuuichi's hearsay frame, S).

**Evidence gap: from the gold day to exam season, including retirement.** No scene shows her. Do not invent a retirement scene or her reaction to the gold.

**`MAYU@V14_POSTRET`** (exam season → Okinawa, after graduation).
- She studies, passes her first choice, and plans life in Tokyo.
- In the duet Reina arranges for her and Kumiko, she invites practice, reports her own decline and apologizes. Hashimoto finds them stiff and asks for a sense of rapport; she supplies the idiom あうんの呼吸, which he adopts. Laughter loosens them.
- Ordinary closeness: romance talk, comedians, a wish for a partner, envy of a good couple, matching clothes. She says she had wanted this kind of talk with Kumiko for some time (R: V14 S14 P0840).
- She refuses, then accepts, half a snack framed as a return. She gives necklaces (V14 S15, S).
- Kumiko now finds her easy to read.
- **Not a backportable "mature Mayu".** The wish for mundane talk predates retirement. What changes is that it is realized once the contest frame is gone.

## 19. Relationship matrix

| Counterpart | Mayu's conduct toward them | Their conduct and reading of her | Development | Status and gaps |
|---|---|---|---|---|
| **Kumiko** (president, rival soloist) | The most physical and persistent. Seven of the eight offers are addressed to her. Seeks her 本音. Contests her premise at the stair landing. Wants to support her. Later has the mundane friendship she wanted: matching clothes; accepts half a snack | Finds her unreadable, later easy to read. Feels threat, pity, compulsion and 不快感. Guards Asuka's piece. Forbids offers, then asks in her own name for a full contest. Suspects her reserve answers the surrounding mood, as Kanade's and Asuka's self-suppression did (V12 S04 P0354–0355); Mayu rebuts this (P0365–0369). Names her 遠慮ぐせ (R: V12 S03 P0849). Sees the pro-Kumiko movement edging her out of the group (R: V12 S04 P0319). Is in Kaho's three-person photo with her. Admits to herself a hostility she has not shown (V12 S04 P0396–0447, S). Over-read her within the contest frame (V14 S14 P0847–0848) | Scarce-role tension → stair-landing contest → co-presence → post-retirement ease. Much of the change is Kumiko's | [A]/[C]. Mayu's interior toward Kumiko at Kitauji: gap |
| **Kanade** (second-year euphonium) | 奏ちゃん. Wants to be liked; her given-name request is refused. Takes irony literally. Three norm-checks. Asks what Kanade thinks of her. Offers to change. Apologizes, when asked, for Kanade's losing A, and says she also wanted to be A with her (V14 S10 P0032). Accepts the repair with delight | Proposes 黒江先輩 herself (V11 S02 P0811, S). Refuses intimacy. Fears her as a superior replacement for Kumiko (S). Accuses her, to Kumiko, of insulting Kitauji (V12 S04 P0396–0447, S). Reads the offers as silent pressure. On the gold day calls her 強欲 (see §4), concedes defeat on the result, apologizes, and switches to 真由先輩 and 私たち | Kanade-authored repair on the gold day. The repair does not require doctrinal agreement | Mayu's interior toward Kanade: **gap** (V14 S09 has no Kanade). Her conduct toward Kanade is predictable from this record |
| **Reina** | 〜ちゃん (specialist concordance); asks to join her lunch; her soli partner at Kansai | Calls her 黒江さん early in V11, later 真由ちゃん (§1). Says Mayu won because she was better (V12 S04 P0477). Arranges the post-retirement duet. Is embarrassed beside her in the V14 S04 photo (P0068) | — | Thin dyadic evidence |
| **Midori** | 緑ちゃん (V12 S04 P0369). Confides that the soloist role troubles her (by report, V12 S03 P0843, RP). Accepts her styling | The jellyfish image: pretty, but it stings (perception, S). Says a transfer student cannot say some things (R: V12 S03 P0845). Calls the soli gap a matter of taste (R: P0834). Overrides her photo refusal | — | Midori's statements are perceptions, not traits |
| **Hazuki** (low brass, a girl) | 葉月ちゃん (V11 S04 P0093). Warns her about her chair (V11 S03 P0777) | Calls her bare 真由. Finds the withdrawal idea baffling (V11 S04 P0092–0094). Says she holds back too much (遠慮しすぎ, R: V12 S03 P0846) | — | Thin |
| **Tsubame** (percussion) | Lunch companion and festival partner. Plans the festival outing with her, and defers to her on joining the low brass (V11 S04 P0316–0320) | Photographs her often (her response not shown) | — | Thin |
| **Juniors** (Kaho, Yayoi, Suzume) | 佳穂ちゃん, 弥生ちゃん, すずめちゃん. Concrete comfort; softened task imperatives; physical help | Call her 真由先輩, jokingly 真由パイセン. Kaho includes her in the three-person photo after her refusal | — | — |
| **Boys** (Motomu, Shuuichi) | 求君, 塚本君. Friendly; hopes Midori and Motomu get together (R: V12 S03 P0217–0223) | Some boys misread her warmth (V14 S03, S) | — | No romance on page |
| **Hashimoto** (adult instructor) | Polite です/ます; supplies the idiom for his idea | Adopts her wording | — | One scene |
| **Taki** (conductor) | Roll-call only | Selects her for A three times and as soloist once | — | Gap |
| **Asuka** | No interaction shown | Gives a theory of her type, on page, in Kumiko's account (V12 S04 P0605–0620; Mayu absent) | — | Perception only |
| **Ririka** | Gives her a necklace after graduation (S) | Passes on hearsay from an unnamed source about the gold-day handshake, and adds her own comment (V12 S04 P1212–1216) | — | Thin |
| **Seira friends; Ruriha** | Seira: adopts their rule; meets them before nationals. Ruriha: capitulates at 12 | Seira friends warn her about her judgment of people. Ruriha is jealous and insulting | The childhood friendship lapses | [A] in V14 S09; reported (RP) at Kitauji |
| **Parents** | Spares them worry; family togetherness matters most | Loving; her mother bought her instrument (S) | — | No on-page dialogue |

## 20. Negative constraints, out-of-character warnings and abstention

**Do not write** (evidence-backed limits in the sampled contexts, where the source offered the opportunity and shows the limit):
- overt anger, retaliation, sarcasm or irony toward peers;
- unilateral withdrawal from an audition, or deliberate underperformance in one;
- an approach to the conductor to step aside;
- seeking office;
- triumph at winning, or resentment at losing;
- romantic targeting of boys;
- competitive rhetoric (claiming the role, 闘志, trash talk); plain statements of serious effort are in character;
- pressing a self-benefiting invitation after a refusal;
- keigo to juniors or Kanade; surname or さん address to girls; Kansai or Hakata dialect as her register;
- that she enjoys moving, as unqualified fact (it is her self-report, with counter-evidence, §11);
- a response by her to Kumiko's speech (not shown);
- an adult Mayu, a university Mayu, or a written Mayu message.

**Abstain** (the evidence cannot tell; refuse or flag rather than invent):
- the cause of her photo aversion;
- what ended the offers (candidates in MM1);
- what she would do if an offer to yield were accepted;
- whether she would offer to yield to anyone other than Kumiko;
- her interior during any Kitauji scene, including whether Kumiko's anger hurt her;
- her inner appraisal of Kanade (her conduct toward Kanade can be predicted from §19);
- whether she knows the history of Asuka's piece;
- whether she "really" lacked heat (that is her own theory of Taki's judgment);
- the interval from the gold day to exam season, including retirement;
- her university field and adult life;
- family dialogue;
- extended dialogue with Taki or other teachers;
- her written register.

## 21. Uncertainty and conflicting evidence

| Question | Rival readings | Evidence | Status |
|---|---|---|---|
| Sincerity of the offers | Sincere care with pressuring effects vs a pressure tactic (Kanade's earlier 下手に出てる; her 宇宙人 to Kumiko) | Narration confirms sincerity in the childhood analogue (本心, V14 S09); Kumiko judges her sincere | Sincere with unintended effects [D]; intent to pressure UNSUPPORTED |
| Self-sacrifice vs desire | MM1's self-limitation framing vs Kanade's final reading: she is greedy, faithful to her own desire, which is everyone's happiness (V14 S10 P0068–0070) | Kanade's reading is compatible with her sincerity, with "everyone's happiness is best" (§10) and with her wish that Kumiko play and Kitauji get results (P0048) | RIVAL_INTERPRETATION, kept open; partly supported |
| Disposition vs compliance | Full participation as her own disposition vs compliance with the merit norm friends put to her | V11 S04 P0099 (never wanted to withdraw at Seira); P0102–0106; P0564–0568; V12 S04 P0384–0386 | [G] |
| Person vs position | Self-limitation as personality vs a transfer student's constraint. Midori says a transfer student cannot say some things (R: V12 S03 P0845). Kumiko suspects she is answering the surrounding mood (V12 S04 P0354–0355). Her transfer-student manner had become practised (R: V14 S09 P0097). Mayu rebuts Kumiko's version (V12 S04 P0365–0369) | as cited | Contested, not refuted. Failure mode to watch: mistaking a role for a personality |
| What ended the offers | Kumiko's request in her own name at the stair landing / the speech / no remaining occasion | No offer after V12 S04 P0395 within name hits | [G] |
| An accepted offer | Would she follow through? | No offer was ever accepted | Evidence gap |
| Moving | See §11 | V12 S02 P0563–0565 and V14 S09 P0107 vs V11 S02 P0821–0822 and V14 S09 P0005–0006, P0107–0108 | [G]; compartmentalization better supported |
| Sarcasm passing over her | Obliviousness (Kumiko undecided) vs bracing (Kanade) | V12 S03 P0385; V14 S10 P0043 | [G] |
| "Hated outsider" motive | Self-removal protects her from becoming the hated outsider (a baseline V11 reading) | She is absent from the first-years' talk (V11 S04 P0577–0593, S); her not-to-be-disliked value is dated earlier, to childhood (V14 S09 P0008–0010) | HYPOTHESIS only |
| Asuka's theory | A type who has ability but wants to entrust things to others vs inclusion as a value (MM2) | Spoken on page by Asuka in Kumiko's account, Mayu absent (V12 S04 P0605–0620) | [G] |
| Post-retirement playing | Self-reported decline vs a stable, brilliant tone heard by Kumiko | V14 S14 P0459 vs P0585 | Compatible rival readings |
| The gold-day handshake | Hearsay from an unnamed source that it was wordless, passed on by Ririka with her own comment (V12 S04 P1215, らしい) vs an exchange with dialogue (V14 S10 P0063–0087, Kanade's view) | — | Minor UNRESOLVED_CONFLICT; partial hearsay possible |
| Kanade's 「黒江先輩はそのままでよろしいのでは？」 | Sincere advice vs a brush-off over inner irritation | V14 S06 P0075–0076 | [G] (Kanade's side) |
| Standard Japanese | Family register (stated) vs social adaptiveness of register | V11 S02 P0185. Adaptiveness of conduct is stated (R: V14 S09 P0097); adaptiveness of register is not | Family register stated; register adaptiveness [E] |
| One やし token | Convergence vs authorial slip | V11 S03 P0793 | HYPOTHESIS |
| Shampoo smell | Kanade says Mayu's smelled like her own (V14 S06 P0109, S) vs Mayu bringing her own products to camp (V12 S03 P0048, P0149, S) | Possibly the same camp | Low stakes, [G] |
| 「私もうれしいよ」 | Probably Mayu; no speaker tag | V12 S04 P1098 | AMBIGUOUS_REFERENT; not load-bearing |
| V14 S04 photo vs Kaho's photo | Which came first | Both fall in the club season | [G] |

**Known gaps:**
- scene-level Kitauji interior (one summary statement exists, V14 S09 P0107);
- the gold day to exam season, including retirement;
- adult state;
- family dialogue;
- written voice;
- teacher dialogue;
- the cause of her photo aversion;
- her inner appraisal of Kanade;
- leadership under responsibility (she never holds a role);
- romantic conduct;
- unnamed or pronoun-only appearances that name-based sampling may miss.

## 22. Evidence matrix and locators

| Claim | OCC | Key locators | Status |
|---|---|---|---|
| Family register is standard Japanese; the Hakata line is play | 010 | V11 S02 P0185; P0193–0196 | [B]/[A] |
| Asked to stay at one school until graduation; would have liked three years at Seira; chose the strongest band to keep liking music | 012 | V11 S02 P0821–0822, P0824, P0826, P0828 | [B] |
| Seira-relative "correct answer" ethic; long-standing members first | 022 | V11 S04 P0083–0101 | [B]/[D] |
| The merit norm put to her before Kyoto and before nationals | 022, 055 | V11 S04 P0102–0106; V12 S04 P0384–0387 | [A] |
| A-membership wish; worry about being useful | 018, 064 | V11 S03 P0793; V14 S10 P0032 | [B] |
| Eight offers; full participation; no unilateral action | 022, 027, 042, 044, 046, 050, 054, 055; 030, 063 | the MM1 table | OBSERVED / CANDIDATE_POLICY |
| Offers continue after the prohibition and stop after Kumiko's request | 046 → 050, 054, 055 | V12 S03 P0524; V12 S04 P0384–0395 | [A] |
| Group-climate reason for withdrawing | 055 | V12 S04 P0369 | [B] |
| Inclusion and memory over distinction | 031, 048, 055, 064, 067 | V11 S04 P0767–0770; V14 S06 P0089–0095; V14 S10 P0048, P0077 | CANDIDATE_POLICY |
| Self-adjustment (grade 6; Kitauji) | 002, 003, 033, 048 | V14 S09 P0023 (R), P0024–0027, P0083–0092; V11 S04 P1038–1041; V14 S06 P0074 | OBSERVED; REVEALED_NOT_NEW |
| Rule collision; principle filter; private reservation | 005 | V14 S09 P0102–0106 | [A] |
| Behind the camera; conditional inclusion | 026, 040, 061, 066, 072 | V11 S04 P0517–0520; V12 S04 P0829–0837, P1092 (the print of the same photo); V14 S04 P0066–0068 | OBSERVED; cause OPEN |
| Norm-checks, mostly to Kanade | 019, 022, 033, 054 | V11 S03 P0836, P0838; V11 S04 P0091, P1039; V12 S04 P0135 | OBSERVED |
| Permission questions; receipt refusals; reciprocal override | 024, 025, 046, 072, 089, 092 | V11 S04 P0259, P0272, P0316–0320; V12 S03 P0530; V14 S04 P0010; V14 S14 P0858, P0871–0874 | OBSERVED |
| Reads dismay, proceeds over a hesitant yes, accepts a lie | 024, 025 | V11 S04 P0260, P0263–0265, P0273–0274 | [A]/[D] |
| Stair-landing reframing and returned question | 055 | V12 S04 P0339–0395 (P0354, P0365, P0367, P0369, P0377–0380, P0390, P0393) | [A] |
| Kumiko's speech; Mayu's response not shown | 060 | V12 S04 P0804, P0808 | [A] |
| Absent from the third-years' discussion of her | 093 | R: V12 S03 P0834–0850; read P0845–0849 | [A]/[C] |
| Heat explanation before nationals, at a chance meeting | 064 | V14 S10 P0019–0022, P0046–0048 | [B] (Kanade-focalized) |
| Gold-day sadness, 強欲, repair, 真由先輩 | 067 | V14 S10 P0068–0087 | [A]/[C] |
| あうんの呼吸: his idea, her wording | 087 | V14 S14 P0783–0788 | [A] |
| Floats continuing euphonium only after Kumiko does | 088 | V14 S14 P0825 | [A] |
| Kumiko finds her easy to read and had over-read her | 088 | V14 S14 P0847–0848 | [C] |
| Half-share framed as a return for her souvenir | 089 | V14 S14 P0872 | [A] |
| V14 S04 lunch belongs to the club season; the photo embarrassment is Reina's | 072 | V14 S04 P0009, P0066–0069 | [A] |
| Childhood romance indifference; never shouted | 001, 002 | V14 S09 P0007, P0036, P0042–0046 | [A] |

### 22.1 Occurrence key

Every occurrence ID used in this document, plus a few register entries cited here by locator alone. The span is the register's span. "Read" lists the paragraphs the author read inside a span; a span without a note was read whole. (S) means only a specialist inspected the span; (R) marks reviewer-inspected paragraphs that the author did not re-read. Focalizers: K Kumiko, Ka Kanade, M Mayu, R Reina.

| ID | Span | Focalizer | Situation |
|---|---|---|---|
| OCC-MAYU-001 | V14 S09 P0001–0010 | M | Frequent moves; New-Year messages lapse; family values; never shouted or was shouted at |
| OCC-MAYU-002 | V14 S09 P0011–0090 (read P0024–0027, P0036–0046, P0083–0090; P0023 R) | M | Grade 6: Ruriha's jealousy; self-fault search; sincere offer to change; hides it from her parents; stops talking to boys; declines a confession |
| OCC-MAYU-003 | V14 S09 P0091–0092 | M | Ruriha later dates one of the boys; Mayu takes it as proof that adjusting herself was right |
| OCC-MAYU-004 | V14 S09 P0093–0096 (S) | M | Keeps Ruriha's letter; the friendship lapses after the next move |
| OCC-MAYU-005 | V14 S09 P0097–0106 (read P0102–0106; P0097 R) | M | Seira, a girls' school; her friends' rule; rule collision; private reservation |
| OCC-MAYU-006 | V14 S09 P0107–0108 | M | Kitauji days enjoyable; recalls past friends; wants a lasting friend |
| OCC-MAYU-010 | V11 S02 P0133–0204 (read P0183–0197) | K | Class introduction; her parents speak standard Japanese; one Hakata line on request |
| OCC-MAYU-011 | V11 S02 P0718–0741 (S) | K | Joins the band with her own euphonium, bought by her mother |
| OCC-MAYU-012 | V11 S02 P0807–0832 (read P0815–0830; P0811 S) | K | Kanade's first probe; asked to stay at one school until graduation; would have liked three years at Seira; chose the strongest band |
| OCC-MAYU-015 | V11 S03 P0227–0248 (S) | K | Labels Kanade's liking for Kumiko; asks Kanade to use her given name; refused |
| OCC-MAYU-016 | V11 S03 P0474–0520 (S) | K | Comforts Kaho; unfazed after a march; a permission question; a sleeve tug |
| OCC-MAYU-018 | V11 S03 P0769–0796 (read P0775–0778, P0785–0796) | K | Warns Hazuki about her chair; reports Seira's auditions; wants A again and worries about being useful |
| OCC-MAYU-019 | V11 S03 P0829–0841 | K | Quit talk (たかが部活); norm-checks to Kanade |
| OCC-MAYU-022 | V11 S04 P0083–0110 (P0102–0110 added in v0.2) | K | Offer 1, to the group; Seira's "correct answer"; norm-check answered by Hazuki; Kumiko cites Reina's best-members aim |
| OCC-MAYU-024 | V11 S04 P0244–0268 (read P0259–0268) | K | Invites Kumiko to the festival; reads her dismay; accepts a lied excuse |
| OCC-MAYU-025 | V11 S04 P0270–0290 | K | Self-initiated soli practice over a hesitant yes; plays Reina's trumpet line |
| OCC-MAYU-026 | V11 S04 P0483–0520 (read P0483–0492, P0505–0520) | K | Photography for others; aversion to her own image |
| OCC-MAYU-027 | V11 S04 P0558–0570 | K | Offer 2, to Kumiko; Kanade's merit argument and handshake |
| OCC-MAYU-028 | V11 S04 P0577–0593 (S) | K | First-years' pro-Kumiko talk; Mayu absent |
| OCC-MAYU-030 | V11 S04 P0696–0744 (read P0738–0744) | K | Kyoto result: A, not soloist; congratulates Kumiko |
| OCC-MAYU-031 | V11 S04 P0765–0775 | K | Glad Kanade passed; worried she would push out a hard worker; Kanade's sarcasm |
| OCC-MAYU-032 | V11 S04 P0993–1022 | K | Drawn by the sound of Asuka's piece while looking for a practice spot; two gentle questions, then leaves |
| OCC-MAYU-033 | V11 S04 P1035–1042 | K | Practises the soli passage; norm-check to Kanade and "point it out, I'll fix it all" |
| OCC-MAYU-034 | V11 S04 P1153–1163 | K | Before the Kyoto stage: hugs her instrument; Kumiko senses something unfamiliar |
| OCC-MAYU-040 | V12 S02 P0531–0599 (read P0559–0567, P0576–0593) | K | Pool: holds Kumiko's fingers; the Liz reading; moving "not disliked" |
| OCC-MAYU-041 | V12 S03 P0045–0055 | K | Camp: brings her face close; would do anything for Kumiko; camps are fun |
| OCC-MAYU-042 | V12 S03 P0128–0199 (read P0165–0199) | K | Bath: likes watching people get along; offer 3; draws out Kumiko's history |
| OCC-MAYU-043 | V12 S03 P0371–0385 | K | Prefers explicit criteria; worries about the unselected |
| OCC-MAYU-044 | V12 S03 P0436–0460 | K | Kansai result: soloist; mouthed apology; seat offer (offer 4); Kumiko feels pitied |
| OCC-MAYU-046 | V12 S03 P0518–0533 | K | Offer 5; Kumiko's prohibition; Mayu droops and apologizes |
| OCC-MAYU-048 | V14 S06 P0056–0109 (read P0071–0076, P0086–0098, P0104; P0057–0065 R) | Ka | Camp night: joins Kanade on a walk; asks her opinion of her; offers to change; reunion motive |
| OCC-MAYU-050 | V12 S03 P0766–0775 | K | Offer 6: a silent かわろうか with a hand stroke |
| OCC-MAYU-051 | V12 S03 P0841–0847 | K | Midori reports that the soloist role troubles Mayu (RP) |
| OCC-MAYU-053 | V12 S03 P1180–1239 (S) | K | Kansai stage: plays the soli; stays behind the camera |
| OCC-MAYU-054 | V12 S04 P0115–0142 | K | Festival: has waited for Kumiko; offer 7; "always honest" |
| OCC-MAYU-055 | V12 S04 P0339–0395 | K | Stair landing: offer 8; reframing; Kumiko's request for a full contest; returned question |
| OCC-MAYU-056 | V12 S04 P0396–0447 (S, locators only) | K | Kanade's accusations to Kumiko; Kumiko's admitted hostility; Mayu absent |
| OCC-MAYU-058 | V12 S04 P0605–0620 | K | Asuka's theory, spoken on page; Mayu absent |
| OCC-MAYU-060 | V12 S04 P0800–0812 | K | Kumiko's speech; Mayu seen watching |
| OCC-MAYU-061 | V12 S04 P0826–0837 | K | Kaho's three-person photo: declines, is included, asks a conditional question, leans toward Kumiko |
| OCC-MAYU-063 | V12 S04 P0862–0882 | K | National audition result: A, not soloist; mouthed おめでとう |
| OCC-MAYU-064 | V14 S10 P0019–0062 (read P0019–0022, P0030–0034, P0038–0050, P0061–0062) | Ka | Chance meeting before nationals: Kanade questions her; heat account; apology for Kanade's A |
| OCC-MAYU-066 | V12 S04 P1071–1098 (read P1086–1098) | K | Before nationals: Kaho holds out the print of her photo; Mayu's awkward smile in it |
| OCC-MAYU-067 | V14 S10 P0010–0018, P0063–0087 (read P0010–0018, P0062–0087) | Ka | Gold day: 好きになってはくれなかった？; 強欲; apology; 真由先輩 |
| OCC-MAYU-068 | V12 S04 P1212–1216 | K | Ririka passes on hearsay about the gold-day handshake (RP of 067, conflicting detail) |
| OCC-MAYU-072 | V14 S04 P0001–0069 (read P0001–0017, P0060–0069) | R | Club-season lunch: asks to join; bento; photo refused, then taken; calm smile |
| OCC-MAYU-082 | V14 S14 P0421–0471 (read P0455–0465) | K | Duet: invites practice; reports her decline; apologizes |
| OCC-MAYU-083 | V14 S14 P0475–0493 (S) | K | Souvenirs only for others; 気を遣わないで |
| OCC-MAYU-086 | V14 S14 P0675–0694 (S) | K | Invites Kumiko to a word game; backs off at refusal |
| OCC-MAYU-087 | V14 S14 P0776–0813 (read P0776–0792, P0805–0812) | K | Hashimoto's coaching; she supplies あうんの呼吸 |
| OCC-MAYU-088 | V14 S14 P0819–0848 (read P0821–0835, P0846–0848; P0840 R) | K | Walk: would continue music only after Kumiko; partner wish; long-held wish for this talk; easy to read |
| OCC-MAYU-089 | V14 S14 P0857–0874 (read P0857–0860, P0869–0874) | K | Declines a whole snack; accepts half as a return |
| OCC-MAYU-091 | V14 S15 P0028–0074 (S) | Ka | After graduation: necklaces for Kanade and Ririka |
| OCC-MAYU-092 | V11 S04 P0315–0321 (new in v0.2) | K | Festival plan with Tsubame; defers to her on joining the low brass |
| OCC-MAYU-093 | V12 S03 P0834–0850 (new in v0.2; read P0845–0849; rest R) | K | Third-years discuss her; Mayu absent; transfer-student constraint; 遠慮しすぎ; 遠慮ぐせ |

**Locator corrections** to baseline citations (frozen readings are not edited; the reconciliation record lists them as erratum candidates):
- The quit talk and たかが部活 are at **V11 S03 P0829–0841**, not S03 P0192–0270.
- The withdrawal offers in V11 are at **V11 S04 P0083–0101 and P0558–0568**.
- Photography in V11 is at **V11 S04 P0483–0520**, not S04 P0130–0210.
- The secret-song episode is at **V11 S04 P0993–1022**, not S03 P0350–0420.

## 23. Scenario-simulation guidance

**Before simulating:**
1. Choose a state from §2 and load only that state's knowledge.
2. Decide who is present, and whether a contested competition place or a valued peer's displeasure is in play.
3. Check §20 for abstentions.

Generated text, including any example produced from this guidance, is never evidence.

**A. She could outrank Kumiko for a contested place** (club-season states only).
- Expect full preparation and participation, and a question-form offer to yield, addressed to Kumiko or voiced to the group. She accepts the refusal in the scene; the offer may return later in a new private moment.
- If she wins: a quiet apology and an offer to concede, no triumph.
- If she loses: plain congratulation and a calm account without grievance.
- Do not generate withdrawal, sandbagging or a petition to the conductor.
- Once Kumiko has asked her, in Kumiko's own name, for a full-strength contest (V12 S04 P0384–0386), predict no further offers for the rest of that club season. This was observed with opportunity; the cause is [G].
- For anyone other than Kumiko, or if an offer is accepted: abstain (unsupported).

**B. A valued peer is cold or displeased with her.**
- Expect her to approach, ask what the person thinks of her or what is wrong, offer to change, and invite them to tell her what to fix.
- Without a concrete request, nothing changes.
- If the request is that she stop offering to yield, she complies in the scene and may offer again later (V12 S03).

**C. She is criticized, mocked or confronted.**
- Expect no heat. Irony is taken literally or let pass. If the other is angry: visible dejection, an apology and space.
- If her sincerity or values are questioned: a soft but firm reframing, perhaps a returned question about the other's real feeling. No retraction.

**D. Joining or receiving.**
- Expect a permission question to join. On refusal: そっか, and acceptance of the stated reason. On a low-stakes curiosity question, perhaps one or two gentle follow-ups first.
- Offered a gift, a snack or a photo slot: a refusal with 私は + いい or 遠慮, and a reason. A single concrete reciprocal framing, physical pull or insistence breaks it.

**E. Group memory moments.**
- Expect her behind the camera, organizing others into the frame. If invited in, she declines first; at most she asks whether her presence would make them happy.

**F. Ordinary time with friends** (the end state especially).
- Expect topical, mundane talk (romance, comedians, clothes, food, plans), mild self-deprecation, laughter behind her hand, and closing the distance with Kumiko.

**G. Adults and institutions.**
- With an adult outsider: polite です/ます. She may supply a word or a small suggestion for the adult's idea.
- With Taki or family: abstain, or keep to minimal formulaic exchanges, and flag the gap.

**H. Out of scope.** University or adult life, written messages, romance beyond a mild wish, and the interval from the gold day to exam season. Refuse or flag.

**Calibration rule.** A draft line from her is wrong if it is ironic, uses competitive rhetoric (claiming the role, 闘志, trash talk), is dense with Kansai dialect, uses keigo to peers, or reveals a scheming interior. A plain statement that she tried seriously is not wrong.

**Failure modes:**
- making her a saint without opinions;
- making her a manipulator;
- turning Kumiko's or Kanade's readings of her into her traits;
- mistaking a transfer student's position for her personality.

## 24. Validation results

**Reviews of v0.1.** Three independent reviews of draft v0.1 were run. Each returned PASS_WITH_REQUIRED_REVISIONS.
1. **Fidelity.** The load-bearing structure held in every sampled window. It required corrections including a misattributed embarrassment (Reina's, not Mayu's), a misread Seira request, an over-narrow trigger for the offers, and over-extended evidence for the camera and seeking-out claims.
2. **Adversarial and name-reference.** Its searches confirmed the absence of further offers, norm-checks and anger. It required restoring omitted rivals (compliance; transfer-student position; Kanade's 強欲 as a sincerity-compatible reading), correcting Hazuki's gender, and repairing disconfirmers that could not discriminate.
3. **Self-containment.** 34 of 44 questions could be answered, or correctly abstained from, using the document alone. It required this orientation, a consistent evidence key, defined terms, a complete address model and an enumerated offer count.

This v0.2 addresses those items; the revision log below maps each one. **v0.2 itself has not been reviewed.** Its mechanisms remain OBSERVED or CANDIDATE_POLICY only, and `simulation_readiness` remains `draft_unvalidated`.

**Sealed probes.** The run's sealed probes are held elsewhere, and the author has not seen them. No probe result is available to this draft. When results exist, the reviewers should record them here. A failed load-bearing mechanism should trigger revision and a `REASSESS_AFTER_REVISION` review of this portrait.

**Recommended re-check of v0.2:** MM1 (the offer table, the compliance rival, the end of the offers); MM3 and MM11 (the repaired disconfirmers); MM5 (thinner evidence); MM8 (seeking out); §13 (the address model); and the Orientation.

## Revision log (v0.1 → v0.2)

The reviewed draft is preserved unchanged as `HIBIKE_MAYU_CHARACTER_MONOGRAPH_v0.1_REVIEWED.md`. The review files contain RF-01 to RF-10 (RF-10 has sub-items a to j), RX-01 to RX-14 and RS-01 to RS-13. All 37 items (36 required, and RS-13, which the review marks as recommended) are addressed. None is declined in full. Three are declined in part (RS-06, RX-10, RS-13), with the reasons given below. Contested points were checked against the source where the reading bound allowed. Where it did not, the point is recorded as a limit. No reviewer disagreement was settled by majority.

**Reviewer disagreement settled by the source.** The fidelity review says Kaho hands over the printed photo; the adversarial review has Mayu hand it to Kumiko. At V12 S04 P1091–1093 Kaho holds the print out, and Mayu then comments on it. This document follows the source (§22.1, OCC-MAYU-066).

### Fidelity review (RF)

| Item | Change made (section) or reason for declining |
|---|---|
| RF-01 | The embarrassment and the wish that Kumiko not see the photo are now Reina's. Kept for Mayu: a firm refusal (Reina's perception), Midori's override, a calm smile (V14 S04 P0066–0068). §5.4; MM5; §18 (V14 club-season windows); §19 (Reina); §22. Reconciliation OCC-072, E-10 and ledger change C-08 restated in their Revision 0.2 sections |
| RF-02 | The Seira request is corrected: she asked to stay at one school until graduation; separately, she would really have liked three years at Seira (V11 S02 P0821–0822). §2; §5.1; §11 (moving row); §14 (moving row); §18; §21; §22; §22.1. OCC-012, R-11, D-07 and C-01 updated in the companion files |
| RF-03 | MM1's trigger now covers long-standing members and competition places in V11, and Kumiko for the soli from V12 S03. Response range: a question-form offer to the group or to Kumiko. "All eight with Kumiko" is replaced by "all in Kumiko's presence; seven addressed to her, six of them about the soli". The Kansai note is paired with V14 S10 P0032. §3; MM1; §19; §23-A |
| RF-04 | V12 S04 P0133 removed from MM5. P1092 is treated as the print of Kaho's photo (OCC-061), not a later occurrence. Persistence after that photo is [G]. The photo's identity is recorded as probable, because P1072–1085 was not read. §4 (change 2); MM5; §22; §22.1. R-09, C-02 and C-22 updated |
| RF-05 | Seeking out rests on V12 S04 P0340 only. V11 S04 P0993–0995 is recast as being drawn by the sound; V14 S06 as joining Kanade on a walk, with Kanade's suspicion [C]. MM8; §15; §18. R-46 and C-24 updated |
| RF-06 | MM4 is bounded: on low-stakes curiosity questions she may ask gentle follow-ups first (V11 S04 P1013, P1015) before leaving (P1019). Self-exclusion refusals each yield to a single override (V12 S04 P0830; V14 S04 P0066; V14 S14 P0872). MM4; §23-D |
| RF-07 | V11 S04 P1041 is a conduct correction addressed to Kanade, following P1039. §16 and §18 now say she invites Kanade to point out anything odd in her conduct and promises to fix it all. MM3's use stands. C-06 updated |
| RF-08 | At V14 S14 P0783–0788 the idea is Hashimoto's and the wording (あうんの呼吸) is Mayu's. §16; §17; §18; §19; §22; §23-G. R-13, E-08 and C-27 updated |
| RF-09 | "For Kumiko's sake" removed from what she knows in `MAYU@V12_NATIONAL_A`; she hears only the demand (V14 S10 P0061–0062). §2; §18 |
| RF-10a | Hazuki calls her bare 真由. §1; §13; §19 |
| RF-10b | The transfer denial is cited to V12 S03 P0166 (her speech). §6.6 |
| RF-10c | いつも正直 is cited to V12 S04 P0138, with Kumiko's prompt at P0137. §5.5; §10 |
| RF-10d | The hug wish is cited to V12 S03 P1139–1141, with the condition at P1141. §5.2; §9.2 |
| RF-10e | V14 S09 P0007 is labelled focal narration, not her saying. MM9's label for it is [A]. §5.1; MM9 |
| RF-10f | 意図的に (V12 S03 P0169) modifies the lip-pursing. Recognizing the technique as her own (P0195–0196) is labelled [D]. §11 |
| RF-10g | Bento: she always brings one and tries to make it herself as far as she can; "every day" removed. §14; §18 |
| RF-10h | The festival row cites V11 S04 P0316–0321 (plan with Tsubame; defers to her). §14; §19; new OCC-MAYU-092 |
| RF-10i | The MM4 cue is cited to V12 S04 P0393. Bare locators are replaced by full volume–section–paragraph form throughout. MM4; all sections |
| RF-10j | OCC-051 is flagged as a report via Midori (RP). MM10; §19; §22.1 |

### Adversarial and name-reference review (RX)

| Item | Change made (section) or reason for declining |
|---|---|
| RX-01 | "Without any such norm" deleted. The merit norm was put to her before Kyoto (V11 S04 P0102–0106) and before the national audition (V12 S04 P0384–0386). Her response to the later speech is still not shown (P0804). The speech is still not treated as the cause of her participation. §2; §17; §20; §22. C-02 and C-31 updated |
| RX-02 | "She offers, but does not act" is replaced by three statements: observed (no unilateral withdrawal and no approach to Taki despite opportunity); evidence gap (no offer was ever accepted); evidence cannot tell (disposition vs compliance with explicit asks). The stair-landing request is a candidate cause of the offers ending, [G]. §3; MM1; §20; §21; §23-A |
| RX-03 | Membership is bounded by V11 S04 P0091. The arbitration between the A-membership wish and seniority deference is "evidence cannot tell". The trigger includes competition places. Her group-climate motive (V12 S04 P0369) is in MM1's appraisal. "Routed through the affected person" is replaced by "voiced to the affected person, to the group and to a friend". §3; MM1; MM2 |
| RX-04 | Kanade's 強欲 is filed as a RIVAL_INTERPRETATION of the self-sacrifice framing, compatible with sincerity, not as a pressure-tactic reading. The thesis calls others' readings competing readings, some partly supported. §3; §4; MM2; §21 |
| RX-05 | Positional rivals added: Midori's transfer-student constraint (V12 S03 P0845); Kumiko's hypothesis (V12 S04 P0354–0355) with Mayu's rebuttal (P0365–0369); practised transfer-student conduct (V14 S09 P0097). "Role mistaken for personality" is examined and listed as a failure mode. §21; MM1 and MM7 transfer limits; §23 |
| RX-06 | V14 S06 removed as a seeking-out instance; V11 S04 P0993 requalified as approach on hearing the sound. Seeking out rests on V12 S04 P0340; both Kanade encounters were by chance. MM8; §15; §18. C-24 updated |
| RX-07 | Kanade's concealed recoil is no longer booked as Mayu's error; Kumiko's visible pull-back is kept. §6.4; MM8 |
| RX-08 | Hazuki is "her" throughout. §6; §9.1; Orientation; §19 |
| RX-09 | V14 S09 P0023 (self-fault search and waiting) added to MM3. MM3's disconfirmer now names an observable. MM11 is downgraded to an observed pattern, without the circular "distress wins" arbitration. MM3; MM11; §18 |
| RX-10 | **Accepted in bounded form.** §23-A now predicts no further offers for the rest of that club season once Kumiko has asked in her own name for a full contest (observed with opportunity; cause [G]). **Declined in part:** the prediction is not extended to "the affected person" in general, because the only observed case is Kumiko (V12 S04 P0384–0395); other recipients and accepted offers stay abstentions. The §20 Kanade abstention is confined to her interior, and conduct predictions are allowed. §20; §23-A |
| RX-11 | The calibration rule and near-misses now cover competitive *rhetoric* only. Statements of serious effort (V14 S10 P0046, P0048) are in character. §12; §20; §23 |
| RX-12 | V14 S09 P0097 (girls' school; no trouble over boys; practised transfer-student conduct) and P0107 (Kitauji days enjoyable) integrated. The Kitauji interior gap is narrowed to "no scene-level interior; one summary statement". The §12 rejection of adaptiveness is narrowed to register. §1; §2; §9.3; §11; §12; §21 |
| RX-13 | Mayu's absence from the V12 S03 P0834–0850 discussion is recorded, with Hazuki's 遠慮しすぎ (P0846) and Kumiko's 遠慮ぐせ (P0849) as [C]. §17; §19; §22; new OCC-MAYU-093. R-63 and C-33 updated |
| RX-14 | Honesty cited to V12 S04 P0138 (prompt P0137). Midori's taste judgment cited to V12 S03 P0834. The P1215 hearsay has an unnamed source; Ririka is credited with the comment only. Asuka's theory is spoken on page in Kumiko's account. The thesis, §16, MM10 and §23-A name Kumiko, and transfer to other insiders is marked unsupported. §3; §5.5; MM10; §10; §16; §19; §21; §23-A |

### Self-containment review (RS)

| Item | Change made (section) or reason for declining |
|---|---|
| RS-01 | Verification markers are separated from evidence labels and defined in the Reading note. Items are relabelled by the document's key ([A] focal narration and on-page speech and acts; [B] self-reports; [C] others' perceptions). §9.1 states which locators were read. Reading note; throughout |
| RS-02 | 強欲 is defined: she is greedy for everyone's happiness; Kanade concedes on the gold result; "no winning or losing" missed that Mayu's desire was itself a stake. It is placed as a sincerity-compatible rival that ends in repair, and the text explains why it is both. §4; MM2; §18; §19; §21 |
| RS-03 | A cast table with a line per named person, full names for Kumiko and Kanade, Reina's instrument, and the soli as a euphonium–trumpet duet with Reina. Orientation |
| RS-04 | The address model gives the Japanese forms, marks forms not seen by the author, states boys' address (given name or surname + 君), reconciles it with the no-surname rule for girls, resolves Hazuki, and states that no vocative to Hashimoto or Taki is attested. §1; §13 |
| RS-05 | Setting frame: Kyoto, Kansai and national stages, the region, the gold day, the camp (V12 S03) and the placement of the V14 S06 camp night. "The break" in §16 is now spelled out as the months without band practice between retirement and the duet. Whether V12 S04 contains a second camp is not established and is stated as such. Orientation; §16 |
| RS-06 | Content given for Kumiko's middle-school audition history, the elicitation technique, the Liz story, why Kumiko guards Asuka's piece, the referent of 「べつにつかまっても構わないのに」 and the phone's two uses. **Declined in part:** the pointer to Kanade's earlier-volume history is removed rather than glossed, because it lies outside this portrait's volumes, is not load-bearing and was not checked. Kumiko's "transfer history" detail is dropped as unverified (§6.6 now says she turns the conversation back to Kumiko). The scene of Kanade praising her with irony is removed because no locator for it could be found. Orientation; §2; §6.6; §9.2; §9.3; §11; §14 |
| RS-07 | The eight offers are enumerated with locators. The mouthed ごめんね (V12 S03 P0441) and the P0390 remark are not counted; 申し訳ない (V11 S04 P0562) is part of offer 2. Numbering is aligned in §18, §19 and §22. MM1 |
| RS-08 | §4 stable traits carry validity windows: the camera refusal is club-season only; the approach to Kumiko starts at V11 S03. §4 |
| RS-09 | V11 S04 P1041 is addressed to Kanade and concerns her conduct. It is filed under MM3 and corrected in §16. MM3; §16; §18 |
| RS-10 | An evidence-gap row from the gold day to exam season, including retirement. "Nothing identified" is defined for the "not known" column. §2; §18 |
| RS-11 | §18's embarrassment is Reina's. MM9's label is [A]. §17 respects the chronology. A sentence reconciles the Seira low-ambition criticism (about placings and distinction) with her full effort there. MM9; §17; §18 |
| RS-12 | The legend defines REVEALED_NOT_NEW, UNRESOLVED_CONFLICT, AMBIGUOUS_REFERENT, UNSUPPORTED, OPEN, the preference categories, RP and name-hit coverage, notes the missing [F], and glosses Tier B, V2 and working plane. OCC IDs use one format. §22.1 decodes every OCC ID used. Reading note; §22.1 |
| RS-13 | (Recommended.) A coarse touch gradient for non-Kumiko peers is given in MM8. **Declined in part:** no general "valued insider" criterion is offered, because the record supports offers only toward Kumiko and the group; prediction for other recipients is an explicit abstention. MM8; §20; §23-A |

### Optional items adopted

- **Fidelity review.** O-01 (V14 S09 P0013, being noticed has merits): §5.3, MM5. O-02 (Kanade's V14 S10 P0049 and P0039; Kumiko's V11 S04 P0517): §5.4, MM5, MM10, §15. Not added: V14 S06 P0096 and V11 S02 P0827 (not re-read under the reading bound) and the V11 S04 P1159 smile (left for the next revision). O-03 (V12 S03 P0525): §8, MM9. O-04 (V12 S03 P0166; the ideal-self remark at P1127): §5.2. O-05 (V14 S14 P0840): §4, §18. O-06 (V12 S04 P0319): §17, §19. O-07 (counts flagged as unverified specialist outputs): §12, §15.
- **Adversarial review.** OI-01 (Kaho's three-person photo; leans toward Kumiko): MM5, §18. OI-02 (won Kansai, lost Kyoto and nationals): §3. OI-03 (Hazuki's address checked: 葉月ちゃん, V11 S04 P0093). OI-04 (V14 S10 P0049 in MM10). OI-05 (the unattributed drawings on the V12 S04 P1094 print): §12. OI-06 (honesty cross-referenced to V14 S10 P0022 and V14 S09 P0039, P0106): §10. OI-07 (V14 S03 P0018 placement, specialist-reported): §2.

### Limits carried into v0.2

- Reviewer-cited V14 paragraphs were not re-read, because V14 coverage is at the reading bound: V14 S09 P0013, P0023, P0090, P0097; V14 S06 P0057–0065; V14 S14 P0840; V14 S03 P0018. They are marked (R) where used.
- V12 S03 P0834 and P1139–1141, and V12 S04 P0319, were not re-read (V12 near the bound). They are marked (R).
- The identity of the V12 S04 P1092 print is probable [D]; V12 S04 P1072–1085 was not read.
- Whether V12 S04 contains a second camp is not established.
- Mayu's presence in V12 S03 P0814–0833 was not checked beyond a name search.
- The coordinator's message listed RF-01 to RF-08 and RX-01 to RX-10; the files contain RF-01 to RF-10 and RX-01 to RX-14. All items in the files are addressed.
