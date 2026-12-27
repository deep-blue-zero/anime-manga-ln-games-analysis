---
title: "LOGH MACRP-01 Reviewer A source-fidelity review record"
artifact_id: "LOGH-MACRP-01-REVIEW-A"
artifact_type: macrp_review_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: Reviewer A (source fidelity) review record

## 1. Receipt

**Model and setting.** I observe myself running as Claude Opus 5.5 (model id `claude-opus-5-5`). I cannot observe the reasoning or effort setting.

**Packets read.** `<scratchpad>/macrp_packets/review/REVIEWER_COMMON.md` and `REVIEWER_A.md`, in full. While listing that folder I ran a byte count (`wc -c`) over all three files in it, `REVIEWER_B.md` included. That printed only its byte length; its content was never displayed or read.

**Review inputs opened.**
- Full models (`<scratchpad>/macrp_review_in/drafts/models/`): all 21. For each I extracted and read Sections 3 (dispositions), 5 (decision rules) and 6 (voice). Exceptions: for Attenborough, Bittenfeld, Bucock, Cazellnu, Kessler, Lang, Merkatz, Müller, Rubinsky, Schönkopf and Trunicht I read Sections 3 and 5 only, plus Bittenfeld Sections 6 and 9 and one grep line from the Bittenfeld Section 2 table. I read the Oberstein model in full. From the other models' Section 1 headers I saw only the grep lines that mention G05-INTERVIEW.
- Compact models: Fork and Kümmel in full; from the YAML block onward for Murai and Lebello; the States and Mechanism sections for Poplin, Lennenkamp, Karin, Mecklinger, Dwight Greenhill and Kempf. Of the other 21 compacts I saw only grep lines: the G05-INTERVIEW boilerplate, and bare codes such as `M11`, which turned out to be mechanism IDs.
- Other drafts (`<scratchpad>/macrp_review_in/drafts/`): the locator and attribution erratum register, in full; the discrimination matrix, Sections 1–6 (Sections 7–9 not read beyond their headings and first rows). The directed-relationship table, the Japanese register matrices and the monograph qualification record were read only by my locator-scanning script, which displayed no content, plus one grep line of the monograph record (its G05-INTERVIEW statement). I did not open the folder `drafts/governance_proposals/`, which Section 1 of the common packet does not list.
- Registers (`<scratchpad>/macrp_review_in/registers/`): read only by the locator-scanning script; no content displayed.
- Finding records (`<scratchpad>/macrp_review_in/findings/`): all 13 were scanned by script for locator codes, with grep hits for INTERVIEW, paratext and specific terms. I read these targeted lines: F-S02 O049 and O053 and the M-JUL-6 summary; F-S04 O014; F-S05 O043–O046 and the LE-36 correction line; F-S07 lines on S-M1 and O012; F-S08 the Fork, Murai, Lebello and Patrichev observations O028, O033–O035, O053, O056 and O057–O060, plus the §8 Fork note; F-S09 O032, O058 and the Attenborough lines on Murai's departure; F-S10 the Kümmel lines (O100 and the domain table); F-S13 one line on Yang never shouting at Julian.
- Baseline (`<scratchpad>/macrp_packets/baseline/`): I listed the folder's file names. From the numbered documents I read only grep lines: 03 (lines on G04-C02, M03-C06 and M03-C09) and 04 (lines 584–590, the New Year party). I did not open the two non-numbered files in that folder.
- Concordance (`<scratchpad>/concordance/`): the directory was listed; no file was opened.

**Source chapter files opened** (`<scratchpad>/logh_text/`; windows of a few lines to about 50 lines, plus regex KWIC hit lines):
- M01: C01 §Ⅱ, §Ⅴ; C02 §Ⅶ; C03 §Ⅲ; C06 §Ⅱ–Ⅲ; C07 §Ⅲ; C08 §Ⅲ.
- M02: C02 §Ⅰ; C03 §Ⅰ, §Ⅴ; C05 §Ⅰ, §Ⅴ; C08 §Ⅰ–Ⅱ; C09 §Ⅰ, §Ⅲ, §Ⅵ.
- M03: C02 §Ⅳ; C03 §Ⅱ, §Ⅳ; C04 §Ⅱ–Ⅲ; C05 §Ⅱ; C06 §Ⅴ; C08 §Ⅰ, §Ⅱ, §Ⅵ; C09 §Ⅰ, §Ⅲ, §Ⅴ.
- M04: C01 §Ⅰ–Ⅲ; C02 §Ⅰ; C04 §Ⅴ; C05 §Ⅰ–Ⅱ; C06 §Ⅰ; C09 §Ⅱ, §Ⅴ.
- M05: C05 §Ⅰ; C07 §Ⅰ–Ⅱ; C08 §Ⅱ; C09 §Ⅰ–Ⅳ; C10 §Ⅱ–Ⅲ.
- M06: C01 §Ⅰ–Ⅴ; C02 §Ⅳ; C05 §Ⅱ–Ⅴ; C07 §Ⅲ; C08 §Ⅱ, §Ⅳ.
- M07: C01 §Ⅰ, §Ⅳ; C02 §Ⅱ, §Ⅴ; C05 §Ⅰ; C07 §Ⅱ; C08 §Ⅰ, §Ⅲ; C09 §Ⅰ, §Ⅱ, §Ⅴ.
- M08: C01 §Ⅱ–Ⅲ; C02 §Ⅲ; C03 §Ⅴ; C05 §Ⅰ–Ⅵ; C06 §Ⅲ–Ⅵ; C07 §Ⅰ; C08 §Ⅰ, §Ⅲ; C09 §Ⅲ.
- M09: C01 §Ⅰ–Ⅲ; C02 §Ⅰ, §Ⅱ, §Ⅴ; C03 §Ⅳ–Ⅴ; C04 §Ⅳ; C05 §Ⅱ–Ⅲ; C06 §Ⅰ–Ⅱ, §Ⅳ; C07 §Ⅱ, §Ⅵ; C08 §Ⅰ, §Ⅳ–Ⅴ; C09 §Ⅲ, §Ⅴ–Ⅵ.
- M10: C01 §Ⅱ, §Ⅴ; C02 §Ⅱ; C03 §Ⅱ, §Ⅳ; C04 §Ⅱ, §Ⅳ; C05 §Ⅱ, §Ⅳ; C06 §Ⅰ, §Ⅱ, §Ⅳ; C07 §Ⅳ; C09 §Ⅱ, §Ⅴ; C10 §Ⅱ, §Ⅲ.
- Gaiden: G01-C04 and G01-C06 §Ⅱ (hits); G02-C01, G02-C02, G02-C03 (windows and hits); G03-C05 §Ⅰ–Ⅱ; G03-C06 §Ⅰ (hits); G04-C01 §Ⅰ; G04-C02 §Ⅰ; G05-GOLDEN, G05-DISHONOR, G05-MORNING and G05-DAGON (hit lines); G05-INTERVIEW (hit lines L73–L925 for シェーンコップ, read for the A1 check).

When my scripts ran a regex with no file argument, the scan covered every chapter file, `*-CAST` and G05-INTERVIEW included. No CAST text appeared in any output I used, and no CAST or interview text is used here as evidence.

