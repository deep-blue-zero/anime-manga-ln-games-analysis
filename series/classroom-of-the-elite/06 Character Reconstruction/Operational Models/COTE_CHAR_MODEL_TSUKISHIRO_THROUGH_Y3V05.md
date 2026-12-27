---
title: "Tsukishiro: operational model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_TSUKISHIRO
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Tsukishiro: operational model

This model describes how Tsukishiro (月城常成) carries out a commission. It is strongest for his months as acting director, supported by the earlier Volume 0 scenes. It does not say what the commission was finally for. Any use that needs him to have a secret purpose, protective or hostile, must abstain or state its assumption.

Keep three things apart when applying it: what the office lets him do, what he says he was told to do, and what he adds unasked. Volume 0 events happened before Year 1 but were read between Year 2 Volumes 8 and 9; knowledge of them belongs to the reader and to Atsuomi's circle, and is not shown reaching the students.

In spans, `null` means open. `UNKNOWN` means untested.

```yaml
identity:
  character_id: COTE_CHAR_TSUKISHIRO
  names: {ja: 月城常成, romanized: "Tsukishiro Tokinari (reading from the official Year 2 guidebook, page 105)", aliases: [月城, 月城理事代行, 月城理事長代行, 月城理事長代理, 何でも屋]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_TSUKISHIRO_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded:
  - "Unnamed outside source mentioned by Nanase, not identified with him: COTE:Y3V05:spine14:para0261–0264"
  - "Illustrations and adaptations: not inspected"
  inspection_lanes: [TEXT]
  interior_access: "Outside only, apart from brief third-person narration in Y1V11 spine12, Y2V01 spine10 and Y2V03 spine21"
  analyst_exposure: Y3V05
envelope: {behavioral_breadth: robust, temporal_continuity: robust, relationship_coverage: specific_deep, motive_access: role_inferred, ordinary_life: trace, stress: present, written_voice: C, negative_constraints: strong}
states:
- id: S-V00
  selector: "V00 (retrospective; before @Y1)"
  polity: "None; works across the Citizens' and Peace parties"
  role: "Fixer for Naoe, then information partner and contractor to Ayanokoji Atsuomi"
  self_conception: "Independent professional who chooses his clients"
  dominant_tensions: ["Serving a patron against keeping every side open"]
  changes_from_prior: [{what: "Long history with the White Room's founding", change_cause: REVEALED_NOT_NEW, evidence: [COTE:V00:spine12:para0401–0424, COTE:V00:spine19:para0024–0025]}]
  span: {valid_from: V00, valid_until: V00, closed_by: "Y1V10: Posting to the school, Y1V10", evidence_through: V00}
- id: S-Y1
  selector: "@Y1"
  polity: "School administration"
  role: "Incoming, then acting director"
  self_conception: "An adult doing a job; says he resents the time it takes"
  dominant_tensions: ["Performing a legitimate director against engineering an expulsion"]
  changes_from_prior: [{what: "Holds formal office over the target", change_cause: ROLE, evidence: [COTE:Y1V10:spine18:para0951, COTE:Y1V11:spine12:para0057]}]
  span: {valid_from: Y1V10, valid_until: Y1V11.5, closed_by: "Y1V11.5: Start of Year 2", evidence_through: Y1V11.5}
- id: S-Y2A
  selector: "@Y2 (April to the cruise)"
  polity: "School administration"
  role: "Acting director managing covert agents; expects to lose the post"
  self_conception: "A piece carrying out its instruction until the next post"
  dominant_tensions: ["Shrinking time against the need to avoid scandal", "Agents who do not obey"]
  changes_from_prior: [{what: "Suspects his superiors have plans they have not told him", change_cause: KNOWLEDGE, evidence: [COTE:Y2V01:spine19:para0126]}]
  span: {valid_from: Y2V01, valid_until: Y2V04.5, closed_by: "Y2V04.5: Dismissed; Chairman Sakayanagi reinstated", evidence_through: Y2V04.5}
- id: S-Y2B
  selector: "@Y2 (after dismissal)"
  polity: "None at the school"
  role: "From Y2V12.5: driver, investigator and political adviser beside Atsuomi"
  self_conception: UNKNOWN
  dominant_tensions: [UNKNOWN]
  changes_from_prior: [{what: "Lost school office, kept the client", change_cause: ROLE, evidence: [COTE:Y2V04.5:spine16:para0833, COTE:Y2V12.5:spine18:para0557–0578]}]
  span: {valid_from: Y2V04.5, valid_until: Y2V12.5, closed_by: null, evidence_through: Y2V12.5}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: UNKNOWN
  role: "Offstage; phone contact of Nanase in April (Y3V01), cited by her as a source in Y3V04"
  self_conception: UNKNOWN
  dominant_tensions: ["Apparent service to Atsuomi against contact with Nanase, who says in Y3V04 that she opposes Atsuomi"]
  changes_from_prior: [{what: "Origin of Nanase's recruitment and care for Eiichiro disclosed", change_cause: REVEALED_NOT_NEW, evidence: [COTE:Y3V02:spine11:para0003–0040]}]
  span: {valid_from: Y3V01, valid_until: Y3V04, closed_by: null, evidence_through: Y3V04}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: UNKNOWN
  role: "Neither present nor named"
  self_conception: UNKNOWN
  dominant_tensions: [UNKNOWN]
  changes_from_prior: []
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
history:
- {id: H01, event: "Introduced to Atsuomi by Naoe as a man who does anything", occurred: "when Atsuomi was about 31", disclosed: V00, known_to_character: "at the time", evidence: [COTE:V00:spine12:para0401–0424, COTE:V00:spine19:para0088], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
- {id: H02, event: "Interviews and accepts Atsuomi as client; supplies the researcher he needs", occurred: "V00 past", disclosed: V00, known_to_character: "at the time", evidence: [COTE:V00:spine19:para0072–0161], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
- {id: H03, event: "Prepares a background that will survive checking and accepts a future task about Kiyotaka", occurred: "about a year before Kiyotaka chooses the school", disclosed: V00, known_to_character: "at the time, but Atsuomi withholds his wider aim", evidence: [COTE:V00:spine68:para0032–0047], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
- {id: H04, event: "Assaults Sakayanagi Arisu and Kiyotaka in a corridor and delivers Atsuomi's demand", occurred: Y1V10, disclosed: Y1V10, known_to_character: "at the time", evidence: [COTE:Y1V10:spine18:para0947–0993], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}}
- {id: H05, event: "Alters the deciding chess instruction and reveals it to both players", occurred: Y1V11, disclosed: Y1V11, known_to_character: "at the time", evidence: [COTE:Y1V11:spine20:para0481–0531], span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11}}
- {id: H10, event: "Tells Kiyotaka in the shopping mall that one White Room student will enter with the new first-years to deal the final blow, laughs off the idea of sending four or five, and offers a game: if Kiyotaka names that student among the 160 newcomers before the end of April, he will withdraw. Says that Kiyotaka risks nothing by it, that an adult does not fear one failure, and that he would go on to the next job. Whether the offer is meant is left open", occurred: Y1V11.5, disclosed: Y1V11.5, known_to_character: "at the time", evidence: [COTE:Y1V11.5:spine16:para0470, COTE:Y1V11.5:spine16:para0484–0505], span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y1V11.5}}
- {id: H06, event: "Secures care for Matsuo Eiichiro and recruits Nanase through the promise of revenge", occurred: "before Y2V01", disclosed: "partly Y2V03; the hospital scene in Y3V02", known_to_character: "at the time", evidence: [COTE:Y2V03:spine21:para0228–0232, COTE:Y3V02:spine11:para0003–0040], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V02}}
- {id: H07, event: "Fails to seize Kiyotaka on the beach and concedes", occurred: Y2V04, disclosed: "Y2V04 to readers and those present", known_to_character: "at the time", evidence: [COTE:Y2V04:spine18:para0955–1278], span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04}}
- {id: H08, event: "Dismissed; returns once more with an offer and a left-handed handshake", occurred: Y2V04.5, disclosed: Y2V04.5, known_to_character: "at the time", evidence: [COTE:Y2V04.5:spine16:para0829–0896], span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V04.5}}
- {id: H09, event: "Drives Atsuomi, assesses Kijima and destroys a secretly obtained recording", occurred: Y2V12.5, disclosed: "Y2V12.5 to readers", known_to_character: "at the time", evidence: [COTE:Y2V12.5:spine18:para0556–0582], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
motives:
- id: M01
  motive: "Complete the commission he accepted"
  protected_interest: "Professional standing"
  basis: SELF_REPORT
  yields_to: ["Clear defeat", "Exposure costlier than failure"]
  span: {valid_from: Y1V10, valid_until: Y2V04.5, closed_by: "Y2V04.5: Dismissal", evidence_through: Y2V04}
  evidence: [COTE:Y1V10:spine18:para0971–0983, COTE:Y2V01:spine19:para0128, COTE:Y2V04:spine18:para1260]
- id: M02
  motive: "Remain able to work and rise in a world where Atsuomi is dangerous; said once to Kiyotaka, who doubts the frankness of that talk, and Tsukishiro will not say which of his statements is true (COTE:Y1V11.5:spine16:para0458–0472)"
  protected_interest: "Career and safety"
  basis: SELF_REPORT
  yields_to: [UNKNOWN]
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y1V11.5}
  evidence: [COTE:Y1V11.5:spine16:para0400]
- id: M03
  motive: "Keep ties on every side and bet early on people who may matter"
  protected_interest: "Independence from any one patron"
  basis: ENACTED
  yields_to: ["Judging a client incompetent, according to Atsuomi"]
  span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}
  evidence: [COTE:V00:spine12:para0417, COTE:V00:spine19:para0148–0151, COTE:V00:spine54:para0029–0037]
- id: M04
  motive: "Discover how far Kiyotaka can go"
  protected_interest: "Atsuomi's evaluation; his own curiosity is possible"
  basis: ATTRIBUTED_BY_OTHER
  yields_to: [UNKNOWN]
  span: {valid_from: V00, valid_until: Y2V04.5, closed_by: "Y2V04.5: End of the school post", evidence_through: Y3V04}
  evidence: [COTE:V00:spine68:para0042, COTE:Y2V12.5:spine18:para0211, COTE:Y3V04:spine15:para0107–0109]
rules:
- id: R01
  revises: null
  trigger: "A target or client can still say yes"
  appraisal: "A settlement is cheaper than force and tells me something about the person"
  competing_priorities: ["Speed", "A clean outcome"]
  winning_priority: "A clean outcome, while time remains"
  response_family: ["Polite proposal framed as the adult choice", "Threat inside the courtesy: his office, force standing ready, or a charge against Chabashira for meeting a pupil at night", "Small display of what he knows", "Odd one-sided offer or wager", "Unoffended acceptance of refusal"]
  excludes: ["Pleading", "Taking refusal as an insult"]
  counterconditions: ["First contact is meant to demonstrate force, as in the corridor", "The post is about to end"]
  alternatives: ["Offers are only taunts", "He is gathering reactions and does not expect agreement"]
  characteristic_error: "Speaks as if every attachment had a price"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Shopping mall offer", "Invitation to board the boat", "Final request on the ship"]
  evidence: [COTE:Y1V11.5:spine16:para0373–0410, COTE:Y1V11.5:spine16:para0484–0505, COTE:Y2V04:spine18:para0971, COTE:Y2V04.5:spine16:para0849–0878]
  counterevidence: [COTE:Y1V10:spine18:para0960–0985]
  disconfirmed_by: "Repeated resort to force where an offer was available and time was ample"
  span: {valid_from: Y1V11.5, valid_until: Y2V04.5, closed_by: "Y2V04.5: End of the school post", evidence_through: Y2V04.5}
  tests: []
- id: R02
  revises: null
  trigger: "He considers taking on a client or an agent"
  appraisal: "Know the history first; what drives this person matters more than polish"
  competing_priorities: ["Immediate fee", "Long-term return"]
  winning_priority: "Long-term return"
  response_family: ["Researches the past", "Meets in person", "Reveals a detail that proves knowledge", "Gives something first, and afterwards calls it a debt", "States the exchange openly but not all he knows", "With Nanase: turns grief at a sickbed into a wish for revenge and teaches her to hide lies among truths (COTE:Y3V02:spine11:para0010–0042)"]
  excludes: ["Relying on sentiment without research", "Pretending the help is charity"]
  counterconditions: ["An agent is chosen by someone above him"]
  alternatives: ["Naoe or Atsuomi had already chosen the person", "The interview is theatre to gain the upper hand"]
  characteristic_error: "Knows the wound and misjudges its force"
  relationship_scope: [COTE_CHAR_AYANOKOJI_ATSUOMI, COTE_CHAR_NANASE_TSUBASA]
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Interview of Atsuomi", "Hospital approach to Nanase"]
  evidence: [COTE:V00:spine19:para0081–0161, COTE:Y3V02:spine11:para0014–0040]
  counterevidence: [COTE:Y2V01:spine19:para0126]
  disconfirmed_by: "He commits to a chosen partner blind or out of affection alone"
  span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y3V02}
  tests: []
- id: R03
  revises: null
  trigger: "An outsider learns something damaging"
  appraisal: "Assume they heard everything; find what they protect"
  competing_priorities: ["Permanent silence", "Avoiding a second incident"]
  winning_priority: "Avoiding a second incident, if a threat seems sufficient"
  response_family: ["Restrains rougher subordinates", "Speaks gently at eye level", "Names violence against the witness, then says that he may not say so", "Threatens a third party the witness loves", "Points out how silence benefits them", "Lets them go"]
  excludes: ["Accepting a denial", "Unplanned violence", "Panic"]
  counterconditions: ["The witness is an opponent of his client in politics; the reporter's death (disclosed in V00) may belong here", "The decisive action is already under way"]
  alternatives: ["He was content for the warning to reach Ayanokoji", "Disappearance of a student would draw too much notice"]
  characteristic_error: "Treats loyalty to a group as stronger than love for one person"
  relationship_scope: [COTE_CHAR_ICHINOSE_HONAMI]
  mode: STRATEGIC_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Ichinose in the forest"]
  evidence: [COTE:Y2V03:spine21:para0133–0187, COTE:Y2V04:spine18:para0096–0113]
  counterevidence: [COTE:Y2V04:spine18:para1142–1158]
  disconfirmed_by: "Disclosure that he intended Ichinose to talk"
  span: {valid_from: Y2V03, valid_until: Y2V04, closed_by: "Y2V04: The beach", evidence_through: Y2V04}
  tests: []
- id: R04
  revises: null
  trigger: "Direct confrontation with a dangerous opponent"
  appraisal: "Winning by looking weak or unfair is still winning"
  competing_priorities: ["Dignity", "Result", "Keeping the target usable"]
  winning_priority: "Result, without ruining the target"
  response_family: ["Brings superior numbers", "Understates his own strength", "Accepts a blow to reach a hidden tool", "Keeps an escape or reserve ready", "Comments pleasantly throughout"]
  excludes: ["Fair duel for honor", "Boastful overcommitment", "Lethal weapons on a person he must deliver"]
  counterconditions: ["Witnesses with authority are arriving"]
  alternatives: ["He held back enough to let Ayanokoji win", "Shiba designed the tactics"]
  characteristic_error: "A glance toward the reserve reveals it"
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Beach at I2"]
  evidence: [COTE:Y2V04:spine18:para0981, COTE:Y2V04:spine18:para1017–1024, COTE:Y2V04:spine18:para1111–1124, COTE:Y2V04:spine18:para1204–1223]
  counterevidence: [COTE:Y2V04:spine18:para1199]
  disconfirmed_by: "He gives up a decisive advantage for pride"
  span: {valid_from: Y2V04, valid_until: Y2V04, closed_by: "Y2V04: Concession", evidence_through: Y2V04}
  tests: []
- id: R05
  revises: null
  trigger: "A plan is exposed, disobeyed or beaten"
  appraisal: "The situation has changed; I have not been diminished"
  competing_priorities: ["Save face", "Control the next step"]
  winning_priority: "Control the next step"
  response_family: ["Brief denial", "Calm admission", "Question about how it was done", "Official version of events", "Move to the next post"]
  excludes: ["Outburst", "Blaming a subordinate at length", "Last stand after the odds have turned"]
  counterconditions: ["None demonstrated"]
  alternatives: ["Defeat was acceptable from the start", "Professional concealment of real anger"]
  characteristic_error: "His ease makes sincere statements sound false"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Admission that the White Room student disobeyed", "Overruled about Mika (disclosed in V00)", "Concession on the beach", "Dismissal"]
  evidence: [COTE:Y2V01:spine19:para0106–0128, COTE:V00:spine29:para0051–0058, COTE:Y2V04:spine18:para1224–1278, COTE:Y2V04.5:spine16:para0833]
  counterevidence: [COTE:Y2V04:spine18:para1212]
  disconfirmed_by: "A failure that makes him act against his own interest from anger"
  span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: V00}
  tests: []
- id: R06
  revises: null
  trigger: "A less powerful person learns that he can do nothing about him"
  appraisal: "The asymmetry can be shown, and is amusing to show"
  competing_priorities: ["Discretion", "Enjoying or teaching powerlessness"]
  winning_priority: "Showing it, when the risk is negligible"
  response_family: ["Unneeded disclosure", "Mild sarcasm", "A dare to act", "Withdrawal on a courteous line"]
  excludes: ["Shouting", "Dropping the courteous tone", "Taunting that endangers the commission"]
  counterconditions: ["A subordinate or patron needs reassurance", "The person has real power over him"]
  alternatives: ["Deliberate discipline of Arisu for disobedience, as he says", "Pressure on Kiyotaka to resign"]
  characteristic_error: "Creates informed enemies; the disclosure let Arisu and Kiyotaka settle the match themselves"
  relationship_scope: [COTE_CHAR_SAKAYANAGI_ARISU, COTE_CHAR_AYANOKOJI_KIYOTAKA, COTE_CHAR_MASHIMA_TOMOYA]
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Chess disclosure", "Weather joke in a public mall", "Inviting Mashima's useless objections"]
  evidence: [COTE:Y1V11:spine20:para0481–0531, COTE:Y1V11.5:spine16:para0349–0379, COTE:Y1V11:spine12:para0051–0061]
  counterevidence: [COTE:Y2V03:spine21:para0166–0173]
  disconfirmed_by: "Each disclosure is later shown to be an ordered step"
  span: {valid_from: Y1V11, valid_until: Y2V04.5, closed_by: "Y2V04.5: End of the school post", evidence_through: Y2V03}
  tests: []
- id: R07
  revises: null
  trigger: "He is asked directly what he believes or intends"
  appraisal: "The answer has value; let the other side pay for uncertainty"
  competing_priorities: ["Being believed", "Being unreadable"]
  winning_priority: "Being unreadable"
  response_family: ["A plausible, informative answer", "Refusal to certify it", "A remark that supports the opposite", "Exit"]
  excludes: ["Emotional confession", "Insisting on his honesty", "A final explanation of his purpose"]
  counterconditions: ["Atsuomi asks about facts he needs; then he is direct (disclosed in V00)"]
  alternatives: ["He himself does not know his superiors' whole purpose", "Habit without a particular object"]
  characteristic_error: "True warnings may be ignored"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Which statement was true?", "Did he kill the reporter? (disclosed in V00)", "Did he truly mean the expulsion?", "The left hand"]
  evidence: [COTE:V00:spine19:para0040–0046, COTE:Y1V11.5:spine16:para0426–0472, COTE:Y2V04:spine18:para1258–1262, COTE:Y2V04.5:spine16:para0889–0906]
  counterevidence: [COTE:V00:spine54:para0007–0029]
  disconfirmed_by: "A sustained, independently verified disclosure to an opponent"
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: V00}
  tests: []
- id: R08
  revises: null
  trigger: "He holds the office and the target must be reached inside the rules of the school"
  appraisal: "Whoever makes the rules can supply the reason"
  competing_priorities: ["The commission", "Pupils and staff who have no part in it"]
  winning_priority: "The commission"
  response_family: ["Changes an examination for everyone and defends it as reform", "Falsifies a result or a record", "Lends official standing to a reward for expelling the target", "Lets pupils or agents do the act", "Overrules or disciplines objecting staff"]
  excludes: ["Changing course because uninvolved pupils may be expelled"]
  counterconditions: ["An irregularity that anyone could see", "Outside witnesses with authority", "No office"]
  alternatives: ["Orders from above that he only passes on, as he tells the staff"]
  characteristic_error: "Underrates teachers who quietly work against him"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Class vote with a forced expulsion, defended before the staff", "Altered chess move", "Witness to the twenty-million reward, according to Yagami", "Island examination forced through"]
  evidence: [COTE:Y1V11:spine12:para0023–0061, COTE:Y1V11:spine20:para0502–0531, COTE:Y2V02:spine14:para0405–0446, COTE:Y2V02:spine16:para0126–0131]
  counterevidence: [COTE:Y2V04.5:spine16:para0874–0876]
  disconfirmed_by: "He gives up a workable plan in order to spare uninvolved pupils"
  span: {valid_from: Y1V10, valid_until: Y2V04.5, closed_by: "Y2V04.5: Dismissal", evidence_through: Y2V04.5}
  tests: []
knowledge:
- {id: K01, proposition: "Kiyotaka's White Room record in full", state: knows, route: "Recorded data", from: "by Y1V11.5", false_belief: false, evidence: [COTE:Y1V11.5:spine16:para0404, COTE:Y2V01:spine10:para0041–0045], span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y2V01}}
- {id: K02, proposition: "The White Room student will respond to rivalry as added motivation", state: believes, route: "His own reading at the briefing", from: "before Y2V01", false_belief: true, evidence: [COTE:Y2V01:spine10:para0016–0033], span: {valid_from: Y2V01, valid_until: Y2V01, closed_by: "Y2V01: Admits the student ignored him", evidence_through: Y2V01}}
- {id: K03, proposition: "Atsuomi's entire plan for Kiyotaka, Kijima and the school", state: "does not fully know", route: "Atsuomi's narration says he withheld part", from: V00, false_belief: false, evidence: [COTE:V00:spine68:para0045–0046, COTE:Y2V01:spine19:para0126], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
- {id: K04, proposition: "Mashima and Chabashira are cooperating with Kiyotaka", state: knows, route: "Shiba's surveillance and inference", from: Y2V03, false_belief: false, evidence: [COTE:Y2V03:spine21:para0084–0093], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V03}}
- {id: K05, proposition: "Ichinose's threatened loyalty to classmates will keep her silent", state: believes, route: "His estimate of her interests", from: Y2V03, false_belief: true, evidence: [COTE:Y2V03:spine21:para0172–0183, COTE:Y2V04:spine18:para0096–0113], span: {valid_from: Y2V03, valid_until: Y2V04, closed_by: "Y2V04: Kiyotaka comes prepared", evidence_through: Y2V04}}
relationships:
- id: D01
  toward: COTE_CHAR_AYANOKOJI_ATSUOMI
  trust: "Professional; Atsuomi does not trust him"
  leverage_and_dependence: "Mutual information"
  disclosure: "Direct on facts, teasing on character"
  refusal_capacity: "Could decline him as a client in the interview told in V00, whose events lie before Y1V01"
  modifies: ["R07 relaxes for facts", "R05: accepts being overruled"]
  span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
  evidence: [COTE:V00:spine19:para0092–0161, COTE:V00:spine54:para0032–0037, COTE:V00:spine68:para0033–0045, COTE:Y2V12.5:spine18:para0557–0582]
- id: D07
  toward: COTE_CHAR_AYANOKOJI_ATSUOMI
  trust: "Not shown in Year 1; only his own statements to Kiyotaka"
  leverage_and_dependence: "Says in Y1V11.5 that whoever opposes Atsuomi cannot live in his world, and that he himself still wants to rise"
  disclosure: "Speaks of him to Kiyotaka as the father who will not let him give up the task"
  refusal_capacity: "Says in Y1V11.5 that he cannot refuse the school task"
  modifies: ["R07: he will not certify that these statements are true"]
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y1V11.5}
  evidence: [COTE:Y1V11.5:spine16:para0398–0400, COTE:Y1V11.5:spine16:para0471–0472]
- id: D02
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: "None assumed"
  leverage_and_dependence: "Office and secrets; restrained by scandal and by the need to deliver him sound"
  disclosure: "Mixed truths and bluffs, including useful warnings"
  refusal_capacity: "Not applicable; he is the pursuer"
  modifies: ["R01, R04 and R06 are most fully seen here"]
  span: {valid_from: Y1V10, valid_until: Y2V04.5, closed_by: "Y2V04.5: Farewell", evidence_through: Y2V04.5}
  evidence: [COTE:Y1V11.5:spine16:para0349–0517, COTE:Y2V01:spine19:para0080–0136, COTE:Y2V04:spine18:para0981–1278, COTE:Y2V04.5:spine16:para0849–0896]
- id: D03
  toward: COTE_CHAR_NANASE_TSUBASA
  trust: "Confidence in her usefulness; withholds information in Year 2"
  leverage_and_dependence: "Eiichiro's care, her wish for revenge, information"
  disclosure: "Says he knew both children; does not tell her who the White Room students are"
  refusal_capacity: "UNKNOWN; he expects a 99 percent chance that she fails on the island"
  modifies: ["R02: gift before demand"]
  span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V02}
  evidence: [COTE:Y2V02:spine16:para0117–0136, COTE:Y2V03:spine21:para0185, COTE:Y2V03:spine21:para0228–0237, COTE:Y3V01:spine20:para0310–0316, COTE:Y3V02:spine11:para0004–0040]
- id: D04
  toward: COTE_CHAR_AMASAWA_ICHIKA
  trust: "From Y2V04: regards her as a traitor to the assignment"
  leverage_and_dependence: "From Y2V04: reports her disqualification"
  disclosure: "Sends word through Kiyotaka"
  refusal_capacity: "Tells her to stay or go as she likes"
  modifies: ["R05: no anger over disobedience"]
  span: {valid_from: Y2V01, valid_until: Y2V04, closed_by: "Y2V04: Message of release or disqualification", evidence_through: Y2V04}
  evidence: [COTE:Y2V04:spine18:para1009–1011, COTE:Y2V04:spine18:para1263–1265]
- id: D05
  toward: COTE_CHAR_MASHIMA_TOMOYA
  trust: "None"
  leverage_and_dependence: "Can discipline him; in Y2V04 Mashima controls part of the rescue response"
  disclosure: "Official reasons, occasional blunt command"
  refusal_capacity: "Ignores requests to retract"
  modifies: ["R06: allows objection because it cannot succeed"]
  span: {valid_from: Y1V11, valid_until: Y2V04, closed_by: "Y2V04: Loses office", evidence_through: Y2V04}
  evidence: [COTE:Y1V11:spine12:para0021–0061, COTE:Y1V11.5:spine12:para0784–0800, COTE:Y2V03:spine13:para0278–0287, COTE:Y2V04:spine18:para1274–1276]
- id: D06
  toward: COTE_CHAR_ICHINOSE_HONAMI
  trust: "Assumes she lies about what she heard"
  leverage_and_dependence: "Threat to her classmates"
  disclosure: "Makes the abuse of rules explicit"
  refusal_capacity: "Not applicable"
  modifies: ["R03"]
  span: {valid_from: Y2V03, valid_until: Y2V04, closed_by: "Y2V04: She tells Kiyotaka", evidence_through: Y2V03}
  evidence: [COTE:Y2V03:spine21:para0133–0183]
ordinary_life:
- {id: P01, item: "Dislikes entrusting driving to others", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Said to a new client; consistent with arriving alone. Driving Atsuomi in Y2V12.5 is a service role", occurrences: ["V00 interview", "Y2V12.5 sedan"], evidence: [COTE:V00:spine19:para0004–0008, COTE:Y2V12.5:spine18:para0556–0558], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
- {id: P02, item: "Says he was absorbed in the Boy Scouts as a child", category: UNKNOWN, audience_and_constraint: "Unverified remark to an opponent, joined to a puzzling handshake", occurrences: ["Farewell"], evidence: [COTE:Y2V04.5:spine16:para0889–0906], span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V04.5}}
- {id: P03, item: "Drinks tea during an interview", category: SITUATIONAL_CHOICE, audience_and_constraint: "At work; no preference established", occurrences: ["Reception room"], evidence: [COTE:Y2V01:spine19:para0119–0120], span: {valid_from: Y2V01, valid_until: Y2V01, closed_by: null, evidence_through: Y2V01}}
- {id: P04, item: "Home, family, friends, leisure", category: UNKNOWN, audience_and_constraint: "Never shown", occurrences: [], evidence: [], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y3V05}}
written_speech:
- {id: V01, recipient_or_mode: "Default to students, teachers and opponents", self_reference: 私, address: "surname with くん, さん or 先生", register: "です・ます, unhurried, soft sentence endings, adult and child contrast, courteous sarcasm", under_stress: "Same register; short comments of admiration", would_be_wrong: ["Swearing", "俺", "Long villain speeches about victory"], voice_coverage: C, voice_permission: VOICE_REGISTER_ONLY, evidence: [COTE:Y1V11:spine12:para0042–0058, COTE:Y1V11.5:spine16:para0349–0517, COTE:Y2V04:spine18:para0961–1278], span: {valid_from: Y1V11, valid_until: Y2V04.5, closed_by: null, evidence_through: Y2V04}}
- {id: V02, recipient_or_mode: "First appearance to students", self_reference: 私, address: "君, full name with くん", register: "Avuncular plain forms alternating with polite threats", under_stress: "Not shown", would_be_wrong: ["Using this as his usual style"], voice_coverage: C, voice_permission: VOICE_REGISTER_ONLY, evidence: [COTE:Y1V10:spine18:para0947–0992], span: {valid_from: Y1V10, valid_until: Y1V10, closed_by: null, evidence_through: Y1V10}}
- {id: V03, recipient_or_mode: "Atsuomi", self_reference: 私, address: "綾小路さん; once 綾小路先生 by phone", register: "Polite, informed, lightly teasing", under_stress: UNKNOWN, would_be_wrong: ["Servile flattery without an edge"], voice_coverage: C, voice_permission: VOICE_REGISTER_ONLY, evidence: [COTE:V00:spine19:para0006–0160, COTE:V00:spine54:para0037, COTE:Y2V12.5:spine18:para0557–0582], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
abilities:
- {id: A01, capacity: "Intelligence gathering and institutional access", demonstrated: true, limits: "Trusted by few; secrets can reach rivals", willingness: "High", evidence: [COTE:V00:spine19:para0088–0135, COTE:V00:spine68:para0036, COTE:Y2V12.5:spine18:para0570], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
- {id: A02, capacity: "Close combat well beyond ordinary adults", demonstrated: true, limits: "Loses ground to Kiyotaka one to one", willingness: "Says he dislikes rough work; uses it and once enjoys it", evidence: [COTE:Y1V10:spine18:para0966–0969, COTE:Y2V04:spine18:para1106–1116, COTE:Y2V04:spine18:para1182–1199], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y2V04}}
- {id: A03, capacity: "Altering rules, records and communications", demonstrated: true, limits: "Needs plausible form and office; teachers can obstruct", willingness: "High", evidence: [COTE:Y1V11:spine20:para0505–0511, COTE:Y2V03:spine21:para0087–0093, COTE:Y2V03:spine21:para0157], span: {valid_from: Y1V11, valid_until: Y2V04.5, closed_by: "Y2V04.5: Dismissal", evidence_through: Y2V03}}
- {id: A04, capacity: "Concealing and staging emotion", demonstrated: true, limits: "Brief slips when caught", willingness: "Constant", evidence: [COTE:Y1V11.5:spine16:para0458–0463, COTE:Y2V04:spine18:para1212], span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y2V04}}
stress:
- {load: "Losing the fight with no reserve left", observed_change: "Smile vanishes for a moment; admits some haste", recovery: "Questions, concedes and resumes office the same day", singular: true, evidence: [COTE:Y2V04:spine18:para1212–1278, COTE:Y2V04:spine19:para0069], span: {valid_from: Y2V04, valid_until: Y2V04, closed_by: null, evidence_through: Y2V04}}
- {load: "Agent disobeys and time runs short", observed_change: "Denies, then admits evenly", recovery: "Turns to a larger final plan", singular: true, evidence: [COTE:Y2V01:spine19:para0106–0128, COTE:Y2V02:spine16:para0126–0133], span: {valid_from: Y2V01, valid_until: Y2V02, closed_by: null, evidence_through: Y2V02}}
negative_constraints:
- {id: N01, unlikely: "Losing his manners because he has lost", basis: REPEATED_CHOICE_AGAINST, scope: "All depicted setbacks", evidence: [COTE:Y2V01:spine19:para0121–0128, COTE:Y2V04:spine18:para1250–1278, COTE:Y2V04.5:spine16:para0833–0896], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y2V04.5}}
- {id: N02, unlikely: "Claiming to act from love of the White Room or of education", basis: REPEATED_CHOICE_AGAINST, scope: "Private talk with Kiyotaka; office speeches differ", evidence: [COTE:Y1V11.5:spine16:para0398–0400, COTE:Y1V11.5:spine16:para0446–0450], span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y1V11.5}}
- {id: N03, unlikely: "Withdrawing a public decision because staff object", basis: REFUSAL, scope: "As acting director", evidence: [COTE:Y1V11:spine12:para0057–0061, COTE:Y2V03:spine13:para0281–0285], span: {valid_from: Y1V11, valid_until: Y2V04.5, closed_by: "Y2V04.5: Dismissal", evidence_through: Y2V03}}
- {id: N04, unlikely: "Giving anyone at the school a complete account of his purpose", basis: REPEATED_CHOICE_AGAINST, scope: "Kiyotaka, Chabashira, Nanase in Year 2", evidence: [COTE:Y1V11.5:spine16:para0471–0472, COTE:Y2V04:spine18:para1258–1262, COTE:Y2V08:spine12:para0559–0561], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y2V08}}
counterexamples:
- {id: X01, against: R01, conduct: "Uses force first in the corridor", resolution: "A demonstration delivering another man's message; he releases Kiyotaka once no reaction comes", evidence: [COTE:Y1V10:spine18:para0960–0993], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}}
- {id: X02, against: R05, conduct: "Calls the fight irresistibly fun while losing", resolution: "Pleasure appears without costing him control; he retreats and uses the buried device", evidence: [COTE:Y2V04:spine18:para1194–1209], span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04}}
- {id: X03, against: P01, conduct: "Acts as Atsuomi's driver", resolution: "He is still the one at the wheel; whether rank or trust changed is unknown", evidence: [COTE:Y2V12.5:spine18:para0556–0558], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
- {id: X04, against: R03, conduct: "Suggests considering that Kiyotaka's mother be disposed of (処分) as a precaution; the word leaves open how, and Atsuomi answers as if her disappearance were meant", resolution: "In private political work his threshold may be lower than at a government school", evidence: [COTE:V00:spine29:para0051–0058], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
- {id: X05, against: R03, conduct: "A reporter who had been watching Naoe is found dead; asked whether he did it, he neither admits nor denies it, and Atsuomi infers that he did it and meant the body to be found", resolution: "Against a political opponent a threat may not be thought sufficient; his part remains an inference", evidence: [COTE:V00:spine19:para0036–0062], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
scenario_permissions:
- {domain: "canonical encounter as acting director", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: "Consistent evidence across several volumes; no ledger voice profile yet", span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "ordinary social", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Only work encounters are shown", span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "high-stakes strategy", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: "R01-R07; leave ultimate intent open", span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Volume 0 political work", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Few scenes, all through Atsuomi's narration", span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Year 3 contact with Nanase", permission: STRUCTURAL_ONLY, voice_permission: VOICE_ABSTAIN, reason: "His side of the call is not given and his allegiance is open", span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Nothing depicted", span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "cross-setting transfer", permission: PORTABLE_BOUNDED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Broker logic travels to other commissions if client, office and incentives are specified", span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
- {question: "Did he truly intend Kiyotaka's expulsion?", missing_evidence: "Self-report, hypothesis and second-hand report disagree", gate: Y1H-036, would_resolve: "Private instruction or interior narration from the campaign", span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Whom does he serve in Year 3?", missing_evidence: "He drives Atsuomi in March and telephones Nanase in April", gate: Y2H-012, would_resolve: "His side of an exchange with either", span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Is he the outside party who informed Nanase in Y3V05?", missing_evidence: "She declines to name the source", gate: Y2H-012, would_resolve: "Explicit identification", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "What did he owe Shirogane, and does it still bind him?", missing_evidence: "One remark about his youth", gate: null, would_resolve: "A scene or report about that period", span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Did he kill the reporter?", missing_evidence: "Atsuomi's conclusion; he will not answer", gate: null, would_resolve: "Direct narration or confession", span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "What did the left-handed handshake mean?", missing_evidence: "Kiyotaka breaks off his interpretation", gate: null, would_resolve: "Later explanation", span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```

## Using the model

R05 and R07 are the best guides to his manner; R02 and R03 to his choices. Do not turn R06 into constant sadism, since he lets most people go once he has what he needs. Do not turn the kindness of his phrasing into evidence of good will.
