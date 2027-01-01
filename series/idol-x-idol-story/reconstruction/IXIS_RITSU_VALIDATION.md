---
title: "IDOL x IDOL STORY! — Senba Ritsu, validation of the V10 prediction register"
series: idol-x-idol-story
artifact_id: IXIS_RITSU_VALIDATION
artifact_type: model_validation_record
subject: "Senba Ritsu (千馬律, IXIS-P0018)"
state: "Ritsu@V10, tested on V11–V12"
temporal_boundary: "Register: V01–V10; test material: V11–V12"
basis_commit: b111c0f564f3d5158a80ee32f4eb43c2870968c5
generation: IXIS-G1
version: "1.0"
status: canonical
authority_scope: "Adjudication of the frozen register and audit of the later model; no literary findings"
source_boundary: "IXIS-JP-V11-W01 and IXIS-JP-V12-W01, with their readings and page notes"
canonical_home: series/idol-x-idol-story/reconstruction/IXIS_RITSU_VALIDATION.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Senba Ritsu: validation of the V10 register

## 1. Design and exposure

**Kind of test: held-out test.** V11 and V12 were withheld from the author by instruction, and compliance was checked by a log of the tool calls. The separation was not technically sealed. The [register](IXIS_RITSU_PREDICTION_REGISTER_V10.md) was committed at `b111c0f56` before the test and has not been edited.

**Order of the test.** The tester first listed the scenes of V11–V12 in which Ritsu responds to something, 41 entries, and closed that list. Only then was the register opened. Judgement went by opportunity first and by fit second.

**What the author had seen.** The log names one call outside the packet that was worth checking, the first lines of a freeze register, which hold front matter only. One line of a working rule named V11: the White and Black groups change members at V11 i0014. The same rule text says that a live vote exists beside other orders and that V12 ends the supply. The register states all this itself.

**Whether it could have helped.** The regrouping makes the conditions of P01 and P03 likelier to occur. It does not say who leads, who is ranked where or how Ritsu takes it, and V04 and V07 had already shown a regrouping after a stage. The occurrence of those two conditions therefore earns no credit; the response does. No other prediction touches the exposed facts. Whether the underlying language model met the work in training cannot be excluded; the author states that nothing of the later course was known.

**Pages opened by the tester (13).** V11 i0019, i0049, i0129, i0130, i0144, i0146, i0154; V12 i0076, i0077, i0091, i0142, i0159, i0160. Everything else rests on the page notes. English renderings are working translations.

## 2. Outcomes

| Outcome | Predictions | Number of 16 |
| --- | --- | --- |
| SUPPORTED | P01, P03, P14, P16 | 4 |
| PARTLY_SUPPORTED | P02, P12 | 2 |
| CONTRADICTED | P05, P10, P15 | 3 |
| NO_DIAGNOSTIC_OPPORTUNITY | P04, P06, P07, P08, P09, P11, P13 | 7 |
| CONFOUNDED, UNRESOLVED | none | 0 |

Nine of the sixteen met an opportunity. Of the six D0 predictions, four are supported and two had no opportunity. Of the ten D1 predictions, none is fully supported, two are partly supported, three are contradicted and five had no opportunity. Of the six marked as departing from the generic expectation, P03 is supported, P05 and P10 are contradicted, and P07, P11 and P13 had no opportunity.

