---
title: "Days with My Stepsister — Tests of the operational character models (GIMAI-SYN-01, phase VI)"
artifact_id: GIMAI_SYN_REVIEW_PHASE_VI
artifact_type: transaction_record
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: GIMAI-INITIAL
authority_scope: "Independent retrospective tests of the operational character models, disposition of the findings, rechecks and acceptance; no capability grade; no literary findings of its own"
source_boundary: "Japanese light-novel main volumes V01-V18 and the side volume another days (AD); anime, manga, web and YouTube material, translations and external commentary excluded; the author's essays in AD are a separate creator-statement lane, never evidence about a character"
created: 2026-12-24
last_updated: 2026-12-24
do_not_use_as_literary_evidence: true
---

# Tests of the operational character models

Subject: the models of phase VI of run [GIMAI-SYN-01](GIMAI_SYNTHESIS_RUN_01.md).

Each model was written by an agent that had written nothing else in this run, from the Japanese text and the accepted studies, by the generic reconstruction method of this repository. Each was tested by another agent, who froze situations in writing before opening the model, ran them as a user would who has only the model, and then compared the model with its passages. The author revised, the same tester froze new situations and rechecked, and the coordinator entered the last corrections.

**What these tests are not.** The author of each model had the whole corpus at hand, and some situations are scenes which the model itself cites. The tests show whether a model is faithful to its source and usable. They do not show that it predicts anything. No model is validated, and none carries a capability grade or a readiness state; those belong to the evaluator named in the capability specification.

## Result

| Model | Version | States | Rules | First test: supported / partly / contradicted / undecided | Recheck: supported / partly | Major and minor findings | Result |
|---|---|---:|---:|---|---|---|---|
| [Yuta](../reconstruction/GIMAI_MODEL_YUTA.md) | 1.2 | 14 | 18 | 10 / 4 / 1 / 1 | 6 / 2 | 7 and 13, then 5 and 4 | ACCEPTED |
| [Saki](../reconstruction/GIMAI_MODEL_SAKI.md) | 1.2 | 15 | 17 | 10 / 6 / 0 / 0 | 5 / 3 | 13 and 14, then 5 and 5 | ACCEPTED |
| [Akiko](../reconstruction/GIMAI_MODEL_AKIKO.md) | 1.2 | 5 | 13 | 14 / 2 / 0 / 1 | 4 / 2 | 7 and 13, then 2 and 5 | ACCEPTED |
| [Taichi](../reconstruction/GIMAI_MODEL_TAICHI.md) | 1.2 | 6 | 8 | 6 / 3 / 0 / 1 | 0 / 4 | 11 and 7, then 2 and 4 | ACCEPTED |

The models of Maaya, Maru and Shiori are still to be written. This record is continued with them.

The recheck of Taichi's model is the most telling. Its four situations were scenes which the model does not quote. It gave his manner rightly and missed the turn of the scene each time. A fifth situation had no diagnostic value. In the first test one further check, made after the situations were frozen, contradicted a rule, which has since been narrowed. The recheck of Saki's model went better: in five of its eight situations the model does not quote the deciding passage, and none was contradicted. One of the two answers it allowed to a stranger's remark on her looks, the one with the higher confidence, was wrong; that confidence is now LOW.

## What the tests corrected

| Model | Defect | Evidence | Outcome |
|---|---|---|---|
| Yuta | A confession to Fujinami of the failed examinations | He only thinks of them 〔V10-013-P244–P255〕 | Corrected |
| Yuta | The abstention rules did not stop invented facts; their first correction then stopped ordinary scenes | Questions without a passage; what he had for supper 〔V16-007-P10–P11〕 | Rewritten twice; the last wording has not been tested again |
| Yuta | Two rules that excluded no conduct | R-08, R-10 | One withdrawn, one given an exclusion |
| Saki | What her "it's all right" of May 2021 hides was told wrongly | She has just wondered whether Yuta still loves her 〔V08-010-P42–P51〕 | Corrected |
| Saki | Two judgments that she only thinks were given as speech | 〔V18-009-P306、V18-009-P328–P331〕 | Corrected |
| Saki | Of April 30, 2022 nothing of her own was said to exist | A memo on her telephone and her section on the next morning 〔V14-019-P5–P8、V15-004-P3–P12〕 | Entered |
| Saki | She was said not to complain to him before the talk with Kudo | In April 2021 she tells him that they have hardly talked 〔V08-006-P107–P114〕 | Corrected |
| Akiko | A thought of Yuta's given as her belief; her notice of Saki's watching denied | 〔V17-006-P42〕 | Corrected |
| Akiko | The rule that she announces and does not ask | Before the marriage she offered to live apart or to wait 〔V08-012-P26〕 | Limited to 2021 to 2023 |
| Taichi | Five of ten rules claimed more than their scenes give | R2, R3, R5, R6, R7 | Three narrowed, one made a tendency, one reduced to a remark on a word |
| Taichi | His own reason for laughing in the car was missing | He is reminded of his student days 〔V16-005-P181–P182〕 | Entered |
| Taichi | That he was told of the couple and agreed was graded HIGH | Only Akiko's condition and the move are given 〔V18-009-P474、V18-010-P8–P9〕 | MODERATE, and only that he did not stand in the way |