**Forbidden material.** I opened nothing under `<scratchpad>/macrp_sealed/`, no probe file or index, nothing named probes, release or testing, nothing under `<scratchpad>/macrp_findings/`, `<scratchpad>/subject_compile*` or `<scratchpad>/compact_in/`, no repository folder, no git history, no other reviewer's, respondent's or judge's output, and no web resource. The only marginal contact is the byte count of `REVIEWER_B.md` described above.

**Working files.** My helper scripts lived in `<scratchpad>/reviewA_tools/`, a regex KWIC search, a line-window reader, a section extractor and a locator scanner, all run with `python -I`. I deleted that folder after writing this record. This record is my only output.

**Prior knowledge.** I know the work in general. In four places I noticed it shaping an expectation, and checked each against the text:
- that Hilda summons Annerose against Reinhard's wish (confirmed, M10-C03 §Ⅱ L77–85);
- an expectation that Yang's proposal comes later than Vermilion (wrong; the text puts it at M05-C07 §Ⅱ L183–187);
- recognising the Fezzan bombing behind Mittermeyer's remark in M08-C01 (confirmed in the text, M08-C01 §Ⅱ L93);
- an expectation that the M06-C07 rescue involved Imperial troops (not relied on).

No judgment below rests on memory or on adaptation material.

## 2. Sample and denominators

| Stratum | How chosen | Items |
|---|---|---|
| A1 Boundary | A scripted scan of every chapter-locator token in the 13 finding records, the 52 models, the five listed drafts and the two registers. Then every content citation of G05-INTERVIEW. | 4153 locator tokens (144 distinct codes) in findings; 1822 (128 distinct) in models; 521 in the other drafts; 734 in registers. One distinct interview content citation exists; I opened it. |
| A2 Full-model rules and dispositions | All 21 full models. For each: the rule I judged most load-bearing (marked † in Section 4), at least one rule or disposition at HIGH or `CANDIDATE_POLICY`, and one or two others. I preferred rules with specific locators and rules a reconstruction would lean on. | 64 items over 21 models (three per model; four for Yang). |
| A3 Voice | Ten full models: Reinhard, Yang, Kircheis, Hilda, Annerose, Julian, Frederica, Oberstein, Mittermeyer, Reuenthal. The first-person and address rows checked against at least one utterance each, with the speaker verified; "would sound wrong if" (WSW) items chosen among those resting on a locatable passage. | 40 rows listed (29 address or first-person rows; 11 WSW items); 38 checked against source, 2 WSW items (V35, V40) listed as not checked. |
| A4 Compacts | Ten compacts: four post-index (Fork, Kümmel, Murai, Lebello), five others (Poplin, Lennenkamp, Karin, Mecklinger, Dwight Greenhill) and one hash-frozen (Kempf). Two claims each, chosen among state or mechanism claims carrying a locator or a quotation. For the post-index compacts I also traced each claim to a frozen finding record. | 20 claims. |
| A5 Errata | All 18 sampled rows: 15 graded `SPEC-1` (every SPEC-1 locator row I could test by a distinctive term, plus AE-08, AE-14 and AE-19) and three higher-graded rows whose corrected locator my A2/A3 windows had already opened (LE-20, LE-43, LE-48). | 18 rows (15 SPEC-1). |
| A6 Labels and attribution | Every case found inside the A2–A4 sample. | 10 cases. |
| A7 Discrimination matrix | Cells that summarise rules I had already checked, or that make a direct source claim. | 11 cells. |

Nothing here is exhaustive. Each status applies to the passages I opened.

## 3. Boundary check (A1)

- **Locator codes.** Every chapter-level locator in the models resolves to a file in M01–M10 or G01–G05. No out-of-boundary code occurs.
- **Ranges and nonexistent chapters.** In the findings, the only codes that do not resolve to a file are range notations (`M01-M10`, `G01-G05`, `M06-M07` and the like, in F-S03 and F-S05) and `M09-C10`. That nonexistent chapter appears only where F-S05 and erratum row LE-36 flag it as a baseline error.
- **Bare `M11`–`M15` codes.** These are mechanism IDs (for example S08-M11 to S08-M15, and the F-S12 M11–M14), not volumes.
- **Prologues.** Prologues are cited as `M01-PRO`/`M06-PRO` in four finding records (and once as `M01-C00`/`M06-C00` in F-S01). The models cite neither.
- **CAST files.** No CAST file is cited anywhere.
- **G05-INTERVIEW.**
  - Fifty-one of the 52 compacts and full models carry the phrase "G05-INTERVIEW paratext, unused" (the Schönkopf model extends it with a note excluding the drinking remark); the Reinhard header says the same in other words.
  - No model, register or draft uses the interview as evidence.
  - Among the finding records, only F-S09 cites interview content: the author's remark on Schönkopf's drinking, at F-S09 lines 142, 659 and 782. The Schönkopf model mentions it only in order to exclude it.
  - F-S10 reports touching about ten interview windows, but I found no observation sourced to them (no `PT` source class in its observations). F-S03 and F-S12 report incidental hits that they discarded.
- **The one interview citation.** I opened it at G05-INTERVIEW L905. The text reads 「好きでもないけどいくらでも飲めるぜ」 followed by 「でしょうか（笑）」, so the author is hedging and joking. F-S09 renders this without the hedge. Since it is used only as a caution against inferring a "favourite drink", never as a fictional fact, the boundary holds. Fewer than five citations exist, so this one is the whole sample.

## 4. Rule-by-rule audit (A2 full models; A4 compacts)

† = the item I judged most load-bearing in that model. Severity appears only for non-PASS items.

### 4.1 Full models (A2)