| ID | Opportunity | Outcome | Evidence and reason | Would the generic sketch have done as well? |
| --- | --- | --- | --- | --- |
| P01 | Yes: the individual list, Ritsu fourth and White | SUPPORTED | A firm smile at her name (V11 i0018 P5), wide eyes and a drop at the word of the jinx (i0019 P1), then only 「はい……！」 ("Yes...!") (i0019 P4). A smile for Ibuki's place (i0021 P1). The clause on later talk is not shown | Nearly. Others called up answer with a short "yes" too, and the place was a good one |
| P02 | Yes, slight: Michiru leaves | PARTLY_SUPPORTED | Ritsu stands in the row, smiling faintly, brow a little drawn, without a word (V11 i0049 P6). Tone and silence about loss fit; tease and exact merit are missing. Michiru was no close friend of hers | No tears or promises; but the face of one in a row separates little |
| P03 | Yes: the new White group needs a leader | SUPPORTED | Ritsu asks 「リーダー誰にする？」 ("Who shall be leader?") (V11 i0130 P3), offers 「シュリッペでも面白いと思うけど」 ("I think Shurippe would be fun too") when she is named herself (i0131 P1), and takes the post on everybody's vote with 「そうなる気がしてたよ〜」 ("I had a feeling it would come to that") (i0131 P5). The other name comes as an answer, not as her opening move | No. "Takes command" fails |
| P04 | No | NO_DIAGNOSTIC_OPPORTUNITY | In the cooking nobody holds an office. When the rice fails, Ritsu runs for the missing food, 「取りに行ってくる!!」 ("I'll go and fetch it!!") (V11 i0077 P2): in the spirit of T01, but the condition is not met. Afterwards she is herself the one in charge | Not tested |
| P05 | Yes: Monaka sits alone, bent, on a bench | CONTRADICTED | Ritsu says 「ほっときな」 ("Leave her be"), looking away, stays where she is when Ibuki goes, and explains to the others that this is everyday life there (V11 i0144 P4, P9; i0146 P1–P3). She neither goes nor plays anything down to the person hurt. A near case agrees with the content: Mimi, low, but in the ring and not withdrawn, gets an embrace and a joke at Ritsu's own cost, 「疫病神の私に分けろ〜〜!!」 ("share it with me, the jinx!!") (V12 i0071 P5) | It fails on the bench as well. With Mimi's vexation, where Ritsu offers an ear and finds a teacher (V11 i0155 P2, i0168 P1), the sketch does better |
| P06 | No | NO_DIAGNOSTIC_OPPORTUNITY | Aria names a suspicion and withdraws it in the same breath (V11 i0019). Nekota's remark on her idleness is not shown to reach her (i0065 P6) | Not tested |
| P07 | No | NO_DIAGNOSTIC_OPPORTUNITY | Aria brings up the called-off auditions as an assurance that it will not happen, and Ritsu makes no joke before her (V11 i0019). The joke about her bad luck does return, on another occasion (V12 i0071 P5) | Not tested |
| P08 | No | NO_DIAGNOSTIC_OPPORTUNITY | No stage in either volume | Not tested |
| P09 | No | NO_DIAGNOSTIC_OPPORTUNITY | As P08 | Not tested |
| P10 | Yes: a live broadcast game | CONTRADICTED | Before some 28,000 viewers Ritsu asks Hitoe, with half-closed lids and a small smile, 「さっきビールって書いてなかった？」 ("Didn't you write 'beer' just now?") (V12 i0142 P2). On the first evening she winks into the lens at arm's length (i0130 P4, page notes). No tension, no failing words. Bound: a seated game among friends, with Mimi presenting, and no formal speech | Yes, it does better here |
| P11 | No | NO_DIAGNOSTIC_OPPORTUNITY | Mimi stands far above her in the vote; Ritsu speaks of Mimi's restraint, not of a place between them (V11 i0154). First and second at V12 i0178 bring no talk | Not tested |
| P12 | Yes, twice | PARTLY_SUPPORTED | To the surprise announcement of the cooking she asks 「料理対決ですか？」 ("Is it a cooking contest?") and goes to work on the answer (V11 i0056 P5–i0058 P4). At the rules of the fourth assessment, where the gap is plain, it is Hitoe who asks, and Ritsu listens gravely (i0108 P2–P5) | About as well |
| P13 | No | NO_DIAGNOSTIC_OPPORTUNITY | She says why she had not lived in the dormitory, not why she wants the debut. As leader she asks the others what idols they want to be and names no wish of her own (V11 i0136 P2) | Not tested |
| P14 | Yes, often | SUPPORTED | 「ミミ助」 (V11 i0138 P4, i0154 P5), 「ブッキー」 (V12 i0091 P2), bare 「偏」 (V11 i0059 P2, i0126 P2), plain forms throughout; ですか and はい to Aria. 「ホウちゃん」 and Aria's name in her mouth do not occur. A playful です to Mimi (i0168 P4) is no breach | No. Only Monaka, a junior and no entrant, is "-chan" |
| P15 | Yes, twice | CONTRADICTED | "I had half given up" is held in earnest to the last balloon of the chapter (V11 i0146 P6–i0147 P3). The avowal about Monaka's three ends, eyes down, on 「ミュートしてた」 ("I had it muted") (V12 i0160 P5), and others turn the talk (i0161). A small smile stands before the first (V11 i0146 P6); no laugh, joke, retraction or change of matter follows either. The predicted endings are partly there (だけどさ, しさ, だよ) | The sustained tone, yes; the "moving speech", no |
| P16 | Yes: one post signed （リツ） | SUPPORTED | 「お酒、飲めないじゃないですか〜?」 ("one can't very well drink, can one~?"), with her longing for beer (V12 i0148): polite, cheerful, one small matter | No. Neither resolve nor summary |

## 3. Abstentions and decoys

