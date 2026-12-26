---
title: "LOGH MACRP-01 U4 review disposition record (draft)"
artifact_id: "LOGH-MACRP-01-U4-DISPOSITION-RECORD"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: U4 review disposition record (draft)

This record covers the two U4 reviews of the 17 compact models that no earlier review sampled. For each finding it says what the principal did with it, and it lists the changes that took those compacts from draft 0.1 to draft 0.3. It also lists the derived drafts regenerated from them. It is operational provenance. It is not character evidence and confers no authority. Every artifact it names stays `draft_noncurrent` (protocol Section 9.3). The tranche 4 record, `LOGH_MACRP_01_REVIEW_DISPOSITION_RECORD.md`, covers drafts 0.1 to 0.2 and is not changed by this record.

## 1. Inputs

| Input | What it is | SHA-256 |
|---|---|---|
| `reviews/LOGH_MACRP_01_REVIEW_A_U4_1.md` | U4 group 1 review: Eisenach, Fahrenheit, Lichtenlade, Evangeline, Littenheim, Benemünde, Erwin Josef II, Kesselring, Boltik, Dominique (separate context) | `911308b329dcdff8c826b17edbdfa2dd8e30019d5aac9f56e12021e2a7ec2c3e` |
| `reviews/LOGH_MACRP_01_REVIEW_A_U4_2.md` | U4 group 2 review: Bagdash, Patrichev, Fischer, Mashengo, Ivan Konev, Boris Konev, Jessica Edwards (separate context) | `03557c0e33f648cd58af4e08dab034fc09b8eee0dc8b1125a1e56c6b05e45cb2` |
| Draft 0.1 of the 17 compacts | As committed in tranche 3. These are the exact bytes the reviewers received (prelaunch digests, run record Section 6) | Per file in Section 9 |

The two reviewers worked from the same packet (`packets/review_u4/`). It held the 17 compacts, the frozen finding records, the occurrence, reconciliation and erratum registers, and the Japanese source text. Neither reviewer saw a probe, a response or a judgment. The 17 compacts had not been through any earlier review sample (run record Section 12.2).

## 2. Order of work and custody

1. **Seal first.** Protocol Section 10.4 requires the fresh U3 probe set to be sealed before any revision, because U3 tests five of these compacts (Fahrenheit, Lichtenlade, Evangeline, Littenheim, Erwin Josef II). It was sealed, and the seal was published in tranche 5 (commit `63eca06d0611c0cf2514df792f8c0298138bb600`). Only after that push did the principal make any 0.3 edit.
2. **The principal has not opened the U3 sealed files.** The principal knows only their digests and counts (run record Section 10). Nothing in the sealed probe set informed any fix.
3. **What drove the fixes.** Only the two U4 review records. No test result bears on these 17 compacts.

## 3. How the principal checked each finding

- **Source check before acceptance.** For every MATERIAL and BLOCKING finding, the principal opened the cited lines in the working-plane Japanese text. The check confirmed the quoted strings and the speaker or narrator attribution. Most MINOR findings were checked the same way. Where a MINOR finding was accepted on the reviewer's locators, the disposition tables below say so. Wherever a fix states something new, such as a quotation, a speaker or a register, the principal opened that line before writing it.
- **Line numbers** in this record are 1-based and match the packet chapter files. Locators in the 0.3 drafts are at section level.
- **Speaker attribution.** Several findings turn on who speaks a line next to a narrated name. In each case the principal read the surrounding exchange and kept only lines the narration assigns to the subject. Examples:
  - M10-C10 §Ⅱ L123–125: Eisenach acts, and Mittermeyer speaks.
  - M08-C03 §Ⅱ L113: the line is Bittenfeld's.
  - M04-C04 §Ⅱ L141: お前さん is Poplin's, while Ivan's lines are L131, L135 and L139.
  - M04-C08 §Ⅴ L347 and L351 are Ivan's: L343 and L353 name him.
- **Scope.** The principal read the passages the reviews name, and further only where a fix needed the surrounding scene. The reviews' sampling limits still apply (Section 10).

## 4. Group 1 dispositions

The group 1 review recommends 17 targeted fixes in its Section 10. Sixteen are accepted in full. G1-F11 is accepted in part.