| # | Model | Rule or claim | Status | Sev. | Locators opened | Note |
|---|---|---|---|---|---|---|
| 1 | Reinhard | RH-6† only the dead Kircheis reliably changes his course | PASS_WITH_BOUND | MINOR | M08-C05 §Ⅰ L99–121 | The fever scene is solid: earlier advice refused (L101); the narrator says the dead man did what Hilda, Mittermeyer and Reuenthal could not (L121), though this is closely focalised through Hilda's recognition. "Reliably" should be bounded to war and Yang decisions, as the adverse column half-concedes. |
| 2 | Reinhard | RH-1 (CANDIDATE_POLICY), third branch; RH-2 inhibitor | PASS | — | M02-C08 §Ⅰ L61–143 | 後ろめたさ (L77); 「お前はいったい、おれのなんだ？」 (L113); the repair is known but impossible for him (L131–137); 「無意識の甘えであったろう」 (L139, a narrator hedge). |
| 3 | Reinhard | Disposition 2: "low appetite, not discipline" | PASS_WITH_BOUND | MINOR | M09-C02 §Ⅴ L435–441; G03-C05 §Ⅱ L123 | The narrator's correction concerns 生理上の欲望 and being 肉欲と無縁, i.e. carnal desire, not appetite generally. The G03 tastes passage is at §Ⅱ. |
| 4 | Yang | YH-2† lawful order beats advantage | PASS | — | M06-C05 §Ⅲ L279; §Ⅴ L517–523 | Narrator: he would have submitted to a lawful trial (L521); murder outside procedure is the line (L523). The wishful-disbelief error is shown at L279: 「まさか裁判なしで死刑にもしないだろう」. |
| 5 | Yang | YH-4 / YH-9 (CANDIDATE_POLICY) | PASS | — | M08-C05 §Ⅵ L551, L555, L591 | Glad Frederica and Julian are not with him (represented thought); 悪い toward Frederica; dying apologies. |
| 6 | Yang | Disposition 2: self-topic deflected into a joke (HIGH) | PASS | — | M08-C09 §Ⅲ L287–291 | The narrator line sits inside Julian's recollection frame, after Yang's 「知性と魅力にあふれた静かなる男」 joke. |
| 7 | Yang | YH-8 yields to sincere personal requests | PASS | — | M03-C09 §Ⅴ L471–483 | Julian's career: 「なりたいものになりなさい」. |
| 8 | Kircheis | KH-1† graduated braking | PASS | — | M01-C02 §Ⅶ L685–699; M02-C08 §Ⅰ L73–107 | Restrained, reason-framed advice (「そろそろしおどき」); the single direct moral appeal fails at M02-C08. |
| 9 | Kircheis | Disposition 1: two appraisal tests (HIGH) | PASS | — | G03-C05 §Ⅰ L77 | The narrator states both tests explicitly, alongside 公正さや高潔さ, which supports the model's adverse note. |
| 10 | Kircheis | KH-5 resignation without demand | PASS | — | M02-C09 §Ⅰ L1–39 | 「特権意識をもってはいけない」, self-admonition plus loneliness (L23). |
| 11 | Hilda | HL-1† calibrated indirect correction (CANDIDATE_POLICY) | PASS | — | M03-C04 §Ⅲ L181; M08-C05 §Ⅰ L103–111 | 「そんな目をなさるとこわいですわ」; silent where no answer is wanted. |
| 12 | Hilda | HL-3 emotional appeal as an exception | PASS | — | M04-C01 §Ⅱ L291–301 | The narrator says she would normally reject this as clumsy and dislikes appeals to feeling (L299). |
| 13 | Hilda | HL-2 post-hoc self-reproach | PASS | — | M05-C09 §Ⅱ L145–149 | 「愚行のきわみ」. Reuenthal is implied by context; the sentence itself is generic. |
| 14 | Annerose | AN-3† countercondition: Hilda overrides Reinhard and calls her | PASS | — | M10-C03 §Ⅱ L77–93 | Reinhard declines (L81); Hilda insists (L85); Annerose comes the next day (L91). |
| 15 | Annerose | AN-4 protective command | PASS | — | M10-C06 §Ⅱ L167–169 | 「ご出産なさいます」; 誇りに似た表情. |
| 16 | Annerose | Disposition 4: self-blame (HIGH) | PASS | — | M04-C01 §Ⅱ L289–293; M10-C01 §Ⅱ L101 | 「わたしは罪の深い女です」; "made a devoted person unhappy". |
| 17 | Julian | JH-1† error clause: reads Murai's departure as rejection | PASS_WITH_BOUND | MINOR | M08-C06 §Ⅵ L505–535 | 「自分は見かぎられたのだろうか」 (L515) is momentary; he grasps Murai's design and sends him off gratefully (L531–533). The Murai compact words this correctly. |
| 18 | Julian | JH-6 self-diminution (CANDIDATE_POLICY, "narrator-diagnosed") | NEEDS_TARGETED_SOURCE_REVIEW | MINOR | M09-C01 §Ⅱ L203; M08-C06 §Ⅴ L477; M10-C04 §Ⅳ L353 | At the cited M09 locator the narrator calls his view 「自嘲ではなく、客観的な認識」, a stabilising one. "Ornament" (装飾物) is at M08-C06 §Ⅴ. "Narrows his options" is at M10-C04 §Ⅳ and is hedged (かもしれなかった). |
| 19 | Julian | Disposition 2: sharpness when Yang is disrespected (HIGH) | PASS | — | M02-C05 §Ⅴ L633, L675 | Gun trained on Bagdash's heart; still sharp-eyed after lowering it. |
| 20 | Frederica | FR-1† bounded solitude (CANDIDATE_POLICY) | PASS | — | M08-C06 §Ⅳ L333–337 | 「しばらくひとりにしておいて」. |
| 21 | Frederica | FR-4 interception | PASS | — | M05-C05 §Ⅰ L97–105 | High keigo confirmed (L103). The narrator's credit for his "gentle" reputation also rests on Schönkopf pushing the journalist aside (L105). |
| 22 | Frederica | FR-5 teasing as intimacy | PASS | — | M08-C05 §Ⅱ L243–251 | 「宇宙で二番めの美男子」; the hairbrush. |
| 23 | Oberstein | OH-1† aggregate calculus, self as cost (CANDIDATE_POLICY) | PASS | — | M08-C05 §Ⅰ L147–155; M09-C06 §Ⅱ L195–211; M10-C03 §Ⅳ L351 | Offers himself as envoy-hostage (L151); the narrator's self-sacrifice gloss is hedged (かもしれない). Envoy to Reuenthal with Lang. The stated rule is in his own speech. |
| 24 | Oberstein | OH-3 provocation as a lever | PASS | — | M02-C09 §Ⅲ L395–417 | 「こわいのですか、姉君が」; the praise for not blaming him (L415). |
| 25 | Oberstein | Dog to the end (HIGH) | PASS | — | M10-C10 §Ⅲ L315 | The deathbed order about chicken for the dog. |
| 26 | Mittermeyer | MH-1† countercondition (peer responsibility appeal); MH-3 peer branch | PASS | — | M09-C06 §Ⅱ L247–273 | Kessler's authority, then the 「疾風ウォルフ…重責」 appeal (L261); 「卿におまかせする」 (L267); offers atonement (L271). |
| 27 | Mittermeyer | Disposition 2: teasing deflects dread (HIGH) | PASS | — | M09-C06 §Ⅱ L175–187 | The joke that Oberstein might retire happily, under dread, to Bayerlein. |
| 28 | Mittermeyer | Plain living | PASS | — | M09-C02 §Ⅰ L27, L43 | 性にあわず; the unmanned taxi. The model gives no section; the passage is §Ⅰ. |
| 29 | Reuenthal | RVH-1† candour under accusation (CANDIDATE_POLICY) | PASS | — | M07-C09 §Ⅱ L137–141 | 「即座に堕胎させておりました」, said to the inquiry. |
| 30 | Reuenthal | Disposition 2: armour off with Mittermeyer (HIGH) | PASS | — | M09-C07 §Ⅱ L123 | 心から甲冑を脱して, focalised narration. |
| 31 | Reuenthal | RVH-6 "narrated as childish" | PASS_WITH_BOUND | MINOR | M07-C01 §Ⅰ L125 | "Childish" is his own admission, 「おとなげなかったと自分でもわかっている」, not the narrator's grading. |
| 32 | Attenborough | Disposition 1 / ATH-1† (CANDIDATE_POLICY) | PASS | — | M08-C02 §Ⅲ L225–243; M10-C02 §Ⅱ L145–153 | 「伊達と酔狂でやってるんだ」; counter-case 健全な過激派 (narrator). |
| 33 | Attenborough | ATH-3 suspends irony for discipline | PASS | — | M09-C01 §Ⅱ L155–165 | 「ユリアンが許しても、おれが許さん」. |
| 34 | Attenborough | Discretion within gossip | PASS | — | M07-C02 §Ⅱ L141–151 | Narrator: he told not even Schönkopf (L147); he tells the Yangs (L143), as the adverse column says. |
| 35 | Bittenfeld | Disposition 2: pain concealed; tiger to cat (HIGH CANDIDATE_POLICY) | PASS | — | M10-C04 §Ⅱ L227; M10-C05 §Ⅳ L275 | Both confirmed. |
| 36 | Bittenfeld | BIH-2† restraint breaks at the record | PASS | — | M10-C03 §Ⅳ L331–377 | Forty minutes' wait; 全身の努力で自制; lunges at 「実績なき者」. |
| 37 | Bittenfeld | BIH-4 contrition (CANDIDATE_POLICY) | PASS | — | M08-C03 §Ⅴ L377; M07-C07 §Ⅱ L153 | 「無能非才の身」; kneels by the car. |
| 38 | Bucock | BUH-1† / Disposition 1 (CANDIDATE_POLICY) | PASS | — | M01-C07 §Ⅲ L337; M01-C08 §Ⅲ L365–393 | 「利敵行為呼ばわりするのが節度ある発言と言えるか」. M01-C08 also confirms BUH-2's controlled silence and local duty. |
| 39 | Bucock | BUH-5 "two stated layers" | PASS_WITH_BOUND | MINOR | M02-C03 §Ⅰ L101–105 | The constitutional reason is his 正論. The dispersal-of-targets reason is 内心で考えた, represented thought rather than a stated layer. |
| 40 | Bucock | BUH-4 sorting who may die | PASS | — | M07-C02 §Ⅴ L407 | 「おとなだけの宴会」. |
| 41 | Cazellnu | CZH-5† home deflation (CANDIDATE_POLICY) | PASS | — | M07-C08 §Ⅰ L105; M08-C02 §Ⅲ L295–299; M06-C02 §Ⅳ L341–345 | The same retort in two scenes; Hortense: 「あなたにはあんまりユーモアのセンスがない」. |
| 42 | Cazellnu | CZH-4 refuses Yang's joke | PASS | — | M03-C03 §Ⅱ L137–139, L173 | Does not play along; names the avoidance; pours more brandy. |
| 43 | Cazellnu | Disposition 2: loyalty over career (HIGH) | PASS | — | M06-C08 §Ⅳ L327, L397 | 「ふん！」. |
| 44 | Kessler | Disposition 2: legality selective by target† (HIGH) | PASS | — | M10-C06 §Ⅳ L261–263; M06-C01 §Ⅴ L439–447; §Ⅰ L33 | 拷問に類することも辞さない; eight deaths; strongest drugs used by the MPs (he is 憲兵総監). |
| 45 | Kessler | KEH-3 legal consistency | PASS | — | M10-C01 §Ⅴ L303–309 | 「筋がちがう」 (in the working text 筋() because of ruby residue); speaker identified at L309. |
| 46 | Kessler | KEH-5 humane procedure, firm charge | PASS | — | M09-C09 §Ⅲ L147–167 | Allows the wife's visit and holds the charge. |
| 47 | Lang | Private benevolence (HIGH) | PASS | — | M08-C08 §Ⅰ L73 | A proleptic narrator line (死後にあきらかになった); no chronology error. |
| 48 | Lang | Selective perception of slights (HIGH) | PASS | — | M06-C08 §Ⅱ L185 | The actual laughers were Kessler and Bittenfeld. |
| 49 | Lang | LAH-2† humiliation → vendetta | PASS | — | M06-C08 §Ⅱ L185–207 | Oberstein refuses him, 証拠なしに…愚 (L207). |
| 50 | Merkatz | MEH-1† / Disposition 1 at M04-C04 §Ⅴ (CANDIDATE_POLICY) | NEEDS_TARGETED_SOURCE_REVIEW | MATERIAL | M04-C04 §Ⅴ L331–359 | The futility analysis 「虚名があるのみで、一グラムの実もありはしない」 is Schneider's (L349). Merkatz concedes only 「一兵も指揮する身分でないことは、現在も同様だが」, answers 「だが、皇帝陛下がおわす……」 and defers (L359). No acceptance occurs in this window. |
| 51 | Merkatz | MEH-3 honour blocks flight; mission unlocks it | PASS | — | M05-C09 §Ⅳ L397–445 | Refusal (L407); mission frame (L411); acceptance grounded in his earlier entrusting of his future (L443). |
| 52 | Merkatz | Rare dry humour (HIGH) | PASS | — | M03-C09 §Ⅰ L107 | ユーモアのつもりで言ったらしい. |
| 53 | Müller | Disposition 4: full responsibility (HIGH) | PASS | — | M03-C09 §Ⅲ L225 | 「この罪、万死に値します」. |
| 54 | Müller | MUH-3 protect and stay | PASS | — | M09-C05 §Ⅱ L143; §Ⅲ L281 | 「失礼、陛下！」; 「卿には婚約者がおありだ。身軽な私のほうこそ」. |
| 55 | Müller | Disposition 3† transparent affect (HIGH CANDIDATE_POLICY) | PASS | — | M07-C09 §Ⅰ L35 | 知性は充分ながら演技のできない青年 (narrator). |
| 56 | Rubinsky | Disposition 2† calibrated disclosure (HIGH) | PASS | — | M03-C03 §Ⅳ L583 | 「私はしゃべりすぎたようだし、きみは聞きすぎた」. |
| 57 | Rubinsky | RUH-7 humour to restore face | PASS | — | M04-C09 §Ⅱ L195–205 | The Trunicht quip after his son's death; 自信にみちて、うそぶいて (narrator). |
| 58 | Rubinsky | RUH-6 error clause: "out-played (M04-C09 §Ⅴ)" | NEEDS_TARGETED_SOURCE_REVIEW | MINOR | M04-C09 §Ⅴ L477–491 | The out-play (Hilda's analysis, L489) belongs to M04, long before the terminal-illness state that defines RUH-6. It cannot illustrate a deadline-escalation error. |
| 59 | Schönkopf | SKH-1† argue, then comply (CANDIDATE_POLICY) | PASS | — | M05-C09 §Ⅳ L353 | 「わかっていてなお、言わずにいられないのさ」. The rule row has no locator; F-S07 O012 supplies it. |
| 60 | Schönkopf | SKH-4 accepts substance under an ironic wrapper | PASS_WITH_BOUND | MINOR | M07-C08 §Ⅲ L237–261 | The ironic praise is confirmed (L243). Acceptance of the advice is not shown in this window: he deflects again (L249, L261). |
| 61 | Schönkopf | Bravado as an instrument (HIGH) | PASS | — | M06-C07 §Ⅲ L527–531 | The narrator states the purpose: keep the enemy angry and buy time. |
| 62 | Trunicht | Self-intoxication; interest model (HIGH) | PASS | — | M09-C08 §Ⅳ L343, L361 | 舌が回転速度をあげ; his belief that Reuenthal will not kill him is narrator-hedged (ようである), a nuance the model drops. |
| 63 | Trunicht | TRH-5† co-opt a capable rival (NI) | PASS | — | M02-C09 §Ⅵ L825–837 | 「したがわせるか、排除するか」; prefers the former; small moves. |
| 64 | Trunicht | TRH-6 accepts any post with gain | PASS | — | M08-C08 §Ⅲ L319–323 | Accepted the next day. |

Status counts for A2 (64 items): 55 PASS, 6 PASS_WITH_BOUND, 3 NEEDS_TARGETED_SOURCE_REVIEW, 0 INSUFFICIENT_EVIDENCE.

### 4.2 Compact models (A4)

\* = post-index compact. "Trace" is the frozen finding observation that carries the claim.

| # | Compact | Claim | Status | Sev. | Locators opened | Note |
|---|---|---|---|---|---|---|
| C1 | Fork\* | FO2: demands reinstatement, shoots Kubersly; narrator: he wanted only total "yes" | PASS | — | M02-C03 §Ⅰ L31–71 | 全面的なイエスだけを欲していた (L63). Trace: F-S08 O060. |
| C2 | Fork\* | Patrichev's charitable reading | PASS | — | M08-C05 §Ⅴ L447–455 | Blumhardt dismisses him; Patrichev 同情 (L453–455). Trace: F-S08 O035, which is **not** in the compact's basis line (a documentation gap, not a contamination signal). |
| C3 | Kümmel\* | No pets: Mecklinger's observation, left a question | PASS | — | M03-C04 §Ⅱ L109–125 | Confirmed. Trace: F-S10 O100 and the F-S10 domain table. |
| C4 | Kümmel\* | Mittermeyer, after the plot: a pity Oberstein did not die, 「人間であると証明する」 chance | NEEDS_TARGETED_SOURCE_REVIEW | MATERIAL | M08-C01 §Ⅱ L93; §Ⅲ L165–177 | The remark concerns 「フェザーンでの不幸な事件」, the bombing at the Fezzan acting governor's residence (Silverberg killed; Oberstein and Lutz wounded), not the Kümmel plot of M06-C01. It traces to F-S04 O014, which carries the same error, so it is inherited, not contamination. |
| C5 | Murai\* | Lagpool: walks, does not run; knocked down, hospitalised | PASS | — | M10-C05 §Ⅱ L131, L141 | Narrator: 秩序と諧調をおもんじる人物らしい. Trace: F-S08 O028. |
| C6 | Murai\* | Poplin flees him | PASS | — | M09-C07 §Ⅵ L461–467 | 「あ、やばい」. Trace: F-S09 O032. |
| C7 | Lebello\* | Rudolf warning; lacks humour (narrator and Huang) | PASS | — | M03-C06 §Ⅴ L511–527; M04-C05 §Ⅰ L21 | 「ただ祈るだけだ」; the humour judgment is narration attached to Huang (ホワンが…おしむ). Trace: F-S08 O053. |
| C8 | Lebello\* | Death: "you are not Yang Wen-li"; overpowers the assassins | PASS | — | M07-C07 §Ⅱ L107, L117 | Confirmed; the grace clause is narrator-hedged (であったろうか). Trace: F-S08 O056. |
| C9 | Poplin | PO3: outburst at Julian, then the restored formula | PASS | — | M09-C01 §Ⅱ L147, L173 | 「だまってろ！　青二才！」; 「本日ただいまより心をいれかえます」. |
| C10 | Poplin | PO1: half a dozen battleships | PASS | — | M05-C08 §Ⅱ L201 | Confirmed. |
| C11 | Lennenkamp | LE2: 信じたのではない。信じたかった | PASS | — | M06-C05 §Ⅱ L117 | Confirmed. |
| C12 | Lennenkamp | LE0 and the mechanism "procedural fairness toward a subordinate" | PASS_WITH_BOUND | MINOR | G05-GOLDEN L155–157, L287 | Kircheis's appraisal is confirmed (focalised). The block of the MP major is narrated as prompted by Reinhard: 「むろん、大佐をうごかしたのはラインハルトである」. It is not shown as his own initiative. |
| C13 | Karin | First use of Julian's given name | PASS | — | M09-C09 §Ⅵ L395–401 | Narrator marks it as her first. |
| C14 | Karin | KA3: 「お父さん」, then はっきりおっしゃい | PASS | — | M10-C09 §Ⅱ L129, L143 | Confirmed. |
| C15 | Mecklinger | Collars the surgeon, then apologises | PASS | — | M10-C07 §Ⅳ L269–285 | 「失礼、軍医どの、すこし興奮してしまったようだ」. |
| C16 | Mecklinger | Passes close to Iserlohn; salutes Yang's grave | PASS | — | M09-C08 §Ⅰ L23–27, L47 | The formal salute message is confirmed. |
| C17 | D. Greenhill | DG2: 「そんなことは問題外だ」; gave up his daughter; Yang will have relieved her | PASS | — | M02-C03 §Ⅴ L675–685 | Confirmed (the model's range §Ⅳ–Ⅴ covers it). |
| C18 | D. Greenhill | DG1: relays the nap order ceremoniously; stares at the blank screen | PASS | — | M01-C08 §Ⅲ L371–395 | 返答は、いっそ荘重なほど; 重苦しい表情で見つめていた. |
| C19 | Kempf | わが軍、有利, to protect his 矜恃 | PASS | — | M03-C08 §Ⅱ L101–103 | Confirmed. |
| C20 | Kempf | Dies leaving an apology to Müller | PASS | — | M03-C08 §Ⅵ L523 | 「ミュラーに詫びておいてくれ」. |

Status counts for A4 (20 claims): 18 PASS, 1 PASS_WITH_BOUND, 1 NEEDS_TARGETED_SOURCE_REVIEW.

**Post-index contamination check.** All eight sampled claims from the four post-index compacts trace to a frozen finding record. I found no claim lacking finding support. The one defect (C4) is inherited from F-S04 O014. To widen the check slightly, I also traced three further post-index details: Murai's 「私はたえるだけですむ」 (F-S08, under O026–O027), Murai's "stretch their wings" (F-S09 line 317) and Kümmel's polymath heroes (F-S10 O100). All three are found.

## 5. Voice audit (A3)

| # | Model | Row or item | Status | Sev. | Locators opened | Note (speaker verified) |
|---|---|---|---|---|---|---|
| V1 | Reinhard | Officers, M06–M10: 予; first 予 at M06-C01 §Ⅱ | PASS | — | M06-C01 §Ⅱ L119–123; regex 予(は/が/の…) over M01–M06 and G | The first hit is his answer to Mariendorf (L123). Earlier gaiden hits are Friedrich IV's (G01-C06 §Ⅳ L373; G03-C06 §Ⅰ). |
| V2 | Reinhard | Kircheis private: おれ / お前 | PASS | — | M02-C08 §Ⅰ L97, L105 | Confirmed. |
| V3 | Reinhard | Despised adversary: きさま (Oberstein once) | PASS | — | M02-C09 §Ⅲ L399 | 「きさま、しゃべったな」. |
| V4 | Reinhard | Yang face to face: 私 / 卿 | PASS | — | M05-C10 §Ⅱ L77 | 「卿にはぜひ一度会ってみたい」. (L61 there, with 貴官 and あなた, is Müller's line, not Reinhard's.) |
| V5 | Reinhard | WSW: おれ toward Hilda (the one lapse) | PASS | — | M08-C05 §Ⅰ L109–111 | 「故人以外の前でもちいたことに…気づかぬ」. |
| V6 | Reinhard | WSW: ジーク to Kircheis ("every ジーク in the text is Annerose's") | PASS_WITH_BOUND | MINOR | M02-C09 §Ⅰ L153; M03-C04 §Ⅴ L389; all-file regex ジーク(?!フリード) | Kircheis uses ジーク once, of himself, in his dying message to Annerose: 「ジークは昔の誓いをまもったと」. Reinhard never uses it, so the constraint holds; the universal claim needs that exception. |
| V7 | Yang | Julian: 私; お前; parental imperative | PASS | — | M08-C09 §Ⅲ L289; M03-C09 §Ⅴ L483 | Confirmed. |
| V8 | Yang | Frederica from the proposal: フレデリカ | PASS | — | M05-C07 §Ⅱ L165–187 | Given name at L165; narrator: およそ画期的; the proposal follows at L183–187. |
| V9 | Yang | Reinhard: 私; 閣下; あなた; 「おそれいります」; 「はあ、まあ」 | PASS | — | M05-C10 §Ⅱ L79, L127, L153 | Confirmed. |
| V10 | Yang | WSW: Frederica's given name before M05-C07 §Ⅱ | PASS | — | regex over M01–M05 dialogue | No Yang use earlier. M03-C06 §Ⅱ L157 is another speaker. |
| V11 | Yang | WSW: fluent declaration to Frederica | PASS | — | M05-C07 §Ⅱ L185–187 | A filler-laden list of disqualifications. |
| V12 | Yang | WSW: a shout at Julian | PASS | — | M04-C05 §Ⅱ L125; G02-C01 L309 | Narrator: 大声で叱りつけたことが一度としてない; Julian's diary agrees. |
| V13 | Kircheis | Formal audience: わたくし; 元帥閣下 | PASS | — | M01-C06 §Ⅱ L141 | 「元帥閣下、わたくしは隣室にひかえていたほうが」. |
| V14 | Kircheis | Before Lynch: ラインハルトさま | PASS | — | M02-C02 §Ⅰ L43 | Confirmed. |
| V15 | Kircheis | After the rupture: 私; 閣下; ローエングラム侯 | PASS | — | M02-C08 §Ⅰ L119 | Confirmed. |
| V16 | Kircheis | "Annerose alone calls him ジーク … no one else does" | PASS_WITH_BOUND | MINOR | G05-DISHONOR L297–299; M02-C09 §Ⅰ L153 | The narrator supports uniqueness (「この世にただひとりしかいない」). The one exception is his own self-reference (as V6). |
| V17 | Hilda | Marquis period: わ survives (「こわいですわ」) | PASS | — | M03-C04 §Ⅲ L181 | Confirmed. |
| V18 | Hilda | Emperor: わたくし once | PASS | — | M08-C07 §Ⅰ L45–53 | 「わたくしが参りましょうか？」, to the Emperor. |
| V19 | Hilda | Renaming: 「はい、ラインハルト……さま」 | PASS | — | M10-C01 §Ⅱ L139 | Confirmed. |
| V20 | Annerose | Reinhard: ラインハルト, no 陛下 after the coronation (W29) | PASS | — | M10-C10 §Ⅱ L171 | 「まだ夢を見たりない？　ラインハルト」, which is plain rather than "polite-intimate". |
| V21 | Annerose | Kircheis: ジーク | PASS | — | M01-C03 §Ⅲ L393–461; G05-GOLDEN L305–407 | Confirmed (see V6 and V16 on "unique"). |
| V22 | Annerose | Hilda: 「フロイライン・マリーンドルフ、いえ、ヒルダさん」, then ヒルダさん | PASS | — | M09-C09 §Ⅴ L325; M10-C01 §Ⅱ L95; M10-C03 §Ⅱ L117 | Confirmed. |
| V23 | Julian | Diary: ぼく; ヤン提督 | PASS | — | G02-C01 L9–19 | Confirmed. |
| V24 | Julian | Representative to Reinhard: 私; 陛下; ございます | PASS | — | M10-C09 §Ⅴ L393 | Confirmed. |
| V25 | Julian | Frederica: フレデリカさん | PASS | — | M08-C06 §Ⅳ L273; §Ⅴ L477 | Note: ぼく to her as well (L477). |
| V26 | Frederica | Founding declaration: わたくし once | PASS | — | M08-C09 §Ⅲ L463 | Confirmed. |
| V27 | Frederica | Outsider: high keigo when intercepting | PASS | — | M05-C05 §Ⅰ L103 | Confirmed. |
| V28 | Frederica | About the dead Yang: inner あなた | PASS | — | M09-C01 §Ⅱ L213 | Confirmed. |
| V29 | Oberstein | Reinhard: 私; 閣下 | PASS | — | M02-C09 §Ⅲ L403–415 | Confirmed. |
| V30 | Oberstein | Peers: 私; 卿 | PASS | — | M09-C06 §Ⅱ L197–209 | To Lang: 「卿も同行するのだからな」. |
| V31 | Oberstein | WSW: "He makes an emotional appeal" | PASS_WITH_BOUND | MINOR | M02-C09 §Ⅲ L415 | He does use an emotional lever instrumentally: Kircheis 「天上で情けなく思うことでしょうな」. What is absent is an appeal from his own feeling. |
| V32 | Oberstein | WSW: shows hurt at an insult | PASS | — | M02-C09 §Ⅲ L401 | たじろぐ色もなくうけとめた, faced with Reinhard's rage. |
| V33 | Mittermeyer | Reuenthal, drinking: お前; narrator marks it undignified | PASS | — | M04-C06 §Ⅰ L67–85 | His お前 at L79; L85: 威厳を欠いていた. |
| V34 | Mittermeyer | Peers: おれ; 卿 | PASS | — | M09-C06 §Ⅱ L255–271 | To Kessler. |
| V35 | Mittermeyer | WSW: a smooth lie protecting the friend | — | — | — | Not checked against source. |
| V36 | Reuenthal | Mittermeyer: 疾風ウォルフ his only ウォルフ, including dying words | PASS | — | all-file regex 「…ウォルフ…」; M09-C08 §Ⅴ L481 | All his uses are 疾風ウォルフ (M02-C08 §Ⅱ; M08-C04 §Ⅰ; M09-C07 §Ⅱ; M09-C08 §Ⅴ). Bare ウォルフ is Evangeline's. Kessler also uses the epithet (M09-C06 §Ⅱ L261). |
| V37 | Reuenthal | Mittermeyer, drunk: お前 | PASS | — | M03-C02 §Ⅳ L291 | Confirmed. |
| V38 | Reuenthal | Reinhard: 私; ございます | PASS | — | M07-C09 §Ⅱ L137–141 | Confirmed. |
| V39 | Kircheis | WSW: おれ or お前 to Reinhard | PASS (spot) | — | M02-C08 §Ⅰ; M01-C02 §Ⅶ | Keigo held even in the rupture. Not exhaustively searched by me. |
| V40 | Hilda | WSW: self-irony in company | — | — | — | Not checked against source. |

Status counts for A3 (38 rows checked; 2 listed but not checked): 35 PASS (one of them, V39, a spot check), 3 PASS_WITH_BOUND. Exhaustive negatives that rest on specialists' searches were **not** re-run: Yang never using ぼく or おれ, and Julian never おれ.

## 6. Erratum spot-check (A5)

| Row | Grade | Verdict | Locators opened | Note |
|---|---|---|---|---|
| LE-11 | SPEC-1 | CONFIRMED | M01-C01 §Ⅴ L479; M01-C02 (regex 自由: no hits) | 人は人であるということじたいで自由にはなれない. |
| LE-12 | SPEC-1 | CONFIRMED | G04-C01 §Ⅰ L53; G04-C02 §Ⅰ L17; baseline 03 line 131 | The "who would love the real person" content is at G04-C01 §Ⅰ. G04-C02 §Ⅰ holds only adjacent relief at anonymity. |
| LE-15 | SPEC-1 | CONFIRMED | M03-C08 §Ⅰ L71; M03-C09 (no match) | Represented thought. |
| LE-16 | SPEC-1 | CONFIRMED | M03-C05 §Ⅱ L225; M03-C06 (no match); baseline 03 line 447 | The baseline's quotation occurs verbatim at M03-C05 §Ⅱ. |
| LE-18 | SPEC-1 | CONFIRMED | M10-C06 §Ⅰ L33; M10-C07 (no 救世主) | Confirmed. |
| LE-19 | SPEC-1 | CONFIRMED | M02-C06 (no フレデリカ); M02-C03 §Ⅴ L485–505; M02-C07 §Ⅴ L605 | Confirmed. |
| LE-23 | SPEC-1 | CONFIRMED | M09-C01 §Ⅰ L45, L55; M09-C03 (no match) | 〝孤児と未亡人による連合政権〟. |
| LE-25 | SPEC-1 | CONFIRMED | M09-C03 §Ⅳ L315; M09-C05 (no match) | Confirmed. |
| LE-26 | SPEC-1 | CONFIRMED | G01-C04 §Ⅱ L193–195; G01-C06 §Ⅱ L159–169 | G01-C06 has only a rescue recollection and a later report. |
| LE-35 | SPEC-1 | CONFIRMED | M09-C02 §Ⅱ L155–159; M09-C03–C05 (no 一〇〇〇万) | Spoken by Oberstein to the Westerland survivor. |
| LE-42 | SPEC-1 | CONFIRMED | G02-C02 L403–411; G02-C03 L9–17; M07-C05 §Ⅰ L7; baseline 04 lines 584–586 | The rationale is spoken in unison by Schönkopf and Poplin at G02-C02. The party itself is narrated at G02-C03, so the baseline's "party in G02-C03" is defensible for the event only. |
| LE-46 | SPEC-1 | CONFIRMED | M04-C01 §Ⅲ (15 ボルテック hits); M04-C02 §Ⅰ L7–13 | The meeting is in M04-C01 §Ⅲ; M04-C02 §Ⅰ is the aftermath. |
| AE-08 | SPEC-1 | CONFIRMED | M08-C05 §Ⅵ L555, L591 | 悪いと思う is represented thought; his last words are the apology. |
| AE-14 | SPEC-1 | CONFIRMED | M04-C09 §Ⅱ L195–201 | Guards behind a マジック・ミラー fired; they did not know whom they killed. |
| AE-19 | SPEC-1 | CONFIRMED | M08-C05 §Ⅰ L65–71 | Schönkopf discounts an Imperial assassination; Poplin counters. |
| LE-20 | PRINC-GREP; SPEC-2 | CONFIRMED | M08-C05 §Ⅱ L243–251; M08 regex (no M08-C06 hit) | Confirmed. |
| LE-43 | PRINC-GREP | CONFIRMED | M09-C08 §Ⅳ; M09-C09 §Ⅱ (count only) | Confirmed. |
| LE-48 | PRINC-GREP | CONFIRMED | M08-C05 §Ⅰ L105–119; M08-C06 (no matching dream) | Confirmed. |

18 rows, all CONFIRMED. No WRONG_CORRECTION or BASELINE_WAS_RIGHT verdicts. Two rows (LE-12, LE-42) have adjacent material at the baseline locator, recorded in their notes.

## 7. Labels and attribution (A6)

Every case found within the A2–A4 sample:

| Case | Kind | Item | Severity |
|---|---|---|---|
| L1 | Speech or analysis attributed to the wrong character | Merkatz MEH-1: Schneider's futility analysis is given to Merkatz (M04-C04 §Ⅴ L345–359). The model header itself notes that a line there is Schneider's, but the rule row was not corrected. | MATERIAL |
| L2 | Event misplaced; a later event read into an earlier one's aftermath | Kümmel compact: Mittermeyer's M08 remark on the Fezzan bombing is presented as a reaction to the M06 Kümmel plot (M08-C01 §Ⅱ L93, §Ⅲ L167–169). Inherited from F-S04 O014. | MATERIAL |
| L3 | Earlier state read into a later-state rule | Rubinsky RUH-6 cites the M04 out-play as an error of terminal-illness escalation (M04-C09 §Ⅴ L489). | MINOR |
| L4 | Narrator label inverted at the cited locator | Julian JH-6 calls the narrator's diagnosis self-diminution, but the narrator at M09-C01 §Ⅱ L203 says 「自嘲ではなく」. | MINOR |
| L5 | Character self-assessment labelled as narration | Reuenthal RVH-6 ("narrated as childish"; his own words at M07-C01 §Ⅰ L125). | MINOR |
| L6 | Represented thought labelled as a stated reason | Bucock BUH-5 (M02-C03 §Ⅰ L101–103, 内心). | MINOR |
| L7 | Narrator's attribution of agency dropped | Lennenkamp LE0: the narrator says Reinhard moved him to block the MP (G05-GOLDEN L287). | MINOR |
| L8 | Narrator hedge dropped | Trunicht: the belief that Reuenthal has no reason to kill him is marked ようである (M09-C08 §Ⅳ L361). | MINOR |
| L9 | Universal claim with an unlisted exception | ジーク "Annerose's alone", in the Reinhard, Kircheis and Annerose models (M02-C09 §Ⅰ L153: Kircheis's self-reference). | MINOR |
| L10 | Shared credit narrowed to the subject | Frederica FR-4: the narrator's credit also includes Schönkopf (M05-C05 §Ⅰ L105). I graded the item PASS; noted for completeness. | MINOR |

I found no case in the sample where a narrator's or in-world historian's judgment is presented as the character's own interiority. Where the models cite narrator lines they generally label them, and they keep hedges such as かもしれない in most places I checked (for example OH-1, RH-2, HL-2).

## 8. Cross-character drafts (A7: discrimination matrix)

| # | Cell | Status | Sev. | Checked against | Note |
|---|---|---|---|---|---|
| X1 | CG1 Oberstein × Humour: "None shown" | NEEDS_TARGETED_SOURCE_REVIEW | MATERIAL | Oberstein model §3, §9 (R-076); M09-C06 §Ⅱ L209–211 | Contradicts the model, which revised "humourless" to dry definitional wit plus a refusal to laugh. 「私以上に卿のほうが憎まれているとも思えんがな」 is delivered without irony (narrator), which fits the model better than "none". |
| X2 | CG5 Oberstein × Humour: "None shown" | NEEDS_TARGETED_SOURCE_REVIEW | MATERIAL | As X1 | The same inconsistency. |
| X3 | CG5 Oberstein × Speech: "No laughter, no emotional appeal" | PASS_WITH_BOUND | MINOR | M02-C09 §Ⅲ L415 | As V31: he does use an emotional lever on Reinhard instrumentally. |
| X4 | CG1 Bittenfeld × Humour: "Jokes the narrator grades poor" | PASS | — | Bittenfeld model §2, §6; M09-C04 §Ⅳ L307 | 「うまくもない冗談」. |
| X5 | CG1 Mittermeyer × Self-reference: おれ + 卿; お前 with Reuenthal when drinking | PASS | — | Mittermeyer model §6; M04-C06 §Ⅰ L79 | Confirmed. |
| X6 | CG2 Vermilion: Poplin first to volunteer | PASS | — | M05-C09 §Ⅳ L417–421 | 「その話、のった」. |
| X7 | CG2 Vermilion: Cazellnu stays, jokes "warlordism", group safety | PASS | — | M05-C09 §Ⅳ L435–439 | Confirmed. |
| X8 | CG2 Cazellnu × Register to Yang: おれ + お前さん, plain | PASS | — | M03-C03 §Ⅱ L139 | Confirmed. |
| X9 | CG3 Julian × Talk about himself: "Self-diminution: 'an ornament' (JH-6)" | PASS_WITH_BOUND | MINOR | M08-C06 §Ⅴ L477; M09-C01 §Ⅱ L203 | The ornament line is real (装飾物). The cell inherits the JH-6 label problem (item 18). |
| X10 | CG4 Frederica × "Response to a relational injury from him": FR-1 | NEEDS_TARGETED_SOURCE_REVIEW | MINOR | Frederica model FR-1; M08-C06 §Ⅳ L335 | FR-1 is a bereavement rule. Filing it under a relational-injury row implies a response to Yang hurting her that the model does not claim. |
| X11 | CG4 Kircheis × "Initiative beyond authority": KH-5 | PASS_WITH_BOUND | MINOR | M02-C09 §Ⅰ L23 | KH-5 is resignation, the opposite of initiative. The cell is accurate as a contrast but mislabelled as initiative. |

Status counts for A7 (11 cells): 5 PASS, 3 PASS_WITH_BOUND, 3 NEEDS_TARGETED_SOURCE_REVIEW.

## 9. Systematic patterns

1. **Locator accuracy in the models is high.** Of the roughly 110 model and compact locators I opened in A2–A4, all but the items in rows 18, 50 and 58 and claim C4 landed on the passage claimed, at the stated section. The baseline's off-by-one chapter pattern does not recur in the drafts I sampled, and every sampled erratum correction held.
2. **Compound rule rows with a single locator.** Several rows bundle sub-claims from different chapters under one citation, and the cited locator supports only one part: JH-6 (items 18 and X9), RUH-6 (item 58), and the second half of SKH-4 (item 60).
3. **Agency and voice tilted toward the subject.** In several places a narrator's or third party's contribution is folded into the subject: Merkatz (L1), Reuenthal (L5), Bucock (L6), Lennenkamp (L7), Frederica (L10). Each is small, but together they make subjects slightly more self-voiced and self-initiating than the text shows.
4. **Finding-record errors propagate.** C4 shows a compact faithfully carrying an error in its finding (F-S04 O014). The models trust the findings, and a finding-level defect passes through unchecked.
5. **Universal negatives from searches miss self-reference.** The ジーク uniqueness claim misses Kircheis's single self-reference (L9). Other "never" claims resting on specialist searches, such as Yang's ぼく/おれ and Julian's おれ, were not re-run by me.
6. **The matrix is not always synchronised with the revised models.** In X1 and X2 the matrix restates a position ("no humour") that the Oberstein model revised. In X10 and X11 rows are filled with rules whose triggers differ from the row's discriminator.

## 10. Targeted fixes recommended

| Fix | Tied to | What is wrong and what the text supports |
|---|---|---|
| F1 | Item 50; L1 | Merkatz at M04-C04 §Ⅴ: the futility judgment is Schneider's. Merkatz partly concedes, invokes the Emperor's presence and defers; no acceptance is shown there. The obligation-over-analysis core survives on M05-C09 §Ⅳ and on his reply. |
| F2 | C4; L2 | Kümmel compact (and F-S04 O014): Mittermeyer's "chance to prove he was human" remark concerns the M08 Fezzan bombing (M08-C01 §Ⅱ L93; §Ⅲ L169). It belongs with Oberstein or Mittermeyer material for that event, not with the Kümmel aftermath. |
| F3 | Item 18; X9; L4 | Julian JH-6: separate the "ornament" line (M08-C06 §Ⅴ L477) from the narrator's M09-C01 §Ⅱ framing, which calls his assessment objective and stabilising, and from the hedged M10-C04 §Ⅳ L353 "may have narrowed". The "narrator-diagnosed" label applies only to the M10 passage. |
| F4 | Item 58; L3 | Rubinsky RUH-6: the M04-C09 §Ⅴ out-play predates the terminal-illness state and should not appear as that rule's error. |
| F5 | X1; X2 | Matrix CG1 and CG5 Oberstein humour: align with the model's R-076 position (dry definitional wit; no laughter). |
| F6 | X10; X11 | Matrix CG4: FR-1 is a bereavement response, not a response to injury from Yang, so mark the cell as a gap. KH-5 is not initiative; move it or mark the cell as a gap. |
| F7 | Item 31; L5 | Reuenthal RVH-6: "childish" is his own admission (M07-C01 §Ⅰ L125). |
| F8 | Item 39; L6 | Bucock BUH-5: one layer is stated (正論) and one is represented thought (内心). |
| F9 | C12; L7 | Lennenkamp LE0: the narrator says Reinhard moved him to block the MP. "Procedural fairness" rests on Kircheis's appraisal and Lennenkamp's own words, not on that block. |
| F10 | Items 1, 3, 17, 60; V31; X3 | Bounds: RH-6 to war and Yang decisions; Reinhard's "low appetite" to carnal desire; Julian's rejection reading as momentary; SKH-4's acceptance as not shown; Oberstein's emotional levers as instrumental, not personal. |
| F11 | V6; V16; L9 | ジーク uniqueness: add Kircheis's dying self-reference (M02-C09 §Ⅰ L153) as the single non-Annerose instance. |
| F12 | C2 | Fork compact basis: add F-S08 O035, which carries the Patrichev appraisal. |
| F13 | Item 62; L8 | Trunicht: keep the narrator's ようである on his belief about Reuenthal. |

## 11. Limits

- **Sampling.** Three or four items per full model out of eight to twelve rules and dispositions each. Two claims per compact for ten of the 31 compacts. Eighteen of the 67 erratum rows. Eleven matrix cells. Nothing here is a census.
- **Not opened.** The directed-relationship table, the Japanese register matrices and the monograph qualification record were not reviewed. Discrimination matrix Sections 7–9 were not read. I did not read the occurrence and reconciliation registers, so `A-nn` and `R-nnn` citations were not checked. Of the baseline, only five grep-located passages in documents 03 and 04 were read.
- **Not re-run.** Exhaustive negative searches by specialists were not repeated: Yang's ぼく/おれ, Julian's おれ, Kircheis's 127 first-person lines, Hilda's 13 わ hits. Where I used regex scans, speaker attribution was settled by reading windows. The scans themselves cannot attribute speakers and may miss variants; ruby residue such as 筋() defeated one search until I located it by context.
- **Voice rows.** I checked only the first-person and address rows and the sampled WSW items. Register descriptions such as "polite-intimate" were not systematically tested; V20 suggests plain forms also occur.
- **Reading method.** I read windows, not whole chapters, so a counterexample outside my windows could exist for any rule graded PASS.
- **Self-check.** No percentages are given, and no capability grade or tier is assigned or implied.