| ID | Judgement | Ground |
| --- | --- | --- |
| A1 | Rightly left open (UNRESOLVED) | "Had half given up" stands in the past, the stifling in the present (V11 i0147 P1). Aria sees her leaning forward (i0018 P6). That the wish of V09 has lasted is likely (INFERENCE, MODERATE); what carries it is not said |
| A2 | Rightly left open (NO_DIAGNOSTIC_OPPORTUNITY) | Nobody tells her of the demanded debut |
| A3 | Rightly left open (NO_DIAGNOSTIC_OPPORTUNITY) | No such choice arises |
| A4 | Rightly left open (NO_DIAGNOSTIC_OPPORTUNITY) | Hitoe names Ritsu as a measure to Suzu, not to Ritsu (V12 i0181 P1) |
| X1 | Decoy rightly rejected, with a bound (SUPPORTED) | She does not correct a junior in earnest. She does *play* the stern senior, an arm round Monaka and 「ケチをつけてくれたねぇ？」 ("you ran her down, didn't you, eh?"), and drops it at once: 「別に私達に謝らなくていいよ」 ("You needn't apologise to us") (V12 i0076 P5–P6, i0077 P2) |
| X2 | Decoy rightly rejected, weakly (SUPPORTED) | Alone with Mimi and on the subject of Mimi's rank she confesses nothing of the kind (V11 i0154–i0155) |
| X3 | Not tested (NO_DIAGNOSTIC_OPPORTUNITY) | No place is denied her. "Mostly first among the trainees" (V11 i0154 P6) explains an offer and claims nothing |
| X4 | Not tested (NO_DIAGNOSTIC_OPPORTUNITY) | No stage |

## 4. What the register did not foresee

These scenes were on the tester's list before the register was opened.

| Scene | What is missing |
| --- | --- |
| V11 i0144–i0147; V12 i0159–i0160 | Distance as self-protection: Ritsu keeps away from juniors because she could not bear to see them vanish again |
| V11 i0116 P5–i0117 P2; i0130 P1 | A question about where she lives is met with a phrase that tells nothing, or a denial, and not with a joke; the second asking, which offers a ground, gets the truth |
| V11 i0129 P1–P6 | Slow, late assent to an outsider, with a condition |
| V11 i0136 P2, i0138 P4; V12 i0091 P2, i0130 P4 | How she leads once she holds the office: she puts the question to all, takes the word back with a joke, decides when it presses, 「ブッキーを信じよう」 ("Let's trust Bukkie"), and leaves the front to Mimi |
| V11 i0154 P4–P6, i0167–i0168 | Care by arrangement: she waits until the pupils have gone, offers a place for joy, and finds Mimi a teacher |
| V12 i0074 P8–i0077 | A staged fright that ends in a talk between the two concerned |
| V12 i0159 P3–P4 | A friend's avowal draws out her own |
| V11 i0099 P2 | Fear in the group is met with a sober general sentence, 「でもいずれ通る道」 ("But it's a road to be passed some time") |

## 5. What the test shows and does not show

It shows that the register knew how Ritsu speaks, how she behaves towards an office and how she writes for the public. Three of its four successes beat the generic sketch, and all four lie at distance D0. Its transfers did not hold: no D1 prediction is fully supported. In each of the three contradictions a response attested in one setting had been carried into another. The care shown to fellow entrants was expected for a junior trainee as well (P05), the stiffness of formal public speech for a broadcast game among friends (P10), and the joking retreat after one avowal for every avowal (P15). In V11–V12 Ritsu is slow to go near a hurt that belongs to the trainees' world, at ease before the camera, and earnest without a turn among a few who listen.

Seven predictions were not reached. The test therefore says nothing about Ritsu on a stage, under blame, against a friend for one place, or when the audition is in danger, and the register's claims about competition remain untested. Two volumes cannot tell a lasting change from a side that had not been shown before. That she had kept her distance before V11 follows from her "yes" when Mimi asks whether that is why she does not live in the dormitory (V11 i0146 P4–P6), so REVEALED_NOT_NEW is likelier than development for that point (INFERENCE, MODERATE). Her disbelief in Monaka's three belongs to the weeks between V11 and V12.

## 6. Consequences for the rules

