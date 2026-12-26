---
title: "Days with My Stepsister — Synthesis readiness audit"
artifact_id: GIMAI_SYNTHESIS_READINESS_AUDIT
artifact_type: audit
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: GIMAI-INITIAL
authority_scope: "State of the evidence base after V18, findings of the audit of GIMAI-SYN-01, verified timeline, table of address and count of narrators, and the readiness of each planned artifact; no reading of the work and no acceptance of itself"
source_boundary: "Japanese light-novel main volumes V01-V18 and the side volume another days (AD); anime, manga, web and YouTube material, translations and external commentary excluded; the author's essays in AD are a separate creator-statement lane, never evidence about a character"
created: 2026-12-24
last_updated: 2026-12-24
---

# Synthesis readiness audit

This audit asks one question: can the ledgers, the claim register and the readings of the closed sequential corpus carry the studies, monographs and models that the [synthesis run](../transactions/GIMAI_SYNTHESIS_RUN_01.md) plans? It answers for the evidence as a whole, for every person with a planned monograph and for every planned artifact. Two reviewers who took no part in it accepted it on 2026-12-24 after corrections, which are entered here ([last section](#review)).

The answer in short:

- No finding is Critical. Eleven matters are Major; all eleven have been corrected in the live ledgers.
- No planned artifact is blocked by the evidence. Of thirty-four, five are READY and twenty-nine READY WITH BOUNDS; the bounds are named here.
- The confidence of the corpus rests on one Japanese text and on readers of one model family. No human reader has checked the Japanese.

An author who needs only the working rules should begin with [What a later author must know](#what-a-later-author-must-know).

## Audited basis and boundary

| Item | Value |
|---|---|
| Evidence snapshot | `ebd1b5116a8b834b3809489e00a15ab6808b8ff9` |
| Audited state | `ec5106faf`; its ledgers and claim register are those of the snapshot |
| State described here | The three live ledgers with the corrections of this audit applied, 2026-12-24 |
| Source witnesses | Nineteen EPUB files. All nineteen SHA-256 values were recomputed on 2026-12-24 and agree with the [source lock](../GIMAI_SOURCE_INVENTORY_AND_LOCK.md) |
| Rules | [Method](../GIMAI_ANALYTICAL_METHOD.md) 1.4; [architecture](../GIMAI_SYNTHESIS_ARCHITECTURE.md) 1.6 |

Admitted as evidence are the main volumes V01 to V18 with their bonus stories, and from the side volume *another days* (AD) the two stories AD-S14 (read after V08) and AD-S16 (read after V13). The author's essays and jacket comments are statements of the creator; they settle nothing about a character and were not used here. Anime, manga, video, web pages, reviews, published translations and remembered knowledge of the franchise were not used by any participant.

V18 is the last volume of the corpus. Nothing in the corpus says that it is the last volume of the series. "At the end of V18" therefore means the end of the evidence.

Accepted readings, forecasts, registered conditions, transaction records and the checkpoints are frozen and were not changed. Where one of them is overtaken, this audit says so; for the checkpoint after V18 see the [erratum](#erratum-to-the-checkpoint-after-v18).

## Method and sampling

The work had four stages: examination in eleven separate lanes, integration of the findings into the ledgers by three further participants, a second reading of what the integration had left open, and this audit, written by a participant of none of these stages.

1. *Examination.* Each lane opened the Japanese passages behind the rows assigned to it, looked for counterexamples in volumes that the rows do not cite, and entered a finding with the original wording, the defect, the passage, a replacement and the consequence for later work.
2. *Integration.* Every finding was tested again at the source before a row was changed. Where lanes disagreed, the source decided and the integrator recorded why.
3. *Second reading.* One more participant read the ranges and claims that the integration had not opened in full, and compared the ledgers with one another ([result](#the-second-reading-after-the-integration)).
4. *This audit.* The decisions on the Major matters, and those that looked doubtful, were tested once more at the source. Where this audit still has a doubt, it is entered under [open points](#points-put-to-the-coordinator); the rows were not changed for it.

Severity is given as CRITICAL, MAJOR, MINOR, COVERAGE_GAP (evidence that exists and was in no row) or UNRESOLVED (the text does not decide). The disposition is ADOPTED, ADOPTED WITH QUALIFICATION, REJECTED or UNRESOLVED.

### The random samples

One lane drew its items at random, with the published seed `GIMAI-SYN-01/TIER-C/2026-12-24`, from pairs of a statement and its locator: 1,792 pairs in the ledgers and 5,209 in the readings.

| Sample | Items | Result |
|---|---|---|
| First: 104 pairs from ledgers, 42 from readings | 146 | 120 supported (82.2 percent; 95 percent interval 75.0 to 88.0); 16 with a limit of coverage; 8 with a limit of wording; 1 partly supported; 1 with an error of locator; 0 not supported (interval 0 to 2.5 percent) |
| Second: statements of several clauses | 40 | Of 30 from ledgers, 16 lacked a passage for a clause that is true; of 10 from readings, none |
| Third: rows on ordinary life | 20 | 4 limits of wording: the row was firmer than the source |

Over the 206 items no statement was found unsupported, two were partly supported, and no speaker, narrator, scene date or quotation was false. Any defect at all appeared in 26 of the first 146 items (17.8 percent; interval 12.0 to 25.0). Weighted to the ledgers, the rate is about 22 percent (standard error about 5): 15 percent coverage and 7 percent wording.

The samples show what kind of error to expect: a true sentence whose locator proves only its last clause, and a hedge lost in shortening. They do not measure interpretation. A claim can be well located and still be the weaker of two readings.

### The other selections

- *Claims.* All 38 claims were read against the source. For the claims assigned to blind reading, the passages were read and an own statement was written before the claim was opened.
- *Translation.* Eighty passages were translated anew, and the translations were closed under a checksum before they were compared with the ledgers and readings. Sixty-one agreed, thirteen agreed with a limit, six showed a defect; no sense was reversed. The passages were chosen for their weight and are no random sample.
- *Folded rows.* Thirty-six shortened rows were compared with their earlier wording: eleven chosen, twenty-five drawn by seed.
- *Editorial repair of the readings.* Of 574 changed passages, 148 were read in both versions. Locators, quotations, labels and numbers were compared by script in all twenty-one files and are unchanged.
- *Forecasts.* All 58 were counted again: 30 hits, 14 misses, 14 not scored. Of the 38 frozen with V01 to V06, 23 hit; of the 10 frozen at V10 or later, 2 hit and 6 missed. Fourteen of the 30 hits say that somebody will *not* do something. Credit is LIMITED in 18 cases, NONE in 11 and LOW in one.
- *Chronology.* A timeline of 36 events was built from the volumes before the chronology ledger was opened, and then compared. No date in the ledger had to be corrected.
- *Narrators.* The share of each narrator was counted by script, and the count was repeated by a second participant with the same result in every volume.

## Lanes, exposure and limits of independence

| Lane, by subject | Material | Findings | Major | Minor | Coverage gap | Unresolved |
|---|---|---|---|---|---|---|
| Claims, first half | GC-001 to GC-019 | 17 | 4 | 10 | 3 | 0 |
| Claims, second half, and themes | GC-020 to GC-038; nine theme questions | 20 | 2 | 11 | 7 | 0 |
| Chronology and knowledge | Timeline; 44 rows on knowledge and overlap; about 60 calendar rows | 11 | 0 | 7 | 4 | 0 |
| The pair, their agreements, focalization | Rows on Yuta and Saki; 29 agreements; 14 scenes told twice; count of narrators | 14 | 1 | 7 | 6 | 0 |
| Parents, friends, Shiori, Kudo | Persons, ties, questions; 284 rows opened | 19 | 3 | 9 | 7 | 0 |
| Kozono, Fujinami, Kikuchi, Nakamura, Yoshida | Scenes first, then rows | 15 | 0 | 11 | 3 | 1 |
| Melissa, Ruka, Mayu, Kyoka, Yume | Scenes first, then rows | 16 | 1 | 11 | 3 | 1 |
| Translation and Japanese voice | Eighty passages; voice rows; address | 15 | 3 | 11 | 1 | 0 |
| Folding, forecasts, unreviewed changes, editorial repair | See above | 10 | 0 | 8 | 1 | 1 |
| Random samples | 206 items | 11 | 0 | 9 | 2 | 0 |
| Ordinary life, material conditions, institutions | 77 of 97 rows | 8 | 0 | 5 | 1 | 2 |
| **Total** | | **156** | **14** | **99** | **38** | **5** |

The fourteen Major findings concern eleven matters, because three were found twice.

### What independence there was

- Every participant worked in a separately started context. All belong to **one model family**, Claude (Opus 5.6 as far as participants can observe it). A fresh context is not an independent reader: the same habits of reading can produce the same error twice, and agreement between lanes is weak evidence.
- **No human reader has checked the Japanese**, neither here nor in the sequential runs, and no other model family has taken part.
- Blind work was limited. The first reading of claims, the closed translations and the timeline came before the matching rows were seen. In the other lanes the scenes were mostly read before the rows, but the assignments themselves named what was in question.
- The integrators had read all lane files before they opened the source, and the author of this audit had read the lane files and the integration records as well. Their confirmation shows that a correction agrees with the passage. It is no blind second finding.
- Several contexts were shortened during the work, so that some judgments were carried forward in summary.

### What was not checked

- The volumes were not read through again. "Audited against the Japanese text" means that the passages behind the rows, the scenes around them and the passages found by search were opened. A counterexample that uses other words, or that stands in a scene no row names, can have been missed.
- Statements such as "nobody is told", "no scene shows" and "never" rest on searches by name and by word. A person who is mentioned without a name is not caught.
- Of the agreements, 29 of 62 were tested; most of those from the first volumes (GA-001 to GA-019, GA-023 to GA-030, GA-032 to GA-035) were not opened again except where another finding led to them. Of the rows on ordinary life that existed before this audit, 20 of 97 were not tested. Calendar and knowledge rows on V01 to V09 that no lane faulted were not opened by the integrators.
- Except for the ranges and claims named in the next section, the new wording of the changed rows was judged once, by the integrator who wrote it. The random samples were drawn before those changes.
- The illustrations were used only where a sampled item named one.
- The forecasts were counted and not judged anew. One hit, GF-009, is contestable by the strict reading that turned two others into misses; with it as a miss the count would be 29 hits, 15 misses and 14 not scored. No conclusion here depends on it.

### The second reading after the integration

A second reader, with no part in the lanes or in the integration, closed three remainders.

- *Ranges read only in part.* The integration of the rows on persons and ties had placed 128 locator ranges of which 1,503 paragraphs had not been read. All 128 were now read in full, in 143 pairs of range and row. Of the 128, 98 were confirmed and 30 changed in one row: 11 were only narrowed, 8 received paragraphs that had stood outside the range, and in 11 the wording was corrected ([list](#found-by-the-second-reader)). Nearly one range in four therefore needed a repair, and about one in twelve had stood behind a statement that its paragraphs did not bear, or bore only in part. Ranges outside this list were not read again.
- *Seven claims not opened before.* GC-018, GC-033 and GC-035 were revised; GC-014, GC-026, GC-029 and GC-030 stand, with counterevidence or a limit added. No confidence changed. The lanes had passed all seven as confirmed. That three of them still needed a revision shows that "confirmed" elsewhere in this audit means that no defect was found, not that there is none.
- *Agreement of the ledgers.* GC-027, GK-150 and GV-069 were adjusted; the rows on Shiori in the car, on Akiko's supposition and on the later friends agree. Five overtaken statements were searched for in all live rows, the themes, the qualification table and the text around the tables, and none was found. This was a search by words: an overtaken statement in unusual wording can have escaped it.

This reader was not blind either: the clause in the row stood beside the source. This audit also compared four clusters of rows in their final wording and found them in agreement: Akiko's supposition (GQ-016, GP-003, GR-016, GK-169), Shiori's brother (GC-034, GP-007, GQ-046), the steps of August 5 and 7 (GC-044, GA-061, GP-001, GP-002, GR-001, GR-002, GQ-029), and Yuta's reasons for coming home (GC-002, GA-057, GK-217, GR-001).

## Coverage by evidence surface

The counts were made by script on the live ledgers on 2026-12-24, after the last correction. "Passages" are distinct starting points of locators in the live text, without the row histories.

| Surface | Rows now | Added by this audit | Passages | State |
|---|---|---|---|---|
| Claims | 45 | 7 | 623 | GC-039 to GC-045 close the gap on V13 to V18; none of them had a prospective test |
| Theme questions | 10 | 1 | 92 | The evidence now reaches V18 for the themes on feeling, family, looks, housework and worry |
| Open questions | 59 | 0 | 226 | Sufficient; several are answered in part |
| Forecasts | 58 | 0 | 166 | Closed; no forecast is open |
| Persons | 37 | 0 | 845 | Sufficient for seventeen monographs, six of them narrow |
| Directed ties | 57 | 7 | 897 | GR-052 to GR-058 cover the later friends and the office |
| Agreements and boundaries | 62 | 0 | 242 | Sufficient; the early rows are the least tested |
| Ordinary life | 130 | 33 | 477 | Income, fees, rent, travel and work now have rows |
| Japanese voice | 76 | 18 | 301 | Rows now exist for every qualified person; for the later friends they rest on few scenes |
| Monograph qualification | 28 persons | 0 | 135 | 17 qualified, 11 deferred |
| Story calendar | 94 | 0 | 351 | Verified against an independent timeline |
| Narrating positions | V01 to V18, AD | Note on shares | 116 | Counted twice |
| Scenes told twice | 52 | 2 | 182 | Sufficient |
| Knowledge states | 74 | 0 | 366 | Sufficient |

Together the three ledgers cite 3,718 different passages. By volume:

| V01 | V02 | V03 | V04 | V05 | V06 | V07 | V08 | V09 | V10 |
|---|---|---|---|---|---|---|---|---|---|
| 189 | 189 | 234 | 271 | 252 | 256 | 207 | 212 | 154 | 175 |

| V11 | V12 | V13 | V14 | V15 | V16 | V17 | V18 | AD |
|---|---|---|---|---|---|---|---|---|
| 152 | 199 | 126 | 155 | 189 | 220 | 176 | 292 | 70 |

Among the main volumes V13 is the thinnest, with V11, V09 and V14 next. An author who works on the examinations, the ball games or the school festival should open those volumes and not rely on the rows alone.

## Findings register

Findings have identifiers of this audit: `RA-M` Major, `RA-N` Minor, `RA-C` coverage gap, `RA-U` unresolved, `RA-S` corrections of the second reader. Where several lanes reported the same matter, the reports are joined; the column *n* gives their number, and the numbers add up to the totals above. "Row" means the row in the live ledger, which now carries the corrected wording.

### Critical

None.

### Major

#### RA-M01. When the two first name their feeling

- **Affected rows:** GC-001 (claim, label, rival); GV-003, GV-026, GV-062.
- **Original formulation:** the feelings were first said in the hearing of the other "on August 7 of V18, before Akiko"; of V10 the row said that they "name no feeling".
- **Defect:** false by the text of V04, V08, V10 and V12.
- **Primary evidence:** Yuta says 「好き。なんだと思う」 ("I like, I love you. I think") 〔V04-015-P86〕 and loses his certainty when Saki objects 〔V04-015-P111–P112〕. In V08 she says that by the time of "brother" she had already come to like, to love him 〔V08-012-P584〕. In V10 he says 「俺が好きなのは綾瀬さんだから」 ("the one I like, I love, is you, Ayase-san") 〔V10-007-P358〕, and she answers 「言われなくてもわかってる」 ("I know that without being told") 〔V10-007-P361〕. V12 has it again 〔V12-008-P278–P306、V12-008-P433〕.
- **Correction:** the word 「好き」 ("like", "love") passes between the two from V04; in V10 Yuta's narration calls a word of two characters, which it does not print, commonplace between them 〔V10-015-P82–P83〕. What is new on August 7 of V18 is the hearer, Akiko, and the verb 「愛しています」 ("I love") 〔V18-009-P118–P122〕. That no scene shows an agreement on one word for the feeling is OBSERVATION by search, MODERATE.
- **Consequence:** both leads' monographs, their relationship study, the synthesis and every model. The old wording would let the two avoid naming their love for three years.
- **Severity and disposition:** MAJOR. ADOPTED.

#### RA-M02. "Lovers, and no longer brother and sister"

- **Affected rows:** GC-001, GR-001, GA-047; the checkpoint after V18.
- **Original formulation:** since April 30 of V14 the relation has a name, "lovers, and no longer brother and sister", tied to no place.
- **Defect:** two errors. The word "lovers" is older than V14, and the sibling relation goes on.
- **Primary evidence:** in June of V09 Yuta's narration dates it from Halloween of V05 that the two are stepsiblings and lovers at once 〔V09-002-P20〕, and at the end of V07 it had said so already 〔V07-013-P46〕. Saki uses the word of the two aloud on June 1 of V08 〔V08-012-P591、V08-012-P601〕 and in V10 〔V10-005-P171、V10-012-P316〕, Yuta in V10 〔V10-007-P421〕 and V11 〔V11-011-P175〕. On April 30 Saki gives up a form of address, 「私はもうあなたを兄さんとは呼ばないから」 ("I won't call you brother any more") 〔V14-018-P130〕, and Yuta wants 「確かな定義」 ("a sure definition") 〔V14-018-P144〕. In V18 both roles stand side by side, aloud in Saki's words 〔V18-003-P125、V18-008-P64〕 and in the narration of each 〔V18-003-P107、V18-007-P355、V18-009-P107〕; in April of V17 Yuta's narration divides them by place 〔V17-013-P331〕. After his move the sense of being siblings grows less 〔V18-008-P135–P137〕.
- **Correction:** the night of April 30 chooses the relation of lovers as the one that counts between them, and drops a word. It ends neither the kinship nor its weight.
- **Consequence:** "from siblings to lovers" as a finished change is not supported; "a second relation beside the first, chosen as the main one" is.
- **Severity and disposition:** MAJOR. ADOPTED.

#### RA-M03. Whether the two have learned to speak of their feelings

- **Affected row:** GC-001 (the part held at LOW).
- **Original formulation:** LOW, because the registered test had not raised it.
- **Defect:** a test that gave no result was used as evidence against the passages.
- **Primary evidence:** the talks of V08, V09, V12, V14, V16 and V18 〔V08-012-P513–P584、V09-002-P492–P526、V14-018-P120–P144、V16-012-P344–P362、V18-008-P79–P140〕.
- **Correction:** MODERATE. What they keep from each other prevents HIGH.
- **Consequence:** the change most often shown after V08 would otherwise be underrated.
- **Severity and disposition:** MAJOR (confidence). ADOPTED.

#### RA-M04. A third source of Saki's independence

- **Affected rows:** GC-003, GP-002, GQ-037.
- **Original formulation:** "two chief sources, anger at being looked down on and fear of debt and of leaning on someone", HIGH.
- **Defect:** the source that she names herself was missing.
- **Primary evidence:** 「お母さんの負担にならないために早く自立しなければとずっと思っていたのに」 ("though I had always thought that I must become independent soon, so as not to be a burden to my mother") 〔V03-011-P50〕. Akiko says the same of her 〔V03-006-P91〕; Yuta infers that it came first 〔V03-006-P96、V03-007-P19–P20〕; in V18 Saki derives her rule of giving from her mother 〔V18-009-P416–P423〕.
- **Correction:** three sources that the text names, without a ranking.
- **Consequence:** with two sources her independence looks like defense only; the third is care for one person.
- **Severity and disposition:** MAJOR. ADOPTED.

#### RA-M05. Shiori's brother

- **Affected rows:** GC-034, GP-007, GQ-046.
- **Original formulation:** a contradiction, HIGH: in V04 she has no older brother, in AD-S14 she has one.
- **Defect:** the two sentences are compatible.
- **Primary evidence:** 「わたしは兄がいないから」 ("since I have no older brother") 〔V04-005-P217〕 is in the present tense. In AD-S14 she *had* one 〔AD-029-P580〕, who died in the winter of her first year of middle school 〔AD-029-P605–P606〕, more than six years before that story 〔AD-029-P647〕.
- **Correction:** no contradiction. She leaves the brother unmentioned to Yuta; why is open. The other half of the row stands: 「部活仲間」 ("a friend from the club") 〔V06-005-P71〕 against no club at any school 〔AD-029-P389〕, CONTRADICTION, MODERATE. One lane had kept the first contradiction as well; the source decided against it.
- **Consequence:** an author may write that she does not tell of the brother, not that she lies.
- **Severity and disposition:** MAJOR. ADOPTED.

#### RA-M06. Giving without asking

- **Affected row:** GC-025.
- **Original formulation:** LOW to MODERATE, since the examples "stand only in Saki's sections".
- **Defect:** Yuta's own sections of V06 state the thought and carry it out.
- **Primary evidence:** a gift that he had not expected gladdens him 〔V06-005-P113–P114〕; he draws the consequence for Saki, within the limit that it must not burden her 〔V06-007-P18–P20〕; he carries it out in the restaurant 〔V06-009-P73–P81〕; she corrects her former view 〔V06-010-P43〕 and returns the surprise 〔V06-010-P117–P121〕.
- **Correction:** back to MODERATE.
- **Consequence:** a model of Yuta would otherwise only receive surprises.
- **Severity and disposition:** MAJOR. ADOPTED WITH QUALIFICATION: a passage in which Maaya pleads for surprises was moved to the rival, because Saki is not yet convinced there.

#### RA-M07. August 5 and August 7 of V18

- **Affected rows:** GP-001, GP-002, GR-001, GR-002, GA-061, GQ-029, and with them GC-044.
- **Original formulation:** on August 5 he asks her "to live with the intention of marrying", which several rows took as an agreement to live together.
- **Defect:** two steps were run together. The verb 「生きていきたい」 ("want to go on living") speaks of a life, not of a shared home.
- **Primary evidence:** 「俺は、沙季と結婚するつもりで生きていきたい」 ("I want to live my life meaning to marry you, Saki") 〔V18-008-P492〕; she says the same of herself 〔V18-008-P508〕. Where they will live is named among what is undecided 〔V18-008-P482〕. Her question whether that was a proposal gets no yes; she wants words only for that day, and a ring some day 〔V18-008-P512–P524〕. A common home is first proposed on August 7, before Akiko, and startles her 〔V18-009-P386–P399〕; Akiko gives it the name 「同棲、ということね」 ("living together, then") 〔V18-009-P472〕.
- **Correction:** an intention for a life on August 5; the proposal of a common home on August 7, left to Saki's will.
- **Consequence:** initiative and consent in V18. The old wording would let Saki agree to a shared home two days before it is proposed.
- **Severity and disposition:** MAJOR. ADOPTED.

#### RA-M08. Since when Akiko supposed it

- **Affected rows:** GQ-016, GP-003, GR-016, GK-169.
- **Original formulation:** she had known "since about winter at the latest".
- **Defect:** the winter dates a sign, not the supposition.
- **Primary evidence:** she had heard Saki drop "brother" since about the winter and thought 「もう隠す気なくなったのかな」 ("perhaps they no longer mean to hide it") 〔V18-009-P141〕, which presupposes something hidden. In April of V14 she stops Saki before a name is said 〔V14-016-P12–P19〕, and in August of V18 she takes up that advice.
- **Correction:** that the supposition is older than the winter is INFERENCE, HIGH; that she meant Yuta already in April of V14 is INFERENCE, MODERATE. The rival, that she drew both conclusions at once, is kept.
- **Consequence:** her silence between April of V14 and August of V18 becomes a conduct, and one that she had announced: she would not ask until the day came 〔V14-016-P19〕, and in August of V18 she recalls that advice herself and says that she had therefore not touched on the matter 〔V18-009-P141〕. A study that lets her notice only in the winter would be wrong in tendency.
- **Severity and disposition:** MAJOR. ADOPTED WITH QUALIFICATION (two steps of confidence).

#### RA-M09. What the parents had weighed before the marriage

- **Affected rows:** GQ-031, GQ-033, GQ-052, GP-004, GR-040.
- **Original formulation:** what trouble Taichi meant "is not said", and Akiko "does not say" that the love of the two had been talked of.
- **Defect:** true, but the question that gives Taichi's words their sense was missing.
- **Primary evidence:** Yuta asks whether someone of the other sex so near might not have disturbed their studies 〔V18-009-P223〕. Akiko answers with Taichi's words, 「うちの悠太だったら、だいじょうぶ」 ("with our Yuta it'll be all right") 〔V18-009-P224〕, and his trust that Yuta would do nothing to hurt Saki 〔V18-009-P227〕. That she had imagined 「こんな日」 ("a day like this") 〔V18-009-P213〕 may concern the couple or Saki's leaving home 〔V18-009-P458〕.
- **Correction:** the question stands in the rows. By Akiko's testimony Taichi had also said that the homes would be separated if there was even a little trouble 〔V18-009-P227〕; a like plan Saki knew from her mother in V08 〔V08-012-P26〕. That possible trouble in living together was weighed is therefore told; that a closeness of the two was meant is INFERENCE, MODERATE (GQ-031); what "a day like this" means stays open.
- **Consequence:** monographs on both parents and the study of the household. All of it is Akiko's testimony; Taichi says nothing himself.
- **Severity and disposition:** MAJOR. ADOPTED WITH QUALIFICATION.

#### RA-M10. Shiori in the car

- **Affected rows:** GR-012, GP-007, GQ-038; later GV-080.
- **Original formulation:** she asks whether the two are lovers, and why she wants to know "she does not say".
- **Defect:** the sentence that follows Yuta's answer was in no ledger and no reading.
- **Primary evidence:** after his yes, a silence, and with the car already moving, she says 「アクセル、踏ませてくれないか」 〔V10-007-P426〕, which Yuta does not understand 〔V10-007-P427〕. At her farewell in V16 the same figure returns: he is good at stopping others from stepping on the gas 〔V16-009-P149〕 and bad at stepping on it himself 〔V16-009-P138–P142〕.
- **Correction:** the sentence is entered. A feeling of her own for Yuta: LOW to MODERATE. Which wish she meant: UNRESOLVED. On the translation see RA-Q01 below.
- **Consequence:** Shiori's monograph, the study of other attachments, her model.
- **Severity and disposition:** MAJOR. ADOPTED WITH QUALIFICATION.

#### RA-M11. Yume as a teacher

- **Affected rows:** GR-050, GP-033.
- **Original formulation:** "Yume asks and does not explain".
- **Defect:** the paragraphs after the cited range refute it.
- **Primary evidence:** a question, the pupil's own answer, then the rule: 〔V17-011-P104–P131〕; 〔V18-004-P315–P364〕, with 「チラシを渡す相手のことを想像する」 ("imagine the people to whom you hand the flyer") 〔V18-004-P353〕; 〔V18-006-P46–P98〕.
- **Correction:** entered so.
- **Consequence:** any study of work and teaching.
- **Severity and disposition:** MAJOR. ADOPTED.

### Minor

| ID | Affected row | Defect and correction | Evidence | n | Disposition |
|---|---|---|---|---|---|
| RA-N01 | GC-005, GC-016, GV-002, GA-002, GA-007, GA-022 | "Brother before the parents" was called agreed in V04. Saki proposes it, takes it back and proposes something wider; the agreement on the word is INFERENCE, MODERATE, from the later practice. The two claims had supported each other | 〔V04-015-P171–P174、V05-002-P48、V07-006-P193〕 | 1 | ADOPTED |
| RA-N02 | GC-013, GC-017 | "V18 offered no occasion" is wrong: Saki gives her reasons for the old silence | 〔V18-003-P114–P119〕 | 1 | ADOPTED |
| RA-N03 | GC-008 | Counterevidence missing, among it Yuta's late word that they had been strangers | 〔V01-003-P11、V01-004-P408–P413、V18-010-P95〕 | 1 | ADOPTED |
| RA-N04 | GC-012 | A mixed case of V12 marked; two cases of V17 added; the proportion is not to be quoted | 〔V12-003-P81–P83、V17-006-P398–P399〕 | 1 | ADOPTED |
| RA-N05 | GC-015 | A passage cited in support speaks for the rival | 〔V04-004-P158–P160〕 | 1 | ADOPTED |
| RA-N06 | GC-010 | The trade of V01 stands in Saki's diary too, not in Yuta's chapters alone | 〔V01-011-P26–P27、V05-010-P64〕 | 1 | ADOPTED |
| RA-N07 | GC-009 | Observation and evaluation separated | 〔V18-009-P301–P314、V10-013-P283–P295〕 | 1 | ADOPTED |
| RA-N08 | GC-004 | The pact not to expect is dated; its later senses added | 〔V14-018-P60–P63、V18-005-P337、V18-008-P527〕 | 1 | ADOPTED |
| RA-N09 | GC-011 | Closed as withdrawn | 〔V02-009-P76、V06-013-P472〕 | 1 | ADOPTED |
| RA-N10 | GC-007 | The record of late August of V03 is kept in the head, not written | 〔V03-011-P331–P332〕 | 1 | ADOPTED |
| RA-N11 | GC-032 | LOW was too low for April 21 of V08: MODERATE for that day only; Saki's two reasons of June of V18 added; V18 marked as reconstruction | 〔V08-007-P183–P184、V08-007-P240、V18-003-P114–P118〕 | 1 | ADOPTED |
| RA-N12 | GC-021 | Strongest counterevidence entered: Yuta's own summary of the agreement of September | 〔V05-002-P20–P23、V04-015-P173〕 | 1 | ADOPTED |
| RA-N13 | GC-022 | Both halves of October of V05 are now stated | 〔V05-011-P43、V05-011-P56〕 | 1 | ADOPTED |
| RA-N14 | GC-024 | One locator and three later private thoughts of an ending added | 〔V07-007-P305–P310、V09-012-P125–P133、V10-014-P262–P264、V13-005-P284〕 | 1 | ADOPTED |
| RA-N15 | GC-028 | The course of Saki's "armor" carried on to V17 | 〔V08-004-P10–P12、V14-016-P44、V16-006-P284–P288、V17-006-P259〕 | 1 | ADOPTED |
| RA-N16 | GC-023 | One unsaid matter carried a plural; a second is added | 〔V05-010-P230–P237〕 | 1 | ADOPTED |
| RA-N17 | GC-031 | Two clauses on V09 had no locator; the narrator himself calls the denial a lie | 〔V09-002-P501–P524、V09-012-P125–P130〕 | 1 | ADOPTED |
| RA-N18 | GC-036 | The near answer of August 9 of V10 entered as counterevidence | 〔V10-015-P86、V10-013-P331〕 | 1 | ADOPTED |
| RA-N19 | GC-020 | The loss of certainty is bound to one breakfast | 〔V04-015-P111–P119、V08-012-P500–P502〕 | 1 | ADOPTED |
| RA-N20 | Five theme questions | Their evidence stopped before the decisive late passages | 〔V14-018-P141–P144、V18-007-P353–P362、V18-009-P448–P451、V18-004-P126–P130〕 | 2 | ADOPTED |
| RA-N21 | GC-002, GK-217, GR-001, GA-057 | That Yuta comes home for Saki's sake was said to be told to Akiko only. He denies it to Saki before April of V17, tells Akiko in April, and tells Saki the same night | 〔V17-010-P55–P56、V17-013-P230、V17-013-P283〕 | 1 | ADOPTED |
| RA-N22 | GK-213 | Saki's loneliness after his move is told him in part, not never | 〔V17-003-P139–P145、V18-008-P129〕 | 1 | ADOPTED WITH QUALIFICATION |
| RA-N23 | GK-212 | Taichi's advice of August of V16 is a free report by Yuta, no contradiction | 〔V16-004-P124、V16-005-P300–P302〕 | 1 | ADOPTED |
| RA-N24 | GP-001, GK-221 | Two statements on Yuta's isolation as a child stood undated side by side. Dated, with the step between them and what Saki has heard | 〔V18-005-P123、V18-007-P186、V18-007-P359、V18-009-P314、V11-009-P593–P597〕 | 3 | ADOPTED WITH QUALIFICATION |
| RA-N25 | GK-143, GK-100 | April 30 of V14 added as a telling in part | 〔V14-018-P84–P106〕 | 1 | ADOPTED |
| RA-N26 | GK-206 | Two sentences corrected, on the door on April 12 of V14 and on Akiko's words of April 25 | 〔V14-013-P167–P177、V14-014-P151–P161、V14-018-P91〕 | 2 | ADOPTED |
| RA-N27 | GC-034; checkpoint | Shiori's sentence is in the present tense (see RA-M05). The contradiction of the cards belongs to the school festival of V11 | 〔V04-005-P217、V11-010-P179〕 | 2 | ADOPTED |
| RA-N28 | GP-002 | That she cannot read feelings in novels is dated; by November of V16 it has eased (SELF_REPORT) | 〔V08-004-P240、V16-011-P79–P85、V17-006-P394〕 | 1 | ADOPTED |
| RA-N29 | GP-002, GR-049 | "She has introduced him to nobody" is overtaken at the end of November of V16 | 〔V16-011-P224–P225、V16-012-P154–P156〕 | 1 | ADOPTED |
| RA-N30 | GR-002 | "Cannot forgive herself" is not in the passage; the harder judgment comes in May of V08 | 〔V08-004-P238–P248、V08-010-P53–P64〕 | 1 | ADOPTED |
| RA-N31 | GR-002 | That she hands him a way out with almost every wish rested on one message; both ways occur | 〔V07-011-P61、V07-011-P294–P301、V16-012-P108、V18-008-P519–P521〕 | 1 | ADOPTED |
| RA-N32 | GP-002 | On losing there is one steady account of hers, not two | 〔V12-010-P334、V12-011-P218、V15-008-P137、V18-004-P278〕 | 1 | ADOPTED |
| RA-N33 | GP-002, GR-002 | Her answer of August 5 is known from Yuta's section only | 〔V18-008-P501–P508〕 | 1 | ADOPTED |
| RA-N34 | GP-003 | "No sign that she knows of Saki's anxiety about money" is contradicted | 〔V04-010-P56–P57、V06-012-P185〕 | 1 | ADOPTED |
| RA-N35 | GP-003 | Locator of Akiko's five conditions | 〔V18-009-P495〕 | 1 | ADOPTED |
| RA-N36 | GP-004, GQ-031 | Taichi's face hides one secret badly and another well; his silence proves nothing about the romance | 〔V12-004-P50–P58、V17-003-P59〕 | 1 | ADOPTED |
| RA-N37 | GP-005 | Maru as captain; two tellings of how he came to baseball, his own preferred | 〔V01-005-P46、V09-008-P61–P63、V09-013-P98–P109〕 | 1 | ADOPTED |
| RA-N38 | GP-005, GR-043, GQ-006 | Two tellings of how Maru and Maaya met | 〔V03-005-P142–P147、V14-003-P146–P153〕 | 1 | ADOPTED |
| RA-N39 | GP-006, GR-043 | The cause of the quarrel of V18 is Maaya's word, not a fact | 〔V18-006-P271–P284〕 | 1 | ADOPTED |
| RA-N40 | GK-150, GQ-037 | Further passages for the version that Saki had said she would leave home | 〔V18-009-P213–P217、V18-009-P458、V17-003-P147〕 | 1 | ADOPTED |
| RA-N41 | GC-027 | V18 was not without an occasion: Akiko speaks of helplessness, loneliness and pain in Yuta's hearing | 〔V18-009-P208、V18-009-P427、V18-009-P438〕 | 1 | ADOPTED WITH QUALIFICATION |
| RA-N42 | GR-010, GR-011, GR-043 | Names that changed after V12 | 〔V13-008-P141–P143、V14-010-P55–P57、V15-007-P244–P254〕 | 1 | ADOPTED |
| RA-N43 | GP-030 | Kikuchi and Nakamura were partly confused: who gives advice, who names Yuta how, what is told of Mayu, which question stays unasked | 〔V14-017-P54–P130、V15-003-P225–P274、V17-004-P106–P111、V18-007-P199–P204〕 | 4 | ADOPTED WITH QUALIFICATION |
| RA-N44 | GP-012 | The two lessons of Fujinami's foster mother are both placed at the beginning; they are no two stages | 〔V04-013-P351–P371、V10-013-P264–P273〕 | 1 | ADOPTED |
| RA-N45 | GR-022 | Fujinami says "Asamura-kun" from V04 to V07 only | 〔V07-003-P143、V09-004-P272〕 | 1 | ADOPTED |
| RA-N46 | GP-028 | The two descriptions of Kozono's dyed strand are no contrast of observers | 〔V15-005-P10–P36〕 | 1 | ADOPTED |
| RA-N47 | GR-045 | Envy at its passage, the farewell card, Saki's later judgment | 〔V10-008-P139–P140、V14-018-P26、V15-006-P330–P336〕 | 1 | ADOPTED |
| RA-N48 | GR-046, against GK-196 | Yuta had noticed Kozono's attachment before October of V16. GK-196 had it right and was not changed | 〔V16-009-P247–P248〕 | 1 | ADOPTED for GR-046; REJECTED for GK-196 |
| RA-N49 | GP-023 | Yoshida: plan and outcome separated; four facts | 〔V09-006-P122–P146、V09-008-P419–P421、V12-005-P62–P90、V13-009-P13–P74〕 | 1 | ADOPTED |
| RA-N50 | GL-044 | A "stable preference" rested on one sentence | 〔V05-009-P91–P94〕 | 1 | ADOPTED |
| RA-N51 | GP-022, GP-032 | Melissa: views dated; Yuta hears her a day before Saki; Ruka disputes less than the row said; the locators for Ruka's designs | 〔V07-007-P264–P282、V11-007-P307–P335、V11-007-P123、V16-004-P164–P166〕 | 4 | ADOPTED |
| RA-N52 | GP-031, GR-049 | Kyoka and Mayu: who asks for friendship; "master" returns after the concession; who takes Saki for experienced | 〔V14-014-P84–P149、V15-004-P600–P608、V17-006-P110〕 | 3 | ADOPTED |
| RA-N53 | GP-032 | Saki's hours at the office are fixed on the first day | 〔V15-004-P293–P308〕 | 1 | ADOPTED |
| RA-N54 | GR-042 | Saki drops the title for Melissa on September 23 of V11 | 〔V11-007-P264–P266〕 | 1 | ADOPTED |
| RA-N55 | GR-048, GR-049 | Two readings of Saki's marked as hers | 〔V16-008-P238–P249、V16-011-P185–P195〕 | 1 | ADOPTED |
| RA-N56 | Rows on persons and ties, shortened after V12 and V18 | Statements separated from their passages by shortening; about 1,000 locators put back or added beside their clauses | Row histories | 1 | ADOPTED |
| RA-N57 | Head of the section Voice; many rows | 「好き」 had no fixed gloss; there is a rule now | 〔V04-015-P86、V08-012-P584、V18-009-P122〕 | 1 | ADOPTED WITH QUALIFICATION |
| RA-N58 | GV-062 | "The verb for love occurs once before" holds for what the two say aloud, not for Saki's narration | 〔V10-004-P209、V10-008-P275、V12-007-P392〕 | 1 | ADOPTED WITH QUALIFICATION |
| RA-N59 | GV-045 | Casual endings belong to the narration, not to speech, and occur with both narrators | V01 to V18 by count | 1 | ADOPTED |
| RA-N60 | GV-042, GA-047, GQ-055 | "Brother" at home is a rule of place by April of V17; the count for V09 replaced by 21 paragraphs with 17 different lines, and its rule | 〔V17-013-P308–P311、V18-003-P4–P6〕 | 2 | ADOPTED WITH QUALIFICATION |
| RA-N61 | GV-009 | Shiori's names for Saki cross; no fixed rule by hearer | 〔V02-007-P376、V03-005-P244–P255〕 | 1 | ADOPTED |
| RA-N62 | GV-030, GV-046, GV-050, GV-053 | Single lines had been called patterns or baselines | 〔V05-010-P137–P140、V01-005-P439、V02-007-P54、V13-008-P263〕 | 4 | ADOPTED |
| RA-N63 | GV-015, GR-015 | Yuta's narration has the later name for Akiko once in V13 already | 〔V13-004-P20〕 | 1 | ADOPTED |
| RA-N64 | GQ-031, GQ-033 | See RA-M09 | 〔V18-009-P213–P227〕 | 1 | ADOPTED |
| RA-N65 | GP-001 | Reasons for Yuta's first job separated by who gives them | 〔V01-003-P122、V13-008-P262〕 | 1 | ADOPTED |
| RA-N66 | GP-002 | Melissa knows of the romance | 〔V11-006-P181–P186〕 | 1 | ADOPTED |
| RA-N67 | GC-007; opening note of the register | An unmet condition supports nothing | Rule | 1 | ADOPTED |
| RA-N68 | Reading of V18, first section | A marked interpretation had become a statement about the volume; bound here, the reading is frozen | See the erratum | 1 | ADOPTED as a bound |
| RA-N69 | Reading of V04, September 28 | Saki's spoken words had lost their attribution; bound here | 〔V04-015-P148、V04-015-P157、V04-015-P162–P164〕 | 1 | ADOPTED as a bound |
| RA-N70 | Opening note of the register | "Met" has one sense in claims and another in forecasts; explained | Rule | 1 | ADOPTED |
| RA-N71 | GA-021 | On September 27 of V04 work and a study group are at issue, no overlap of shifts | Row GA-021 | 1 | ADOPTED |
| RA-N72 | GL-019, GL-043, GL-056, GL-065, GL-069, GL-088, GL-094 | An attempt, guesses, a plan and a passing thought were told as habits | 〔V07-004-P151–P157、V05-011-P197、V08-007-P364、V15-007-P375–P376〕 | 1 | ADOPTED |
| RA-N73 | GR-008, GR-024 | Shinjo leaves the kind of love open; a locator moved | 〔V04-014-P240–P246〕 | 1 | ADOPTED |
| RA-N74 | GL-070 | Each habit has its own locator | 〔AD-029-P13、AD-029-P421、AD-029-P674〕 | 1 | ADOPTED |
| RA-N75 | GK-130 | A question to himself is marked as such | 〔V06-013-P74–P82〕 | 1 | ADOPTED |
| RA-N76 | Reading of V18, on dependence | Saki accepts a reason that Yuta has given and adds that it does not explain her first silence; bound here | 〔V18-008-P79–P80、V18-008-P93–P95〕 | 1 | ADOPTED as a bound |
| RA-N77 | Reading of V01, on the eggs | The exchange was understood; the omelet is no result of a misunderstanding; bound here | 〔V01-008-P40–P42、V01-010-P10、V01-010-P60–P62〕 | 1 | ADOPTED as a bound |
| RA-N78 | GL-092 | The turns at cooking in March of V13 are resumed, not new | 〔V04-003-P129、V08-005-P9–P15、V13-014-P10〕 | 1 | ADOPTED |
| RA-N79 | GL-068, GL-078 | Later states of the order at the bath and of Saki's readiness in the morning | 〔V14-015-P27、V18-007-P467、V18-010-P25〕 | 1 | ADOPTED |
| RA-N80 | GL-077, GV-081 | Need as her reason for cooking; three tellings of its beginning | 〔V08-006-P158、V06-010-P93、V10-012-P229–P232〕 | 1 | ADOPTED WITH QUALIFICATION |
| RA-N81 | GL-095 | Yuta's room in Hino dated, with its lapses and its end | 〔V16-009-P18、V16-007-P11、V17-014-P122、V18-010-P8–P11〕 | 1 | ADOPTED |
| RA-N82 | GL-015, GL-037, GL-074, GL-082, GL-084, GL-088, GL-094 | Small corrections of wording and locator | The locators now in the rows | 1 | ADOPTED |

### Coverage gaps

| ID | Row | What was missing and is now entered | Evidence | Disposition |
|---|---|---|---|---|
| RA-C01 | GC-003 | Saki's independence at the end of V18, in both directions: she fears to lean on him, and they make it a rule to rely on each other. That her fear of being a burden is the old fear of debt is not claimed | 〔V17-014-P190–P194、V18-008-P405、V18-010-P73〕 | ADOPTED WITH QUALIFICATION |
| RA-C02 | GC-002 | Yuta's reserve in V15 to V18, with the cases against | 〔V17-013-P298–P305、V17-006-P381–P386、V18-009-P386–P396〕 | ADOPTED WITH QUALIFICATION |
| RA-C03 | GC-019 | The passage that decides it: recollection of Fujinami's words, "so", and his first sentence to Saki stand one after the other. MODERATE to HIGH for Yuta | 〔V04-015-P62–P72、V05-009-P79〕 | ADOPTED |
| RA-C04 | GC-039, new | Yuta's leaving home: said before it was clearly wished; which reason weighed most is UNRESOLVED | 〔V16-006-P309–P312、V17-003-P142–P175〕 | ADOPTED WITH QUALIFICATION |
| RA-C05 | GC-040, new | Saki's office work: seeing from the other's place; no vocation is claimed | 〔V15-003-P404–P414、V18-006-P12–P21、V18-009-P334–P337〕 | ADOPTED WITH QUALIFICATION |
| RA-C06 | GC-041, new | Yuta's work and study | 〔V16-009-P329–P347、V18-005-P50–P53、V18-007-P349–P366〕 | ADOPTED WITH QUALIFICATION |
| RA-C07 | GC-042, new | Akari as a reason for telling | 〔V18-003-P95–P102、V18-009-P325–P331、V18-009-P368–P373〕 | ADOPTED WITH QUALIFICATION |
| RA-C08 | GC-043, new | The telling of Akiko, and Yuta's step beyond what had been talked over with Saki | 〔V18-009-P106–P163、V18-009-P374–P399〕 | ADOPTED |
| RA-C09 | GC-044, new | The intention to marry, without date, ring or common home | 〔V18-008-P480–P537、V18-010-P88〕 | ADOPTED |
| RA-C10 | GC-045, new | The common flat and its rules, compared with the pact of V01 (MODERATE) | 〔V18-010-P44–P101、V18-008-P527〕 | ADOPTED WITH QUALIFICATION |
| RA-C11 | GK-169 | Fujinami in April of V14 and two school friends in August of V18 among those who know | 〔V14-016-P92–P97、V18-019-P20–P46〕 | ADOPTED |
| RA-C12 | GK-211 | August and October of V16: the announcement of living alone; the evening with Kozono | 〔V16-006-P309–P312、V16-009-P225–P265〕 | ADOPTED |
| RA-C13 | GK-001 | Some days lie between the first meeting and June 7 | 〔V01-004-P27–P30〕 | ADOPTED |
| RA-C14 | GP-001, GK-221 | The step between the two statements on Yuta's childhood | 〔V18-007-P175–P190〕 | ADOPTED WITH QUALIFICATION |
| RA-C15 | GR-001, GR-002 | What each feels and says of the other in V15 to V18 | 〔V15-008-P236–P263、V17-014-P131–P136、V18-009-P118–P122〕 | ADOPTED |
| RA-C16 | GP-002, GC-004 | Saki has begun to expect something of people (SELF_REPORT) | 〔V14-014-P9–P14〕 | ADOPTED |
| RA-C17 | GA-006 | Her later judgment on the offer of V01; not shown told to him | 〔V15-004-P677–P678、V16-008-P119〕 | ADOPTED |
| RA-C18 | GK-222, GK-223, new | Two more scenes told by both: the supper of May 20 of V08, the river on July 31 of V10 | 〔V08-009-P66–P108、V08-010-P25–P65、V10-007-P311–P370、V10-008-P227–P275〕 | ADOPTED |
| RA-C19 | GP-002, GC-001 | What Saki's late sections hold beside Yuta, among it a doubt whether adjusting is always right | 〔V14-016-P23–P26、V16-011-P82–P85、V18-009-P160–P163〕 | ADOPTED |
| RA-C20 | GP-001 | Yuta as Saki sees him in V15 to V18 | 〔V15-008-P309–P332、V17-014-P131、V18-009-P307–P309〕 | ADOPTED |
| RA-C21 | GR-004, GR-006, GR-009 to GR-011, GR-013, GR-018, GR-021, GR-039, GR-041 | Ties of adults and friends that had stopped up to twelve volumes early | 〔V13-003-P42–P44、V14-015-P105、V16-005-P88–P90、V18-007-P437〕 | ADOPTED WITH QUALIFICATION |
| RA-C22 | GP-004 | Taichi's own account of why he changed; his happiness is what others see | 〔V05-010-P141–P143、V13-003-P37–P43、V01-009-P252〕 | ADOPTED |
| RA-C23 | GP-003 | Akiko where she errs or is at a loss | 〔V18-009-P271–P285、V18-009-P343–P351、V18-009-P458〕 | ADOPTED |
| RA-C24 | GP-007 | Shiori on the gap between surface and inside, a possible later step (INFERENCE, MODERATE) | 〔V09-002-P362–P386、AD-029-P138〕 | ADOPTED |
| RA-C25 | GP-011 and ties of Kudo | Her past at the university; the second half of her advice; the scenes of V10 and V11 | 〔V11-005-P146–P167、V11-005-P349–P376、V08-012-P466–P471〕 | ADOPTED |
| RA-C26 | GP-008 | Friendly memories of the birth mother beside those of blame | 〔V14-005-P429–P431、V03-005-P105、V13-003-P146〕 | ADOPTED |
| RA-C27 | GL and GV rows | Ordinary life and voice of the adults and friends after the first year | GL-117, GL-132 to GL-136; GV-075 to GV-080 | ADOPTED WITH QUALIFICATION |
| RA-C28 | GR-052 to GR-055; GL-122 to GL-126; GV-064 to GV-069 | Kikuchi, Nakamura, Yoshida, Kozono and Fujinami had no rows on ties, habits or voice | 〔V08-003-P117–P138、V14-013-P104–P146、V18-007-P175–P230〕 | ADOPTED WITH QUALIFICATION |
| RA-C29 | GP-012, GR-022, GR-023 | Fujinami's scenes of V09, V10 and V14 | 〔V09-004-P264–P308、V10-013-P288–P295、V14-016-P62–P124〕 | ADOPTED |
| RA-C30 | GP-028 | Kozono at school, at work and in her class | 〔V16-005-P225–P268、V16-009-P297–P305〕 | ADOPTED |
| RA-C31 | GP-033 | Yume in V15 and at the end of June of V18 | 〔V15-006-P56–P112、V18-004-P197–P199〕 | ADOPTED WITH QUALIFICATION |
| RA-C32 | GR-056 to GR-058, new; GP-030 | Kyoka and Mayu, Ruka and Wada, Ruka and Melissa; Nakamura and Kyoka in the row on him | 〔V14-014-P38–P43、V15-004-P85–P87、V16-004-P270–P281、V11-007-P221–P335〕 | ADOPTED WITH QUALIFICATION |
| RA-C33 | GP-031 | What the encounter in the hotel lobby changed for Mayu, in her own words | 〔V16-008-P183、V16-008-P203–P210〕 | ADOPTED |
| RA-C34 | GQ-016 | In 「隠す気」 ("mean to hide") the subject is omitted; Saki's own guess of that morning is hedged | 〔V18-009-P5–P6、V18-009-P141〕 | ADOPTED WITH QUALIFICATION |
| RA-C35 | All rows with a history | 474 locators of 3,151 in shortened cells stood in no live row. Those that carry a statement still in a row were put back, for claims and for persons and ties | Row histories | ADOPTED WITH QUALIFICATION |
| RA-C36 | Many rows | The locator at the end of a run of clauses proved its last clause only | Random samples | ADOPTED in changed rows |
| RA-C37 | GQ-023 | What Saki knows of Yuta's birth mother by V13 and V18 | 〔V13-010-P195、V18-009-P316–P317〕 | ADOPTED |
| RA-C38 | GL-102, GL-104 to GL-120 | Income, loan, wages, fees, travel, leave, and twelve further habits of the later volumes | 〔V15-004-P678–P688、V13-004-P34、V13-008-P260–P300、V16-009-P13–P19、V18-007-P449〕 | ADOPTED |

### Unresolved

| ID | Row | Matter | Disposition |
|---|---|---|---|
| RA-U01 | GP-012 | When Fujinami could no longer stay at home: since she was small, in Yuta's summary 〔V10-009-P109〕; from the beginning of middle school, in her own account 〔V04-013-P313〕 | UNRESOLVED; stated in the row |
| RA-U02 | GP-022, GP-031, GP-033 | What Melissa holds back 〔V11-006-P269–P275〕; what Mayu's look means 〔V15-004-P657–P658〕; the private life of Ruka 〔V16-008-P333–P369〕 | UNRESOLVED; left as they are |
| RA-U03 | GF-009 | Whether a weak hit is a miss | UNRESOLVED; the frozen forecast is unchanged |
| RA-U04 | GP-003 | The terms of Akiko's leave: "on leave" 〔V15-008-P276〕 and "full-time housewife" 〔V16-005-P20〕 stand side by side; no passage was found in which she gives up her post | ADOPTED WITH QUALIFICATION; both stated |
| RA-U05 | GL-073, GL-121 | How long Yuta has lived in the flat 〔V12-008-P525、V15-003-P537〕; likes and dislikes in food; rough figures | UNRESOLVED; stated in the rows |

### Found by the second reader

These corrections were made after the count of 156 and are not part of it.

| ID | Row | Correction | Evidence |
|---|---|---|---|
| RA-S01 | GR-040 | Taichi asks whether it is a date before he warns against overdoing it | 〔V02-006-P206–P211〕 |
| RA-S02 | GR-019 | Kudo tells Shiori in mockery to train her quibbling; she does not speak of herself | 〔V03-006-P235–P237〕 |
| RA-S03 | GP-011 | One couple is questioned, not several | 〔V05-013-P61–P153〕 |
| RA-S04 | GP-006 | One day in common on the trip, not two; the next day the groups part | 〔V07-010-P4–P19、V07-011-P87〕 |
| RA-S05 | GP-007 | Shiori's search for work is under way during the talk of April and does not begin after it | 〔V08-003-P183–P215〕 |
| RA-S06 | GP-003 | A question given as Saki's was her unspoken thought | 〔V08-006-P170–P172〕 |
| RA-S07 | GP-005 | Maru limits his own account of his playing in the same talk | 〔V09-013-P98–P109〕 |
| RA-S08 | GP-003 | Akiko's "rehearsal" is not explained to Yuta; Saki seems to him to understand | 〔V13-004-P42–P50〕 |
| RA-S09 | GP-001 | Yuta's license: the beginning of the summer vacation, not "late July" | 〔V15-007-P399–P406〕 |
| RA-S10 | GP-003 | Saki had written that she would be late, not that she would stay out until morning | 〔V16-004-P112–P142〕 |
| RA-S11 | GP-002 | The mark of November of V16 is described by her own act and her own word, a substitute for a ring | 〔V16-012-P409–P434〕 |
| RA-S12 | GC-018 | In V04 the name of the feeling is open between the two, not in Yuta's narration, which calls it love; the parents are the reason that Saki states, not one added later | 〔V04-015-P94–P97、V04-015-P171、V04-015-P176〕 |
| RA-S13 | GC-033 | Kudo herself asks whether this is not co-dependency, and Saki takes the word for a moment as true of herself; that Yuta's narration goes further than Kudo is withdrawn | 〔V08-012-P448、V08-012-P451、V08-013-P33〕 |
| RA-S14 | GC-035 | Telling Yuta that he looked cool is not new in V09; she had done so in V03. New is her reason | 〔V03-009-P236–P251、V03-009-P388、V09-013-P287–P291〕 |
| RA-S15 | GC-014, GC-026, GC-029, GC-030 | Counterevidence or a limit added; the claims stand | 〔V08-005-P191–P192、V07-002-P61–P65、V07-007-P327–P340、V07-012-P279–P280〕 |
| RA-S16 | GC-027, GK-150, GV-069 | Adjusted to their sister rows; Yoshida still says "Asamura" in October of V12 | 〔V06-002-P122–P124、V18-009-P458、V12-004-P141〕 |
| RA-S17 | GP-001, GP-002, GP-006, GP-007, GP-011, GR-001, GR-002, GR-004, GR-015, GR-026, GR-045, GA-014 | Nineteen locators narrowed or completed, without a change of statement | The locators now in the rows |

## Coverage gaps and what was added

Before this audit the evidence was densest where the sequential reading had asked its questions, on the two leads up to V12. Four gaps mattered for later work.

1. *The last six volumes.* Eighteen of the 38 claims cited nothing from V14 to V18. Seven claims were added: Yuta's leaving home (GC-039), Saki's office work (GC-040), Yuta's work and study (GC-041), Akari as a reason for telling (GC-042), the telling of Akiko (GC-043), the intention to marry (GC-044) and the common flat (GC-045). Each names the strongest passage against it. None was ever tested on a volume that its author did not know, so that they may not be used as examples of prediction. A tenth theme question asks what is owed to somebody who cannot yet ask.
2. *The material basis.* Income, wages, fees, rent, loan, distances and leave stood almost nowhere. Thirty-three rows on ordinary life (GL-104 to GL-136) carry them now, for the parents and secondary persons as well.
3. *The later friends and the office.* Seven ties (GR-052 to GR-058) and the voice rows for persons met since V07 (among GV-064 to GV-081) were written from the scenes. They rest on what Yuta or Saki sees and say nothing about these persons when neither is present.
4. *Evidence that only a history preserved.* The shortening of long rows had left 474 locators, in 124 rows, outside every live row. Most that bear on a live statement stand beside it again. For the rest see [How to use the locators](#how-to-use-the-locators).

Changes of confidence, all on cited passages and none by a prediction that came true:

| Raised | Lowered or withdrawn |
|---|---|
| GC-001, the feelings as a subject: LOW to MODERATE | GC-034, Shiori's brother: withdrawn as a contradiction |
| GC-019, Fujinami's words helped Yuta: MODERATE to HIGH | GC-005 and GC-016, agreement on the word "brother": to MODERATE |
| GC-025, giving without asking: back to MODERATE | GC-009: the evaluation separated from the observation |
| GC-032, the chief reason for silence, for April 21 of V08 only: LOW to MODERATE | GC-011: closed |

## Verified timeline

The table was built from the volumes before the chronology ledger was opened, and corrected at integration. Dates: **S** stated in the text, **D** derived from stated weekdays and intervals, **E** estimate. The weekdays fit 2020 (second year of high school), 2021 (third year), 2022 (first year of university) and 2023 (second year). A year is written out only once, in the caption of a photograph, 『兄と姉と妹と。２０２３・10・12』 ("Brother, sister and sister. 2023-10-12") 〔V18-010-P19〕; the years in the table are derived. "Nobody else" means that no scene shows another person being told.

| No. | Event | Story date | Deciding locators | Witnesses and tellers | Who learns, when, by what means | Reader learns |
|---|---|---|---|---|---|---|
| 1 | Yuta is told of the remarriage and meets Saki on the same evening. Outside the restaurant the two make their first agreement: 「私はあなたに何も期待しないから、あなたも私に何も期待しないでほしいの」 ("I will expect nothing of you, so I want you to expect nothing of me") 〔V01-003-P149〕 | A school day, about nine in the evening (S); no date. Some days before June 7, 2020 (INFERENCE, HIGH: preparations of 「ここ数日」 ("these last few days") 〔V01-004-P29〕) | 〔V01-003-P52、V01-003-P149〕; place 〔V14-018-P51–P55〕 | Yuta and Saki alone | Nobody else | V01-003, Yuta |
| 2 | Saki and Akiko move in | Sunday, June 7, 2020, about five in the afternoon (S) | 〔V01-004-P5、V01-004-P29〕 | All four | ― | V01-004, Yuta |
| 3 | Saki's diary. Written for June and for July 2020; the week of late August is kept only in her head, and she resolves on 「処分しよう」 ("let me dispose of it") 〔V03-011-P336〕. She writes again from September 24, 2021 | June to August 2020; from September 24, 2021 (S) | 〔V02-012-P4、V03-011-P331–P339、V11-012-P33〕 | Saki alone | Yuta: on September 15, 2021 that she once kept one, not what stood in it 〔V11-003-P319–P346、V11-004-P186–P192〕. That she writes again: nobody else | V01-011 on, Saki |
| 4 | Saki names her feeling to herself. June: 「自分でも感情に名前をつけられない」 ("I cannot give the feeling a name myself") 〔V01-011-P81〕. July 22: jealousy 〔V02-012-P4〕. Late August: 「私は彼に惹かれているのだ」 ("I am drawn to him") 〔V03-011-P28〕 | June, July 22 (S), last week of August 2020 (S for the week) | As quoted | Saki alone | Yuta: on September 28, 2020 that she has a feeling she cannot classify 〔V04-015-P157〕; on June 1, 2021 that in the time of 「兄さん」 ("brother") she had already come to like, to love him (「好き」) 〔V08-012-P584〕 | V01-011, V02-012, V03-011, Saki |
| 5 | Yuta names his: 「あ、好きだ。」 ("Ah, I like her, I love her.") 〔V03-009-P271〕. On the same evening Saki first calls him 「兄さん」 ("brother") 〔V03-009-P392〕 | Thursday, August 27, 2020 (S) | As quoted | The feeling: Yuta alone. The word: the two, next day the parents | Saki: on September 28, 2020, from him | V03-009, Yuta; her reason V03-011-P317–P320 |
| 6 | Saki refuses Shinjo; Fujinami advises Yuta at night | Sunday, September 27, 2020 (S) | 〔V04-014-P198–P222、V04-013-P362–P397〕 | Saki and Shinjo; Yuta and Fujinami | Saki: next morning that he had met the woman of the lunch, without a name | V04-013, Yuta; V04-014, Saki |
| 7 | The talk of V04. It begins with 「すり合わせをしたい」 ("I want us to adjust to each other") 〔V04-015-P68〕. He tells her of his feeling 〔V04-015-P86–P97〕 and loses his certainty when she objects 〔V04-015-P111–P112〕; she cannot say what hers is. They agree to grow closer as 「特別に距離の近い義理の兄妹として」 ("as stepsiblings who are especially close") 〔V04-015-P173〕, hidden from the parents. The words "lovers" or "going out" are not part of the agreement | Monday, September 28, 2020, morning (S) | 〔V04-015-P5、V04-015-P68–P175〕 | The two, alone at home | Nobody else | V04-015, Yuta alone; no version by Saki |
| 8 | First kiss | Saturday, October 31, 2020 (S) | 〔V05-013-P464、V05-014-P49–P63〕 | The two | Nobody else is shown learning of that evening | V05-013, Yuta; V05-014, Saki |
| 9 | Later steps in the closeness of the couple, each preceded by a spoken or shown agreement: February 16 and September 24, 2021; the night of April 30 to May 1, 2022 | As given (S) | 〔V07-005-P273–P284、V11-009-P621–P623、V15-002-P11、V15-002-P94〕 | The two | Nobody else by name; Nakamura and Kikuchi hear on April 29, 2022 of a girlfriend and a hesitation 〔V14-017-P54〕 | V07-005/006, V11-009/012, V15-002/004 |
| 10 | Taichi says to Saki that he would never deny a member of the family | Thursday, October 29, 2020 (S) | 〔V05-010-P148–P153〕 | Saki and Taichi | Yuta: early December, from Saki 〔V06-002-P90–P94〕 | V05-010, Saki |
| 11 | Birthdays: Yuta December 13, Saki December 20. 2020: supper at home on the 13th, a dinner of the two on the 20th, the family on December 24. 2021: both days under study. 2022: Saturday, December 17, the two at Hino, called by Saki before the parents a celebration with a friend; December 24 | S | 〔V06-002-P70、V06-009-P207、V06-011-P157–P160、V13-003-P64、V13-004-P4、V17-007-P287–P299〕 | As given | Whether Akiko sees through the "friend" is not told | V06, V13, V17-007, mostly Yuta |
| 12 | Nagano. Yuta defends Akiko and Saki before his grandfather | December 31, 2020 to January 1, 2021 (S) | 〔V06-017-P190–P219〕 | Grandparents, Taichi, Yuta | Saki: overhears part of it through the door 〔V06-018-P15–P23〕. Akiko: not shown told | V06-017, Yuta; V06-018, Saki |
| 13 | New Year 2021/22: the parents travel to the **Ayase** family, Yuta and Saki stay alone at home. January 2023: all four in Nagano; the grandmother speaks of 「５人家族」 ("a family of five") 〔V17-009-P4〕 | December 31, 2021 to January 1, 2022 (S); first days of January 2023 (D) | 〔V13-005-P4、V17-009-P3–P13〕 | As given | ― | V13-005, V17-009, Yuta |
| 14 | School trip to Singapore. Maaya draws the truth from Saki | February 17 to 20, 2021 (S); Maaya on the 18th | 〔V07-010-P434–P456〕 | Saki and Maaya | Maru: from Maaya, at an unstated time; Yuta learns this on March 22, 2022 〔V14-003-P126–P128〕 | V07-010, Saki |
| 15 | Saki tells Kudo. In the evening the two settle the names at home: she says "Yuta, brother", he says "Saki" | Tuesday, June 1, 2021 (S) | 〔V08-012-P303–P305、V08-012-P535–P650〕; recalled 〔V13-010-P182–P183〕 | Saki and Kudo; the two | Kudo from Saki | V08-012, Saki |
| 16 | Yuta tells Shiori, when she asks: 「綾瀬さんとは、恋人同士、です」 ("Ayase-san and I are lovers") 〔V10-007-P421〕. Saki tells Kozono, against what the two had left open. Saki hints to Akiko, with no name | July 31, August 3 and August 6, 2021 (S) | 〔V10-007-P402–P421、V10-012-P316、V10-014-P100–P215〕 | As given | Yuta and Saki each learn of the other's telling on August 9, 2021 〔V10-015-P60–P71〕 | V10-007, Yuta; V10-012 and V10-014, Saki; V10-015, Yuta |
| 17 | School festival. By then the class president and Sato know from Saki, and Yoshida from Yuta, that the two are stepsiblings | October 9, 2021 (S) | 〔V11-010-P333–P343〕 | As given | Looking back in March 2022 Yuta says that 「俺たちの関係」 ("our relationship") had been told to close friends before the festival 〔V13-008-P159〕; which relationship is not settled | V11-010, Yuta |
| 18 | Atami. Yuta proposes it on a bench on October 23; alone he puts it to the parents as a study camp on October 24; Taichi offers to advance the money. Booked as brother and sister | October 23, 24 and 30 to 31, 2021 (S) | 〔V12-007-P385–P416、V12-008-P40–P54、V12-008-P146〕 | The two; the parents know of the trip | Akiko seems to grasp the purpose at once, as Yuta judges it. The romance is not told | V12-007 and V12-008, Yuta; V12-011, Saki |
| 19 | Saki parts from her birth father, Yuta beside her | Monday, November 1, 2021 (S) | 〔V12-010-P151–P163、V12-010-P209–P271〕 | Saki, Yuta, Ito | Ito learns that Yuta is the son of the new husband, no more | V12-010, Yuta; V12-011, Saki |
| 20 | Entrance examinations. Common Test January 15 and 16; second examinations February 25 and 26; Saki's result (Tsukinomiya) March 9, one in the afternoon; Yuta's (Ichinose) March 10 | 2022 (S) | 〔V13-006-P7、V13-007-P24、V13-010-P12–P14、V13-011-P15–P22〕 | The two at home | Saki's: at once to all four. Yuta's: to Taichi at once, to Akiko in the evening | V13, Yuta |
| 21 | Saki resolves to tell the parents one day, 「カミングアウトする時」 ("the time when I come out to them") 〔V13-014-P23〕 | Friday, March 11, 2022 (D) | 〔V13-014-P3、V13-014-P20–P26〕 | Saki alone | Yuta: not shown told | V13-014, Saki |
| 22 | Akiko tells both that there may be a younger brother or sister. In private she tells Saki that both parents would bless her choice, whoever it is, and stops her as she starts to answer | Monday, April 25, 2022 (S) | 〔V14-015-P74–P107、V14-016-P11–P19〕 | The three; then Saki and Akiko | Yuta: on April 30, from Saki 〔V14-018-P85–P97〕 | V14-015, Yuta; V14-016, Saki |
| 23 | The talk of April 30 on the stair landing of the first evening. Saki herself calls a relation that is both 「兄妹でも恋人でもある」 ("both brother and sister and lovers") vague 〔V14-018-P120〕, and gives up the word "brother": 「妹として呼ばないでほしいの」 ("I don't want you to call me as a sister") 〔V14-018-P130〕; 「俺も、確かな定義が欲しい」 ("I want a sure definition too") 〔V14-018-P144〕 | The night of Saturday, April 30, 2022, after midnight (S) | 〔V14-018-P25–P60、V14-018-P128–P146〕 | The two | Nobody else | V14-018, Yuta alone |
| 24 | Saki's workplaces: bookstore from July 2020 (engaged on or shortly before July 22) to April 30, 2022; from May 2, 2022 Ruka's office, Lucca Design. Studio, under the name Ayase | S, D | 〔V02-011-P187、V14-018-P29、V15-004-P62–P93〕 | ― | Ruka and Wada know the surname Asamura from the résumé | V02-011, V15-004, Saki |
| 25 | Yuta's workplaces: bookstore from April 2019 (D, from AD-S14; in September 2021 he gives himself as in his third year there); on leave from November 2021 to April 3, 2022; last evening in the first ten days of October 2022. Then Veil Factory in Hachioji, from about the middle of October 2022 | S for the leave and for "past the middle of October"; else D | 〔AD-029-P384、V11-009-P238、V14-009-P15、V16-009-P45、V16-009-P327–P329〕 | ― | ― | V16-009, Yuta |
| 26 | Yuta announces that he means to live alone, 「俺……ひとり暮らしをしようと思うんだ」 ("I … am thinking of living alone") 〔V16-006-P311〕. He moves to Hino | The day at the sea, after the middle of August 2022 (E); the move in late September 2022 (D) | 〔V16-006-P309–P312、V16-009-P8、V16-009-P18〕 | The two; how the parents are told is not narrated | The ground "not to be outdone by Saki" is told to the reader only 〔V17-003-P150、V17-003-P175〕 | V16-006, V16-009, V17-003, Yuta |
| 27 | Kozono approaches Yuta; he refuses, apologizes and assents when she names Saki. By his own account it was the memory of his father's face that stopped him, not the thought of Saki | His last evening at the store, first ten days of October 2022 (D) | 〔V16-009-P225–P264〕 | Yuta and Kozono | Saki: not shown told. In November she notices a pause and asks; he answers 「ない。断じてない」 ("No. Absolutely not") 〔V16-012-P338〕 | V16-009, Yuta alone |
| 28 | The friends of both universities learn that the couple are stepsiblings. On the same evening Saki says of marriage 「今のところ、その予定もないし」 ("and for now there is no plan for it either") 〔V16-012-P383〕 | Saturday or Sunday, November 26 or 27, 2022 (D) | 〔V16-012-P195–P202〕 | Nakamura, Kikuchi, Kyoka, Mayu, the two | From Yuta | V16-012, Yuta |
| 29 | Akiko's pregnancy: 「妊娠しました」 ("I am pregnant") 〔V17-003-P40〕, twelfth week. The call of November 29 only asks him to come | Friday, December 2, 2022 (S) | 〔V17-003-P14、V17-003-P40–P59〕 | Akiko, Yuta, Saki; Taichi absent | Taichi: about two months earlier. Yuta and Saki together; Saki is the first to congratulate | V17-003, Yuta |
| 30 | Yuta comes home more often: offered December 2 and 17, 2022; from the second week of April 2023 regularly; about half of each week by the middle of April | S, D | 〔V17-003-P172、V17-007-P661、V17-013-P128–P136、V17-014-P122〕 | The family | Before his return he denies to Saki that it is out of regard for her 〔V17-010-P55–P56〕. In April he tells Akiko that he wants to spare Saki 〔V17-013-P230〕, and Saki that he comes home for days like this 〔V17-013-P283〕 | V17, both |
| 31 | Akari is born, Taichi alone present. Beside the child both think that the family must be told; Yuta calls it a time limit | June 2023 (S for the month) | 〔V17-015-P6、V17-015-P46–P55〕 | The family at the hospital | That Saki thinks the same is Yuta's inference | V17-015, Yuta |
| 32 | Akari comes home. On the way to the station the two agree that the parents must be told, by 「８月の頭」 ("the beginning of August") 〔V18-003-P186〕 | A Monday one week after the birth, about June 12, 2023 (E) | 〔V18-003-P3、V18-003-P25、V18-003-P145–P190〕 | The two | ― | V18-003, Yuta |
| 33 | Both state that they mean to marry: 「俺は、沙季と結婚するつもりで生きていきたい」 ("I want to live my life meaning to marry you, Saki") 〔V18-008-P492〕; she says the same of herself 〔V18-008-P508〕. No ring; one is promised. Where they will live is named as undecided 〔V18-008-P482〕 | Saturday, August 5, 2023 (S) | 〔V18-008-P165、V18-008-P492–P524〕 | The two, in the car | Akiko: August 7 | V18-008, Yuta alone |
| 34 | Akiko is told by both. She answers 「まあ、そういう話だとは思ってたわ」 ("well, I thought it would be something like that") 〔V18-009-P126〕. Yuta says that they mean to marry and proposes, for the first time, that both leave home and live together 〔V18-009-P386–P399〕, which startles Saki | Monday, August 7, 2023 (S) | 〔V18-009-P3、V18-009-P118–P141、V18-009-P469–P491〕 | Yuta, Saki, Akiko; Akari asleep | Since about the winter she had heard Saki drop "brother" 〔V18-009-P138–P141〕. That dates the sign; her supposition is older (INFERENCE, HIGH) | V18-009, Saki alone |
| 35 | **Taichi is told and consents: not narrated.** Akiko makes his consent a condition 〔V18-009-P474、V18-009-P491〕; in October the two have moved with a photograph taken at the parents' home | Between August 7 and the middle of October 2023 (INFERENCE, HIGH) | None. V18-010 and V18-019 read in full | ― | ― | Not told |
| 36 | The two move into one room and a kitchen in Ogikubo and write rules. No registration of marriage and no ring; 「まだ夫婦ではない」 ("not yet husband and wife") 〔V18-010-P98〕 | Shortly after Thursday, October 12, 2023 (D) | 〔V18-010-P8–P22、V18-010-P71–P98〕 | The two | ― | V18-010, Yuta |

No other narrator tells the events of rows 7, 23, 27, 29 and 33 (Yuta alone) and of row 34 (Saki alone).

Three things show in the table that a list of dates by volume hides. The announcement that Yuta will live alone comes in August of 2022 and, by his own account, before he had clearly wished it. Between the first kiss and the telling of Akiko lie two years and nine months. The consent of Taichi, on which the last step depends, has no scene.

## Verified table of address

Which name one uses for the other is evidence in this series, and the text comments on it. The tables give the first or the deciding passage. "First" rests on a search of all volumes for the form in lines of that speaker. The forms stand in Japanese; the most frequent ones mean:

- *Between the two:* 「浅村くん」 ("Asamura", with the suffix usual toward a male classmate), 「浅村さん」 (the same, more polite), 「綾瀬さん」 ("Ayase", polite), 「兄さん」 ("brother", to an older brother), 「悠太」 ("Yuta") and 「沙季」 ("Saki") without a suffix, 「悠太くん」 ("Yuta", familiar, with a suffix), 「悠太兄さん」 ("brother Yuta"), 「あなた」 and 「君」 (two words for "you"). 「ゆうた」 and 「さき」 are the given names in kana.
- *For the parents:* 「お母さん」 and 「母」 ("mother"), 「お義父さん」 ("father", written as a stepfather), 「義母さん」 ("mother", written as a stepmother), 「亜季子さん」 ("Akiko"), 「亜季子義母さん」 ("Mother Akiko"), 「親父」 ("Dad", rough), 「実母」 and 「実父」 ("birth mother", "birth father"), 「あの人」 ("that person").
- *For others:* 「先輩」 (senior), 「後輩」 (junior), 「師匠」 ("master"), 「妹ちゃん」 ("little sister"), 「お姉ちゃん」 ("big sister").
- *Names and further forms in the tables:* 奈良坂 and 真綾 are Maaya, 丸 Maru, 読売 and 栞 Shiori, 藤波 Fujinami, 小園 Kozono, 新庄 Shinjo, 太一 Taichi, 灯里 Akari, 伊東 Ito. 「義理の母」 is a stepmother, 「前の母」 a former mother; 「お父さん」 and 「父」 mean "father", 「あいつ」 is a rough "he", and 「後輩君」 and 「後輩ちゃん」 are "junior" with a familiar suffix. 「アサムー」 and 「ユータ」 are playful spellings of Asamura and Yuta.
- *For oneself:* 「俺」, 「僕」, 「私」 and 「わたし」 are words for "I" of different tone.

### Saki to Yuta

| From | Setting | Speech | Thought, narration, diary | Deciding locator |
|---|---|---|---|---|
| June of V01 | everywhere | 浅村くん, agreed by both on June 10 as a polite form | 浅村くん | 〔V01-004-P95、V01-007-P380〕 |
| V01 on | alone with him, weighty talk | あなた | — | 〔V01-003-P149、V14-018-P130、V16-007-P56〕 |
| V01 | thought only | — | refuses 「兄さん」 | 〔V01-011-P75〕 |
| V03 on, still in April of V14 | bookstore | 浅村さん, with polite forms | the distance is meant | 〔V03-011-P32–P33、V14-016-P127〕 |
| August 27 of V03 | first 兄さん | 兄さん | a brake on her feeling; 悠太 only as what she cannot say | 〔V03-009-P392、V03-011-P284、V03-011-P41〕 |
| to September 28 of V04 | home | 兄さん only | 浅村くん | 〔V04-002-P74、V04-003-P61〕 |
| September 28 of V04 to May of V08 | proposed and taken back in the same talk 〔V04-015-P171–P173〕, then the practice: before the parents 兄さん, otherwise 浅村くん | both | 浅村くん | 〔V04-015-P171、V05-002-P48、V06-017-P28〕 |
| January 1 of V06 | alone, night | 悠太くん, first | 浅村くん | 〔V06-018-P53〕 |
| June 1 of V08 to April of V14 | home | 悠太兄さん, also when alone, with slips to 浅村くん | 浅村くん | 〔V08-012-P630、V09-002-P25、V13-010-P202〕 |
| the same time | school, outside | 浅村くん | 浅村くん | 〔V10-012-P316〕 |
| September 24 of V11 | alone, night | ゆうた, first aloud without a suffix; again V12 as a stake, V13 in a whisper and in play | 悠太 in the diary of October 10; wish in the diary of V12 | 〔V11-009-P643、V12-010-P348、V13-004-P19、V13-010-P213、V11-012-P118、V12-011-P224–P225〕 |
| October 31 of V12 | morning after | 悠太……くん, with a break | — | 〔V12-009-P90〕 |
| April 30 of V14 | alone | gives up 兄さん; 悠太 from then on, one slip | 悠太 from the phone memo on | 〔V14-018-P130、V15-002-P34、V14-019-P8〕 |
| June of V15 | home, before Taichi | 悠太 corrected to 兄さん | 悠太 | 〔V15-005-P169〕 |
| by April of V17 | home, as a rule of place | (悠太)兄さん; at the front door 悠太 | 悠太 | 〔V17-013-P308–P310、V17-014-P219〕 |
| June of V18 | home, even when alone | 悠太兄さん | 悠太 | 〔V18-003-P4–P6〕 |
| about winter of V17 on | home, before Akiko | slips to 悠太, by Akiko's account | she believes she keeps the rule | 〔V18-009-P138–P141〕 |
| August 7 of V18 | before Akiko | 悠太兄さん taken back to 悠太 | 悠太 | 〔V18-009-P79、V18-009-P122〕 |

浅村くん in her narration, V01 to V18: 16, 28, 69, 54, 111, 111, 106, 125, 194, 175, 59, 34, 6, 41, 0, 0, 0, 0. Last use in the main text on April 28 of V14 〔V14-016-P161〕. 悠太 in V15 to V18: 103, 45, 42, 114.

### Yuta to Saki

| From | Setting | Speech | Thought, narration | Deciding locator |
|---|---|---|---|---|
| June of V01 | everywhere | 綾瀬さん | 綾瀬さん | 〔V01-007-P380〕 |
| August 24 of V03; September 28 of V04 | alone, weighty | 君; later in V08, V11, V15 | — | 〔V03-006-P451、V04-015-P72〕 |
| October 31 of V05 | alone | — | full name at the turn from sister to person | 〔V05-013-P464〕 |
| January 1 of V06 | before his grandfather | 沙季, first aloud, of her | gives the reason: she must be named as one person and family | 〔V06-017-P200–P202〕 |
| June 1 of V08 to April of V14 | home | 沙季, with frequent slips to 綾瀬さん | 綾瀬さん | 〔V08-012-P638、V09-002-P26、V11-009-P612–P615、V13-010-P176–P184〕 |
| the same time | school, shop, outside | 綾瀬さん | 綾瀬さん | 〔V10-007-P358〕 |
| September 24 of V11 | alone, night | さき, in kana | 綾瀬さん | 〔V11-009-P644〕 |
| March 1 of V13, April 25 of V14 | before the parents | 沙季 | 綾瀬さん | 〔V13-009-P643、V14-015-P89〕 |
| April 30 of V14 | alone | 沙季 | 綾瀬さん up to P126, 沙季 from P131 | 〔V14-018-P126、V14-018-P131〕 |
| V15 to V18 | everywhere | 沙季; slips to 綾瀬さん when nervous | 沙季; 綾瀬さん only for the past self | 〔V18-009-P104、V17-010-P12、V16-006-P287〕 |

In his narration (綾瀬さん / 沙季): V01 307/3, V02 255/0, V03 364/1, V04 168/0, V05 335/1, V06 302/2, V07 161/3, V08 249/1, V09 265/1, V10 210/1, V11 343/5 (a second count has 345), V12 483/5, V13 458/10, V14 268/7, V15 0/141, V16 2/263, V17 0/282, V18 1/192.

### Parents and stepparents

| Who → whom | From | Form | Deciding locator |
|---|---|---|---|
| Yuta → Akiko, face and narration | V01 to V13 | 亜季子さん | 〔V13-009-P646、V13-009-P650〕 |
| Yuta of Akiko, to others | V02, V04, V12 | 義理の母; 母 (to his teacher); お義母さん, corrected to 亜季子さん | 〔V02-005-P332、V04-009-P217、V12-007-P290〕 |
| Yuta, narration | December 20 of V13 once; from V14 on regularly | 亜季子義母さん | 〔V13-004-P20、V14-002-P4〕 |
| Yuta → Akiko, face | March 1 of V13, first | 義母さん | 〔V13-009-P647〕 |
| Yuta → Akiko, face | August 7 of V18 | 亜季子さん, stressed, before the telling; 義母さん in the proposal | 〔V18-009-P86、V18-009-P467〕 |
| Yuta → Taichi | all volumes | 親父 | 〔V13-009-P645〕 |
| Yuta of his birth mother | V03 on | 前の母, 実母, あの人 | 〔V03-005-P105、V15-003-P284、V18-007-P359〕 |
| Saki → Akiko | all volumes | お母さん; narration also 母; once あの人 | 〔V13-008-P263、V18-009-P103、V18-009-P5〕 |
| Saki → Taichi, face | V03 on, still in V13 and V17 | お義父さん | 〔V03-007-P64、V13-009-P635、V17-008-P28〕 |
| Saki of Taichi | V06 in narration; V09 aloud | 太一お義父さん | 〔V06-010-P86、V09-008-P344〕 |
| Saki of her birth father | V01 on | 父; あいつ; 実父; あのひと, 伊東さん (V12) | 〔V01-009-P309、V01-011-P64、V05-010-P129、V12-007-P266–P273〕 |
| Saki → her birth father, face | November 1 of V12 | お父さん, at the end 伊東さん | 〔V12-010-P209、V12-010-P271〕 |
| Akiko → Yuta, Saki, Taichi | all volumes | 悠太くん; 沙季; 太一さん | 〔V13-009-P648、V18-009-P138、V18-009-P147〕 |
| Taichi → Yuta, Saki | all volumes | 悠太; 沙季ちゃん | 〔V05-010-P139〕 |
| The two → Akari | V18 | Saki calls herself お姉ちゃん to her, and Yuta says he does the like | 〔V18-008-P56–P57〕 |

Address of Akiko to her face by Yuta between March 1 of V13 and August 7 of V18 is not shown (search of 義母さん and 亜季子さん in his lines). It must stay open which form was usual.

### Self-reference and others

- Yuta: 俺. Saki: 私; わたし in kana only 〔V03-009-P388〕 in speech and 〔V10-008-P206〕 in narration. Akiko: わたし; お母さん 〔V01-008-P49、V01-008-P70〕. Taichi: 僕 〔V05-010-P137〕.
- Yuta names others: 奈良坂さん, 丸, 読売先輩, 藤波さん, 小園さん, 新庄, 灯里 〔V02-005-P103、V03-004-P336、V18-003-P33〕.
- Saki names others: 真綾, 丸くん, 新庄くん, 小園さん; Shiori 読売先輩 or 読売さん in V02 and V03 〔V01-007-P343、V05-010-P50、V03-011-P120〕, 栞さん to Yuta by the end of V13 〔V13-008-P141–P143〕 and to her face in V14 〔V14-010-P57〕.
- Shiori: Yuta 後輩君 〔V01-004-P358〕; Saki 沙季ちゃん and 妹ちゃん, both also to Yuta 〔V02-007-P376、V03-005-P244–P255〕, and 後輩ちゃん in V14 〔V14-010-P55〕. Maaya: 浅村くん, 沙季 〔V02-005-P110、V02-005-P117〕.

| Who → whom | Form | Deciding locator |
|---|---|---|
| Fujinami → Yuta | 浅村さん; 浅村くん only from V04 to V07; 浅村さん again from V09 on, without an explanation in the text | 〔V04-012-P69、V07-003-P143、V09-004-P272〕 |
| Kozono → Yuta | 浅村先輩; 悠太先輩 from September 24 of V11, which Shiori remarks on at once | 〔V11-009-P375–P381〕 |
| Kikuchi → Yuta | once 浅村, then アサムー | 〔V14-013-P143、V14-017-P76〕 |
| Nakamura → Yuta | ユータ | 〔V16-012-P195、V17-004-P90〕 |
| Yoshida → Yuta | 浅村, still on October 20 of V12; 悠太 by March 1 of V13 | 〔V12-004-P141、V13-009-P13〕 |
| Kyoka → Saki | 師匠 until Saki objects in V15; afterwards 沙季, and 師匠 again as a joke | 〔V15-004-P600–P608、V17-006-P110〕 |
| Saki → Melissa | the title is dropped at Melissa's wish on September 23 of V11 | 〔V11-007-P264–P266〕 |

### What the persons say about the names

Yuta, and Saki agrees with him: a given name shows that one sees the other as a person with a self of his or her own 〔V08-012-P595–P598〕. Saki: 「悠太兄さん」 is to be farther than a given name and nearer than "brother" 〔V08-012-P627〕; "brother" is something like a title 〔V13-003-P101〕; between the two it keeps the relation vague 〔V14-018-P120–P130〕. Yuta: "brother" made him feel far from her 〔V15-003-P283〕; the new name is to keep the position of brother and sister in mind 〔V09-002-P25〕.

## Focalization

Rule of the count: paragraphs of main text under a heading that names Yuta or Saki. Headings, pictures, epigraphs, the calls without a narrator, afterwords and bonus stories are left out. Saki's part in V12 is a diary. The count was made by script and repeated with the same result in every volume.

| Volume | Yuta | Saki | Saki's share | Outside the count |
|---|---|---|---|---|
| V01 | 2,786 | 59 | 2 % | |
| V02 | 2,454 | 168 | 6 % | |
| V03 | 2,236 | 316 | 12 % | |
| V04 | 1,864 | 1,052 | 36 % | |
| V05 | 2,383 | 839 | 26 % | |
| V06 | 2,324 | 929 | 29 % | |
| V07 | 1,834 | 1,426 | 44 % | Bonus story by Saki |
| V08 | 1,394 | 1,411 | 50 % | |
| V09 | 2,194 | 1,655 | 43 % | |
| V10 | 1,750 | 1,550 | 47 % | Bonus story by Saki |
| V11 | 2,548 | 846 | 25 % | Bonus story by Saki |
| V12 | 2,752 | 187 | 6 % | Bonus story by Saki |
| V13 | 2,688 | 26 | 1 % | Sections by Maaya (54) and Maru (38); bonus story in the third person on Sato |
| V14 | 2,137 | 501 | 19 % | Bonus story in the third person |
| V15 | 1,361 | 1,413 | 51 % | Bonus story in the third person |
| V16 | 1,766 | 910 | 34 % | Calls without a narrator (121) |
| V17 | 1,889 | 885 | 32 % | Calls without a narrator (148) |
| V18 | 1,616 | 1,210 | 43 % | Bonus story by Ryoko Sato |
| **V01 to V18** | **37,976** | **15,383** | **29 %** | AD-S14 by Shiori (1,412); AD-S16 in the third person (45) |

By periods Saki tells 7 percent of V01 to V03, 34 percent of V04 to V12 and 30 percent of V13 to V18; for V14 to V18 alone it is 36 percent.

What follows from it:

- *No event has a neutral witness.* A feeling is known from the section of the one who has it. The other's section gives words, conduct and a guess.
- *Speech is the better evidence.* Of fourteen scenes told by both that were compared line by line, one holds a contradiction of fact, the serve in the volleyball match (GK-192). The fourteen are a selection and no measure of all scenes told twice.
- *Several turning points have one teller.* Yuta alone tells September 28 of V04, April 30 of V14, the evening with Kozono in October of V16 and August 5 of V18; Saki alone tells August 7 of V18. What the other felt there is known, if at all, only from later words: of the morning of V04 Saki says in June of V18 that she was glad 〔V18-003-P120〕, and of the night of V14 her note and her next section speak 〔V14-019-P3–P8、V15-004-P8–P12〕.
- *Silence of the text is not silence between the two.* When Saki has 26 paragraphs in a volume, "she does not say" means very little.
- *Everybody else is seen from outside*, except Maaya and Maru for one section each, Shiori in AD-S14 and Ryoko Sato in one bonus story. Akiko, Taichi, Kudo, Kozono, Fujinami and all later friends never narrate.

## Remaining contradictions and uncertainties

### Contradictions that stand

| Matter | The two sides | Row |
|---|---|---|
| Volleyball match of June of V09 | The serve is missed, or returned 〔V09-008-P167–P168、V09-009-P181–P187〕; the president shouts as Yuta leaves, or when he has returned | GK-192 |
| Cards at the school festival, October 9 of V11 | Two pairs, which the open cards do not allow 〔V11-010-P179、V11-012-P42–P47〕 | GK-201 |
| How Saki came to know of the film | Taichi talked of it at supper, or she asked late in the evening 〔V02-007-P76–P79、V02-011-P54–P63〕 | GK-041 |
| Walking to school together | From about Halloween of the second school year, or not before June 14 of the third 〔V15-010-P27–P33、V09-006-P35–P36〕; slight | GK-208 |
| Last evening at the bookstore, October of V16 | Past eleven, later nearly nine 〔V16-009-P87、V16-009-P97〕; "eleven" is probably a slip | GK-211 |
| Talk with Kikuchi | Yuta mentions it in the night of July 1 of V18, before its own date 〔V18-007-P3、V18-007-P277〕; slight | GK-218 |
| Whether Saki had told her mother that she would live alone | Never plainly, or insisted on 〔V06-012-P184、V08-012-P26、V18-009-P213–P217〕 | GK-150 |
| Saki's old diary | Disposed of, or not 〔V03-011-P336、V10-008-P35、V11-004-P188〕 | GQ-013 |
| Yuta's birth mother | Showed no dissatisfaction, or quarreled at home | GP-008 |
| How long Yuta has lived in the flat | 〔V12-008-P525、V15-003-P537〕 | GL-121 |
| Shiori and the club | A friend from the club, or no club at any school 〔V06-005-P71、AD-029-P389〕 | GC-034 |
| Fujinami and her foster mother | Two different lessons, both placed at the beginning 〔V04-013-P351–P371、V10-013-P264–P273〕 | GP-012 |
| Akiko's face | On August 7 of V18 Saki says that she has never seen her so much at a loss 〔V18-009-P209〕, yet remembers her distorted face in V07 and sees it darken in V10 〔V07-011-P319–P323、V10-014-P153〕; slight | GP-003 |
| Faculty of Nakamura and Kikuchi | Students of sociology by one word of Yuta's in V15 〔V15-003-P158〕; from V17 Kikuchi sits with Yuta in the seminar of the faculty of social data science 〔V17-013-P9–P24、V18-005-P30–P34〕; slight, UNRESOLVED | GP-030 |

*Yuta on his isolation* is a course of statements, not one contradiction. In December of V17 he has never strongly felt isolated 〔V17-004-P180〕, and had decided that his life needed no mother 〔V17-004-P160〕. In June of V18 he remembers loneliness, not isolation 〔V18-005-P123〕. In July, after the talk with Kikuchi, he concludes that both had been children isolated at home 〔V18-007-P186〕, and holds to it afterwards 〔V18-007-P359〕. That his view changes through that talk is INFERENCE, MODERATE; that he corrects himself is not said.

*No contradiction* was found in five matters that earlier records call one or treat as one: Shiori's brother (RA-M05); the opening of the festival in August of V16; the classes on May 3 of V15; the day of the baseball game in V15, where a day announced and a day played differ; and Taichi's advice in August of V16. The reasons for the silence before the parents are several reasons at several times, and need not be reduced to one.

### What stays open

- Whether and how Taichi was told, what he had noticed, what he said (GQ-060).
- Whether Saki learns of the evening with Kozono (GQ-057), of Yuta's reasons for moving out (GQ-058), or of the dream behind the license (GQ-056).
- What Shiori wanted to know or to say in the car, and whether she loved Yuta (GQ-038).
- Which of Yuta's reasons for leaving home weighed most (GC-039).
- Whether Maaya and Maru are reconciled at the end of V18; the cause of the quarrel is known from her alone.
- Whether, when and by whom Akari will be told (GQ-061).
- What Akiko meant by "a day like this" (RA-M09).

### Points put to the coordinator

These are doubts of this audit about wording that the integration has settled. This audit did **not** change the rows; its review decided the doubts, as stated after the table. None blocks an artifact, because the bounds below already allow for it.

| ID | Rows | Doubt | Evidence |
|---|---|---|---|
| RA-Q01 | GR-012, GQ-038, GP-007 | 「アクセル、踏ませてくれないか」 is given only as a request ("won't you let me step on the accelerator?") or as a wish. Said to the road ahead, after his yes and a silence, it can as well be a statement: "so you won't let me step on the accelerator". That fits the later figure of one who stops others from stepping on it. Both translations should stand; the confidence does not rise | 〔V10-007-P422–P427、V16-009-P138–P149〕 |
| RA-Q02 | GC-001, GP-002, GR-001 | The rows give the choice between sister and lover on April 30 of V14 to Yuta's narration only. Saki herself calls a relation that is both 「兄妹でも恋人でもある」 ("both brother and sister and lovers") vague 〔V14-018-P120〕 before she gives up the word "brother". Her part in the choice is larger than the rows show | 〔V14-018-P120–P130〕 |
| RA-Q03 | Qualification of Kikuchi; GP-030 | The deciding sentence says that Kikuchi himself takes up the coldness of November of V16 and apologizes for it. In the source he explains why girls like Mayu irritate him and apologizes for speaking ill of a friend of Yuta's girlfriend. He recalls the earlier evening and her himself 〔V18-007-P194–P202〕, but not his own coldness; GP-030 holds the link at MODERATE. The ground of the weakest case is overstated | 〔V16-012-P167–P169、V18-007-P199–P204〕 |
| RA-Q04 | Qualification of Nakamura | He is deferred because nothing that he says is tested by what he does; a review is due when a matter touches himself. In December of V17 he says "only friends", then admits a film that he had meant to keep back, says why, and confides his interest in Kyoka. The condition for a new review is partly met. Kikuchi, Kyoka, Yoshida and Nakamura should be measured alike, or the difference explained | 〔V17-004-P76–P100、V17-004-P113〕 |
| RA-Q05 | GQ-016 | The row says that Akiko speaks of certainty only with a "may". The "may" belongs to Taichi; her own certainty is presupposed in 「わたしほどの確信はないかもしれない」 ("he may not be as certain as I am") | 〔V18-009-P147〕 |
| RA-Q06 | GK-221, GP-001 | The statement of December of V17 on isolation is cited in no live row, though it is the first of the course | 〔V17-004-P157–P160、V17-004-P180〕 |
| RA-Q07 | Opening note of the claim register | "Audited against the Japanese text of all volumes" can be read as a full second reading. The passages behind the rows were opened, not the volumes read through | [What was not checked](#what-was-not-checked) |
| RA-Q08 | Run record; text after the qualification table | The run listed fourteen monographs; with Kyoka, Yoshida and Nakamura, whose qualification the review upheld or gave, there are seventeen. The ledger sends deferred persons to three studies that the run does not plan; [a home is given below](#eleven-persons-deferred) | Run record; qualification table |

The review upheld all eight doubts, and the rows and the opening note were changed accordingly. On RA-Q01 it held the statement to be the likelier reading (INFERENCE, MODERATE) and kept the request beside it; the confidence on a feeling of Shiori's did not rise.

## Readiness by person

The standard is the [self-contained character-monograph standard](../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard): evidence that converges, meaningful variation across contexts or persons, and constraints or counterexamples that rule out a generic sketch. A role, one memorable scene, or a trait that others attribute do not qualify, and prominence does not decide. A short monograph is allowed; an unknown has to be stated as unknown.

READY means that the evidence carries every main responsibility and that the bounds concern wording only. READY WITH BOUNDS means that some responsibilities cannot be fulfilled or that some conclusions are barred. BLOCKED means that work must not begin.

### Eleven persons with broad evidence

| Person | State | What carries the portrait | What it must keep to |
|---|---|---|---|
| Yuta | READY | Narrator in every volume; home, shop, cram school, university, office and Nagano; counterexamples to his reserve and his fairness (GC-002, GC-009) | From inside another person he is seen only in Saki's parts; statements on his childhood dated; reasons for moving out unranked |
| Saki | READY | Narrator of 29 percent; her independence with three sources; work, looks, study and care with a course of their own | Thin in V01 to V03, V12 and V13; what she feels on August 5 of V18 is known through Yuta only |
| Akiko | READY | Conduct toward both children, husband, baby and parents-in-law, at home and in Nagano; scenes in which she errs or is at a loss | No view from inside; her earlier life mostly in her own words; her work at the bar is reported and not shown at length; since when she supposed the romance in two steps of confidence |
| Taichi | READY WITH BOUNDS | Conduct at home, before his own father, at work by his account, and with Akari | Seen only through Yuta and Saki; nothing of his own on the romance; his consent is not narrated |
| Maaya | READY WITH BOUNDS | Friendship with Saki from V01 to V18; a section of her own; her brothers and her household | The cause of the quarrel is her word only 〔V18-006-P271–P284〕; how it ends is open |
| Maru | READY WITH BOUNDS | Friend, captain and adviser; a section of his own; two tellings of how he came to baseball | Few scenes after V14; his side of the quarrel is unknown |
| Shiori | READY WITH BOUNDS | Strong before V01 through AD-S14, good up to V16 | Love must not organize the portrait; the brother unmentioned, not denied; nothing after V16 |
| Kozono | READY WITH BOUNDS | At the store, at school, toward Saki, Shiori and Yuta; a development of her own up to V16 | Home and friends missing; the October evening only as an approach that Yuta refused, told by him alone; ends with V16 |
| Kudo | READY WITH BOUNDS | A manner of asking that is stable and has limits; a past of her own in V11 | A short monograph: few scenes, always as adviser or before an audience |
| Ruka | READY WITH BOUNDS | The strongest evidence of the office: with Saki, Wada, Yume and Melissa | Private life unknown; her judgments are about work |
| Melissa | READY WITH BOUNDS | V07 and V11, seen by both narrators | Bound to two short periods; her past is SELF_REPORT; no development may be claimed |

### Six narrow cases

A monograph on these six is justified only by what no other artifact would hold. The review of this audit decided on them before it read the reasons given here, though it knew the outcomes. It confirmed Fujinami, Mayu, Kyoka and Yoshida, confirmed Kikuchi on a corrected ground (RA-Q03), and raised Nakamura, whose deferral rested on a sentence that the source contradicts (RA-Q04). For Kyoka, Yoshida and Nakamura the deciding passages were new to the character ledger, though nothing was added to the source: those on Yoshida and Nakamura stood in the notes on the volumes, and Kyoka's answer to her own question had been cited nowhere. The same measure was applied to all three.

| Person | What a self-contained monograph could establish | What a short one must not claim |
|---|---|---|
| Fujinami | Her own course: loss, night work and night school, a study of law for people at the edge 〔V10-009-P110–P126〕. One who says that she acts for herself 〔V10-013-P318〕 and yet comes unasked; one whom Yuta relieves in his turn 〔V09-004-P283–P307〕. The studies of Yuta use her as an adviser only | Two lessons as two stages; who belongs to her family now, beyond what she says; a romantic interest; that she knows Saki is a stepsister in his home; that her diagnosis of Yuta is right |
| Mayu | One who calls the paid meetings a part that she plays, and is shaken by a glimpse of its reality 〔V16-008-P183、V16-008-P203–P210〕; an economical view of youth; a protective kind of teasing 〔V16-011-P185–P195〕 | That she has stopped: she says 「ちょっと減らしたの」 ("I cut down a little") 〔V16-008-P110〕, and Saki notes that she never said more 〔V16-008-P221〕; why she began; that she always plays somebody, which is Saki's idea 〔V16-011-P119〕; anything on her family. The matter is to be named in neutral words |
| Kikuchi | A curt player whom figures draw into a seminar 〔V17-013-P27–P36〕, who names his envy, 「まあ、嫉妬なんだけど」 ("well, it's envy") 〔V18-007-P189〕, and sees that Yuta's restraint looks like indifference 〔V18-007-P225〕 | That he was isolated at home as a fact: it is Yuta's conclusion 〔V18-007-P186〕; that he explains the coldness of V16; an interest in Mayu, which is a misunderstanding 〔V18-007-P297〕 |
| Kyoka | One who asks outright for friendship 〔V14-014-P84–P93〕, notices that she must answer her own question first 〔V14-014-P122–P126〕, apologizes at once and does it again 〔V15-004-P602、V16-008-P148–P150、V17-006-P110〕 | That a decision within the story costs her something: what she left in Fukuoka lies before it and is told half in jest 〔V14-014-P129、V14-014-P135〕; her view of Nakamura beyond one evening 〔V16-012-P194、V16-012-P208–P211〕; a family or a course of study |
| Yoshida | One who says every wish and hides his home from his girlfriend 〔V12-005-P69–P75〕; who holds back an easy comfort, because Yuta dislikes it 〔V13-009-P68〕; who takes failure without bitterness 〔V13-009-P343–P349〕 | That he told Makihara of his home, which Yuta only supposes; a general gift for reading people, which is Maaya's inference 〔V12-018-P44–P47〕; anything after V13 |
| Nakamura | One whose noise is a guard: he plans ahead against being teased, and finds that foolish with Yuta 〔V17-004-P94–P100〕; who has a theory of sharing 〔V15-003-P231〕 and a sharp reading of Yuta, which he plays down at once 〔V17-004-P108–P111〕; who gives in when Kyoka keeps to his surname 〔V16-012-P205–P210〕 | That his reading of Yuta is right; what came of his interest in Kyoka, and what she thinks of it; his lost love beyond a summary 〔V14-017-P127–P128〕; his age, of which Yuta only wonders 〔V14-017-P129–P130〕; anything after December of V17. His talk at table is to be treated in neutral words |

If one of the six is lowered later, nothing else falls: Yoshida's matter goes to the study of ordinary life, that of the other five to the study of other attachments and boundaries.

### Eleven persons deferred

| Goes to | Persons |
|---|---|
| Study of negotiation, family, intimacy and care | Yuta's birth mother, Ito (Saki's birth father), Akari |
| Study of ordinary life, material conditions and social institutions | Oyama, Sato and Makihara as friends at school; Yume, with the office; Torigoe, Mori and Aizawa, with Yuta's study and work |
| Study of other attachments and boundaries | Shinjo: his confession, the refusal and his approach to Yuta (GR-024, GR-025, GR-028, GR-029) |

The character ledger had sent some of these persons to a study of Yuta's friends, of work and teaching, or of Yuta's study and work, which the run does not plan. The table gives each a home among the planned ones (RA-Q08), and the ledger now agrees with it. The study of Akiko and Taichi also uses Ito and Yuta's birth mother, and that of the household uses Akari. A joint portrait of two persons is the study of a tie and not a monograph of either.

## Readiness by planned artifact

No artifact is BLOCKED by the evidence. An artifact that needs accepted monographs still has to wait for them; that is the order of work and no defect of the evidence.

### Specialist studies

| Artifact | State | Bounds |
|---|---|---|
| Narration, focalization and epistemic asymmetry | READY | Use the count above with its rule. Saki is thin in V12 to V14. Calls without a narrator and unnarrated weeks are to be treated as such. "Not shown telling" is no secret |
| Negotiation, family, intimacy and care | READY WITH BOUNDS | August 5 and August 7 apart (RA-M07). Taichi's side is missing. Each pact with its date and its later sense. Closeness only as consent, trust and disclosure, in neutral words. What is owed to Akari: no wording that all three accept is reached 〔V18-009-P325–P331、V18-009-P368–P373〕 |
| Japanese voice and linguistic characterization | READY WITH BOUNDS | The gloss rule. What is said apart from what is narrated: GV-007, GV-008, GV-024, GV-045 and GV-052 concern narration. A pattern needs three scenes. Secondary persons rest on few scenes and one observer. The voice is written, not performed. No human reader has checked the Japanese |
| Ordinary life, material conditions and social institutions | READY WITH BOUNDS | Figures only as listed below. A row may still turn an attempt into a habit: open the passage. A practice that is no longer mentioned is not given up. No ordinary day in Ogikubo is told after the move |

### Monographs

| Artifact | State |
|---|---|
| Yuta, Saki, Akiko | READY |
| Taichi, Maaya, Maru, Shiori, Kozono, Kudo, Ruka, Melissa | READY WITH BOUNDS, as in the table by person |
| Fujinami, Mayu, Kikuchi, Kyoka, Yoshida, Nakamura | READY WITH BOUNDS, short, as in the table of narrow cases |

### Relationship and household studies

| Artifact | State | Bounds |
|---|---|---|
| Yuta and Saki | READY | Two relations side by side from V14, no finished passage from one to the other. "Like, love" is said between them from V04. Say which of the two tells. Saki's side is thin in V01 to V03, V12 and V13 |
| Akiko and Taichi | READY WITH BOUNDS | Neither narrates. Their first winter and the decision to marry are known mostly from Akiko's words. What they weighed before the marriage is known from Akiko, and in part from Saki; that they had a closeness of the two in mind is INFERENCE, MODERATE. His consent of V18 is not told |
| The household | READY WITH BOUNDS | Akari has no view of her own. The household has five members only from June of the second university year, and loses two of them in October. No day of all five is told after October. The changes in names carry much of the evidence |
| Maaya and Maru | READY WITH BOUNDS | One section each, both in V13. The quarrel of V18 is told by her, to Saki. No end of it is told |
| Other attachments and boundaries | READY WITH BOUNDS | Shiori's feeling UNRESOLVED, with both translations of her sentence in the car. The evening with Kozono as an approach refused, without detail 〔V16-009-P225–P264〕. Fujinami without a romantic interest. |

### Full synthesis and models

| Artifact | State | Bounds |
|---|---|---|
| Full series synthesis | READY WITH BOUNDS | GC-039 to GC-045 had no prospective test. Hits of forecasts are no evidence of foresight. A reading of V18 as "principally" about one thing is an interpretation at MODERATE. The end of the corpus is not the end of the series |
| Models: Yuta, Saki | READY WITH BOUNDS | States by date, from the stranger of V01 to the partner of V18. Where the text shows no conduct, the model must say so and not fill in. Guesses about the other are guesses |
| Models: Akiko, Taichi | READY WITH BOUNDS | Built from outside only. For Taichi no reaction to the romance may be modeled as known |
| Models: Maaya, Maru | READY WITH BOUNDS | Thin after V14; both sides of the quarrel cannot be modeled |
| Model: Shiori | READY WITH BOUNDS | Ends with V16. A love for Yuta must not be a premise |

A model makes no claim to a grade of capability; that is assessed elsewhere.

## What a later author must know

**1. Readings that are overtaken.** They may still stand in frozen records.

- The two do say 「好き」 ("like, love") to each other, from V04 on. New in V18 are Akiko as hearer and 「愛しています」 ("I love") (RA-M01).
- They are lovers long before V14. Yuta's narration calls them so at the end of V07 〔V07-013-P46〕, and in June of V09 it dates this, looking back, from Halloween of V05 〔V09-002-P20〕; no talk is told in which the word was agreed then. Saki applies it to the two before him on June 1 of V08 〔V08-012-P601〕. April 30 of V14 makes that the relation that counts and drops the word "brother"; they remain brother and sister beside it (RA-M02).
- On August 5 of V18 they mean to live a life toward marriage. Living together is proposed only on August 7 (RA-M07).
- That Akiko supposed it before the winter of V17 is INFERENCE, HIGH (RA-M08). Shiori's brother is no contradiction (RA-M05). Saki's independence has three sources, not two (RA-M04). Yume does explain (RA-M11).
- Yuta comes home in V17 to spare Saki, and tells her so in April 〔V17-013-P283〕.

**2. Who tells it.** Yuta tells 71 percent, Saki 29. In V01 to V03 her share is 7 percent, in V12 six and in V13 one. Name the teller with every inner state. For the shares by volume see [Focalization](#focalization).

**3. What must not be supplied.**

- Taichi is nowhere shown to be told of the romance or to agree. His consent is Akiko's condition 〔V18-009-P474、V18-009-P491〕; that he gave it is INFERENCE, HIGH, because the two have moved by October.
- There is no wedding, no date, no ring and no registration: 「まだ夫婦ではない」 ("not yet husband and wife") 〔V18-010-P98〕.
- Saki is not shown to be told of the evening with Kozono, of why Yuta moved out, or of the dream behind the license. "Not shown" does not mean kept secret: between the exhibition and the following night the two talked many times, and what they said is not told 〔V18-009-P5〕.
- The half year that Yuta names on August 7 concerns help with Akari before they leave the home altogether 〔V18-009-P483–P485〕. The move itself comes in October.
- August 8 to October 11 of V18, about five weeks around the move of V16, and every ordinary day in Ogikubo are not narrated in the main text. One afternoon in the middle of August of V18 is told by Ryoko Sato in a bonus story; asked about her boyfriend, Saki tells nothing of what has been settled 〔V18-019-P1、V18-019-P30–P41〕.

**4. Figures.**

| Given | Not given |
|---|---|
| Saki at the bookstore: 1,200 yen an hour, about 80,000 a month as she reckons later 〔V15-004-P678〕 | Saki's pay at the office |
| Akiko: 300,000 to 400,000 a month 〔V15-004-P688〕 | Taichi's salary; only that it would keep four 〔V13-004-P34〕 |
| Fees: over 300,000 for a half-year 〔V15-003-P174–P175〕; paid to the middle of the second year 〔V18-009-P477〕 | Yuta's wages in either job; scholarships |
| Hino: rent 40,000, parking 15,000 〔V16-009-P11–P16〕 | Rent in Ogikubo, called low 〔V18-010-P11〕 |
| Ways: seventy minutes from Shibuya for Yuta 〔V14-006-P17〕; about forty from Ogikubo for each 〔V18-010-P10〕 | Who paid for the driving school and the moves |
| Taichi's leave: two months, with a falling benefit 〔V18-007-P449〕 | The exact terms of Akiko's leave |

Saki's faculty and Nakamura's age are not given either. No total may be reckoned from these figures.

**5. 「好き」.** The word covers liking and loving. Where it carries weight, print the Japanese and give both words. Use "love" alone only for 「愛する」, 「愛」, 「恋」 and 「恋愛」 ("to love", "love", "being in love", "romance").

**6. Forms of address by date.** For the full table see [above](#verified-table-of-address).

| Form | Date |
|---|---|
| 「兄さん」 ("brother"), Saki to Yuta | First on August 27 of V03 〔V03-009-P392〕; given up between the two on April 30 of V14 〔V14-018-P130〕, with a slip soon after 〔V15-002-P34〕; at home it goes on, by April of V17 as a rule of place 〔V17-013-P308–P311〕, in June of V18 even when they are alone there 〔V18-003-P4–P6〕; taken back before Akiko on August 7 〔V18-009-P122〕 |
| 「悠太くん」, 「悠太兄さん」 ("Yuta", "brother Yuta") | January 1 of V06 〔V06-018-P53〕; June 1 of V08 〔V08-012-P630〕 |
| 「ゆうた」, 「さき」 (the bare names) | September 24 of V11 〔V11-009-P643–P644〕 |
| 「沙季」 ("Saki") in Yuta's narration | From the night of April 30 of V14; before it 「綾瀬さん」 ("Ayase") 〔V14-018-P126–P131〕 |
| 「義母さん」 ("mother", as a stepmother), Yuta to Akiko | March of V13 〔V13-009-P647〕; on August 7 of V18 〔V18-009-P467〕 |

**7. Contradictions.** Keep those [listed above](#contradictions-that-stand) and do not explain them away. Do not add the five that are none.

**8. Confidence.** Take it from the cited passages. "Not met", "no scene shows" and a forecast that came true support nothing by themselves. GC-039 to GC-045 were written with the whole corpus known.

### How to use the locators

- A locator is `volume-document-paragraph`, for example 〔V18-008-P492〕. It names a paragraph of the Japanese file, not a page.
- Open the passage before using a row. In long sentences the locator at the end may prove only the last clause. Of the first random sample 18 percent had a defect of some kind, mostly this one.
- Long rows were shortened after V06, V12 and V18. If a statement in a row has no passage, look in the row history for the entry of the same row whose reason begins "Folded after V18", "Folded after V12", "Folded after V06" or "V07". The locator there is still valid. Changes of this audit begin "Audit GIMAI-SYN-01".
- The histories stand beside the ledgers: `GIMAI_CHARACTER_LEDGER_ROW_HISTORY.md` and `GIMAI_CHARACTER_LEDGER_ROW_HISTORY_02.md`, `GIMAI_CHRONOLOGY_LEDGER_ROW_HISTORY_01.md`, `GIMAI_CLAIM_REGISTER_ROW_HISTORY_01.md`.
- An old wording in a history is evidence for where a passage stands and not for what is held now.
- If a reading and a live row differ, the row holds. If a row and the source differ, the source holds, and the difference is reported.

## Erratum to the checkpoint after V18

The [checkpoint](../transactions/GIMAI_CHECKPOINT_V18.md) is closed and was not edited. The following lines are overtaken.

| Place in the checkpoint | Line, quoted | What holds now | Evidence |
|---|---|---|---|
| "GP-003 and GQ-016" | "MODERATE is right in both places." | That Akiko's supposition is older than the winter: HIGH. That she meant Yuta in April of V14: MODERATE. The translation "they no longer mean to hide it" supplies a subject that the Japanese leaves out | 〔V14-016-P12–P19、V18-009-P141〕 |
| Qualification | "Fourteen are qualified and fourteen deferred." | Seventeen and eleven. This audit raised Kyoka and Yoshida, its review Nakamura; see the narrow cases | 〔V14-014-P84–P126、V13-009-P68、V17-004-P76–P100〕 |
| Ten things, no. 1 | "For ten conditions V18 offered no occasion at all" | Not so for GC-008, GC-013, GC-017 and in part GC-027. That a condition is not met still supports nothing | 〔V18-010-P95、V18-003-P114–P119、V18-009-P208〕 |
| No. 2 | "No claim has risen since V12." | True of the tests. This audit raised four on their passages: a part of GC-001, GC-019, GC-025, and GC-032 for one day | [Changes of confidence](#coverage-gaps-and-what-was-added) |
| No. 4 | "GC-002 says nothing of V15 to V18" | It now does | 〔V17-013-P298–P305〕 |
| No. 9 | "Apart from GC-034 every claim is about the two leads." | GC-042 and GC-043 also concern Akari and Akiko | 〔V18-009-P325–P331〕 |
| What is settled | "the two settle that they are a couple and not brother and sister to each other" | They settle which relation counts and drop a word; both relations go on | 〔V14-018-P130、V18-003-P107、V18-009-P107〕 |
| What is settled | "Each says to the other that he or she means to live with the intention of marrying" | Correct if "live" means a life. A common home is first proposed on August 7 | 〔V18-008-P482、V18-008-P492、V18-009-P386–P399〕 |
| Contradictions | "Shiori has no older brother in V04 and has one in AD-S14" | No contradiction. The friend from the club stands | 〔V04-005-P217、AD-029-P605–P606〕 |
| Contradictions | "the cards at the study camp (GK-201)" | The cards at the school festival of October 9 of V11 | 〔V11-010-P179〕 |
| Contradictions | "Small contradictions of date and hour in V15, V16 and V18" | Those that stand are in the [table above](#contradictions-that-stand). For May 3 and the game of V15 and the festival of V16 none is compelled | 〔V15-007-P30、V16-004-P157、V16-005-P53〕 |
| Contradictions | "Yuta's two accounts of his childhood" | A course of three dated statements with a step between them | 〔V17-004-P180、V18-005-P123、V18-007-P186、V18-007-P359〕 |
| Contradictions | "The reasons for silence toward the parents" | Several reasons at several times; Saki's own reasons of June of V18 belong to them. No contradiction | 〔V18-003-P114–P118〕 |
| Role gaps | "No ties are kept between Yuta and Kikuchi, Ruka and Melissa, or Kyoka and Mayu" | GR-052 to GR-058 hold them, and there are voice rows for the persons met since V07 | The rows |
| Role gaps | "None of the fourteen monographs exists." | Seventeen are due, and none exists yet | Qualification table |

*Accepted readings.* They are frozen as well, and five passages are to be read with a bound: the opening of the reading of V18 ("V18 principally depicts …"), which is an interpretation at MODERATE; its sentence on August 5, as above; its passage on dependence, where Saki accepts a reason that Yuta has given and adds that it does not explain her first silence 〔V18-008-P79–P80、V18-008-P93–P95〕; the passage of the reading of V01 on the eggs, where the exchange had been understood 〔V01-008-P40–P42、V01-010-P60–P62〕; and the paragraph of the reading of V04 on September 28, where words that Saki speaks stand without her name 〔V04-015-P148、V04-015-P157、V04-015-P162–P164〕.

## Acceptance judgment

This audit proposed, and its review confirmed, to **accept the evidence base as sufficient for the planned studies, monographs, synthesis and models, within the bounds of this audit**, on these grounds:

1. No finding is Critical. In the random samples no statement was found without support, and no speaker, narrator, date or quotation was false. The samples were drawn before the corrections were written; the independent review found in the new wording two false dates (GC-021, GC-042) and one locator that did not bear its clause (GR-007), and in this text one wrong speaker, and had them corrected.
2. The eleven Major matters are corrected in the live ledgers. Their deciding passages were opened by a lane, by an integrator and by the author of this audit.
3. The timeline, the table of address and the count of narrators were made or repeated apart from the ledgers and agree with them.
4. No planned artifact is blocked. Of the thirty-four, five are READY: the study of narration, the monographs of Yuta, Saki and Akiko, and the study of Yuta and Saki. Twenty-nine are READY WITH BOUNDS. The bounds are part of the acceptance; an artifact that leaves them needs a new finding first.

The basis for authorship is the ledgers in the state in which this audit is committed, not the evidence snapshot by itself.

What the acceptance would *not* say: that the Japanese has been checked by a human reader, that the volumes were read a second time from beginning to end, that the remaining rows are free of the minor defects that the samples lead one to expect, or that any interpretation has been confirmed by an independent mind.

## Review

**Accepted on 2026-12-24.** Two reviewers, who had taken no part in the lanes, the integration, the second reading or this text, chose diagnostic passages from the source before they opened the audit. One tested claims, chronology, voice, ordinary life and method, the other people, ties, qualification and readiness. Both judged that the audit could be accepted after listed corrections. They found nothing Critical and four Major matters, all corrected in the ledgers and here. What they tested, what they found and how each finding was answered is in the [review record](../transactions/GIMAI_SYN_REVIEW_PHASE_I.md).

This audit is frozen from here on. Later corrections go to the ledgers and to dated records, and not into this text.
