---
title: "Yagami Takuya: operational model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_YAGAMI_TAKUYA
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Yagami Takuya: operational model

Use this model for Yagami as a student between April and November of Year 2. Every rule closes with his removal at the cultural festival. After that there is one report, from Ayanokoji Atsuomi, that he is being trained again, and later remarks by people who have not seen him. The Year 3 states exist to stop a user from carrying the student forward.

Two warnings. His performed identity and his disclosed self must be selected separately: before the cabin scene of Y2V04.5 no other student except Amasawa Ichika may be given knowledge of his origin. The unsigned White Room monologue (Y2V02) and the briefed student (Y2V01) are treated as probably his, and no rule depends on them.

In spans, `null` means open. `UNKNOWN` means untested.

```yaml
identity:
  character_id: COTE_CHAR_YAGAMI_TAKUYA
  names: {ja: 八神拓也, romanized: Yagami Takuya, aliases: [八神, 拓也, 八神くん]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_YAGAMI_TAKUYA_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded:
  - "Unsigned White Room student passages, admitted only as probable context: COTE:Y2V01:spine10:para0003–0050; COTE:Y2V02:spine10:para0001–0064"
  - "Illustrations and adaptations: not inspected"
  inspection_lanes: [TEXT]
  interior_access: "No signed first-person narration. Third-person narration states some intentions in Y2V04.5 spine16; otherwise others' focalization (Ayanokoji, Kushida, Horikita) and his own unreliable speech."
  analyst_exposure: Y3V05
envelope: {behavioral_breadth: robust, temporal_continuity: present, relationship_coverage: specific_deep, motive_access: direct, ordinary_life: trace, stress: robust, written_voice: B, negative_constraints: strong}
states:
- id: S-Y2A
  selector: "@Y2 (April to the island exam)"
  polity: "Year 2 first-year Class 1-B; no registered POLITY id"
  role: "Exemplary junior, inter-class broker, student council member; covert White Room operative nominally under Tsukishiro (disclosed in Y2V04.5)"
  self_conception: "Publicly a modest honor student. Privately someone who must beat Ayanokoji (disclosed in Y2V04.5)."
  dominant_tensions: ["Mission orders against the wish for a fair, recognized contest", "Concealment against the pleasure of leaving clues"]
  changes_from_prior: [{what: "Origin and covert acts", change_cause: REVEALED_NOT_NEW, evidence: [COTE:Y2V04.5:spine16:para0653–0748]}]
  span: {valid_from: Y2V01, valid_until: Y2V04, closed_by: "Y2V04: Tsukishiro's defeat on the island", evidence_through: Y2V04.5}
- id: S-Y2B
  selector: "@Y2 (cruise to the cultural festival)"
  polity: "Year 2 first-year Class 1-B; no registered POLITY id"
  role: "Council secretary and, by his own account in Y2V07, leader of 1-B; free of Tsukishiro's supervision"
  self_conception: "The one who chooses the time and terms of the match"
  dominant_tensions: ["Approaching the match against having it finished"]
  changes_from_prior:
  - {what: "Less need for indirect methods once Tsukishiro has left", change_cause: CONTEXT, evidence: [COTE:Y2V04.5:spine16:para0695]}
  - {what: "In April seemed to Ayanokoji to have no intention of leading; in Y2V07 calls himself the leader of 1-B", change_cause: ROLE, evidence: [COTE:Y2V01:spine15:para0286, COTE:Y2V07:spine14:para0496]}
  span: {valid_from: Y2V04.5, valid_until: Y2V07, closed_by: "Y2V07: Removed by five White Room-connected adults", evidence_through: Y2V07}
- id: S-Y2C
  selector: "@Y2 (after removal)"
  polity: "None; outside the school"
  role: "From Y2V12.5: reported subject of renewed training"
  self_conception: UNKNOWN
  dominant_tensions: [UNKNOWN]
  changes_from_prior: [{what: "Expelled and returned; Atsuomi says he is being re-educated to remove excess emotion", change_cause: ROLE, evidence: [COTE:Y2V12.5:spine18:para0211–0218]}]
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "None known"
  role: "Absent; compared by Amasawa with Ishigami Kyo as another who wants the teacher's approval"
  self_conception: UNKNOWN
  dominant_tensions: [UNKNOWN]
  changes_from_prior: []
  span: {valid_from: Y3V04, valid_until: Y3V04, closed_by: null, evidence_through: Y3V04}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "None known"
  role: "Absent; named only as 拓也 in Amasawa's monologue"
  self_conception: UNKNOWN
  dominant_tensions: [UNKNOWN]
  changes_from_prior: [{what: "Amasawa now doubts that his goals were freely chosen", change_cause: RELATIONSHIP_SPECIFIC_EXPRESSION, evidence: [COTE:Y3V05:spine11:para0026–0033]}]
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
history:
- {id: H01, event: "Raised in the White Room in Amasawa's cohort", occurred: "before Y2V01", disclosed: "Y2V04.5 to readers", known_to_character: "always", evidence: [COTE:Y2V04.5:spine16:para0666–0670, COTE:Y2V04.5:spine16:para0703], span: {valid_from: UNKNOWN, valid_until: null, closed_by: null, evidence_through: Y2V04.5}}
- {id: H02, event: "Invents an acquaintance with Kushida as a test of her", occurred: Y2V01, disclosed: "Y2V05 to Kushida and readers; Y3V02 to Horikita and Ibuki", known_to_character: Y2V01, evidence: [COTE:Y2V01:spine13:para0465–0478, COTE:Y2V05:spine12:para0615–0623, COTE:Y3V02:spine14:para0670–0676], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V02}}
- {id: H03, event: "Causes Hatano of 1-C to be expelled and exploits the class's fear of losing another", occurred: "between Y2V01 and Y2V02", disclosed: "Y2V04.5 to readers; Tsubaki learns by Y2V07", known_to_character: "from the act", evidence: [COTE:Y2V04.5:spine16:para0708–0709, COTE:Y2V07:spine18:para0295], span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V07}}
- {id: H04, event: "Injures Komiya and Kinoshita on the island; admission is implicit, mechanics unknown", occurred: Y2V03, disclosed: Y2V07, known_to_character: "from the act", evidence: [COTE:Y2V03:spine17:para0254, COTE:Y2V07:spine17:para0363, COTE:Y2V07:spine17:para0426], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V07}}
- {id: H05, event: "Directs Kushida and Kurachi on the island and plants an unsigned note for Horikita naming noon, K.A., expulsion and I2", occurred: "Y2V03-Y2V04", disclosed: Y2V04.5, known_to_character: "from the act", evidence: [COTE:Y2V04:spine18:para0345–0346, COTE:Y2V04.5:spine16:para0679–0691], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V04.5}}
- {id: H06, event: "Opens a planted letter, solves its anagram, is accused before witnesses, turns violent and is taken away", occurred: Y2V07, disclosed: Y2V07, known_to_character: "he recognizes the trap only as it closes", evidence: [COTE:Y2V07:spine18:para0209–0214, COTE:Y2V07:spine17:para0296–0468], span: {valid_from: Y2V07, valid_until: Y2V07, closed_by: "Y2V07: his removal", evidence_through: Y2V07}}
- {id: H07, event: "Reported by Atsuomi to be undergoing renewed education", occurred: "by Y2V12.5", disclosed: "Y2V12.5 to Kiyotaka and readers", known_to_character: "presumably; his view is unknown", evidence: [COTE:Y2V12.5:spine18:para0216–0218], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
motives:
- id: M01
  motive: "Beat Ayanokoji in a mutually acknowledged contest of ability"
  protected_interest: "Being first by his own ability; 'proof of superiority' is Amasawa's wording (COTE:Y3V05:spine11:para0029), and not his"
  basis: SELF_REPORT
  yields_to: ["Physical presence of White Room adults", "UNKNOWN after re-education"]
  span: {valid_from: Y2V04.5, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y3V05}
  evidence: [COTE:Y2V04.5:spine16:para0695, COTE:Y2V04.5:spine16:para0704, COTE:Y2V04.5:spine16:para0724, COTE:Y2V04.5:spine16:para0747]
- id: M02
  motive: "Be first in the eyes of the White Room teachers and return there"
  protected_interest: "The only home the narration gives him"
  basis: SELF_REPORT
  yields_to: [UNKNOWN]
  span: {valid_from: Y2V04.5, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y3V05}
  evidence: [COTE:Y2V04.5:spine16:para0703, COTE:Y2V07:spine17:para0416, COTE:Y2V07:spine17:para0449, COTE:Y3V05:spine11:para0029]
- id: M03
  motive: "Enjoy the game of testing people and nearly being found"
  protected_interest: "Pleasure and a feeling of authorship"
  basis: ENACTED
  yields_to: [M01]
  span: {valid_from: Y2V04.5, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V05}
  evidence: [COTE:Y2V04.5:spine16:para0690, COTE:Y2V04.5:spine16:para0715, COTE:Y2V05:spine12:para0626–0631]
- id: M04
  motive: "Avoid the finality of losing to Ayanokoji through repeated detours"
  protected_interest: "Not having to know his fear"
  basis: ATTRIBUTED_BY_OTHER
  yields_to: [UNKNOWN]
  span: {valid_from: Y2V01, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V08}
  evidence: [COTE:Y2V08:spine12:para0473–0476]
rules:
- id: R01
  revises: null
  trigger: "An intelligent person holds a secret, grief or grievance that bears on his plan"
  appraisal: "This person can be fitted to a function; learn whether they can improvise"
  competing_priorities: ["Quick coercion", "Durable, deniable use"]
  winning_priority: "Durable, deniable use"
  response_family: ["Shows courteous interest and competence", "Offers something the person already wants", "Tests them with a harmless-looking line", "Where no grievance exists, makes one: has Hatano expelled so that Utomiya will accept him as an ally (COTE:Y2V04.5:spine16:para0709)", "When they hesitate, coerces: holds Kushida by the shoulders so that she cannot break free and words a threat as a hypothesis (COTE:Y2V05:spine12:para0637–0649)"]
  excludes: ["Opening with a naked demand", "Admitting the function to the person while they are still useful, except as a reward for passing"]
  counterconditions: ["The person holds equal leverage over him", "The person already reads him accurately, as Tsubaki does"]
  alternatives: ["Ordinary politeness serving a cover", "Boredom relieved by experiment"]
  characteristic_error: "Assumes the piece will not become a player"
  relationship_scope: [COTE_CHAR_KUSHIDA_KIKYO, COTE_CHAR_UTOMIYA_RIKU, COTE_CHAR_TSUBAKI_SAKURAKO, COTE_CHAR_HORIKITA_SUZUNE]
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Kushida, April and September", "Utomiya through Hatano's expulsion and Hosen", "Horikita through the note and minutes"]
  evidence: [COTE:Y2V01:spine13:para0465–0513, COTE:Y2V05:spine12:para0604–0656, COTE:Y2V04.5:spine16:para0709, COTE:Y2V07:spine13:para0264–0287]
  counterevidence: [COTE:Y2V03:spine19:para0119–0164]
  disconfirmed_by: "He habitually drops useful people unprompted, or confides real plans to one without testing them"
  span: {valid_from: Y2V01, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}
  tests: []
- id: R02
  revises: null
  trigger: "A route to Ayanokoji's defeat depends on someone else's rigged advantage"
  appraisal: "That result would prove nothing about me"
  competing_priorities: ["Complete the assigned mission", "Win a real contest"]
  winning_priority: "Win a real contest"
  response_family: ["Outward compliance", "Delay and preparatory schemes", "Leaking enough to create an equal opponent"]
  excludes: ["Quietly taking credit for Tsukishiro's force", "Reporting Ayanokoji anonymously and being satisfied"]
  counterconditions: ["He believes no contest will ever be granted, as in R05", "Direct orders from adults he fears"]
  alternatives: ["He stalled only to avoid Tsukishiro's interference", "He feared the contest (M04)", "The note was merely a handwriting clue"]
  characteristic_error: "Assumes the other party wants the same match"
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA, COTE_CHAR_TSUKISHIRO]
  mode: STRATEGIC_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Stated refusal and stalling under Tsukishiro (one conversation, confirmed by the narration)", "Note directing Horikita toward I2: its effect fits, but he explains it only as a clue staged to lead her to him"]
  evidence: [COTE:Y2V04.5:spine16:para0689–0691, COTE:Y2V04.5:spine16:para0695–0700, COTE:Y2V04.5:spine16:para0724, COTE:Y2V04:spine18:para0345–0346]
  counterevidence: [COTE:Y2V03:spine20:para0722–0745]
  disconfirmed_by: "Source shows him willingly accepting an expulsion produced wholly by adults or money as his victory"
  span: {valid_from: Y2V01, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V04.5}
  tests: []
- id: R03
  revises: null
  trigger: "Concealment is going well and a capable observer is close"
  appraisal: "The danger is under control and more amusing if they come nearer"
  competing_priorities: ["Security", "Being discovered on his own terms"]
  winning_priority: "Being discovered on his own terms"
  response_family: ["Leaves a traceable sign", "Displays the matching evidence with an innocent pretext", "Explains his cleverness to a safe listener"]
  excludes: ["Systematically removing every trace", "Confessing plainly to the investigator"]
  counterconditions: ["The observer can act before he is ready", "The listener might report him to someone who matters"]
  alternatives: ["Carelessness from arrogance", "He expected a long investigation useful for flushing out Ayanokoji's allies"]
  characteristic_error: "Counts each trace as his own move and overlooks their accumulation"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Unsigned note", "Opening the council minutes", "Telling Kushida how he tested her"]
  evidence: [COTE:Y2V04.5:spine16:para0687–0697, COTE:Y2V07:spine13:para0275–0287, COTE:Y2V05:spine12:para0615–0631, COTE:Y2V07:spine18:para0271–0275]
  counterevidence: [COTE:Y2V07:spine17:para0122–0180]
  disconfirmed_by: "Evidence that the note's script or the display of the minutes was accidental"
  span: {valid_from: Y2V04, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}
  tests: []
- id: R04
  revises: null
  trigger: "A partner or group hesitates or quarrels over terms he does not care about"
  appraisal: "Yielding here buys the arrangement I need"
  competing_priorities: ["Fairness or pride", "Keeping everyone in place"]
  winning_priority: "Keeping everyone in place"
  response_family: ["Concedes", "Gives up a reward", "Reframes the concession as loyalty to the group"]
  excludes: ["Haggling over points or status", "Taking public offense"]
  counterconditions: ["The concession would remove his access to Ayanokoji"]
  alternatives: ["Genuine belief in first-year unity as good tactics", "Cover as a selfless honor student"]
  characteristic_error: "Leaves observers wondering why he asks for so little"
  relationship_scope: [COTE_CHAR_HOSEN_KAZUOMI, COTE_CHAR_UTOMIYA_RIKU, COTE_CHAR_TSUBAKI_SAKURAKO, COTE_CHAR_KUSHIDA_KIKYO]
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Accepting Hosen's terms", "Renouncing the bounty share"]
  evidence: [COTE:Y2V02:spine14:para0163–0173, COTE:Y2V04:spine17:para0375]
  counterevidence: [COTE:Y2V07:spine14:para0488–0498, COTE:Y2V07:spine17:para0452]
  disconfirmed_by: "He repeatedly fights for minor resources or credit in ordinary dealings"
  span: {valid_from: Y2V02, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}
  tests: []
- id: R05
  revises: null
  trigger: "He understands that Ayanokoji has eliminated him without meeting him"
  appraisal: "I was not worth an opponent's presence, and I can no longer return as first"
  competing_priorities: ["Preserve cover", "Force the encounter at once"]
  winning_priority: "Force the encounter at once"
  response_family: ["Laughter and disbelief", "Loss of honorifics", "Violence at whoever blocks the way", "Appeal to the waiting teachers"]
  excludes: ["Cool legal defense", "Bargaining with students", "Accepting comfort from Amasawa"]
  counterconditions: ["White Room adults arrive", "Ayanokoji appears; response then is UNKNOWN"]
  alternatives: ["Rage at certain expulsion alone", "Fear of punishment at home expressed as attack"]
  characteristic_error: "Turns an unproved accusation into proof"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Council room, cultural festival"]
  evidence: [COTE:Y2V07:spine17:para0408–0460]
  counterevidence: []
  disconfirmed_by: "A later account showing the outburst was planned"
  span: {valid_from: Y2V07, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}
  tests: []
- id: R06
  revises: null
  trigger: "Adults of the White Room confront him in person"
  appraisal: "I have been found failing by the people whose judgment counts"
  competing_priorities: ["Reach Ayanokoji", "Obey"]
  winning_priority: "Obey"
  response_family: ["Trembling", "Broken questions", "Going without resistance"]
  excludes: ["Fighting them", "Appealing to the school for protection"]
  counterconditions: [UNKNOWN]
  alternatives: ["A calculation that resistance is useless", "Exhaustion after collapse"]
  characteristic_error: UNKNOWN
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Council room, arrival of five adults"]
  evidence: [COTE:Y2V07:spine17:para0462–0468]
  counterevidence: [COTE:Y2V04.5:spine16:para0698–0700]
  disconfirmed_by: "Any scene of open defiance toward White Room staff"
  span: {valid_from: Y2V07, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}
  tests: []
- id: R07
  revises: null
  trigger: "Amasawa obstructs him but does not fully join Ayanokoji"
  appraisal: "She is an inconvenience I could end; her neutrality is enough"
  competing_priorities: ["Eliminate a witness", "Leave her alone"]
  winning_priority: "Leave her alone while she watches"
  response_family: ["Private summons", "Seizes both her forearms so that she cannot free herself", "Tells her that he had meant to put her permanently out of action", "Releases her with a joke and good manners once he believes her neutral"]
  excludes: ["Performing the honor student for her", "Injuring her merely for past interference"]
  counterconditions: ["She physically blocks him while he is in R05", "She sides wholly with Ayanokoji"]
  alternatives: ["Residual attachment to a cohort sibling", "Reluctance to create a visible injury"]
  characteristic_error: "Takes neutrality for indifference; in Y2V07 she comes to stop him"
  relationship_scope: [COTE_CHAR_AMASAWA_ICHIKA]
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Cruise cabin"]
  evidence: [COTE:Y2V04.5:spine16:para0676–0748]
  counterevidence: [COTE:Y2V07:spine17:para0454–0460]
  disconfirmed_by: "Disclosure that he did injure her or arranged to after the cabin"
  span: {valid_from: Y2V04.5, valid_until: Y2V07, closed_by: "Y2V07: she opposes him in the council room", evidence_through: Y2V07}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokoji is a White Room product he has been told to remove", state: knows, route: "White Room and Tsukishiro; disclosed to the reader in Y2V04.5", from: "before Y2V01", false_belief: false, evidence: [COTE:Y2V04.5:spine16:para0676–0704, COTE:Y3V04:spine15:para0096], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V04}}
- {id: K02, proposition: "Details of Kushida's middle-school past", state: knows, route: "Information supplied through his own side, according to Ayanokoji's inference in Y2V08", from: Y2V01, false_belief: false, evidence: [COTE:Y2V05:spine12:para0621–0625, COTE:Y2V08:spine13:para0348], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y2V08}}
- {id: K03, proposition: "Ayanokoji will attend the council room and wants the confrontation", state: believes, route: "Anagram in the planted letter", from: Y2V07, false_belief: true, evidence: [COTE:Y2V07:spine17:para0299–0315, COTE:Y2V07:spine18:para0209], span: {valid_from: Y2V07, valid_until: Y2V07, closed_by: "Y2V07: Ryuen's party enters", evidence_through: Y2V07}}
- {id: K04, proposition: "The school's schedule of special events for the year", state: knows, route: "Briefing on entry, per Amasawa's 'we' in Y2V11", from: Y2V01, false_belief: false, evidence: [COTE:Y2V11:spine13:para0607–0609], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y2V11}}
- {id: K05, proposition: "Ayanokoji's private thought that he need not have been expelled had he put school first", state: UNKNOWN, route: "Unspoken narration after his removal; nobody in the story is told", from: UNKNOWN, false_belief: false, evidence: [COTE:Y2V08:spine12:para0418–0419], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}}
relationships:
- id: D01
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: "None; assumes distrust is returned"
  leverage_and_dependence: "Needs his acknowledgment (disclosed in Y2V04.5); holds little over him"
  disclosure: "False friendliness, real information about the bounty, planted clues"
  refusal_capacity: "Cannot leave the comparison alone while at school"
  modifies: ["R02 and R05 apply specifically to him", "Says he will not use violence against him; collapses in R05 (Y2V07)"]
  span: {valid_from: Y2V01, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}
  evidence: [COTE:Y2V02:spine14:para0389–0483, COTE:Y2V04.5:spine16:para0684–0704, COTE:Y2V04.5:spine16:para0747]
- id: D02
  toward: COTE_CHAR_AMASAWA_ICHIKA
  trust: "Limited, but he talks openly"
  leverage_and_dependence: "Physically stronger; she knows his identity"
  disclosure: "The highest shown to anyone"
  refusal_capacity: "Refuses her advice to go home and her final appeal"
  modifies: ["R07", "No honor-student performance"]
  span: {valid_from: Y2V04.5, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}
  evidence: [COTE:Y2V04.5:spine16:para0659–0748, COTE:Y2V07:spine17:para0444–0460]
- id: D03
  toward: COTE_CHAR_KUSHIDA_KIKYO
  trust: "In her skill only"
  leverage_and_dependence: "Knows her past; from Y2V07 she can expose him too"
  disclosure: "In Y2V05 admits the invented history and calls himself a special guest"
  refusal_capacity: "In Y2V07 accepts her ending it, without giving up the information"
  modifies: ["R01 in its fullest form"]
  span: {valid_from: Y2V01, valid_until: Y2V07, closed_by: "Y2V07: she ends the arrangement", evidence_through: Y2V07}
  evidence: [COTE:Y2V05:spine12:para0604–0656, COTE:Y2V07:spine14:para0443–0498]
- id: D04
  toward: COTE_CHAR_TSUKISHIRO
  trust: "None shown"
  leverage_and_dependence: "Operational superior and obstacle (disclosed in Y2V04.5)"
  disclosure: "Hides his aim behind compliance"
  refusal_capacity: "Passive evasion"
  modifies: ["R02: comply in form, stall in substance"]
  span: {valid_from: Y2V01, valid_until: Y2V04.5, closed_by: "Y2V04.5: Tsukishiro dismissed", evidence_through: Y2V04.5}
  evidence: [COTE:Y2V04.5:spine16:para0695–0700]
- id: D05
  toward: COTE_CHAR_TSUBAKI_SAKURAKO
  trust: "Wary"
  leverage_and_dependence: "Mutual use; she anticipates him"
  disclosure: "Under pressure yields Kushida's secret; whether staged is open"
  refusal_capacity: "Low in the beach scene as narrated"
  modifies: ["R01 is weaker because she reads him"]
  span: {valid_from: Y2V03, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V04}
  evidence: [COTE:Y2V03:spine19:para0119–0164, COTE:Y2V04:spine17:para0328–0376]
- id: D06
  toward: COTE_CHAR_HORIKITA_SUZUNE
  trust: "Treats her as a capable investigator and colleague; from Y2V04.5: she for her part thinks him able and dependable, and up to Y2V06 shows no suspicion of him"
  leverage_and_dependence: "Uses her search as a route to exposure"
  disclosure: "Y2V06: friendly talk and praise at the sports festival, with no hint of the note; Y2V07: gradual handwriting clues"
  refusal_capacity: UNKNOWN
  modifies: ["R03 takes her as its audience"]
  span: {valid_from: Y2V04, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}
  evidence: [COTE:Y2V04.5:spine15:para0628–0630, COTE:Y2V04.5:spine16:para0687–0691, COTE:Y2V06:spine16:para0098–0113, COTE:Y2V07:spine13:para0248–0298]
ordinary_life:
- {id: P01, item: "Offers and serves black tea", category: SITUATIONAL_CHOICE, audience_and_constraint: "Both occasions are with people he is working on; private taste unproved", occurrences: ["Invitation to Ayanokoji", "Meeting with Kushida"], evidence: [COTE:Y2V02:spine14:para0340, COTE:Y2V05:spine12:para0624], span: {valid_from: Y2V02, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V05}}
- {id: P02, item: "Says he does not dislike training his body", category: UNKNOWN, audience_and_constraint: "Said while deflecting suspicion", occurrences: ["Council room"], evidence: [COTE:Y2V07:spine17:para0177], span: {valid_from: Y2V07, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}}
- {id: P03, item: "Talks at length when in a good mood", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "With Amasawa; the narration calls it habitual", occurrences: ["Cabin, narrated as habitual"], evidence: [COTE:Y2V04.5:spine16:para0713–0716], span: {valid_from: Y2V04.5, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V04.5}}
- {id: P04, item: "Food, friendships without use, hobbies, rest", category: UNKNOWN, audience_and_constraint: "No unguarded ordinary scene", occurrences: [], evidence: [], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
written_speech:
- {id: V01, recipient_or_mode: "Seniors, teachers, formal meetings", self_reference: 僕, address: "surname with 先輩, 先生, or 生徒会長", register: "です・ます, tidy reasons, mild offers", under_stress: "Stays polite; reproach remains light", would_be_wrong: ["オレ or 俺", "Boasting of ability"], voice_coverage: B, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: [COTE:Y2V01:spine13:para0465–0488, COTE:Y2V02:spine14:para0382–0384, COTE:Y2V06:spine16:para0098–0112, COTE:Y2V07:spine17:para0177–0200], span: {valid_from: Y2V01, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}}
- {id: V02, recipient_or_mode: "First-year peers", self_reference: 僕, address: "surname with くん or さん", register: "Mixes plain だよ with です・ます, more formal as mediator", under_stress: "Soft appeals to unity", would_be_wrong: ["Rough commands"], voice_coverage: B, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: [COTE:Y2V02:spine14:para0015–0023, COTE:Y2V02:spine14:para0167–0187], span: {valid_from: Y2V02, valid_until: Y2V04, closed_by: null, evidence_through: Y2V02}}
- {id: V03, recipient_or_mode: "Amasawa in private", self_reference: 僕, address: "一夏 or 君; Ayanokoji alternately with and without 先輩", register: "Calm plain style, condescending, talkative, delayed なんてね", under_stress: "Not shown before the festival", would_be_wrong: ["Constant snarling", "Honor-student deference"], voice_coverage: B, voice_permission: VOICE_REGISTER_ONLY, evidence: [COTE:Y2V04.5:spine16:para0658–0748], span: {valid_from: Y2V04.5, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V04.5}}
- {id: V04, recipient_or_mode: "Collapse", self_reference: 僕, address: "おまえ, アイツ, bare surnames", register: "Short threats, repetition, childish absolutes", under_stress: "This is the stressed form", would_be_wrong: ["Switching to 俺", "Using this as his private default"], voice_coverage: C, voice_permission: VOICE_REGISTER_ONLY, evidence: [COTE:Y2V07:spine17:para0410–0460], span: {valid_from: Y2V07, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}}
abilities:
- {id: A01, capacity: "Academic and strategic inference", demonstrated: true, limits: "Reasons well from a false premise without questioning it", willingness: "High, enjoys showing it", evidence: [COTE:Y2V05:spine12:para0604–0611, COTE:Y2V07:spine18:para0209–0214], span: {valid_from: Y2V01, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}}
- {id: A02, capacity: "Sustained social performance", demonstrated: true, limits: "Fails in Y2V07 when recognition by Ayanokoji is denied; Tsubaki sees through it in Y2V03", willingness: "High", evidence: [COTE:Y2V01:spine13:para0465–0488, COTE:Y2V02:spine14:para0486–0490, COTE:Y2V03:spine19:para0119–0125], span: {valid_from: Y2V01, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}}
- {id: A03, capacity: "Close combat far above his official rating", demonstrated: true, limits: "Never matched against Ayanokoji", willingness: "Claims in Y2V04.5 to use only necessary violence; this did not protect Komiya and Kinoshita (Y2V03, disclosed in Y2V07) or Mashima (Y2V07)", evidence: [COTE:Y2V04.5:spine16:para0719–0732, COTE:Y2V07:spine17:para0419–0442, COTE:Y2V02:spine14:para0020], span: {valid_from: Y2V03, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}}
- {id: A04, capacity: "Highly polished handwriting", demonstrated: true, limits: "Identifying trace", willingness: "Displays it", evidence: [COTE:Y2V02:spine14:para0377, COTE:Y2V07:spine13:para0278–0287, COTE:Y2V07:spine18:para0214], span: {valid_from: Y2V02, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}}
stress:
- {load: "Accused and restrained by Ibuki and Horikita", observed_change: "Calm denial, covers for Horikita", recovery: "Immediate", singular: true, evidence: [COTE:Y2V07:spine17:para0170–0200], span: {valid_from: Y2V07, valid_until: Y2V07, closed_by: null, evidence_through: Y2V07}}
- {load: "Read and threatened by Tsubaki and Utomiya", observed_change: "Smile stiffens, averted eyes, stammering, disclosure", recovery: "Next day functional and directing Kushida; degree of staging unknown", singular: true, evidence: [COTE:Y2V03:spine19:para0122–0164, COTE:Y2V03:spine20:para0655–0675], span: {valid_from: Y2V03, valid_until: Y2V03, closed_by: null, evidence_through: Y2V03}}
- {load: "Eliminated without a match", observed_change: "Total collapse of register and restraint", recovery: "None shown; fear and compliance before adults", singular: true, evidence: [COTE:Y2V07:spine17:para0408–0468], span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y2V07}}
negative_constraints:
- {id: N01, unlikely: "Being satisfied by an anonymous or rigged victory over Ayanokoji", basis: REFUSAL, scope: "Student period", evidence: [COTE:Y2V04.5:spine16:para0695, COTE:Y2V04.5:spine16:para0724], span: {valid_from: Y2V04.5, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V04.5}}
- {id: N02, unlikely: "Planned physical assault on Ayanokoji as his winning method", basis: REFUSAL, scope: "Before R05 only", evidence: [COTE:Y2V04.5:spine16:para0725–0726, COTE:Y2V04.5:spine16:para0747], span: {valid_from: Y2V04.5, valid_until: Y2V07, closed_by: "Y2V07: R05", evidence_through: Y2V04.5}}
- {id: N03, unlikely: "Choosing to leave the White Room for ordinary school life", basis: REFUSAL, scope: "As shown to Amasawa; no such offer was ever made to him directly", evidence: [COTE:Y2V04.5:spine16:para0703–0704, COTE:Y2V07:spine17:para0416], span: {valid_from: Y2V04.5, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y2V07}}
- {id: N04, unlikely: "Uttering an explicit rule-breaking threat when a hypothetical one will serve", basis: REPEATED_CHOICE_AGAINST, scope: "Controlled dealings with students", evidence: [COTE:Y2V05:spine12:para0647–0649, COTE:Y2V07:spine14:para0488–0494], span: {valid_from: Y2V05, valid_until: Y2V07, closed_by: "Y2V07: R05", evidence_through: Y2V07}}
counterexamples:
- {id: X01, against: R02, conduct: "Plans to film Nanase's attack so as to threaten Ayanokoji with footage", resolution: "Treated by him as gathering a card and learning about his opponent; it remains a real tension with fair play", evidence: [COTE:Y2V03:spine20:para0722–0745, COTE:Y2V04.5:spine16:para0681–0684], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V04.5}}
- {id: X04, against: "R01, N04", conduct: "Kushida reports in Year 3 that he demanded cooperation in return for not exposing her past; at their parting in Y2V07 he raises exposure and asks her to obey", resolution: "Second-hand summary for the first, close to an explicit threat for the second; veiled pressure is his preference and not a fixed limit", evidence: [COTE:Y3V02:spine14:para0676, COTE:Y2V07:spine14:para0488–0490], span: {valid_from: Y2V01, valid_until: Y2V07, closed_by: "Y2V07: removal", evidence_through: Y3V02}}
- {id: X02, against: R01, conduct: "Tsubaki compels him and foresees his plans", resolution: "Narrated as real pressure; possible staging is unproved", evidence: [COTE:Y2V03:spine19:para0119–0164, COTE:Y2V04:spine17:para0335–0376], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V04}}
- {id: X03, against: N02, conduct: "Resolves to kill Ayanokoji with his own hands", resolution: "Occurs only after the contest has been denied", evidence: [COTE:Y2V07:spine17:para0416], span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y2V07}}
scenario_permissions:
- {domain: "canonical encounter, April to November of Year 2", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Dense evidence; choose performed or disclosed self and fix who knows what", span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "ordinary social", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Only the performed junior is shown; leisure without purpose is unknown", span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "high-stakes strategy", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: "R01-R05, limited to school settings and to the period before removal", span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "open duel accepted by Ayanokoji", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Never depicted; dread and joy are both plausible", span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "after re-education or return in Year 3", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "One second-hand report", span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "The Kushida crush was performed; no actual attachment is depicted; student cast", span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Keep the assigned rival, the wish for a witnessed match and the overlooked bystanders; school mechanics do not transfer", span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
- {question: "What is his present condition, allegiance and emotional life?", missing_evidence: "No scene after Y2V07", gate: Y2H-012, would_resolve: "A Year 3 appearance or independent report", span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Did he write the unsigned White Room monologue, and was he the student Tsukishiro briefed?", missing_evidence: "Neither passage names the speaker", gate: Y1H-036, would_resolve: "Explicit identification", span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Was fear or arrogance the deeper cause of his detours?", missing_evidence: "Only Amasawa's and Ayanokoji's interpretations", gate: null, would_resolve: "Signed interior narration", span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "How exactly were Komiya and Kinoshita attacked, and what did Amasawa do?", missing_evidence: "Implicit admission, watch data, prompted testimony", gate: null, would_resolve: "A direct account", span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "How much of his surrender to Tsubaki and Utomiya was staged?", missing_evidence: "Narration presents helplessness; a boast in Y2V04.5 suggests design", gate: null, would_resolve: "His or the narrator's explicit account", span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```

## Using the model

R01, R03 and R04 describe the ordinary run of him; R02 gives them direction. R05 and R06 are single events, and neither should be used as his private default. The most common error will be to let him sneer when he should be helpful. The second is to forget that, until Tsukishiro leaves, part of his delay has a plain practical reason.
