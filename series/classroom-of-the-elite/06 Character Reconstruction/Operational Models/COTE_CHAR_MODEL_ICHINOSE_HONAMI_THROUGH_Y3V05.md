---
title: "Ichinose Honami: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_ICHINOSE_HONAMI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Ichinose Honami: operational model

Ichinose Honami leads the class that began as Class B and stands at Class D in Year 3. The model turns on one asymmetry: she gives readily and bears costs, but does not present the bill (R01, R02). Her skill at reading people is constant; what changes is the use she allows herself to make of it (R06, R07). From late Year 2 she can state a wish of her own (R08), and in Y3V05 she corrects her earlier claim to want nothing back. Always select a state before applying a rule: Year 1 and Year 3 answers to the same scene differ. Most outside views come from Ayanokōji Kiyotaka, whose narration is attribution. The companion monograph carries the argument; this file is for bounded inference only.

```yaml
identity:
  character_id: COTE_CHAR_ICHINOSE_HONAMI
  names: {ja: "一之瀬帆波", romanized: "Ichinose Honami", aliases: ["一之瀬", "一之瀬さん", "帆波ちゃん", "一之瀬先輩"]}
  registry_entity_id: "classroom-of-the-elite:ichinose-honami"
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_ICHINOSE_HONAMI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set and not used", "Y3V04 closing first-person watcher: unnamed, treated as probable only"]
  inspection_lanes: [TEXT]
  interior_access: "Own first person Y1V08 spine14 and Y1V09 spine10. Close third person Y1V10 spine17, Y2V03 spine21, Y2V10 spine16, Y3V01 spines 15 and 18, Y3V03 spines 15 and 18. Otherwise outside view, chiefly the narration of Ayanokōji Kiyotaka; Sakayanagi, Horikita, Kanzaki and Karuizawa also focalize scenes with her."
  analyst_exposure: "All of Y3V05 searched by name; substantial named scenes read through Y3V05"
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: diverse
  motive_access: direct
  ordinary_life: present
  stress: robust
  written_voice: A
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-ICHINOSE (Class B)"
  role: "Class representative and leader; student council member"
  self_conception: "Neither good nor bad; someone who must face an offence that cannot be erased"
  dominant_tensions: ["Warm openness against one large secret", "Saving everyone against what it would cost her"]
  changes_from_prior:
  - {what: "Old theft becomes known to class and reader; it was already shaping her", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y1V09:spine16:para0905 to COTE:Y1V09:spine16:para0940"]}
  - {what: "Begins to rely on Ayanokōji Kiyotaka", change_cause: RELATIONSHIP, evidence: ["COTE:Y1V09:spine18:para0029 to COTE:Y1V09:spine18:para0037", "COTE:Y1V11.5:spine14:para1013 to COTE:Y1V11.5:spine14:para1021"]}
  span: {valid_from: "Y1V01", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V11.5"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-ICHINOSE (Class B falling to D)"
  role: "Leader in decline, then recovering; leaves the council in Y2V09"
  self_conception: "The leader is the class's one miscalculation; after Y2V09, someone who can still fight and who wants two things"
  dominant_tensions: ["Method against results", "Love against class and against Karuizawa Kei's place", "Hiding distress against needing help"]
  changes_from_prior:
  - {what: "Admits her method cannot win and that she would change herself", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V08:spine17:para0151 to COTE:Y2V08:spine17:para0164"]}
  - {what: "States her wishes: Class A and Ayanokōji", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V09:spine16:para0634 to COTE:Y2V09:spine16:para0657"]}
  - {what: "Uses reading, bluff and bargaining openly against rivals; the capacity was shown in Y1V04", change_cause: CONTEXT, evidence: ["COTE:Y1V04:spine39:para0041 to COTE:Y1V04:spine39:para0066", "COTE:Y2V09:spine18:para0225 to COTE:Y2V09:spine18:para0304", "COTE:Y2V10:spine16:para0926 to COTE:Y2V10:spine16:para0998"]}
  - {what: "Learns that he posted the Y1V09 letter and planned her defeat", change_cause: KNOWLEDGE, evidence: ["COTE:Y2V12:spine18:para0296 to COTE:Y2V12:spine18:para0317", "COTE:Y2V12.5:spine20:para0375 to COTE:Y2V12.5:spine20:para0383"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-ICHINOSE (Class D), allied with Ayanokōji's Class C"
  role: "Unchallenged leader; ally; commander"
  self_conception: "Saves the fifty she can; content to love without return, by her own account in Y3V01"
  dominant_tensions: ["Own class first against regret for others", "Love that asks nothing against signs that it asks"]
  changes_from_prior:
  - {what: "Accepts that students of other classes may be lost to protect hers", change_cause: DEVELOPMENT, evidence: ["COTE:Y3V01:spine18:para0158 to COTE:Y3V01:spine18:para0169", "COTE:Y3V04:spine12:para0357 to COTE:Y3V04:spine12:para0375"]}
  - {what: "Alliance with Ayanokōji's new class", change_cause: ROLE, evidence: ["COTE:Y3V01:spine14:para0336 to COTE:Y3V01:spine14:para0377"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-ICHINOSE (Class D)"
  role: "Unchanged; one of four third-year leaders cooperating"
  self_conception: "Greedier than before; perhaps a romantic; responsible for her own love"
  dominant_tensions: ["Wants to be chosen against refusal to demand it as payment", "Courtesy toward Shiina Hiyori against whatever Kei thinks she sees"]
  changes_from_prior:
  - {what: "Withdraws the claim that she wants nothing back from him", change_cause: DEVELOPMENT, evidence: ["COTE:Y3V05:spine15:para0188 to COTE:Y3V05:spine15:para0206"]}
  - {what: "Knows that he gave up a win for Shiina Hiyori", change_cause: KNOWLEDGE, evidence: ["COTE:Y3V05:spine15:para0078 to COTE:Y3V05:spine15:para0080", "COTE:Y3V05:spine15:para0197"]}
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Steals a hair clip for her younger sister; mother makes her kneel in the shop; about half a year shut in", occurred: "third year of middle school", disclosed: "Y1V09", known_to_character: "always", evidence: ["COTE:Y1V09:spine16:para0914 to COTE:Y1V09:spine16:para0940"], span: {valid_from: "before enrolment", valid_until: null, closed_by: null, evidence_through: "Y1V09"}}
- {id: H02, event: "Trades the secret to Nagumo Miyabi for council entry; it reaches Sakayanagi Arisu", occurred: "first term of Year 1", disclosed: "Y1V09", known_to_character: "infers the route from Sakayanagi's question", evidence: ["COTE:Y1V09:spine10:para0051 to COTE:Y1V09:spine10:para0052", "COTE:Y1V09:spine17:para0417"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V09"}}
- {id: H03, event: "Anonymous letter forces her confession before the class", occurred: "Y1V09", disclosed: "author disclosed to her in Y2V12", known_to_character: "believes it Sakayanagi's work until Y2V12", evidence: ["COTE:Y1V09:spine14:para0050 to COTE:Y1V09:spine14:para0071", "COTE:Y1V09:spine16:para0976 to COTE:Y1V09:spine16:para0982", "COTE:Y2V12:spine18:para0296 to COTE:Y2V12:spine18:para0304"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: H04, event: "Prepares to accept Nagumo's dating condition to save a classmate; another source of points spares her", occurred: "Y1V10", disclosed: "Y1V10", known_to_character: "knows; tells the class of the loan, not the condition", evidence: ["COTE:Y1V10:spine14:para0721 to COTE:Y1V10:spine14:para0738", "COTE:Y1V10:spine17:para0225 to COTE:Y1V10:spine17:para0231", "COTE:Y1V10:spine18:para0800 to COTE:Y1V10:spine18:para0815"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V10"}}
- {id: H05, event: "Warns Ayanokōji on the island at risk to her class and blurts out her love", occurred: "Y2V04", disclosed: "Y2V04", known_to_character: "realises her feeling as she says it", evidence: ["COTE:Y2V04:spine18:para0092 to COTE:Y2V04:spine18:para0143"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
- {id: H06, event: "Resigns from the student council", occurred: "Y2V09", disclosed: "Y2V09", known_to_character: "had been considering it before the school trip", evidence: ["COTE:Y2V09:spine12:para0498 to COTE:Y2V09:spine12:para0518", "COTE:Y2V09:spine15:para0325 to COTE:Y2V09:spine15:para0331"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
- {id: H07, event: "Defeated in the final exam after Maezono's engineered expulsion and the disclosure of the letter", occurred: "Y2V12", disclosed: "Y2V12", known_to_character: "knows; deduces on 30 March that the defeat was planned", evidence: ["COTE:Y2V12:spine18:para0241 to COTE:Y2V12:spine18:para0349", "COTE:Y2V12.5:spine20:para0375 to COTE:Y2V12.5:spine20:para0383"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: H08, event: "30 March: refuses both offered options, proposes a third course, names his method; intimacy occurs (fact only)", occurred: "Y2V12.5", disclosed: "Y2V12.5", known_to_character: "knows; tells seven classmates only that he saved her, that she loves him, and how he used her against Maezono", evidence: ["COTE:Y2V12.5:spine20:para0475 to COTE:Y2V12.5:spine20:para0497", "COTE:Y2V12.5:spine20:para0540 to COTE:Y2V12.5:spine20:para0549", "COTE:Y2V12.5:spine20:para0569 to COTE:Y2V12.5:spine20:para0596", "COTE:Y2V12.5:spine20:para0761 to COTE:Y2V12.5:spine20:para0798"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: H09, event: "Joins the plan that treats Ibuki Mio as the student to be lost", occurred: "Y3V04", disclosed: "Y3V04; limits of her knowledge stated in Y3V05", known_to_character: "not told that Shinohara and Ike were the real targets", evidence: ["COTE:Y3V04:spine19:para0083 to COTE:Y3V04:spine19:para0111", "COTE:Y3V05:spine12:para0749 to COTE:Y3V05:spine12:para0764"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
motives:
- {id: M01, motive: "Graduate with every classmate, from Class A", protected_interest: "The companions first, the rank second", basis: SELF_REPORT, yields_to: ["Once to M03, in Y2V04"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V10:spine18:para0850", "COTE:Y2V12.5:spine20:para0856", "COTE:Y3V05:spine12:para0760"]}
- {id: M02, motive: "Be of use to people in difficulty without return", protected_interest: "The good itself; also her sense of being permitted to belong", basis: ENACTED, yields_to: ["M01 from Y3V01"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V02:spine24:para0443 to COTE:Y1V02:spine24:para0445", "COTE:Y1V06:spine14:para0736 to COTE:Y1V06:spine14:para0760", "COTE:Y3V05:spine15:para0193"]}
- {id: M03, motive: "Ayanokōji Kiyotaka: first his safety (Y2V04), then his nearness (from Y2V09), then to be chosen (from Y3V05)", protected_interest: "The one person before whom she need not be cheerful", basis: SELF_REPORT, yields_to: ["M01 when they openly conflict in an exam (Y2V10)", "His existing relationship, in Y2V09"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y2V04:spine18:para0109 to COTE:Y2V04:spine18:para0143", "COTE:Y2V09:spine16:para0634 to COTE:Y2V09:spine16:para0657", "COTE:Y3V05:spine15:para0193 to COTE:Y3V05:spine15:para0199"]}
- {id: M04, motive: "Not to burden others with her pain or its price", protected_interest: "Their ease, and her freedom from the feeling of being owed", basis: INFERRED, yields_to: ["Being directly found and asked by someone who already knows"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y2V08"}, evidence: ["COTE:Y1V09:spine14:para0064 to COTE:Y1V09:spine14:para0071", "COTE:Y1V09:spine16:para0925", "COTE:Y2V03:spine21:para0027 to COTE:Y2V03:spine21:para0047", "COTE:Y2V08:spine17:para0185 to COTE:Y2V08:spine17:para0188"]}
- {id: M05, motive: "Win, and not be left behind", protected_interest: "Pride in the class and in herself", basis: ENACTED, yields_to: ["M01"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V12"}, evidence: ["COTE:Y1V04:spine39:para0066", "COTE:Y2V08:spine17:para0177 to COTE:Y2V08:spine17:para0180", "COTE:Y2V12:spine17:para0364"]}
rules:
- id: R01
  revises: null
  trigger: "A classmate or accepted friend may be lost or harmed"
  appraisal: "This is a cost, so find who can bear it; the first candidate is herself"
  competing_priorities: [M01, M02, M05]
  winning_priority: M01
  response_family: ["buys, bargains or trades points", "designs a defence before an attack", "offers her own dignity or place", "calms the group with a promise"]
  excludes: ["naming a classmate to be given up", "treating the loss as arithmetic when it is inside her class"]
  counterconditions: ["She freezes and names nobody when every choice sends a friend into danger (Y1V11, shown; the reason is reported in Y1V11.5)", "M03 is at stake at the same time (Y2V04)"]
  alternatives: ["Expiation for the theft", "A leader's prudence about morale"]
  characteristic_error: "Assumes the class agrees on the price because nobody objects"
  relationship_scope: "own class and accepted friends"
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V10 rescue", "Y2V05 unanimous vote", "Y2V10 survival exam", "Y2V12.5 third option", "Y3V04 pact"]
  evidence: ["COTE:Y1V10:spine18:para0850", "COTE:Y2V05:spine14:para0062 to COTE:Y2V05:spine14:para0075", "COTE:Y2V10:spine16:para0908 to COTE:Y2V10:spine16:para0937", "COTE:Y2V12.5:spine20:para0475 to COTE:Y2V12.5:spine20:para0490", "COTE:Y3V04:spine12:para0357"]
  counterevidence: ["COTE:Y2V04:spine18:para0092 to COTE:Y2V04:spine18:para0109", "COTE:Y1V11:spine19:para0057 to COTE:Y1V11:spine19:para0066", "COTE:Y1V11.5:spine12:para0791 to COTE:Y1V11.5:spine12:para0794"]
  disconfirmed_by: "She knowingly accepts the expulsion of a classmate while a rescue is still open"
  span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: []
- id: R02
  revises: null
  trigger: "She is hurt, tired, or paying a price others have not noticed"
  appraisal: "Showing it would burden them, and would look like a claim"
  competing_priorities: [M04, "wish for comfort"]
  winning_priority: M04
  response_family: ["smiles and says she is fine", "apologises for the trouble", "withdraws to be alone", "tells part of the truth and flags nothing"]
  excludes: ["complaining that she has done so much", "asking class friends for help outright", "blaming the group"]
  counterconditions: ["Someone who already knows finds her and stays", "After Y2V12.5, when the class needs an explanation of a defeat"]
  alternatives: ["Image management by a leader", "Promise of secrecy, as with Nagumo's condition in Y1V10"]
  characteristic_error: "Leaves loyal people worried, and without standing to share the cost"
  relationship_scope: "general; weakest toward Ayanokōji Kiyotaka"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V08 exhaustion", "Y1V09 rumours", "Y1V10 loan", "Y2V03 broken watch", "Y2V04.5 deck", "Y2V08 bath and snow"]
  evidence: ["COTE:Y1V08:spine11:para0945 to COTE:Y1V08:spine11:para0967", "COTE:Y1V09:spine14:para0064 to COTE:Y1V09:spine14:para0071", "COTE:Y1V09:spine16:para0300", "COTE:Y1V10:spine17:para0228 to COTE:Y1V10:spine17:para0231", "COTE:Y2V03:spine21:para0025 to COTE:Y2V03:spine21:para0049", "COTE:Y2V04.5:spine14:para1110 to COTE:Y2V04.5:spine14:para1123", "COTE:Y2V08:spine13:para0717 to COTE:Y2V08:spine13:para0725", "COTE:Y2V08:spine17:para0055"]
  counterevidence: ["COTE:Y2V12.5:spine20:para0786 to COTE:Y2V12.5:spine20:para0798", "COTE:Y1V11.5:spine14:para1117 to COTE:Y1V11.5:spine14:para1156"]
  disconfirmed_by: "Unprompted, repeated disclosure of present distress to class friends"
  span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R03
  revises: null
  trigger: "Praise for her goodness, or thanks that treats her as admirable"
  appraisal: "Credit she is not entitled to"
  competing_priorities: [courtesy, "memory of the theft"]
  winning_priority: "Refusing the credit"
  response_family: ["denies being admirable", "credits others", "changes the subject or leaves"]
  excludes: ["accepting moral superiority", "using her record of help as an argument"]
  counterconditions: ["Praise for a friend or for him, which delights her", "Praise for a small skill, which she jokes about", "From Y2V09, praise for her work as leader: she demurs less and can accept it"]
  alternatives: ["Ordinary modesty"]
  characteristic_error: "Others read modesty and stop asking"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V06 library", "Y1V09 to Horikita, while her secret is being used against her"]
  evidence: ["COTE:Y1V06:spine14:para0774 to COTE:Y1V06:spine14:para0790", "COTE:Y1V09:spine13:para0320 to COTE:Y1V09:spine13:para0322", "COTE:Y2V09:spine17:para0420", "COTE:Y3V05:spine12:para0804 to COTE:Y3V05:spine12:para0812"]
  counterevidence: ["COTE:Y1V04.5:spine29:para0007", "COTE:Y2V09:spine17:para0424", "COTE:Y2V12:spine17:para0270"]
  disconfirmed_by: "She claims goodness as a personal merit in an argument"
  span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R04
  revises: null
  trigger: "A classmate disagrees with her course"
  appraisal: "An unhappy person first, an argument second"
  competing_priorities: ["harmony", "getting the question right"]
  winning_priority: "Keeping the person close while keeping the course"
  response_family: ["restates the principle gently", "invites the dissenter to work together", "from Y2V12.5, a private word that shows she knows more than he told her"]
  excludes: ["public humiliation", "expelling or freezing out the dissenter", "conceding the principle that nobody is given up"]
  counterconditions: ["Dissent stated as cost in plain figures, which she grants (Y2V12.5)", "Dissent about Ayanokōji, which she meets sharply or with reassurance"]
  alternatives: ["Kanzaki's view: she never truly hears contrary opinion", "Calculated control, as he fears in Y2V12.5"]
  characteristic_error: "Answers with the principle, not the cost, and thinks it settled"
  relationship_scope: "own class, above all Kanzaki Ryūji"
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V02 mall", "Y2V05 vote", "Y2V12.5 meeting and corridor", "Y3V03 radio (reasons given but not shown to the reader)"]
  evidence: ["COTE:Y2V02:spine11:para0450 to COTE:Y2V02:spine11:para0470", "COTE:Y2V05:spine14:para0075", "COTE:Y2V05:spine14:para0171", "COTE:Y2V12.5:spine20:para0851 to COTE:Y2V12.5:spine20:para0869", "COTE:Y2V12.5:spine20:para0884 to COTE:Y2V12.5:spine20:para0904", "COTE:Y3V03:spine18:para0133 to COTE:Y3V03:spine18:para0135"]
  counterevidence: ["COTE:Y2V12.5:spine20:para0851 to COTE:Y2V12.5:spine20:para0853", "COTE:Y3V02:spine18:para0175 to COTE:Y3V02:spine18:para0182"]
  disconfirmed_by: "She changes course because a classmate's contrary argument persuaded her"
  span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
- id: R05
  revises: null
  trigger: "She believes she has wronged someone or broken an obligation"
  appraisal: "A debt to be paid at once and in person"
  competing_priorities: ["candour", M04]
  winning_priority: "Paying"
  response_family: ["comes herself and early", "apologises without excuses", "welcomes a penalty", "leaves out what would hurt or expose more"]
  excludes: ["denial", "sending someone else", "shifting blame to a third party"]
  counterconditions: ["The wrong was done to a rival in love and is not suspected: then only the visible part is confessed"]
  alternatives: ["Social skill in repairing relations"]
  characteristic_error: "Sincere apologies that are edited"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V09 confession", "Y2V04.5 to Sakayanagi", "Y2V10 takes the blame before Watanabe", "Y2V10 to Karuizawa Kei", "Y2V12.5 to the class"]
  evidence: ["COTE:Y1V09:spine16:para0889 to COTE:Y1V09:spine16:para0942", "COTE:Y2V04.5:spine13:para0125 to COTE:Y2V04.5:spine13:para0154", "COTE:Y2V10:spine15:para0284 to COTE:Y2V10:spine15:para0316", "COTE:Y2V10:spine17:para0192 to COTE:Y2V10:spine17:para0212", "COTE:Y2V12.5:spine12:para0297 to COTE:Y2V12.5:spine12:para0299"]
  counterevidence: ["COTE:Y2V10:spine16:para1001 to COTE:Y2V10:spine16:para1008", "COTE:Y3V01:spine18:para0158 to COTE:Y3V01:spine18:para0174"]
  disconfirmed_by: "She denies or delegates an apology for an acknowledged wrong"
  span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  tests: []
- id: R06
  revises: null
  trigger: "A contest in which an opponent may misjudge her"
  appraisal: "Their picture of her as open and harmless is usable"
  competing_priorities: [M05, "honesty"]
  winning_priority: "Winning within rules and without giving up her own people"
  response_family: ["says nothing and lets a rival err", "feigns difficulty", "offers a deal that serves the other side's interest", "bluffs from a true fragment", "answers a question with a question"]
  excludes: ["rule-breaking", "embezzling class funds", "using a classmate as bait"]
  counterconditions: ["The opponent is Ayanokōji and has her trust", "A rule forbids the useful act (Y3V03): she obeys"]
  alternatives: ["Late personality change produced by Ayanokōji; answered by Y1V04"]
  characteristic_error: "Reads interests well and attachment badly"
  relationship_scope: "rivals and probing outsiders"
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V04 swapped phones", "Y2V09 study exam", "Y2V10 deal with Ryūen", "Y2V12 against Horikita", "Y3V01 Amasawa", "Y3V03 commander"]
  evidence: ["COTE:Y1V04:spine39:para0041 to COTE:Y1V04:spine39:para0066", "COTE:Y2V09:spine18:para0225", "COTE:Y2V10:spine16:para0942 to COTE:Y2V10:spine16:para0998", "COTE:Y2V12:spine17:para0270 to COTE:Y2V12:spine17:para0298", "COTE:Y3V01:spine15:para0345 to COTE:Y3V01:spine15:para0365", "COTE:Y3V03:spine15:para0554 to COTE:Y3V03:spine15:para0582"]
  counterevidence: ["COTE:Y1V02:spine24:para0638 to COTE:Y1V02:spine24:para0643", "COTE:Y2V12:spine18:para0097 to COTE:Y2V12:spine18:para0099"]
  disconfirmed_by: "She wins by a clear breach of rules or by sacrificing her own"
  span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
- id: R07
  revises: null
  trigger: "Protecting her class requires that a student of another class be lost"
  appraisal: "Regrettable; the line runs round her own"
  competing_priorities: [M01, M02]
  winning_priority: M01
  response_family: ["accepts without pretending to like it", "asks plainly who is meant, then accepts the choice without asking why; proposes no name herself", "offers to help the other side look for a way out", "admits the regret when asked"]
  excludes: ["enjoying it", "using it to settle a personal score", "claiming clean hands"]
  counterconditions: ["A costless way to save everyone exists: she prefers it", "State @Y1: she already secures her own class first, knowing another class will lose someone, and says she is sad for them"]
  alternatives: ["Obedience to Ayanokōji's plan rather than her own judgement", "Exhaustion of an ideal"]
  characteristic_error: "Consents to a plan on a description she has not checked"
  relationship_scope: "other classes"
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V10 four of Ryūen's class eliminated", "Y3V04 pact", "Y3V04 the Ibuki plan", "Y3V05 retrospective"]
  evidence: ["COTE:Y1V10:spine18:para0791 to COTE:Y1V10:spine18:para0800", "COTE:Y1V10:spine18:para0850 to COTE:Y1V10:spine18:para0857", "COTE:Y2V10:spine16:para0929 to COTE:Y2V10:spine16:para0937", "COTE:Y3V04:spine12:para0357 to COTE:Y3V04:spine12:para0375", "COTE:Y3V04:spine19:para0083 to COTE:Y3V04:spine19:para0117", "COTE:Y3V05:spine12:para0749 to COTE:Y3V05:spine12:para0764"]
  counterevidence: ["COTE:Y3V05:spine15:para0080", "COTE:Y2V09:spine18:para0269 to COTE:Y2V09:spine18:para0277"]
  disconfirmed_by: "She vetoes a plan that protects her class because it costs an outsider, or proposes a victim herself"
  span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R08
  revises: null
  trigger: "Alone with, or asked about, Ayanokōji Kiyotaka once she has admitted her love to herself"
  appraisal: "The wish is hers and may be said; it must not be a demand"
  competing_priorities: [M03, "his relationship or freedom", M04]
  winning_priority: "Saying it, then limiting it"
  response_family: ["plain declaration without excuse", "touches him first and then asks leave, apologises or offers to undo it (asked beforehand once, Y2V09)", "engineers a small occasion with a cover", "withdraws a question that is not a friend's to ask"]
  excludes: ["listing what she has done for him", "claiming to be his girlfriend", "threatening exposure"]
  counterconditions: ["@Y1 and before Y2V09: flustered denial", "30 March: claims a right to use him as he used her"]
  alternatives: ["His conditioning supplies the wish", "Strategy to outlast rivals, as in the cake talk of Y3V01"]
  characteristic_error: "Announces an ideal of asking nothing that her conduct already contradicts"
  relationship_scope: "Ayanokōji Kiyotaka; speech about him to others"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V09 his room", "Y2V09.5 tree", "Y2V10 phone", "Y3V02 walk home", "Y3V05 to Kei"]
  evidence: ["COTE:Y2V09:spine16:para0634 to COTE:Y2V09:spine16:para0657", "COTE:Y2V09.5:spine13:para0503 to COTE:Y2V09.5:spine13:para0541", "COTE:Y2V10:spine15:para0224 to COTE:Y2V10:spine15:para0249", "COTE:Y3V02:spine18:para0185 to COTE:Y3V02:spine18:para0209", "COTE:Y3V05:spine15:para0191 to COTE:Y3V05:spine15:para0210"]
  counterevidence: ["COTE:Y2V12.5:spine20:para0549 to COTE:Y2V12.5:spine20:para0567", "COTE:Y3V01:spine18:para0139 to COTE:Y3V01:spine18:para0141"]
  disconfirmed_by: "She reproaches him with what she has given, or demands exclusivity"
  span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R09
  revises: null
  trigger: "A rival in love, or someone probing that love, faces her (Year 2 second half onward)"
  appraisal: "Find out what the other wants to know before giving anything"
  competing_priorities: [kindness, M03]
  winning_priority: "Keeping the initiative without open hostility"
  response_family: ["opens with the same bright greeting and small talk she gives everyone", "lets slip, as if it were nothing, exact knowledge of the other's or Ayanokōji's routine", "asked whether they are dating, denies it by placing herself below him", "returns the question", "true statement with a significant omission", "soft words that wound", "answers honestly when the question is fair and insistent"]
  excludes: ["insult", "sabotage in fact", "calling the rival an enemy"]
  counterconditions: ["The other person confesses first or is plainly in pain: more candour (Y3V05), though not always mercy (Y3V01)"]
  alternatives: ["Real good will misread by jealous listeners", "Hostility: Kei perceives it, and narration on Ichinose's side has her recognise a small black feeling in herself once she senses Kei's relief (Y3V01), so it is not only Kei's projection"]
  characteristic_error: "Believes that because she has said nothing hostile, she has done no harm"
  relationship_scope: "Karuizawa Kei; Amasawa Ichika; by report Shiina Hiyori"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V09 gym door", "Y3V01 Amasawa", "Y3V01 Kei", "Y3V05 Kei"]
  evidence: ["COTE:Y2V09:spine18:para0176 to COTE:Y2V09:spine18:para0191", "COTE:Y3V01:spine15:para0302 to COTE:Y3V01:spine15:para0365", "COTE:Y3V01:spine18:para0023 to COTE:Y3V01:spine18:para0039", "COTE:Y3V01:spine18:para0047", "COTE:Y3V01:spine18:para0072 to COTE:Y3V01:spine18:para0078", "COTE:Y3V01:spine18:para0098 to COTE:Y3V01:spine18:para0101", "COTE:Y3V01:spine18:para0104 to COTE:Y3V01:spine18:para0174", "COTE:Y3V05:spine15:para0083 to COTE:Y3V05:spine15:para0144", "COTE:Y3V05:spine15:para0188 to COTE:Y3V05:spine15:para0206"]
  counterevidence: ["COTE:Y2V09:spine16:para0680", "COTE:Y3V05:spine15:para0216"]
  disconfirmed_by: "Open attack, or an actual scheme against a rival in love"
  span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R10
  revises: null
  trigger: "She must refuse a request, offer or intrusive question"
  appraisal: "A no can be given without accusing anyone"
  competing_priorities: [courtesy, clarity]
  winning_priority: "A clear and early no"
  response_family: ["short no with an apology", "states what the other may still do", "names the consequence calmly if pressed"]
  excludes: ["false excuses to strangers", "anger at being asked", "a vague maybe"]
  counterconditions: ["The other person loves her or would be hurt: she delays, hides or arranges (Y1V02)", "Ayanokōji overrides the no by staying (Y1V09, Y1V11.5)"]
  alternatives: ["General politeness"]
  characteristic_error: "Turns a needed refusal of care into a fault of her own"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V04 points", "Y1V11.5 no report", "Y2V09 council", "Y2V09 embezzlement"]
  evidence: ["COTE:Y1V04:spine35:para0060 to COTE:Y1V04:spine35:para0067", "COTE:Y1V11.5:spine14:para0432 to COTE:Y1V11.5:spine14:para0449", "COTE:Y2V09:spine12:para0498 to COTE:Y2V09:spine12:para0518", "COTE:Y2V09:spine18:para0262 to COTE:Y2V09:spine18:para0273"]
  counterevidence: ["COTE:Y1V02:spine24:para0610", "COTE:Y1V02:spine24:para0638 to COTE:Y1V02:spine24:para0643", "COTE:Y1V09:spine17:para0340"]
  disconfirmed_by: "Repeated inability to refuse people who have no claim on her affection"
  span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokōji wrote and posted the Y1V09 letter", state: knows, route: "told by him during the exam", from: "Ayanokōji Kiyotaka", false_belief: false, evidence: ["COTE:Y2V12:spine18:para0299 to COTE:Y2V12:spine18:para0317"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: K02, proposition: "What the White Room is", state: "knows only the word", route: "overheard on the island", from: "Tsukishiro and Shiba", false_belief: false, evidence: ["COTE:Y2V03:spine21:para0094 to COTE:Y2V03:spine21:para0096", "COTE:Y3V01:spine15:para0365 to COTE:Y3V01:spine15:para0366"], span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: K03, proposition: "No secrets remain between her and Ayanokōji", state: "asserts it to Amasawa; partly bluff", route: "own claim", from: null, false_belief: true, evidence: ["COTE:Y3V01:spine15:para0339", "COTE:Y3V01:spine15:para0365"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: K04, proposition: "Class C's early losses in Y3V03 were invited to force the alliance", state: "not shown to know", route: null, from: null, false_belief: UNKNOWN, evidence: ["COTE:Y3V03:spine15:para0586 to COTE:Y3V03:spine15:para0596", "COTE:Y3V03:spine21:para0261 to COTE:Y3V03:spine21:para0267"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: K05, proposition: "The Y3V04 plan was aimed at Ibuki Mio", state: believes, route: "radio message", from: "Ayanokōji Kiyotaka", false_belief: true, evidence: ["COTE:Y3V04:spine19:para0086 to COTE:Y3V04:spine19:para0095", "COTE:Y3V05:spine12:para0751 to COTE:Y3V05:spine12:para0753"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: K06, proposition: "He gave up a win to fetch Shiina Hiyori", state: knows, route: "says she heard it; whether she also watched is not confirmed", from: UNKNOWN, false_belief: false, evidence: ["COTE:Y3V05:spine15:para0080", "COTE:Y3V05:spine15:para0197"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
relationships:
- id: D01
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: "Near complete in Y1 and Y2; broken in Y2V12; from Y2V12.5 trusts his ability and interest while naming his method as harmful"
  leverage_and_dependence: "Needs his strategy and nearness, to the point of handing him command of her whole class in the Y3V03 exam (as Kanzaki relays it); he needs her class and her consent; he engineered several of the crises in which he helped"
  disclosure: "Highest of anyone, but not every wish: Y3V05 wish to be chosen is told to Kei, not to him"
  refusal_capacity: "Weak at the door and in the rain in Y1; strong on 30 March, when she rejects both his options"
  modifies: ["R02: may show distress", "R06: trust disables bluff detection", "R08"]
  span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y1V09:spine17:para0340", "COTE:Y1V11.5:spine14:para1013 to COTE:Y1V11.5:spine14:para1055", "COTE:Y2V12:spine18:para0301 to COTE:Y2V12:spine18:para0317", "COTE:Y2V12.5:spine20:para0483 to COTE:Y2V12.5:spine20:para0549", "COTE:Y3V03:spine18:para0171 to COTE:Y3V03:spine18:para0173", "COTE:Y3V05:spine15:para0197 to COTE:Y3V05:spine15:para0210"]
- id: D02
  toward: COTE_CHAR_KARUIZAWA_KEI
  trust: "Courteous, limited"
  leverage_and_dependence: "Knows how to wound her; envied her in Y2"
  disclosure: "Edited in Y2; frank under pressure in Y3V05"
  refusal_capacity: "Full; refuses her help outright in Y3V01"
  modifies: ["R05: apology with omission", "R09"]
  span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y2V09:spine18:para0176 to COTE:Y2V09:spine18:para0191", "COTE:Y2V10:spine16:para1001 to COTE:Y2V10:spine16:para1008", "COTE:Y3V01:spine18:para0103 to COTE:Y3V01:spine18:para0174", "COTE:Y3V05:spine15:para0083 to COTE:Y3V05:spine15:para0259"]
- id: D03
  toward: COTE_CHAR_KANZAKI_RYUJI
  trust: "High as a colleague; from Y2V12.5 watchful"
  leverage_and_dependence: "He depends on her assent; she depends on his work"
  disclosure: "Tells him less than he would want; from Y2V12.5 tells him what she knows about him"
  refusal_capacity: "Full"
  modifies: ["R04"]
  span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  evidence: ["COTE:Y2V05:spine14:para0075", "COTE:Y2V12:spine17:para0352 to COTE:Y2V12:spine17:para0356", "COTE:Y2V12.5:spine20:para0884 to COTE:Y2V12.5:spine20:para0904", "COTE:Y3V02:spine18:para0175"]
- id: D04
  toward: COTE_CHAR_SHIRANAMI
  trust: "Close friend who once declared love to her"
  leverage_and_dependence: "Shiranami is devoted; Ichinose is protective and somewhat managing"
  disclosure: "Partial"
  refusal_capacity: "Refused her love, clumsily, then honestly"
  modifies: ["R10: refusal is hardest where love is involved"]
  span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  evidence: ["COTE:Y1V02:spine24:para0610", "COTE:Y1V02:spine24:para0672", "COTE:Y2V09.5:spine13:para0549 to COTE:Y2V09.5:spine13:para0562", "COTE:Y3V01:spine18:para0390"]
- id: D05
  toward: COTE_CHAR_RYUEN_KAKERU
  trust: "None in his character; some in his interest"
  leverage_and_dependence: "Deals as equals from Y2V10"
  disclosure: "Minimal, sometimes teasing"
  refusal_capacity: "Full, with a calm threat if needed"
  modifies: ["R06"]
  span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y1V06:spine14:para0758", "COTE:Y2V09:spine18:para0262 to COTE:Y2V09:spine18:para0304", "COTE:Y2V10:spine16:para0942 to COTE:Y2V10:spine16:para0998", "COTE:Y3V05:spine15:para0080"]
- id: D06
  toward: COTE_CHAR_HORIKITA_SUZUNE
  trust: "High for a rival"
  leverage_and_dependence: "Ally in Y1 and in Y3V04; otherwise competitor"
  disclosure: "Friendly and candid about aims; keeps her own feelings out of it"
  refusal_capacity: "Full"
  modifies: ["R07: pact covers both classes only"]
  span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y2V09:spine12:para0512 to COTE:Y2V09:spine12:para0527", "COTE:Y3V04:spine12:para0341 to COTE:Y3V04:spine12:para0375", "COTE:Y3V04:spine19:para0107 to COTE:Y3V04:spine19:para0117", "COTE:Y3V05:spine12:para0783 to COTE:Y3V05:spine12:para0812"]
- id: D07
  toward: COTE_CHAR_NAGUMO_MIYABI
  trust: "Model and patron in Y1, without grudge after he leaks her secret"
  leverage_and_dependence: "He holds council power, points and her secret"
  disclosure: "Told him the theft"
  refusal_capacity: "Nearly none in Y1V10; resigns against his advice in Y2V09"
  modifies: ["R01: she is the price", "R10"]
  span: {valid_from: "Y1V04.5", valid_until: "Y2V09", closed_by: "Y2V09", evidence_through: "Y2V09"}
  evidence: ["COTE:Y1V04.5:spine29:para0114 to COTE:Y1V04.5:spine29:para0116", "COTE:Y1V09:spine18:para0064 to COTE:Y1V09:spine18:para0068", "COTE:Y1V10:spine14:para0721 to COTE:Y1V10:spine14:para0738", "COTE:Y2V09:spine12:para0510 to COTE:Y2V09:spine12:para0518"]
- id: D08
  toward: COTE_CHAR_SAKAYANAGI_ARISU
  trust: "Low after Y1V09, without resentment"
  leverage_and_dependence: "Joined her group on the Y2 island"
  disclosure: "Careful after Y1V09"
  refusal_capacity: "Full on judgement: says she does not think she has lost"
  modifies: ["R05: welcomes a penalty from her"]
  span: {valid_from: "Y1V09", valid_until: "Y2V12", closed_by: "Y2V12", evidence_through: "Y2V09"}
  evidence: ["COTE:Y2V02:spine13:para1185 to COTE:Y2V02:spine13:para1191", "COTE:Y2V04.5:spine13:para0125 to COTE:Y2V04.5:spine13:para0154", "COTE:Y2V09:spine17:para0440 to COTE:Y2V09:spine17:para0451"]
- id: D09
  toward: COTE_CHAR_SHIINA_HIYORI
  trust: UNKNOWN
  leverage_and_dependence: "None shown; Hiyori does not know her as a rival"
  disclosure: none
  refusal_capacity: UNKNOWN
  modifies: ["R09: speaks of her courteously and blames Ryūen"]
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y3V05:spine15:para0078 to COTE:Y3V05:spine15:para0080", "COTE:Y3V05:spine15:para0216 to COTE:Y3V05:spine15:para0228"]
ordinary_life:
- {id: P01, item: "Thrift: rotates a few clothes, saves points, dislikes wasted food", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Said to friends; class savings and a poor household both fit", occurrences: ["Y1V04.5", "Y1V11.5"], evidence: ["COTE:Y1V04.5:spine29:para0281 to COTE:Y1V04.5:spine29:para0291", "COTE:Y1V11.5:spine14:para0302 to COTE:Y1V11.5:spine14:para0307"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
- {id: P02, item: "Treats others even when short of money", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "When she proposed or called the meeting", occurrences: ["Y1V04.5 lunch", "Y1V11.5 café"], evidence: ["COTE:Y1V04.5:spine29:para0275 to COTE:Y1V04.5:spine29:para0281", "COTE:Y1V11.5:spine14:para0296 to COTE:Y1V11.5:spine14:para0310"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
- {id: P03, item: "Weekend gym", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Began with a friend to mend clumsiness; from the end of Y2V09 also a place to be with Ayanokōji", occurrences: ["Y2V09", "Y3V02"], evidence: ["COTE:Y2V09:spine15:para0105 to COTE:Y2V09:spine15:para0115", "COTE:Y2V09:spine18:para0315", "COTE:Y3V02:spine18:para0141"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: P04, item: "Bookshop, variety shop and a bench rather than a café on days off", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Described as her usual course while out with him", occurrences: ["Y2V09"], evidence: ["COTE:Y2V09:spine15:para0284"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
- {id: P05, item: "Comes early to appointments", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Friends, rivals and him alike", occurrences: ["Y1V11.5", "Y2V09", "Y3V05"], evidence: ["COTE:Y1V11.5:spine14:para0252", "COTE:Y2V09:spine15:para0019", "COTE:Y3V05:spine12:para0727"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: P06, item: "Seeks quiet alone but gives it up if someone else would be displaced", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Her room is always full of visitors", occurrences: ["Y1V04 nap", "Y2V08 bath"], evidence: ["COTE:Y1V04:spine35:para0022 to COTE:Y1V04:spine35:para0026", "COTE:Y2V08:spine13:para0717 to COTE:Y2V08:spine13:para0725"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V08"}}
- {id: P07, item: "Water games, play-acting, group fun", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Mostly Year 1", occurrences: ["Y1V02", "Y1V04.5"], evidence: ["COTE:Y1V02:spine40:para0122", "COTE:Y1V02:spine40:para0230", "COTE:Y1V04.5:spine29:para0144 to COTE:Y1V04.5:spine29:para0161", "COTE:Y1V04.5:spine29:para0253"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y1V04.5"}}
- {id: P08, item: "Favourite food, books, music", category: UNKNOWN, audience_and_constraint: "Never tested", occurrences: [], evidence: [], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
written_speech:
- id: V01
  recipient_or_mode: "Classmates and peers, ordinary"
  self_reference: "私"
  address: "Surname with くん or さん; close girlfriends given name with ちゃん; Ayanokōji always 綾小路くん"
  register: "Soft plain speech, ね / よ / かな / けど, thanks and small apologies; comic にゃ sounds in Year 1 only"
  under_stress: "Hesitation dots, repetitions, abrupt polite closure, ごめん"
  would_be_wrong: ["given name for Ayanokōji", "sarcasm at someone's expense", "coarse words", "cat sounds after Year 1", "speeches about her own virtue"]
  written_voice: A
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ["COTE:Y1V06:spine14:para0767", "COTE:Y1V09:spine18:para0088", "COTE:Y2V09:spine15:para0105 to COTE:Y2V09:spine15:para0115", "COTE:Y3V05:spine12:para0766 to COTE:Y3V05:spine12:para0775"]
  span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
- id: V02
  recipient_or_mode: "Probing or pressing someone"
  self_reference: "私"
  address: "As V01"
  register: "Unchanged gentle tone; short repeated questions; answers with a question; silence with a smile"
  under_stress: "Becomes calmer rather than louder"
  would_be_wrong: ["raised voice", "open threats to friends", "explaining that she is angry"]
  written_voice: A
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ["COTE:Y2V09:spine15:para0352 to COTE:Y2V09:spine15:para0376", "COTE:Y2V12.5:spine20:para0881 to COTE:Y2V12.5:spine20:para0902", "COTE:Y3V01:spine15:para0302 to COTE:Y3V01:spine15:para0313", "COTE:Y3V05:spine15:para0083 to COTE:Y3V05:spine15:para0094"]
  span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
- id: V03
  recipient_or_mode: "Teachers and seniors"
  self_reference: "私"
  address: "Name or title with 先輩 or 先生"
  register: "Correct です/ます, grateful, firm in decisions"
  under_stress: "Shorter; keeps the forms"
  would_be_wrong: ["familiarity with Nagumo", "servility when declining"]
  written_voice: B
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ["COTE:Y1V09:spine18:para0060 to COTE:Y1V09:spine18:para0068", "COTE:Y2V09:spine12:para0498 to COTE:Y2V09:spine12:para0518"]
  span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
- id: V04
  recipient_or_mode: "Interior"
  self_reference: "私"
  address: "Not separately attested in confirmed first person"
  register: "Plain, short, self-critical; self-commands"
  under_stress: "Self-mocking, then blank"
  would_be_wrong: ["gloating", "long self-pity", "blaming classmates"]
  written_voice: B
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence: ["COTE:Y1V09:spine10:para0001 to COTE:Y1V09:spine10:para0027", "COTE:Y1V10:spine17:para0316 to COTE:Y1V10:spine17:para0323", "COTE:Y2V03:spine21:para0059 to COTE:Y2V03:spine21:para0064", "COTE:Y2V10:spine16:para1004 to COTE:Y2V10:spine16:para1008"]
  span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
abilities:
- {id: A01, capacity: "Reading people from small signs", demonstrated: true, limits: "Catches mood better than contrary argument; unreliable about Ayanokōji's intentions until told", willingness: "Freely for care; for winning, openly from Y2V09", evidence: ["COTE:Y1V04:spine39:para0055 to COTE:Y1V04:spine39:para0062", "COTE:Y2V09:spine15:para0376 to COTE:Y2V09:spine15:para0386", "COTE:Y2V12:spine17:para0262 to COTE:Y2V12:spine17:para0275", "COTE:Y3V02:spine18:para0175 to COTE:Y3V02:spine18:para0180", "COTE:Y3V02:spine18:para0203 to COTE:Y3V02:spine18:para0207"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: A02, capacity: "Building trust across classes and years", demonstrated: true, limits: "By the accounts of Ayanokōji, Kanzaki and Himeno, produces dependence and shallow candour in her own class", willingness: "Always", evidence: ["COTE:Y1V03:spine25:para0001 to COTE:Y1V03:spine25:para0012", "COTE:Y3V03:spine18:para0138", "COTE:Y2V07:spine12:para0354 to COTE:Y2V07:spine12:para0358", "COTE:Y3V05:spine12:para0804 to COTE:Y3V05:spine12:para0810"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: A03, capacity: "Inference, bluff and negotiation", demonstrated: true, limits: "Defeated by betrayal of trust, not by lack of wit", willingness: "Against rivals, within rules", evidence: ["COTE:Y1V04:spine39:para0041 to COTE:Y1V04:spine39:para0066", "COTE:Y2V10:spine16:para0942 to COTE:Y2V10:spine16:para0998", "COTE:Y3V01:spine15:para0365", "COTE:Y3V03:spine15:para0563 to COTE:Y3V03:spine15:para0582"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: A04, capacity: "Physical skill", demonstrated: true, limits: "Self-described clumsiness at sport", willingness: "Works at it", evidence: ["COTE:Y1V09:spine10:para0006", "COTE:Y2V09:spine15:para0105"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
stress:
- {load: "Rumours and the letter", observed_change: "Smiles and denies, then stays away from school", recovery: "About a week, after telling Ayanokōji; public confession", singular: false, evidence: ["COTE:Y1V09:spine14:para0054 to COTE:Y1V09:spine14:para0071", "COTE:Y1V09:spine16:para0300", "COTE:Y1V09:spine17:para0340 to COTE:Y1V09:spine17:para0417", "COTE:Y1V09:spine16:para0885 to COTE:Y1V09:spine16:para0982"], span: {valid_from: "Y1V09", valid_until: "Y1V09", closed_by: "Y1V09", evidence_through: "Y1V09"}}
- {load: "Defeat at the end of Year 1", observed_change: "Walks alone in the rain, self-blame, trembling", recovery: "Partial, through his promise", singular: false, evidence: ["COTE:Y1V11.5:spine14:para0952 to COTE:Y1V11.5:spine14:para0995", "COTE:Y1V11.5:spine14:para1117 to COTE:Y1V11.5:spine14:para1186"], span: {valid_from: "Y1V11.5", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V11.5"}}
- {load: "Class decline and hidden love", observed_change: "Avoids him, hides it from friends, weeps in the snow", recovery: "After Kyoto and the gym Sunday", singular: false, evidence: ["COTE:Y2V07:spine11:para0577 to COTE:Y2V07:spine11:para0586", "COTE:Y2V08:spine17:para0151 to COTE:Y2V08:spine17:para0188", "COTE:Y2V09:spine16:para0603 to COTE:Y2V09:spine16:para0657"], span: {valid_from: "Y2V04.5", valid_until: "Y2V09", closed_by: "Y2V09", evidence_through: "Y2V09"}}
- {load: "Engineered defeat and betrayal", observed_change: "Cannot think, loses, blames herself, falls ill and shuts herself in", recovery: "About two weeks; returns composed after 30 March", singular: true, evidence: ["COTE:Y2V12:spine18:para0302 to COTE:Y2V12:spine18:para0349", "COTE:Y2V12.5:spine12:para0297 to COTE:Y2V12.5:spine12:para0299", "COTE:Y2V12.5:spine12:para0397 to COTE:Y2V12.5:spine12:para0420", "COTE:Y2V12.5:spine20:para0746 to COTE:Y2V12.5:spine20:para0764"], span: {valid_from: "Y2V12", valid_until: "Y2V12.5", closed_by: "Y2V12.5", evidence_through: "Y2V12.5"}}
negative_constraints:
- {id: N01, unlikely: "Offers up a classmate for points or safety", basis: REFUSAL, scope: "All years and conditions seen", evidence: ["COTE:Y1V10:spine17:para0230 to COTE:Y1V10:spine17:para0239", "COTE:Y2V05:spine14:para0062 to COTE:Y2V05:spine14:para0075", "COTE:Y2V12.5:spine20:para0475 to COTE:Y2V12.5:spine20:para0488", "COTE:Y3V04:spine12:para0357"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: N02, unlikely: "Reminds someone of all she has done for them", basis: REPEATED_CHOICE_AGAINST, scope: "General; she foresees she might think it if not chosen", evidence: ["COTE:Y3V05:spine15:para0203 to COTE:Y3V05:spine15:para0210", "COTE:Y3V01:spine18:para0139"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: N03, unlikely: "Seeks revenge on those who wronged her", basis: REPEATED_CHOICE_AGAINST, scope: "Nagumo, Sakayanagi, Ryūen, Ayanokōji", evidence: ["COTE:Y1V09:spine18:para0064 to COTE:Y1V09:spine18:para0068", "COTE:Y1V11.5:spine14:para0432 to COTE:Y1V11.5:spine14:para0449", "COTE:Y2V04.5:spine13:para0154", "COTE:Y2V12.5:spine20:para0509"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: N04, unlikely: "Uses an expulsion to remove a rival in love", basis: REPEATED_CHOICE_AGAINST, scope: "Tempted once in Y2V10 and stopped, for the reasons given there: it is a bad move, she must act for the class and not from private feeling, and he will not refuse her even while he is with Kei, so she can overwrite it all; she knows this is low and does not mind. Restraint, not goodwill to Kei. Refused Ryūen's offer in Y2V09", evidence: ["COTE:Y2V09:spine18:para0299", "COTE:Y2V10:spine16:para1001 to COTE:Y2V10:spine16:para1014"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: N05, unlikely: "Breaks an exam rule for advantage", basis: REFUSAL, scope: "Even when an ally is in danger", evidence: ["COTE:Y3V03:spine15:para0572", "COTE:Y3V03:spine15:para0581 to COTE:Y3V03:spine15:para0582"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: N06, unlikely: "Calls Ayanokōji her boyfriend", basis: REPEATED_CHOICE_AGAINST, scope: "After 30 March", evidence: ["COTE:Y3V01:spine15:para0311", "COTE:Y3V01:spine18:para0072", "COTE:Y3V02:spine18:para0189"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
counterexamples:
- {id: X01, against: R02, conduct: "Tells seven classmates at a café of her love and weakness", resolution: "New from Y2V12.5; still leaves out the arrangement and the night", evidence: ["COTE:Y2V12.5:spine20:para0786 to COTE:Y2V12.5:spine20:para0798", "COTE:Y2V12.5:spine20:para0862 to COTE:Y2V12.5:spine20:para0869", "COTE:Y3V01:spine14:para0302"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: X02, against: R01, conduct: "Risks her classmates to warn Ayanokōji", resolution: "M03 outranked M01 once, after days of agony", evidence: ["COTE:Y2V04:spine18:para0092 to COTE:Y2V04:spine18:para0109"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
- {id: X03, against: R08, conduct: "Claims a right to use him", resolution: "Single case, after learning how she had been used; not repeated", evidence: ["COTE:Y2V12.5:spine20:para0540 to COTE:Y2V12.5:spine20:para0553"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: X04, against: R05, conduct: "Wounds Kei in April and does not apologise", resolution: "She does not name it as a wrong; Kei raises it herself in Y3V05", evidence: ["COTE:Y3V01:spine18:para0106 to COTE:Y3V01:spine18:para0174", "COTE:Y3V05:spine15:para0154 to COTE:Y3V05:spine15:para0165"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: X05, against: M02, conduct: "Says she would not help Kei", resolution: "New priority with a personal colouring; narration gives limited capacity as the reason", evidence: ["COTE:Y3V01:spine18:para0152 to COTE:Y3V01:spine18:para0169"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
scenario_permissions:
- {domain: "canonical encounter", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Dense evidence in all three years; select the state first", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "ordinary social", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Many low-stakes scenes; do not invent tastes", span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "high-stakes strategy", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: "R01, R06 and R07 have several occurrences; return branches", span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "intimate or romantic", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Only depicted feelings and conversations may be discussed. She is a school pupil: abstain from every sexual scenario and from describing 30 March", span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "R02, R03, R05 and R10 may travel as tendencies; expulsion, points and class loyalty supply much of the rest", span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abstention:
- {question: "Did some part of her go out into the Kyoto snow in order to be found?", missing_evidence: "Her later recollection calls it inevitable and the product of instinct that had not weighed the possibility; no plan is shown at the time", gate: null, would_resolve: "Interior narration from the night itself", evidence: ["COTE:Y2V08:spine17:para0151 to COTE:Y2V08:spine17:para0188", "COTE:Y2V09:spine18:para0307 to COTE:Y2V09:spine18:para0313"], span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
- {question: "What will she do about Shiina Hiyori?", missing_evidence: "No hostile word or act; the hatred is Kei's perception and Ichinose denies it; narration close to Kei says only that she does not mean to avoid competing", gate: null, would_resolve: "A scene between them, or interior narration that names her", evidence: ["COTE:Y3V05:spine15:para0216 to COTE:Y3V05:spine15:para0228"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Is she the watcher at the end of Y3V04?", missing_evidence: "Unnamed first person; strong circumstantial fit; Y3V05 says only that she heard", gate: null, would_resolve: "Named reference to the scene", evidence: ["COTE:Y3V04:spine20:para0282 to COTE:Y3V04:spine20:para0325", "COTE:Y3V05:spine15:para0197"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Would the alliance survive his open choice of someone else?", missing_evidence: "Never tested; she expects it to end some day", gate: null, would_resolve: "A policy decision after such news", evidence: ["COTE:Y3V01:spine14:para0367", "COTE:Y3V05:spine15:para0206 to COTE:Y3V05:spine15:para0210"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What would she do if one classmate had to be lost and no rescue existed?", missing_evidence: "She has always found or been given a way out; says she would go first", gate: null, would_resolve: "An exam that closes every exit", evidence: ["COTE:Y2V02:spine11:para0484"], span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "How much of her Y3 self is his doing?", missing_evidence: "Capacities predate him, occasions are his; the text supports both", gate: "Y1H-039", would_resolve: "Conduct against his interest under pressure", evidence: ["COTE:Y1V04:spine39:para0065 to COTE:Y1V04:spine39:para0066", "COTE:Y3V01:spine15:para0378 to COTE:Y3V01:spine15:para0379", "COTE:Y2V12.5:spine20:para0483 to COTE:Y2V12.5:spine20:para0502"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What is her dream after graduation, and how does she stand with her family now?", missing_evidence: "Mentioned, never described", gate: null, would_resolve: "Direct statement", evidence: ["COTE:Y1V04:spine35:para0042", "COTE:Y1V09:spine10:para0023"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
```

Use notes. Do not combine R06 and R09 into a hidden schemer: her limits (N01, N03, N04, N05) are as well attested as her skill. Do not combine R02 and R08 into helplessness: she rejects his terms on 30 March and sets her own. Consent then was consent to nearness and to an arrangement she shaped. It was not consent to the methods that had produced the situation, which she condemns in the same conversation.