| Fix | Severity | Compact | Disposition | Principal's source check | Where applied |
|---|---|---|---|---|---|
| G1-F01 | BLOCKING | Eisenach | Accepted. "A rare full utterance at the vigil" and the matching mechanism half are removed. | M10-C10 §Ⅱ L123 (Eisenach throws the water); L123–125: the rebuke is spoken by 上席者たるミッターマイヤー. Finding erratum FE-03. | Mechanisms; Voice |
| G1-F02 | MATERIAL | Fahrenheit | Accepted. おれ + 卿 to Bittenfeld removed; 小官 to Braunschweig's camp added. | M08-C03 §Ⅱ L111 is Fahrenheit's and L113 is Bittenfeld's (L115 names him). M02-C08 §Ⅱ L275–281. Finding erratum FE-04. | Voice |
| G1-F03 | MATERIAL | Fahrenheit | Accepted. The M03–M07 gap is restated. | M05-C06 §Ⅳ L315, L331, L343; M07-C07 §Ⅲ L193–203. | Mechanisms; Gaps and abstention |
| G1-F04 | MATERIAL | Kesselring | Accepted. The register switch comes before the kinship address. | M04-C09 §Ⅱ: L119 (still あなた); L127 (Rubinsky's irony); L129–131 (the coarse switch, 粗野なものに一変); L143 (お前 … ルパート); L153 (rage at his name). Finding erratum FE-08. | States; Mechanisms and errors |
| G1-F05 | MATERIAL | Kesselring | Accepted. Plain おれ with Dominique and with Degsby added. "Plain warmth to anyone" removed. | M04-C03 §Ⅲ L303; M04-C07 §Ⅴ. Finding erratum FE-09. | Voice; Gaps and abstention |
| G1-F06 | MATERIAL | Dominique | Accepted. Address to Rubinsky corrected: あなた in M05–M07, あんた from M08. | M05-C03 §Ⅳ L287, L297; M07-C09 §Ⅵ L447–489; M08-C08 §Ⅱ L185–247; M10-C03 §Ⅲ L273–293. Finding erratum FE-11. | Voice |
| G1-F07 | MATERIAL | Dominique | Accepted. Three further interlocutors added; "one interlocutor" removed. | M04-C03 §Ⅲ L297–307 (Rupert; 「どうぞ、なにかしら」 L307); M08-C08 §Ⅱ L203–205 (「どう、元気？」); M10-C09 §Ⅳ L363 (「…でも、わたしは同情しません」). Finding erratum FE-10. | YAML block; Voice; Gaps and abstention |
| G1-F08 | MINOR | Eisenach | Accepted. Locators and labels corrected. | M10-C08 §Ⅱ L167 (同調しようとはしなかった); M08-C08 §Ⅰ L35 (a generic reputation); M08-C04 §Ⅴ L405. The しまった locator (M07-C01 §Ⅴ) is the reviewer's. | Reputation versus conduct; Mechanisms |
| G1-F09 | MINOR | Fahrenheit | Accepted. Youngest of the five; the piety and "institution, not persons" items bounded. | M01-C01 §Ⅰ L121 (五人中最年少). The dynastic formula (M02-C08 §Ⅱ) and the M07–M08 regard are on the reviewer's locators. | States; Mechanisms; Voice |
| G1-F10 | MINOR | Lichtenlade | Accepted. The death order is the Emperor's; the beaten man is the seal-room official; わし, 卿 and the direct 臣 added. | G01-C06 §Ⅲ L207 (Friedrich IV); M02-C09 §Ⅱ L337–359 (宿直の年老いた官僚). | States; Voice; Others' conduct toward him |
| G1-F11 | MINOR | Evangeline | **Accepted in part.** EV-02 is not accepted: "sings him awake" stands, because M03-C02 §Ⅳ L223–225 gives her sung wake-up call (「ミッヘル…起きなさい…」; その歌声). EV-06, EV-09, EV-13 and EV-16 are accepted, and a voice section is added. [Tranche 18: EV-09 misread its citation. 妻に相談して (L255) concerns Reuenthal's orderly; at L253 Mittermeyer admits he forgot to ask her about the baby. The bound is corrected (`../tests/LOGH_MACRP_01_T18_CORRECTION_RECORD.md`, Section 5).] | M09-C09 §Ⅳ L291 (あたためていたのだろう, a conjecture from his side); L255 (妻に相談して); M06-C04 §Ⅱ L233; M10-C10 §Ⅳ L329, §Ⅴ L491–503. | YAML block; Episodes; Mechanisms; Relationships; Voice |
| G1-F12 | MINOR | Littenheim | Accepted. The explosion's agent is hedged; the regency motive and a voice section are added. | M02-C06 §Ⅱ L285 (おそらくは人為的); M02-C02 §Ⅱ L139. | Episodes; Voice |
| G1-F13 | MINOR | Benemünde | Accepted. "Fifteen years ago", not an age; the title is Marchioness (侯爵夫人); the ball is a general practice; verbal reproach of the Emperor added. | G01-C02 §Ⅰ L117 (一五年前); 侯爵夫人 throughout; §Ⅴ L387; G01-C06 §Ⅲ L321; G01-C06 §Ⅰ L23. Finding errata FE-05 and FE-06. | Title and heading; Episodes; Mechanism; Voice |
| G1-F14 | MINOR | Erwin Josef II | Accepted. The locator for the narrator's blame of the adults is corrected. | M04-C05 §Ⅰ L63 (周囲のおとなたちこそ、罪を問われる). | Episodes; Others' conduct toward him |
| G1-F15 | MINOR | Kesselring | Accepted. The ambition offer misfires and the blackmail works; Dominique's part is first disclosed at M04-C09 §Ⅱ. | M04-C07 §Ⅴ L415, L429; M04-C09 §Ⅱ L181–183 (あの売女！). Finding erratum FE-12. | Mechanisms and errors; Relationships |
| G1-F16 | MINOR | Boltik | Accepted. Rubinsky's verdict corrected; the untraced "open challenge to a superior" removed. | M04-C06 §Ⅴ L401 (功をあせった), L407 (一枚上手). | Mechanisms and errors; Voice |
| G1-F17 | MINOR | Dominique | Accepted on the reviewer's reading. "Acts against interest" becomes care without visible payoff. | MECH-S10-12 wording; F-S10 §4. | Mechanism |

## 5. Group 2 dispositions

The group 2 review recommends 28 targeted fixes in its Section 10. All 28 are accepted. G2-F04 is accepted with a corrected locator.

| Fix | Severity | Compact | Disposition | Principal's source check | Where applied |
|---|---|---|---|---|---|
| G2-F01 | MATERIAL | Bagdash | Accepted. "Professions of ideological conversion" removed from the exclusions; it is contradicted and traces to no frozen record. | M02-C05 §Ⅴ L591 (「転向します…」), L601 (生きるための方便); M02-C07 §Ⅲ L287 (「私は転向者だ」). | Voice |
| G2-F02 | MATERIAL | Fischer | Accepted. The joke at M10-C02 §Ⅳ is restored as narrator-attributed reported speech. | M10-C02 §Ⅳ L301 (めずらしく冗談を口にしたという), L303 (the joke, 私 + polite, to Yang). Finding erratum FE-07. | Voice |
| G2-F03 | MATERIAL | Ivan Konev | Accepted. "No political view" removed; his stated views in two exchanges added. | M04-C04 §Ⅱ L131, L135, L139 (Ivan); L129, L133, L137, L141 (Poplin); G02-C07 L255–261 (Ivan at L257 and L261, after L255 names him). | Narrow-model note; Episodes; Gaps and abstention |
| G2-F04 | MATERIAL | Ivan Konev | Accepted, with a corrected locator: the dogfight is in **M01-C08 §Ⅴ**, not §Ⅵ (section Ⅴ runs L479–620). "No directly presented combat scene" removed; the unison boast bounds "theatrical boasting". | M01-C08 §Ⅴ L539, L549–553 (「あたるものかよ！」; 異口同音に四名は豪語), L557, L573 (四機の敵を葬りさったコーネフ); dated by M01-C07 L507. | Episodes; Voice; Gaps and abstention |
| G2-F05 | MATERIAL | Boris Konev | Accepted. The kinship is stated by the narrator; "no interaction" stands. | M06-C03 §Ⅰ L27 (イワン・コーネフの従兄); M04-C05 §Ⅳ L449; M04-C09 §Ⅳ L391. | Relationships |
| G2-F06 | MATERIAL | Jessica Edwards | Accepted. Yang → Jessica is restated as mixed and changing. | M01-C04 §Ⅱ L229–233 (silent agreement; 「いや、そんなことはないよ」); M02-C05 §Ⅴ L691 (not a word); M02-C07 L609 (the time needed to recover). | Relationships |
| G2-F07 | MINOR | Bagdash | Accepted. The gun scene runs the other way. | M02-C05 §Ⅴ L623 (checked); L633–665 on the reviewer's locators. | States |
| G2-F08 | MINOR | Bagdash | Accepted on the reviewer's locators. "Proves accurate" bounded. | M02-C05 §Ⅰ, §Ⅲ (L161, L333). | States |
| G2-F09 | MINOR | Bagdash | Accepted on the reviewer's locators. "Coercive" relabelled 辛辣; two causes of failure. | M08-C09 §Ⅱ L233. | Mechanisms and errors |
| G2-F10 | MINOR | Bagdash | Accepted on the reviewer's locators. The M10-C05 instance is a credibility objection; one label category. | M10-C05 §Ⅲ L199–203. | States; Mechanisms and errors |
| G2-F11 | MINOR | Bagdash | Accepted. The register split is added; Julian → Bagdash changes over time. | M02-C09 §Ⅵ L757 (checked); M02-C05 §Ⅴ L637, L653, L677 on the reviewer's locators. | Voice; Relationships |
| G2-F12 | MINOR | Patrichev | Accepted. An unarmed attacker, and a gun already in hand that he does not use. | G04-C06 §Ⅰ L85–91. | States |
| G2-F13 | MINOR | Patrichev | Accepted. The repeated line and the failure of humour under fear are added. | G04-C06 §Ⅰ L85–91; M03-C06 §Ⅰ L111 (reviewer's locator). | States; Mechanisms |
| G2-F14 | MINOR | Patrichev | Accepted on the reviewer's locators. あんた to Imperial officers; いやみ toward an adversary bounds the sarcasm exclusion. | G04-C06 §Ⅱ; G04-C07 §Ⅰ–Ⅱ. | Voice |
| G2-F15 | MINOR | Fischer | Accepted on the reviewer's locators. "Julian must now do fleet control himself" removed; the loss is shown at M08-C05 §Ⅱ. | M08-C05 §Ⅱ L185–191. | Episodes |
| G2-F16 | MINOR | Fischer | Accepted. "Seniority closes the question" replaced by the narrator's hedged inference. | M07-C03 §Ⅱ L319, L325, L329 (年長者たるフィッシャーの正しさを認めたのであろう). | Episodes; Mechanism |
| G2-F17 | MINOR | Mashengo | Accepted. "Propaganda" corrected to Marinesk's decoy report. | M05-C03 §Ⅴ L331–335. | States |
| G2-F18 | MINOR | Mashengo | Accepted. Only Poplin teases; Schönkopf refills Julian's glass. | M07-C05 §Ⅰ L11–15, L31. | Relationships |
| G2-F19 | MINOR | Mashengo | Accepted. 正直に is the narrator's adverb. | M04-C07 §Ⅲ L229, L231. | States |
| G2-F20 | MINOR | Mashengo | Accepted. The 忠誠心と膂力 locator moves to M04-C05 §Ⅲ; the article attacks Frederica herself. | M03-C05 §Ⅰ L49; M04-C05 §Ⅲ L335; M03-C06 §Ⅲ L277–281. | States |
| G2-F21 | MINOR | Ivan Konev | Accepted. おれ + お前さん with barbs, polite to Murai, ミンツくん, and his loyalty to Poplin are added. Only Ivan's own lines are attributed to him. | M04-C08 §Ⅴ L347, L351 (Ivan; L353 names him); M05-C07 §Ⅱ L153, L155; G02-C03 L405; G02-C02 L77; G02-C05 L189–191; G02-C07 L45. | Patterns; Voice |
| G2-F22 | MINOR | Boris Konev | Accepted. M07-C04 removed from the church-scorn row; the borrowed origin added. | M02-C07 §Ⅰ L33, L37–43 (大部分は受け売り); M06-C08 §Ⅰ L61. | Episodes; Mechanisms |
| G2-F23 | MINOR | Boris Konev | Accepted. The state range runs to M10-C05 §Ⅲ, with a row for M06-C08 to M10. | M08-C09 §Ⅱ L237–239; M09-C05 §Ⅰ L17–23; M10-C02 §Ⅱ L179, §Ⅳ L423; M10-C05 §Ⅲ L193. | YAML block; Episodes; Relationships |
| G2-F24 | MINOR | Boris Konev | Accepted. The windfall daydream, outward 閣下 to Rubinsky, and an (AI) mark on "a form of trust" added. | M02-C04 §Ⅲ L285; M02-C07 §Ⅰ L15; M06-C03 §Ⅰ L27 (幼なじみ); M06-C08 §Ⅰ L69. | Episodes; Mechanisms; Voice; Relationships |
| G2-F25 | MINOR | Jessica Edwards | Accepted on the reviewer's locators. Sequencing observed, with tactical intent marked AI; the escalation rule is AI with one clear instance. | M01-C04 §Ⅰ L135–155; M02-C05 §Ⅳ L545–553; F-S08 O019. | Mechanisms |
| G2-F26 | MINOR | Jessica Edwards | Accepted. The exclusions hold for non-violent settings only. | M02-C05 §Ⅳ L545, L549, L553 (でておいき). | Voice |
| G2-F27 | MINOR | Jessica Edwards | Accepted. The pre-M01 state is split into the cadet era and the teacher after the academy. | G04-C09 §Ⅴ L291–293; G04-C04 §Ⅳ L301–323 (checked); M02-C01 §Ⅴ on the reviewer's locators. | YAML block; States |
| G2-F28 | MINOR | Jessica Edwards | Accepted. Her organizing capacity before M01 is attested by the narrator. | G04-C09 §Ⅴ L293 (組織力と指導力と説得力において、ヤンより優秀). | States; Gaps and abstention |

## 6. Further bounds from review rows outside the fix lists

Some review rows are PASS_WITH_BOUND items or pattern notes that neither review's Section 10 lists. Where the bound was a plain narrowing that the principal could check, it was applied as well. These edits are tagged with the review and the row ID.

| Review row | Compact | Change | Principal's check |
|---|---|---|---|
| Group 1 §7 (U8) | Kesselring | "An unpolished threat in front-stage settings" removed: it traces to no frozen record (see Section 7). | Trace against F-S10 and F-S11 |
| BG-16 | Bagdash | Bagdash ↔ Boris Konev: a pair in narration only; no exchange between the two men is represented. | M10-C02; M10-C05 §Ⅲ L193 |
| Group 2 §8 and §9 pattern 6 | Bagdash | BA3 begins at M02-C09 §Ⅵ, where Yang already consults him on intelligence tradecraft. | M02-C09 §Ⅵ L747–757 |
| FI-01 | Fischer | 初老 (narrator) against 中年 (Julian's diary). | Reviewer's locators (G02-C04) |
| FI-15 | Fischer | That his expertise was never passed on is marked AI. | M08-C05 §Ⅱ |
| IK-13 | Ivan Konev | The private-scene gap holds only if "private" means unobserved. | M04-C08 §Ⅴ L335–356 |
| JS-15 | Jessica Edwards | "Independent of Lap" removed; she frames the friendship through Lap. | G04-C04 §Ⅳ L307, L323 |
| PT-23 | Patrichev | Brief duty appearances outside G04 are noted; his personal life remains a gap. | Reviewer's locators (M03-C06 §Ⅰ; M05-C07 §Ⅲ) |

## 7. Untraced content removed

The U8 check traces each compact drafted after the Supplement 1 index was seen against the frozen records. The aim is to catch content that could have come from the analyst's exposure rather than the evidence. Both reviews found no checked item that lacks frozen support and also imports source or event detail. Four "would sound wrong if" items, however, traced to no frozen record. Because those compacts were drafted after exposure, the principal removed each of them rather than relabelled it:

- Kesselring: "plain warmth to anyone" (also countered by M04-C03 §Ⅲ) and "an unpolished threat in front-stage settings" (not contradicted, but untraced).
- Boltik: "an open challenge to a superior" (untraced).
- Bagdash: "professions of ideological conversion" (untraced and contradicted, G2-F01).

All four are negative constraints. None added a fact about the characters, but each narrowed what a reconstruction could say without evidence. They are signals that unsupported constraints can creep into compacts drafted after exposure. The group 2 review also identifies one conflation of frozen content, MS-24 (G2-F18), and two relabellings, JS-10 and BG-12 (G2-F25, G2-F10). These are corrected as listed above.

## 8. Finding errata

The frozen finding records are historical snapshots and are not edited (protocol Section 13.2). The defects below trace to them and continue the numbering of the tranche 4 record (FE-01, FE-02). The 0.3 drafts cite these entries where a correction departs from a finding.

| Erratum | Finding | Defect | Source | Raised by |
|---|---|---|---|---|
| FE-03 | F-S06 O043 (M10-C10 bullet), M9, the counter line and the opacity note | They give Mittermeyer's vigil rebuke to Eisenach. Eisenach throws the water; the rebuke is Mittermeyer's. | M10-C10 §Ⅱ L123–125 | G1-F01 |
| FE-04 | F-S11 O044 | It lists "おれ + 卿 to Bittenfeld (M08-C03 §Ⅱ L113)" for Fahrenheit. L113 is Bittenfeld's line. | M08-C03 §Ⅱ L111–115 | G1-F02 |
| FE-05 | F-S10 O095 | "Frightened girl at 15": 一五年前 means fifteen years ago, not an age. | G01-C02 §Ⅰ L117; §Ⅴ L387 | G1-F13 |
| FE-06 | F-S10 §3.8 heading | "Countess (Marchioness)": the text has 侯爵夫人 throughout. | G01-C02; G01-C06 | G1-F13 |
| FE-07 | F-S12 O160 (and §7.3) | "M10-C02 §Ⅳ L302 is not Fischer" uses 0-based numbering. The 1-based L303 is the joke the narrator attributes to Fischer. | M10-C02 §Ⅳ L301–303 | G2-F02 |
| FE-08 | F-S11 MECH-S11-8, error line | "Kesselring's backstage register erupts once kinship is invoked": the switch comes before the kinship address. | M04-C09 §Ⅱ L127–153 | G1-F04 |
| FE-09 | F-S11 §7 | "Kesselring with peers or intimates: none found" is countered. | M04-C03 §Ⅲ L299, L303, L331 | G1-F05 |
| FE-10 | F-S11 §7 | "Dominique is attested with one interlocutor only" is countered. | M04-C03 §Ⅲ; M08-C08 §Ⅱ; M10-C09 §Ⅳ | G1-F07 |
| FE-11 | F-S11 O053 | It lists あなた for M08-C08 and M10-C03, where the text has あんた. | M08-C08 §Ⅱ L185–247; M10-C03 §Ⅲ L273–293 | G1-F06 |
| FE-12 | F-S10 §8 | "Dominique's part is disclosed at M05-C03 §Ⅳ": Rubinsky first discloses it at M04-C09 §Ⅱ. | M04-C09 §Ⅱ L181–183 | G1-F15 |

The group 2 review also notes several items inherited from the findings: F-S08 O033, O036 and O050, an F-S08 entry behind FI-08, and the kinship kept as a guess. These are labels or scope narrower than the source rather than errors of attribution. They are corrected in the compacts and not listed as errata.

## 9. File digests

The 0.3 edits are targeted replacements. Each carries an inline tag `[0.3: … (U4 Gn-Fnn)]` or `[0.3: … (U4 group n review, row)]`. The 0.1 wording therefore stays recoverable from the tranche 3 commit. Each changed compact gains a `model_version` line in its YAML block, after `basis:`.

### 9.1 The 17 compacts, draft 0.1 to draft 0.3

| Compact (under `drafts/models/`) | v0.1 SHA-256 (tranche 3; the reviewers' input) | v0.3 SHA-256 |
|---|---|---|
| `LOGH_MACRP_01_COMPACT_BAGDASH.md` | `5966ee358a42871cc8fd8bbb62888d31726ba38bc0c2f7691e8a72960dd4297d` | `0f03f42df0882cc53afca5eee20abfa0d89f27b727c6922460c0c2889e14b45c` |
| `LOGH_MACRP_01_COMPACT_BENEMUNDE.md` | `3b631538e8c7c8c8e6d15188f3214ad65343fbceb15a156a68397daf8fd0465d` | `72d08d555e5e312f14c77799931e49102189fa1e4a4a6156e79fc8b0d8380450` |
| `LOGH_MACRP_01_COMPACT_BOLTIK.md` | `1f716ab8651c54a4235c70340d53796cf2181d194bb4726202959da857c1b362` | `0de694871c1fea24b5cf0b687900005ddb5b9c46cd59b07c5b9d3442b4b32b67` |
| `LOGH_MACRP_01_COMPACT_BORIS_KONEV.md` | `74e3ff3c48b10c19acfff2bc8b0bfaabc0539d5d80f76fb206eee469f98f9062` | `3807850d5d028a3235644abbc39ef7a3d1178320bd5fbeae909778c5a9572235` |
| `LOGH_MACRP_01_COMPACT_DOMINIQUE.md` | `0b70599d4747b8a40808a21d658e5312e357a75aa4132f72a771f75db3b892e6` | `3c78c68a1e6a3af3832fb99359e92b509329a1e7d52553cc1b8ff0c0c7a7ce95` |
| `LOGH_MACRP_01_COMPACT_EISENACH.md` | `eb60ef6486643574790f908551db63731c25e8a7d456745e3c0c872440316b9a` | `05afdfde54b2877e934c75ddb6c8823039b055e46d1dd2a18a39d2198239ba8a` |
| `LOGH_MACRP_01_COMPACT_ERWIN_JOSEF.md` | `66e017220b7b7e5a1a01699c65fcf8e8ed33d9bc20133f3fb46855eaf3416df3` | `ec1074437eb04a0f2250c97d86b1b509de7368c6c8581f42547d18604937723d` |
| `LOGH_MACRP_01_COMPACT_EVANGELINE.md` | `63f4ef7aadd1864dacccd7184b41bf17195b73db1b708eae899ccf63034171bd` | `0086bb3f30f255460d26d7f08befb0d53fc34864cd616c0ef881c2a50074645e` |
| `LOGH_MACRP_01_COMPACT_FAHRENHEIT.md` | `27ec2c0aa3bf7cde108cc4a0af77bcbe38ebdb85a726ceefd74a5bc22c9f7c3b` | `a89bf4d1b577de452b95070e0f5bce0fee6282df1bfb640de4ff6cfaa3ad30bb` |
| `LOGH_MACRP_01_COMPACT_FISCHER.md` | `09ddbf51517bd2624f6717a1cebcc6294d2bf0c5f0675e891edb2a15197810b1` | `a0582a4fbfc4f78d7a80593841e348a1bca6f36bec3f1bd3e5eeb175960d9b13` |
| `LOGH_MACRP_01_COMPACT_IVAN_KONEV.md` | `9f1d0fc10f42d406f41d12f1f8c7833dc8ae86f3eaf01da81a66e170c550573b` | `1eb97282f9795a6daa3f8ec35f24b96409ef76eda0059f04daf960465b9095ff` |
| `LOGH_MACRP_01_COMPACT_JESSICA.md` | `598fb604873ad4dc8a7b04d5a0d4b095011006adc46e09d0dcd4646900bc54d8` | `236f53513d46ee3748fa3a6023314cbdeb03722c93680115f5edd9e6f65c70a8` |
| `LOGH_MACRP_01_COMPACT_KESSELRING.md` | `00cdf94bf4fa101d2f98cab50150938eec93750864d9b382f7a5cb5de77e50f6` | `9616652cbaa3ebc64cc0c564c37969392584b9d648f56c4b8e565aece7fedacb` |
| `LOGH_MACRP_01_COMPACT_LICHTENLADE.md` | `4f691fa69f3016c1bf5be09d8be7a5c413332dcea34fc5810c9611b347f71dc7` | `6fbf177a7f53bd4c29fd7e0553865d00a073bc9ee64f089b2b0bb1d330de7ac4` |
| `LOGH_MACRP_01_COMPACT_LITTENHEIM.md` | `782426b33c9e46fb5f64bc6d4f5f416871d69bb7e81b366d6dadfaba4236d92b` | `aa24ae80835da765bc16fb3fc3eeda86e559c87ca513632a0eefae0bd66defdf` |
| `LOGH_MACRP_01_COMPACT_MASHENGO.md` | `f90f73ff475e8121ab136422941a57410e6c628b7bb4759af36af45bfead6948` | `225d71d2644674c44b1b3d5dcb3b6c1e2d31bc6f33d45e2b6022dcd198b52298` |
| `LOGH_MACRP_01_COMPACT_PATRICHEV.md` | `cf5fad63b59a5121fa945608af36d8558862f0895a2feec5acad4330e53d9d37` | `4b11f8bf02034fd8984a58debb9607e36fc061934a39a3c36614e1babaad6258` |

### 9.2 Derived drafts, revision 0.2 to revision 0.3

The relationship table and register matrices were regenerated mechanically, with the tranche 3 generator, from the models as they stand after the 0.3 fixes. The output was compared with the 0.2 files. It differs only in rows from the changed compacts and in the added revision note. The discrimination matrix is hand-assembled. Three of its cells restate compact claims that the 0.3 fixes changed (Eisenach, Kesselring, Ivan Konev), and only those cells were edited.

| Draft (under `drafts/`) | v0.2 SHA-256 | v0.3 SHA-256 |
|---|---|---|
| `LOGH_MACRP_01_DIRECTED_RELATIONSHIP_TABLE.md` | `9d62f44f8b138379addd2f7bc195716fd38ae2602d13a8ea343a2d4918bd8af4` | `6425ecdec2674f9a64ddf35a32321e82fc47ad90def3c5b6052f8f41926e8df9` |
| `LOGH_MACRP_01_DISCRIMINATION_MATRIX.md` | `5b480d72b7290d8d82d8de4e6cfdf0bcae24cbb1a7a355de3613d28f8d9ef3f7` | `cdd65da4ca74a6e4ef402b4ac54207b6dfda2b084cead45f1eb1b9e80888b992` |
| `LOGH_MACRP_01_JAPANESE_REGISTER_MATRICES.md` | `ee58a5d2bed5faf6035167cd0982ada7e266d5190c68d82a02952ea57998050c` | `16480ae035d560104af616ed553502d341dc8c65007c7ca00cabc7ad136f51e3` |

The 21 full models, the other 14 compacts, the qualification record and the three registers are unchanged.

## 10. Evidence level, testing status and coverage

- **Level.** Every 0.3 change is a *source-verified correction* (protocol Section 11): a claim corrected against direct source inspection, with its locator.
- **Not tested yet.** Twelve of the 17 compacts have no test: they are not U3 subjects, and no earlier probe tested them. The U3 sealed probe set tests the other five (Fahrenheit, Lichtenlade, Evangeline, Littenheim, Erwin Josef II). It also tests five subjects these fixes do not touch: Reinhard, Kessler, Kempf, Lutz and Franz von Mariendorf.
- **U3 exposure.** The U3 set was designed in a separate context and sealed, and the seal was published, before any 0.3 edit. The principal has not read it, so the revisers are not exposed to it. U3 will test the drafts as they are frozen after this tranche.
- **Review coverage.** Both reviews sampled; neither is a census. Group 1 checked every row of the ten compacts against at least one source window: 171 audit rows, with 2 BLOCKING, 6 MATERIAL and 25 MINOR. Group 2 checked 173 items across the seven compacts, recorded in 182 rows: 6 MATERIAL, 41 MINOR, none BLOCKING. Absence claims were tested by name search plus the windows read, not exhaustively.
- **Recurring defects.** The two reviews independently found the same kinds of defect:
  - errors carried over from the finding records;
  - absence claims countered by uncited windows;
  - voice sections that omit registers that depend on the recipient;
  - "would sound wrong if" lines broader than the evidence;
  - hedged narration hardened into fact.

  The tranche 4 reviews of other models found the same kinds (tranche 4 record, Section 8). Compacts compiled only from finding records cannot catch the first kind; only source re-reading did.
- **Acceptance.** Run record Section 12.2 records what these dispositions mean for acceptance.
