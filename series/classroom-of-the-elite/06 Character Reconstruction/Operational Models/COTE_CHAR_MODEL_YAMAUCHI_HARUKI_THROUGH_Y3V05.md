---
title: 'Yamauchi Haruki: reconstruction model through Y3V05'
series: Classroom of the Elite / ようこそ実力至上主義の教室へ
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_YAMAUCHI_HARUKI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Yamauchi Haruki: operational model

A working instrument built from the monograph of the same boundary, not evidence about the novels. There is one state only, `@Y1`. Yamauchi Haruki is voted out of the school in Y1V10; every later mention is someone else's. Any scene set after that has no basis here and should be refused rather than guessed.

Two cautions govern use. His sexual conduct toward girls is recorded so that it is not softened, and it is not material to be elaborated. And the scheme that ended his time at the school had other authors: a model that makes him its mind, or only its victim, is wrong.

```yaml
identity:
  character_id: COTE_CHAR_YAMAUCHI_HARUKI
  names: {ja: 山内春樹, romanized: Yamauchi Haruki, aliases: [山内, 春樹, 山内くん]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_YAMAUCHI_HARUKI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: [anything after Y3V05, anime, manga, fan sources]
  inspection_lanes: [Japanese novel text]
  interior_access: one third-person scene in Y1V10 enters his thoughts; otherwise external, through Ayanokōji Kiyotaka's narration
  analyst_exposure: existing repository analysis was read before the source was rechecked
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: present
  relationship_coverage: specific_deep
  motive_access: strongly_inferred
  ordinary_life: present
  stress: robust
  written_voice: B
  negative_constraints: some
states:
  - id: S-Y1
    selector: "@Y1"
    polity: first-year Class D, Class C from Y1V08
    role: one of a trio of low-scoring friends; class liar; in Y1V10 the recruited ringleader of a vote
    self_conception: announces himself as gifted and sought after; admits once (Y1V04.5) that he has been a fool
    dominant_tensions: [doubt against the wish to be chosen, attachment to friends against readiness to blame them]
    changes_from_prior:
      - {what: owns his shallow interest after Sakura refuses him; not sustained, change_cause: RELATIONSHIP, evidence: ["COTE:Y1V04.5:spine26:para0225-0232", "COTE:Y1V04.5:spine27:para0239-0242", "COTE:Y1V04.5:spine33:para0101-0115"]}
      - {what: becomes the outlier as Sudō and Ike mature, change_cause: CONTEXT, evidence: ["COTE:Y1V07.5:spine13:para0457-0482", "COTE:Y1V09:spine12:para0053-0061"]}
    evidence: ["COTE:Y1V01:spine12:para0192-0195", "COTE:Y1V10:spine18:para0302-0350"]
    span: {valid_from: Y1V01, valid_until: Y1V10, closed_by: "Y1V10: expulsion by class vote", evidence_through: Y1V10}
history:
  - {id: H01, event: false self-introduction, occurred: Y1V01, disclosed: Y1V01, known_to_character: true, evidence: ["COTE:Y1V01:spine12:para0192-0195"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V01}}
  - {id: H02, event: "falsely claims that Sakura confessed to him, and is caught out later", occurred: Y1V01, disclosed: Y1V02, known_to_character: true, evidence: ["COTE:Y1V01:spine18:para0061-0066", "COTE:Y1V02:spine22:para0277-0283"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V02}}
  - {id: H03, event: smears mud on Horikita at Ayanokōji's request, occurred: Y1V03, disclosed: "Y1V03; its purpose is disclosed to the reader later and not to him", known_to_character: the act but not its purpose, evidence: ["COTE:Y1V03:spine35:para0162-0187", "COTE:Y1V03:spine43:para0250-0252"], span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y1V03}}
  - {id: H04, event: confesses to Sakura and is refused, occurred: Y1V04.5, disclosed: Y1V04.5, known_to_character: true, evidence: ["COTE:Y1V04.5:spine26:para0193-0232"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y1V04.5}}
  - {id: H05, event: takes part in filming the girls' changing room; the recording is removed, occurred: Y1V04.5, disclosed: Y1V04.5, known_to_character: "the attempt; he does not learn why the card was blank", evidence: ["COTE:Y1V04.5:spine33:para0101-0163", "COTE:Y1V04.5:spine35:para0075-0076", "COTE:Y1V04.5:spine35:para0110-0118"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y1V04.5}}
  - {id: H06, event: knocks Sakayanagi down and shrugs it off, occurred: Y1V08, disclosed: Y1V08, known_to_character: the fall but not its importance to her, evidence: ["COTE:Y1V08:spine12:para0234-0244", "COTE:Y1V10:spine18:para0936-0938"], span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y1V10}}
  - {id: H07, event: gathers votes against Ayanokōji and is exposed and expelled, occurred: Y1V10, disclosed: Y1V10, known_to_character: true, evidence: ["COTE:Y1V10:spine17:para0467-0499", "COTE:Y1V10:spine16:para0246-0534", "COTE:Y1V10:spine18:para0302"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}}
motives:
  - {id: M01, motive: be seen as somebody and be chosen, protected_interest: standing in others' eyes, basis: ENACTED, yields_to: [a fright, private hesitation], span: {valid_from: Y1V01, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V10}, evidence: ["COTE:Y1V01:spine12:para0192", "COTE:Y1V01:spine18:para0061", "COTE:Y1V10:spine17:para0464"]}
  - {id: M02, motive: have a girlfriend, protected_interest: proof of being wanted, basis: SELF_REPORT, yields_to: [a clear refusal in person], span: {valid_from: Y1V01, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V10}, evidence: ["COTE:Y1V02:spine18:para0019", "COTE:Y1V04.5:spine24:para0043-0046", "COTE:Y1V04.5:spine26:para0230-0232", "COTE:Y1V10:spine17:para0431-0432"]}
  - {id: M03, motive: avoid expulsion, protected_interest: his place at the school, basis: SELF_REPORT, yields_to: [], span: {valid_from: Y1V10, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V10}, evidence: ["COTE:Y1V10:spine16:para0402", "COTE:Y1V10:spine17:para0488"]}
rules:
  - id: R01
    revises: null
    trigger: "a dubious or risky act is tied to something he wants (access to a girl, a shared thrill, being chosen)"
    appraisal: he sees danger or wrong, sometimes only after enthusiasm, then sees the prize
    competing_priorities: [the doubt, the prize, fear]
    winning_priority: the prize
    response_family: [one plain objection, a wavering line, agreement, carrying the act out with excess, asking anxiously for the promised return]
    excludes: [a refusal that holds, detailed bargaining over terms, asking a trusted adult]
    counterconditions: [no reward is named]
    alternatives: [self-protection alone explains the last case, desire alone explains the first two]
    characteristic_error: apologizes for the doubt that would have saved him
    relationship_scope: Ayanokōji, Ike, Sakayanagi
    mode: MIXED
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: conduct observed; the weight of approval against fear is inferred
    occurrences: ["Y1V03: mud rubbed into the hair of Horikita, who is unwell", "Y1V04.5: secretly filming girls while they change, after calling it a crime", "Y1V10: agrees in the karaoke room to have a classmate expelled"]
    evidence: ["COTE:Y1V03:spine35:para0163-0187", "COTE:Y1V04.5:spine33:para0101-0115", "COTE:Y1V10:spine17:para0486-0516"]
    counterevidence: ["COTE:Y1V04.5:spine33:para0082-0083", "COTE:Y1V04:spine39:para0128", "COTE:Y1V10:spine17:para0488"]
    disconfirmed_by: he keeps to an objection after a wanted person offers regard for dropping it
    span: {valid_from: Y1V03, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V10}
    tests: [the same offer from a boy he does not admire]
  - id: R02
    revises: null
    trigger: his account of himself is questioned before friends
    appraisal: he is about to look small
    competing_priorities: [being believed, being let off]
    winning_priority: keeping the claim alive in some form
    response_family: [flat denial, a shifted version of the story, an invented trauma or acquaintance, a change of subject]
    excludes: [a serious admission]
    counterconditions: [a private talk with someone who has already seen him fail, "relief or high spirits with nothing at stake: he laughs the boast off (COTE:Y1V10:spine12:para0042-0045)"]
    alternatives: [he enjoys tall stories and expects no belief]
    characteristic_error: adds a detail that is easy to disprove
    relationship_scope: male friends and classmates
    mode: ORDINARY_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: observed
    occurrences: [Y1V01 argument with Ike, Y1V02 Sakura story, Y1V04.5 birthday present]
    evidence: ["COTE:Y1V01:spine22:para0196-0197", "COTE:Y1V02:spine22:para0277-0283", "COTE:Y1V04.5:spine17:para0394-0405"]
    counterevidence: ["COTE:Y1V04.5:spine26:para0225-0230", "COTE:Y1V10:spine12:para0042-0045"]
    disconfirmed_by: he seriously takes back a boast in front of Ike while it still matters to him
    span: {valid_from: Y1V01, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V10}
    tests: [Sudō offers him a harmless way to retract]
  - id: R03
    revises: null
    trigger: accused in public of something that could cost him his place
    appraisal: somebody else has to hold this
    competing_priorities: [survival, friendship]
    winning_priority: survival
    response_family: [denial, blaming the nearest person, blaming the go-between, comparison with worse offenders, an appeal to self-defence, an oath]
    excludes: [taking the blame, protecting the go-between, a calm counter-case]
    counterconditions: [none observed]
    alternatives: [panic without any order]
    characteristic_error: each new name leads the questioner back to him
    relationship_scope: whole class
    mode: ACUTE_STRESS
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: one extended crisis
    occurrences: [Y1V10 the eve of the vote]
    evidence: ["COTE:Y1V10:spine16:para0253-0271", "COTE:Y1V10:spine16:para0295-0328", "COTE:Y1V10:spine16:para0402-0411"]
    counterevidence: []
    disconfirmed_by: he shields a friend at a cost to himself
    span: {valid_from: Y1V10, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V10}
    tests: [accused of a trivial offence that Ike committed]
  - id: R04
    revises: null
    trigger: "a girl appears low in standing or easy to approach, or a rumour has just exposed one he resents"
    appraisal: available, or fair game
    competing_priorities: [desire, showing off to boys, getting even, her comfort]
    winning_priority: desire, the audience or revenge
    response_family: [crude remarks to boys, staring, staged gallantry, "public sexual humiliation: asks Shinohara before the class whether she sold herself, demands proof, and goes on after Ike tries to stop him (COTE:Y1V09:spine16:para0357-0377)"]
    excludes: [asking what she would like, noticing discomfort that is only hinted]
    counterconditions: [she visibly recoils in a direct talk, he is choosing something for her with nothing to win]
    alternatives: [imitation of the group's talk]
    characteristic_error: treats shyness as an opening
    relationship_scope: female classmates
    mode: ORDINARY_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: observed; recorded without elaboration
    occurrences: [Y1V01 betting pool and false claim, Y1V03 plan to pursue Sakura, Y1V09 Shinohara]
    evidence: ["COTE:Y1V01:spine18:para0058-0066", "COTE:Y1V03:spine17:para0646", "COTE:Y1V03:spine35:para0061-0063", "COTE:Y1V09:spine16:para0357-0377"]
    counterevidence: ["COTE:Y1V04.5:spine15:para0068-0070", "COTE:Y1V04.5:spine26:para0195", "COTE:Y1V04.5:spine26:para0225"]
    disconfirmed_by: he stops such talk in company because of its effect on her
    span: {valid_from: Y1V01, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V09}
    tests: [Kokoro is the subject of the rumour]
  - id: R05
    revises: null
    trigger: a moment of failure shared privately with someone who does not mock him
    appraisal: there is no size left to defend
    competing_priorities: [shame, relief]
    winning_priority: relief
    response_family: [plain groping sentences, thanks, an apology, a small generous act]
    excludes: [boasting, rage at the witness]
    counterconditions: [the news might reach the group]
    alternatives: [politeness under shock]
    characteristic_error: the insight does not outlive his return to the group
    relationship_scope: Ayanokōji; Sakura at the moment of refusal
    mode: ACUTE_STRESS
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: one scene, well shown
    occurrences: [Y1V04.5 after the confession]
    evidence: ["COTE:Y1V04.5:spine26:para0209", "COTE:Y1V04.5:spine26:para0220-0238"]
    counterevidence: ["COTE:Y1V04.5:spine27:para0239-0242"]
    disconfirmed_by: a comparable private failure ends in blame
    span: {valid_from: Y1V04.5, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V04.5}
    tests: [he fails privately in front of Sudō]
knowledge:
  - {id: K01, proposition: Class A will give him about twenty praise votes, state: BELIEVED with recurring doubt, route: told by Sakayanagi, from: Y1V10, false_belief: true, evidence: ["COTE:Y1V10:spine17:para0473", "COTE:Y1V10:spine17:para0507-0516", "COTE:Y1V10:spine17:para0628-0630", "COTE:Y1V10:spine18:para0239"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}}
  - {id: K02, proposition: Sakayanagi is fond of him, state: BELIEVED, route: her performance, from: Y1V09, false_belief: true, evidence: ["COTE:Y1V09:spine12:para0135-0140", "COTE:Y1V10:spine17:para0413-0418", "COTE:Y1V10:spine17:para0494"], span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V10}}
  - {id: K03, proposition: her approach is revenge for the collision, state: NOT_KNOWN on the page, route: told to Ayanokōji only, from: null, false_belief: false, evidence: ["COTE:Y1V10:spine18:para0936-0938"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}}
  - {id: K04, proposition: Ayanokōji set up the exposure, state: NOT_KNOWN on the page, route: narration only, from: null, false_belief: false, evidence: ["COTE:Y1V10:spine16:para0603-0606"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}}
  - {id: K05, proposition: Ibuki was planted, state: NOT_KNOWN when he helped her, route: suspicion is raised by others, from: null, false_belief: true, evidence: ["COTE:Y1V03:spine17:para0677", "COTE:Y1V03:spine19:para0019", "COTE:Y1V03:spine19:para0219"], span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y1V03}}
relationships:
  - {id: D01, toward: COTE_CHAR_IKE_KANJI, trust: high in play and unreliable under threat (Y1V10), leverage_and_dependence: best audience and companion, disclosure: boasts rather than troubles, refusal_capacity: low, modifies: [R01, R02, R03], span: {valid_from: Y1V01, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V10}, evidence: ["COTE:Y1V01:spine22:para0196-0197", "COTE:Y1V07.5:spine13:para0457-0482", "COTE:Y1V10:spine16:para0304", "COTE:Y1V10:spine18:para0230"]}
  - {id: D02, toward: COTE_CHAR_SUDO_KEN, trust: habitual, leverage_and_dependence: rides on his strength and is bullied at sport, disclosure: low, refusal_capacity: low, modifies: [R02], span: {valid_from: Y1V01, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V10}, evidence: ["COTE:Y1V02:spine16:para0044", "COTE:Y1V04.5:spine29:para0229-0242", "COTE:Y1V10:spine16:para0426-0444"]}
  - {id: D03, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "easy at first; anger when he learns that the promised address was a lie, soon talked round (COTE:Y1V04:spine21:para0044-0085); cooler from autumn (COTE:Y1V06:spine11:para0047)", leverage_and_dependence: "steered by him repeatedly; grasps the broken promise but not the purpose", disclosure: the only person shown hearing his failure (Y1V04.5), refusal_capacity: low once a reward is named, modifies: [R01, R05], span: {valid_from: Y1V01, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V10}, evidence: ["COTE:Y1V03:spine35:para0167-0187", "COTE:Y1V04.5:spine26:para0220-0238", "COTE:Y1V10:spine17:para0484"]}
  - {id: D04, toward: COTE_CHAR_SAKURA_AIRI, trust: not in question, leverage_and_dependence: he wants her and she fears the attention, disclosure: "a letter worded and delivered by Ayanokōji, then one honest talk (both Y1V04.5)", refusal_capacity: not applicable, modifies: [R04, R05], span: {valid_from: Y1V01, valid_until: Y1V04.5, closed_by: "Y1V04.5: refusal", evidence_through: Y1V05}, evidence: ["COTE:Y1V03:spine17:para0646", "COTE:Y1V04.5:spine26:para0077-0087", "COTE:Y1V04.5:spine26:para0193-0210", "COTE:Y1V05:spine22:para0103"]}
  - {id: D05, toward: COTE_CHAR_SAKAYANAGI_ARISU, trust: willed against his own doubt, leverage_and_dependence: wholly dependent on her promise, disclosure: conceals that he is a candidate for expulsion, refusal_capacity: collapses when she offers to withdraw, modifies: [R01], span: {valid_from: Y1V10, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V10}, evidence: ["COTE:Y1V10:spine17:para0457-0464", "COTE:Y1V10:spine17:para0507-0516"]}
  - {id: D06, toward: COTE_CHAR_SHINOHARA_SATSUKI, trust: none, leverage_and_dependence: resents her manner, disclosure: jeers, refusal_capacity: not applicable, modifies: [R04], span: {valid_from: Y1V09, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V09}, evidence: ["COTE:Y1V09:spine16:para0357-0379"]}
ordinary_life:
  - {id: P01, item: handheld gaming with friends, category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: dormitory life; he says he did not play much before, occurrences: "purchase in Y1V01, guidebook in Y1V09", evidence: ["COTE:Y1V01:spine22:para0107-0118", "COTE:Y1V09:spine12:para0109"], span: {valid_from: Y1V01, valid_until: Y1V10, closed_by: "Y1V10: expulsion", evidence_through: Y1V09}}
  - {id: P02, item: spending at once and cadging after, category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: monthly points, occurrences: several in the first year, evidence: ["COTE:Y1V01:spine22:para0103-0107", "COTE:Y1V01:spine25:para0200-0213"], span: {valid_from: Y1V01, valid_until: Y1V04.5, closed_by: null, evidence_through: Y1V01}}
  - {id: P03, item: asks for cocoa, category: SITUATIONAL_CHOICE, audience_and_constraint: Ayanokōji is paying, occurrences: one, evidence: ["COTE:Y1V01:spine22:para0103"], span: {valid_from: Y1V01, valid_until: Y1V01, closed_by: "Y1V01: scene end", evidence_through: Y1V01}}
  - {id: P04, item: birthday or family customs of his own, category: UNKNOWN, audience_and_constraint: Ike suspects and he denies, occurrences: 0, evidence: ["COTE:Y1V04.5:spine17:para0394-0405"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y1V04.5}}
written_speech:
  - {id: V01, recipient_or_mode: male friends, self_reference: 俺, address: "寛治, 健, 綾小路", register: loud casual speech with だぜ and じゃん, under_stress: shouting and flat denial, would_be_wrong: [irony at his own expense, long reasoning], voice_coverage: B, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V01:spine22:para0107-0126", "COTE:Y1V04.5:spine33:para0101", "COTE:Y1V07.5:spine13:para0457-0482"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V07.5}}
  - {id: V02, recipient_or_mode: girls he wants, self_reference: 俺, address: "佐倉, 坂柳ちゃん, 桔梗ちゃん", register: eager and stammering with sudden bravado, under_stress: apologizes and gives way, would_be_wrong: [poise, teasing confidence], voice_coverage: B, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V03:spine19:para0019-0022", "COTE:Y1V04.5:spine26:para0188-0195", "COTE:Y1V10:spine17:para0427-0441", "COTE:Y1V10:spine17:para0509-0516"], span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y1V10}}
  - {id: V03, recipient_or_mode: accused, self_reference: 俺, address: any name within reach, register: broken denials, under_stress: "counter-accusation, then a scream", would_be_wrong: [composed argument], voice_coverage: B, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V02:spine22:para0279-0283", "COTE:Y1V10:spine16:para0249-0328", "COTE:Y1V10:spine18:para0309-0347"], span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y1V10}}
abilities:
  - {id: A01, capacity: easy approach to strangers, demonstrated: first to speak to Ibuki; mixes with other classes in the bath, limits: misreads discomfort, willingness: high, evidence: ["COTE:Y1V02:spine32:para0271-0272", "COTE:Y1V03:spine17:para0677", "COTE:Y1V08:spine13:para0248"], span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y1V08}}
  - {id: A02, capacity: noticing tastes and faces, demonstrated: the white-bear present; recognizing Sakura, limits: used unevenly, willingness: high when interested, evidence: ["COTE:Y1V04.5:spine15:para0068-0070", "COTE:Y1V02:spine32:para0311-0312"], span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y1V04.5}}
  - {id: A03, capacity: study, demonstrated: bottom of the autumn midterm yet passing, limits: poor concentration, willingness: low, evidence: ["COTE:Y1V01:spine26:para0030", "COTE:Y1V06:spine12:para0028-0030", "COTE:Y1V06:spine14:para0531-0532"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V06}}
  - {id: A04, capacity: recruiting to a plan, demonstrated: twenty-one supporters, limits: the plan and the go-between are supplied, willingness: high under threat, evidence: ["COTE:Y1V10:spine16:para0181", "COTE:Y1V10:spine17:para0555-0563"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}}
stress:
  - {load: rejection, observed_change: trembling voice then thanks and candour, recovery: quick but hidden from friends, singular: true, evidence: ["COTE:Y1V04.5:spine26:para0206-0239"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y1V04.5}}
  - {load: public accusation, observed_change: "denial, blame, oath", recovery: "none; he goes to Hirata and asks him to vote against Ayanokōji, as Hirata reports", singular: true, evidence: ["COTE:Y1V10:spine16:para0249-0534", "COTE:Y1V10:spine16:para0701", "COTE:Y1V10:spine18:para0086-0087"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}}
  - {load: the result, observed_change: "pleads, attacks Kōenji with a chair, collapses", recovery: none seen, singular: true, evidence: ["COTE:Y1V10:spine18:para0309-0350"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}}
negative_constraints:
  - {id: N01, unlikely: seriously admitting a boast before the group, basis: REPEATED_CHOICE_AGAINST, scope: "first year; once, in high spirits, he laughs one off when Ike contradicts him (COTE:Y1V10:spine12:para0042-0045)", evidence: ["COTE:Y1V01:spine22:para0197", "COTE:Y1V02:spine22:para0279-0283", "COTE:Y1V04.5:spine17:para0405"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V04.5}}
  - {id: N02, unlikely: leaving a hurt girl alone once he has stopped for her, basis: REFUSAL, scope: one scene with Sakura watching, evidence: ["COTE:Y1V03:spine19:para0016-0020"], span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y1V03}}
  - {id: N03, unlikely: devising a multi-step scheme himself, basis: REPEATED_CHOICE_AGAINST, scope: every plan he joins is another's, evidence: ["COTE:Y1V03:spine35:para0162", "COTE:Y1V04.5:spine33:para0095-0096", "COTE:Y1V10:spine17:para0465-0467"], span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y1V10}}
counterexamples:
  - {id: X01, against: R01, conduct: drafts a message in the ship examination and does not send it, resolution: "indecision under risk, known second-hand; the examination ended before he chose, so it neither supports nor breaks R01", evidence: ["COTE:Y1V04:spine39:para0128"], span: {valid_from: Y1V04, valid_until: null, closed_by: null, evidence_through: Y1V04}}
  - {id: X02, against: R04, conduct: knows what Kokoro likes and warns Ike about Shinohara, resolution: attention is possible when nothing is being won, evidence: ["COTE:Y1V04.5:spine15:para0068-0070", "COTE:Y1V04.5:spine15:para0099-0103"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y1V04.5}}
  - {id: X03, against: a growth arc after the refusal, conduct: joins the filming plan within days, resolution: insight was real and not sustained, evidence: ["COTE:Y1V04.5:spine33:para0101-0115", "COTE:Y1V04.5:spine33:para0145-0151"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y1V04.5}}
  - {id: X04, against: R05, conduct: "after the vote, taunted by Kōenji before the class, refuses the result and charges him with a chair", resolution: "the failure is public and the witness mocks him, so the condition of the rule is absent", evidence: ["COTE:Y1V10:spine18:para0330-0335"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}}
scenario_permissions:
  - {domain: canonical encounter, permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: "well shown in the first year, before the vote only", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: ordinary social, permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: many small scenes with the same friends, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: high-stakes strategy, permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: one crisis; he follows plans and does not make them, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: intimate or romantic, permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: only the depicted confession and refusal may be discussed; a student; no sexual scenario under any condition, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: cross-setting transfer, permission: STRUCTURAL_ONLY, voice_permission: VOICE_ABSTAIN, reason: the pattern of doubt bought off may transfer; his fate depends on this school's vote, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
  - {question: "What became of him after leaving?", missing_evidence: nothing is reported, gate: null, would_resolve: any appearance or first-hand report, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {question: "Did he ever learn why Sakayanagi chose him?", missing_evidence: she tells only Ayanokōji, gate: null, would_resolve: contact after the vote, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {question: "Why does he need to be larger than he is?", missing_evidence: no family or earlier life is confirmed, gate: null, would_resolve: a reliable account of middle school, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {question: "Would the insight of Y1V04.5 have grown with time?", missing_evidence: relapse within days and expulsion within months, gate: null, would_resolve: nothing within this boundary, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```
