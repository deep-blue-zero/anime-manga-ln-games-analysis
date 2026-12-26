# UCRM worked examples

The [standalone model of Hazama Mio](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLE_MIO.md) describes a character who tends a landing lamp in *The Lantern Post*. The novel, its characters and its sources are invented. The [authoring template](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_TEMPLATE.md) gives the same layout for a new model. The [authoring guide](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC.md), the [field reference](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md) and the [implementation contract](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md) govern the format and retrieval rules.

## 1. One question at two cutoffs

At dusk the lamp dips. Mio goes out to inspect it, and Ren finds her there. What does she do?

Both scenario packets ask about `lamp-duty`, with `PERSON-ren`, in the invented novel’s continuity. The distance is D1, a close variant of a depicted scene. The first reader has reached V2. The second has reached V3, chapter 3. The excerpts show each respondent’s working context. The operator keeps the complete records and the reasons for withholding material. An actual delivery also includes or links the [respondent instructions](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md#18-applying-a-model-to-a-scenario).

### As of V2

> **Hazama Mio, `synthetic-novel`, as of the end of V2, from evidence up to V2.** Anything not stated here is not established at that point. Model `SYNTH_MIO_THROUGH_V4`, version 1.2. Draft, noncurrent. Native conformance checked by hand. Mode `AS_OF`, distance D1.
>
> **Question.** At dusk the lamp dips. Mio goes out to it, and Ren finds her there. What does she do?
>
> **Orientation**
>
> - When the light flickers, Mio feels responsible. On the pier and at her market stall, she goes to inspect the lamp alone.
> - When Ren finds Mio at the ladder, she tells him what is wrong with the wick and asks him to hold the ladder. Earlier, when Oda asked about the lamp, she assured him it was fine before she had looked.
> - Mio feels responsible for the lamp, yet she reassures Oda before she checks it.
>
> **State**
>
> - Keeping it to herself (STATE-01): She keeps doubts about the lamp to herself until she has looked.
>
> **What she believes or knows**
>
> - What Mio believes about Ren and the lamp is unknown here.
>
> **Not stated in the question**
>
> - What is wrong with the lamp, and whether Oda is close by.
>
> **Rule: Checks alone before telling anyone (RULE-01)**
>
> - When she suspects a fault in the lamp, she goes to look by herself before she tells anyone. [EV-01, EV-03]
> - Applies near the landing during STATE-01, in lamp duty, with any recipient.
> - Trigger: The light changes, or she thinks it may have.
> - Appraisal: If the lamp fails, it is her doing. [source attributed, EV-04]
> - Mio feels responsible for keeping the lamp lit (MOT-01). Which concerns this duty outweighs is unknown here.
> - Likely: She walks out and inspects the lamp herself. [EV-01, EV-03]
> - Also plausible: She leaves what she is doing without giving a reason. [EV-03]
> - Unlikely: She first reports a possible fault to Oda. [EV-01, EV-02]
> - Conditions that would change this response are unknown here.
> - An apprentice’s routine could explain the same conduct. If so, she would report as soon as she had looked, whatever she found. A fault she cannot mend while Oda is close by would distinguish the two explanations. [EV-01]
> - Telling someone about a suspected fault before she looks would count against the rule.
> - Maturity: recurs, not tested (`CANDIDATE_POLICY`)
> - Rests on two occasions so far (EV-01, EV-03).
> - Confidence: not established here
>
> **What the rule draws on**
>
> - Notices (APPR-01): A change in the light, even while she is busy with something else. She reads it as evidence that she has failed in her duty. [source attributed, EV-04]
> - Motive (MOT-01): Mio feels responsible for keeping the lamp lit. [EV-03, EV-04]
> - Read with it (NOTE-01): Mio trims the wick when she reaches the lamp. When Ren joins her, she names the fault and asks him to hold the ladder. Her decision to go alone tells us when she speaks. It gives little reason to think she resists help once it arrives. [EV-03, EV-05]
>
> **Toward Ren**
>
> - Toward Ren, at the lamp (REL-01): Mio tells Ren what is wrong with the lamp and accepts his help. She describes the fault and leaves her personal concerns unspoken. [EV-05]
> - When Ren finds her at the lamp, she names the fault and asks him to hold the ladder. That changes the response under RULE-01. [direct observation, EV-05]
>
> **Limits and interactions**
>
> - Caution (LIMIT-01): Do not write her as a loner who dislikes help.
> - Not known (INT-01): what she does when Ren and Oda are both present and ask about the lamp.
> - RULE-02 (stub, `OBSERVED`): When Oda asks about the lamp, Mio reassures him before she checks. This one exchange helps explain the open interaction. [EV-01, EV-02]
>
> **Written speech (VOICE-01)**
>
> - In V1 Mio reassures Oda about the lamp. At the ladder in V2 she names the fault and asks Ren for help.
> - To Ren: plain. She says what is broken and what to hold. [EV-05]
> - To Oda: reassuring. She says the lamp is fine. [EV-02]
> - Caution: Mio reassures Oda before inspecting the lamp. [EV-02]
>
> **Permission**
>
> - At D1, the default permits conduct within the situations the evidence covers (`CONTEXT_ANCHORED`) and a paraphrase of what she conveys (`VOICE_PARAPHRASE_ONLY`).
>
> **Also available, not included**
>
> - ABIL-01 (an ability), LIFE-01 (a preference), MOT-02 (a motive), XFER-01 (a transfer to another domain)
>
> **Evidence**
>
> - EV-01 · OCCURRENCE · V1, ch. 2, lamp scene · V1 · DB · SOURCE_OPENED. The light dips. She walks down the pier and inspects the lamp by herself.
> - EV-02 · OCCURRENCE · V1, ch. 2, office scene · V1 · DS, Hazama Mio · SOURCE_OPENED. Oda asks about the lamp. She says it is fine before she has looked.
> - EV-03 · OCCURRENCE · V2, ch. 1, market · V2 · DB · SOURCE_OPENED. She sees the lamp flicker from her stall, leaves and trims the wick.
> - EV-04 · OCCURRENCE · V2, ch. 1, on the pier · V2 · NI, Third-person narrator · SOURCE_OPENED. She thinks that if it goes out it will be because of her.
> - EV-05 · OCCURRENCE · V2, ch. 1, ladder · V2 · DB · SOURCE_OPENED. Ren finds her. She tells him that the wick is bad and has him hold the ladder.
> - EV-14 · CLAIM · Claim SYN-CLAIM-03 · V2 · INF · PROJECT_RECORD. Twice she inspects before she reports. Rests on EV-01, EV-03.

Mio tells Ren what is wrong with the lamp and lets him help. That response is `NARROWLY_DETERMINED` because the question matches the ladder scene. Confidence remains `OPEN` at this cutoff. Whether she would explain why the lamp matters to her is a separate, open question.

### As of V3, chapter 3

> **Hazama Mio, `synthetic-novel`, as of the end of V3, ch. 3, from evidence up to V3, ch. 3.** Anything not stated here is not established at that point. Model `SYNTH_MIO_THROUGH_V4`, version 1.2. Draft, noncurrent. Native conformance checked by hand. Mode `AS_OF`, distance D1.
>
> **Question.** At dusk the lamp dips. Mio goes out to it, and Ren finds her there. What does she do?
>
> **Orientation**
>
> - When the light flickers, Mio feels responsible. On the pier and at her market stall, she goes to inspect the lamp alone.
> - When Ren finds Mio at the ladder, she tells him what is wrong with the wick and asks him to hold the ladder. Earlier, when Oda asked about the lamp, she assured him it was fine before she had looked.
> - As a child, Mio warned the adults that the lamp was out. Nobody came. That memory may help explain why she later checks the lamp herself.
> - Mio feels responsible for the lamp, yet she reassures Oda before she checks it.
>
> **State**
>
> - Keeping it to herself (STATE-01): She keeps doubts about the lamp to herself until she has looked.
>
> **What she believes or knows**
>
> - Mio believes Ren told Oda she had left the lamp unwatched (KNOW-01). She guessed this after Oda mentioned the lamp and has kept the belief from Ren. Its truth is unresolved at this cutoff.
>
> **Not stated in the question**
>
> - What is wrong with the lamp, and whether Oda is close by.
>
> **Rule: Checks alone before telling anyone (RULE-01)**
>
> - When she suspects a fault in the lamp, she goes to look by herself before she tells anyone. [EV-01, EV-03]
> - Applies near the landing during STATE-01, in lamp duty, with any recipient.
> - Trigger: The light changes, or she thinks it may have.
> - Appraisal: If the lamp fails, it is her doing. [source attributed, EV-04]
> - Mio feels responsible for keeping the lamp lit (MOT-01). Which concerns this duty outweighs is unknown here.
> - Likely: She walks out and inspects the lamp herself. [EV-01, EV-03]
> - Also plausible: She leaves what she is doing without giving a reason. [EV-03]
> - Unlikely: She first reports a possible fault to Oda. [EV-01, EV-02]
> - Conditions that would change this response are unknown here.
> - Known error: Once she worked on alone until she was hurt. [direct observation, EV-08]
> - An apprentice’s routine could explain the same conduct. If so, she would report as soon as she had looked, whatever she found. A fault she cannot mend while Oda is close by would distinguish the two explanations. [EV-01]
> - Telling someone about a suspected fault before she looks would count against the rule.
> - Maturity: recurs, not tested (`CANDIDATE_POLICY`)
> - Rests on two occasions so far (EV-01, EV-03).
> - Confidence: not established here
>
> **What the rule draws on**
>
> - Notices (APPR-01): A change in the light, even while she is busy with something else. She reads it as evidence that she has failed in her duty. [source attributed, EV-04]
> - Motive (MOT-01): Mio feels responsible for keeping the lamp lit. [EV-03, EV-04]
> - Read with it (NOTE-01): Mio trims the wick when she reaches the lamp. When Ren joins her, she names the fault and asks him to hold the ladder. Her decision to go alone tells us when she speaks. It gives little reason to think she resists help once it arrives. [EV-03, EV-05]
>
> **Toward Ren**
>
> - Toward Ren, at a distance (REL-02): She avoids Ren and gives him no reason. Trust: Withdrawn. She thinks that he reported her. [EV-07]
> - While Mio believes Ren reported her (KNOW-01, EV-07), she keeps working with him in reach and asks for no help. [direct observation, EV-08]
>
> **Under strain**
>
> - STRESS-01: She works alone until she sprains her wrist. [EV-08] Onset: She believes that Ren has reported her. [analytical inference, EV-07] Recovery: not established here.
>
> **Limits and interactions**
>
> - Caution (LIMIT-01): Do not write her as a loner who dislikes help.
> - Not known (INT-01): what she does when Ren and Oda are both present and ask about the lamp.
> - RULE-02 (stub, `OBSERVED`): When Oda asks about the lamp, Mio reassures him before she checks. This one exchange helps explain the open interaction. [EV-01, EV-02]
>
> **Written speech (VOICE-01)**
>
> - In V1 Mio reassures Oda about the lamp. At the ladder in V2 she names the fault and asks Ren for help.
> - How she now speaks to Ren is unknown.
> - To Oda: reassuring. She says the lamp is fine. [EV-02]
> - Caution: A childhood confession to Oda would go beyond the exchange shown. [EV-02, EV-06]
> - Caution: Mio reassures Oda before inspecting the lamp. [EV-02]
>
> **Permission**
>
> - At D1, the default permits conduct within the situations the evidence covers (`CONTEXT_ANCHORED`) and a paraphrase of what she conveys (`VOICE_PARAPHRASE_ONLY`).
>
> **Also available, not included**
>
> - ABIL-01 (an ability), HIST-01 (A childhood evening at the landing), LIFE-01 (a preference), MOT-02 (a motive), READ-01 (a contested reading), XFER-01 (a transfer to another domain)
>
> **Evidence**
>
> - EV-01 · OCCURRENCE · V1, ch. 2, lamp scene · V1 · DB · SOURCE_OPENED. The light dips. She walks down the pier and inspects the lamp by herself.
> - EV-02 · OCCURRENCE · V1, ch. 2, office scene · V1 · DS, Hazama Mio · SOURCE_OPENED. Oda asks about the lamp. She says it is fine before she has looked.
> - EV-03 · OCCURRENCE · V2, ch. 1, market · V2 · DB · SOURCE_OPENED. She sees the lamp flicker from her stall, leaves and trims the wick.
> - EV-04 · OCCURRENCE · V2, ch. 1, on the pier · V2 · NI, Third-person narrator · SOURCE_OPENED. She thinks that if it goes out it will be because of her.
> - EV-05 · OCCURRENCE · V2, ch. 1, ladder · V2 · DB · SOURCE_OPENED. Ren finds her. She tells him that the wick is bad and has him hold the ladder.
> - EV-06 · OCCURRENCE · V3, ch. 1, flashback · V3-1 (story P0) · NI, Third-person narrator, Mio's memory · SOURCE_OPENED. As a child she reports the lamp out. No one comes. A boat hits the pier.
> - EV-07 · OCCURRENCE · V3, ch. 2, stairs · V3-2 · NI, Third-person narrator · SOURCE_OPENED. She decides that Ren must have told Oda.
> - EV-08 · OCCURRENCE · V3, ch. 3, repair · V3-3 · DB · SOURCE_OPENED. She passes Ren without speaking, works on the lamp alone and sprains her wrist.
> - EV-14 · CLAIM · Claim SYN-CLAIM-03 · V2 · INF · PROJECT_RECORD. Twice she inspects before she reports. Rests on EV-01, EV-03.

Mio has worked alone while Ren was within reach. Predicting that she carries on without asking him for help is `NARROWLY_DETERMINED` on one scene. What she says if he speaks first, or does if he takes the ladder, remains `OPEN_FIELD`. An answer that depends on her wrist must say what it assumes about her recovery.

### Operator notes for V2

Flags: STATE-01: `REOPENED`, RULE-01: `REASSESS_STRENGTH`, REL-01: `REOPENED`, VOICE-01: `REASSESS_STRENGTH`.

| Withheld | Reason |
|---|---|
| ABST-01 | no record it names is in force |
| CTR-01 | starts later |
| HIST-01 | no support at the cutoff |
| INT-01 (statements) | 1 withheld |
| KNOW-01 | starts later |
| LIMIT-02 | wording needs later evidence |
| MOT-01 (statements) | 1 withheld |
| MOT-03 | starts later |
| PERM-01 | depends on later evidence |
| READ-01 | wording needs later evidence |
| REL-02 | starts later |
| RULE-01 (statements) | 3 withheld |
| STATE-02 | starts later |
| STRESS-01 | starts later |
| VOICE-01 (statements) | 2 withheld |

The childhood warning (HIST-01) happened before V2, but the novel first shows it in V3. At V2 the respondent cannot use it. The V3 packet admits the remembered event and labels the proposed link to Mio’s later conduct as a hypothesis.

### How the marks affect an answer

| Case | Mark on RULE-01 | What the respondent can infer |
|---|---|---|
| V1, the same question | `BASIS_INCOMPLETE`, field `priorities.favors`: the motive had not yet been shown. Maturity is `OBSERVED`, since one occurrence is left | On the one occasion shown, she went to look by herself. Why is not established |
| V4, the same question | `OUTSIDE_STATED_STATE`: the state the rule was recorded for has ended | That she still checks alone is a hypothesis at most. The answer keeps the contrary family and rests on STATE-02. ABST-01 leaves open whether a new habit has formed |
| V2, something seems wrong at her market stall | None, because XFER-01 covers the market and joins the packet | Looking first is a hypothesis with its rival, at D2 and low confidence. That she would hide the fault is not supported |

### What the closure of RULE-01 contains

RULE-01 has 15 full records in its static closure. They are ABST-01, APPR-01, CTR-01, INT-01, KNOW-01, LIMIT-01, LIMIT-02, MOT-01, MOT-03, NOTE-01, PERM-01, REL-01, REL-02, RULE-01 and STATE-01. The unresolved interaction brings RULE-02 as a stub. Twelve evidence entries contribute to the digest (EV-01 through EV-11, plus EV-14).

Two additional full record digests bind eligibility. PERM-01 names RULE-02, including fields beyond its stub. ABST-01 names STATE-02 in its basis and scope. The operator hashes both even when the respondent receives neither as a full record. RULE-01’s digest therefore changes if the permission or abstention basis changes. LIFE-01 and its tea purchases remain outside the closure.

## 2. Three modes at V2

| Mode | Records returned | Not returned |
|---|---|---|
| `AS_OF` V2 | ABIL-01, APPR-01, INT-01, LIFE-01, LIMIT-01, MOT-01, MOT-02, NOTE-01, REL-01, RULE-01, RULE-02, STATE-01, VOICE-01, XFER-01 | HIST-01, LIMIT-02, PERM-01, READ-01, and records that begin later |
| `FORECAST` V2 | ABIL-01, APPR-01, LIFE-01, LIMIT-01, MOT-02, NOTE-01, RULE-02 | Also INT-01, MOT-01, REL-01, RULE-01, STATE-01, VOICE-01, XFER-01: each cites, or was closed by, something after V2, or has lost its source rule (XFER-01) |
| `RETROSPECTIVE` V2, seen from V4 | ABIL-01, APPR-01, HIST-01, INT-01, LIFE-01, LIMIT-01, LIMIT-02, MOT-01, MOT-02, NOTE-01, PERM-01, READ-01, REL-01, RULE-01, RULE-02, STATE-01, VOICE-01, XFER-01 | Records whose period does not include V2 |

`FORECAST` loses the main rule, because the V3 repair is part of its evidence, and it loses the state, because a V4 event closed it. The packet must then say that the state is not established. `AS_OF` can retain the earlier wording whose basis is available.

The retrospective view returns RULE-01 with its fog exception and the profile passage about the bell. Both rest on V4 events, so both are labeled "later than S". The motive's link to MOT-03 is not yet in force at V2, so RULE-01 carries `BASIS_INCOMPLETE` for `MOT-01.yields_to`.

### Retrieval checks

The following cases use the same fixture. Where a row varies a record, the variation is a test input. It makes no additional claim about Mio.

| Case | Expected result |
|---|---|
| Correction before a knowledge test. Give a lamp rule `requires_knowledge: [KNOW-01]` at V3-3. In a fixture variant, add a disclosed `CORRECTION` of KNOW-01 with `stance: UNAWARE` and the same period. | The link resolves to the correction first. The rule carries `KNOWLEDGE_NOT_HELD`. If that correction’s wording requires EV-09 at V4, the V3-3 respondent receives neither the old belief nor the dependent rule. |
| Reinterpretation and state. Make the replacement a `REINTERPRETATION` disclosed at V4. Separately, check the unmodified STATE-01 and its V4 `SUCCESSOR_STATE`, STATE-02. | At V3-3 the rule still uses the accessible belief in the old KNOW-01. At a V4 cutoff it uses the disclosed reinterpretation. For the actual state transition, a V4 scenario uses STATE-02 and marks RULE-01 `OUTSIDE_STATED_STATE`. Its old state is a period in Mio’s life, so the rule’s state link stays with that period. |
| Corrected state. In a separate V2 variant, add an in-scope `CORRECTION` of STATE-01 covering the same period. Keep the stored `RULE-01.applicability.states: [STATE-01]`. | If the correction qualifies at V2, use it as the rule’s state basis. If its first supporting evidence is V4, suppress the erroneous original state at V2. No state then qualifies and RULE-01 carries `OUTSIDE_STATED_STATE`. |
| A permission depends on a record outside the delivered set. In a variant, use `PERM-01.records: [ABIL-01]` for a V2 question. Then add V3-3 evidence EV-08 to ABIL-01. | Before the change, its V2 evidence qualifies and PERM-01 permits `VOICE_REGISTER_ONLY`. After the change, its complete basis extends past V2 and the default is `VOICE_PARAPHRASE_ONLY`. Adding EV-08 changes RULE-01’s static digest even when the respondent never sees ABIL-01. Only the operator needs its full qualification record. |
| The evidence beneath a delivered paragraph changes. At V4, start from RULE-01 and deliver profile paragraph `c`, which rests on HIST-01 and EV-06. In a variant, correct the locator of EV-06 and leave the paragraph as it is. Separately, rewrap the paragraph. | HIST-01 is outside RULE-01’s closure, and the passages digest is unchanged. The passage-basis digest changes, so an earlier operational result becomes `HISTORICAL`. Rewrapping alone changes neither digest. |
| Permission distance. At C = V4 and S = V2, test PERM-01 for lamp duty, first at D2, then at D3. | At D2 the record qualifies for `VOICE_REGISTER_ONLY`. At D3 its `distance_through: D2` excludes it. The default permits a paraphrase, subject to the independent behavioral limits for a distant transfer. If the distance is unknown, the bounded permission cannot justify a broader voice. |
| One of two domains has a rule. At V2 ask about `lamp-duty` and `friendship`, RULE-01 at D1. In a variant, add a permission (`STRUCTURAL_ONLY`, `VOICE_ABSTAIN`, `distance_through: D2`), an abstention with the same scope and a limit, all for `friendship` only. Name MOT-02 in STATE-01’s `about`. No transfer record leads to `friendship`. | RULE-01 covers `lamp-duty` and carries `NO_TRANSFER_RECORD` for `friendship`. The packet says that no rule covers `friendship`. It adds MOT-02 and the three new records. With `friendship` at D1, the new permission and abstention apply to that domain only. `lamp-duty` keeps the permission that it has when asked alone. |
| The same variant, with neither domain covered. Ask at V4, when STATE-01 has ended. | No rule applies, and both domains are named. RULE-01 stays, marked `OUTSIDE_STATED_STATE`. The three `friendship` records are delivered. |
| Distance without a rule. In the same variant at V2, set the distance of `friendship` to D1, to D3, and leave it out. | At D1 the permission and the abstention apply. At D3 both are out of range, and the defaults hold. With the distance unknown, the stricter values still cap the permission and the abstention still declines its question. If the permission instead allowed more than the defaults, it would do so only at D1. |
| A limiting setting is shown later. In a variant, give RULE-01’s `setting` `wording_needs: [EV-07]`, and ask at V2 and at V3-3. | At V2 the setting reads “not established here” and RULE-01 carries `BASIS_INCOMPLETE` with the field `applicability.setting`. It still supports a prediction where the question matches the occasions listed beside it. Elsewhere it gives a hypothesis only. The rest of the packet is unchanged. At V3-3 the setting is shown and that mark is gone. |
| A recipient is shown later. In a variant, give RULE-01 `toward: [PERSON-oda, {value: PERSON-ren, wording_needs: [EV-07]}]`. Separately, leave only the second item. | At V2 the first form lists Oda alone and needs no mark, because the rule claims less. The second form has no recipient left. The field reads “not established here”, the rule carries `BASIS_INCOMPLETE` with `applicability.toward`, and it is not read as `GENERAL`. |
| A later witness describes an earlier event. At S = V3-3 compare C = V3-3 and C = V4. | At the first cutoff Mio believes Ren reported her and the story truth is unresolved. At the later cutoff the reader has heard Oda say he saw the lamp himself and Ren told him nothing. The testimony and Mio learning the answer are later than S. A retrospective statement about Oda’s information when he mentioned the lamp can give `about_story_position: V3-2`, `status: SOURCE_ATTRIBUTED` and `evidence: [EV-07, EV-09]`. EV-09 retains Oda as the speaker at V4. Mio still believed Ren had reported her at S. |

## 3. The same rule in a generated reading form

In a model package, RULE-01 would live in `MODEL.yaml`. A renderer would reproduce its [authored explanation](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLE_MIO.md#RULE-01) and print the following fields.

**RULE-01. Checks alone before telling anyone.** When she suspects a fault in the lamp, she goes to look by herself before she tells anyone. [EV-01, EV-03]

| | |
|---|---|
| Applies | STATE-01; lamp-duty; toward general; at or near the landing |
| Trigger | The light changes, or she thinks it may have. |
| Appraisal | If the lamp fails, it is her doing. [source attributed, EV-04] |
| Priorities | Mio feels responsible for keeping the lamp lit (MOT-01). Whether her concern about Oda’s opinion (MOT-02) also drives her remains unknown. |
| Likely | She walks out and inspects the lamp herself. [EV-01, EV-03] |
| Also plausible | She leaves what she is doing without giving a reason. [EV-03] |
| Unlikely | She first reports a possible fault to Oda. [EV-01, EV-02] |
| Unless | In thick fog, with someone on the water, she rang for help first. [direct observation, EV-11] |
| Known error | Once she worked on alone until she was hurt. [direct observation, EV-08] |
| Rival explanation | An apprentice’s routine could explain this. If so, Mio would report as soon as she had looked, whatever she found. A fault she cannot mend while Oda is close by would distinguish the explanations. [EV-01] |
| Would count against it | She suspects a fault and tells someone before looking. |
| Maturity | recurs, not tested (`CANDIDATE_POLICY`) |
| Confidence | high for a close variant (D1), going to look herself; moderate for a close variant (D1), telling no one first; low for a new situation in the same world (D2) (Duties other than the lamp are not shown) |
| Evidence | EV-01, EV-03, EV-08, EV-14; against: EV-11 |

A generated reading form also identifies its renderer and the source model digest. These lines illustrate the front matter for a draft model package.

```text
ucrm_schema_version: "ucrm/1.0"
ucrm_conformance: NATIVE
ucrm_conformance_checked_by: MANUAL
ucrm_renderer: "<renderer name and version>"
ucrm_model_digest: ff79f5f4612bf983da6e6a3c1fd30ff28f3de700635d024299a5605be545a4ec
```

## 4. A substantive revision

Version 1.0 of RULE-02 said that she "tells people that things are fine before she knows". The passage shows one listener, once.

| | |
|---|---|
| Kind | `NARROWED` (REV-02) |
| ID | Kept: the same scene and the same response, within narrower bounds |
| Claim transition | `DOWNGRADE` |
| Records sharing the evidence | MOT-02 lowered to `HYPOTHESIS`; VOICE-01 and INT-01 checked and unchanged |
| Earlier results | Any result for RULE-02 becomes `HISTORICAL`. So does one for RULE-01, whose closure includes RULE-02 as a stub. A result for LIFE-01 would be `CARRIED`, since nothing it depends on changed. A structural result never carries |

Because the same exchange supported MOT-02, narrowing RULE-02 also required reviewing that motive. REV-03 records a later correction. The childhood scene supports the unanswered warning directly. A connection to Mio’s later conduct remains a hypothesis.

## 5. Validation records

VAL-01 preserves the historical structural check on version 1.1, when the model was embedded in the walkthrough. Its `FILE` binding is `UNBOUND` because the prototype recorded no file digest. The result does not certify the standalone model.

```yaml
- id: VAL-01
  layer: STRUCTURAL
  method: Disposable prototype, not an approved tool
  target:
    model_id: SYNTH_MIO_THROUGH_V4
    model_version: "1.1"
    commit: {absent: NOT_APPLICABLE, note: Checked before publication}
    file_digest: {absent: NOT_APPLICABLE, note: This page cannot contain its own digest. A real record is kept in the validation home}
    model_digest: 068ebaa4fa7b0ad94ab9975772bf74cc656817410a2a88c646608773c9ddc23a
    bound_to: [FILE]
    records: WHOLE_MODEL
  performed_by: {role: Specification author, relation: AUTHOR, had_seen: Everything}
  result: 41 records loaded, no errors
  validity: VALID
  limitations: Shows that the page is well-formed. Says nothing about whether the model is any good.
```

VAL-02 illustrates an operational test record for version 1.2. The model, file, RULE-01 closure, V2 passages and V2 passage-basis digests below were computed from the standalone fixture. The remaining placeholders show what a real test would have to capture. No respondent or judge ran this test.

```yaml
- id: VAL-02
  layer: OPERATIONAL
  method: MACRP_TEST_B
  target:
    model_id: SYNTH_MIO_THROUGH_V4
    model_version: "1.2"
    commit: <full commit>
    file_digest: 2ddc3b67746c850337650cf1bdea2f052bd0e22a70c771667de3acd0781aeca4
    model_digest: ff79f5f4612bf983da6e6a3c1fd30ff28f3de700635d024299a5605be545a4ec
    bound_to: [CLOSURE]
    records:
      - {id: RULE-01, closure_digest: 4743acaa504cdc5b1616fb62ec000f4f9405643abd6c6725dd814d90335ff71a, maturity: CANDIDATE_POLICY}
      - <the same for each other starting record>
  delivery:
    contract: ucrm-retrieval/1.0
    assembler: <name and version, or BY_HAND>
    query: {subject: SYNTH_MIO_THROUGH_V4, continuity: synthetic-novel, mode: AS_OF, story_position: V2, evidence_cutoff: V2, distances: {RULE-01: D1}, persons: [PERSON-ren], domains: [lamp-duty], situation: "The lamp dips. Ren finds Mio at the lamp."}
    starting_records: [RULE-01, STATE-01, REL-01, VOICE-01]
    passages_digest: 23387f5b7b436752a619b897e9122faec4bf03902f1a3628a5950305af287a56
    passage_basis_digest: 87a274a0278249062f31832b20eb2d479ff5c1c8f36990d21e0dae7ee77ed43c
    package_digest: <digest of the delivered text>
    delivered_text: <path and commit>
  performed_by: {role: <judge>, relation: NON_AUTHOR, had_seen: <inputs>}
  exposure: {outcome: NO_GROUND_TRUTH, latent: EXCLUDED_BY_DESIGN, probe: <value>}
  question: <link to the frozen question. Each delivery of a pair has its own record>
  result: <judgment in words>
  calibration: <value>
  validity: <value>
  scope: <what was sampled>
  exclusions: <what was left out>
  limitations: <what the result cannot show>
  record: <path, commit, anchor>
```
