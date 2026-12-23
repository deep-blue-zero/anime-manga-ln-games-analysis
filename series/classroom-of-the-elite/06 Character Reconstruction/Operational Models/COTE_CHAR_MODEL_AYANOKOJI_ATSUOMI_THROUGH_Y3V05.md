---
title: "Character Reconstruction Model: Ayanokōji Atsuomi through Y3V05"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_AYANOKOJI_ATSUOMI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Ayanokōji Atsuomi: reconstruction model

This model compresses the monograph for bounded use and is not evidence about the novels. It takes Atsuomi (綾小路篤臣) as a man who learned from being expendable that everyone is, and who built a system on that conclusion. The dates in the V00 states follow story order, not publication: V00 disclosed them late, and most characters of the school story do not know them. He is absent from the action of Year 3, so nothing here licenses statements about his present intentions there.

```yaml
identity:
  character_id: COTE_CHAR_AYANOKOJI_ATSUOMI
  names: {ja: 綾小路篤臣, romanized: Ayanokōji Atsuomi, aliases: [綾小路先生, 先生]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_AYANOKOJI_ATSUOMI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: []
  inspection_lanes: [TEXT]
  interior_access: First person through much of V00; close third person in part of Y2V12.5; otherwise Kiyotaka's narration or reports by Tsukishiro, Nanase and Amasawa.
  analyst_exposure: Read through Y3V05 before the states were written.
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: trace
  stress: present
  written_voice: A_B
  negative_constraints: strong
states:
  - id: S-V00A
    selector: '@V00 under Naoe, up to the cancelled project'
    polity: null
    role: Legislator of the Citizens' Party, Naoe's agent for dirty work, builder of the White Room
    self_conception: A disposable piece who will outlast those who use him
    dominant_tensions: [obedience to Naoe against the plan to surpass him, public rescue against private procurement]
    changes_from_prior: []
    span: {valid_from: V00, valid_until: V00, closed_by: "V00: COTE:V00:spine52:para0211", evidence_through: V00}
  - id: S-V00B
    selector: '@V00 after the break, to the car journey'
    polity: null
    role: Head of the White Room outside politics, living on donors, waiting for Naoe's death
    self_conception: Stronger than when he held office, though stopped
    dominant_tensions: [son as educator against son as political ally, patience against age]
    changes_from_prior:
      - {what: 'loses seat and patron, keeps the facility', change_cause: ROLE, evidence: [COTE:V00:spine53:para0034-para0043]}
      - {what: 'treats the facility as his own force, no longer as an errand for Naoe', change_cause: CONTEXT, evidence: [COTE:V00:spine54:para0039-para0041, COTE:V00:spine60:para0027]}
    span: {valid_from: V00, valid_until: V00, closed_by: "V00: COTE:V00:spine68:para0047", evidence_through: V00}
  - id: S-Y1
    selector: '@Y1V07 visit'
    polity: null
    role: Father at the school; head of a reopened White Room
    self_conception: Owner reclaiming what was taken
    dominant_tensions: [need of the boy's ability against his refusal]
    changes_from_prior:
      - {what: 'admits that the year of suspension was a failure', change_cause: KNOWLEDGE, evidence: [COTE:Y1V07:spine18:para0093, COTE:Y1V07:spine18:para0112]}
    span: {valid_from: Y1V07, valid_until: Y2V12, closed_by: null, evidence_through: Y1V07}
  - id: S-Y2
    selector: '@Y2V12.5 conference'
    polity: null
    role: Diet member of 共栄党, head of the White Room
    self_conception: Returned outsider with nothing to fear
    dominant_tensions: [safe use of the son as educator against larger use of him, provocation against the risk to his seat]
    changes_from_prior:
      - {what: 'back in office', change_cause: ROLE, evidence: [COTE:Y2V12.5:spine18:para0265, COTE:Y2V12.5:spine18:para0410]}
      - {what: 'waits a year instead of demanding return; puts Yagami through new conditioning meant to strip him of feeling, instead of discarding him', change_cause: CONTEXT, evidence: [COTE:Y2V12.5:spine18:para0194, COTE:Y2V12.5:spine18:para0214-para0218]}
    span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
history:
  - {id: H01, event: 'Abandoned by his parents, raised by grandparents in a tool shed in Aso', occurred: before V00, disclosed: V00, known_to_character: always, evidence: [COTE:V00:spine19:para0088, COTE:V00:spine19:para0102-para0112], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: H02, event: 'Loses at 25, elected at 27 with Naoe''s backing', occurred: before V00, disclosed: V00, known_to_character: always, evidence: [COTE:V00:spine09:para0023-para0036, COTE:V00:spine19:para0132-para0135], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: H03, event: 'Founds the White Room with infants obtained through gangsters and brokers', occurred: V00, disclosed: V00, known_to_character: '@V00', evidence: [COTE:V00:spine13:para0015-para0019, COTE:V00:spine20:para0008, COTE:V00:spine21:para0020-para0028], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: H04, event: 'Has a son by paid arrangement with Mika and places him in the harshest course with 73 others', occurred: V00, disclosed: V00, known_to_character: '@V00', evidence: [COTE:V00:spine26:para0043-para0062, COTE:V00:spine30:para0044-para0054], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: H05, event: 'Naoe cancels the project; he leaves politics and continues it', occurred: V00, disclosed: V00, known_to_character: '@V00', evidence: [COTE:V00:spine52:para0147, COTE:V00:spine52:para0211-para0226, COTE:V00:spine53:para0034-para0043], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: H06, event: 'By his own account destroys the livelihood of the butler Matsuo and the schooling of his son, after which Matsuo burns himself to death; Nanase repeats it, his part in it on Tsukishiro''s word; Kiyotaka doubts it in Y2V08', occurred: before Y1V07, disclosed: Y1V07, known_to_character: '@Y1V07', evidence: [COTE:Y1V07:spine18:para0030-para0062, COTE:Y2V03:spine21:para0210-para0215], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V08}}
  - {id: H07, event: 'At Mika''s wish has a rival hostess drugged into addiction to remove her; gathers compromising material on financiers through Mika and threatens contractors', occurred: before V00 and V00, disclosed: V00, known_to_character: always, evidence: [COTE:V00:spine16:para0072-para0074, COTE:V00:spine16:para0076-para0091, COTE:V00:spine17:para0014-para0015], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
motives:
  - {id: M01, motive: To stand at the top of the country, protected_interest: 'never again to be the one discarded', basis: SELF_REPORT, yields_to: 'risk of losing the means altogether', evidence: [COTE:V00:spine09:para0019-para0020, COTE:V00:spine60:para0064], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: M02, motive: 'To break hereditary and aged rule with people of manufactured ability', protected_interest: 'national strength, and proof that origin decides nothing', basis: SELF_REPORT, yields_to: M01 where they part, evidence: [COTE:V00:spine30:para0069-para0073, COTE:V00:spine40:para0028, COTE:V00:spine60:para0020-para0032], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: M03, motive: 'Recover or use Kiyotaka as the one complete result', protected_interest: 'the project and his own time limit', basis: ENACTED, yields_to: 'a longer plan', evidence: [COTE:Y1V07:spine18:para0021, COTE:Y1V07:spine18:para0116, COTE:Y1V07:spine18:para0123, COTE:Y2V12.5:spine18:para0181-para0197], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
  - {id: M04, motive: 'Justify his own survival without help', protected_interest: 'the belief that whoever is worth anything climbs alone', basis: INFERRED, yields_to: UNKNOWN, evidence: [COTE:V00:spine11:para0042-para0045, COTE:V00:spine19:para0122-para0127, COTE:V00:spine30:para0078], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
rules:
  - id: R01
    revises: null
    trigger: He needs the money, name or labor of a person with a conscience
    appraisal: The answer can stay the same if the order of explanation changes
    competing_priorities: [secrecy, speed, wish to be believed on the national question]
    winning_priority: consent without knowledge of the cost
    response_family: [present the project as rescue, state true social facts, admit some personal ambition, appeal to the listener's own field, promise access]
    excludes: [disclosing how children are obtained or punished, begging, crude threat as first move]
    counterconditions: [listener already compromised, listener has no moral objection]
    alternatives: [blackmail through Mika, terms of pure profit]
    characteristic_error: supposes that a managed impression ends the matter
    relationship_scope: general
    mode: STRATEGIC_DOMINANT
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ['V00 first meeting with Sakayanagi', 'V00 lie to Sakayanagi about rescue', 'V00 planned website for mothers (a plan, not yet carried out)']
    evidence: [COTE:V00:spine13:para0009-para0011, COTE:V00:spine14:para0051, COTE:V00:spine14:para0086-para0092, COTE:V00:spine14:para0113-para0138, COTE:V00:spine20:para0015-para0018, COTE:V00:spine25:para0031-para0033]
    counterevidence: [COTE:V00:spine14:para0122-para0124]
    disconfirmed_by: He volunteers the children's losses to a donor whose support he still needs
    span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}
    tests: []
  - id: R02
    revises: null
    trigger: A method harms children but promises an exceptional result
    appraisal: Harm is a cost, and only the survivors count as output
    competing_priorities: [donor confidence, staff morale, secrecy]
    winning_priority: result
    response_family: [ask experts for their case, choose the higher return, conceal losses, attend in person, silence objection]
    excludes: [stopping for pity, denying to himself that children are harmed, enjoying the pain as such]
    counterconditions: [loss that threatens exposure, 'a method so costly that nothing would survive, which he limits to one year group']
    alternatives: [milder course for later year groups]
    characteristic_error: funds the removal of feeling and later complains of its absence
    relationship_scope: general
    mode: STRATEGIC_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ['V00 choice of Suzukake', 'V00 βカリキュラム', 'V00 order to continue after the peers fail']
    evidence: [COTE:V00:spine15:para0084-para0087, COTE:V00:spine24:para0074-para0075, COTE:V00:spine24:para0111, COTE:V00:spine24:para0118, COTE:V00:spine30:para0040-para0054, COTE:V00:spine40:para0043-para0047]
    counterevidence: [COTE:V00:spine30:para0049]
    disconfirmed_by: He ends a productive method because of the children's suffering alone
    span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}
    tests: []
  - id: R03
    revises: null
    trigger: A specialist disagrees with him on a technical matter and offers a reason
    appraisal: I know nothing of this; let ability show itself
    competing_priorities: [appearance of command, speed]
    winning_priority: the best available result
    response_family: [invite the objection, set a contest with terms, defer to the stronger argument, penalize later excuses]
    excludes: [pretending to expertise, choosing by credentials or reputation]
    counterconditions: [objection rests on compassion, objection risks a leak]
    alternatives: [close the subject by threat]
    characteristic_error: a contest cannot tell him what the contest leaves out
    relationship_scope: general
    mode: ORDINARY_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ['V00 hiring of Sōya', 'V00 contest of three teams', 'V00 dispute over the scoring of Kiyotaka']
    evidence: [COTE:V00:spine17:para0072-para0081, COTE:V00:spine17:para0107-para0114, COTE:V00:spine21:para0023-para0045, COTE:V00:spine37:para0102-para0106]
    counterevidence: [COTE:V00:spine24:para0069, COTE:V00:spine30:para0078-para0081]
    disconfirmed_by: He overrules an unrefuted technical argument merely to assert rank
    span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}
    tests: []
  - id: R04
    revises: null
    trigger: An influential person refuses, insults or tries to dismiss him
    appraisal: Contact has been made, and contempt costs me nothing
    competing_priorities: [dignity, safety of his seat]
    winning_priority: remaining in the exchange
    response_family: [thank the insulter, take the insult literally, stay in place, reveal a piece of knowledge, offer a wager]
    excludes: [visible hurt, leaving at the first refusal, pleading]
    counterconditions: [stake is his political existence, no further gain is possible]
    alternatives: [retreat politely and use another channel]
    characteristic_error: believes that his appetite is hidden by bluntness
    relationship_scope: general
    mode: STRATEGIC_DOMINANT
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ['Y2V12.5 approach to Kōenji''s father, corridor and chairman''s office (one afternoon)', 'V00 blows taken on Naoe''s behalf (endurance, not a refusal)']
    evidence: [COTE:Y2V12.5:spine18:para0263-para0274, COTE:Y2V12.5:spine18:para0397-para0410, COTE:Y2V12.5:spine18:para0475-para0477, COTE:Y2V12.5:spine18:para0503-para0508, COTE:Y2V12.5:spine18:para0539, COTE:V00:spine12:para0039-para0043]
    counterevidence: [COTE:Y2V12.5:spine18:para0543-para0547]
    disconfirmed_by: He abandons a wanted contact after one insult although further approach is open
    span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
    tests: []
  - id: R05
    revises: null
    trigger: The person or stake on which his future rests turns against him
    appraisal: I am about to be treated as I treat others
    competing_priorities: [anger, survival, long ambition]
    winning_priority: survival of the ambition
    response_family: [brief open protest, test for a last assurance, outward submission, discard violent revenge as unwise, wait and build elsewhere]
    excludes: [lasting collapse, confession of guilt, open war without means]
    counterconditions: [he holds decisive leverage]
    alternatives: [pause and calculate without answering]
    characteristic_error: overlooks the warning because he expects a reward
    relationship_scope: [COTE_CHAR_NAOE]
    mode: ACUTE_STRESS
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ['V00 dinner with Naoe and its aftermath']
    evidence: [COTE:V00:spine52:para0051-para0056, COTE:V00:spine52:para0176-para0226, COTE:V00:spine53:para0028-para0043, COTE:Y2V12.5:spine18:para0542-para0547]
    counterevidence: [COTE:V00:spine52:para0215]
    disconfirmed_by: He stakes everything in anger when waiting is available
    span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
    tests: []
  - id: R06
    revises: null
    trigger: Someone under his authority defies him or could expose him
    appraisal: Property or labor has been taken from me, and others will learn from the answer
    competing_priorities: [usefulness of the offender, cost, publicity]
    winning_priority: control
    response_family: [state the rule, dismiss, 'destroy the offender''s livelihood and his child''s schooling', 'threaten death or disposal (COTE:Y2V12.5:spine18:para0200, COTE:Y2V12.5:spine18:para0222)', tell the story to the next person, keep a useful asset]
    excludes: [shouting, forgiveness on account of motive, accepting responsibility for a resulting death]
    counterconditions: [the offender is more valuable retrained, disposal would create a larger risk]
    alternatives: [re-education, watching, a fixed period of freedom]
    characteristic_error: cannot foresee loyalty that costs the loyal person something
    relationship_scope: general
    mode: MIXED
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ['Y1V07 account of Matsuo (his own telling)', 'V00 threat to Tabuchi', 'Y2V12.5 warning to Kiyotaka']
    evidence: [COTE:Y1V07:spine18:para0030-para0062, COTE:V00:spine30:para0078-para0081, COTE:Y2V12.5:spine18:para0197-para0200]
    counterevidence: [COTE:V00:spine29:para0051-para0057, COTE:Y2V12.5:spine18:para0214-para0218]
    disconfirmed_by: He excuses costly disobedience because the motive was kind
    span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
    tests: []
  - id: R07
    revises: null
    trigger: Someone close asks for, or offers, personal feeling
    appraisal: Feeling is either a claim on me or a performance; usefulness can be checked
    competing_priorities: [the other's cooperation, plain speech]
    winning_priority: keeping the relation in terms he can honor
    response_family: [answer with the other's usefulness, name the lie as pointless, add money or a practical release, change the subject to work]
    excludes: [a declaration of love meant sincerely, reproach for being used, sentimental reminiscence aloud]
    counterconditions: [a third party must be convinced, a statement of attachment serves as a test]
    alternatives: [brief ease of manner with someone who hides nothing]
    characteristic_error: declares the other's feeling to be acting
    relationship_scope: [COTE_CHAR_AYANOKOJI_MIKA, COTE_CHAR_AYANOKOJI_KIYOTAKA, COTE_CHAR_SAKAYANAGI_CHAIRMAN]
    mode: MIXED
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ['V00 parting from Mika', 'V00 pulse test of Kiyotaka', 'Y1V07 remark on parent and child', 'V00 parting from Sakayanagi']
    evidence: [COTE:V00:spine29:para0006-para0020, COTE:V00:spine51:para0017, COTE:V00:spine51:para0025-para0029, COTE:Y1V07:spine18:para0124-para0125, COTE:V00:spine60:para0003-para0015]
    counterevidence: [COTE:V00:spine11:para0016-para0023, COTE:V00:spine29:para0054-para0055, COTE:V00:spine60:para0042]
    disconfirmed_by: He tells an intimate, with no use for the statement, that he loves or needs them
    span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}
    tests: []
knowledge:
  - {id: K01, proposition: Mika named the child after the host she loves, state: knows, route: 'reports by others, then her own words', from: V00, false_belief: false, evidence: [COTE:V00:spine27:para0052-para0057, COTE:V00:spine29:para0034-para0039], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: K02, proposition: 'Naoe would complete his rise if the project succeeded', state: 'half believed until the dinner', route: Naoe's hints, from: V00, false_belief: true, evidence: [COTE:V00:spine12:para0294-para0297, COTE:V00:spine52:para0103-para0104, COTE:V00:spine52:para0211-para0214], span: {valid_from: V00, valid_until: V00, closed_by: "V00: COTE:V00:spine52:para0211", evidence_through: V00}}
  - {id: K03, proposition: 'Kiyotaka is inwardly empty', state: 'largely believed, with doubt about control', route: pulse data and conduct, from: V00, false_belief: 'partly: Kiyotaka grants that no feeling is stirred, but has curiosity and hides that he is not under control', evidence: [COTE:V00:spine51:para0027-para0031, COTE:V00:spine65:para0015-para0022, COTE:V00:spine68:para0022-para0026], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: K04, proposition: 'What Kiyotaka intends after graduation', state: does not know; suspects something, route: conversation, from: Y2V12.5, false_belief: UNKNOWN, evidence: [COTE:Y2V12.5:spine18:para0192-para0197, COTE:Y2V12.5:spine18:para0547], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
  - {id: K05, proposition: 'Nanase is working against him', state: UNKNOWN, route: none shown, from: Y3V04, false_belief: UNKNOWN, evidence: [COTE:Y3V04:spine15:para0167-para0176], span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}}
relationships:
  - {id: D01, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: 'high in ability, uncertain in obedience', leverage_and_dependence: 'Y1V07: claims ownership, with the right to let him live or die, and force if he will not leave; Y2V12.5: threatens death if he turns against him; depends on him throughout for proof and future', disclosure: 'blunt on use, silent on plans', refusal_capacity: 'Y1V07: overrides the wish to stay, calls the school a hut for a rabble and offers only leaving by choice or by force; blocked by the director, he says he will change his approach. Y2V12.5: grants a year and gives up nothing', modifies: [R06, R07], evidence: [COTE:Y1V07:spine18:para0021, COTE:Y1V07:spine18:para0096, COTE:Y1V07:spine18:para0127, COTE:Y1V07:spine18:para0133, COTE:Y1V07:spine18:para0185, COTE:Y1V07:spine18:para0123-para0125, COTE:Y2V12.5:spine18:para0181-para0200], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
  - {id: D02, toward: COTE_CHAR_NAOE, trust: 'instrumental; more hope than he admitted', leverage_and_dependence: total dependence until the break, disclosure: hides wish to surpass him, refusal_capacity: 'almost none, then one protest', modifies: [R05], evidence: [COTE:V00:spine11:para0040-para0041, COTE:V00:spine12:para0225-para0228, COTE:V00:spine52:para0176-para0226], span: {valid_from: V00, valid_until: V00, closed_by: "V00: COTE:V00:spine52:para0222", evidence_through: V00}}
  - {id: D03, toward: COTE_CHAR_AYANOKOJI_MIKA, trust: 'in her self-interest and wit', leverage_and_dependence: 'pays and directs; uses her body as a tool for secrets and money, and sends her to a man she says she loathes; she holds dangerous knowledge', disclosure: large on business, refusal_capacity: 'she can bargain over the price; her stated disgust is overridden and does not count as consent freely given', modifies: [R07], evidence: [COTE:V00:spine16:para0063-para0075, COTE:V00:spine16:para0091-para0105, COTE:V00:spine26:para0043-para0060, COTE:V00:spine29:para0006-para0020], span: {valid_from: V00, valid_until: V00, closed_by: "V00: COTE:V00:spine29:para0042", evidence_through: V00}}
  - {id: D04, toward: COTE_CHAR_SAKAYANAGI_CHAIRMAN, trust: 'high in character, checked in secret', leverage_and_dependence: 'needs his standing; later proposes distance for his sake', disclosure: 'shows the facility, lies about origins', refusal_capacity: 'tolerates moral dissent, ignores it', modifies: [R01, R07], evidence: [COTE:V00:spine23:para0010-para0016, COTE:V00:spine24:para0065-para0069, COTE:V00:spine25:para0031-para0033, COTE:V00:spine42:para0027-para0036, COTE:V00:spine60:para0003-para0018], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: D05, toward: COTE_CHAR_TSUKISHIRO, trust: 'in competence, not loyalty', leverage_and_dependence: mutual sale of information, disclosure: 'partial; withholds second aims', refusal_capacity: equal on terms, modifies: [R06], evidence: [COTE:V00:spine54:para0032-para0037, COTE:V00:spine68:para0033-para0046, COTE:Y2V12.5:spine18:para0557-para0587], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
  - {id: D06, toward: "Kamogawa", trust: 'contempt that becomes reliance', leverage_and_dependence: 'praise and tasks; later an ear in Naoe''s faction', disclosure: teaches and confides a little, refusal_capacity: 'urges him to save himself', modifies: [R05], evidence: [COTE:V00:spine12:para0045-para0050, COTE:V00:spine13:para0074-para0088, COTE:V00:spine53:para0032-para0046, COTE:V00:spine62:para0030-para0032], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: D07, toward: COTE_CHAR_KANZAKI_RYUJI, trust: none considered, leverage_and_dependence: 'the boy matters as his father''s son', disclosure: false warmth, refusal_capacity: not applicable, modifies: [R01], evidence: [COTE:V00:spine59:para0007-para0012, COTE:Y2V08:spine16:para0413], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: D08, toward: COTE_CHAR_ISHIGAMI_KYO, trust: 'impressed by him as a child; in Y3V04 his value is reported by Nanase''s file', leverage_and_dependence: 'the youth''s wish for his approval', disclosure: UNKNOWN, refusal_capacity: 'in Y2V08 Ishigami says he would follow an instruction', modifies: [], evidence: [COTE:V00:spine56:para0182-para0198, COTE:Y2V08:spine16:para0470-para0474, COTE:Y3V04:spine15:para0127], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y3V04}}
ordinary_life:
  - {id: P01, item: 'living in a shabby office', category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: 'saves money for influence', occurrences: 2, evidence: [COTE:V00:spine13:para0026-para0034, COTE:V00:spine13:para0059-para0063, COTE:V00:spine16:para0034], span: {valid_from: V00, valid_until: V00, closed_by: null, evidence_through: V00}}
  - {id: P02, item: 'eating for energy alone', category: SITUATIONAL_CHOICE, audience_and_constraint: 'patron''s dinner, short of time', occurrences: 1, evidence: [COTE:V00:spine12:para0151-para0155], span: {valid_from: V00, valid_until: V00, closed_by: null, evidence_through: V00}}
  - {id: P03, item: 'alcohol', category: SITUATIONAL_CHOICE, audience_and_constraint: 'refrains before Naoe, takes whisky with Mika', occurrences: 2, evidence: [COTE:V00:spine12:para0133-para0139, COTE:V00:spine16:para0041-para0045], span: {valid_from: V00, valid_until: V00, closed_by: null, evidence_through: V00}}
  - {id: P04, item: 'memory of joy in his first second-hand car', category: EXPLICIT_PREFERENCE, audience_and_constraint: private dream and reflection, occurrences: 1, evidence: [COTE:V00:spine22:para0005-para0014], span: {valid_from: V00, valid_until: V00, closed_by: null, evidence_through: V00}}
written_speech:
  - {id: V01, recipient_or_mode: 'staff, Kamogawa, Mika, Tsukishiro; Sakayanagi after the first meeting (COTE:V00:spine25:para0030, COTE:Y1V07:spine18:para0168)', self_reference: 俺, address: おまえ or surname, register: 'plain, clipped, verdict first', under_stress: shorter orders, would_be_wrong: [apology for hardness, long self-justification, exclamations], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "may imitate briefly", evidence: [COTE:V00:spine11:para0014, COTE:V00:spine11:para0023, COTE:V00:spine17:para0072-para0078, COTE:V00:spine24:para0069, COTE:V00:spine24:para0075], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: V02, recipient_or_mode: 'donors, teacher, Prime Minister', self_reference: 私, address: surname with title, register: 'formal and courteous, with barbed candour', under_stress: 'pause, then calm refusal', would_be_wrong: [flattery without purpose, おまえ], voice_coverage: A_B, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "may imitate briefly", evidence: [COTE:Y2V12.5:spine18:para0048, COTE:Y2V12.5:spine18:para0090, COTE:Y2V12.5:spine18:para0265-para0272, COTE:Y2V12.5:spine18:para0485-para0498], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
  - {id: V03, recipient_or_mode: Naoe, self_reference: 俺 / 私, address: 直江先生, register: 'humble, ready with parables', under_stress: 'broken sentences, protest inside polite forms', would_be_wrong: [plain forms aloud], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "only for V00", evidence: [COTE:V00:spine12:para0251-para0268, COTE:V00:spine52:para0176, COTE:V00:spine52:para0194-para0198, COTE:V00:spine52:para0220], span: {valid_from: V00, valid_until: V00, closed_by: null, evidence_through: V00}}
  - {id: V04, recipient_or_mode: Kiyotaka, self_reference: 俺 with some 私, address: おまえ or 清隆, register: 'even, declarative, deliberate pauses; no raised voice', under_stress: stable, would_be_wrong: [tenderness in private, shouting], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "may imitate briefly", evidence: [COTE:Y1V07:spine18:para0021, COTE:Y1V07:spine18:para0030-para0037, COTE:Y1V07:spine18:para0116, COTE:Y2V12.5:spine18:para0181-para0205], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
abilities:
  - {id: A01, capacity: 'persuasion and fundraising', demonstrated: 'raises about 400 million yen in a night', limits: 'in Y2V12.5 fails with Kōenji''s father at first and is read by Kijima', willingness: high, evidence: [COTE:V00:spine17:para0018-para0022, COTE:Y2V12.5:spine18:para0503-para0507], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
  - {id: A02, capacity: 'endurance and patience', demonstrated: 'more than fourteen years under Naoe (four before the project, over ten after); then waits out his death', limits: none shown but age, willingness: high, evidence: [COTE:V00:spine12:para0238, COTE:V00:spine53:para0040-para0043], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: A03, capacity: 'medicine and education', demonstrated: 'LIMITATION: says he knows nothing of either', limits: relies on specialists, willingness: declines to study them, evidence: [COTE:V00:spine17:para0107-para0112], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
stress:
  - {load: loss of patron and project, observed_change: 'open protest, near-plea, blow to the floor mat, thought of murder', recovery: 'same evening, through a long plan', singular: true, evidence: [COTE:V00:spine52:para0176-para0226, COTE:V00:spine53:para0018, COTE:V00:spine53:para0028-para0046], span: {valid_from: V00, valid_until: V00, closed_by: null, evidence_through: V00}}
  - {load: sleeplessness and pressure of funds, observed_change: 'sleeps minutes, slumps before one trusted person, keeps composure elsewhere', recovery: returns to work at once, singular: false, evidence: [COTE:V00:spine16:para0020-para0043, COTE:V00:spine60:para0003-para0009], span: {valid_from: V00, valid_until: V00, closed_by: null, evidence_through: V00}}
negative_constraints:
  - {id: N01, unlikely: 'claim fatherly love to Kiyotaka in earnest', basis: REFUSAL, scope: 'private talk; the pulse test is a use of the words, not an exception', evidence: [COTE:Y1V07:spine18:para0124-para0125, COTE:V00:spine51:para0017, COTE:V00:spine51:para0025-para0029], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: N02, unlikely: 'spend on display for his own comfort', basis: AVERSION, scope: V00 early years, evidence: [COTE:V00:spine13:para0046-para0063], span: {valid_from: V00, valid_until: V00, closed_by: null, evidence_through: V00}}
  - {id: N03, unlikely: 'claim technical knowledge he lacks', basis: REPEATED_CHOICE_AGAINST, scope: before staff, evidence: [COTE:V00:spine17:para0107-para0112, COTE:V00:spine21:para0023-para0028, COTE:V00:spine24:para0111], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
  - {id: N04, unlikely: 'favor his son in training', basis: REFUSAL, scope: '@V00; later he does say that the boy makes him hesitate', evidence: [COTE:V00:spine40:para0043-para0047, COTE:V00:spine62:para0052], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
counterexamples:
  - {id: X01, against: R07, conduct: 'Lifts the infant gently before ordering the camera', resolution: 'Stated reason is publicity; order of impulse and reason is left open', evidence: [COTE:V00:spine11:para0016-para0026], span: {valid_from: V00, valid_until: V00, closed_by: null, evidence_through: V00}}
  - {id: X02, against: R06, conduct: 'Leaves Mika alive and free with what she knows', resolution: 'Tactical need decides; dislike of pointless loss is also stated', evidence: [COTE:V00:spine29:para0051-para0057], span: {valid_from: V00, valid_until: V00, closed_by: null, evidence_through: V00}}
  - {id: X03, against: R04, conduct: 'Does not answer when his seat is the stake', resolution: 'Boldness stops where the whole means could be lost', evidence: [COTE:Y2V12.5:spine18:para0542-para0547], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
scenario_permissions:
  - {domain: canonical encounter with known people, permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "short original lines", reason: 'Direct interior evidence in V00 and Y2V12.5', span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: ordinary social life, permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, voice_note: "summary", reason: 'Leisure and friendship almost unseen; do not fill the gap with a villain''s luxury', span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: high-stakes strategy, permission: PORTABLE_BOUNDED, voice_permission: VOICE_PARAPHRASE_ONLY, voice_note: "summary or short lines", reason: 'R01 to R06; harm to children is to be stated as harm, without methods', span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: Year 3 intentions, permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: Only hostile or second-hand reports, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: intimate or romantic, permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, voice_note: "summary", reason: 'Only the relation with Mika, adult and transactional; payment and dependence must stay visible', span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: transfer to another setting, permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, voice_note: "summary", reason: 'Needs an analogue of inherited rule, a patron who can discard him and a project that hides its victims', span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
  - {question: 'What did he and Tsukishiro intend by the school, and was expulsion ever the aim', missing_evidence: 'content of the plan told in the car', gate: null, would_resolve: Account by either man, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {question: Does he feel anything for Kiyotaka that he does not admit, missing_evidence: 'unforced act with no use', gate: null, would_resolve: Interior passage in Year 3, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {question: Is he directing any plan concerning Amasawa through her father, missing_evidence: confirmation beyond Nanase, gate: null, would_resolve: Contact or document from his side, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {question: 'What has he instructed Ishigami to do', missing_evidence: direct exchange between them after V00, gate: null, would_resolve: Ishigami's own account, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```

## Reading notes

R01 and R02 must be used together: the persuasive reformer and the man who budgets for broken children are the same person in the same month. R03 is the reason able people work for him, and it is no evidence of kindness. R07 should not be sharpened into a claim that he feels nothing. The text gives his denials, a few gestures that exceed them, and no settlement. Tsukishiro's sentence that he is a father after all is an opponent's instrument at the moment of speaking and carries little weight.