| Rule | Consequence |
| --- | --- |
| T01 | Keep; confirmed once more at D0. Needs a separate rule for conduct once she holds the office |
| T02 | Untested. Keep as candidate |
| T03 | Keep for praise and rank; for blame untested since V10 |
| T04 | Change. It holds for a companion within the group (V12 i0071). It fails for a junior trainee hurt outside it (V11 i0144). "No instruction" does not exclude finding a teacher. The recipient and Ritsu's own stake belong in the trigger |
| T05 | Change. The joke at her own ill luck returns, but the earnest avowal is no longer a single exception (V09, V11, V12). State what releases it: a second question with a ground offered, or another's avowal, before a few |
| T06 | Untested. Keep as candidate |
| T07 | Narrow to formal speech and sudden exposure; it does not cover an easy broadcast among friends |
| T08 | Weaken: one short question asked, one plain opening left to Hitoe |
| T09 | Not tested by a prediction of its own. Compatible: she credits Yuri with Mimi's progress (V12 i0155 P3) |
| T10 | Untested in words. Compatible with V11 i0018 P6 and i0147 |
| T11 | Keep. Add 「シュリッペ」, 「ノン」, bare 「優梨」 (Yuri), 「萌夏ちゃん」, the ceremonious joke and the played drawl |

No rule reaches PROMOTED_POLICY by this test except, within their D0 scope, T11 (address and plain forms among entrants) and T01 (the leader question in a new group). A changed rule is untested in its new form.

## 7. Fidelity audit of the V12 model

After the test the author of the register wrote the [operational model](IXIS_RITSU_MODEL_V12.md) and its [evidence map](IXIS_RITSU_EVIDENCE_MAP.md). The tester compared each rule with the page notes at its main locators and opened one further page (V05 i0118). A script found every Japanese quotation of both files in the notes. This audit concerns fidelity to the pages. It tests no prediction and promotes no rule.

**Result after repair.** All fourteen rules PASS_WITH_BOUND. None passes without a bound, and none is left at NEEDS_TARGETED_SOURCE_REVIEW or INSUFFICIENT_EVIDENCE. The audit raised twenty-four findings; the author carried out all of them, and the tester checked each repair in the text.

| Rule | Descends from | What was repaired | Standing after the test |
| --- | --- | --- | --- |
| R01 | T01 | Ground for naming Ibuki: Ritsu's own feeling of a wall, not the jury's later reading | Leader question supported at D0 on a single test (P03); the rest had no opportunity |
| R02 | new | One question put to all, not to each in turn; the two lonely decisions are unlike each other | **Untested** |
| R03 | T02 | Order of play and reckoning in V05, which had been reversed | No opportunity |
| R04 | T03 | Her interest in Aria's purpose is shown for orders to others, not for a verdict on herself (V05 i0118 P3–P4) | Praise and rank supported at D0 (P01); blame had no opportunity |
| R05 | T04, changed | She may ask once what is wrong; she does not press | **Untested in this form** |
| R06 | new | Both occasions concern the same junior and her partners | **Untested** |
| R07 | T05, changed | Scope widened to the talk with her mother, on which the rule relies | **Untested in this form** |
| R08 | new | At V12 i0160 two triggers meet and cannot be told apart | **Untested** |
| R09 | T06 | Nothing | No opportunity |
| R10 | T07, narrowed | The appraisal had her fear for others; on the page she fears to be held back herself after a debut (V08 i0139 P1) | **Untested in this form** |
| R11 | T08, weakened | Nothing | **Untested in this form** |
| R12 | T09 | One locator that names no merit removed | No prediction of its own |
| R13 | T10 | "Without complaint" reduced to "without refusing" | No opportunity |
| R14 | T11 | Promotion limited to plain forms and the three names that occurred in the test | Supported at D0 (P14, P16); the other names untested |

Outside the rules the audit corrected the ground for the age of her avoidance (V11 i0146 P4–P6 in place of 「また」, "again", at V12 i0160 P5), the content of Aria's acquittal (V11 i0019 P2), a gloss that turned a discovery into an error of memory (V12 i0160 P3), and the account of where model and portrait differ.

**Two changes of one condition.** *The bench of V11 i0144 with Mimi in Monaka's place:* the answer changes from "leave her be" to company, because R05 and R06 separate companions from juniors. With the same junior in another place the answer stays, and no rule claims otherwise. *V12 i0160 without Ibuki's avowal:* R08 still expects the avowal, by its third trigger. The page cannot show whether that is right, and the rule now says so. One case lies outside all rules, a first intimate question from one friend alone. R07 now names the gap.

**One rule traced: R08.** Its evidence is the door in V05 (i0137), the walk in V09 (i0015), the park in V11 (i0146–i0147) and the evening in V12 (i0160). It forecasts plain sentences without a request for comfort. It excepts the presence of the person concerned and a large audience. Its history is the failure of P15, which had expected a joke after every earnest word. Two of the four occasions belong to the test material. The rule explains the failure and has not itself been tested.

**Relation to the portrait.** Two differences remain and are stated in the model. The model has less confidence in a joke after a stated wish. It lets the relation, companion or outsider, decide between comfort and distance, where the portrait looks to the likeness of the case. The scene at the bench cannot separate these two readings.
