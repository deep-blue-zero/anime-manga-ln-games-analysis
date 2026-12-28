---
title: "Style of Hiroshi Nohara's Lunch — claims and revisions"
series: hiroshi-noharas-lunch
artifact_id: HNL_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: HNL-G1
version: "1.2"
status: canonical
authority_scope: "Claim, revision, question and forecast records through V01, with their schemas and controls"
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V15-W01; admission state is owned by the entrypoint"
canonical_home: series/hiroshi-noharas-lunch/HNL_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 12 / 10 / 18 (two open) |
| Admitted source horizon | V01 |
| Intertext claims accepted | 0 |
| Parent-work, adaptation or outside restaurant claims | OUT_OF_SCOPE |

## Schemas

Claim: `claim_id | proposition | domain | witness | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/ledger_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use HNL-C0001 onward; domains CHARACTER, KNOWLEDGE, RELATIONSHIP, REGISTER, FORM, FOOD, VENUE, PRINCIPLE, CONTEXT, ETHICS, INTERTEXT. Status applies to the claim's stated horizon and to nothing later: SUPPORTED, when the claim has survived independent review and explains more than its strongest rival; PROVISIONAL, when a live rival explains comparable evidence; OPEN, when the evidence does not decide; CONTRADICTED. CONTESTABLE is retired because it was never distinguished from PROVISIONAL. Confidence is stated separately.

A row is for a proposition that a later volume can test or that later synthesis must cite. An interpretation confined to one chapter stays in the reading. A falsifier names evidence still to come. Identifiers keep their printed form: claims, revisions, questions, predictions and people have no hyphen before the number, and all other records have one. Numbers local to a checkpoint carry the volume when cited here, as in `V01/C-01`.

An INTERTEXT claim states what a supplied page itself marks as a reference to another work (a printed title, a credit, a visible quotation) and what it does within this work, with its locator. A person who acts in a chapter is a person of this work and needs no INTERTEXT claim; deciding otherwise would require knowledge of the parent work. The parent work itself is not evidence: no INTERTEXT claim asserts consistency or divergence with the parent work, and no parent-work fact enters any other claim, unless a parent-work witness lane is admitted under an owner-defined comparison scope.

A FOOD or VENUE claim rests on page evidence alone. It cannot assert how a real dish tastes, whether a real establishment exists or matches the page, or what anything costs outside the depicted situation.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact.

Question: `question_id | opened_horizon | issue | competing_answers | diagnostic_requirement | affected_claims | disposition/adjudications`. An evidence obligation that passes from one volume to a later one is entered here, so that it does not remain only in a frozen checkpoint.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. The reviewer adjudicates; where the principal has done so, the record says so. A forecast needs a live question and a real occasion, no number is fixed per chapter, and a forecast that nothing earlier will be mentioned is not made without a foreseeable occasion for the mention. A forecast made by an analyst who already knows the outcome from the parent work, an adaptation or an outside summary is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success.

The records below stand at the end of V01. Full arguments are in the [V01 deep reading](readings/HNL_V01_DEEP_READING.md); dispositions are in the [V01 checkpoint](checkpoints/HNL_V01_CHECKPOINT.md).

## Claims

Witness for every row: HNL-JP-V01-W01.

| Claim | Proposition | Domain | Unit; horizon | Label; confidence | Warrant and locators | Counterevidence | Strongest alternative | Falsifier | Reading | Status; latest revision |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-C0001 | Hiroshi's code is made for the occasion. In every chapter but the fifth he states a rule, a ground or a vow, mostly in private and in enlarged language, and through it he makes his own a lunch that circumstance and other people have helped to shape. The standards are often sensible and mostly followed, but he does not cite them from one lunch to the next, and in ch. 2 and 3 they give way when talk or an idle wait intervenes | PRINCIPLE | V01; volume end | INFERENCE; MODERATE | the ground for finishing changes although the earlier rule would still apply (i0019 P3, i0033 P1), and flexibility is praised after constancy is abandoned (i0028 P6, i0030 P1, P3); two binding standards give way (i0030 P1, i0045 P4); dish or shop from others before any ground in ch. 5, 7, 9; the lunch decided or changed from outside in seven chapters and repaired by him in six; principles almost entirely private; none of the three general rules returns as a rule, while the other ten concern one kind of dish or one meal and had no second occasion; HNL-SP-0001 to HNL-SP-0018 | a stated criterion precedes a good lunch in ch. 1, 3 (first servings), 4, 6, 8, 9, as often as a disturbance precedes a principle; the idea of not giving up returns in ch. 9 | the opening boast of situational judgement is broadly true and the maxims are play around real competence | named standards return from lunch to lunch and settle choices in advance, or most later lunches are chosen on a ground he states and run without a change from outside | [section 4](readings/HNL_V01_DEEP_READING.md#4-governing-thesis-and-competing-thesis) | PROVISIONAL; HNL-R0003 |
| HNL-C0002 | Of thirteen selected statements that commit him to something about his lunch, nine are followed, four of them after nearly lapsing or with help, and four are broken by two acts in ch. 2–3. Right-choice statements (5 of 7) and staying-the-course statements (4 of 6) fare alike | PRINCIPLE | V01; volume end | OBSERVATION of wording and conduct HIGH; classification INFERENCE MODERATE | table and rule of selection in the reading; i0030 P1, i0045 P4 | a selection and not a rate: plain decisions and smaller reasons are left out, and one such decision is dropped at once (i0007 P3–P4); the sorting of single rows can be disputed | he is reliable once food is before him (four of four), a plot effect of late resolutions | later volumes in which one of the two kinds is regularly kept and the other regularly broken | [section 6](readings/HNL_V01_DEEP_READING.md#6-choice-and-conduct) | PROVISIONAL; HNL-R0004 |
| HNL-C0003 | His monologue is dependable about hunger, pain and delight and undependable about motives, spectators and the state of the world | CHARACTER | V01; volume end | INFERENCE; HIGH for the errors, MODERATE as a trait | five firm assertions wrong in ch. 1, 2, 4, 5; one overtaken in ch. 3; HNL-K-0001 to HNL-K-0003, HNL-K-0008 | two guesses about others are plausible and not refuted: the soba shop lives by deliveries (i0012 P3–P4), and a section chief ordered very hot curry out of vanity (i0028 P4); fears are not assertions | errors are the gag's requirement | later volumes in which his guesses about others are regularly confirmed | [section 4](readings/HNL_V01_DEEP_READING.md#4-governing-thesis-and-competing-thesis) | SUPPORTED |
| HNL-C0004 | He keeps principles and harsh judgements almost entirely private, is brief and polite to staff, blunt only to juniors and unfinished before Misae | REGISTER | V01; volume end | OBSERVATION HIGH; INFERENCE MODERATE as a rule | HNL-X-0002 to HNL-X-0006; HNL-D-0008, HNL-D-0012, HNL-D-0013 | a norm is told to Kawaguchi (i0110 P5–P6), a destination to juniors (i0137 P6), a declaration to Misae in writing (i0100 P7) | ordinary workplace and family manners | a maxim told to staff, family or a superior | [section 9](readings/HNL_V01_DEEP_READING.md#9-japanese-expression) | SUPPORTED |
| HNL-C0005 | The marriage shows attachment on both sides; Misae usually announces dinner, but she grants a request and gives way to the child in ch. 9; his spoken answers are weaker than his feelings | RELATIONSHIP | V01; volume end | INFERENCE; HIGH for attachment, MODERATE for authority | HNL-D-0001 to HNL-D-0010 | little direct speech between them is shown | messages about dinner are closing devices | indifference or habitual fear shown in ordinary time together | [section 8](readings/HNL_V01_DEEP_READING.md#8-people-and-directed-relationships) | SUPPORTED |
| HNL-C0006 | Haruka is right about the quality of his first look and wrong about its object and about every later cause; neither learns the other's half | KNOWLEDGE | V01 ch. 5 | INFERENCE; HIGH | i0070 P1–P4, i0074 P2–P5, i0083 P2, i0084 P3–P5; HNL-K-0005, HNL-K-0006 | one tilt of the head, perhaps at the plate (i0077 P6) | a joke about an over-anxious woman | a panel that shows him desiring Haruka, or his interest in her colleague as innocent | [ch. 5](readings/HNL_V01_DEEP_READING.md#ch5-第5話-ハンバーガーの流儀-i0069i0084) | SUPPORTED |
| HNL-C0007 | The junior who proposes ramen in ch. 9 is Kawaguchi | CHARACTER | V01 ch. 9 | INFERENCE; HIGH | drawing: build, cheeks, lock, striped tie (i0102, i0105 P1, i0137 P3–P6); っす | not named; 僕ら and センパーイ fit any junior | a stock junior | the page names the man otherwise | [section 8](readings/HNL_V01_DEEP_READING.md#8-people-and-directed-relationships) | SUPPORTED as an inference |
| HNL-C0008 | Serving the same order twice and stopping his commentary join the present dry curry to a remembered loss | FORM | V01 ch. 6 | OBSERVATION HIGH for repetition and silence; design INFERENCE LOW to MODERATE | HNL-F-0006, HNL-F-0007; i0090–i0100 | glass and tray are ordinary café drawing; he recovers in a page | a nostalgia story with stock heartbreak | a routine service elsewhere with the same set of features | [ch. 6](readings/HNL_V01_DEEP_READING.md#ch6-第6話-ドライカレーの流儀-i0085i0100) | PROVISIONAL |
| HNL-C0009 | Ch. 1–4 close by puncturing his satisfaction and ch. 5–9 leave it intact or restore it | FORM | V01; volume end | OBSERVATION; HIGH. Meaning UNRESOLVED | i0020, i0036, i0052, i0068; i0084, i0100, i0116, i0132, i0148 | ch. 5 moves the distress to Haruka | variation in a short series | not applicable to the count; a later volume tests continuation | [section 6](readings/HNL_V01_DEEP_READING.md#6-choice-and-conduct) | SUPPORTED as description |
| HNL-C0010 | Being seen matters to him, as a threat and as a hope, beyond the attention the pages show | CHARACTER | V01; volume end | INFERENCE; MODERATE | HNL-FP-0004; HNL-K-0002, HNL-K-0003, HNL-K-0006 | no such thought in ch. 4; in ch. 3 his family does find him | comic self-consciousness | later meals before others without any such thought | [section 7](readings/HNL_V01_DEEP_READING.md#7-the-working-day-and-ordinary-life) | SUPPORTED |
| HNL-C0011 | In ch. 8 he lacks a place more than he lacks company | CHARACTER | V01 ch. 8 | INFERENCE; HIGH | i0126 P3–P5, i0128, i0132 P1–P4 | he calls himself alone (i0126 P5) | a homesick man's lunch | a wish for a companion, or contentment while eating at the wall | [ch. 8](readings/HNL_V01_DEEP_READING.md#ch8-第8話-焼きそばの流儀-i0117i0132) | SUPPORTED |
| HNL-C0012 | One sign of dismay, the blacked-out eyes, serves unequal events in all nine chapters and so shows disproportion | FORM | V01; volume end | OBSERVATION HIGH (at least 23 panels); effect INFERENCE MODERATE | HNL-F-0003 | used seriously at i0099 P7–P8 and i0124 P5 | stock shorthand | use restricted to one degree of event | [section 10](readings/HNL_V01_DEEP_READING.md#10-page-form) | SUPPORTED |

## Revisions

| Revision | Claim | Date | Predecessor | Old formulation | Transition | New formulation | Horizon | Reason | Affected | Live alternative |
|---|---|---|---|---|---|---|---|---|---|---|
| HNL-R0001 | HNL-C0001 | 2026-12-28 | reading draft before reconciliation | his resolutions to persist succeed while his rules for choosing and ordering fail, so the code describes a skill other than the one he announces | REJECT the contrast; REVISE the thesis | the code is made for the occasion, in the wording that HNL-R0003 replaced | V01 end, unchanged | reviewer challenges C-01 to C-07, C-40, C-41: the contrast came from sorting by outcome, several choices made on stated grounds succeed, and fears had been counted as errors | V01 reading sections 3, 4, 6, 9, 12, 13; HNL-SP rows | the boast is broadly true |
| HNL-R0002 | HNL-C0002 | 2026-12-28 | reading draft before reconciliation | all resolutions of persistence hold; rules of selection mostly break | REJECT | the two kinds of statement fare alike, in the wording that HNL-R0004 replaced | V01 end, unchanged | one scale for all rows, sorted by wording; the vow on mackerel is a choice of dish; the constancy maxim and the unchangeable order are commitments to persist, and both break | V01 reading section 6; forecasts unaffected | reliable once food is before him |
| HNL-R0003 | HNL-C0001 | 2026-12-28 | HNL-R0001 | he has a standard for each lunch; the lunch is largely shaped by others; the standards forecast his conduct only imperfectly; he repairs meals in eight chapters | REVISE | as HNL-C0001 | V01 end, unchanged | closure review V01/D-1 to V01/D-6: ch. 5 has no rule; others supply dish or shop in three chapters; repair occurs in six; absence from later chapters informs only about general rules; the reasons given did not separate the thesis from its rival | V01 reading sections 4, 6, 9, 12; HNL-SP-0007, HNL-E-0004, HNL-Q0007; V02 entering state; entrypoint | the boast is broadly true |
| HNL-R0004 | HNL-C0002 | 2026-12-28 | HNL-R0002 | thirteen statements commit him to something, read as a complete count; SUPPORTED | DOWNGRADE to PROVISIONAL | as HNL-C0002 | V01 end, unchanged | closure review V01/D-7: the rule of selection was not stated, so the figures are not rates; under the amended status words a rival that explains comparable evidence keeps the claim provisional; the old falsifier asked for evidence already known | V01 reading section 6; HNL-SP-0018 | reliable once food is before him |

## Questions

| Question | Opened | Issue | Competing answers | What would decide it | Affected claims | Disposition |
|---|---|---|---|---|---|---|
| HNL-Q0001 | before V01 | Is each chapter one lunch eaten out, and does it close by resetting? | reset; accumulation | the chapter map of each volume | HNL-C0001 | V01: one lunch away from home in all nine; no lunch is recalled later; biography and people accumulate. OPEN for later volumes |
| HNL-Q0002 | before V01 | Does the work state an explicit code of eating, and in which layer? | one code; occasional standards | wording against conduct and recurrence | HNL-C0001, HNL-C0002 | V01: explicit standards, almost all private, none cited in a later chapter. OPEN, continued by HNL-Q0006 |
| HNL-Q0003 | before V01 | How reliable is his monologue against what the panels show? | reliable; unreliable by subject | cases where both can disagree | HNL-C0003 | V01: dependable on the body, not on motives, spectators or the world. OPEN for later volumes |
| HNL-Q0004 | before V01 | How much of the working day is shown around the meal? | frame only; developed work life | pages before and after meals | HNL-C0009 | V01: work frames meals and stays off the page. OPEN for later volumes |
| HNL-Q0005 | before V01 | Do other named people recur and respond independently? | yes; background only | named recurrence with conduct on both sides | HNL-C0005, HNL-C0007 | V01: Misae and Shinnosuke do; Kawaguchi very probably. OPEN for later volumes |
| HNL-Q0006 | V01 end | Does any stated standard return by name in a later lunch? | the code is occasional; the code accumulates | a citation of an earlier rule, or an occasion that calls for one and lacks it | HNL-C0001 | OPEN |
| HNL-Q0007 | V01 end | Do stated criteria come before good lunches or follow disturbances? | situational competence; improvised justification | the order of statement, disturbance and outcome in each chapter | HNL-C0001 | OPEN: V01 has both, in six chapters each |
| HNL-Q0008 | V01 end | How far is his appetite supplied by other people? | borrowed; his own | the first cause of each wish | HNL-C0001 | OPEN: dish or shop from others in ch. 5, 7, 9 |
| HNL-Q0009 | V01 end | Can he say at his own table what he says so readily alone? | silence at home; ordinary restraint | a meal with his family in which he wants something | HNL-C0004, HNL-C0005 | OPEN |
| HNL-Q0010 | V01 end | Does he ever credit those who cook and serve? | food only; people too | praise or thanks beyond formula, with an addressee | HNL-C0004 | OPEN: one spoken compliment (i0084 P4) |

## Predictions

Each forecast was frozen by the principal at the chapter boundary named, before later pages were opened. The wording here is condensed; no test was changed. General awareness of the parent work existed, but no forecast rested on a remembered event. Adjudication was made by the principal and is not independent. Ten held, one of them weakly, and six were contradicted. Six of the ten that held forecast an absence and earn little credit. Of eight forecasts of a positive event, four held and four failed.

| Prediction | Freeze | Forecast | Later grounding | Falsifier | Test scope | Adjudication |
|---|---|---|---|---|---|---|
| HNL-PD0001 | F1, after ch. 1; i0021 already seen | He will not deliberately leave served food uneaten in V01 | HNL-C0002 | a panel or statement showing that he chooses to leave it | rest of V01 | PARTLY_SUPPORTED: no such panel, but finishing is drawn only in ch. 1, 2, 9 and he usually leaves ramen soup (i0049 P5) |
| HNL-PD0002 | F2, after ch. 1; i0021 already seen | Ch. 2 will not refer to the quarrel, the soba shop or the katsudon dinner | HNL-Q0001 | any such reference | ch. 2 | SUPPORTED; absence forecast |
| HNL-PD0003 | F3, after ch. 2 | The last page of ch. 3 will show, name or voice his home or a family member | HNL-C0009 | the page contains none | ch. 3 last page | SUPPORTED (i0052) |
| HNL-PD0004 | F4, after ch. 2 | In ch. 3 a firm inner declaration about dish, shop, order or manner will be reversed by his own later words or act | HNL-C0002 | no such declaration, or every one holds | ch. 3 | SUPPORTED (i0045 P4, i0050 P2) |
| HNL-PD0005 | F5, after ch. 3 | Ch. 4 will not refer to being caught in the sushi shop, the penalty or the dear plates | HNL-Q0001 | any such reference | ch. 4 | SUPPORTED; absence forecast |
| HNL-PD0006 | F6, after ch. 3 | In ch. 4 a thought about being seen or unseen will prompt or justify a decision about eating | HNL-C0010 | no such thought attached to a decision | ch. 4 | CONTRADICTED |
| HNL-PD0007 | F7, after ch. 4 | The last page of ch. 5 will contain words from home or work that deflate his mood or success | HNL-C0009 | no such words, or words that do not deflate | ch. 5 last page | CONTRADICTED (i0084) |
| HNL-PD0008 | F8, after ch. 4 | The first firm rule he states in ch. 5 about choosing or eating will be broken or renounced | HNL-C0002 | no such rule, or it is kept | ch. 5 | CONTRADICTED: no such rule |
| HNL-PD0009 | F9, after ch. 5 | Neither Haruka nor the hamburger shop will appear or be mentioned again in V01 | HNL-Q0001 | any appearance or mention | ch. 6–9 | SUPPORTED; absence forecast |
| HNL-PD0010 | F10, after ch. 5 | On the last page of ch. 6 he will be shown or heard losing his good mood | HNL-C0009 | he ends it content or neutral | ch. 6 last page | CONTRADICTED: ends lifted (i0100 P5–P6) |
| HNL-PD0011 | F11, after ch. 6 | In ch. 7 he will state no maxim of general validity about lunch, eating or conduct | HNL-C0002 | any such sentence | ch. 7 | CONTRADICTED (i0110 P1) |
| HNL-PD0012 | F12, after ch. 6 | The last page of ch. 7 will show, name or voice his home or a family member | HNL-C0009 | it contains none | ch. 7 last page | SUPPORTED (i0116 P5) |
| HNL-PD0013 | F13, after ch. 7 | In ch. 8 neither Kawaguchi nor the family pancake visit will be shown or mentioned | HNL-Q0001 | either is | ch. 8 | SUPPORTED; absence forecast |
| HNL-PD0014 | F14, after ch. 7 | In ch. 8 he will explicitly cast himself as something other than a salaried worker | HNL-C0001 | no such words | ch. 8 | SUPPORTED (i0126 P5) |
| HNL-PD0015 | F15, after ch. 8 | Neither Akita nor his origin there will be mentioned again in V01 | HNL-Q0001 | any mention | ch. 9 | SUPPORTED; absence forecast |
| HNL-PD0016 | F16, after ch. 8 | In ch. 9 no panel will show his emptied dishes and no words will say that he has finished | HNL-C0002 | either occurs | ch. 9 | CONTRADICTED (i0148 P1) |
| HNL-PD0017 | F17, after ch. 9; end matter unseen | In ch. 10 his wish for the dish he eats will first be prompted by other people's talk, eating or choice | HNL-Q0008 | it is first prompted by his own hunger, memory, a sign, a menu or displayed food | V02 ch. 10 | UNRESOLVED: open |
| HNL-PD0018 | F18, after ch. 9; end matter unseen | In ch. 10 no family member will be shown, quoted or mentioned | HNL-Q0009 | any is | V02 ch. 10 | UNRESOLVED: open |

## Safeguards

A form, food or principle inference names the witness and links the ledger records plus the full argument. Comic exaggeration is not direct state or quality evidence, and monologue is self-presentation; keep alternatives. Parent-work, adaptation or outside restaurant knowledge cannot silently enter any claim.

Append material changes with the accepted volume, never automatic confirmations. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, knowledge, directionality, stated principles against conduct, and counterexamples. A changed central premise triggers review of dependent arguments, while earlier freezes keep their historical scope.