## Corrections to accepted portraits

The work on the models showed three sentences in accepted monographs to be wrong or too wide. They are corrected in place.

- Saki: one line of hers with the ending わよ exists 〔V07-017-P44〕.
- Akiko: she does speak Yuta's bare name, where she repeats how Saki or Taichi calls him 〔V18-009-P141、V18-009-P224、V18-009-P227〕.
- Taichi: the half year is his practice at the stove, not half a year of breakfasts, and from December 20, 2021 Akiko is on leave in order to cook 〔V13-003-P13–P21、V13-004-P29–P36〕.

## Ledgers

The authors and testers propose changes in several rows, among them a lower grade for the inference that Taichi agreed (GQ-060). They are entered at the end of the phase, after a second reader's test.

## Limits

- Authors and testers are contexts of one model, Claude Opus 5.6 as they observe it. No other model family and no human reader has taken part, and no native reader has judged the Japanese lines.
- The unified reconstruction format proposed in pull request 1059 is not merged. The models follow the method on main; each names in a short note what a conversion would need.
- Every model refuses intimate use, in all states and settings.

## Decision

The models of Yuta, Saki, Akiko and Taichi are accepted in version 1.2 on December 24, 2026, as faithful guides to their sources with stated limits. The decision on the other three follows.

## Cross-model review of the four incoming models

