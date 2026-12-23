---
title: "Sakayanagi Arisu: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_SAKAYANAGI_ARISU
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Sakayanagi Arisu: reconstruction model

Sakayanagi Arisu is the former leader of the class that began as Class A. The model covers her conduct from Year 1 Volume 5 to her departure in Year 2 Volume 12.5. She does not appear on the page in Year 3, so there is no `@Y3V04` or `@Y3V05` state, and every span stops at `Y2V12.5`. Choose the state before using a rule: the loss of Kamuro Masumi changes R06 and R07 and leaves R01 to R04 in place. An open `valid_until` means that nothing seen has closed the item. It does not mean that the item is known to hold in Year 3.

```yaml
identity:
  character_id: COTE_CHAR_SAKAYANAGI_ARISU
  names: {ja: "坂柳有栖", romanized: "Sakayanagi Arisu", aliases: ["坂柳", "有栖", "姫さん", "有栖先輩"]}
  registry_entity_id: "classroom-of-the-elite:sakayanagi-arisu"
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_SAKAYANAGI_ARISU_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set; repository-derived only and not used by any rule", "illustrations: not inspected for this model"]
  inspection_lanes: [TEXT]
  interior_access: "Own narration: Y1V11 spine11, Y2V04.5 spine13. Close third person: parts of Y1V09, Y1V10, Y2V09.5, Y2V10, Y2V12, Y2V12.5. Otherwise seen by others, chiefly Ayanokoji Kiyotaka."
  analyst_exposure: "Y3V05 (author has read past every state; retrospective consistency only)"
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
  polity: "POLITY-SAKAYANAGI-ORIGIN (Class A)"
  role: "Faction head, then sole leader after Katsuragi's friend Totsuka is voted out (Y1V10)"
  self_conception: "Born genius whose task is to defeat a manufactured one; holds herself to have no friends, only people near her"
  dominant_tensions: ["boredom against the wish for one worthy opponent", "secrecy about Ayanokoji against the wish to be noticed by him"]
  changes_from_prior: []
  span: {valid_from: Y1V05, valid_until: Y1V11.5, closed_by: "Y1V11.5: Y2 state", evidence_through: Y1V11}
  evidence: ["COTE:Y1V05:spine46:para0119–0179", "COTE:Y1V09:spine16:para1086–1113", "COTE:Y1V11:spine20:para0560–0656"]
- id: S-Y2A
  selector: "@Y2V09.5"
  polity: "POLITY-SAKAYANAGI-ORIGIN (Class A)"
  role: "Unchallenged leader of a class with a large lead, coasting"
  self_conception: "Holds the top seat so that Ayanokoji will come to take it; treats all classmates as equal in her sight"
  dominant_tensions: ["from Y2V09.5: knowing she is in love against knowing he will not be moved", "professed even-handedness against visible reliance on Kamuro and hidden reliance on Yamamura"]
  changes_from_prior:
  - {what: "Recognises that she loves Ayanokoji", change_cause: KNOWLEDGE, evidence: ["COTE:Y2V09:spine17:para0451–0454", "COTE:Y2V09.5:spine14:para0960–0975"]}
  - {what: "Regards Ichinose as underestimated (Y2V02), and as dangerous (Y2V09)", change_cause: KNOWLEDGE, evidence: ["COTE:Y2V02:spine13:para1282", "COTE:Y2V09:spine17:para0469–0483"]}
  span: {valid_from: Y2V01, valid_until: Y2V10, closed_by: "Y2V10: Expulsion of Kamuro, Y2V10", evidence_through: Y2V10}
  evidence: ["COTE:Y2V06:spine17:para0087–0098", "COTE:Y2V08:spine16:para0291–0293", "COTE:Y2V09.5:spine14:para0899–0903"]
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-SAKAYANAGI-ORIGIN (Class A until the end of Y2)"
  role: "Leader without an attendant; then loser of a private wager (Y2V12); leaves the school on 31 March (Y2V12.5)"
  self_conception: "Someone who had a friend and did not know it; still a genius by birth, and author of her own departure (from Y2V12)"
  dominant_tensions: ["promise to Kamuro against a growing understanding of Hashimoto (Y2V12)", "duty to class against Ayanokoji's hidden wish (Y2V12)", "new care for individuals against carelessness of the collective"]
  changes_from_prior:
  - {what: "Names Kamuro as a friend", change_cause: KNOWLEDGE, evidence: ["COTE:Y2V10:spine18:para0154–0165"]}
  - {what: "Meets classmates one by one without an exam purpose", change_cause: DISPOSITION, evidence: ["COTE:Y2V12:spine13:para0758–0771"]}
  - {what: "Moves Yamamura from tool toward friend, and apologises", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V11:spine19:para0219–0236", "COTE:Y2V12.5:spine17:para0057", "COTE:Y2V12.5:spine17:para0158"]}
  - {what: "Regard for warmth and touch", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y1V11:spine11:para0059–0064", "COTE:Y1V11:spine20:para0654", "COTE:Y2V04.5:spine13:para0086–0089"]}
  - {what: "Would put Ayanokoji before the class", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y1V11.5:spine12:para0824", "COTE:Y2V12:spine20:para0247–0277"]}
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
  evidence: ["COTE:Y2V12:spine20:para0181–0191", "COTE:Y2V12.5:spine17:para0075–0077"]
history:
- {id: H01, event: "Watches the White Room children with her father, vows to prove genius inborn, takes up chess", occurred: "Childhood, 8 years 243 days before the Y1 sports festival", disclosed: "Y1V11; second viewpoint in V00", known_to_character: "Always", evidence: ["COTE:Y1V11:spine11:para0002–0074", "COTE:V00:spine42:para0004–0032", "COTE:Y1V05:spine46:para0119–0179"], span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: V00}}
- {id: H02, event: "Ayanokoji Atsuomi invited her into the White Room and was refused", occurred: "Childhood", disclosed: V00, known_to_character: UNKNOWN, evidence: ["COTE:V00:spine56:para0170–0173"], span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: V00}}
- {id: H03, event: "Catches Kamuro shoplifting and recruits her", occurred: "One week after entering school", disclosed: Y1V09, known_to_character: "From the event", evidence: ["COTE:Y1V09:spine14:para0167–0239"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V09}}
- {id: H04, event: "Expulsions of Totsuka (own class) and Yamauchi", occurred: Y1V10, disclosed: Y1V10, known_to_character: "Planned by her", evidence: ["COTE:Y1V10:spine18:para0120–0140", "COTE:Y1V10:spine18:para0936–0941"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}}
- {id: H05, event: "Wins the commander match through outside interference, loses the private replay", occurred: Y1V11, disclosed: Y1V11, known_to_character: "Same evening", evidence: ["COTE:Y1V11:spine20:para0499–0537", "COTE:Y1V11:spine20:para0560–0569"], span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11}}
- {id: H06, event: "Declares love to Ayanokoji and asks for no answer", occurred: "Y2V09.5, 26 December", disclosed: Y2V09.5, known_to_character: "Self-recognised shortly before", evidence: ["COTE:Y2V09.5:spine14:para0938–0947"], span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
- {id: H07, event: "Class comes last through Hashimoto's leak; lottery expels Kamuro", occurred: Y2V10, disclosed: Y2V10, known_to_character: "Suspected the leak during the exam and confirmed it the same day", evidence: ["COTE:Y2V10:spine17:para0075–0177", "COTE:Y2V10:spine17:para0339–0376"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}}
- {id: H08, event: "Stakes her place at school against Ryuen, then loses on purpose after deciphering Ayanokoji's message", occurred: "Y2V11 to Y2V12", disclosed: Y2V12, known_to_character: "Deciphered in the final round", evidence: ["COTE:Y2V11:spine20:para0286–0304", "COTE:Y2V12:spine20:para0209–0277"], span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V12}}
- {id: H10, event: "Holds off first-years hunting Ayanokoji on the island; he owes her a favour, spent at parting on a promise to meet again and on judging Hashimoto", occurred: "Y2V04; settled Y2V12.5", disclosed: Y2V04, known_to_character: "From the event", evidence: ["COTE:Y2V04:spine17:para0643–0663", "COTE:Y2V04:spine19:para0032–0033", "COTE:Y2V12.5:spine17:para0085–0130"], span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
- {id: H09, event: "Leaves the school", occurred: "31 March, Y2V12.5", disclosed: Y2V12.5, known_to_character: "Chosen", evidence: ["COTE:Y2V12.5:spine17:para0007–0009", "COTE:Y2V12.5:spine17:para0157–0160"], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
motives:
- id: M01
  motive: "Prove that genius is inborn by defeating Ayanokoji in person"
  protected_interest: "Her own standing as heir to superior genes, which must not lose to made children; her father's peace of mind (aim disclosed Y1V05, reasons Y1V11)"
  basis: SELF_REPORT
  yields_to: ["M02 from Y2V12, when she learns that he does not want her as opponent at the school"]
  span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: Y2V12.5}
  evidence: ["COTE:Y1V11:spine11:para0068–0074", "COTE:Y1V05:spine46:para0168", "COTE:Y2V12.5:spine17:para0105"]
- id: M02
  motive: "Be seen by, near to and matched with Ayanokoji in particular"
  protected_interest: "An exclusive relationship built on knowledge that others lack"
  basis: SELF_REPORT
  yields_to: ["Her own rule that an outcome must be her decision"]
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V12}
  evidence: ["COTE:Y1V05:spine46:para0161–0170", "COTE:Y1V09:spine16:para1091", "COTE:Y1V11:spine20:para0651", "COTE:Y2V09.5:spine14:para0941–0943", "COTE:Y2V12:spine19:para0034"]
- id: M03
  motive: "Escape boredom"
  protected_interest: "Interest and play"
  basis: SELF_REPORT
  yields_to: ["Avoiding last place once a contest is going badly"]
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V10}
  evidence: ["COTE:Y1V05:spine46:para0170", "COTE:Y1V09:spine16:para1113", "COTE:Y2V06:spine17:para0087", "COTE:Y2V10:spine17:para0021–0024"]
- id: M04
  motive: "Make good the loss of Kamuro and the use of Yamamura"
  protected_interest: "Friends she recognised late"
  basis: ENACTED
  yields_to: ["M02 in the final round (Y2V12), although she remembers both girls at that moment"]
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
  evidence: ["COTE:Y2V11:spine15:para0269–0271", "COTE:Y2V12:spine13:para0765", "COTE:Y2V12:spine20:para0139", "COTE:Y2V12:spine20:para0247–0250", "COTE:Y2V12.5:spine13:para0213", "COTE:Y2V12.5:spine17:para0158"]
- id: M05
  motive: "Keep Class A"
  protected_interest: "A throne from which to be challenged; not graduation privileges"
  basis: SELF_REPORT
  yields_to: [M02, M03]
  span: {valid_from: Y2V06, valid_until: Y2V12, closed_by: "Y2V12: Deliberate loss", evidence_through: Y2V10}
  evidence: ["COTE:Y2V06:spine17:para0087", "COTE:Y2V06:spine17:para0095–0098", "COTE:Y2V10:spine17:para0429"]
rules:
- id: R01
  revises: null
  trigger: "A sure but dull line and a riskier interesting line are both open, and she has a margin"
  appraisal: "Winning cheaply is without art; the opponent or the experiment is the point"
  competing_priorities: ["class advantage", "interest"]
  winning_priority: "Interest, while the lead can absorb the cost"
  response_family: ["declines the obvious counter", "tells officers little and smiles", "sets herself a harder target"]
  excludes: ["sincerely entering a bidding war (in Y2V01 she matches an offer only as a feint)", "grinding preparation meetings", "a frank account of the risk to anxious subordinates"]
  counterconditions: ["lead has gone and last place threatens: she turns to damage control", "a class-wide penalty would fall for no gain"]
  alternatives: ["Her restraint is ordinary cost-benefit sense and the talk of fun is style", "She hides plans because she suspects a leak"]
  characteristic_error: "Underrates how her coasting looks to those who need to win, and so breeds a defector"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V01 first-year recruitment", "Y2V06 absence from the sports festival", "Y2V10 tea meeting and thought of targeting Shiina"]
  evidence: ["COTE:Y2V01:spine14:para0620–0625", "COTE:Y2V06:spine17:para0084–0087", "COTE:Y2V10:spine15:para0061–0075", "COTE:Y2V10:spine17:para0014–0024"]
  counterevidence: ["COTE:Y2V10:spine17:para0092–0095", "COTE:Y2V05:spine16:para0018–0028", "COTE:Y2V01:spine14:para0637–0650"]
  disconfirmed_by: "With a comfortable lead and no other reason, she repeatedly takes the dull certain line and shows satisfaction in it"
  span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y2V10}
  tests: []
- id: R02
  revises: null
  trigger: "She is beaten within the rules"
  appraisal: "The question was who stands higher, and it has been answered"
  competing_priorities: ["pride", "truth of the result"]
  winning_priority: "Truth of the result"
  response_family: ["states the loss at once", "credits the winner", "corrects a record that flatters her"]
  excludes: ["excuses from accuracy rates, health or luck", "begging for terms", "reprisal against the winner"]
  counterconditions: ["outsiders have interfered: anger at the spoiled contest replaces acceptance", "the loss costs a person: she says the outcome is fair and hides distress"]
  alternatives: ["Graceful loss is itself a claim to superiority", "She concedes only what she can afford"]
  characteristic_error: "Treats a fair procedure as if it settled what the result means to her"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V11 library replay", "Y1V11.5 correction before the teachers", "Y2V09 exam", "Y2V10 survival exam", "Y2V12.5 refusal to beg"]
  evidence: ["COTE:Y1V11:spine20:para0563–0569", "COTE:Y1V11.5:spine12:para0653–0661", "COTE:Y2V09:spine17:para0417", "COTE:Y2V10:spine17:para0098–0101", "COTE:Y2V12.5:spine13:para0155–0160"]
  counterevidence: ["COTE:Y2V12.5:spine13:para0118", "COTE:Y1V11:spine20:para0533–0537", "COTE:Y2V10:spine18:para0108"]
  disconfirmed_by: "A fair defeat that she disputes, conceals or avenges"
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
  tests: []
- id: R03
  revises: null
  trigger: "Someone tries to expose, claim or explain Ayanokoji in front of her"
  appraisal: "He is hers to know, and others speak of him without right"
  competing_priorities: ["composure", "possession"]
  winning_priority: "Possession of the secret; composure usually survives"
  response_family: ["withholds with visible pleasure", "asserts older acquaintance", "corrects sharply; the cane strikes the floor"]
  excludes: ["trading his past for an advantage", "joining in gossip about him", "from Y2V09.5, setting others to watch him (in Year 1 she had Kamuro do so)"]
  counterconditions: ["teachers must be told part of it to protect him", "he is present and does not object; in Y2V08 she tells Kanzaki whose son he is without asking him first, to learn about Ishigami"]
  alternatives: ["She guards the secret only to keep the first claim on a victory", "Anger at Hashimoto was tactical pressure"]
  characteristic_error: "Assumes that knowledge of his childhood gives her knowledge of his wishes"
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V05 promise of silence", "Y1V11.5 teachers", "Y2V10 Hashimoto", "Y2V11 and Y2V12 Ryuen"]
  evidence: ["COTE:Y1V05:spine46:para0166–0168", "COTE:Y1V11.5:spine12:para0747–0750", "COTE:Y1V11.5:spine12:para0818–0820", "COTE:Y2V10:spine17:para0415–0425", "COTE:Y2V12:spine19:para0032–0035"]
  counterevidence: ["COTE:Y1V09:spine16:para1097–1105", "COTE:Y1V10:spine14:para0401", "COTE:Y2V08:spine16:para0385–0412"]
  disconfirmed_by: "She volunteers his history to a third party for class advantage"
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V12}
  tests: []
- id: R04
  revises: null
  trigger: "Someone humiliates her body or her standing before others"
  appraisal: "The slight must not be acknowledged now, and need not be forgotten"
  competing_priorities: ["dignity in public", "retaliation"]
  winning_priority: "Dignity at once; retaliation later if it can also amuse or serve"
  response_family: ["refuses a careless hand", "denies that anything happened", "smiles with cold eyes", "later deceives the offender with feigned affection and a false promise of votes, and brings about his expulsion (COTE:Y1V10:spine17:para0428–0519)"]
  excludes: ["public complaint", "tears or anger on the spot", "asking teachers for protection"]
  counterconditions: ["the other person is respectful: she accepts help and thanks them", "the offender is a leader whose rivalry she enjoys: she apologises for the teasing instead"]
  alternatives: ["Yamauchi was chosen because he was the weakest link, and the collision was a pretext"]
  characteristic_error: "Overpays a trivial offence and calls it natural selection"
  relationship_scope: general
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V08 collision and Y1V10 revenge", "Y1V07 kick denied"]
  evidence: ["COTE:Y1V08:spine12:para0234–0250", "COTE:Y1V10:spine18:para0936–0941", "COTE:Y1V07:spine26:para0195–0213"]
  counterevidence: ["COTE:Y2V08:spine14:para0097–0104"]
  disconfirmed_by: "A public humiliation answered at once with open complaint, or a Y2 slight of the same kind that she plainly lets go"
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V08}
  tests: []
- id: R05
  revises: null
  trigger: "She is asked whether a particular person matters to her"
  appraisal: "Attachment is a weakness and unlike her; the question can be answered by usefulness"
  competing_priorities: ["self-image", "accuracy"]
  winning_priority: "Self-image, at first"
  response_family: ["says that all are equal or that the person is nothing special", "reclassifies the bond as amusement or use", "goes still, looks away or omits the name"]
  excludes: ["spontaneous avowal in front of classmates", "an outburst of grief"]
  counterconditions: ["Ayanokoji presses her alone and names the thing", "distance, darkness or a telephone lowers the cost", "after Y2V12 she can say such things unasked to him"]
  alternatives: ["She lies knowingly to protect the person", "She truly has no preference and is talked into one"]
  characteristic_error: "Believes her own denial and builds a procedure on it"
  relationship_scope: [COTE_CHAR_KAMURO_MASUMI, COTE_CHAR_YAMAMURA_MIKI, COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V08 equal eyes", "Y2V09 Ichinose's question", "Y2V10 Hashimoto and Ayanokoji", "Y2V11 Yamamura's name avoided"]
  evidence: ["COTE:Y2V08:spine16:para0291–0293", "COTE:Y2V09:spine17:para0451–0454", "COTE:Y2V10:spine17:para0297–0300", "COTE:Y2V10:spine18:para0108–0125", "COTE:Y2V11:spine19:para0169–0173"]
  counterevidence: ["COTE:Y2V12:spine13:para0763–0775"]
  disconfirmed_by: "Before Y2V12, an unprompted statement to a classmate that someone matters to her"
  span: {valid_from: Y2V08, valid_until: Y2V11, closed_by: "Y2V11: Weakened by the Y2V11 meeting with Yamamura", evidence_through: Y2V12}
  tests: []
- id: R06
  revises: null
  trigger: "Her declared even-handedness is about to cost her the person she relies on"
  appraisal: "Something is wrong with the outcome, but she cannot say what"
  competing_priorities: ["stated fairness", "unacknowledged attachment"]
  winning_priority: "Attachment, by a technical ruling and without admission"
  response_family: ["bends the procedure by interpretation", "denies doing so", "accepts the result when the beneficiary refuses"]
  excludes: ["openly naming a favourite", "overriding the beneficiary's refusal"]
  counterconditions: ["no technical ground is available", "from Y2V12 the attachment is acknowledged, so the evasion should be weaker"]
  alternatives: ["She enforced a clear rule against stalling", "She judged Kamuro more useful than Yamamura and said so by action"]
  characteristic_error: "Spends another person's safety without noticing that they will understand"
  relationship_scope: [COTE_CHAR_KAMURO_MASUMI, COTE_CHAR_YAMAMURA_MIKI]
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V10 lottery"]
  evidence: ["COTE:Y2V10:spine17:para0141–0149", "COTE:Y2V10:spine17:para0177", "COTE:Y2V11:spine18:para0122–0130"]
  counterevidence: ["COTE:Y2V10:spine17:para0130–0131"]
  disconfirmed_by: "Source showing that she applied the same quick forfeiture to someone she did not value"
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V12}
  tests: []
- id: R07
  revises: null
  trigger: "A subordinate has betrayed the class and she has proof"
  appraisal: "He is transparent; the question is whether he will stop"
  competing_priorities: ["deterrence", "curiosity about him", "promise to Kamuro from Y2V10"]
  winning_priority: "A private exit offered first; punishment held in reserve"
  response_family: ["silent warning", "invites confession in private", "shows that she knows his habits", "defers judgment"]
  excludes: ["disorderly public search", "loss of temper over the betrayal itself", "forgiveness declared as complete"]
  counterconditions: ["Y1 factional rivals: she makes an example of them", "the betrayal has cost her Kamuro: she vows expulsion, then wavers after understanding him"]
  alternatives: ["Leniency preserved a useful piece", "Delay reflected lack of proof that could be used safely"]
  characteristic_error: "Overestimates how legible her mercy is to a frightened person"
  relationship_scope: [COTE_CHAR_HASHIMOTO_MASAYOSHI]
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V10 exam and classroom", "Y2V12 final round", "Y2V12.5 judgment entrusted to Ayanokoji"]
  evidence: ["COTE:Y2V10:spine17:para0075–0094", "COTE:Y2V10:spine17:para0376–0383", "COTE:Y2V12:spine20:para0164–0191", "COTE:Y2V12.5:spine17:para0122–0127"]
  counterevidence: ["COTE:Y1V10:spine18:para0134–0140", "COTE:Y2V10:spine17:para0450"]
  disconfirmed_by: "She exposes Hashimoto to the class, or she declares that Kamuro's promise is void"
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
  tests: []
- id: R08
  revises: null
  trigger: "Ayanokoji's wish reaches her as something hidden that only she can decipher"
  appraisal: "To have understood is already to be chosen, and also to be hurt"
  competing_priorities: ["class and promises", "her wish to stay and fight him", "his wish"]
  winning_priority: "His wish, once she can hold it as her own decision"
  response_family: ["tests the reading against alternatives", "acts at once and irrevocably", "claims authorship", "reports the pain later in plain words"]
  excludes: ["blaming him", "asking the class", "acting on an openly delivered order"]
  counterconditions: ["the request comes openly or through a third party's words: by her own statement she would have fought on"]
  alternatives: ["Submission dressed as choice", "Despair: with no opponent waiting, victory was worthless"]
  characteristic_error: "Treats the class's future as hers to spend"
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V12 final round"]
  evidence: ["COTE:Y2V12:spine20:para0209–0277", "COTE:Y2V12.5:spine13:para0094–0101", "COTE:Y2V12.5:spine17:para0075–0082"]
  counterevidence: ["COTE:Y2V09.5:spine14:para0986–0994"]
  disconfirmed_by: "Source showing that she would have lost anyway, or that she had been told openly"
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
  tests: []
- id: R09
  revises: null
  trigger: "She wants Ayanokoji's company or attention and no contest is at hand"
  appraisal: "A pretext will do, and small deceptions are part of the pleasure"
  competing_priorities: ["discretion", "contact"]
  winning_priority: "Contact in private, with care for his wish not to be noticed"
  response_family: ["brings sweets", "teases without signalling the joke", "stages small coincidences", "takes a physical risk she expects him to catch"]
  excludes: ["approaching him before a crowd without need", "pressing for an answer to a confession"]
  counterconditions: ["others are watching", "he signals serious business"]
  alternatives: ["Each visit is reconnaissance"]
  characteristic_error: "Is offended when he takes the joke literally"
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V04.5 deck", "Y2V06 Mont Blanc", "Y2V09.5 gift shop, cake and snow walk", "Y2V12 bedtime call"]
  evidence: ["COTE:Y2V04.5:spine13:para0105–0110", "COTE:Y2V06:spine17:para0029–0032", "COTE:Y2V06:spine17:para0102–0128", "COTE:Y2V09.5:spine14:para0637–0690", "COTE:Y2V09.5:spine14:para0744–0764", "COTE:Y2V09.5:spine14:para0851–0865", "COTE:Y2V12:spine13:para0732–0742"]
  counterevidence: ["COTE:Y2V09:spine17:para0430–0435"]
  disconfirmed_by: "Regular visits that turn out in narration to be purely instrumental"
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V12}
  tests: []
- id: R10
  revises: null
  trigger: "Someone she does not value can serve a plan or a game, or stands in her way"
  appraisal: "This person is a piece; what happens to them is part of the interest"
  competing_priorities: ["the plan or the amusement", "the person's safety and trust"]
  winning_priority: "The plan or the amusement"
  response_family: ["feigns affection or makes a false promise", "exposes or holds over them a secret", "names a false target", "threatens to have others expelled"]
  excludes: ["a written promise that could bind her", "remorse at the time"]
  counterconditions: ["the harm would fall on Ayanokoji: she keeps her promise to him", "after the loss of Kamuro she counts what she asked of Yamamura as cruel and gives Hashimoto a chance"]
  alternatives: ["Ordinary ruthlessness of a leader under expulsion rules"]
  characteristic_error: "Does not count the harm to the person used, or the resentment and fear it leaves"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Kamuro bound through her theft (Y1V01, told in Y1V09)", "Ichinose's past exposed to draw Ayanokoji out (Y1V09)", "Yamauchi deceived and expelled (Y1V10)", "Katsuragi named as decoy, Totsuka expelled, classmates threatened (Y1V10, Y1V11)", "thought of expelling Shiina to see whether Ayanokoji shows feeling (Y2V10)"]
  evidence: ["COTE:Y1V09:spine14:para0227–0234", "COTE:Y1V09:spine16:para1089–1093", "COTE:Y1V10:spine17:para0428–0519", "COTE:Y1V10:spine17:para0615", "COTE:Y1V10:spine18:para0129–0142", "COTE:Y1V10:spine18:para0185–0188", "COTE:Y1V11:spine18:para0475", "COTE:Y2V10:spine17:para0014–0024"]
  counterevidence: ["COTE:Y1V10:spine18:para0917–0920", "COTE:Y2V09.5:spine14:para0657–0699", "COTE:Y2V12:spine20:para0139", "COTE:Y2V12:spine20:para0184–0191"]
  disconfirmed_by: "In Year 1 she gives up a plan because it would hurt someone who does not interest her"
  span: {valid_from: Y1V01, valid_until: Y2V10, closed_by: "Y2V10: Weakened by the loss of Kamuro", evidence_through: Y2V12}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokoji was raised in the White Room", state: knows, route: "Saw him there as a child (disclosed Y1V05 and Y1V11)", from: "childhood", false_belief: false, evidence: ["COTE:Y1V11:spine11:para0041–0050", "COTE:Y1V05:spine46:para0161"], span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: Y1V11}}
- {id: K02, proposition: "She loves Ayanokoji", state: knows, route: "Ichinose's suggestion and her own reflection", from: "Between Y2V09 and Y2V09.5", false_belief: false, evidence: ["COTE:Y2V09:spine17:para0451–0454", "COTE:Y2V09.5:spine14:para0961–0964"], span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
- {id: K03, proposition: "All classmates are equal in her sight", state: believes, route: "Self-image", from: "Stated in Y2V08", false_belief: true, evidence: ["COTE:Y2V08:spine16:para0292", "COTE:Y2V10:spine17:para0105", "COTE:Y2V10:spine18:para0162–0165"], span: {valid_from: Y2V08, valid_until: Y2V10, closed_by: "Y2V10: Conversation after Kamuro's exit", evidence_through: Y2V10}}
- {id: K04, proposition: "Hashimoto leaks to rivals", state: knows, route: "Exam pattern, his recent talk and his point transfers", from: Y2V10, false_belief: false, evidence: ["COTE:Y2V10:spine17:para0075–0094", "COTE:Y2V10:spine17:para0339–0376"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}}
- {id: K05, proposition: "Ayanokoji hoped that Ryuen would be the one to stay", state: infers_correctly, route: "Deciphers a message carried by Ryuen and Hashimoto; he confirms it at parting", from: Y2V12, false_belief: false, evidence: ["COTE:Y2V12:spine20:para0209–0254", "COTE:Y2V12.5:spine17:para0070–0081"], span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
- {id: K06, proposition: "Ayanokoji wants her as his opponent in Year 3", state: believed, route: "Hope", from: Y1V11, false_belief: true, evidence: ["COTE:Y2V12:spine20:para0234–0239"], span: {valid_from: Y1V11, valid_until: Y2V12, closed_by: "Y2V12: The message", evidence_through: Y2V12}}
- {id: K07, proposition: "Ayanokoji passed off his own plan to her class as her parting advice", state: UNKNOWN, route: "Occurs after she has left", from: UNKNOWN, false_belief: false, evidence: ["COTE:Y2V12.5:spine17:para0163–0175"], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
relationships:
- {id: D01, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "High in his ability and in his catching her; none in his tenderness", leverage_and_dependence: "Holds his secret and will not spend it; from Y2V04 to Y2V12.5 holds a favour; depends on his regard", disclosure: "Highest of anyone; retracts lies to him", refusal_capacity: "Resists his advice openly, yields to his hidden wish (Y2V12)", modifies: ["R05: denial can be broken by him", "R08", "R09"], span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V12.5}, evidence: ["COTE:Y1V05:spine46:para0166–0168", "COTE:Y1V11:spine20:para0646–0656", "COTE:Y2V09.5:spine14:para0938–0947", "COTE:Y2V10:spine18:para0098–0174", "COTE:Y2V12.5:spine17:para0072–0153"]}
- {id: D02, toward: COTE_CHAR_KAMURO_MASUMI, trust: "Everyday reliance, incomplete confidence", leverage_and_dependence: "Began with knowledge of theft (told in Y1V09); became dependence for daily help", disclosure: "Half truths, teasing, one apology; from Y2V10, after the expulsion, she recognises a friendship, never told to her on the page", refusal_capacity: "Enjoys being refused by her", modifies: ["R06", "R07: adds a vow"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V12.5}, evidence: ["COTE:Y1V09:spine14:para0227", "COTE:Y1V10:spine17:para0419–0420", "COTE:Y2V10:spine16:para0543–0545", "COTE:Y2V10:spine18:para0040–0080", "COTE:Y2V10:spine18:para0165", "COTE:Y2V12.5:spine13:para0213–0215"]}
- {id: D03, toward: COTE_CHAR_YAMAMURA_MIKI, trust: "Relies on her secretly as an observer", leverage_and_dependence: "Gives recognition in return for spying; from Y2V11 owes her", disclosure: "Hidden from other aides; regret voiced to Hashimoto in Y2V12; direct apology shown only at the gate in Y2V12.5", refusal_capacity: "Avoids her when ashamed (Y2V11)", modifies: ["R05: omits her name"], span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}, evidence: ["COTE:Y2V04.5:spine13:para0317–0320", "COTE:Y2V11:spine19:para0169–0236", "COTE:Y2V12:spine20:para0137–0139", "COTE:Y2V12.5:spine17:para0057", "COTE:Y2V12.5:spine17:para0158"]}
- {id: D04, toward: COTE_CHAR_HASHIMOTO_MASAYOSHI, trust: "Never full; from Y2V10 knows that he insures himself", leverage_and_dependence: "Holds proof against him (from Y2V10)", disclosure: "Tells him that she understands him (Y2V12)", refusal_capacity: "Complete", modifies: ["R07"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V12.5}, evidence: ["COTE:Y1V07:spine26:para0152", "COTE:Y2V10:spine17:para0275–0460", "COTE:Y2V12:spine20:para0135–0191", "COTE:Y2V12:spine20:para0261–0277", "COTE:Y2V12.5:spine17:para0122–0127"]}
- {id: D05, toward: COTE_CHAR_ICHINOSE_HONAMI, trust: "Trusts her promises as a fact about her", leverage_and_dependence: "Used her theft in Y1V09; from Y2V02 seeks alliance and use", disclosure: "Candid warnings mixed with strategy", refusal_capacity: "Complete", modifies: [], span: {valid_from: Y1V07.5, valid_until: null, closed_by: null, evidence_through: Y2V09}, evidence: ["COTE:Y1V07.5:spine12:para0061–0068", "COTE:Y1V09:spine16:para0951", "COTE:Y2V02:spine13:para1226–1231", "COTE:Y2V04.5:spine13:para0156–0187", "COTE:Y2V09:spine17:para0430–0485"]}
- {id: D06, toward: COTE_CHAR_RYUEN_KAKERU, trust: "By Y2V12 respects his word", leverage_and_dependence: "Mutual wager (from Y2V11)", disclosure: "Hides the childhood; explains the message in Y2V12.5", refusal_capacity: "Will not beg", modifies: ["R02: adds encouragement of the winner"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V12.5}, evidence: ["COTE:Y1V07:spine26:para0144–0152", "COTE:Y1V07:spine26:para0213", "COTE:Y2V11:spine20:para0241–0304", "COTE:Y2V12.5:spine13:para0025", "COTE:Y2V12.5:spine13:para0084–0101", "COTE:Y2V12.5:spine13:para0171–0205"]}
- {id: D07, toward: COTE_CHAR_SAKAYANAGI_CHAIRMAN, trust: "Loving (disclosed Y1V11)", leverage_and_dependence: "Learns his unlisted number (Y1V11.5); steers what he may say", disclosure: "Partial", refusal_capacity: "Corrects him politely", modifies: [], span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: Y2V12.5}, evidence: ["COTE:Y1V11:spine11:para0063–0072", "COTE:Y1V11.5:spine12:para0268–0283", "COTE:Y2V12.5:spine17:para0029–0044"]}
- {id: D08, toward: "Her class as a body", trust: "Counts on obedience", leverage_and_dependence: "Her wins carry them; they cannot overrule her", disclosure: "Told neither the wager in advance nor the message afterwards (Y2V12 to Y2V12.5)", refusal_capacity: "Not consulted", modifies: ["R01", "R08"], span: {valid_from: Y2V05, valid_until: Y2V12.5, closed_by: "Y2V12.5: Withdrawal", evidence_through: Y2V12.5}, evidence: ["COTE:Y2V05:spine16:para0023–0028", "COTE:Y2V10:spine17:para0082–0085", "COTE:Y2V12.5:spine14:para0164", "COTE:Y2V12.5:spine14:para0179", "COTE:Y2V12.5:spine16:para0179"]}
ordinary_life:
- {id: P01, item: "Tea, cafes, new drinks and small cakes", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "With Kamuro, Ichinose, Ayanokoji, officers", occurrences: ["Y1V10", "Y2V04.5", "Y2V06", "Y2V09.5", "Y2V10"], evidence: ["COTE:Y1V10:spine17:para0387", "COTE:Y2V04.5:spine13:para0148", "COTE:Y2V06:spine17:para0031", "COTE:Y2V06:spine17:para0121", "COTE:Y2V09.5:spine14:para0827–0829", "COTE:Y2V10:spine15:para0062"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y2V10}}
- {id: P02, item: "Chess as an amusement, not to be spoiled by revenge", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Learned because of Ayanokoji (disclosed Y1V11)", occurrences: ["Y1V10", "Y1V11"], evidence: ["COTE:Y1V10:spine17:para0554", "COTE:Y1V11:spine20:para0604–0607"], span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: Y1V11}}
- {id: P03, item: "Her hat, which she calls her trademark", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Worn even on a windy deck", occurrences: ["Y1V09", "Y2V04.5", "Y2V09.5"], evidence: ["COTE:Y1V09:spine11:para0147–0150", "COTE:Y2V04.5:spine13:para0093–0100", "COTE:Y2V09.5:spine14:para0744"], span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
- {id: P04, item: "About eight hours' sleep; sleeps badly in shared rooms", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Self-report at camp", occurrences: ["Y2V11", "Y2V12"], evidence: ["COTE:Y2V11:spine15:para0238–0241", "COTE:Y2V12:spine13:para0732–0738"], span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V12}}
- {id: P05, item: "Literary fiction, at least Hesse", category: SITUATIONAL_CHOICE, audience_and_constraint: "Raised with Ayanokoji to make a point", occurrences: ["Y2V04.5"], evidence: ["COTE:Y2V04.5:spine13:para0078–0091"], span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V04.5}}
- {id: P06, item: "Moving slowly, sitting, sending others on errands", category: ACCOMMODATION, audience_and_constraint: "Disability; not a taste for idleness", occurrences: ["Y1V11", "Y2V02", "Y2V10"], evidence: ["COTE:Y1V11:spine20:para0628", "COTE:Y2V02:spine13:para1261–1265", "COTE:Y2V10:spine16:para0574–0577"], span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y2V10}}
- {id: P07, item: "Music, clubs, holidays, private hobbies", category: UNKNOWN, audience_and_constraint: "Not shown", occurrences: [], evidence: [], span: {valid_from: null, valid_until: null, closed_by: null, evidence_through: Y3V05}}
written_speech:
- id: V01
  recipient_or_mode: "Everyone, outward"
  self_reference: "私"
  address: "Surname with くん or さん; 真澄さん for Kamuro; お父様 for her father"
  register: "Polite です/ます and humble verbs, to enemies and subordinates alike; soft laugh フフ; greeting 御機嫌よう"
  under_stress: "Stays polite, shortens, trails into ellipsis; the cane marks anger"
  would_be_wrong: ["plain-form banter", "insults without a courteous frame", "pleading", "steady chess metaphor", "sadistic gloating as a tic"]
  written_voice: A
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ["COTE:Y1V05:spine46:para0161–0170", "COTE:Y1V10:spine17:para0399", "COTE:Y2V08:spine16:para0445–0447", "COTE:Y2V10:spine17:para0415–0418"]
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V10}
- id: V02
  recipient_or_mode: "Own narration"
  self_reference: "私"
  address: "お父様; surname with さん or くん"
  register: "Mostly polite narration, reflective, with a few plain forms"
  under_stress: UNKNOWN
  would_be_wrong: ["a cruder inner voice behind the manners"]
  written_voice: A
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ["COTE:Y1V11:spine11:para0002–0076", "COTE:Y2V04.5:spine13:para0143–0187"]
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
- id: V03
  recipient_or_mode: "Ayanokoji at decisive moments"
  self_reference: "私"
  address: "あなた, 綾小路くん"
  register: "A single plain statement, then courtesy again"
  under_stress: "Distance, darkness or a joke comes first"
  would_be_wrong: ["a long declaration", "asking for reassurance"]
  written_voice: A
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ["COTE:Y2V09.5:spine14:para0938–0947", "COTE:Y2V12:spine20:para0273", "COTE:Y2V12.5:spine17:para0075–0077"]
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
abilities:
- {id: A01, capacity: "Reading opponents and habits in deduction contests", demonstrated: true, limits: "Hidden leaks; motives formed by love; her own feelings", willingness: "High when interested, low when bored", evidence: ["COTE:Y2V12:spine19:para0352–0353", "COTE:Y2V12:spine20:para0135–0141", "COTE:Y2V10:spine17:para0075–0097"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V12}}
- {id: A02, capacity: "Chess at a level close to Ayanokoji's", demonstrated: true, limits: "She rates him slightly higher when it counts", willingness: "For pleasure", evidence: ["COTE:Y1V11:spine20:para0560–0569", "COTE:Y1V11:spine20:para0600–0604"], span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11}}
- {id: A03, capacity: "Building a covert network", demonstrated: true, limits: "Depends on people whom she does not inform about one another", willingness: "High", evidence: ["COTE:Y2V04.5:spine13:para0278–0282", "COTE:Y2V04.5:spine13:para0317–0320", "COTE:Y2V12:spine13:para0745–0747"], span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V12}}
- {id: A04, capacity: "Physical exertion", demonstrated: false, limits: "Walks with a cane; exempt from athletics; cause unnamed", willingness: "Takes small risks for fun; will not be pitied", evidence: ["COTE:Y1V05:spine14:para0013–0015", "COTE:Y2V02:spine13:para1261–1265", "COTE:Y2V09.5:spine14:para0851–0865"], span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
stress:
- {load: "Adult interference with the match she had waited for", observed_change: "Open indignation, politeness kept", recovery: "Same evening, by replaying the game", singular: true, evidence: ["COTE:Y1V11:spine20:para0499–0501", "COTE:Y1V11:spine20:para0533–0569"], span: {valid_from: Y1V11, valid_until: Y1V11, closed_by: "Y1V11: Replay", evidence_through: Y1V11}}
- {load: "Ayanokoji pushes her down on his bed, says that nobody will come, starts his camera and reaches for her collar, to secure her silence by threat", observed_change: "Hesitation, a swallowed breath, bravado, then stillness; the stillness is under threat and is not consent", recovery: "Teases him within the hour; no account of what she felt", singular: true, evidence: ["COTE:Y2V06:spine17:para0168–0219", "COTE:Y2V12.5:spine17:para0134–0136"], span: {valid_from: Y2V06, valid_until: Y2V06, closed_by: "Y2V12.5: He stops; he keeps a photograph of her as insurance until Y2V12.5", evidence_through: Y2V12.5}}
- {load: "Loss of Kamuro and shame toward Yamamura", observed_change: "Inattention, denial, avoidance, feet that will not move", recovery: "Partial, helped by Ayanokoji and by the talk with Yamamura", singular: true, evidence: ["COTE:Y2V10:spine18:para0098–0174", "COTE:Y2V11:spine19:para0169–0236"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V11}}
- {load: "Understanding that Ayanokoji did not want her to stay", observed_change: "Closed eyes against tears; by her own account half a day in bed", recovery: "Packs, thanks people, makes plans", singular: true, evidence: ["COTE:Y2V12:spine20:para0245–0256", "COTE:Y2V12.5:spine13:para0101", "COTE:Y2V12.5:spine13:para0157"], span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
negative_constraints:
- {id: N01, unlikely: "Begging to be let off a stake she agreed to", basis: REFUSAL, scope: "Any fair wager", evidence: ["COTE:Y2V12.5:spine13:para0155–0160"], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
- {id: N02, unlikely: "Telling other students about the White Room", basis: REPEATED_CHOICE_AGAINST, scope: "Students; two teachers received a partial account. Kanzaki learned from her, with Ayanokoji present, whose son he is (COTE:Y2V08:spine16:para0395–0410); Ryuen that she knew him as a child (COTE:Y2V11:spine20:para0262–0265)", evidence: ["COTE:Y1V05:spine46:para0166–0168", "COTE:Y2V12:spine19:para0034"], span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V12}}
- {id: N03, unlikely: "Offering illness, luck or a traitor to the class as an excuse for a defeat", basis: REPEATED_CHOICE_AGAINST, scope: "Public concessions; to Ayanokoji alone she denies that lack of ability lost Y2V10 (COTE:Y2V10:spine18:para0108)", evidence: ["COTE:Y2V09:spine17:para0417", "COTE:Y2V10:spine17:para0098–0101"], span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V10}}
- {id: N04, unlikely: "Accepting help offered with contempt", basis: REFUSAL, scope: "One clear case; polite help is accepted", evidence: ["COTE:Y1V08:spine12:para0236–0241", "COTE:Y2V08:spine14:para0098–0100"], span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y2V08}}
- {id: N05, unlikely: "Asking Ayanokoji to win for her", basis: REFUSAL, scope: "Declines to call in the favour on the eve of the exam", evidence: ["COTE:Y2V12:spine13:para0801–0810"], span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}}
counterexamples:
- {id: X01, against: R01, conduct: "Votes safely and quickly in the unanimity exam", resolution: "A clear lead and class morale made the dull line costless; the narration notes that she would expel if cornered", evidence: ["COTE:Y2V05:spine16:para0018–0031"], span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V05}}
- {id: X02, against: R04, conduct: "Takes Tokito's hand after a fall and thanks him", resolution: "He was careful and not contemptuous; Ayanokoji suspects that even the fall may have been planned, which stays open", evidence: ["COTE:Y2V08:spine14:para0094–0104", "COTE:Y2V08:spine14:para0119–0122"], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}}
- {id: X03, against: R05, conduct: "Tells Ayanokoji unasked that she wishes she had known Kamuro better", resolution: "After the loss, private, late at night; marks change", evidence: ["COTE:Y2V12:spine13:para0763–0775"], span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}}
- {id: X04, against: R03, conduct: "Threatens to publish Ayanokoji's past if he will not play", resolution: "He calls the bluff and she admits that she knew he would", evidence: ["COTE:Y1V09:spine16:para1097–1105"], span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}}
- {id: X05, against: M01, conduct: "Says in Y1V05 that she had not expected to meet Ayanokoji again, and in Y1V11 that she had always been certain of it", resolution: "The two self-reports conflict; use neither alone", evidence: ["COTE:Y1V05:spine46:para0161", "COTE:Y1V11:spine18:para0120"], span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y1V11}}
- {id: X06, against: "the reading that she uses everyone", conduct: "Helps Sanada choose a present and keeps his secret", resolution: "Ordinary goodwill, mixed with a joke on Ayanokoji", evidence: ["COTE:Y2V09.5:spine14:para0657–0699"], span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
scenario_permissions:
- {domain: "Canonical encounter, Y1 to Y2V12.5", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Direct motive access and varied conduct; choose the state first", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Any encounter after 31 March of Y2, including a visit to Kamuro", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "She is not seen again", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Ordinary social", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Tea, gifts, jokes and walks are shown with few companions", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "High-stakes strategy", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Many contests; the final choice was singular and should not be generalised", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Intimate or romantic", permission: STRUCTURAL_ONLY, voice_permission: VOICE_ABSTAIN, reason: "Depicted boundary only: recognition, one confession, a joke about a kiss, an embrace. No sexual scenarios involving a minor under any setting", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_ABSTAIN, reason: "R01, R02 and R05 may be described abstractly; her conduct depends on a rule-bound game with one chosen opponent", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
- {question: "What is her illness, and how will it develop?", missing_evidence: "Never named", gate: null, would_resolve: "A statement in source", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Did she visit Kamuro, and what passed between them?", missing_evidence: "Intention only", gate: Y2H-006, would_resolve: "A later scene", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "What did she ask of her father?", missing_evidence: "Interrupted conversation in Y2V12.5", gate: Y2H-006, would_resolve: "Disclosure in a later volume", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "What did she and Yamamura say to each other?", missing_evidence: "The scene ends as she approaches", gate: null, would_resolve: "A later account by either", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "What is the weakness she meant to give Ayanokoji, and did she succeed?", missing_evidence: "Statement of intent only", gate: null, would_resolve: "A scene in which he acts on it", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Would she have expelled Hashimoto had she won?", missing_evidence: "Her thoughts leave both outcomes open", gate: null, would_resolve: "None expected", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```

## Notes for users

R06 and R08 rest on one event each. They explain the two most important decisions in the record, but they are not habits. R04 is weaker in Year 2 than in Year 1.

Bounded voice realization is derivative work. It never counts as evidence, and it must follow V01 rather than a general idea of an elegant villain.
