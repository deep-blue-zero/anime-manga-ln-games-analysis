---
title: 'Kitō Hayato: reconstruction model through Y3V05'
series: Classroom of the Elite / ようこそ実力至上主義の教室へ
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_KITO_HAYATO
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Kitō Hayato: operational model

This model is a working instrument built from the monograph of the same boundary. It is not evidence about the novels. Kitō is last seen in Y3V04, listed and silent, and is not named in Y3V05, so the latest usable state is `@Y3V04` and nothing here should be read as a Y3V05 observation.

The model rests on one distinction. Kitō's force is conditional: on a leader's permission, on an errand's purpose, on whether the leader has earned it. His objections are not conditional in the same way, and he will voice them alone. Rules drawn from Ryūen scenes are marked as such, because Ryūen Kakeru provokes behaviour that others do not.

```yaml
identity:
  character_id: COTE_CHAR_KITO_HAYATO
  names: {ja: 鬼頭隼, romanized: Kitō Hayato, aliases: [鬼頭, 鬼頭くん, 鬼頭先輩, 鬼頭隼人]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_KITO_HAYATO_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: [anything after Y3V05, anime, manga, fan sources]
  inspection_lanes: [Japanese novel text]
  interior_access: brief close third person in Y2V04 and Y2V12; otherwise external, mostly through Ayanokōji Kiyotaka's narration
  analyst_exposure: existing repository analysis was read before the source was rechecked
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: present
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: present
  stress: present
  written_voice: B
  negative_constraints: some
states:
  - id: S-Y1
    selector: "@Y1"
    polity: original Class A, Sakayanagi's side
    role: guard and occasional performer on instruction
    self_conception: UNKNOWN in this year; the account of a wager given in Y3V01 is retrospective
    dominant_tensions: [ready force against waiting for a word]
    changes_from_prior: []
    evidence: ["COTE:Y1V07:spine26:para0201", "COTE:Y1V07:spine26:para0230-0233", "COTE:Y1V09:spine16:para0616", "COTE:Y1V11:spine18:para0263-0270"]
    span: {valid_from: Y1V07, valid_until: Y1V11.5, closed_by: "Y1V11.5: end of year", evidence_through: Y1V11}
  - id: S-Y2
    selector: "@Y2"
    polity: Class A under Sakayanagi
    role: one of four named main strengths; carrier, guard, errand runner; in Y2V08 group member on the school trip
    self_conception: a future fashion designer whose looks shut doors (disclosed in Y2V08)
    dominant_tensions: [service to Sakayanagi against a personal wish to beat Ryūen, from Y2V08 demand for fairness against private rules in a duel]
    changes_from_prior:
      - {what: talkativeness and ambition become visible, change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y2V08:spine15:para0653-0665", "COTE:Y2V08:spine16:para0116"]}
      - {what: an open line to Ayanokōji; insults to Ryūen thin during the trip only, change_cause: CONTEXT, evidence: ["COTE:Y2V08:spine16:para0112", "COTE:Y2V10:spine18:para0005-0006"]}
    evidence: ["COTE:Y2V02:spine13:para1268", "COTE:Y2V08:spine15:para0653-0665"]
    span: {valid_from: Y2V01, valid_until: Y2V12.5, closed_by: "Y2V12.5: Sakayanagi's defeat and departure", evidence_through: Y2V10}
  - id: S-Y3V04
    selector: "@Y3V04"
    polity: Class C led by Ayanokōji
    role: rear guard and sceptic
    self_conception: someone who erred by leaving the outcome to others
    dominant_tensions: [pledged compliance against withheld trust]
    changes_from_prior:
      - {what: audits the leader directly instead of serving on the odds alone, change_cause: KNOWLEDGE, evidence: ["COTE:Y3V01:spine20:para0090-0101", "COTE:Y3V03:spine15:para0249-0261"]}
    evidence: ["COTE:Y3V01:spine20:para0167-0172", "COTE:Y3V03:spine15:para0380-0385", "COTE:Y3V04:spine16:para0121"]
    span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V04}
history:
  - {id: H01, event: taunts Sudō with a false claim of a week's practice, occurred: Y1V11, disclosed: Y1V11, known_to_character: true, evidence: ["COTE:Y1V11:spine18:para0263-0269"], span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11}}
  - {id: H02, event: identifies the commander on the island and leaves without finishing the fight, occurred: Y2V04, disclosed: Y2V04, known_to_character: true, evidence: ["COTE:Y2V04:spine17:para1078-1096"], span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04}}
  - {id: H03, event: states his aim of becoming a fashion designer, occurred: UNKNOWN when it began, disclosed: Y2V08, known_to_character: true, evidence: ["COTE:Y2V08:spine15:para0653"], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}}
  - {id: H04, event: "with Ryūen, beats five outside boys until their resistance is broken; they are brought back and made to kneel and beg pardon", occurred: Y2V08, disclosed: "Y2V08, offstage and inferred from the result; his own share is not shown", known_to_character: true, evidence: ["COTE:Y2V08:spine14:para0580-0589"], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}}
  - {id: H05, event: "loses to Katsuragi and disarranges his tie, as Sakayanagi had arranged", occurred: Y2V12, disclosed: Y2V12 one chapter later, known_to_character: true, evidence: ["COTE:Y2V12:spine16:para0251-0279", "COTE:Y2V12:spine17:para0218-0221"], span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}}
  - {id: H06, event: fights Ayanokōji and accepts his hand, occurred: Y3V01, disclosed: Y3V01, known_to_character: true, evidence: ["COTE:Y3V01:spine20:para0100-0172"], span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V01}}
motives:
  - {id: M01, motive: graduate from Class A so that his looks cannot bar him from fashion, protected_interest: entry to a chosen profession, basis: SELF_REPORT, yields_to: [refusal to be used by Ryūen, from Y3V01 distrust of a leader], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y3V01}, evidence: ["COTE:Y2V08:spine15:para0653-0665", "COTE:Y3V01:spine20:para0088"]}
  - {id: M02, motive: beat Ryūen in person, protected_interest: personal pride and an objection to Ryūen's high-handedness, basis: ATTRIBUTED_BY_OTHER, yields_to: [Sakayanagi's word, bystanders' complaint], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V12}, evidence: ["COTE:Y2V12:spine16:para0295", "COTE:Y2V08:spine14:para0523"]}
  - {id: M03, motive: keep Sakayanagi from harm, protected_interest: her person and position; the share of affection in it is unsettled, basis: ENACTED, yields_to: [], span: {valid_from: Y1V07, valid_until: Y2V12.5, closed_by: "Y2V12.5: her departure", evidence_through: Y2V11}, evidence: ["COTE:Y1V07:spine26:para0201", "COTE:Y2V11:spine15:para0273-0299", "COTE:Y2V10:spine16:para0598-0610"]}
rules:
  - id: R01
    revises: null
    trigger: one person tries to impose his convenience on people who are not his to use
    appraisal: yielding once guarantees a repetition
    competing_priorities: [group peace, not being the odd one out, the principle]
    winning_priority: the principle, spoken aloud
    response_family: [flat refusal in a word or two, a short argument from fairness or majority, readiness to stand alone, joining at once if the others decide for themselves]
    excludes: [silent resentment, flattery, a compromise offered first]
    counterconditions: [the imposing person is his own leader, those imposed on belong to the imposer's own class, someone offers to take responsibility]
    alternatives: [plain hostility to Ryūen with principle as its vocabulary]
    characteristic_error: invokes the majority while announcing he would defy it
    relationship_scope: Ryūen Kakeru; wider scope untested
    mode: ORDINARY_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: conduct observed; motive disputed between speech and Ayanokōji's narration
    occurrences: [Y2V08 bag, Y2V08 futon places, Y2V08 prize-money scheme]
    evidence: ["COTE:Y2V08:spine13:para0493-0510", "COTE:Y2V08:spine13:para0919-0932", "COTE:Y2V08:spine15:para0082-0111", "COTE:Y2V08:spine15:para0193-0194"]
    counterevidence: ["COTE:Y2V08:spine15:para0195", "COTE:Y2V08:spine15:para0108"]
    disconfirmed_by: he accepts the same imposition from Ryūen when it costs only others
    span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}
    tests: [replace Ryūen with a courteous stranger making the same demand]
  - id: R02
    revises: null
    trigger: hostile approach near a leader he has accepted
    appraisal: is there danger, and has she spoken
    competing_priorities: [personal appetite for the fight, her judgement]
    winning_priority: her judgement, unless she is about to be touched
    response_family: [rises, takes a stance, asks permission, sits down when refused and nothing happens]
    excludes: [attack against her stated wish, withdrawal from her side]
    counterconditions: [a hand reaches for her, he has not accepted the leader]
    alternatives: [display meant to deter, performed on standing instruction]
    characteristic_error: treats a taunt as a threat
    relationship_scope: Sakayanagi Arisu
    mode: ORDINARY_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: observed
    occurrences: [Y1V07 confrontation with Ryūen and Kōenji, Y2V10 meal, Y2V11 exchange meeting]
    evidence: ["COTE:Y1V07:spine26:para0201", "COTE:Y1V07:spine26:para0230-0233", "COTE:Y2V10:spine16:para0592-0610", "COTE:Y2V11:spine15:para0295-0302"]
    counterevidence: []
    disconfirmed_by: he strikes first after an accepted leader has told him to stop
    span: {valid_from: Y1V07, valid_until: Y2V12.5, closed_by: "Y2V12.5: her departure", evidence_through: Y2V11}
    tests: [same provocation beside Ayanokōji after the pledge]
  - id: R03
    revises: null
    trigger: the purpose of a clash is met, or bystanders say he is a nuisance
    appraisal: nothing further is gained, or he is now the one imposing
    competing_priorities: [winning, finishing]
    winning_priority: stopping
    response_family: [stops at once, a brief statement of why, helps clear up or leaves]
    excludes: [a parting blow, demanding the opponent concede]
    counterconditions: [a one-to-one contest with Ryūen that nobody objects to]
    alternatives: [calculated avoidance of penalties]
    characteristic_error: leaves his back open
    relationship_scope: "errands, and shared living where bystanders object; not outsiders who threaten classmates, and not a defeat by Ryūen's class"
    mode: MIXED
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: observed once for each trigger
    occurrences: [Y2V04 transceiver, Y2V08 pillow fight]
    evidence: ["COTE:Y2V04:spine17:para1089-1096", "COTE:Y2V08:spine13:para1021-1027"]
    counterevidence: ["COTE:Y2V12:spine16:para0261-0276", "COTE:Y2V08:spine14:para0585-0587", "COTE:Y2V12.5:spine15:para0020-0022"]
    disconfirmed_by: he goes on fighting for its own sake after a stated goal is reached
    span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
    tests: [Ryūen jeers after the bystanders complain]
  - id: R04
    revises: null
    trigger: a leader asks for service while his own aim looks uncertain
    appraisal: he has already paid for trusting someone who played for herself
    competing_priorities: [Class A, dislike of being used again]
    winning_priority: verification before service
    response_family: [silence and avoidance first, 'then a blunt question to the leader himself, in private or with classmates listening', a physical test (once), a conditional promise kept in action]
    excludes: [public agitation against the leader, warm endorsement, flattery]
    counterconditions: [results arrive, the leader names an exact price]
    alternatives: [grief for Sakayanagi shown as scepticism]
    characteristic_error: treats strength as a proxy for sincerity
    relationship_scope: Ayanokōji Kiyotaka
    mode: STRATEGIC_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: observed; reasons self-reported
    occurrences: [Y3V01 behind the dormitory, Y3V02 lunch question, Y3V03 question before the game]
    evidence: ["COTE:Y3V01:spine20:para0084-0116", "COTE:Y3V01:spine20:para0167", "COTE:Y3V02:spine13:para0243", "COTE:Y3V03:spine15:para0249-0262"]
    counterevidence: ["COTE:Y3V03:spine15:para0380-0385"]
    disconfirmed_by: he obeys a costly and unexplained order in silence before any result
    span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V03}
    tests: [Ayanokōji's plan sacrifices a classmate]
  - id: R05
    revises: null
    trigger: someone sincerely asks what he wants or likes
    appraisal: he expects disbelief and does not fear it
    competing_priorities: [privacy, accuracy]
    winning_priority: accuracy
    response_family: [a short exact answer, a remark that surprise is normal, wordless sharing of the object itself]
    excludes: [joking it away, anger at the surprise]
    counterconditions: [a large audience]
    alternatives: [the dark room made it easier]
    characteristic_error: puts all the obstacle in his face and none in his manner
    relationship_scope: people who have not been hostile
    mode: ORDINARY_DOMINANT
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: observed in one setting
    occurrences: [Y2V08 third night]
    evidence: ["COTE:Y2V08:spine15:para0641-0642", "COTE:Y2V08:spine15:para0651-0665"]
    counterevidence: ["COTE:Y3V02:spine13:para0351-0354"]
    disconfirmed_by: he hides or denies the ambition when asked in good faith
    span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y3V02}
    tests: [asked by a stranger in front of the class]
  - id: R06
    revises: null
    trigger: a classmate close by is threatened or pushed about
    appraisal: does he owe this, and to whom would it be credited
    competing_priorities: [protection, protest against the leader]
    winning_priority: unsettled; he moved for Yamamura (Y2V08) and stayed seated for Sawada (Y3V01)
    response_family: [walks into the danger unasked, or stays seated and says nothing]
    excludes: [verbal reassurance to the victim, fetching a teacher]
    counterconditions: [a pledge to the leader has been given, the opponent is an outsider to the school]
    alternatives: [he may have watched because he judged the shove minor]
    characteristic_error: lets a bystander pay for his quarrel
    relationship_scope: classmates
    mode: ACUTE_STRESS
    support_class: SPECULATIVE
    maturity: OBSERVED
    epistemic_status: two opposite outcomes; the condition separating them is inferred
    occurrences: [Y1V07 after Ryūen's kick fells Hashimoto, Y2V08 food court, Y3V01 classroom]
    evidence: ["COTE:Y1V07:spine26:para0195-0201", "COTE:Y2V08:spine14:para0575-0587", "COTE:Y3V01:spine18:para0430-0436", "COTE:Y3V01:spine20:para0107-0113"]
    counterevidence: ["COTE:Y3V03:spine15:para0380-0389"]
    disconfirmed_by: after the pledge he again watches a classmate hurt
    span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V03}
    tests: [classmate shoved by an outsider in the third year]
knowledge:
  - {id: K01, proposition: Ayanokōji is a strong fighter, state: KNOWN by Y3V01, route: UNKNOWN before the fight; confirmed by it, from: Y3V01, false_belief: false, evidence: ["COTE:Y3V01:spine20:para0101", "COTE:Y3V01:spine20:para0165"], span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V01}}
  - {id: K02, proposition: Sakayanagi would use his defeat against Katsuragi, state: KNOWN beforehand at least as an instruction about the tie, route: told by her, from: Y2V12, false_belief: false, evidence: ["COTE:Y2V12:spine17:para0218-0221"], span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}}
  - {id: K03, proposition: Sakayanagi never cared about Class A, state: BELIEVED, route: his own conclusion after the defeat, from: Y3V01, false_belief: UNKNOWN, evidence: ["COTE:Y3V01:spine20:para0090"], span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V01}}
  - {id: K04, proposition: why Ayanokōji hid his ability, state: NOT_KNOWN; he asks, route: null, from: null, false_belief: false, evidence: ["COTE:Y3V02:spine13:para0243"], span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V02}}
relationships:
  - {id: D01, toward: COTE_CHAR_SAKAYANAGI_ARISU, trust: high in practice; described as a bet only in Y3V01, leverage_and_dependence: she directs him; he needs her results, disclosure: states his concern in few words, refusal_capacity: low while she led, modifies: [R02], span: {valid_from: Y1V07, valid_until: Y2V12.5, closed_by: "Y2V12.5: departure", evidence_through: Y3V01}, evidence: ["COTE:Y1V07:spine26:para0201", "COTE:Y2V11:spine15:para0266", "COTE:Y2V11:spine15:para0275-0278", "COTE:Y3V01:spine20:para0086-0093"]}
  - {id: D02, toward: COTE_CHAR_RYUEN_KAKERU, trust: none, leverage_and_dependence: rivals; in Y2V08 can fight side by side, disclosure: threats and verdicts, refusal_capacity: very high, modifies: [R01, R03], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V08}, evidence: ["COTE:Y1V07:spine26:para0201", "COTE:Y2V08:spine13:para0131", "COTE:Y2V08:spine14:para0513-0523", "COTE:Y2V08:spine14:para0580-0587", "COTE:Y2V08:spine16:para0112"]}
  - {id: D03, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: from Y3V01 withheld, leverage_and_dependence: from Y3V01 conditional promise to follow after a lost fight, disclosure: "direct; private in Y3V01, before classmates in Y3V02 and Y3V03", refusal_capacity: high, modifies: [R04, R06], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y3V03}, evidence: ["COTE:Y2V08:spine14:para0509", "COTE:Y2V10:spine18:para0005-0006", "COTE:Y3V01:spine20:para0116", "COTE:Y3V01:spine20:para0167"]}
  - {id: D04, toward: COTE_CHAR_HASHIMOTO_MASAYOSHI, trust: "collegial while both served Sakayanagi; reported fury once Hashimoto was suspected (Y2V11)", leverage_and_dependence: Hashimoto counts on his strength, disclosure: dry verdicts, refusal_capacity: high, modifies: [R06], span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y3V01}, evidence: ["COTE:Y2V09.5:spine17:para0263", "COTE:Y2V09.5:spine17:para0388", "COTE:Y2V11:spine14:para0070", "COTE:Y2V11:spine16:para0114", "COTE:Y3V01:spine18:para0436"]}
  - {id: D05, toward: COTE_CHAR_KAMURO_MASUMI, trust: easy familiarity, leverage_and_dependence: none shown, disclosure: murmured teasing, refusal_capacity: not tested, modifies: [], span: {valid_from: Y2V09.5, valid_until: Y2V10, closed_by: "Y2V10: her expulsion", evidence_through: Y2V09.5}, evidence: ["COTE:Y2V09.5:spine17:para0225-0241"]}
ordinary_life:
  - {id: P01, item: fashion magazines and clothes, category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: shared inn room and free time in a ski town, occurrences: several, evidence: ["COTE:Y2V08:spine14:para0136-0137", "COTE:Y2V08:spine15:para0639-0644"], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}}
  - {id: P02, item: eccentric private dress, category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: seen by Ayanokōji on the trip and in winter, occurrences: two settings, evidence: ["COTE:Y2V08:spine15:para0644", "COTE:Y2V09.5:spine17:para0176"], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
  - {id: P03, item: sitting cross-legged with eyes closed in a corner, category: SITUATIONAL_CHOICE, audience_and_constraint: first hour in a shared room, occurrences: one, evidence: ["COTE:Y2V08:spine13:para0551-0552"], span: {valid_from: Y2V08, valid_until: Y2V08, closed_by: "Y2V08: scene end", evidence_through: Y2V08}}
  - {id: P04, item: "food, music, home, money", category: UNKNOWN, audience_and_constraint: not shown, occurrences: 0, evidence: [], span: {valid_from: null, valid_until: null, closed_by: null, evidence_through: Y3V05}}
written_speech:
  - {id: V01, recipient_or_mode: ordinary classmates and strangers, self_reference: 俺, address: "おまえ or bare surname; 貴様 once to Ayanokōji in a dispute (COTE:Y2V08:spine13:para0504)", register: plain one-line verdicts, under_stress: shorter still, would_be_wrong: [honorific politeness to peers, chatter, exclamations of delight], voice_coverage: B, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V11:spine18:para0263-0265", "COTE:Y2V08:spine13:para0131", "COTE:Y2V08:spine13:para0510", "COTE:Y2V09.5:spine17:para0246"], span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
  - {id: V02, recipient_or_mode: Ryūen and contests, self_reference: 俺, address: 貴様, register: antique and theatrical, under_stress: threats of death that no one takes literally, would_be_wrong: [slang banter, sarcasm at length], voice_coverage: B, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y2V08:spine13:para0961", "COTE:Y2V08:spine13:para0981", "COTE:Y2V08:spine14:para0023", "COTE:Y2V08:spine14:para0515"], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}}
  - {id: V03, recipient_or_mode: matters of principle or his future, self_reference: 俺, address: minimal, register: complete and orderly sentences, under_stress: does not raise his argument beyond a few lines, would_be_wrong: [confession of loneliness], voice_coverage: B, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y2V08:spine15:para0084", "COTE:Y2V08:spine15:para0663-0665", "COTE:Y3V01:spine20:para0088-0090"], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y3V01}}
abilities:
  - {id: A01, capacity: fighting, demonstrated: holds off Utomiya; beats outsiders with Ryūen, limits: weak footwork by Ayanokōji's estimate; loses to him, willingness: high when purposeful, evidence: ["COTE:Y1V09:spine16:para0616-0718", "COTE:Y2V04:spine17:para1066-1082", "COTE:Y3V01:spine20:para0145", "COTE:Y3V01:spine20:para0163"], span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y3V01}}
  - {id: A02, capacity: sport and steadiness under fire, demonstrated: basketball and skiing and the survival game, limits: loses to Sudō, willingness: high, evidence: ["COTE:Y1V11:spine18:para0272-0276", "COTE:Y3V03:spine15:para0386-0387"], span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y3V03}}
  - {id: A03, capacity: deduction, demonstrated: little, limits: guesses by plan and hardly reasons, willingness: volunteers all the same, evidence: ["COTE:Y2V12:spine16:para0239-0244"], span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}}
  - {id: A04, capacity: acting a part, demonstrated: false taunt; tie on instruction, limits: only when directed, willingness: moderate, evidence: ["COTE:Y1V11:spine18:para0263-0270", "COTE:Y2V12:spine17:para0218-0221"], span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y2V12}}
stress:
  - {load: public defeat before a rival class, observed_change: hits the desk and seizes his opponent and will not leave, recovery: admits the loss at the final warning, singular: "true, and partly instructed", evidence: ["COTE:Y2V12:spine16:para0253-0280"], span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}}
  - {load: ambush, observed_change: acts before the order and holds a rear position, recovery: not shown; he is eliminated, singular: true, evidence: ["COTE:Y3V03:spine15:para0380-0389", "COTE:Y3V03:spine15:para0456"], span: {valid_from: Y3V03, valid_until: null, closed_by: null, evidence_through: Y3V03}}
negative_constraints:
  - {id: N01, unlikely: carrying on after neutral bystanders call him a nuisance, basis: REFUSAL, scope: group living, evidence: ["COTE:Y2V08:spine13:para1026"], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}}
  - {id: N02, unlikely: naming the person who sent him, basis: REFUSAL, scope: errands for his class, evidence: ["COTE:Y2V04:spine17:para1075-1076"], span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04}}
  - {id: N03, unlikely: accepting praise as a good person, basis: AVERSION, scope: general, evidence: ["COTE:Y2V09.5:spine17:para0289-0292"], span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
  - {id: N04, unlikely: seeking to lead the class himself, basis: REFUSAL, scope: third year included, evidence: ["COTE:Y3V01:spine20:para0088"], span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V01}}
counterexamples:
  - {id: X01, against: the protector reading, conduct: watches Sawada shoved near his seat, resolution: "left open; Ayanokōji cuts him off and supplies the reason, that he had not accepted the leader; his own reply only questions the word comrade", evidence: ["COTE:Y3V01:spine18:para0436", "COTE:Y3V01:spine20:para0111-0113"], span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V01}}
  - {id: X02, against: the pure ledger reading, conduct: goes unasked to see that Sakayanagi is all right, resolution: care and calculation may both hold, evidence: ["COTE:Y2V11:spine15:para0273-0278"], span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}}
  - {id: X03, against: the fair-play reading, conduct: defends a near-collision as part of the contest, resolution: fairness applies to shared living and not to duels, evidence: ["COTE:Y2V08:spine14:para0351-0354"], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}}
scenario_permissions:
  - {domain: canonical encounter, permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: several well-shown encounters with the same people, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: ordinary social, permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: rests mainly on one trip and one winter outing, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: high-stakes strategy, permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: he executes and suggests attack but does not plan, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: intimate or romantic, permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: nothing depicted; a student; no sexual scenario under any condition, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: cross-setting transfer, permission: STRUCTURAL_ONLY, voice_permission: VOICE_ABSTAIN, reason: his bargain depends on this school's promise to Class A, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
  - {question: "What does he think of Ayanokōji's leadership at Y3V05?", missing_evidence: no line after Y3V03 and no mention in Y3V05, gate: null, would_resolve: any scene after a result is delivered, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {question: "Did he love or merely serve Sakayanagi?", missing_evidence: his own account is retrospective and angry, gate: null, would_resolve: interior narration or a meeting with her, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {question: "Where do the gloves, the fighting and the basketball come from?", missing_evidence: no past is told, gate: null, would_resolve: any disclosure of life before the school, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {question: "How did he take Kamuro's expulsion?", missing_evidence: "his own words; others report anger at Hashimoto (COTE:Y2V11:spine14:para0070, COTE:Y2V11:spine16:para0114)", gate: null, would_resolve: a scene with Hashimoto or Sakayanagi about it, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```
