---
title: "Shinohara Satsuki: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_SHINOHARA_SATSUKI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Shinohara Satsuki: operational model

Shinohara Satsuki is a student of the class led by Horikita Suzune until her expulsion at the end of Year 3 Volume 4. The main selector is what kind of slight she meets. An unfair burden makes her argue in the open. A verdict on her own worth makes her hide the hurt, declare herself expendable, or, in one exam where she held power over Kushida Kikyō, dominate. Rules drawn from that exam are marked as local to it. `@Y3V05` contains only what others say of her.

```yaml
identity:
  character_id: COTE_CHAR_SHINOHARA_SATSUKI
  names: {ja: "篠原さつき", romanized: "Shinohara Satsuki", aliases: ["篠原", "篠原さん", "さつき"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_SHINOHARA_SATSUKI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set and not used", "Y3V05 contains reports about her and no scene of hers"]
  inspection_lanes: [TEXT]
  interior_access: "Direct narrated interior in Y3V04 spine17; Matsushita Chiaki's view in Y1V11.5 spine16; otherwise her own speech and attribution, mostly by Ayanokōji Kiyotaka"
  analyst_exposure: "Y3V05 text searched by name; all named scenes read"
envelope:
  behavioral_breadth: robust
  temporal_continuity: present
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: present
  stress: robust
  written_voice: unprofiled
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-HORIKITA (Class D; the class before Horikita Suzune's leadership was settled)"
  role: "Outspoken girl with a following of her own, close to Karuizawa Kei and below her in influence"
  self_conception: "Entitled to fairness; privately about as likely to fail as Ike Kanji"
  dominant_tensions: ["Open fighter with borrowed backing", "Interest in Ike against how friends rate him and how he insults her"]
  changes_from_prior:
  - {what: "Admits that she too must work harder", change_cause: CONTEXT, evidence: ["COTE:Y1V11.5:spine13:para0112 to COTE:Y1V11.5:spine13:para0118"]}
  span: {valid_from: "Y1V03", valid_until: "Y2V01", closed_by: "Y2V01", evidence_through: "Y1V11.5"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-HORIKITA (from Class D upward during the year)"
  role: "Ike's girlfriend (from Y2V04.5); member of Karuizawa's and Matsushita's circle; improving student (from Y2V09)"
  self_conception: "From someone who should be written off to someone chosen (Y2V03); from Y2V05 publicly ranked low by a former confidante"
  dominant_tensions: ["Wish to contribute against sense of being dead weight", "From Y2V05: forgiveness of friends against unfinished injury from Kushida"]
  changes_from_prior:
  - {what: "Accepts Ike after the attack on her group", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V03:spine17:para0510 to COTE:Y2V03:spine17:para0560", "COTE:Y2V04.5:spine11:para0272 to COTE:Y2V04.5:spine11:para0273"]}
  - {what: "Kushida exposes and joins the mockery of her looks; lasting hostility begins", change_cause: KNOWLEDGE, evidence: ["COTE:Y2V05:spine17:para0701 to COTE:Y2V05:spine17:para0711", "COTE:Y2V06:spine12:para0340 to COTE:Y2V06:spine12:para0363"]}
  - {what: "Begins to study with some success", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V09:spine16:para0018 to COTE:Y2V09:spine16:para0036"]}
  span: {valid_from: "Y2V02", valid_until: "Y3V03", closed_by: "Y3V01", evidence_through: "Y2V09"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-HORIKITA (Class A)"
  role: "Self-appointed representative of her class's four in the mixed exam group"
  self_conception: "The one now in charge, and still inferior to Kushida in face, mind and body"
  dominant_tensions: ["Control against no relief from it", "Safety for herself and Ike against class loyalty", "Love for Ike against his gaze at Kushida"]
  changes_from_prior:
  - {what: "Holds power over Kushida's survival for the first time", change_cause: ROLE, evidence: ["COTE:Y3V04:spine13:para0046 to COTE:Y3V04:spine13:para0108", "COTE:Y3V04:spine17:para0154 to COTE:Y3V04:spine17:para0184"]}
  - {what: "Existing hostility is inflamed by Ayanokōji's planned slights and Ike's conduct", change_cause: CONTEXT, evidence: ["COTE:Y3V04:spine20:para0118 to COTE:Y3V04:spine20:para0128", "COTE:Y3V04:spine16:para0040"]}
  - {what: "Her sense of inferiority is narrated directly", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y3V04:spine17:para0170 to COTE:Y3V04:spine17:para0177"]}
  span: {valid_from: "Y3V04", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "None: expelled"
  role: "Absent; spoken about"
  self_conception: UNKNOWN
  dominant_tensions: ["LIMITATION: reports only, chiefly by Wang Mei-Yu, Horikita and Ayanokōji"]
  changes_from_prior:
  - {what: "Expelled as last in tokens", change_cause: CONTEXT, evidence: ["COTE:Y3V04:spine20:para0133 to COTE:Y3V04:spine20:para0134"]}
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Demands a proper toilet through a day of open quarrel; it is rented after Hirata Yōsuke argues the case", occurred: "Y1V03", disclosed: "Y1V03", known_to_character: "Y1V03", evidence: ["COTE:Y1V03:spine15:para0148 to COTE:Y1V03:spine15:para0176", "COTE:Y1V03:spine17:para0052 to COTE:Y1V03:spine17:para0078", "COTE:Y1V03:spine17:para0521"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y1V03"}}
- {id: H02, event: "A posted rumour claims she prostituted herself in middle school; she denies it and nothing shown supports it", occurred: "Y1V09", disclosed: "Y1V09", known_to_character: "Y1V09", evidence: ["COTE:Y1V09:spine16:para0333", "COTE:Y1V09:spine16:para0357 to COTE:Y1V09:spine16:para0371"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y1V09"}}
- {id: H03, event: "Hides after seeing Komiya Kyōgo and Kinoshita Minori pushed down a slope", occurred: "Y2V03", disclosed: "Y2V03", known_to_character: "Did not see who did it", evidence: ["COTE:Y2V03:spine17:para0236 to COTE:Y2V03:spine17:para0260"], span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y2V03"}}
- {id: H04, event: "Kushida, in whom she had confided, calls her ugly before the class and names friends who laughed", occurred: "Y2V05", disclosed: "Y2V05", known_to_character: "Y2V05", evidence: ["COTE:Y2V05:spine17:para0701 to COTE:Y2V05:spine17:para0711"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: H05, event: "Withholds Kushida's tokens, forces her to bow, pays ten of thirty-four, is expelled", occurred: "Y3V04", disclosed: "Y3V04", known_to_character: "Knows her acts and the result; not shown learning of Ayanokōji's design", evidence: ["COTE:Y3V04:spine17:para0154 to COTE:Y3V04:spine17:para0187", "COTE:Y3V04:spine19:para0276 to COTE:Y3V04:spine19:para0278", "COTE:Y3V04:spine19:para0315", "COTE:Y3V04:spine20:para0133 to COTE:Y3V04:spine20:para0134"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
motives:
- {id: M01, motive: "Fair treatment for herself and those who cannot win by merit", protected_interest: "Dignity of the weaker part of the class", basis: ENACTED, yields_to: ["Karuizawa's contrary view", "Physical intimidation", M03], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V04"}, evidence: ["COTE:Y1V03:spine17:para0073 to COTE:Y1V03:spine17:para0076", "COTE:Y1V05:spine18:para0040 to COTE:Y1V05:spine18:para0057", "COTE:Y3V04:spine13:para0286 to COTE:Y3V04:spine13:para0293"]}
- {id: M02, motive: "Be valued without being ranked, especially by Ike and her friends", protected_interest: "Sense of worth", basis: ENACTED, yields_to: ["A sincere apology"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V04"}, evidence: ["COTE:Y1V11.5:spine13:para0113 to COTE:Y1V11.5:spine13:para0116", "COTE:Y2V02:spine13:para0797 to COTE:Y2V02:spine13:para0810", "COTE:Y3V04:spine17:para0126 to COTE:Y3V04:spine17:para0131", "COTE:Y3V04:spine17:para0170 to COTE:Y3V04:spine17:para0177"]}
- {id: M03, motive: "Keep herself and Ike from expulsion", protected_interest: "Their shared school life", basis: ENACTED, yields_to: ["Fear of burdening Ike, in Y2V03"], span: {valid_from: "Y2V03", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}, evidence: ["COTE:Y2V09.5:spine14:para0292 to COTE:Y2V09.5:spine14:para0294", "COTE:Y3V04:spine17:para0182 to COTE:Y3V04:spine17:para0184", "COTE:Y3V04:spine17:para0264"]}
- {id: M04, motive: "Make Kushida acknowledge the injury and stay beneath her", protected_interest: "Repair of public humiliation", basis: SELF_REPORT, yields_to: ["Risk of being seen by other classes"], span: {valid_from: "Y3V04", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}, evidence: ["COTE:Y3V04:spine17:para0155 to COTE:Y3V04:spine17:para0190", "COTE:Y3V04:spine17:para0211 to COTE:Y3V04:spine17:para0214"]}
rules:
- id: R01
  revises: null
  trigger: "A plan or rule puts discomfort or loss on girls, weaker students or her own group"
  appraisal: "This is unfair and nobody else will say it"
  competing_priorities: [M01, "Class advantage", "Standing with the leaders"]
  winning_priority: M01
  response_family: ["Objects early and aloud", "Appeals to a fair-minded organiser over her opponent's head", "Looks for a stronger girl's backing"]
  excludes: ["Silent resentment while the plan passes", "Technical counter-plan with figures"]
  counterconditions: ["Karuizawa disagrees: she cannot oppose her openly", "A dominant boy shouts her down with others behind him: she stops", "She profits from the unfair arrangement herself"]
  alternatives: ["Continues alone, pleading rather than commanding"]
  characteristic_error: "Turns a sound complaint into a quarrel about persons; when a girl is the victim she can be unfair herself, as in Y1V03, where she called the boys thieves without proof, had three of them body-searched and shut them out of half the camp"
  relationship_scope: "Boys of the class, Horikita, teachers"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03", "Y1V05", "Y1V11", "Y2V06"]
  evidence: ["COTE:Y1V03:spine17:para0052 to COTE:Y1V03:spine17:para0078", "COTE:Y1V05:spine18:para0040 to COTE:Y1V05:spine18:para0061", "COTE:Y1V11:spine13:para0266 to COTE:Y1V11:spine13:para0272", "COTE:Y2V06:spine12:para0340 to COTE:Y2V06:spine12:para0361"]
  counterevidence: ["COTE:Y1V03:spine17:para0062 to COTE:Y1V03:spine17:para0069", "COTE:Y1V03:spine33:para0019 to COTE:Y1V03:spine33:para0027", "COTE:Y1V03:spine33:para0148 to COTE:Y1V03:spine33:para0157", "COTE:Y1V03:spine33:para0240 to COTE:Y1V03:spine33:para0248"]
  disconfirmed_by: "Several costly class plans that she privately thinks unfair and leaves unchallenged"
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V06"}
  tests: ["A leader assigns the least able students to the worst duty"]
- id: R02
  revises: null
  trigger: "An opponent gives a sincere apology or admits weakness"
  appraisal: "Then I can admit mine"
  competing_priorities: [M02, "Winning the quarrel"]
  winning_priority: M02
  response_family: ["Apologises back", "Admits fear or a similar failing", "Tries the thing she refused"]
  excludes: ["Exploiting the admission", "Prolonging the feud for its own sake"]
  counterconditions: ["The apology is formal, smiling or comes with a justification: she attacks it"]
  alternatives: ["Protests first, then settles when a trusted person soothes her"]
  characteristic_error: "Judges sincerity by manner alone"
  relationship_scope: "Ike, Karuizawa, Matsushita, Mori Nene; excludes Kushida after Y2V05"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03", "Y1V11.5", "Y2V06"]
  evidence: ["COTE:Y1V03:spine19:para0145 to COTE:Y1V03:spine19:para0150", "COTE:Y1V03:spine19:para0187 to COTE:Y1V03:spine19:para0190", "COTE:Y1V11.5:spine13:para0108 to COTE:Y1V11.5:spine13:para0118", "COTE:Y2V06:spine14:para1109 to COTE:Y2V06:spine14:para1112"]
  counterevidence: ["COTE:Y2V06:spine14:para1035 to COTE:Y2V06:spine14:para1042"]
  disconfirmed_by: "She punishes a friend after an apology she believes"
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V06"}
  tests: ["A friend confesses to a careless remark about her"]
- id: R03
  revises: null
  trigger: "She is hurt by someone whose regard she wants"
  appraisal: "I must not let it show"
  competing_priorities: [M02, "Saving face"]
  winning_priority: "Saving face"
  response_family: ["Denies or laughs it off to others", "Coldness and silence", "Sarcastic concession", "Later, a pointed question"]
  excludes: ["Calmly naming the hurt at once", "Confiding again in the person who hurt her"]
  counterconditions: ["Alone with Ike and very frightened or angry: it bursts out", "A mediator arranges a meeting", "The insult comes from someone whose regard she does not seek, as Ayanokōji in Y3V04: she says aloud that it hurt and that it is unfair"]
  alternatives: ["Returns insult for insult"]
  characteristic_error: "The person concerned does not learn how much it hurt"
  relationship_scope: "Ike before and during couplehood, friends"
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V07.5", "Y2V02", "Y2V06 (open coldness rather than concealment)"]
  evidence: ["COTE:Y1V07.5:spine12:para0881 to COTE:Y1V07.5:spine12:para0887", "COTE:Y2V02:spine13:para0748 to COTE:Y2V02:spine13:para0769", "COTE:Y2V06:spine12:para0171 to COTE:Y2V06:spine12:para0178"]
  counterevidence: ["COTE:Y3V04:spine17:para0126 to COTE:Y3V04:spine17:para0132", "COTE:Y3V04:spine13:para0262", "COTE:Y3V04:spine13:para0286 to COTE:Y3V04:spine13:para0316"]
  disconfirmed_by: "She states a fresh hurt plainly and calmly, in company, on several occasions"
  span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: ["Ike forgets a promise in front of her friends"]
- id: R04
  revises: null
  trigger: "She believes that keeping her will cost people she cares about"
  appraisal: "I am expendable; being weighed is worse than being left"
  competing_priorities: [M03, "Not being a burden"]
  winning_priority: "Not being a burden"
  response_family: ["Declares herself finished", "Argues the benefit of losing her", "Tells the helper to look after himself"]
  excludes: ["Offering another person in her place", "Asking outright to be saved"]
  counterconditions: ["Someone insists without calculating: she scolds and accepts", "She holds means of her own, as in Y3V04"]
  alternatives: ["Tries to be useful in a small role"]
  characteristic_error: "Treats a low estimate of herself as a fact others share"
  relationship_scope: "Ike and his friends"
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V03"]
  evidence: ["COTE:Y2V03:spine17:para0510 to COTE:Y2V03:spine17:para0560", "COTE:Y2V09:spine16:para0036"]
  counterevidence: ["COTE:Y2V03:spine17:para0505 to COTE:Y2V03:spine17:para0507", "COTE:Y2V03:spine17:para0536", "COTE:Y3V04:spine17:para0182 to COTE:Y3V04:spine17:para0184"]
  disconfirmed_by: "In comparable danger without resources she demands others' sacrifice"
  span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: ["Her group could pass if she withdrew"]
- id: R05
  revises: null
  trigger: "She holds formal control over Kushida's survival while Ike's attention or others' preference goes to Kushida"
  appraisal: "I cannot beat her in what she is; I can keep her under me"
  competing_priorities: [M03, M04, "Class loyalty", "Restraint"]
  winning_priority: M04
  response_family: ["Withholds what is owed under a reason of strategy", "Leading questions with two bad answers", "Degrades her: makes her prostrate herself for tokens that are already hers and keeps her down longer, which Ike says is close to bullying", "Watches her constantly"]
  excludes: ["Relief or generosity once Kushida submits", "Admitting to outsiders that it is personal"]
  counterconditions: ["Outsiders approach: she withdraws and repairs the appearance", "Refusal would look unreasonable before witnesses: pays in part"]
  alternatives: ["Uses the threat of exposing Kushida"]
  characteristic_error: "Fixation on Kushida outgrows the calculation of her own safety"
  relationship_scope: "Kushida only; do not generalize to other girls"
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V04 selection (seeks the control; no intent to cheat yet)", "Y3V04 tent", "Y3V04 goal"]
  evidence: ["COTE:Y3V04:spine13:para0046 to COTE:Y3V04:spine13:para0106", "COTE:Y3V04:spine17:para0154 to COTE:Y3V04:spine17:para0190", "COTE:Y3V04:spine17:para0259 to COTE:Y3V04:spine17:para0265", "COTE:Y3V04:spine19:para0257 to COTE:Y3V04:spine19:para0278"]
  counterevidence: ["COTE:Y3V04:spine13:para0107", "COTE:Y3V04:spine13:para0629 to COTE:Y3V04:spine13:para0633"]
  disconfirmed_by: "With the same power and provocation she pays Kushida in full and on time"
  span: {valid_from: "Y3V04", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
  tests: ["Counterfactual inside the exam: Ike openly keeps his distance from Kushida"]
- id: R06
  revises: null
  trigger: "Ike is discouraged, tired or losing his temper"
  appraisal: "He needs steadying and I can do that"
  competing_priorities: ["Her own irritation", M03]
  winning_priority: "Steadying him"
  response_family: ["Takes his hand or slows to his pace", "Scolds him back to work", "Praises the attempt"]
  excludes: ["Disowning him or running him down in earnest to third parties once they are a couple; light teasing before others is normal", "Leaving him to it"]
  counterconditions: ["Kushida is the subject: she attacks instead", "She has been insulted past her limit herself"]
  alternatives: ["Pokes or taps him, half playful"]
  characteristic_error: "Corrects him physically and before others"
  relationship_scope: "Ike from Y2V04.5"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V09", "Y2V10", "Y3V04"]
  evidence: ["COTE:Y2V09:spine16:para0028 to COTE:Y2V09:spine16:para0033", "COTE:Y2V10:spine14:para0098", "COTE:Y3V04:spine13:para0261 to COTE:Y3V04:spine13:para0268", "COTE:Y3V04:spine16:para0084"]
  counterevidence: ["COTE:Y3V04:spine13:para0685 to COTE:Y3V04:spine13:para0687"]
  disconfirmed_by: "She repeatedly ignores or belittles his distress when Kushida is not involved"
  span: {valid_from: "Y2V04.5", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
  tests: ["Ike fails a test he studied for"]
knowledge:
- {id: K01, proposition: "Kushida is two-faced and mocked her", state: "Knows; expects hidden malice in everything Kushida does", route: "Public exposure", from: "Y2V05", false_belief: false, evidence: ["COTE:Y2V05:spine17:para0701 to COTE:Y2V05:spine17:para0711", "COTE:Y3V04:spine17:para0172 to COTE:Y3V04:spine17:para0180"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: K02, proposition: "Kushida told other classes about the withheld tokens", state: "Convinced; not established by the text", route: "Suspicion", from: "Y3V04", false_belief: UNKNOWN, evidence: ["COTE:Y3V04:spine16:para0288 to COTE:Y3V04:spine16:para0289", "COTE:Y3V04:spine17:para0111 to COTE:Y3V04:spine17:para0121"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: K03, proposition: "Wang Mei-Yu hates Kushida and so would not help her", state: "Assumes; Wang had in fact asked Ayanokōji about Kushida's plight", route: "Inference from Y2V05", from: "Y3V04", false_belief: true, evidence: ["COTE:Y3V04:spine16:para0028 to COTE:Y3V04:spine16:para0040", "COTE:Y3V04:spine17:para0121"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: K04, proposition: "Ibuki Mio's hopeless position may be staged", state: "Suspects after Horikita's warning; checks the count", route: "Told by Horikita by radio", from: "Y3V04", false_belief: false, evidence: ["COTE:Y3V04:spine19:para0194 to COTE:Y3V04:spine19:para0242", "COTE:Y3V04:spine20:para0089 to COTE:Y3V04:spine20:para0091"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: K05, proposition: "Ayanokōji is insulting her on purpose to turn her on Kushida", state: "Not shown to know", route: UNKNOWN, from: "Y3V04", false_belief: UNKNOWN, evidence: ["COTE:Y3V04:spine13:para0286 to COTE:Y3V04:spine13:para0293", "COTE:Y3V04:spine20:para0118 to COTE:Y3V04:spine20:para0128"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
relationships:
- {id: D01, toward: COTE_CHAR_IKE_KANJI, trust: "High in his love (from Y2V03), low in his eyes where Kushida is concerned (Y3V04)", leverage_and_dependence: "Guides him; needs him to choose her aloud", disclosure: "Wary until Y2V03; then open, though in Y3V04 she withholds Horikita's warning until the goal", refusal_capacity: "High; overrides him easily", modifies: [R03, R04, R05, R06], span: {valid_from: "Y1V03", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}, evidence: ["COTE:Y1V03:spine19:para0145 to COTE:Y1V03:spine19:para0150", "COTE:Y2V03:spine17:para0510 to COTE:Y2V03:spine17:para0560", "COTE:Y3V04:spine17:para0126 to COTE:Y3V04:spine17:para0190", "COTE:Y3V04:spine19:para0198"]}
- {id: D02, toward: COTE_CHAR_KUSHIDA_KIKYO, trust: "Y2V04.5: confides in her about love (disclosed in Y2V05 by Kushida); from Y2V05: none", leverage_and_dependence: "Until Y2V05 Kushida holds her confidences; in Y3V04 she holds Kushida's tokens and the threat of exposure", disclosure: "Y2V04.5: her wavering between Komiya and Ike; from Y2V05: none except accusation", refusal_capacity: "High while in charge; limited by witnesses", modifies: [R02, R05], span: {valid_from: "Y2V04.5", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}, evidence: ["COTE:Y2V05:spine17:para0701", "COTE:Y2V06:spine12:para0340 to COTE:Y2V06:spine12:para0361", "COTE:Y3V04:spine17:para0154 to COTE:Y3V04:spine17:para0190", "COTE:Y3V04:spine17:para0259"]}
- {id: D03, toward: COTE_CHAR_KARUIZAWA_KEI, trust: "Friend and stronger patron; hurt by her remarks (Y2V05), then reconciled (Y2V06)", leverage_and_dependence: "Needs her backing among the girls", disclosure: "Social, guarded on Ike", refusal_capacity: "Low in public", modifies: [R01, R02], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V06"}, evidence: ["COTE:Y1V03:spine17:para0062 to COTE:Y1V03:spine17:para0069", "COTE:Y2V06:spine13:para0113 to COTE:Y2V06:spine13:para0145", "COTE:Y2V06:spine14:para1109 to COTE:Y2V06:spine14:para1112"]}
- {id: D04, toward: COTE_CHAR_MATSUSHITA_CHIAKI, trust: "Easy friend; ranks Shinohara lower than Shinohara knows until Y2V05", leverage_and_dependence: "Company and gossip", disclosure: "Denies feelings for Ike (Y1V07.5), then talks of him fondly (Y1V11.5)", refusal_capacity: "Moderate", modifies: [R03], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V06"}, evidence: ["COTE:Y1V07.5:spine12:para0763 to COTE:Y1V07.5:spine12:para0781", "COTE:Y1V11.5:spine16:para0119 to COTE:Y1V11.5:spine16:para0141", "COTE:Y1V11.5:spine16:para0293 to COTE:Y1V11.5:spine16:para0294", "COTE:Y2V06:spine12:para0171 to COTE:Y2V06:spine12:para0178"]}
- {id: D05, toward: COTE_CHAR_HIRATA_YOSUKE, trust: "High", leverage_and_dependence: "Appeals to his fairness as organiser", disclosure: "Practical", refusal_capacity: "Withdraws when he calms things", modifies: [R01], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y1V10"}, evidence: ["COTE:Y1V03:spine17:para0057", "COTE:Y1V03:spine17:para0486", "COTE:Y1V03:spine17:para0519 to COTE:Y1V03:spine17:para0521", "COTE:Y1V10:spine18:para0075"]}
- {id: D06, toward: COTE_CHAR_HORIKITA_SUZUNE, trust: "Challenges her judgment; wants her recognition", leverage_and_dependence: "Horikita's preference for Kushida wounds (Y2V06); her warning is partly used (Y3V04)", disclosure: "In Y3V04 hides the withholding from her, by Ayanokōji's inference", refusal_capacity: "High in debate, without results to show", modifies: [R01, R05], span: {valid_from: "Y1V05", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}, evidence: ["COTE:Y1V05:spine18:para0040 to COTE:Y1V05:spine18:para0051", "COTE:Y2V06:spine12:para0340 to COTE:Y2V06:spine12:para0378", "COTE:Y3V04:spine16:para0109 to COTE:Y3V04:spine16:para0113", "COTE:Y3V04:spine17:para0257", "COTE:Y3V04:spine19:para0198"]}
- {id: D07, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "Underrated (Y1V11.5), then resented as a traitor (from Y3V03)", leverage_and_dependence: "He provokes and targets her (Y3V04)", disclosure: "None; one offer to cooperate at the start of Y3V04", refusal_capacity: "Protests openly", modifies: [R03, R05], span: {valid_from: "Y1V11.5", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}, evidence: ["COTE:Y1V11.5:spine16:para0284 to COTE:Y1V11.5:spine16:para0291", "COTE:Y3V03:spine19:para0448", "COTE:Y3V04:spine12:para0215 to COTE:Y3V04:spine12:para0249", "COTE:Y3V04:spine13:para0286 to COTE:Y3V04:spine13:para0293"]}
ordinary_life:
- {id: P01, item: "Meeting her circle of girls to talk, often teasing", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Holidays, cafés, shops", occurrences: "Y1V07.5, Y1V11.5, Y2V09.5", evidence: ["COTE:Y1V07.5:spine12:para0763 to COTE:Y1V07.5:spine12:para0781", "COTE:Y1V11.5:spine16:para0119 to COTE:Y1V11.5:spine16:para0125"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: P02, item: "A mandarin-orange mascot character", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Reported by Yamauchi, not by her", occurrences: "Y1V04.5", evidence: ["COTE:Y1V04.5:spine15:para0075 to COTE:Y1V04.5:spine15:para0085"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V04.5"}}
- {id: P03, item: "Dates with Ike: films, karaoke, cafés", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Openly affectionate", occurrences: "Y2V08 to Y2V10", evidence: ["COTE:Y2V08:spine12:para0643", "COTE:Y2V09:spine18:para0019", "COTE:Y2V10:spine14:para0036 to COTE:Y2V10:spine14:para0038"], span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: P04, item: "Practising maid service before the festival", category: SITUATIONAL_CHOICE, audience_and_constraint: "Known only to Ike until he offers her", occurrences: "Y2V07", evidence: ["COTE:Y2V07:spine16:para0033 to COTE:Y2V07:spine16:para0043"], span: {valid_from: "Y2V07", valid_until: "Y2V07", closed_by: "Y2V08", evidence_through: "Y2V07"}}
- {id: P05, item: "Study group", category: ACCOMMODATION, audience_and_constraint: "Fear of expulsion and wish to contribute; begins to enjoy progress", occurrences: "Y2V09", evidence: ["COTE:Y2V09:spine16:para0021 to COTE:Y2V09:spine16:para0036"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
written_speech:
- {id: V01, recipient_or_mode: "Boys she spars with, Ike included", self_reference: "私", address: "あんた; 池, from Y2V09.5 寛治; 須藤くん", register: "Quick, sharp, a jab at the end; はあ, 無理", under_stress: "Rising questions, accusations of taking sides", would_be_wrong: ["Rough male endings", "Meek agreement"], voice_coverage: "Good", voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V03:spine17:para0057", "COTE:Y1V03:spine17:para0480 to COTE:Y1V03:spine17:para0498", "COTE:Y2V09.5:spine14:para0025"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: V02, recipient_or_mode: "Kushida in Y3V04", self_reference: "私", address: "櫛田さん; 櫛田 in rage", register: "Sweet surface, leading question, sarcasm", under_stress: "Shouts, then recovers smoothness when others come", would_be_wrong: ["Open coarse abuse before other classes", "Honest statement of envy"], voice_coverage: "Good within one volume", voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y3V04:spine13:para0064 to COTE:Y3V04:spine13:para0104", "COTE:Y3V04:spine17:para0126 to COTE:Y3V04:spine17:para0199"], span: {valid_from: "Y3V04", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}}
- {id: V03, recipient_or_mode: "Older students", self_reference: "私", address: "先輩", register: "Polite, stammering, still arguing her point", under_stress: "Reluctant apology", would_be_wrong: ["Bold insolence"], voice_coverage: "Thin: one scene", voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V07.5:spine12:para0810 to COTE:Y1V07.5:spine12:para0829"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: V04, recipient_or_mode: "After expulsion", self_reference: UNKNOWN, address: UNKNOWN, register: UNKNOWN, under_stress: UNKNOWN, would_be_wrong: ["Any invented farewell, apology or message to Ike"], voice_coverage: "None", voice_permission: VOICE_ABSTAIN, evidence: ["COTE:Y3V05:spine13:para0253 to COTE:Y3V05:spine13:para0278"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abilities:
- {id: A01, capacity: "Voicing a group's grievance under hostile fire", demonstrated: true, limits: "Loses to status, force and records of achievement", willingness: "High", evidence: ["COTE:Y1V03:spine17:para0052 to COTE:Y1V03:spine17:para0078", "COTE:Y1V05:spine18:para0040 to COTE:Y1V05:spine18:para0061"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y1V05"}}
- {id: A02, capacity: "Humour that enlivens a group", demonstrated: true, limits: "Leaves her exposed as someone to joke about", willingness: "High among friends", evidence: ["COTE:Y2V06:spine13:para0120", "COTE:Y1V07.5:spine12:para0765 to COTE:Y1V07.5:spine12:para0766"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: A03, capacity: "Sceptical reading of a staged situation and pressing for proof", demonstrated: true, limits: "Warned that the attack may turn on her pair, she checks the count but misses the hidden transfer", willingness: "High when warned", evidence: ["COTE:Y3V04:spine19:para0194 to COTE:Y3V04:spine19:para0248", "COTE:Y3V04:spine20:para0089 to COTE:Y3V04:spine20:para0091"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: A04, capacity: "Academic improvement", demonstrated: true, limits: "From a low base; still low among quiz results in Y3V04", willingness: "Good in Y2V09", evidence: ["COTE:Y2V09:spine16:para0021 to COTE:Y2V09:spine16:para0036", "COTE:Y3V04:spine14:para0087 to COTE:Y3V04:spine14:para0088"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
stress:
- {load: "Witnessing the attack on her partners", observed_change: "Freezes, hides, shakes, weeps when Ike comes", recovery: "Can testify the same day; then resigns herself to expulsion until Ike insists", singular: true, evidence: ["COTE:Y2V03:spine17:para0236 to COTE:Y2V03:spine17:para0260", "COTE:Y2V03:spine17:para0510 to COTE:Y2V03:spine17:para0560"], span: {valid_from: "Y2V03", valid_until: "Y2V03", closed_by: "Y2V04", evidence_through: "Y2V03"}}
- {load: "Public exposure of mockery about her looks", observed_change: "Quarrels, does not speak to friends, challenges Horikita", recovery: "With friends after mediation (Y2V06); with Kushida never (to Y3V04)", singular: false, evidence: ["COTE:Y2V05:spine17:para0701 to COTE:Y2V05:spine17:para0724", "COTE:Y2V06:spine12:para0171 to COTE:Y2V06:spine12:para0178", "COTE:Y2V06:spine14:para1109 to COTE:Y2V06:spine14:para1112", "COTE:Y2V09.5:spine14:para0043"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {load: "Repeated slights by Ayanokōji and Ike's attention to Kushida during an expulsion exam", observed_change: "From conciliation to reproach, night complaints, domination of Kushida", recovery: "Calms when others are near; no lasting relief", singular: true, evidence: ["COTE:Y3V04:spine13:para0261 to COTE:Y3V04:spine13:para0316", "COTE:Y3V04:spine16:para0040", "COTE:Y3V04:spine17:para0126 to COTE:Y3V04:spine17:para0215"], span: {valid_from: "Y3V04", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}}
- {load: "Result announcement", observed_change: "Panic, by Ayanokōji's narration", recovery: "Not shown", singular: true, evidence: ["COTE:Y3V04:spine20:para0134"], span: {valid_from: "Y3V04", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}}
negative_constraints:
- {id: N01, unlikely: "Accepting a smooth apology from Kushida", basis: REFUSAL, scope: "From Y2V06", evidence: ["COTE:Y2V06:spine14:para1035 to COTE:Y2V06:spine14:para1042", "COTE:Y3V04:spine17:para0172"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: N02, unlikely: "Openly opposing Karuizawa before the girls", basis: REPEATED_CHOICE_AGAINST, scope: "Y1; thin later evidence", evidence: ["COTE:Y1V03:spine17:para0062 to COTE:Y1V03:spine17:para0069"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y1V03"}}
- {id: N03, unlikely: "Asking directly to be rescued", basis: REPEATED_CHOICE_AGAINST, scope: "Toward Ike", evidence: ["COTE:Y1V07.5:spine12:para0842 to COTE:Y1V07.5:spine12:para0843", "COTE:Y2V03:spine17:para0514 to COTE:Y2V03:spine17:para0560"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V03"}}
- {id: N04, unlikely: "Laughing at someone who is honestly trying", basis: REFUSAL, scope: "Her stated view about Ike's effort", evidence: ["COTE:Y1V11.5:spine13:para0116"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
counterexamples:
- {id: X01, against: R05, conduct: "Backs Kushida for the popularity task because the class gains, with a barb", resolution: "Class advantage can still win before the quarrel over Ike flares", evidence: ["COTE:Y3V04:spine13:para0629 to COTE:Y3V04:spine13:para0633"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: X02, against: R04, conduct: "In Y3V04 she protects herself hard, at Kushida's cost", resolution: "She has resources and a hated rival; in Y2V03 the cost would fall on Ike", evidence: ["COTE:Y3V04:spine17:para0182 to COTE:Y3V04:spine17:para0184", "COTE:Y3V04:spine17:para0263 to COTE:Y3V04:spine17:para0264"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: X03, against: R03, conduct: "Tells Ike bluntly that he keeps looking at Kushida and that she is ashamed", resolution: "Anger overcomes concealment once they are a couple", evidence: ["COTE:Y3V04:spine13:para0687", "COTE:Y3V04:spine17:para0126 to COTE:Y3V04:spine17:para0132"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
scenario_permissions:
- {domain: "canonical encounter", permission: PORTABLE_BOUNDED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Evidence with friends, boys, Horikita, Kushida and Ike", span: {valid_from: "Y1V03", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}}
- {domain: "ordinary social", permission: PORTABLE_BOUNDED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Several relaxed scenes, mostly seen by others", span: {valid_from: "Y1V07.5", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y2V10"}}
- {domain: "high-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "One exam in charge, under provocation; R05 is local to Kushida", span: {valid_from: "Y3V04", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}}
- {domain: "intimate or romantic", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Depicted boundary only: acceptance by report, holding hands, dates, jealousy. No sexual scenarios; students", span: {valid_from: "Y2V03", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_ABSTAIN, reason: "R01 to R04 may transfer as structure; school ranking and expulsion shape the evidence", span: {valid_from: "Y1V03", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}}
- {domain: "life after expulsion", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "No evidence", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abstention:
- {question: "Did she offer Ibuki five tokens in order to have Kushida expelled?", missing_evidence: "The narration raises chance or calculation and does not decide; she denies it", gate: null, would_resolve: "Her own later account or narrated interior", evidence: ["COTE:Y3V04:spine19:para0264 to COTE:Y3V04:spine19:para0274", "COTE:Y3V05:spine13:para0255"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What did she feel for Komiya?", missing_evidence: "Only others' views", gate: null, would_resolve: "Her own statement", evidence: ["COTE:Y2V04.5:spine11:para0392", "COTE:Y2V05:spine17:para0711"], span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {question: "Would she have acted so without Ayanokōji's provocation?", missing_evidence: "He calls it design and also once doubts how much it added", gate: null, would_resolve: "Comparable power over Kushida without the slights", evidence: ["COTE:Y3V04:spine17:para0326 to COTE:Y3V04:spine17:para0327", "COTE:Y3V04:spine20:para0118 to COTE:Y3V04:spine20:para0128", "COTE:Y3V05:spine12:para0545"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What has become of her, and how does she see Ike now?", missing_evidence: "No scene or report", gate: null, would_resolve: "Any later appearance or message", evidence: ["COTE:Y3V05:spine13:para0211 to COTE:Y3V05:spine13:para0280"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
```

Start from the kind of slight and from who else is watching. Keep R05 inside its exam and its one target. When citing Ayanokōji's account of how she was moved, cite it as his account, and leave the acts themselves with her.
