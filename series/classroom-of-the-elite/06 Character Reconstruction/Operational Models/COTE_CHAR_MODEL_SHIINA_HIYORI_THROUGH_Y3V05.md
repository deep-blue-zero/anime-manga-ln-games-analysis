---
title: 'Shiina Hiyori: Operational Reconstruction Model through Year 3 Volume 5'
series: 'Classroom of the Elite / ようこそ実力至上主義の教室へ'
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_SHIINA_HIYORI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Shiina Hiyori: operational model

Shiina Hiyori is a studious mystery reader in the class led by Ryūen Kakeru. The central distinction is between what she says for others and what she wants for herself. On behalf of a friend or the class she is direct (R02, R04, R05). On her own behalf she puts something in front of the wish and apologises for it (R06), or withdraws (R07). When a duty is also a private hope the two rules collide (R09); this has happened once, on the island in Y3V04.

Two uses to avoid. Do not make her passive because she is quiet: she stops violence, corrects friends and sets conditions. Do not make her a secret controller because she is acute: she nearly always leaves the other person a way to decline. Her interior is given at length only once, in the undated monologue at Y3V03 spine 13. In @Y3V05 the cover in R06 is thinner with Ayanokōji Kiyotaka alone, and that evidence is a few days old.

```yaml
identity:
  character_id: COTE_CHAR_SHIINA_HIYORI
  names:
    ja: 椎名ひより
    romanized: Shiina Hiyori
    aliases: [ひより, 椎名, 椎名さん, 椎名先輩, 椎名氏, 椎名ちゃん]
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_SHIINA_HIYORI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ['Y1FF and Y2SL guidebook ratings: known only through repository audits, not inspected, not used', 'Illustrations known only through repository audits']
  inspection_lanes: [TEXT]
  interior_access: One first-person monologue (Y3V03 spine13); brief third-person access in Y1V11 spine19 and Y3V02 spine16. Otherwise seen by Ayanokoji, Ichinose, Ryuen or Amasawa, or by an external narrator
  analyst_exposure: Y3V05; every passage naming her read
envelope: {behavioral_breadth: robust, temporal_continuity: robust, relationship_coverage: diverse, motive_access: direct, ordinary_life: robust, stress: present, written_voice: A, negative_constraints: strong}
states:
- id: S-Y1
  selector: '@Y1'
  polity: Class of Ryuen Kakeru (C, then D during the year)
  role: Detached reader, then spokeswoman (Y1V09) and convener (Y1V11) for Ryuen's circle
  self_conception: A person with few friends, good at noticing, who dislikes quarrels
  dominant_tensions: [Dislike of conflict against protection of friends, Truth against fear of losing a friendship]
  changes_from_prior:
  - what: Finds a reading friend and begins to act for classmates
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y1V07:spine16:para0036', 'COTE:Y1V07:spine16:para0106', 'COTE:Y1V07:spine16:para0110', 'COTE:Y1V09:spine16:para0744', 'COTE:Y1V11:spine19:para0144', 'COTE:Y1V11:spine19:para0204']
  evidence: ['COTE:Y1V06:spine15:para0147', 'COTE:Y1V06:spine15:para0155', 'COTE:Y1V07:spine16:para0048', 'COTE:Y1V07:spine16:para0050', 'COTE:Y1V09:spine13:para0217', 'COTE:Y1V09:spine13:para0221', 'COTE:Y1V11.5:spine13:para0201']
  span: {valid_from: Y1V06, valid_until: Y1V11.5, closed_by: Y1V11.5, evidence_through: Y1V11.5}
- id: S-Y2
  selector: '@Y2'
  polity: Class of Ryuen Kakeru
  role: Adviser, recruiter, calming presence; friend across class lines
  self_conception: A member who means to graduate from Class A with everyone; not good at talking but fond of it
  dominant_tensions: [Need for Ryuen against his effect on class growth, Growing private wish against his having a girlfriend]
  changes_from_prior:
  - what: Attachment to the class declared, against her initial indifference
    change_cause: DEVELOPMENT
    evidence: ['COTE:Y2V04.5:spine14:para0487', 'COTE:Y2V04.5:spine14:para0551']
  - what: Father's authorship and skill in handicraft disclosed
    change_cause: REVEALED_NOT_NEW
    evidence: ['COTE:Y2V09.5:spine17:para0418', 'COTE:Y2V09.5:spine17:para0425', 'COTE:Y2V11:spine13:para0709', 'COTE:Y2V11:spine16:para0097']
  - what: Credits Ayanokoji for coming to like conversation
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y2V11:spine13:para0271', 'COTE:Y2V11:spine13:para0275']
  evidence: ['COTE:Y2V04.5:spine14:para0506', 'COTE:Y2V04.5:spine14:para0551', 'COTE:Y2V10:spine17:para0259', 'COTE:Y2V10:spine17:para0262', 'COTE:Y2V12:spine19:para0279', 'COTE:Y2V12.5:spine20:para0161']
  span: {valid_from: Y2V01, valid_until: Y2V12.5, closed_by: Y2V12.5, evidence_through: Y2V12.5}
- id: S-Y3V04
  selector: '@Y3V04'
  polity: Class B under Ryuen Kakeru
  role: In Y3V04 classmate placed as bait by Ryuen, with her consent
  self_conception: Owes the class what only she can do; in Y3V04 doubts that she is worth a rescue
  dominant_tensions: [Class duty against love, Willing risk against a hope she thinks unfair]
  changes_from_prior:
  - what: Prepares to end the friendship with Ayanokoji after his transfer, then resumes it when he visits
    change_cause: CONTEXT
    evidence: ['COTE:Y3V02:spine16:para0461', 'COTE:Y3V02:spine16:para0463', 'COTE:Y3V02:spine17:para0170', 'COTE:Y3V02:spine17:para0366']
  - what: Commits to help defeat him if the class needs it
    change_cause: DEVELOPMENT
    evidence: ['COTE:Y3V03:spine13:para0013', 'COTE:Y3V03:spine19:para0104', 'COTE:Y3V03:spine19:para0106']
  evidence: ['COTE:Y3V04:spine18:para0168', 'COTE:Y3V04:spine18:para0170', 'COTE:Y3V04:spine18:para0174', 'COTE:Y3V04:spine20:para0213', 'COTE:Y3V04:spine20:para0233', 'COTE:Y3V04:spine20:para0237', 'COTE:Y3V04:spine20:para0258']
  span: {valid_from: Y3V01, valid_until: Y3V04, closed_by: Y3V04, evidence_through: Y3V04}
- id: S-Y3V05
  selector: '@Y3V05'
  polity: Class B under Ryuen Kakeru
  role: Ordinary member; mutual feeling with Ayanokoji declared, no formal relationship
  self_conception: Author of her own choice on the island; someone who now has people to talk to
  dominant_tensions: [Wish to be with him against habit of apology, Loyalty to Ryuen against friends' criticism]
  changes_from_prior:
  - what: States some private wishes to Ayanokoji without their usual cover
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y3V05:spine18:para0101', 'COTE:Y3V05:spine18:para0108', 'COTE:Y3V05:spine18:para0135', 'COTE:Y3V05:spine18:para0186']
  evidence: ['COTE:Y3V05:spine16:para0589', 'COTE:Y3V05:spine16:para0615', 'COTE:Y3V05:spine16:para0631', 'COTE:Y3V05:spine16:para0872', 'COTE:Y3V05:spine18:para0098', 'COTE:Y3V05:spine18:para0100']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
history:
- id: H01
  event: Buys her father's unsuccessful novel in middle school and again on entering the school
  occurred: Before and at entry
  disclosed: Y2V09.5
  known_to_character: Always
  evidence: ['COTE:Y2V09.5:spine16:para0365', 'COTE:Y2V09.5:spine17:para0418', 'COTE:Y2V09.5:spine17:para0422', 'COTE:Y2V09.5:spine17:para0425']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: H02
  event: Meets Ayanokoji over a misshelved book, eats in the cafeteria for the first time, lends from the four books she carries
  occurred: Y1V07
  disclosed: Y1V07
  known_to_character: From the event
  evidence: ['COTE:Y1V07:spine14:para0150', 'COTE:Y1V07:spine16:para0084', 'COTE:Y1V07:spine16:para0087', 'COTE:Y1V07:spine16:para0110', 'COTE:Y1V07:spine16:para0114']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}
- id: H03
  event: Leads the confrontation with Hashimoto and Kito and stops her side from fighting
  occurred: Y1V09
  disclosed: Y1V09
  known_to_character: Knows the event; not Ayanokoji's part in causing it
  evidence: ['COTE:Y1V09:spine16:para0580', 'COTE:Y1V09:spine16:para0744', 'COTE:Y1V09:spine16:para0754', 'COTE:Y1V09:spine16:para0758', 'COTE:Y1V09:spine17:para0270']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}
- id: H04
  event: Collaborates in preventing Ryuen's expulsion; invites him to karaoke before the final examination
  occurred: Y1V10 to Y1V11
  disclosed: Y1V11
  known_to_character: Her own acts; very probably that Manabe was the target, since Ibuki was told to write it and sent her a message
  evidence: ['COTE:Y1V10:spine18:para0730', 'COTE:Y1V10:spine18:para0733', 'COTE:Y1V11:spine19:para0144', 'COTE:Y1V11:spine19:para0173', 'COTE:Y1V11:spine19:para0176']
  span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V11}
- id: H05
  event: Asks Ayanokoji whether he changed Ryuen, and carries his message
  occurred: Y1V11.5
  disclosed: Y1V11.5
  known_to_character: From the event
  evidence: ['COTE:Y1V11.5:spine13:para0182', 'COTE:Y1V11.5:spine13:para0195', 'COTE:Y1V11.5:spine13:para0204', 'COTE:Y1V11.5:spine13:para0251']
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y1V11.5}
- id: H06
  event: Three invitations to Ayanokoji to join her class; three refusals
  occurred: Y2V02, Y2V04.5, Y2V12.5
  disclosed: Same volumes
  known_to_character: From the events; learns of his transfer elsewhere afterwards
  evidence: ['COTE:Y2V02:spine13:para0683', 'COTE:Y2V04.5:spine14:para0506', 'COTE:Y2V04.5:spine14:para0509', 'COTE:Y2V12.5:spine20:para0161', 'COTE:Y2V12.5:spine20:para0172', 'COTE:Y3V02:spine17:para0154']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: H07
  event: Stops Tokito Hiroya from striking a rival during the final examination
  occurred: Y2V12
  disclosed: Y2V12
  known_to_character: Yes, and she infers that Ryuen placed her there for it
  evidence: ['COTE:Y2V12:spine19:para0256', 'COTE:Y2V12:spine19:para0259', 'COTE:Y2V12:spine19:para0271', 'COTE:Y2V12:spine19:para0279', 'COTE:Y2V12:spine19:para0296']
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: H08
  event: Waits as bait with one token; Ayanokoji comes; both declare love
  occurred: Y3V04
  disclosed: Y3V04; her own later account in Y3V05
  known_to_character: Her part and Ryuen's; not Kaneda's protest
  evidence: ['COTE:Y3V04:spine18:para0170', 'COTE:Y3V04:spine18:para0174', 'COTE:Y3V04:spine18:para0210', 'COTE:Y3V04:spine20:para0237', 'COTE:Y3V04:spine20:para0245', 'COTE:Y3V04:spine20:para0258', 'COTE:Y3V05:spine16:para0615']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V05}
motives:
- id: M01
  motive: Read, and share what she reads with someone who answers in his own way
  protected_interest: Pleasure and companionship
  basis: SELF_REPORT
  yields_to: [Another person's convenience, A friend in trouble]
  evidence: ['COTE:Y1V07:spine16:para0036', 'COTE:Y1V07:spine16:para0110', 'COTE:Y3V05:spine16:para0864', 'COTE:Y3V05:spine16:para0866', 'COTE:Y3V05:spine16:para0878', 'COTE:Y3V05:spine18:para0133']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: M02
  motive: Keep friends safe and present
  protected_interest: People she has come to count on
  basis: SELF_REPORT
  yields_to: [Acceptance that an examination may force a loss]
  evidence: ['COTE:Y1V09:spine13:para0221', 'COTE:Y1V10:spine14:para0255', 'COTE:Y1V10:spine14:para0270', 'COTE:Y2V12:spine19:para0281']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: M03
  motive: Help the whole class graduate from Class A
  protected_interest: The class as the people in it
  basis: SELF_REPORT
  yields_to: [Not seen to yield to love in Y3V04; bends enough to share class worries with Ayanokoji]
  evidence: ['COTE:Y2V04.5:spine14:para0542', 'COTE:Y2V04.5:spine14:para0551', 'COTE:Y3V03:spine19:para0104', 'COTE:Y3V03:spine19:para0106', 'COTE:Y3V05:spine16:para0615']
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: M04
  motive: Be with Ayanokoji
  protected_interest: Particular attachment (slips out in Y1V11.5, avowed from Y3V03)
  basis: SELF_REPORT
  yields_to: [His girlfriend's position, Class opposition, Fear of being a burden]
  evidence: ['COTE:Y1V11.5:spine13:para0204', 'COTE:Y3V03:spine13:para0006', 'COTE:Y3V03:spine13:para0027', 'COTE:Y3V04:spine20:para0258', 'COTE:Y3V05:spine18:para0135', 'COTE:Y3V05:spine18:para0184']
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: M05
  motive: Leave the other person free to refuse
  protected_interest: The other's comfort, and her own fear of being unwelcome
  basis: INFERRED
  yields_to: [Prevention of violence, 'A joke among friends, as when she helps drag Ayanokoji away']
  evidence: ['COTE:Y1V07:spine16:para0024', 'COTE:Y2V09.5:spine16:para0354', 'COTE:Y2V12.5:spine20:para0173', 'COTE:Y3V05:spine18:para0106']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: M06
  motive: Be recognised as the author of her own decisions
  protected_interest: Responsibility for herself
  basis: ENACTED
  yields_to: [Not seen to yield]
  evidence: ['COTE:Y3V05:spine16:para0611', 'COTE:Y3V05:spine16:para0613', 'COTE:Y3V05:spine16:para0631', 'COTE:Y3V05:spine16:para0634', 'COTE:Y3V05:spine16:para0640']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
rules:
- id: R01
  revises: null
  trigger: Someone shares her taste, or seems lost among strangers
  appraisal: Here is a person who may like company if it is not forced
  competing_priorities: [Her pleasure in sharing, Fear of being a nuisance, The other's ease]
  winning_priority: Offer something specific and let the other take it or not
  response_family: [Recommends or lends a book, Asks what the other thought, Sits near in silence, Says that she too finds talking hard, Invites with a light push]
  excludes: [Ranking the other's taste, Demanding confidences, Insisting on her interpretation]
  counterconditions: [The other is busy or embarrassed, Her presence might hurt a third person]
  alternatives: [Loneliness rather than hospitality, Politeness without real interest]
  characteristic_error: Takes a shared taste at face value and does not ask what else brings the person
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: [Y1V07 library and lunch, Y1V08 Wang Mei-Yu, Y2V09.5 New Year recommendations, Y2V11 Yamamura Miki, Y3V02 Kaneda, Y3V05 Ishigami]
  evidence: ['COTE:Y1V07:spine16:para0024', 'COTE:Y1V07:spine16:para0110', 'COTE:Y1V08:spine14:para0026', 'COTE:Y1V08:spine14:para0028', 'COTE:Y2V09.5:spine16:para0305', 'COTE:Y2V11:spine13:para0268', 'COTE:Y2V11:spine16:para0534', 'COTE:Y3V02:spine17:para0183', 'COTE:Y3V05:spine16:para0876', 'COTE:Y3V05:spine16:para0907']
  counterevidence: ['COTE:Y2V09.5:spine16:para0335', 'COTE:Y2V07:spine14:para0071', 'COTE:Y1V11.5:spine13:para0061', 'COTE:Y1V11.5:spine13:para0182']
  disconfirmed_by: She uses a shared interest to extract information or shames someone for a different reading
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: R02
  revises: null
  trigger: A companion is about to use violence
  appraisal: This will hurt someone and gain nothing
  competing_priorities: [Sympathy with the companion's anger, Safety, Fairness to the opponent]
  winning_priority: Stop the blow, then keep the companion's dignity
  response_family: [Lays a hand on arm or fist, Says no in a complete sentence, Gives one practical reason, Grants the opponent's fair point, Apologises to the other side]
  excludes: [Cheering him on, Insulting the opponent, Threatening in her own person to strike]
  counterconditions: [Someone stronger must hold him physically, The violence is decided elsewhere by the leader]
  alternatives: [Tactical caution about punishment, Duty assigned by Ryuen]
  characteristic_error: Stops the act and leaves the grievance to be dealt with later
  relationship_scope: [COTE_CHAR_ISHIZAKI_DAICHI, COTE_CHAR_YAMADA_ALBERT, Tokito Hiroya]
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: [Y1V09 confrontation with the leading class, Y2V12 Tokito]
  evidence: ['COTE:Y1V09:spine16:para0605', 'COTE:Y1V09:spine16:para0630', 'COTE:Y1V09:spine16:para0635', 'COTE:Y1V09:spine16:para0744', 'COTE:Y1V09:spine16:para0748', 'COTE:Y1V09:spine16:para0755', 'COTE:Y2V12:spine19:para0254', 'COTE:Y2V12:spine19:para0256', 'COTE:Y2V12:spine19:para0259', 'COTE:Y2V12:spine19:para0287']
  counterevidence: ['COTE:Y1V07:spine28:para0066', 'COTE:Y1V07:spine28:para0068']
  disconfirmed_by: She watches a companion strike when able to intervene and approves
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: R03
  revises: null
  trigger: Ryuen's method seems cruel, reckless or bad for the class's growth
  appraisal: This is wrong or short-sighted, but the class needs him and he may not listen to me
  competing_priorities: [Moral objection, Class advantage, His authority, Her estimate of her influence]
  winning_priority: Voice it once, or voice it elsewhere, and leave the decision to him
  response_family: [Asks a brief question and withdraws it, Declines to take part or to celebrate, Analyses the fault afterwards, Takes the matter to someone he heeds]
  excludes: [Public defiance, Sabotage, Pretending to approve]
  counterconditions: [Violence is imminent and she is present, She herself is the one put at risk and may consent]
  alternatives: [Plain compliance, Prudent realism about his character]
  characteristic_error: Counts a remark or a relayed message as enough, so harm she foresaw goes ahead
  relationship_scope: [COTE_CHAR_RYUEN_KAKERU]
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: [Y1V07 before the roof, Y1V11.5 on the laxative plan, Y2V10 after the class's victory]
  evidence: ['COTE:Y1V07:spine28:para0066', 'COTE:Y1V07:spine28:para0068', 'COTE:Y1V11:spine19:para0330', 'COTE:Y1V11.5:spine13:para0230', 'COTE:Y1V11.5:spine13:para0237', 'COTE:Y1V11.5:spine13:para0243', 'COTE:Y2V10:spine17:para0248', 'COTE:Y2V10:spine17:para0259', 'COTE:Y2V10:spine17:para0262']
  counterevidence: ['COTE:Y1V11.5:spine13:para0214', 'COTE:Y3V03:spine19:para0099']
  disconfirmed_by: She openly blocks an order of his, or stops caring about its victims
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V03}
- id: R04
  revises: null
  trigger: She has worked out something another person hides
  appraisal: It is his to tell; if it concerns us I may ask him once, alone
  competing_priorities: [Curiosity, Friendship, The other's privacy, Class interest]
  winning_priority: Protect the confidence, unless the friendship itself needs the question
  response_family: [Keeps silent, Plays absent-minded, Smiles without answering, Asks him directly in private and offers an apology]
  excludes: [Blackmail, Gossip, Forcing an admission]
  counterconditions: [Her class or a friend is threatened, The secret is a tactic of a rival class rather than a person's private matter]
  alternatives: [Self-protection, 'Ayanokoji overrates what she understood']
  characteristic_error: Protects someone from exposure without asking what he is concealing from her
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: STRATEGIC_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: CANDIDATE_POLICY
  occurrences: [Y1V11.5 question about Ryuen, Y2V09.5 before Kamuro]
  evidence: ['COTE:Y1V11.5:spine13:para0182', 'COTE:Y1V11.5:spine13:para0198', 'COTE:Y1V11.5:spine13:para0247', 'COTE:Y2V04.5:spine14:para0518', 'COTE:Y2V04.5:spine14:para0542', 'COTE:Y2V09.5:spine17:para0157', 'COTE:Y2V09.5:spine17:para0159', 'COTE:Y2V09.5:spine17:para0164']
  counterevidence: ['COTE:Y2V05:spine15:para0466', 'COTE:Y2V04.5:spine14:para0439', 'COTE:Y2V04.5:spine14:para0440', 'COTE:Y2V04.5:spine14:para0539']
  disconfirmed_by: She trades on a private discovery for personal gain
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: R05
  revises: null
  trigger: The class is stuck and the people who could help are apart
  appraisal: They will manage if they are in one place and have a reason to stay
  competing_priorities: [Class need, Others' reluctance, Ryuen's authority]
  winning_priority: Bring them together and let them talk
  response_family: [Invites without warning the others, Waits patiently, Gives an exact and unsentimental analysis when asked, Uses a third person to loosen someone's tongue, Lightens the room]
  excludes: [Seeking Ryuen's place or standing for herself, Threats, Claiming credit]
  counterconditions: [Bringing someone in would endanger a friend, Ryuen has already decided]
  alternatives: [Quiet ambition, Ryuen's instructions]
  characteristic_error: Tells people of the arrangement only when they are already in it
  relationship_scope: [COTE_CHAR_RYUEN_KAKERU, COTE_CHAR_ISHIZAKI_DAICHI, COTE_CHAR_IBUKI_MIO, COTE_CHAR_KATSURAGI_KOHEI, COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: [Y1V11 karaoke, Y2V04.5 Katsuragi drawn out, 'Y2V05 votes gathered, on Ryuen''s instruction as Katsuragi reconstructs it']
  evidence: ['COTE:Y1V11:spine19:para0149', 'COTE:Y1V11:spine19:para0157', 'COTE:Y1V11:spine19:para0164', 'COTE:Y1V11:spine19:para0270', 'COTE:Y2V04.5:spine14:para0533', 'COTE:Y2V04.5:spine14:para0544', 'COTE:Y2V04.5:spine14:para0546', 'COTE:Y2V05:spine15:para0464', 'COTE:Y2V05:spine15:para0470']
  counterevidence: ['COTE:Y1V09:spine13:para0247', 'COTE:Y1V08:spine14:para0024', 'COTE:Y1V08:spine14:para0025']
  disconfirmed_by: She arranges people for her own standing or keeps the arrangement from the one it harms
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y2V05}
- id: R06
  revises: null
  trigger: She wants something for herself from a person she values
  appraisal: Saying it will put a weight on him
  competing_priorities: [The wish, Fear of being a burden, Honesty]
  winning_priority: Let the wish out under a respectable cover, small and refusable
  response_family: [Puts a book or a class invitation in front of it, Uses if and might, Apologises, Comes back later and says more, '@Y3V05 with Ayanokoji: retracts a neutral reason, admits the wish, then may add a considerate reason after it']
  excludes: [Demand, Reproach for a refusal, A fluent and confident declaration]
  counterconditions: [He has clearly said that he wants the same, 'A pressing danger to a friend: then she asks directly']
  alternatives: [Ordinary modesty with no hidden wish, Uncertainty about what she feels]
  characteristic_error: Makes the wish so small that others think she has none
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: ORDINARY_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: [Y1V07 apology for pressing her invitation, Y1V11.5 unplanned remark, Y2V09.5 gift and disclosure, Y2V12.5 invitation, Y3V05 messages and summer plans]
  evidence: ['COTE:Y1V07:spine16:para0024', 'COTE:Y1V11.5:spine13:para0204', 'COTE:Y1V11.5:spine13:para0207', 'COTE:Y2V09.5:spine16:para0319', 'COTE:Y2V09.5:spine16:para0374', 'COTE:Y2V09.5:spine17:para0418', 'COTE:Y2V09.5:spine17:para0425', 'COTE:Y2V12.5:spine20:para0155', 'COTE:Y2V12.5:spine20:para0161', 'COTE:Y2V12.5:spine20:para0173', 'COTE:Y3V05:spine18:para0108', 'COTE:Y3V05:spine18:para0135', 'COTE:Y3V05:spine18:para0168', 'COTE:Y3V05:spine18:para0176']
  counterevidence: ['COTE:Y1V10:spine14:para0270', 'COTE:Y3V05:spine18:para0186']
  disconfirmed_by: She asks him plainly and without apology for something that costs him, as a settled habit
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: R07
  revises: null
  trigger: She believes that her nearness burdens or endangers a friend
  appraisal: I ought to step back, and the fault is probably mine
  competing_priorities: [Attachment, The other's peace, Class lines]
  winning_priority: Withdraw quietly
  response_family: [Changes her hours, Keeps out of the way, Blames her own forwardness, Returns readily when he comes to her]
  excludes: [Asking for reassurance, Accusing him of neglect, Dramatic farewell in person]
  counterconditions: [He seeks her out and says so, Duty to the class forces contact]
  alternatives: [Hurt pride, Strategic distance ordered by the class]
  characteristic_error: Withdraws on a mistaken explanation that one question would have corrected
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: CANDIDATE_POLICY
  occurrences: ['Y2V07 changed library hours, for a reason only Ayanokoji supplies', 'Y3V02 prepares to give up the friendship while he stays away']
  evidence: ['COTE:Y2V07:spine14:para0069', 'COTE:Y2V07:spine14:para0071', 'COTE:Y3V02:spine16:para0463', 'COTE:Y3V02:spine16:para0465', 'COTE:Y3V02:spine17:para0154', 'COTE:Y3V02:spine17:para0163', 'COTE:Y3V02:spine17:para0170', 'COTE:Y3V02:spine17:para0319']
  counterevidence: ['COTE:Y2V12.5:spine20:para0157']
  disconfirmed_by: She confronts him with her hurt instead of withdrawing
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: R08
  revises: null
  trigger: A friend describes her choice as something done to her
  appraisal: That is kind, and it is not what happened
  competing_priorities: [Gratitude for concern, Accuracy as she sees it, Loyalty to Ryuen]
  winning_priority: Keep the decision hers
  response_family: [Corrects gently, Grants every fact about danger and fear, Repeats that she chose, Thanks the friend]
  excludes: [Anger, Letting the point go to please, Blaming Ryuen to gain sympathy]
  counterconditions: ['She learns that she was deceived: untested', The listener is Ayanokoji and the guilt is toward him]
  alternatives: [Loyal shielding of the leader, Self-protective rationalisation]
  characteristic_error: Treats her consent as settling the leader's responsibility
  relationship_scope: [Nishino Takeko, COTE_CHAR_ISHIZAKI_DAICHI]
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: [Y3V05 corridor]
  evidence: ['COTE:Y3V05:spine16:para0611', 'COTE:Y3V05:spine16:para0613', 'COTE:Y3V05:spine16:para0615', 'COTE:Y3V05:spine16:para0627', 'COTE:Y3V05:spine16:para0629', 'COTE:Y3V05:spine16:para0631', 'COTE:Y3V05:spine16:para0634']
  counterevidence: ['COTE:Y3V04:spine18:para0170', 'COTE:Y3V04:spine18:para0256', 'COTE:Y3V05:spine16:para0618']
  disconfirmed_by: Among the same friends she agrees that she was simply used
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: R09
  revises: null
  trigger: The class faces defeat and there is a costly part only she can play
  appraisal: Fear is no reason to leave it undone
  competing_priorities: [Class, Fear of expulsion, Love, Shame at using his feelings]
  winning_priority: Class, with the private hope admitted only afterwards
  response_family: [Speaks before the order is given, Asks to be told what to do, 'Sets a condition that makes the sacrifice real', Waits without contacting the one who might save her, Apologises to the person used]
  excludes: [Bargaining for her own safety, Telling others that she was forced, Taking pleasure in the lever]
  counterconditions: [The purpose serves neither class nor friend, Another person would be sacrificed instead of her]
  alternatives: [Compliance with Ryuen, Low sense of her own worth, Wish to test whether she is loved]
  characteristic_error: Leaves herself no way back and lets others carry the decision whether to save her
  relationship_scope: [COTE_CHAR_RYUEN_KAKERU, COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: [Y3V04 island]
  evidence: ['COTE:Y3V02:spine16:para0461', 'COTE:Y3V03:spine19:para0104', 'COTE:Y3V03:spine19:para0106', 'COTE:Y3V04:spine18:para0168', 'COTE:Y3V04:spine18:para0170', 'COTE:Y3V04:spine18:para0174', 'COTE:Y3V04:spine20:para0213', 'COTE:Y3V04:spine20:para0233', 'COTE:Y3V04:spine20:para0237', 'COTE:Y3V05:spine16:para0623']
  counterevidence: ['COTE:Y1V07:spine28:para0064', 'COTE:Y3V04:spine18:para0158', 'COTE:Y3V04:spine18:para0256']
  disconfirmed_by: Given a similar need she refuses out of fear, or offers another person in her place
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: R10
  revises: null
  trigger: Asked for her judgement of a group, plan or person
  appraisal: The question deserves an exact answer
  competing_priorities: [Courtesy, Accuracy, Loyalty]
  winning_priority: Accuracy in a courteous form
  response_family: [Concedes the strengths first, States the weakness without softening it, Shows her reasoning step by step]
  excludes: [Flattery, Contempt for the person, Boasting at length]
  counterconditions: ['The subject is Ayanokoji and the asker is Ryuen: she says she cannot answer well', The answer would expose a confidence]
  alternatives: [Unawareness of how harsh she sounds, Pleasure in deduction]
  characteristic_error: Does not notice how cold the conclusion sounds
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: [Y1V11 on Ichinose's class, Y2V02 on the offer to Ayanokoji, Y2V09.5 Hashimoto's riddle, Y2V10 on Ryuen's victory]
  evidence: ['COTE:Y1V11:spine19:para0270', 'COTE:Y1V11:spine19:para0271', 'COTE:Y2V02:spine13:para0663', 'COTE:Y2V02:spine13:para0668', 'COTE:Y2V02:spine13:para0672', 'COTE:Y2V09.5:spine17:para0358', 'COTE:Y2V09.5:spine17:para0364', 'COTE:Y2V10:spine17:para0259']
  counterevidence: ['COTE:Y3V02:spine16:para0403', 'COTE:Y1V06:spine15:para0105']
  disconfirmed_by: She habitually shades her analysis to please the asker
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y3V02}
knowledge:
- id: K01
  proposition: Ayanokoji is the hidden strategist who changed Ryuen
  state: infers it firmly; asks him; never presses for confirmation
  route: Observation of Ryuen, Ishizaki and Ibuki
  from: Own deduction
  false_belief: false
  evidence: ['COTE:Y1V11.5:spine13:para0182', 'COTE:Y1V11.5:spine13:para0195', 'COTE:Y1V11.5:spine13:para0247']
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y1V11.5}
- id: K02
  proposition: Ayanokoji planted the suspicion that led to the Y1V09 confrontation and arranged the slanders
  state: not shown to know
  route: Reader knows from his narration
  from: Ayanokoji's narration
  false_belief: UNKNOWN
  evidence: ['COTE:Y1V09:spine17:para0266', 'COTE:Y1V09:spine17:para0268', 'COTE:Y1V09:spine17:para0270']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}
- id: K03
  proposition: Ayanokoji stayed away in April and May because of her invitation
  state: believed or feared, then corrected by him
  route: Her own inference from his absence
  from: Herself
  false_belief: true
  evidence: ['COTE:Y3V02:spine17:para0154', 'COTE:Y3V02:spine17:para0155', 'COTE:Y3V02:spine17:para0159']
  span: {valid_from: Y3V02, valid_until: Y3V02, closed_by: Y3V02, evidence_through: Y3V02}
- id: K04
  proposition: Ishigami Kyo approached her on purpose, after seeing her book
  state: does not know; takes him for a reading friend who happened to want the same book
  route: Reader knows from Amasawa's observation and Ishigami's admission to Nanase
  from: Amasawa's narration
  false_belief: true
  evidence: ['COTE:Y3V05:spine16:para0774', 'COTE:Y3V05:spine16:para0778', 'COTE:Y3V05:spine16:para0914', 'COTE:Y3V05:spine17:para0060', 'COTE:Y3V05:spine18:para0124', 'COTE:Y3V05:spine18:para0126']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: K05
  proposition: Nanase Tsubasa filmed her
  state: not shown to know
  route: Amasawa and Horikita know; nobody tells her in the text
  from: Amasawa's narration
  false_belief: UNKNOWN
  evidence: ['COTE:Y3V05:spine16:para0152', 'COTE:Y3V05:spine16:para0166', 'COTE:Y3V05:spine16:para0426']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: K06
  proposition: Who conceived the bait
  state: says that Ryuen contacted her and that she asked; does not state who had the idea
  route: Participation
  from: Herself
  false_belief: UNKNOWN
  evidence: ['COTE:Y3V04:spine18:para0158', 'COTE:Y3V04:spine18:para0170', 'COTE:Y3V05:spine16:para0613', 'COTE:Y3V05:spine16:para0615', 'COTE:Y3V05:spine16:para0618']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: K07
  proposition: Kaneda is attached to her
  state: not shown to notice; calls him a reading friend
  route: Reader knows from narration
  from: External narration
  false_belief: UNKNOWN
  evidence: ['COTE:Y3V02:spine16:para0410', 'COTE:Y3V02:spine17:para0183', 'COTE:Y3V04:spine18:para0265']
  span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V04}
relationships:
- id: D01
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: High; excuses him readily and blames herself first
  leverage_and_dependence: Knows his hidden role and does not use it; once lets his feeling be used by her class (Y3V04)
  disclosure: 'The most she gives anyone: father (Y2V09.5), class worries (Y2V10), love (Y3V04), some wishes (Y3V05)'
  refusal_capacity: Helped a plan to defeat him (Y3V04); refusal of a direct personal request untested
  modifies: [R06 strongest here, R07 confined to him, R04 protects him]
  evidence: ['COTE:Y1V07:spine16:para0110', 'COTE:Y1V11.5:spine13:para0198', 'COTE:Y2V09.5:spine17:para0425', 'COTE:Y3V02:spine17:para0163', 'COTE:Y3V04:spine20:para0237', 'COTE:Y3V04:spine20:para0258', 'COTE:Y3V05:spine18:para0098', 'COTE:Y3V05:spine18:para0100', 'COTE:Y3V05:spine18:para0135']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: D02
  toward: COTE_CHAR_RYUEN_KAKERU
  trust: Thinks him better than he shows; accepts him as leader
  leverage_and_dependence: He can deploy her; she influences whom he hears and when
  disclosure: Question, literary parable, brief warning
  refusal_capacity: Declines invitations and celebrations; no refusal of an order shown
  modifies: [R03, R09]
  evidence: ['COTE:Y1V07:spine28:para0068', 'COTE:Y1V07:spine28:para0073', 'COTE:Y1V11:spine19:para0197', 'COTE:Y1V11:spine19:para0199', 'COTE:Y3V02:spine16:para0413', 'COTE:Y3V03:spine19:para0094', 'COTE:Y3V03:spine19:para0104', 'COTE:Y3V04:spine18:para0170', 'COTE:Y3V05:spine16:para0631']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: D03
  toward: COTE_CHAR_ISHIZAKI_DAICHI
  trust: Fond and patient
  leverage_and_dependence: He heeds her when angry
  disclosure: Admits to him that she was happy to be fetched (Y3V05)
  refusal_capacity: Forbids and corrects him freely
  modifies: [R02, R08]
  evidence: ['COTE:Y1V09:spine16:para0605', 'COTE:Y1V09:spine16:para0744', 'COTE:Y2V02:spine13:para0663', 'COTE:Y2V12.5:spine20:para0141', 'COTE:Y2V12.5:spine20:para0144', 'COTE:Y3V05:spine16:para0502', 'COTE:Y3V05:spine16:para0543', 'COTE:Y3V05:spine16:para0666']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: D04
  toward: COTE_CHAR_IBUKI_MIO
  trust: Friendly toward open irritation
  leverage_and_dependence: None marked
  disclosure: Says that being together is fun
  refusal_capacity: Holds her back lightly, cannot make her stay
  modifies: [R05]
  evidence: ['COTE:Y1V11:spine19:para0196', 'COTE:Y1V11:spine19:para0204', 'COTE:Y1V11:spine19:para0216']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11}
- id: D05
  toward: COTE_CHAR_KATSURAGI_KOHEI
  trust: Sees him as someone who will protect a classmate
  leverage_and_dependence: Arranges occasions in which he must think aloud
  disclosure: States her aim for the class to him
  refusal_capacity: Accepts his rebuke in part and argues back
  modifies: [R05]
  evidence: ['COTE:Y2V04.5:spine14:para0539', 'COTE:Y2V04.5:spine14:para0542', 'COTE:Y2V04.5:spine14:para0544', 'COTE:Y2V04.5:spine14:para0551', 'COTE:Y2V05:spine15:para0464', 'COTE:Y2V05:spine15:para0470']
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V05}
- id: D06
  toward: COTE_CHAR_TOKITO_HIROYA
  trust: Assures him that he would not hurt her
  leverage_and_dependence: Placed beside him by Ryuen and says so
  disclosure: Tells him the reason for her presence
  refusal_capacity: Does not move for his glare
  modifies: [R02]
  evidence: ['COTE:Y2V12:spine19:para0258', 'COTE:Y2V12:spine19:para0263', 'COTE:Y2V12:spine19:para0265', 'COTE:Y2V12:spine19:para0271', 'COTE:Y2V12:spine19:para0279', 'COTE:Y2V12:spine19:para0281']
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: D07
  toward: COTE_CHAR_KANEDA_SATORU
  trust: Reading friend and fellow strategist
  leverage_and_dependence: Unaware of his attachment
  disclosure: Books and class matters
  refusal_capacity: Untested
  modifies: [R01]
  evidence: ['COTE:Y1V11:spine19:para0146', 'COTE:Y3V02:spine17:para0183', 'COTE:Y3V02:spine17:para0185', 'COTE:Y3V02:spine17:para0195']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: D08
  toward: COTE_CHAR_NISHINO_TAKEKO
  trust: Easy friendship
  leverage_and_dependence: None
  disclosure: Fear and happiness about the island, not the declarations
  refusal_capacity: Politely complete
  modifies: [R08]
  evidence: ['COTE:Y3V05:spine16:para0575', 'COTE:Y3V05:spine16:para0589', 'COTE:Y3V05:spine16:para0627', 'COTE:Y3V05:spine16:para0634', 'COTE:Y3V05:spine16:para0693']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: D09
  toward: COTE_CHAR_ICHINOSE_HONAMI
  trust: Gratitude for equal treatment
  leverage_and_dependence: None
  disclosure: Little; tells Ayanokoji that she wants to help her
  refusal_capacity: Can judge her class coldly while liking her
  modifies: [M02]
  evidence: ['COTE:Y1V09:spine13:para0217', 'COTE:Y1V09:spine13:para0223', 'COTE:Y1V09:spine13:para0247', 'COTE:Y1V11:spine19:para0270']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V11}
- id: D10
  toward: COTE_CHAR_YAMAMURA_MIKI
  trust: Offers likeness
  leverage_and_dependence: None
  disclosure: Says that she too is poor at talking
  refusal_capacity: Not relevant
  modifies: [R01]
  evidence: ['COTE:Y2V11:spine13:para0268', 'COTE:Y2V11:spine13:para0275', 'COTE:Y2V11:spine13:para0276', 'COTE:Y2V11:spine16:para0534', 'COTE:Y2V11:spine16:para0537']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: D11
  toward: COTE_CHAR_WANG_MEIYU
  trust: Pet-name friendship across classes
  leverage_and_dependence: None
  disclosure: Light
  refusal_capacity: Not relevant
  modifies: [R01]
  evidence: ['COTE:Y1V08:spine14:para0026', 'COTE:Y1V08:spine14:para0028', 'COTE:Y1V09:spine13:para0147', 'COTE:Y1V09:spine13:para0150', 'COTE:Y1V09:spine13:para0186']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y1V09}
- id: D12
  toward: COTE_CHAR_ISHIGAMI_KYO
  trust: Immediate goodwill
  leverage_and_dependence: He knows more about her than she does about him
  disclosure: Her reading habits and the fact that she has friends to talk to
  refusal_capacity: Untested
  modifies: [R01]
  evidence: ['COTE:Y3V05:spine16:para0834', 'COTE:Y3V05:spine16:para0857', 'COTE:Y3V05:spine16:para0870', 'COTE:Y3V05:spine16:para0905', 'COTE:Y3V05:spine16:para0909', 'COTE:Y3V05:spine18:para0124']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
ordinary_life:
- id: P01
  item: Spends free time reading in the library, nearly every day
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Alone or with a friend; hours changed for others' sake in Y2
  occurrences: [Y1V07, Y1V10, Y2V09.5, Y3V02, Y3V05]
  evidence: ['COTE:Y1V10:spine14:para0233', 'COTE:Y2V09.5:spine17:para0049', 'COTE:Y3V02:spine17:para0318', 'COTE:Y3V05:spine18:para0133']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: P02
  item: Classic mysteries with fair clues. She judges a book by its fairness to the reader, not by whether she solves it; being beaten fairly pleases her and sends her back to reread, a solution from withheld facts disappoints her mildly, and she likes to hear a different reading
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: Told to a fellow reader; also shown by what she carries
  occurrences: [Y1V07, Y2V09.5, Y3V05, COTE:Y3V05:spine16:para0849, COTE:Y3V05:spine16:para0851, COTE:Y3V05:spine16:para0853, COTE:Y3V05:spine16:para0857, COTE:Y3V05:spine16:para0859, COTE:Y3V05:spine16:para0878]
  evidence: ['COTE:Y1V07:spine16:para0101', 'COTE:Y1V07:spine16:para0103', 'COTE:Y2V09.5:spine16:para0312', 'COTE:Y2V09.5:spine16:para0326', 'COTE:Y3V05:spine16:para0851', 'COTE:Y3V05:spine16:para0857']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: P03
  item: Lunch from a convenience store in the classroom; first cafeteria meal with Ayanokoji
  category: SITUATIONAL_CHOICE
  audience_and_constraint: Had been curious but lost the first occasion to go
  occurrences: [Y1V07]
  evidence: ['COTE:Y1V07:spine16:para0077', 'COTE:Y1V07:spine16:para0082', 'COTE:Y1V07:spine16:para0087']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}
- id: P04
  item: Calm cafes; tea and a small baked sweet when alone on the ship
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: Quiet is a taste, not avoidance of people (in Y2V09.5 she readily welcomes near-strangers who join her outing, as likely to be fun); liking for calm cafes is stated; the tea and sweet are one observed choice
  occurrences: [Y2V09.5, Y3V05, COTE:Y2V09.5:spine17:para0189, COTE:Y2V09.5:spine17:para0191, COTE:Y2V09.5:spine17:para0192, COTE:Y2V09.5:spine17:para0193]
  evidence: ['COTE:Y2V09.5:spine17:para0275', 'COTE:Y3V05:spine16:para0159']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: P05
  item: Making bookmarks from pressed flowers; fine craft
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Long habit by report; praised at the camp
  occurrences: [Y2V11 report, Y2V11 contest]
  evidence: ['COTE:Y2V11:spine13:para0709', 'COTE:Y2V11:spine13:para0721', 'COTE:Y2V11:spine13:para0723', 'COTE:Y2V11:spine16:para0097']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: P06
  item: A single poppy
  category: SITUATIONAL_CHOICE
  audience_and_constraint: Chosen freely before Ayanokoji; meant to pay for it herself
  occurrences: [Y3V02]
  evidence: ['COTE:Y3V02:spine17:para0332', 'COTE:Y3V02:spine17:para0334', 'COTE:Y3V02:spine17:para0339']
  span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: P07
  item: Karaoke
  category: SITUATIONAL_CHOICE
  audience_and_constraint: First visit arranged for class purposes; enjoyed greatly
  occurrences: [Y1V11, Y3V02 by Ryuen's summons]
  evidence: ['COTE:Y1V11:spine19:para0161', 'COTE:Y1V11:spine19:para0227', 'COTE:Y3V02:spine16:para0398']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: P08
  item: Festival cashier
  category: ACCOMMODATION
  audience_and_constraint: Could not manage trays and serving
  occurrences: [Y2V07]
  evidence: ['COTE:Y2V07:spine14:para0074']
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y2V07}
- id: P09
  item: Favourite food; music; life at home
  category: UNKNOWN
  audience_and_constraint: Not stated
  occurrences: []
  evidence: ['COTE:Y1V07:spine16:para0061', 'COTE:Y1V11:spine19:para0189']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V05}
written_speech:
- id: V01
  recipient_or_mode: Everyone in ordinary talk
  self_reference: 私
  address: Surname with くん or さん; みーちゃん for Wang Mei-Yu
  register: です／ます throughout; opinions as questions; proverbs and slightly bookish words; level-voiced understatement
  under_stress: Pauses and self-correction when the subject is herself
  would_be_wrong: [Slang, Plain imperatives, おまえ, Long lyrical speeches about books, Sarcasm meant to wound]
  voice_coverage: A
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ['COTE:Y1V06:spine15:para0141', 'COTE:Y1V06:spine15:para0147', 'COTE:Y1V09:spine13:para0147', 'COTE:Y1V09:spine13:para0151', 'COTE:Y1V11:spine19:para0187', 'COTE:Y1V11:spine19:para0189', 'COTE:Y2V02:spine13:para0561', 'COTE:Y3V05:spine16:para0859', 'COTE:Y3V05:spine16:para0880']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: V02
  recipient_or_mode: Someone about to do harm, or misdescribing her choice
  self_reference: 私
  address: Surname with くん or さん
  register: Polite and hedge-free; short complete statements
  under_stress: Becomes plainer, not louder
  would_be_wrong: [Shouting, Pleading, Insults, Dropping polite endings]
  voice_coverage: A
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ['COTE:Y1V09:spine16:para0589', 'COTE:Y1V09:spine16:para0630', 'COTE:Y1V09:spine16:para0744', 'COTE:Y1V09:spine16:para0750', 'COTE:Y1V09:spine16:para0752', 'COTE:Y2V12:spine19:para0254', 'COTE:Y2V12:spine19:para0259', 'COTE:Y3V05:spine16:para0611', 'COTE:Y3V05:spine16:para0631']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: V03
  recipient_or_mode: Ayanokoji, when she wants something
  self_reference: 私
  address: 綾小路くん
  register: Conditionals, trailing pauses, apology, correction of her own excuse
  under_stress: Repeated ごめんなさい; short broken clauses
  would_be_wrong: [Teasing seduction, Use of his given name, Confident demand, Reproach]
  voice_coverage: A
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ['COTE:Y1V07:spine16:para0024', 'COTE:Y1V10:spine14:para0268-0270', 'COTE:Y2V12.5:spine20:para0161', 'COTE:Y3V02:spine17:para0170', 'COTE:Y3V04:spine20:para0237', 'COTE:Y3V04:spine20:para0239', 'COTE:Y3V04:spine20:para0258', 'COTE:Y3V05:spine18:para0108', 'COTE:Y3V05:spine18:para0135', 'COTE:Y3V05:spine18:para0184']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: V04
  recipient_or_mode: Interior speech
  self_reference: 私
  address: 綾小路くん, 龍園くん
  register: Quiet, partly polite even alone, apologetic, spare images of sea and evening
  under_stress: Farewell and apology
  would_be_wrong: [Hidden cynicism, Tactical gloating, Comic asides]
  voice_coverage: B
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y3V03:spine13:para0006', 'COTE:Y3V03:spine13:para0011', 'COTE:Y3V03:spine13:para0017', 'COTE:Y3V03:spine13:para0020', 'COTE:Y3V03:spine13:para0024', 'COTE:Y3V03:spine13:para0027']
  span: {valid_from: Y3V03, valid_until: null, closed_by: null, evidence_through: Y3V03}
abilities:
- id: A01
  capacity: Inference about people and motives from slight evidence
  demonstrated: true
  limits: Weak where she is herself the object; does not see Ayanokoji's uses of her
  willingness: Ready to infer, slow to disclose
  evidence: ['COTE:Y1V06:spine15:para0145', 'COTE:Y1V11.5:spine13:para0195', 'COTE:Y2V09.5:spine17:para0358', 'COTE:Y3V02:spine17:para0154', 'COTE:Y3V04:spine18:para0168']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: A02
  capacity: Strategic diagnosis of her own and other classes
  demonstrated: true
  limits: Cannot make it bind Ryuen
  willingness: Gives it when asked, or to Ayanokoji
  evidence: ['COTE:Y1V11:spine19:para0270', 'COTE:Y2V04.5:spine14:para0500', 'COTE:Y2V10:spine17:para0259', 'COTE:Y2V10:spine17:para0262']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y2V10}
- id: A03
  capacity: Calming angry classmates and speaking for a group
  demonstrated: true
  limits: Cannot hold a strong boy by force
  willingness: High when harm is near; volunteers at once as responsible student for a mixed camp group in Y1V08; no wish for lasting office shown
  evidence: ['COTE:Y1V08:spine14:para0024', 'COTE:Y1V08:spine14:para0025', 'COTE:Y1V09:spine16:para0605', 'COTE:Y1V09:spine16:para0613', 'COTE:Y1V09:spine16:para0755', 'COTE:Y2V12:spine19:para0282']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: A04
  capacity: Fine manual work and high academic marks
  demonstrated: true
  limits: None shown
  willingness: Enjoys craft
  evidence: ['COTE:Y2V11:spine13:para0721', 'COTE:Y2V11:spine16:para0085', 'COTE:Y2V11:spine16:para0097', 'COTE:Y3V01:spine16:para0353']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y3V01}
- id: A05
  capacity: Physical performance
  demonstrated: false
  limits: Slow, soon out of breath, clumsy with trays
  willingness: Takes part when needed
  evidence: ['COTE:Y1V08:spine13:para0052', 'COTE:Y2V07:spine14:para0074', 'COTE:Y2V09.5:spine16:para0342', 'COTE:Y3V04:spine18:para0206', 'COTE:Y3V05:spine16:para0450']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y3V05}
stress:
- id: X01
  load: Distance from Ayanokoji after his transfer
  observed_change: Silent, eyes lowered, loses spirit when he is mentioned, hides behind a bookcase
  recovery: Returns to her usual talk within one conversation once he comes to her; tears of happiness
  singular: false
  evidence: ['COTE:Y3V02:spine16:para0410', 'COTE:Y3V02:spine16:para0417', 'COTE:Y3V02:spine16:para0466', 'COTE:Y3V02:spine17:para0147', 'COTE:Y3V02:spine17:para0179', 'COTE:Y3V02:spine17:para0364']
  span: {valid_from: Y3V02, valid_until: Y3V02, closed_by: Y3V02, evidence_through: Y3V02}
- id: X02
  load: Waiting for expulsion on the island
  observed_change: Still, does not turn round, grips and releases her jacket hem, moves the sand with her toes, repeats apologies
  recovery: Seen happy yet apologetic soon after; talks of it calmly to friends days later
  singular: true
  evidence: ['COTE:Y3V04:spine20:para0206', 'COTE:Y3V04:spine20:para0214', 'COTE:Y3V04:spine20:para0236', 'COTE:Y3V04:spine20:para0254', 'COTE:Y3V04:spine20:para0314', 'COTE:Y3V05:spine16:para0563', 'COTE:Y3V05:spine16:para0627']
  span: {valid_from: Y3V04, valid_until: Y3V05, closed_by: Y3V05, evidence_through: Y3V05}
- id: X03
  load: A fight about to start
  observed_change: Speech becomes firmer and more exact
  recovery: Bows and apologises, or proposes to go on with the discussion
  singular: false
  evidence: ['COTE:Y1V09:spine16:para0744', 'COTE:Y1V09:spine16:para0758', 'COTE:Y2V12:spine19:para0263', 'COTE:Y2V12:spine19:para0290']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: X04
  load: Two days without contact with Ayanokoji
  observed_change: Checks a silent phone, walks a little faster alone, sends three messages
  recovery: Seeing him
  singular: true
  evidence: ['COTE:Y3V05:spine16:para0479', 'COTE:Y3V05:spine16:para0481', 'COTE:Y3V05:spine16:para0729', 'COTE:Y3V05:spine18:para0048', 'COTE:Y3V05:spine18:para0049', 'COTE:Y3V05:spine18:para0081']
  span: {valid_from: Y3V05, valid_until: Y3V05, closed_by: Y3V05, evidence_through: Y3V05}
negative_constraints:
- id: N01
  unlikely: Starts or approves physical violence
  basis: REPEATED_CHOICE_AGAINST
  scope: General
  evidence: ['COTE:Y1V09:spine16:para0630', 'COTE:Y1V09:spine16:para0744', 'COTE:Y2V12:spine19:para0254']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: N02
  unlikely: Uses a private secret as a threat
  basis: REPEATED_CHOICE_AGAINST
  scope: Persons she knows
  evidence: ['COTE:Y1V11.5:spine13:para0198', 'COTE:Y1V11.5:spine13:para0247', 'COTE:Y2V09.5:spine17:para0157']
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: N03
  unlikely: Reproaches Ayanokoji for a refusal or an absence
  basis: REPEATED_CHOICE_AGAINST
  scope: '@Y2 to @Y3V05'
  evidence: ['COTE:Y2V12.5:spine20:para0173', 'COTE:Y3V02:spine17:para0163', 'COTE:Y3V05:spine12:para0715']
  span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: N04
  unlikely: Lets friends blame Ryuen for her decision on the island
  basis: REFUSAL
  scope: Among classmates
  evidence: ['COTE:Y3V05:spine16:para0611', 'COTE:Y3V05:spine16:para0631', 'COTE:Y3V05:spine16:para0634']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: N05
  unlikely: Accepts being bought back from expulsion with private points when the plan depends on real risk
  basis: REFUSAL
  scope: Y3V04 situation only
  evidence: ['COTE:Y3V04:spine18:para0174', 'COTE:Y3V04:spine18:para0177', 'COTE:Y3V04:spine18:para0219']
  span: {valid_from: Y3V04, valid_until: Y3V04, closed_by: Y3V04, evidence_through: Y3V04}
- id: N06
  unlikely: Celebrates a victory whose method troubles her
  basis: AVERSION
  scope: One clear case
  evidence: ['COTE:Y2V10:spine17:para0248', 'COTE:Y2V10:spine17:para0250', 'COTE:Y2V10:spine17:para0252']
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}
- id: N07
  unlikely: Drops polite speech, even in anger
  basis: REPEATED_CHOICE_AGAINST
  scope: All recipients shown
  evidence: ['COTE:Y1V09:spine16:para0752', 'COTE:Y2V12:spine19:para0259', 'COTE:Y3V05:spine16:para0631']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y3V05}
counterexamples:
- id: C01
  against: [R02, M02]
  conduct: Hears the laxative plan and is not shown objecting to Ryuen
  resolution: R03 governs when the harm is the leader's plan; she criticises it afterwards. A real moral limit, not an exception to be explained away
  evidence: ['COTE:Y1V11:spine19:para0330', 'COTE:Y1V11.5:spine13:para0230', 'COTE:Y1V11.5:spine13:para0237']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11.5}
- id: C02
  against: [V01, D01]
  conduct: Tells Kamuro that she was not listening, probably untruthfully
  resolution: R04; the untruth protects another's secret. That she had heard is Ayanokoji's judgement
  evidence: ['COTE:Y2V09.5:spine17:para0157', 'COTE:Y2V09.5:spine17:para0159', 'COTE:Y2V09.5:spine17:para0164']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: C03
  against: [M05]
  conduct: Helps restrain Ayanokoji and pulls him out before Katsuragi
  resolution: Playful or practical compulsion among friends, admitted aloud in the first case
  evidence: ['COTE:Y2V02:spine13:para0529', 'COTE:Y2V02:spine13:para0530', 'COTE:Y2V02:spine13:para0564', 'COTE:Y2V04.5:spine14:para0533']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
- id: C04
  against: [M02]
  conduct: Collaborates in the vote that spares Ryuen, which costs Manabe her place
  resolution: She had accepted that someone must go, herself included, and thought Ryuen necessary; she was very probably told the target. A real cost, not to be explained away
  evidence: ['COTE:Y1V10:spine14:para0255', 'COTE:Y1V10:spine18:para0730', 'COTE:Y1V10:spine18:para0733', 'COTE:Y1V10:spine18:para0854', 'COTE:Y1V11:spine19:para0144']
  span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V11}
- id: C05
  against: [M05, R06]
  conduct: Lets Ayanokoji's feeling be used as a lever
  resolution: R09 wins; she calls it unfair and apologises
  evidence: ['COTE:Y3V04:spine20:para0231', 'COTE:Y3V04:spine20:para0233', 'COTE:Y3V04:spine20:para0237', 'COTE:Y3V04:spine20:para0258', 'COTE:Y3V04:spine20:para0259']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: C06
  against: [R08, M06]
  conduct: Says in the narrated call that she wants to be commanded
  resolution: UNRESOLVED; compatible with ownership (she speaks first and sets a condition) and with compliance
  evidence: ['COTE:Y3V04:spine18:para0168', 'COTE:Y3V04:spine18:para0170', 'COTE:Y3V04:spine18:para0174', 'COTE:Y3V05:spine16:para0613']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V05}
scenario_permissions:
- domain: Canonical encounter with classmates or Ayanokoji
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REALIZATION_BOUNDED
  reason: Dense direct speech in all three years; choose the state first
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: Ordinary social life, books, cafes, crafts
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REALIZATION_BOUNDED
  reason: Best attested domain; do not invent a favourite food or family scenes
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: High-stakes strategy
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_REGISTER_ONLY
  reason: Needs a leader, a class and a real cost; one full case of self-sacrifice only
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: Dispute with Ryuen face to face
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: No open defiance shown; R03 gives the shape and not the outcome
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: Romantic scene with Ayanokoji
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_REGISTER_ONLY
  reason: Depicted boundary only (declared feelings, held hands, plans, no formal relationship)
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: Sexual scenario
  permission: ABSTAIN_CHARACTER_SPECIFIC
  voice_permission: VOICE_ABSTAIN
  reason: She is a student; nothing of the kind is depicted and none may be generated
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: Transfer to another setting
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: Keep the offer with an exit, courtesy, touch to stop harm; drop anything that depends on expulsion
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
abstention:
- question: Would she refuse Ryuen to his face over a purpose she thought wrong?
  missing_evidence: A direct order she rejects
  gate: Do not predict refusal or obedience as certain
  would_resolve: A scene in which the purpose serves neither class nor friend
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: How much of the bait plan did she guess before she asked for orders?
  missing_evidence: The content of his instructions in Y3V04, any earlier discussion, and since when he had her in mind
  gate: The plan was Ryuen's and predates her offer; her offer came before his order. Do not make her its deviser, and do not have her ordered before she offers
  would_resolve: An account by Ryuen or the full call
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: How would she respond to learning that Ayanokoji had used her?
  missing_evidence: Any disclosure to her
  gate: No forgiveness or rupture asserted
  would_resolve: A disclosure scene
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: What does she think their relationship now is?
  missing_evidence: Her own statement; only his narration defines it
  gate: Do not call them a couple
  would_resolve: A conversation about it
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: What happens between her and Ishigami?
  missing_evidence: His purpose and any second meeting
  gate: Do not infer harm, seduction or insight
  would_resolve: Later contact
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: When is the monologue spoken?
  missing_evidence: A date or place in the text
  gate: The link to the Y3V04 beach is an inference
  would_resolve: A later reference by her or the narration
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: Mother, childhood, earlier friends
  missing_evidence: All of it
  gate: Leave blank
  would_resolve: Direct disclosure
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
```

The rules with the thinnest base are R08 and R09, each from one event. R04 depends in part on Ayanokōji's opinion of what she had understood. R06 depends on reading several scenes together; the @Y3V05 clause should not be carried back into earlier years or extended to other people.