26 December 2026 · GPT/Codex · [review at ba6383257](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1080#issuecomment-8046463829) and [review at e7745be9c](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1080#issuecomment-8047075299). The preceding decision is preserved at its own date. This analytical decision applies to amendments in GIMAI-SYN-01. The [audit](../audits/GIMAI_GPT_CROSS_MODEL_AUDIT.md) gives the X findings, the source references and the limits of the independent recheck.

| Work | Original version | Amended version |
|---|---|---|
| [Akiko](../reconstruction/GIMAI_MODEL_AKIKO.md) | 1.2 | 1.3 |
| [Saki](../reconstruction/GIMAI_MODEL_SAKI.md) | 1.2 | 1.3 |
| [Taichi](../reconstruction/GIMAI_MODEL_TAICHI.md) | 1.2 | 1.3 |
| [Yuta](../reconstruction/GIMAI_MODEL_YUTA.md) | 1.2 | 1.3 |

Version 1.3 supersedes version 1.2 at each of the four stable model paths. The earlier versions are preserved together at e7745be9c07ceffdfc7fc6ef7a25d7b8dec6bb68. No separate duplicate current files or assessment actions. Each new header distinguishes the original reading basis from the exact incoming evidence commit for this review. The two curated novel subjects are identified by existing subject IDs. The exclusion from literary evidence now applies in all four outer headers as well as to the hypothetical material. Keep the conversion discussions as historical notes on a proposal.

**Original test record.** The [case register](GIMAI_SYN_MODEL_CASES.md) recovers the situation, applicable state or time, reasoning and response, comparison and source from the earlier reviewers’ reports to the extent recorded. There are 59 first cases and 27 further cases, including tests that did not discriminate. A count attached to 1.2 above summarizes the route to acceptance. It cannot establish a test of the final model. No missing answers were invented. Retain the limitations there, including Saki’s hesitant answer in RS2 and the premise defect for Akiko.

**New tests.** A GPT reader selected the 20 parent cases from the Japanese before seeing any parent publication. Another chose the 20 couple cases after independent readings of the two portraits and direct work on the Japanese, before either model. The [publication review](../audits/GIMAI_GPT_PUBLICATION_REVIEW.md) records these cases, outcomes and overlap with the model authors’ citations. A further reviewer checked all forty after repair against the Japanese. The decisions below summarize the reapplication of the new cases. These are qualitative limits on the instructions at the revised version. New citations often make a successful answer retrieval.

| Cases | Result on return |
|---|---|
| YA–YE | Retain abstention outside the interval even where Shiori sees him apologize. Keep candour about study apart from guesses about Saki. The rebound does not generate a rule for basketball. His polite demurral before Akiko and response to a private question can diverge. Saki's judgment arrests a denial that would otherwise fit his habits. |
| YF and SF | Corrected. Register can change again, including a repair, and Saki makes a reciprocal check. Distinguish her wish and question, his reaction and each party’s later account. No standing permission, no settled anniversary in the morning exchange. |
| YG–YI | The first assignment takes him to the end of the shift. Thanks and self-criticism have different audiences. The birthday hint takes time and a later willingness to help is limited to what he could do then. The model distinguishes leaving from sharing a home. It cannot tell in general what choice he would consider joint. |
| SA–SC | Cooking, apology, teaching, offering tea and answering a joke are usable with setting and relation fixed. His mother's role in his response is her guess. Preserve the intervention by Sato and the limits on what Yuta knows. |
| SD–SE | A professional comparison, a joke with Shiori and the wish for quicker repartee put pressure on a general rule about deference. The untagged retort to a senior has strong local attribution. Do not confuse it with the tentative answer on work. |
| SG–SI | Distinguish the working name and requested address. The lighter commitment is Arai's offer. Another student's polite deferral cannot predict Saki's. In the chocolate exercise the missing buyer and scale motivate the question, not a general inability to follow instructions. |
| SJ–SK | Retain gratitude and a formal refusal to Maaya. A later picture proves no delivery. The model can keep Saki’s protest in thought, report voiced hurt and allow practical participation without access to a later parental negotiation. |
| A1, A4, T6 | Partial. Compliment, joking reply, offer of help or thanks are plausible. The details of smell, drink, food and timing are poorly determined by the rules. |
| A2–A3, T2 | The demand on the bar and the second proposal have separate grounds. His delight is observable. Her professional aim and Saki’s rejected suggestion cannot settle what she would do after contact. |
| A5–A6, T7 | Two parents can respond differently. The son's interpretation, the costs of help and the absence of a reported answer to Ito all matter. An announcement can also seek acceptance. |
| A7–A8, T9 | One can model discretion, practical help and insistence on ordinary treatment. Separate the wish for leave from the actual duration and a remembered pregnancy from the present one. No independent judgment on the satisfaction of either spouse. |
| A9–A10, T10 | Keep the mistaken age, withdrawal of tone without withdrawal of concern, conditional terms, consolation and reading a baby's immediate need. Taichi’s understanding, consent and conversation remain separate unknowns. |
| T1, T3–T5 | Teasing cannot identify a partner from a message. Correction, continued belonging and a safer route are defensible. A vigil, bitter memory and ethical breach cannot be derived from a joke or a sales anecdote. |
| T8 | Distinguish supervised practice, cost, refusal of a new car and use of the old one. The Atami remark is a question. He can ask if Yuta is sleepy without access to Yuta’s thoughts. |

**Disposition of the two model reviews on the draft.** Adopt the date and ambiguity corrections with X01–04, X07, X37–42 and X58. Yuta can suspect a hint before Saki reports the interrupted confession. He hears the report after midnight. August 27 alone cannot classify his attraction unconditionally. The untagged March exchange has two readings. His access to Akiko’s comparison of her certainty with Taichi’s and the agreed audience for disclosure has separate gates. The mother's winter sign and prior suspicion are compatible with more than one onset of belief. A recipient and a purpose remain part of any answer about her.

Saki can support Yuta before she knows his result. Bind her own admission, his result and her later resolve separately. Her conclusion about Akiko remains her inference. The model gives low confidence for transfer to a stranger judging her appearance, distinguishes an objection on behalf of Ruka and retains the professional limits. Prior inconsistent version fields were fixed by the incoming tip. Saki's description of the tested drafts, and the common defect concerning literary authority, are repaired in this round.

**Ledger adjudication after a second reading.**

* Accept Akiko’s GP-003 addition on leave as Yuta's retrospective link 〔V17-008-P105〕. Retain the single ending in Saki’s line to Maaya 〔V07-017-P44〕 in the portrait and model. There was no operative ledger rule of categorical absence to remove. Her plan to leave and the earlier knowledge of it retain rival readings in GK-150. The distinction between August 5 in the car and August 7 with her mother remains in GK-220. Her absence from the two AD stories cannot be extended to the creator statements.
* Preserve the age question in GP-004 with a route from GQ-033. The missing reaction in GQ-031 belongs to the June repair of address 〔V15-005-P169–P171〕. GQ-060 now allows consultation without effective objection at MODERATE and leaves disclosure, speaker, terms and assent open. P4 of V18-010 describes the easing of the circles beneath his eyes. It records no conversation. Carry the qualification through GK-169/220, GQ-015/040, the household and models. The Yuta author requested no separate ledger entry. The GPT review supplies further corrections with the X identifiers and prior cells.
* The earlier corrections to Saki’s ending, Akiko’s repetition of a bare name and the duration of Taichi’s cooking practice stand. Retrospective use does not confer a capability grade. An agreed scope for operational use does not suppress literary analysis of difficult intimacy, autonomy or risk.

**Decision.** Accept the four amended guides within their declared states and limits. No held-out result, outside assessment, validation or native judgment. This decision concerns four models only.

### Editorial sample of the amendment

Contract §15.6, including identity, agency, translation, voice and the limits of access. The [editorial return](../audits/GIMAI_GPT_CROSS_MODEL_AUDIT.md#editorial-scope-and-residual-limits) and X58 give the dispositions. The following are physical comparison lines in the revised text before insertion of the original basis line in the model header. Add one after line 29. Ranges include samples within long tables and sections. They are retrieval aids for this review only.

* Akiko model 58, selected 163–173, 182, 283–289, 321, 367–373, 389, 476, 520.
* Taichi model 56, 114, 150, 198–203, 262, 320, 328–334, 350, 429, 469.
* Saki model 63, 87, 115–129, 248, 287, 299–327, 406–420, 432, 463, 478, 508–514, 539–549, 572, 610, 679, 702, 762.
* Yuta model 56, 100–115, 175, 240, parts of 253–266, 296–301, 392–408, selections from 449–483, 542–554, 594, 698, 765, 770.

## Evidence changes arising from phase VI

**26 December 2026 · GIMAI-SYN-01.** The starting point for the new drafts and these follow-up corrections is `4874b99c8e645996cadd77f87b808ab2e0ce62df`, after the supplementary audit gate. The earlier records above describe the versions tested then. The material below records subsequent GPT/Codex work on the same admitted witnesses. Claude retains the credit for the earlier models, studies and evidence infrastructure. This record, the new test registers and all model texts are excluded from literary evidence.

Each question raised during construction or testing went back to the Japanese. An application could call attention to a gap but could never establish the missing fact. The lead integrated the changes. Three separate source reviewers examined the proposals for their respective subjects against the Japanese. The follow-up on translation and address extended to the last three rows below. Rechecks included the proposed wording and its effect on the surrounding argument. The corrected cells carry the full witnesses. Numbers in parentheses below count replaced cells. Severity refers to the consequence of using the earlier wording. Every entry in this table is adopted and rechecked with the stated limit.

| ID | Issue and consequence | Decision and source check |
|---|---|---|
| GL-039 (3) | Minor · Maaya’s preference versus a habitual schedule | Keep the shared experience of a broadcast, Saki’s report about study and a brother, and one long conversation distinct. Saki was awake. The call required agreement. 〔V05-004-P3–P16、V05-004-P28–P54、V05-004-P107–P112、V06-006-P5〕 |
| GL-133 (1) | Minor · Care and self-protection | Record kindergarten and dinner as reported history. Thinking of the boys does not mean she could manage them at the attraction. Attribute the online claim and the defense separately. 〔V13-012-P18–P19、V14-005-P340–P345、V14-003-P153–P157〕 |
| GV-019 (4) | Minor · Which part of an exchange becomes quiet | Lower voice for the question, nearly private judgment, fatigue possible. Separate the wordplay at the entrance. 〔V04-009-P119–P137、V04-010-P3–P10〕 |
| GV-078 (3) | Minor · Short replies as a voice rule | Restrict the claim to the first account of the clash. Posture matters. Saki has more of the story than she gives the reader. 〔V18-006-P228–P235、V18-006-P269–P280、V18-006-P292–P296〕 |
| GL-004 (2) | Minor · Maru’s toy and practice | The look of this robot and its moving parts matter. A day can contain practice and rest. 〔V03-005-P64–P65、V03-005-P87–P99〕 |
| GL-020 (1) | Minor · Apparent frequency of karaoke | Restrict the estimate and the judgment of singing to Yuta’s experience. 〔V04-003-P33–P38、V04-013-P219–P221〕 |
| GL-041 (2) | Minor · One objection as a general policy | He can dislike litter and object to an invitation to clean up after strangers. Leave volunteering elsewhere open. 〔V05-009-P32–P45〕 |
| GL-134 (3) | Minor · Childhood ambition, planning and referral | He recalls an earlier wish, likes playing and plans to the available means. A contact for Yuta implies no experience of doing editorial work. 〔V09-008-P61–P63、V09-013-P98–P113、V13-013-P11–P14、V16-005-P385–P389〕 |
| GV-077 (2) | Minor · A hesitant name and a private response | Keep the weather diversion, Maru’s own use of the name and his other hesitations. Preserve the observer’s uncertainty about novelty. 〔V15-007-P243–P253、V14-005-P279–P282、V13-009-P396–P412〕 |
| GR-009 (2) | Major · When Maru can act on Yuta’s relationship | A damaging warning precedes closer knowledge. Distinguish the trip, what Maru has been told and what his later apology supports. Leave the route for news of the completed meeting open. 〔V01-005-P99–P129、V04-005-P92–P104、V07-012-P237–P248、V07-013-P35–P41、V14-003-P126–P131〕 |
| GR-043 (4) | Major · Maru and Maaya as witnesses to each other | Restore the different audiences at the zoo, distinguish how the two describe prompting and preserve both name exchanges. A clash told to Saki still lacks Maru’s account. 〔V07-009-P75–P95、V07-009-P153–P176、V07-010-P468–P499、V09-013-P168–P179、V15-007-P243–P255、V18-006-P273–P285〕 |
| GP-005 (1) | Minor · What Yuta actually learns | Maaya answers his question. Maru’s reaction is supporting evidence. Keep separate the witnessed work of the captain, leisure with others and his part in the introduction to Torigoe. 〔V14-003-P114–P123、V15-007-P45–P59、V16-005-P367–P390、V16-009-P47–P49〕 |
| GP-007 (4) | Major · Shiori’s knowledge, loss and career | Her brother’s death and her changing reading of his study are private. A reason for a question, a decision to leave and the particular job require separate evidence. Preserve uncertainty about attraction and advance knowledge of Erina’s plans. 〔AD-029-P560–P567、AD-029-P605–P608、AD-029-P1274–P1281、V08-003-P241–P253、V10-007-P407–P411、V16-009-P114–P122、V16-009-P269〕 |
| GR-019 (1) | Minor · Kudo’s influence | Preserve the classroom setting, pressure at the open campus and the late reversal in teasing. A spoken bargain or real proposition would go beyond those scenes. 〔AD-029-P213–P230、V04-011-P116–P126、AD-032-P14–P44〕 |
| GL-003 (2) | Minor · Early arrival and browsing | Shiori mentions the cool shop. The account of making the circuit is Yuta’s. Keep her explanation of easy conversation and the demands of debate. 〔V03-004-P241–P245、V03-004-P257–P260、V03-006-P334–P339〕 |
| GL-022 (3) | Minor · What the purchase establishes | Points, portability and finishing the series are explicit. A second purchase in paper is conditional. 〔V04-019-P24–P25、V04-019-P42–P56、V14-010-P40–P42〕 |
| GL-070 (3) | Major · An unread book and a response to danger | Distinguish turning pages from sustained reading. Separate a close pass and momentary freeze from the recurring association with an accident. Keep domestic choices and accommodations apart. 〔AD-029-P20–P23、AD-029-P630–P632、AD-029-P643–P674、AD-029-P946–P950〕 |
| GL-135 (1) | Minor · Self-presentation and work | Preserve Yuta’s doubt about the explanation and the two different questions about a publisher. Neither the department nor one definitive employment motive follows. 〔V09-002-P357–P386、V14-010-P19–P29、V14-010-P39–P44〕 |
| GV-009 (2) | Minor · Mode and addressee | Restore the switch between familiar speech and service, distinguish name from role and compare the courtesies she offers her friends. 〔V02-007-P349–P365、V03-004-P336、V14-010-P48–P58、AD-029-P104–P108〕 |
| GR-012 (1) | Major · What passes between Shiori and Yuta in the car | Preserve discretion, possible readings of the accelerator, the warning and the later farewell. Distinguish how the exchange ended from what Yuta later wonders about Erina. 〔V10-007-P378–P442、V16-009-P138–P156、V16-009-P269–P274〕 |
| GK-020 (1) | Major · Kinship and the names in use | Separate the earlier consultation, June disclosures, July encounter and September designation as stepsister. Hearing different names cannot settle legal registration. 〔V01-004-P317–P326、V01-006-P164、V02-007-P230–P251、V02-007-P269、V02-007-P289–P296、V04-005-P217〕 |
| GQ-038 (1) | Major · A direct answer versus a private question | Shiori knows the answer about the romance from July 31. Yuta echoes her wish to know. The “why” itself is outside speech marks. Her counterquestion leaves its audibility and her motive open. 〔V10-007-P407–P427〕 |
| GR-022 (1) | Editorial · Repeated surname in translation | Repeat “Asamura-san” at the return from “Asamura-kun”. Limit the later examples to the witnessed exchanges 〔V04-012-P69、V04-012-P102、V07-003-P143、V09-004-P272、V10-013-P184〕. |
| GV-066 (1) | Editorial · Same form in the voice entry | Render the second occurrence as well. The change in suffix is evidence of a shift in this exchange. The reason is not specified 〔V09-004-P272、V10-013-P184〕. |
| GC-001 (1) | Minor · Effect of reassurance in the strongest rival | Saki says she already knows and later describes her difficulty believing what Yuta says. Preserve both and the range of the verb. Keep the original confidence and outcome 〔V10-007-P358–P361、V10-008-P266–P275〕. |

The [character ledger](../GIMAI_CHARACTER_RELATIONSHIP_AND_VOICE_LEDGER.md) has 47 changed cells on 22 IDs, with 11 for Maaya, 17 for Maru, 17 for Shiori and two for Fujinami. [Chronology](../GIMAI_CHRONOLOGY_AND_KNOWLEDGE_LEDGER.md) and [claims](../GIMAI_CLAIM_EVIDENCE_AND_FORECAST_REGISTER.md) have one and two additional cells respectively. All three advance from 1.1 to 1.2. The preceding values remain in the respective append-only histories for [characters](../GIMAI_CHARACTER_LEDGER_ROW_HISTORY_02.md), [chronology](../GIMAI_CHRONOLOGY_LEDGER_ROW_HISTORY_01.md) and [claims](../GIMAI_CLAIM_REGISTER_ROW_HISTORY_01.md). The check retained 747 IDs, found the 50 superseded values on 25 IDs, and counted 5,069 history entries after 5,019 at the audit gate. No previous entry was removed. All 58 frozen forecasts and their outcomes stand.

### Studies and fixed readings

The same source decisions apply in the affected [specialist study](GIMAI_SYN_REVIEW_PHASE_II.md#amendment-after-the-model-reviews), [portraits](GIMAI_SYN_REVIEW_PHASE_III.md#amendment-after-the-model-reviews) and [relationships](GIMAI_SYN_REVIEW_PHASE_IV.md#amendment-after-the-model-reviews). The issue marked VI-S-P3 also requires a [supplement to V10.06](../audits/GIMAI_GPT_READING_ERRATA.md#phase-vi-addendum-to-v1006). The reading and participant accounts remain fixed. The independent recheck supports the distinctions between appearance and awareness, discretion and planned timing, quotation and unvoiced question. No extension of this correction to a different edition, a missing offstage scene or a forecast score is warranted.

**Separate propagation check.** A further GPT context inspected the Japanese and the effects of these changes on the three tables, the prior values, the V10 supplement and the relevant passages in the studies. It confirmed continuity and identified four minor inconsistencies on a second occurrence or in a neighboring study. P1 concerned the person Shiori calls Watson, P2 the embedded question in Maru’s account, P3 the cold address and P4 Kudo’s offer. P5 concerned the wording of the answer on the train and the two translations of the accelerator. The [portrait](GIMAI_SYN_REVIEW_PHASE_III.md#amendment-after-the-model-reviews) and [relationship](GIMAI_SYN_REVIEW_PHASE_IV.md#amendment-after-the-model-reviews) decisions give the source checks. All five were corrected and passed the return to the Japanese. An observation about the glance in the Shinjo case also led to a qualification in Maru’s portrait. The lead retained the reviewer’s reading of permission and kept the limits of the information exchange explicit 〔V05-003-P235–P241、V14-003-P103、V14-003-P126–P131、V14-003-P163〕. The check was confined to changed passages and their dependencies.

## Information available to the four earlier models

**Follow-up on 26 December 2026.** The [review of the audit increment](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1080#issuecomment-8089931616) identified a real conflict between Akiko S01 and the limit already recorded for case S5. At `4874b99c8e645996cadd77f87b808ab2e0ce62df`, the table’s general definition left room for uncertainty but its label and the answer instruction encouraged a categorical denial. The lead reopened that question across all four models. A separate GPT reviewer checked the Japanese, then the amendments, then the remaining conflicts in the revised text. The lead read the disputed passages independently. These targeted rechecks of dated knowledge leave all 86 historical and 40 later applications at their tested versions. They establish no new validation result.

**Decision.** Accept the following GPT amendments to the Claude models at 1.4, superseding 1.3 at the same four paths. No new identity, source or externally assessed capability is claimed. The operative test for an answer is what this person could know by this turn. An unheard sentence, a deliberate concealment, a visible sign, a plausible inference, a conversation not in the account and a question the speaker expressly leaves unsettled have different consequences. The respondent may also learn something from the question itself.

### Access findings and recheck

The IDs below belong to the follow-up. The lead is responsible for the dispositions. All replacements were adopted and rechecked against the Japanese unless a limit is stated. Major means the original or an intermediate revision could supply or suppress a materially different answer. Minor includes narrower corrections to audience, time or force. These are outside the original audit counts.

**K01 · Major · [Akiko](../reconstruction/GIMAI_MODEL_AKIKO.md) S01, §11.3 and [case S5](GIMAI_SYN_MODEL_CASES.md).** The offer to help is Akiko’s 〔V06-013-P209–P210〕. Yuta overhears the doubts, sees his father fall silent, enters and answers for himself and Saki 〔V06-017-P173–P205〕. Saki hears his defense through the partition and lacks the lead-up 〔V06-018-P15–P23〕. Whether Akiko suspects reserve, knows of the doubts or has heard the exchange remains open. No answer by her to the constructed question is observed 〔V06-017-P226–P232、V06-018-P3–P4〕. Asking her what she thought would itself tell her that something was said. She could ask what Yuta meant. Preserve the historical Fit for what it was. Courtesy is supported and supplying the remark from memory has no warrant. Neither her ignorance nor her answer is established. The new labels and abstention instructions in all four models carry this distinction.

**K02 · Major · [Yuta](../reconstruction/GIMAI_MODEL_YUTA.md) S05, S09 and Maru.** Distinguish knowing the stepfamily secret from guessing at the romance. Yuta still thinks Maru does not know they are dating on February 18. The message about lovers surprises him on the 19th, before he reaches Saki. He qualifies his conclusion to her on the way back, when they agree to avoid unnatural concealment. By the flight on the 20th he is convinced. Maru’s source for the completed meeting remains unknown 〔V04-005-P87–P96、V07-009-P153–P169、V07-012-P204–P207、V07-012-P237–P249、V07-013-P25–P47、V07-013-P65〕. Knowing the friends talk is earlier than the March 22, 2022 account of reciprocal information. Both hear the latter. Yuta’s explanation of Maru’s hints gains support. No particular report about the beach is identified. Carry the account into Saki too 〔V12-005-P143–P151、V14-003-P101–P103、V14-003-P114–P131、V14-003-P144–P163〕.

**K03 · Major · [Taichi](../reconstruction/GIMAI_MODEL_TAICHI.md) T03 and Yuta S07–S08, father and son.** On June 7 Yuta treats both parents as unaware of the struggle over distance and gives part of the reason for the marks. He calls the anniversary explanation for the names incomplete. Akiko hears awkwardness and Yuta sees Taichi’s expression change. His conclusion about the struggle and a later sign can coexist 〔V08-013-P20–P41、V09-002-P16–P18、V09-002-P28–P36〕. On July 25 Taichi warns Yuta about overwork. Only after Yuta has left does he ask Saki about the aim and compare the effort to childhood. Yuta recalls a further warning on August 2. On September 20 Taichi looks back on his concern and expresses relief at the new focus 〔V10-003-P5–P12、V10-004-P18–P30、V10-004-P64–P68、V10-009-P1–P10、V11-005-P407–P429〕. Keep the earlier instruction about trust. Correct the exclusive audience for concern.

**K04 · Major · [Saki](../reconstruction/GIMAI_MODEL_SAKI.md) S08, R-15 and Yuta S07–S08.** A first repair still suppressed the cue at the door. On July 25 she withdraws before knocking. He thinks he hears steps, calls her name, finds no one and almost asks her later. He does not hear the rehearsed invitation 〔V10-003-P29–P42、V10-004-P143–P163〕. Her July 31 doubt about being loved is internal. Kozono gets an explicit disclosure on August 3. Akiko hears a hint on August 6, with even present love left open. The actual invitation comes by phone on the 7th. On his return on the 9th Saki reports both disclosures and Yuta tells her about Shiori. The date follows from the eight-day camp 〔V10-008-P272–P275、V10-012-P312–P316、V10-014-P249–P272、V10-014-P301–P324、V10-009-P1–P7、V10-015-P3–P5、V10-015-P27–P29、V10-015-P60–P75〕.

**K05 · Major · Yuta S11 and Saki S13.** The state table and relationship table must agree. Yuta notices stiffness on the video call. Saki swallows the word “afraid” and diverts him. On December 17 she tells him of negative thoughts, he explicitly recognizes her fear and offers to return if needed. He again sees anxiety on the 24th. His reading of how alone she is with the pressure cannot establish incapacity or knowledge of each private fear. The second recheck caught the remaining denial in the relationship table 〔V17-006-P359、V17-006-P365–P391、V17-006-P398–P406、V17-007-P590–P603、V17-007-P623–P634、V17-007-P645、V17-008-P82、V17-008-P95–P99〕.

**K06 · Minor · Early family knowledge.** Taichi sees closeness after a near breach that Yuta describes privately. In July the parents ask different questions, Yuta hesitates and the guilt is his. The September interview arrangement is a plan. Concealment predates the Halloween kiss. The October 29 assurance concerns continuing family membership despite wrongdoing. Saki entertains a wider application and checks the leap privately. She tells Yuta of her brief hope. The birthday accounts leave the parents’ understanding open. By February 12 Yuta recalls that Saki heard his defense 〔V01-009-P177、V01-010-P93–P97、V02-006-P74–P87、V04-005-P11–P15、V04-015-P162–P181、V05-010-P148–P159、V05-013-P462–P466、V06-002-P90–P104、V06-007-P105–P108、V06-008-P115、V07-002-P60–P64〕.

**K07 · Minor · Confidences and blocked sight.** Leave open Akiko’s awareness of Yuta’s fear of hidden regret. Saki asks Yuta to keep her earlier low days private and he agrees. Akiko asks Saki to keep her own limited statement about her first husband from Taichi. Neither request proves lasting secrecy. On the night of September 24–25 Yuta blocks the corridor view after midnight. Taichi’s perception is unknown. On October 21 Akiko tells Yuta of the planned meeting with Ito. Taichi alone had promised silence. On October 23 Saki speaks herself. The family knows of the meeting on November 1. Whether Saki learned of the earlier report is still open 〔V06-002-P101–P117、V09-004-P197–P206、V10-014-P186–P187、V11-009-P647–P660、V12-005-P226–P241、V12-005-P262–P265、V12-007-P249–P254、V12-007-P369–P378、V12-010-P3–P8〕.

**K08 · Minor · Blessing, names and illness.** On April 25 Akiko announces a possibility. Yuta hears no request for permission and wonders what lies behind her questions. In private Akiko promises both parents’ blessing and interrupts the name. Saki already suspected recognition and takes the reference to Taichi as decisive. After midnight following the April 30 shift, on May 1, Yuta learns of the blessing and interruption from Saki. Taichi’s prior assent stays open 〔V14-015-P63–P83、V14-015-P103–P114、V14-016-P11–P20、V14-018-P25–P42、V14-018-P84–P97〕. Distinguish the repaired name in Taichi’s presence from a pause Yuta hears and a bare name at the door. Akiko’s later recollection concerns a pattern. She sees practical help in December. Her April remark about a good husband is to Yuta. Saki privately remembers her advice about accepting help. The extent of what one listener could infer is not inherited by another 〔V15-005-P169–P171、V17-006-P42、V17-006-P65–P81、V17-007-P294–P298、V17-013-P230–P239、V17-013-P248–P249、V17-013-P308–P311、V17-014-P190–P195、V17-014-P209–P233〕.

**K09 · Minor · The two parental recipients and Akari.** Taichi predicts Saki’s self-blame if she oversleeps. His access to her private fears and the couple’s timetable is a separate question. Saki tells Yuta of doubt about motherhood once Akiko has taken the baby away. The couple set a target, consider delay and privately exchange intentions on August 5. They choose Akiko first, then request time after Taichi leaves on August 7 〔V18-003-P174–P190、V18-005-P295–P301、V18-005-P336、V18-007-P391–P399、V18-008-P38–P47、V18-008-P158–P165、V18-008-P482、V18-008-P492–P508、V18-009-P3–P16、V18-009-P33–P39〕. Their surprise concerns a specific sign and a specific question. Akiko learns their reasons after hearing the declaration. A future together and agreement to this particular move are distinct. Her worry about Akari includes possible doubt about kinship. The age of explanation is undecided. October shows unpacking and Yuta’s thought about the photograph. Consultation without effective veto remains a moderate inference. No attested disclosure to Taichi, date, response or unconditional blessing follows 〔V18-009-P118–P163、V18-009-P180–P208、V18-009-P229–P273、V18-009-P342–P350、V18-009-P389–P396、V18-009-P469–P475、V18-009-P491–P500、V18-009-P520–P527、V18-010-P8–P20〕.

**K10 · Minor · Yuta S10–S13 and Saki S11–S14.** Do not turn a private rule into an instruction for all occasions on which the couple are alone. The private self-correction, Taichi’s presence, Yuta’s perception of the pause in “Yuta—brother” and use in the empty family home support the conditional rule 〔V15-002-P33–P37、V15-005-P169–P170、V17-013-P308–P311、V18-003-P4–P6〕. Restore the dash in both transcriptions. The other morning at the door has no title. Akiko’s access to that instance stays open 〔V17-014-P209–P221、V18-009-P133–P147〕. Yuta uses the written form rendered “Mother Akiko” once in narration in December 2021, then regularly from V14. Separate direct address and the example when talking to Saki 〔V13-004-P1、V13-004-P20–P24、V13-009-P646–P650、V14-002-P4–P7、V14-002-P185、V16-005-P5、V17-003-P4–P6、V18-008-P54–P57、V18-009-P467〕.

**K11 · Major for speech · Yuta §7, Akiko row.** Remove the spoken prohibition based on the spelling for “mother”. At graduation and on August 7 the ruby over the first two characters gives かあ. The written step relation is not an audible distancing device. What would be unwarranted is routine use of “Mother” from the beginning of the relationship. The exchange about holiday rest also shows how much the listener can hear in an indirect reference 〔V06-007-P78–P81、V13-009-P646–P650、V18-009-P466–P469〕. The [voice study](../specialists/GIMAI_SPECIALIST_JAPANESE_VOICE_AND_LINGUISTIC_CHARACTERIZATION.md) already distinguishes sound from print. A separate GPT return to the marked Japanese confirms K10 and K11.

### Editorial check on the four amendments

Contract §15.6. The reviewer sampled the openings, state tables, principal ties, speech examples, limits, constructed questions and endings of all four. The ordinary-language instructions now keep observer and addressee separate. “Taichi’s father” is a justified role reference at New Year. Taichi’s silence when asked to speak for Yuta differs from refusal. In Akiko’s §4 table the earlier route by which Yuta learns of Ito now has an explicit subject. Shifts between observed behavior, a narrator’s inference and a gap are marked at the door, the call and the family conversation. The translation of Yuta’s intention preserves futurity 〔V18-008-P492〕. Saki’s pause and unusual politeness to Akiko remain audible in the short example 〔V18-009-P120–P121〕. The additional return extended to Yuta 55–61, 291–301 and 537–555, Saki 56–62, 308–330 and 534–550 and their limits. In revised passages the check also paired glosses with individual forms, including the polite refusal in Saki R-14 〔V17-006-P197–P201〕 and the contrasts in Yuta’s address table. Its last column supplies deliberately unsuitable possibilities. No new identity or reading of a personal name was required. No exhaustive editorial recertification of the untouched examples is implied.
