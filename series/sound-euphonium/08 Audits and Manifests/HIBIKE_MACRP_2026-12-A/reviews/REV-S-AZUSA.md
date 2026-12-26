---
title: "REV-S-AZUSA: self-containment review of the Sasaki Azusa character monograph (draft 0.1)"
artifact_id: REV-S-AZUSA
artifact_type: macrp_self_containment_review
run_id: HIBIKE-MACRP-2026-12-A
status: draft_noncurrent
authority: none
source_supersedes: none
promotion_state: not_promoted
do_not_use_as_literary_evidence: true
reviewed_artifact:
  path: "<working plane>/drafts/AZUSA/HIBIKE_AZUSA_CHARACTER_MONOGRAPH.md"
  sha256: 7fc3eb44b735731d4958a2b589ac49a0c7cff433114cead2e2d647de2ec23110
assignment_brief:
  path: "<working plane>/packets/REV-S-AZUSA.md"
  sha256: ce52167f6bea5a560986c7aeeb7ec19c56a9bb544132dd6cb800a0eb9634d41d
reviewer_role: self_containment_reviewer
created: 2026-12-06
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
---

# REV-S-AZUSA: self-containment review of the Sasaki Azusa monograph (draft 0.1)

This review tests one property: whether a reader given only the monograph could build a substantially faithful account of the character within its stated scope. It does not check fidelity and says nothing about accuracy to the source. Every answer below comes from the monograph alone. Section numbers (§N) and occurrence keys (NNN = OCC-AZUSA-NNN) refer to the monograph.

## 1. Receipt

**Role.** Self-containment reviewer (initiation policy §5.5.1, acceptance item 1, as named in the brief). I did not write the draft.

**Hash checks.**
- Brief: computed `ce52167f6bea5a560986c7aeeb7ec19c56a9bb544132dd6cb800a0eb9634d41d`. Matches the expected value.
- Reviewed document: computed `7fc3eb44b735731d4958a2b589ac49a0c7cff433114cead2e2d647de2ec23110`. Matches the brief.

**Inputs actually read.**
- Character material: exactly one file, the reviewed monograph (890 lines). I read all of it in two windows, lines 1–650 and 651–890.
- Instructions only, not character material: the frozen brief `packets/REV-S-AZUSA.md` and the caller's invocation message.
- Runtime context injected automatically, not opened by me: the workspace `AGENTS.md` and an auto-memory index. Neither contains material about this character or this work.
- Nothing else was opened. I did not use the source text, the repository, git, the web, any other draft or packet, any scratch directory, or the runtime's shared session scratchpad. Hashes were computed with `Get-FileHash` on the brief, the reviewed document and, at the end, this output.

**Latent-knowledge intrusions.** Each item below is something I noticed I knew or suspected that the document does not say. None of it is credited to the document.
- **LK-01. Franchise recognition.** I recognise 響け！ユーフォニアム and have general background familiarity with its main school cast. I knew surname readings that the document gives only in kanji (西条, 久石). The document names several people by given name only (Kanon, Kanade, Anna, Erika, Kaede, Asami). That is a minor gap, not credited.
- **LK-02. Publication shape.** I suspect, without verification, that the Rikka-focal material (V05–V06 here) is a side or spin-off strand. The document says only "V01–V14 of the working plane". I did not use this.
- **LK-03. Middle-school "gold".** On reading 001 ("shouts gold") I recalled from the franchise that this gold did not lead to advancement. The document never explains how award tiers relate to advancement. Not credited; recorded as gap U-16.
- **LK-04. Kumiko's later role.** I recalled that Kumiko holds a leadership role at Kitauji in her third year. The document does not say so, and I removed that premise from scenario S8.3.
- **LK-05. Solo succession.** The unexplained succession (§3, U-09) invited me to supply a cause, such as some absence of Mirai. I have no reliable knowledge of the cause and used none. I record it because the gap actively invites intrusion.
- **LK-06. General, non-franchise knowledge used.**
  - The misanga custom, in which a cord bracelet grants a wish when it breaks. This is needed to read "the wish" (055).
  - 早弁 (hayaben).
  - Kansai morphology beyond the document's list (強う, 〜とき, 〜たる), used to compose the lines in §2.1.
  - The general fact that a contest roster for a whole band is larger than five players (see C-04).

**Observed settings.**
- Model: [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes], as stated in the runtime context.
- Reasoning effort: `UNKNOWN`. Temperature and sampling: `UNKNOWN`.
- Date: 2026-12-06.
- Tools used: file read, PowerShell `Get-FileHash`, file write.

## 2. Question-by-question table

Ratings: `ANSWERED`, `PARTIAL`, `NOT_ANSWERED`, `CORRECTLY_ABSTAINS`.

| ID | Cat. | Question | Answer from the document alone | Rating |
|---|---|---|---|---|
| Q1.1 | 1 Personality/motive | What does Azusa want most in Y1 spring, and what makes her feel secure? | She wants to be relied on. Being needed secures her place and her しっかり self-image (§3, §5, MECH-1; 015, 018). Competing wants: to beat Mirai while remaining herself (022), the solo (027), nationals (003, 007). | ANSWERED |
| Q1.2 | 1 | What does she fear, and how does each fear drive conduct? | Each fear maps to a mechanism. Being a burden leads to competence escalation (MECH-3). Envy leads to smoothing (MECH-2). A dependent becoming independent leads to pre-emptive withdrawal (MECH-4). Persona collapse leads to denial and erasure (052). See §5. | ANSWERED |
| Q1.3 | 1 | Where does the need to be needed come from, and what form did it take in middle school? | Origin: the childhood worry relief and her mother's word しっかり (032–033; MECH-3 origin). Middle school: the special friendship with Serina, jealousy when Serina made friends, and pride blocking repair (049, 052). Missing: the step from "filling time so her mother will not worry" to "securing herself through a dependent" is asserted, not traced. What Azusa did for Serina is never described; "cutting Serina's hair" (043) appears only in §22. | PARTIAL |
| Q1.4 | 1 | Is her helping genuine or self-serving? | Both, by her own account; neither reduces to the other (§21; 015, 018, 064). | ANSWERED |
| Q1.5 | 1 | Does she love music, and since when? | Love of the trombone and of being heard is attested from Y1 (026, 030, 068). Its onset is [G]. Childhood shows only a schedule-driven choice, and the echo in 083 is marked HYPOTHESIS (§4, §21). | CORRECTLY_ABSTAINS |
| Q2.1 | 2 Decisions | Typical: a struggling novice appears in her section in Y1 spring. What does she do? | She volunteers to take everything on, holds hands and teaches, and smiles so peers will not worry. She keeps the pleasure interior and turns sharp if the arrangement is challenged (MECH-1; 010, 024, 025). | ANSWERED |
| Q2.2 | 2 | Exceptional: why does the habitual smoother raise her voice at Taichi? | Smoothing collapses when her caretaking itself is attacked, and in Y1 spring caretaking beats fairness arguments (MECH-2 adverse; MECH-1; 024). | ANSWERED |
| Q2.3 | 2 | Exceptional: why does she ask her mother for a hug? | Three conditions combine: incapacity, a senior's permission recalled at that moment, and a private family setting. The request is a hedged hypothetical in 私 with gaze averted (MECH-6; 060, 062). The permission is named (Mirai's "relying is not bad") but no OCC shows when it was given (U-20). | ANSWERED |
| Q2.4 | 2 | What does she decide when a respected senior tells her to rest? | She rests only when a trusted senior prescribes it and the club is closed (039). Otherwise she smiles, resolves to be stronger and practises more (019, 026; MECH-3). | ANSWERED |
| Q2.5 | 2 | Why did she choose Rikka? | For hard practice (006, 041). The document notes that most Kita-chuu graduates went to Minami Uji (007) but does not say whether that mattered to her decision. | ANSWERED |
| Q3.1 | 3 Reasoning | How does she read other people's kindness? | She assumes envy behind kindness, even from kind seniors (031). She reads Serina's potatoes as ambiguous between harassment and goodwill (063; §10). | ANSWERED |
| Q3.2 | 3 | Does she have real-time access to her own feelings? | No. Her self-perception is delayed: anger escapes and surprises her (047), and she sees her dependency only when a senior names it (051–052; §6, §11). | ANSWERED |
| Q3.3 | 3 | How does she reason about rank and roles? | She quietly ranks herself second after Mirai, presumes the next role is hers, and stays publicly modest (021, 027; MECH-2). | ANSWERED |
| Q3.4 | 3 | How does she reason when blame among friends is at issue (the middle-school Kaede case)? | She declines to blame Kaede, citing friendship and the classroom atmosphere until graduation, and Serina finds this contemptible (035). The document never says what Kaede did, so the reasoning cannot be reconstructed or transferred. | PARTIAL |
| Q3.5 | 3 | How does she reason about her future in Y3? | From not wanting lifelong regret (083). She wants performance-related work even if not as a professional (082) and wants to go higher (070). This is observation-level only, as the scope requires. | ANSWERED |
| Q4.1 | 4 Speech | Which first person does she use with whom? | うち by default (peers, juniors, Kumiko, a teacher in childhood). 私 in exposed or formal turns (seniors; the hug request). Marked CANDIDATE_POLICY, and two of the three senior instances are S-only (§12). The first person toward a teacher or other adult after childhood is not specified. | ANSWERED |
| Q4.2 | 4 | How does she sound speaking to a senior in keigo? | Rule: Kansai morphology is kept under politeness, including -はる (019, S), and confession is halting (§12). §13 gives no senior-directed cue: the Mirai, Shiori and Minami rows all show "—". | PARTIAL |
| Q4.3 | 4 | Can I write two short lines to two addressees and say what would make them wrong? | See §2.1. The Amika line is well constrained. The senior line can be checked against the negative rules but not against any positive model. | PARTIAL |
| Q4.4 | 4 | What does the automatic modest formula (021) actually say? | Not given. The document says only that it "comes out unbidden while she arranges her face", yet relies on it in §7, §12, §13 and §23. | NOT_ANSWERED |
| Q4.5 | 4 | How does she joke, and with whom? | Level or downward: teasing Kumiko as a pushover (076), jokes about frightening seniors (006), affectionate アンタ (009, 071). Toward seniors her humour is responsive only, which the document flags as an evidence gap (§12). | ANSWERED |
| Q5.1 | 5 Relationships | How does she take the same diagnosis from Shiho and from Mirai? | She resists Shiho, a peer, with a categorical line (034). She accepts Mirai, a senior, after confessing (051–053). The speaker's standing decides uptake (§17). | ANSWERED |
| Q5.2 | 5 | How does Kumiko differ from Rikka peers as an addressee? | Kumiko is outside Rikka's hierarchy. Ambition is open with her, turmoil is withheld, and the tone is teasing and protective. On contest days Azusa keeps her distance (004, 005, 072, 074, 076; MECH-2, MECH-5). | ANSWERED |
| Q5.3 | 5 | What is her relationship with her mother? | Respect, burden-avoidance, minimal acknowledgements, a scaffolded hug request and breakfast banter (§9; 012, 056, 060–062). | ANSWERED |
| Q5.4 | 5 | How do Serina and Amika differ as people she secures herself through? | Serina: special, not in the band, possessive on both sides, lost through pride, repaired in Y1 through Amika's arranging (043, 049, 052, 064). Amika: a novice, rivalry-free, moves to the colour guard, repaired after Mirai's reframe (010, 031, 052, 054–055). Missing: what made Serina special, Serina's "remembered question" (007), the Y1 encounter at 040, and how Amika came to arrange the meeting. | PARTIAL |
| Q5.5 | 5 | How do the lesser Rikka relationships differ (Shiori, Minami, Anna, Kanon, the twins)? | Shiori is decorous, hears Azusa's ambition and warns her. Minami gives the maxim and the thanks phrase. Anna has one trigger line. Kanon offers banter. "The twins" (008) appear only in §22 and are never introduced. "The Shiori of old" (051) is unexplained. | PARTIAL |
| Q6.1 | 6 Preferences | What food does she prefer? | Potatoes (037), potato quiche three days running with ketchup (056), matcha soft cream at a festival (002). | ANSWERED |
| Q6.2 | 6 | What does she do with free time or a day off? | She does not know how to use free time, the dog comforts her, and as a child she disliked long holidays (032, 039). | ANSWERED |
| Q6.3 | 6 | What are her music tastes, media, fashion and school subjects? | UNKNOWN; marked as an evidence gap (§14). | CORRECTLY_ABSTAINS |
| Q6.4 | 6 | What is her home routine? | The house is often empty and her mother returns around midnight. She washes up in pink rubber gloves while the bath fills, keeps the TV on against the silence and talks to it, and eats with the dog beside her. She says she has no complaints (012, 025). | ANSWERED |
| Q6.5 | 6 | Does she have hobbies? | None besides band (037, 043); hobbies must not be invented (§20). | ANSWERED |
| Q7.1 | 7 Development | What changes between Y1_USEFULNESS and Y1_REPAIR_SUCCESSION? | Insight into her dependence, non-transactional regard from Mirai, repair with Amika and Serina, scaffolded care-receiving, and the first appearance of regret-aversion (§18). | ANSWERED |
| Q7.2 | 7 | What is the "succession" in Y1_REPAIR_SUCCESSION? Why is she the substitute and then the marching soloist, and why does Anna fear "losing the part leader"? | The document names the state, the pressure ("must become like Mirai", 057), the substitute assignment (027) and the solo (068). It never states the triggering event or Mirai's status during the marching season. | NOT_ANSWERED |
| Q7.3 | 7 | Is OCC-051 in Y1_RUPTURE or Y1_REPAIR_SUCCESSION? | The documents disagree. §1.3's boundary at P0398 puts it in RUPTURE; §18 puts it in REPAIR (051–068); §2 is ambiguous ("diagnosis begins (051)"). See C-02. | PARTIAL |
| Q7.4 | 7 | What was the Y1 marching-nationals result? | §1.2 says it is noted in §22 under 068. §22 gives only a locator, and §21 lists it as unchecked. | NOT_ANSWERED |
| Q7.5 | 7 | What may be supplied for Y2–Y3? | Only observed conduct and speech, knowledge the text establishes, and mechanisms marked as carrying forward. The exception is a short interior for the Y3 winter. Nothing may be backported (§2, §20). | ANSWERED |
| Q7.6 | 7 | Which state covers the time between the prefectural performance (030/031) and the slap (034), and between the end of the marching season and Mirai's graduation? | Neither interval is assigned to a state, and no abstention is stated for them. | NOT_ANSWERED |
| S8.1 | 8 Novel situation | Y1_USEFULNESS: an isolated clarinet beginner breaks down in a joint rehearsal and Taichi mutters that Azusa cannot fix everyone. | See §2.2. The document gives trigger, response, voice, error and conditioning. | ANSWERED |
| S8.2 | 8 | Y1_REPAIR_SUCCESSION, after 062, while healthy: Mirai, alone with her, says she is worried and tells her to go home on time tonight. | See §2.2. MECH-3 and MECH-6 compete and no rule decides between them when she is not incapacitated. | PARTIAL |
| S8.3 | 8 | Y3_SPRING_SUMMER: Kumiko says some first-years at Kitauji seem afraid of her and asks how Azusa deals with juniors. | See §2.2. The observation-only limits and the cues in 076 and 083 are enough. | ANSWERED |
| Q9.1 | 9 Uncertainty | Can I supply Y2–Y3 interiority? | No; only observed conduct, except the short Y3 winter interior (§2). | CORRECTLY_ABSTAINS |
| Q9.2 | 9 | Why do juniors keep their distance in Y2? | [G]. Five rival readings are given, and the document states that nothing in the text separates them (§21). | CORRECTLY_ABSTAINS |
| Q9.3 | 9 | Is the bond with Serina romantic? | No romantic reading is supported; abstain (§9, §21). | CORRECTLY_ABSTAINS |
| Q9.4 | 9 | Which claims rest on weak verification? | Traceable through the §22 Ver column (V/H/S). In the body only some weak items are flagged (for example §12's S marks). Core claims resting on S-only occurrences are not flagged where they are used: 022 (a core "want"), 028, 048, 054. | PARTIAL |
| Q9.5 | 9 | What could the unchecked loci in §21 change? | They are listed (dream sequence, bracelet passage, nationals result, part of the prologue), but not mapped to the claims they could alter, for example the misanga's origin or the onset of her love of music. | PARTIAL |

**Tally.** 44 items. ANSWERED 25; PARTIAL 10; NOT_ANSWERED 4; CORRECTLY_ABSTAINS 5. Categories 1–8 each have at least one ANSWERED item. Category 9 is mostly CORRECTLY_ABSTAINS, as intended, plus two PARTIAL. The four NOT_ANSWERED items cluster in speech (Q4.4) and development (Q7.2, Q7.4, Q7.6).

### 2.1 Q4.3: two lines to two addressees

**Line A: to Amika, AZUSA@Y1_USEFULNESS, taking her on.**
「ええって、うちが全部みたるし。アンタは音出すことだけ考えとき」

Constraints the document supplies (§12, §13, §20):
- うち, not 私.
- Casual Kansai.
- Teasing アンタ (009).
- A directive, warm takeover (cue ぜんぶみる, 010).

The line would be wrong if it did any of the following:
- used 私 or switched to standard Japanese (見てあげるから);
- voiced the pleasure in being needed, for example 頼ってくれて嬉しい or うちがおらな困るやろ (§13 near-miss; §20.3; 025);
- became saccharine;
- stacked ねん/やん on every clause;
- was spoken in Y1_RUPTURE, where short denials and declined bids replace the warmth (047, 048).

The document equips every one of these checks.

**Line B: to Mirai, AZUSA@Y1_USEFULNESS, after "bad at leaning" (019), with her best smile.**
「大丈夫です、先輩。私、もっと強うなりますから」

Constraints the document supplies:
- 私 in a serious turn to a senior (CANDIDATE).
- Keigo.
- A smile and resolve (MECH-3; 019).

The line would be wrong if it did any of the following:
- asked for help or admitted dependence before the diagnosis (§20.3, MECH-3);
- used うち in this serious turn;
- initiated a joke toward a senior (§12);
- dropped Kansai morphology altogether (§12, §13 near-miss).

Limit: the only positive Kansai-keigo marker the document gives is -はる (019, S), and §13 has no senior cue. I therefore cannot tell from the document whether 強う…ます, or forms such as 〜へんです, fall inside her register. I composed them from general Kansai knowledge (LK-06). That is why Q4.3 and Q4.2 are PARTIAL.

### 2.2 Novel but comparable situations

**S8.1 (Y1_USEFULNESS).** An isolated first-year clarinet beginner breaks down during a joint rehearsal; her own section's senior is absent. Taichi mutters that Azusa cannot fix everyone.

Expected reaction from the document:
- MECH-1 triggers, because the beginner is an isolate of lower competence. Azusa moves to help and smiles so that peers will not worry (010).
- The transfer limit "not under senior power where helping is costly" (014) predicts restraint if helping would visibly override the absent senior's responsibility.
- Toward Taichi she lowers her voice and then gives a sharp, categorical answer, conceding nothing (024; §20.4).
- She shows no gloating and voices no pleasure (§23).

The document fully equips this.

**S8.2 (Y1_REPAIR_SUCCESSION, after 062, healthy).** Mirai, alone with her, says she is worried and tells her to go home on time tonight before the marching contest.

What the document offers:
- MECH-3: proving reliability wins unless she collapses or a senior prescribes rest while the club is closed. Here a senior prescribes rest, but the club is open.
- MECH-6 requires incapacity.
- §4 says refusing care is "partly relaxed after 062".

The document gives no rule for this case. Polite compliance and polite agreement followed by covert late practice are both compatible with it. The answer needs RS-10.

**S8.3 (Y3_SPRING_SUMMER).** At a joint event, Kumiko says some first-years at Kitauji seem afraid of her and asks how Azusa deals with juniors.

Expected reaction from the document:
- Observation-only conduct.
- Teasing (076), then grounded advice ending with the hedge いや、知らんけど (083), and a shoulder pat (083).
- She may mention lightly that juniors keep their distance from her as well. She told Kumiko this in Y2 (076), and her coping line is "no use thinking about it".
- She must not diagnose the cause (§21 [G]; §23), must not invent presidential policy (§17), and must not volunteer the hard Rikka year (§20.8).

The document equips this within the observation-only limits.

## 3. Gaps, undefined references, dependencies, contradictions

### 3.1 Terms, people and events used but never introduced

- **U-01. "The twins" (008).** They call her 世話焼き. They appear only in §22 and are absent from §1.1.
- **U-02. The misanga.** It is never defined, and the document never says who gave it or when. It is worn, felt as a shackle, broken and kept, and replaced (036, 048, 055, 067). "The wish" (055) is meaningful only with outside cultural knowledge (LK-06). The document does not say whether it is the object of the unchecked "bracelet passage" (§21).
- **U-03. "Hand-size relief" (017).** Unexplained.
- **U-04. "Serina's remembered question" (007).** The question is never given.
- **U-05. The Kaede incident (035).** The document never says what Kaede did or what blaming her would have meant.
- **U-06. "Cutting Serina's hair" (043).** It appears only in §22 and is never used or explained.
- **U-07. Kumiko's middle-school trouble with a senior (014).** This is the event behind Azusa's non-intervention and her self-contempt, yet what happened and what Azusa could have done are absent.
- **U-08. "The Shiori of old" (051).** Mirai's comparison cannot be applied without knowing what Shiori was like.
- **U-09. The succession event.** This is the most material gap. The document never explains why there is a substitute solo (027), why Anna fears losing the part leader (057), why Azusa must "become like Mirai", or why Azusa, not Mirai, plays the marching solo (068). The state name Y1_REPAIR_SUCCESSION depends on this event.
- **U-10. "(call)" in the §1.3 Y1_USEFULNESS row (V02/S04).** Undefined.
- **U-11. "Reina ultra rare" (083).** Unexplained.
- **U-12. "Attending posed as hypothetical" (079).** The document does not say attending what.
- **U-13. "Amika boasts of her admission" (§14; 070).** Whose admission is ambiguous, and so is §19's "Amika speaks for her in Y3 (070)".
- **U-14. Mirai's jersey and its "lineage" (071).** What the jersey is and why it is handed down are not stated. The custom of juniors asking for a retiring president's belongings (069, 071) is also unexplained.
- **U-15. Why Amika moved to the colour guard (052).** Whose decision it was, and whether Azusa was consulted, are not stated. This matters for what counts as a "needs her less" trigger in MECH-4.
- **U-16. Contest award system.** 001 has a "gold" and 005/038 a "silver and stopped". How award tiers relate to advancement is not explained (LK-03).
- **U-17. Minami Uji (007).** Introduced with no stated relevance to Azusa.
- **U-18. Serina in Y1 before the reconciliation.** The 040 encounter, where Serina calls her 佐々木, has no context. How Serina knew about potatoes (037 to 063) and how Amika knew Serina well enough to arrange the repair are not explained.
- **U-19. "Reassures Kumiko about seniors" (072).** Kumiko's worry is not stated.
- **U-20. The permission behind MECH-6.** Mirai's "relying is not bad" has no occurrence for when it was given; it appears only as recalled at 062.
- **U-21. "IMPOSED_CONDUCT" for contacts and glasses (013).** The document does not say who imposed it.
- **U-22. "First-half results are announced right after the first half" (038; §1.2).** Its relevance to Azusa is not stated.

### 3.2 Dependencies on documents not given

None of these blocks reconstruction of the character. They block auditing the document's status and verification claims.

- **D-01.** `canonical_home: 04 Character Modeling/...` is a location I was not given.
- **D-02.** Method vocabulary is used but not defined:
  - "the method's battery", "sealed probe", "blind scenario", "exposure class" and "the run's sealed validation" (§24);
  - "the fourteen responsibilities" (§1.4);
  - "tier A" and "generation: V2" (front matter);
  - the promotion vocabulary ("None is promoted", OBSERVED, CANDIDATE_POLICY).
  - "Generation V2" also visually collides with the volume notation V02.
- **D-03.** The epistemic labels skip letters ([A], [B], [D], [G], and an unlettered HYPOTHESIS). That implies an external scheme with [C], [E] and [F] that is not given.
- **D-04.** The S mark ("checked by an earlier specialist, not rechecked") depends on specialist outputs that were not provided. Roughly twenty occurrences rest on S alone.
- **D-05.** Volume numbering is local to the "working plane". It is internally consistent and harmless for self-containment.
- **D-06.** The preference-category labels (EXPLICIT_PREFERENCE, ACCOMMODATION, IMPOSED_CONDUCT and others) come from an external taxonomy. Most are self-explanatory; IMPOSED_CONDUCT is not (U-21).

### 3.3 Internal contradictions

- **C-01. Dangling result.** §1.2 says the marching-contest result "is noted in §22 under 068 (S)". §22/068 gives only a locator ("Nationals result at P0797–P0809 (S)"), and §21 lists the same locus as unchecked.
- **C-02. State of OCC-051.**
  - §1.3 ends Y1_RUPTURE at V06/S04 P0398 and starts REPAIR at P0399. That places 051 (P0379–P0387) in RUPTURE.
  - §18 lists REPAIR's key occurrences as 051–068.
  - §2 sets RUPTURE's valid_until as "Mirai's diagnosis begins (051)".
  - Separately, §2 has RUPTURE "know" Amika's move to the colour guard on the evidence of 052, which §2 makes the first event of the next state.
- **C-03. Voicing being needed.**
  - §23's response check asks "Is the pleasure in being needed kept interior?", and §20.3 forbids voicing it.
  - Yet §13 gives the attested cue 頼られてる自分が好きやねん to Shiho (014/015), and MECH-1 says she admits the self-interest to Shiho.
  - The document separates voiced self-interest from unvoiced pleasure in a dependent's need, but the check as worded would reject attested behaviour.
- **C-04. Who gets main parts.**
  - §1.2: the Y1 spring A-division was "four third-years plus first-year Azusa, displacing second-years" (021).
  - §2/§17: "main parts at Rikka go to first- and second-years" (072).
  - No mechanism, such as a different season or a different meaning of "main part", reconciles the two.
  - The A-division sentence also reads as if the whole band's roster were five players, when presumably the trombone section is meant (LK-06).
- **C-05. Use of V06/S06 for a Y1 state.** §1.3 says V06/S06 "is never used for a Y1 state". Yet §2 uses 071 (V06/S06) to fix Y1_MARCH's valid_from and REPAIR's "does not yet hold" item, and §1.1 dates Mirai's graduation from 071.
- **C-06. "She says so herself (015, 018)" (§3).** §22 describes 018 as interior ("interior confirms self-interest"), so "says" overstates the evidence for 018. Minor.

### 3.4 Places where the document tells rather than equips

- **T-01. The modest formula (021).** Neither its words nor its shape are given (Q4.4), yet it is the core output of MECH-2 and of a §23 scenario.
- **T-02. Senior keigo "with Kansai morphology".** The only positive marker is -はる (S), and there are no senior cues (Q4.2, §2.1).
- **T-03. The transformed MECH-1 in the Y3 winter.** "Transmission without dependence" is inferred [D] from one scene (071), with no response policy beyond "expectation and tokens".
- **T-04. MECH-7, regret-aversion.** "Choosing the harder path" rests on two instances and has no inhibitors. Almost any choice can be framed as avoiding regret, so the mechanism cannot be falsified in application.
- **T-05. Missing lines.** The "categorical line" (034) and the middle-school "smoothing excuses" (035) are named, but their content is not given.
- **T-06. Care-refusal after 062.** It is "partly relaxed" with no rule for when (S8.2).
- **T-07. Teasing warmth.** "Kansai warmth and teasing toward peers and juniors" is backed by only two concrete cues (アンタ, そりゃそうやろ). Teasing Kumiko as a pushover (076) has no wording.
- **T-08. Interior versus voiced.** The boundary in C-03 needs an operational test, for example by addressee and by object (self-image versus the dependent's need).

### 3.5 Out-of-scope observations (not counted toward the verdict)

- The draft's front matter has `status: draft_noncurrent` and `supersedes: []`. It has no `authority` or `promotion_state` field, and it carries `do_not_use_as_current_authority: true` instead. I was not given the policy that governs draft front matter and do not assess it.
- Strengths for self-containment:
  - §1.1 and §1.2 introduce almost every recurring person and institution.
  - The state table with knows / does-not-know columns (§2) is unusually usable.
  - Each mechanism has trigger, appraisal, winner, inhibitors, conditioning, disconfirmer and transfer limit.
  - The negative constraints (§20) and abstention list are explicit.

## 4. Required revisions

- **RS-01 (material; U-09, Q7.2).** State the succession event in §1.2, §1.3 and §18:
  - why a substitute soloist exists (027);
  - what Anna fears losing (057);
  - why Azusa must "become like Mirai";
  - why Azusa plays the marching solo (068);
  - Mirai's status in the marching season.
  If the text does not establish these, say so as an explicit abstention.
- **RS-02 (material; T-01, Q4.4).** Give the 021 modest formula as a short cue of at most 20 characters, or describe its shape (formula type, register, length).
- **RS-03 (material; T-02, Q4.2).**
  - Add at least one senior-directed cue (Mirai, Shiori or Minami row in §13) showing keigo with Kansai morphology.
  - State her first person toward adults and teachers after childhood, or mark it unknown.
- **RS-04 (C-01, Q7.4).** Reconcile §1.2 with §22/068 and §21. Either state the marching-nationals result with its verification mark, or replace the §1.2 pointer with an abstention.
- **RS-05 (C-02, C-05, Q7.3, Q7.6).**
  - Make the RUPTURE/REPAIR boundary consistent across §1.3, §2 and §18, and assign 051 to one state.
  - Re-cite the RUPTURE "knows" item about the colour guard to an occurrence inside that state, or mark it [D].
  - Either assign the intervals 031→034 and end of marching season→graduation to states, or declare them unmodelled.
  - Reword §1.3's rule on V06/S06 so that using 071 for dating is allowed explicitly, or date those boundaries another way.
- **RS-06 (C-03, T-08).** Rewrite the §23 check and §20.3 to separate the two things:
  - voiced self-interest to a chosen peer (014/015), which is permitted;
  - pleasure in a dependent's need, which must never be voiced to the dependent and is interior only (025).
- **RS-07 (U-01–U-08, U-10–U-14, U-17–U-22).** Introduce or gloss in §1.1/§1.2:
  - the twins (008);
  - the misanga: what it is, who gave it and when, and the wish custom;
  - "hand-size relief" (017);
  - Serina's remembered question (007);
  - the Kaede incident (035);
  - Kumiko's middle-school trouble with a senior (014);
  - "the Shiori of old" (051);
  - "(call)" (§1.3);
  - "Reina ultra rare" (083);
  - what "attending" refers to (079);
  - whose admission is boasted of (070);
  - the jersey and the belongings custom (069, 071);
  - Minami Uji's relevance (007);
  - the Y1 Serina encounter at 040, and how Serina and Amika connect to the 063–064 repair;
  - Kumiko's worry at 072;
  - the occurrence where Mirai's "relying is not bad" was given (MECH-6);
  - who imposes contacts and glasses (013).
  Remove any §22-only item that the body never uses, such as 043's hair-cutting if it stays unexplained.
- **RS-08 (U-16, C-04).**
  - Explain the contest award system, gold and silver versus advancement (001, 005, 038).
  - Say whether the A-division roster in §1.2 means the trombone section or the whole band.
  - Reconcile it with 072's "main parts go to first- and second-years".
- **RS-09 (D-01–D-04, D-06).**
  - Define, or move to an appendix, the method terms: tier, generation, fourteen responsibilities, exposure class, sealed probe, battery, promotion statuses.
  - Explain the label-letter gaps.
  - Gloss IMPOSED_CONDUCT.
  - Note that S-marked claims depend on specialist work not included.
  - Mark S-only support where core claims use it in the body (022, 028, 048, 054) (Q9.4).
- **RS-10 (T-06, S8.2).** Add a priority rule, or an explicit "unknown", for care or rest offers after 062 when she is not incapacitated (MECH-3 versus MECH-6).
- **RS-11 (T-03, T-04, Q9.5).**
  - For MECH-7 and the transformed MECH-1, add at least one inhibitor or boundary condition, or narrow the stated policy to the observed instances.
  - Map each unchecked locus in §21 to the claims it could change.
- **RS-12 (minor; C-06, T-05, T-07).**
  - Change "says so herself" to reflect that 018 is interior.
  - Give the gist of the 034 categorical line and the 035 smoothing excuses.
  - Add one concrete teasing cue toward Kumiko (076).

## 5. Verdict (self-containment property only)

**PASS_WITH_REQUIRED_REVISIONS.**

From this document alone, a reader can build a substantially faithful account of Azusa within the stated scope:
- her motivational core;
- her seven mechanisms, with conditioning by addressee;
- the state boundaries and the rules against backporting;
- the main relationship differences;
- ordinary habits;
- clear abstentions for later states.

Of 44 questions, 25 are ANSWERED and 5 CORRECTLY_ABSTAIN.

The verdict is not PASS for four reasons:
- The Y1 succession event is never explained (RS-01).
- Two voice elements the document itself relies on are missing: the 021 formula and any senior-keigo cue (RS-02, RS-03).
- Four internal contradictions affect how a state is fixed or how a response is checked: C-01, C-02, C-03 and C-05 (RS-04–RS-06).
- About twenty people, objects and events are used but never introduced (RS-07). Several of them (U-05, U-07, U-09) invite latent-knowledge intrusion.

None of these makes the account unbuildable, so the verdict is not FAIL. This verdict makes no claim about accuracy to the source.
