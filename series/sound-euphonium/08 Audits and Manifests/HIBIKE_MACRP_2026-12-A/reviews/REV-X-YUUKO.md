---
title: "REV-X-YUUKO — adversarial and name-and-reference review of the Yoshikawa Yuuko draft monograph v0.1"
artifact_id: REV-X-YUUKO
artifact_type: macrp_adversarial_review
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "Reviewer B — adversarial and name-and-reference (MACRP protocol §10.1; handoff contract §15.6)"
subjects: [Yoshikawa Yuuko]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
reviewed_artifact:
  path: "<working plane>/drafts/YUUKO/HIBIKE_YUUKO_CHARACTER_MONOGRAPH.md"
  sha256: ecfb7586b5fb87663cf46390ab8fd669c106ddaa3a7b6b4c22e11c7a74b105aa
companion_files_read:
  - path: "drafts/YUUKO/INT-YUUKO_RECONCILIATION.md"
    sha256: fd82d9e9403438e118cf8bac21657a483b7f7377ab14db61cf32a2581296b933
  - path: "drafts/YUUKO/INT-YUUKO_LEDGER_CHANGES.md"
    sha256: 3080aad37289ba5a6c62900cd64e40ee0750ec218fb7175d0af0c4ccb32eb63d
---

# REV-X-YUUKO — adversarial and name-and-reference review

Notation. Locators follow `HIBIKE-VXX / SNN / P####`; in tables and lists the series prefix is dropped (`V09/S05/P0253`). "Draft" means the reviewed monograph; "§n" means a section of the draft; "YM-nn" is a draft mechanism; "OCC-nnn" is a draft occurrence ID. Epistemic labels follow COMMON_PACKET §3 ([A] direct, [B] another's perception, [C] self-report, [D] inference, [G] unresolved). Focalizers: K Kumiko, N Natsuki, Mz Mizore, Y Yuuko.

## 1. Receipt

**Role.** REV-X-YUUKO, Reviewer B (adversarial and name-and-reference) for the Yuuko draft, stage 4 of run HIBIKE-MACRP-2026-12-A. I did not write the draft and received no conclusions from its author or from the coordinator beyond the frozen packets.

**Context separation.** Independent subagent context. No compaction occurred.

**Packets read, hashes verified (all matched).** `COMMON_PACKET_W2.md` (40eb9593…0c1), `COMMON_PACKET.md` (52dc497c…b31b; §2–§3 applied, §1 and §4–§5 visible on opening and superseded as instructed), `AMENDMENT_A1.md` (da9f892a…bf08), `AMENDMENT_A3.md` (f9b76c8a…f642), `REV-X-YUUKO.md` (9a3e3922…ac8b). Amendment A4 arrived as a coordinator notice mid-task; I verified `AMENDMENT_A4.md` (f4c38a14…4fb8, matching) and read it before opening any source text, so all my source reading falls under A4.

**Reviewer A brief (lines only).** My brief gives the protocol and method paths and the front matter "as for Reviewer A". To obtain them I ran `grep -l "Reviewer A"` over `packets/REV-*.md` (file names only: REV-F-NATSUKI, REV-F-YUUKO, REV-X-NATSUKI, REV-X-YUUKO), a line grep for path/front-matter keywords in `REV-S-YUUKO.md` and `REV-F-YUUKO.md` (displayed lines: REV-S-YUUKO line 22; REV-F-YUUKO lines 10, 12–13, 30), and printed lines 30–32 of `REV-F-YUUKO.md`. I read nothing else in those briefs. Listing `packets/` showed other briefs' file names only.

**Draft and companions.** Draft read in full after verifying its hash (ecfb7586…05aa, matching). Companions read in full (`INT-YUUKO_RECONCILIATION.md`, `INT-YUUKO_LEDGER_CHANGES.md`; hashes in the front matter). No other draft and no `findings/` file was opened; `findings/` was touched only to write this file.

**Governance read (read-only).** MACRP protocol §7–§10 (and its heading list); generic character reconstruction method §14–§22 and Part VII (failure modes) (and its heading list); handoff contract §15 including §15.6. I did not open the baseline series folder (`sound-euphonium/series/sound-euphonium/`); no baseline artifact was consulted.

**Source ranges actually read** (each a located paragraph with ≤ 5 paragraphs of context, logged by my helper; 40 windows, 253 paragraphs).

| Vol. | Ranges | Paras | Share |
|---|---|---|---|
| V01 | S05 P0248-P0253, P0355-P0363, P0687-P0693 | 22 | 0.7% |
| V02 | S03 P0709-P0716; S04 P0236-P0241, P0321-P0331 | 25 | 0.9% |
| V04 | S10 P0037-P0041 | 5 | 0.2% |
| V07 | S01 P0401-P0408, P0969-P0974 | 14 | 0.8% |
| V08 | S03 P0049-P0056; S04 P0221-P0227, P0510-P0514 | 20 | 0.6% |
| V09 | S02 P0098-P0102; S04 P0262-P0269, P0641-P0646, P1320-P1326, P1541-P1545; S05 P0008-P0010, P0026-P0031, P0046-P0048, P0062-P0066, P0248-P0258, P0359-P0364 (S05 P0641-P0646 returned no lines) | 65 | 2.0% |
| V10 | S13 P0001-P0006, P0027-P0039, P0081-P0086 | 25 | 1.1% |
| V12 | S02 P0271-P0276 | 6 | 0.2% |
| V13 | S02 P0050, P0216-P0221, P0592-P0595, P0895-P0903; S04 P0008-P0012, P0346-P0351, P0379-P0388, P0443-P0447, P0735-P0740, P0753-P0760 | 60 | 2.2% |
| V14 | S07 P0090-P0095 | 6 | 0.3% |

**Grep-only displays** (locator plus a ≤ 40-character snippet, not read in context): apology forms (ごめん/すみません/悪かった/謝…) within ±3 lines of 優子 in V01–V04 and V07–V14 (34 hits); ベース/ボーカル near 優子 or 夏紀 in V12–V14; 黄前 within ±2 of 優子 (V04, V07–V12); 南中 within ±3 of 優子; 六年 near 優子 or みぞれ (V10, V13); Kansai はる-honorific forms within ±1 of 優子; ironic-politeness endings within ±2 of 優子; scolding words, delegation words and tear words within ±1 of 優子 in V07–V09; locators of 「うちは？」 in V02 and of テキーラ/故郷の空 in V09; last-paragraph lookups for V09/S04, V09/S05 and a paragraph count for V13/S04.

**Read order.** For every decisive check I read the source window before re-reading the draft's interpretation of it; the draft had been read once in full beforehand, since reviewing it is the task.

**Probe material seen.** None. I never opened `coordinator/` or `probes_custody/`, used the web, or ran git.

**Amendment A3 disclosures.** (a) I never listed the runtime's shared session scratchpad or any of its subfolders. (b) I never opened, read or ran any file there; I never saw any file named `draw.py` or any folder named `pd3`. My helper files (`win.py`, `near.py`, `readlog.txt`) live only in `_scratch/REV-X-YUUKO/`. I opened no other participant's scratch folder.

**Auto-loaded instructions observed.** The workspace `AGENTS.md` (file placement and version-control rules), the user's auto-memory index (notes on unrelated projects), a git-status snapshot of an unrelated branch in another title, a commit-attribution reminder (not applicable; no git used), and runtime tool and skill listings. None is evidence and none overrode the packets.

**Latent-knowledge statement.** I recognize *Sound! Euphonium* and have general background familiarity with the novels and their adaptations. Recall was used at most to choose search terms. No recalled event or detail is used as evidence: every claim below rests on a window or grep hit listed above, or on the draft's own text.

**Observed model/effort settings.** The runtime exposes the model identifier [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]. Effort: UNKNOWN.

## 2. Sampled scope

**Checked.** (1) All twelve mechanisms (YM-01–YM-12) and the main motive attributions in §5, §9, §11 and §17 for rival readings, from the draft text and from the windows above. (2) A counterexample search in uncited source, by name-anchored greps for apologies, tears, scolding, delegation, ironic politeness, はる and address forms, followed by narrow windows on each candidate. (3) Load-bearing cited locators: V01/S05/P0251; V02/S03/P0712; V02/S04/P0239, P0326; V04/S10/P0039; V07/S01/P0405; V09/S02/P0100-P0101; V09/S04/P0262-P0269; V09/S05/P0029-P0031, P0065; OCC-055 (V09/S05/P0643-P0645); V10/S13/P0002-P0005, P0032-P0039, P0081-P0083; V13/S02/P0219, P0593, P0902; V13/S04/P0349, P0383-P0388, P0445, P0738, P0756-P0760. (4) The §15.6 name-and-reference sample listed in section 6.

**Not checked.** Most rows marked S or O in the draft's evidence matrix (§22), including OCC-021 beyond P0321-P0331, OCC-024 (V03 hidden tears), OCC-073 (adult Kaori), the V13/S03 Natsuki-perceived claims, the ordinary-life and preference table (§14), most of V12/S02 and V14/S07, the Reina-repair question, and the referent of "Kaori's private concession to Reina" in §2. Under A4 I did not widen reading to settle what V13/S04/P0349 ("could have managed alone") refers to. I did not open the specialist records the draft relies on, so I cannot say whether an error originates there or in integration. This review is a sample: nothing here implies the unsampled parts were verified.

## 3. Rival readings

For each mechanism or attribution: the strongest rival reading the source supports, and how the draft handles it (KEPT, REJECTED WITH EVIDENCE, PARTLY KEPT, SILENTLY OMITTED).

| Target | Strongest rival reading (with evidence) | Draft handling |
|---|---|---|
| **YM-01** protective escalation "routed by cost" | In Y2 the escalation is unappraised anger, not a cost-weighed choice: the narration says she does not even try to hide her anger as she throws off Natsuki's arm (V02/S04/P0239, K). "Routing by cost" fits Y1 (by her self-report [C]) and office, but the Y2 row has no appraisal evidence; the state split may track power and audience rather than cost appraisal. | PARTLY KEPT (state split present; the appraisal step is asserted for all states). |
| YM-01 inhibitors | Natsuki's restraint *fails* in the acute Mizore crisis: Natsuki tries to pull Yuuko's arm off Nozomi, and Yuuko's shove of that arm is what fells Nozomi and Natsuki (V02/S04/P0239-P0241). The draft lists Natsuki's Y2 restraint only as an inhibitor (V13/S03/P0298-P0300). | SILENTLY OMITTED (occurrence cited for collateral harm only). |
| **YM-02** office fusion, "mask breaks only with Natsuki" | The mask claim is Natsuki's focal perception (V13/S04/P0444-P0446 [B]). In office Yuuko sobs openly before the full band at Tomoe's thank-you speech and is comforted by Reina (V09/S05/P0253, K [A]). | SILENTLY OMITTED (perception taken as fact). |
| **YM-03** long-horizon design | Part of what is credited to her design is the role's duty and a joint product: the post-Kansai plan was decided with Taki (「滝先生と話し合って決めました」, V09/S05/P0031). Generic method failure mode 10 (role mistaken for personality) applies. Her derivation of cohesion-first leadership from her Y2 conduct is a self-account delivered in a public post-mortem (V09/S05/P0029 [C]); Reina reads the same policy as a no-strain design that compromises the nationals goal (V09/S04/P0266 [B]). | SILENTLY OMITTED (P0031 co-authorship); self-account labelled [C] but used as the "why it changed" in §4 and §18. |
| **YM-04** merit concession and its arbitration | (a) *Loyalty-mediated concession:* Yuuko stands beside Kaori when Kaori tells Reina the solo should be hers, and is visibly startled (「隣にいた優子が、驚いたように目を見開いた」; Kaori: 「事実やから」, V01/S05/P0688-P0692, K). Her own V02 concession follows Kaori's. Her stated reason is merit and the nationals goal only (V02/S03/P0712 [A]), so the loyalty route is a HYPOTHESIS rival, not a correction. (b) *Arbitration reversed in office:* in the one tested office case the merit rule *lost*. Taki assigned first part to Yume and Reina; Yume refused out of deference to seniors (「先輩を差し置いては吹けない」, V09/S05/P0030, K narration); Yuuko upheld the refusal against Reina (V09/S04/P0262). Reina's objection restates Yuuko's own V02 principle (「やっぱりそれやと足りないんじゃないか」, P0266), and Yuuko later calls the choice a judgment error (V09/S05/P0029). The draft's "coexists with care for the individual" hides that care and cohesion beat merit here. | (a) SILENTLY OMITTED; §2 even lists Kaori's concession as unknown to her. (b) PARTLY KEPT (facts cited; the arbitration is not drawn). |
| **YM-05** selective motive disclosure | (a) *She does state a reason to Mizore:* seconds before Mizore's question she tells Mizore that Mizore makes people want to help her (「なんか、助けたらなって気にさせんのよ」, V10/S13/P0030; P0028 shows Mizore is the addressee). Mizore's question (P0031) personalises Yuuko's own remark. (b) *The unnamed fear (P0032) as fear of being read as pitying:* Mizore once accused her outright (「同情、してるだけ。違う？」, V02/S04/P0328) and Yuuko answered with anger (P0329-P0330); Mizore also suspected pity in Y1 (V04/S10, per the draft). (c) *「自分勝手に動いてただけ」 as sincere self-assessment* rather than denial, matching her own hedge that her care may have been 自己満足 (V09/S05/P0029). | SILENTLY OMITTED (all three); the object of the fear is correctly kept [G], but without its best-supported candidate. |
| **YM-06** need to be counted | (a) 「うちは？」 sits inside an argument that Mizore's world holds more than Nozomi (「ほかのやつら…どうでもいいん？」, V02/S04/P0324-P0326): pedagogy for Mizore's plural attachments, not only Yuuko's need. (b) The "choose you among substitutes" line answers *Natsuki's* need: Natsuki's interior at P0758 says she longs to be irreplaceable (「本当はオンリーワンの存在に憧れている」), and Yuuko consoles her (V13/S04/P0756-P0760). It shows Yuuko's view of choice, offered to Natsuki; as evidence of Yuuko's *own* need it is weak. | SILENTLY OMITTED; the draft cites P0756-P0760 as evidence for Yuuko's need. |
| **YM-07 / YM-09** routed thanks; credit-deflection asymmetry | Routing is partly co-produced by the recipient. The letter gives Yuuko's own reason her thanks stayed unspoken: Natsuki always teases and 「お礼とか言わせてくれんから」 (V10/S13/P0081 [C]), alongside her pride (「素直に認めるのもシャク」, P0083). When Natsuki deflects at the sleepover, Yuuko pushes thanks through in speech: 「だからアンタに感謝してるの」 (V13/S04/P0738 [A]). | SILENTLY OMITTED (P0081; P0738 cited only for the receipt rule). |
| **YM-08** overload withdrawal, Natsuki-gated | Natsuki's own interior says Yuuko can reconcile her feelings without her and that the intervention is Natsuki's 自己満足 (V13/S04/P0445 [B]). The draft keeps this, but reports it as something Natsuki *says* (see section 6, N-02). Natsuki's interior at P0446 also dates the concealment: raw in Y2, 「部長に就任した途端に完璧に隠される」 [B], which bears on the YM-10 [G]. | KEPT (with a channel error); P0446 OMITTED. |
| **YM-10** tear routing by role | Tears are routed by *trigger* more than by role: a peer's gratitude produces open sobbing *in role* before juniors (V09/S05/P0248-P0253). Kumiko infers guilt toward Tomoe, who gave up playing to manage, as part of the third-years' tears (P0255 [D, K]). | SILENTLY OMITTED (counterexample uncited). |
| **YM-11** regret-avoidance | The policy is a move-on rule applied *after* acknowledged regret, not avoidance of regret. In the letter she writes that looking back she sees what she should have done differently (「もっとああすればよかったとか」, V10/S13/P0003 [C]), then closes it with しゃあない. This is her own words, stronger than the Kumiko perception (V09/S05/P0030 [B]) the draft uses as the only counter. | SILENTLY OMITTED (P0003 is inside a cited range but not extracted). |
| **YM-12** junior persuasion as pressure | The draft's second adverse item (OCC-055) is mislocated and does not show shrinking (section 4, CX-12). Context the draft omits: she gives Yume the trumpet-only テキーラ solo and keeps for herself one leg of a relay solo (V09/S05/P0047, P0065). The persuasion is costly to her own prominence. | PARTLY KEPT (荒療治 [B] stands); adverse evidence defective. |
| §17 Yume seating, self-interest reading | Draft: UNSUPPORTED because no passage raises it. Defensible, but the structural fact that makes it a live rival is never stated: her ruling kept her in the first part Taki gave Yume (V09/S02/P0100-P0101; V09/S04/P0262). New evidence against it: the テキーラ cession above. | REJECTED, but without showing the rival's basis or the best counter-evidence. |
| §11 "two-facedness under power" (Y1) | Private complaint among peers, out of the seniors' hearing, is consistent with the wait strategy she states openly to Natsuki (V13/S02/P0483-P0488 per the draft; narration-only lead at P0593). Nothing shows unawareness, so filing it under self-deception, with "she does not name it" as support, treats absence as evidence. | Inference ADOPTED without evidence of a blind spot (I recommend REJECTED_INFERENCE as self-deception). |
| §9.3, §13 sincerity "only after office" | Sincere disclosure to Natsuki is attested in Y1. Yuuko explains why only Nozomi holds the key to Mizore (「うちにもまだ心を開いてくれない」, V13/S02/P0896) and makes her vow (P0902), with Natsuki's teasing reset (P0897, P0903). | Contradicted by the draft's own Y1 material (YM-05 lists Y1 reasons to Natsuki). |

## 4. Counterexamples

Occurrences the draft does not cite, or cites without extracting the bounding fact. Status in brackets.

| ID | Locator (foc.) | What the source shows | Rule bounded or contradicted | Disposition |
|---|---|---|---|---|
| CX-01 | V09/S05/P0248-P0253 (K) | At Tomoe's thank-you speech before the botanical-garden concert, while still president, 「優子に至っては嗚咽混じりに号泣しており」, and 「麗奈に背中をさすられている」 [A] | YM-10 (open tears only "outside role"); YM-02 ("mask breaks only with Natsuki"); §15 ("distance collapses only with Natsuki"); §19 Reina row (a depicted moment of Reina's care for her in Y3) | NEW_COUNTEREXAMPLE (uncited) |
| CX-02 | V13/S02/P0895-P0903 (N) | Sincere Y1 disclosure and vow to Natsuki, in standard forms (P0896), not anger | §9.3, §13 Natsuki row ("sincere lines only from RETIRED on") | NEW_COUNTEREXAMPLE to a stated state boundary (occurrence cited as OCC-008, the bounding fact unextracted) |
| CX-03 | V13/S04/P0738 (N) | Direct spoken thanks to Natsuki, RETIRED and before the letter, framed as a rebuke [A] | §3 ("thanks … late, in writing, through third parties, or inside a joke"); §12 ("Thanks: routed, written, or stacked in negations") | NEW_COUNTEREXAMPLE (cited occurrence, unextracted fact) |
| CX-04 | V10/S13/P0081 (Y, letter) | Her own explanation: Natsuki's teasing prevented spoken thanks [C] | YM-07 ratification and YM-09 (routing as purely her deflection) | RIVAL_INTERPRETATION |
| CX-05 | V10/S13/P0003 (Y, letter) | Retrospective "should have done otherwise", then しゃあない [C] | YM-11 | NEW_COUNTEREXAMPLE / INCREASED_SPECIFICITY |
| CX-06 | V10/S13/P0028-P0030 (Y) | She tells Mizore that Mizore makes people want to help her, just before the denial | YM-05 ("Mizore receives the least about motives"; "denial in speech") | INCREASED_SPECIFICITY with RIVAL_INTERPRETATION |
| CX-07 | V02/S04/P0328-P0330 (K) | Mizore's explicit pity accusation; Yuuko's angry rejection (「ええ加減、こっちもキレるで」) | Best-supported candidate for the unnamed fear at V10/S13/P0032 | RIVAL_INTERPRETATION |
| CX-08 | V02/S04/P0239-P0241 (K) | Natsuki tries to pull her off Nozomi; Yuuko throws off Natsuki's arm; Natsuki is truly angry | YM-01 inhibitors; YM-07 transfer (Natsuki's override does not hold when Mizore is at stake in Y2) | ADDED_CONTEXT (adverse) |
| CX-09 | V01/S05/P0687-P0692 (K) | Yuuko witnesses Kaori conceding the solo and Reina's apology | §2 state table (Y2_KAORI_PARTISAN "does not know Kaori's … concession"); YM-04 development | MATERIAL_CORRECTION (knowledge state) + RIVAL_INTERPRETATION |
| CX-10 | V09/S04/P0262-P0269; V09/S05/P0029-P0030 (K) | Merit (Taki's assignment) loses to condition and cohesion; Yume's refusal rests on seniority deference; Reina invokes the nationals standard | YM-04 arbitration "from V02 the goal outweighs history"; §10 "the goal licenses merit"; YM-04 disconfirmer (near-test evaded by "on seniority grounds") | INCREASED_SPECIFICITY (arbitration correction) |
| CX-11 | V09/S05/P0031 (K) | The post-defeat plan was decided with Taki | YM-03 authorship | MATERIAL_CORRECTION (scope) |
| CX-12 | V09/S04/P0641-P0646 (K) | OCC-055 is cited as V09/S05/P0643-P0645, which does not exist (V09/S05 ends at P0391). The matching lines are V09/S04/P0643-P0645: Yume apologises repeatedly after illness; Yuuko asks after her health and waves the apology off warmly (「そんな謝らんでいいって」, アンタ). Story time: before Kansai, so state BUCHO_Y3_CONTEST, not POST_KANSAI | YM-12 adverse evidence (precedes the persuasion it is said to show landing as pressure; no shrinking is narrated) | MATERIAL_CORRECTION (locator, state, interpretation) |
| CX-13 | V09/S05/P0008-P0009, P0047, P0065 (K) | The テキーラ / 故郷の空 programme is for 「来週に行われる植物園での演奏会」, not the ensemble contest; the 故郷の空 solo is 「リレー形式のソロ」 across seven instruments | §16 ("solo in 故郷の空 for the ensemble contest"); YM-12 context; §17 self-interest | MATERIAL_CORRECTION + NEW_EVIDENCE against self-interest |
| CX-14 | V13/S02/P0903 (N) | Natsuki uses でしょうが (「アンタのもんじゃないでしょうが」) | §12 lists でしょうが as a Yuuko indignation marker (V13/S04/P0765) | NEW_COUNTEREXAMPLE to discriminating power (voice bleed) |
| CX-15 | V07/S01/P0972 (K) | 「香織先輩！ 来てくれはったんですね！」, addressed to Kaori; V04/S10/P0039 is はる used *about* Kaori to Mizore | §9.2, §13, §12, §20 はる rule (only the referent case is cited, and it is described as address) | INCREASED_SPECIFICITY / locator correction |
| CX-16 | V10/S13/P0002, P0004-P0005 (Y, letter) | 私 (「私もそれにならってみた」) and うち in the same letter; 「副部長のアンタ」 as address | §12 ("私 is role-indexed"); §13 Natsuki address | INCREASED_SPECIFICITY |
| CX-17 | Apology search (34 candidate lines within ±3 of 優子) | No line is Yuuko's: the speakers are Natsuki (V13/S02/P0899; V13/S04/P0011; V14/S07/P0093), Reina, Kaori, Asuka, Nozomi, Kumiko, Yume and others. Related asymmetry: she waves off Yume's apology (V09/S04/P0645) and, per Natsuki's narration, tells a crying junior that an apology will be forgiven (「謝れば相手は許してくれるとささやく」, V13/S04/P0387 [B]) | §8 "no verbal apology located" | INDEPENDENT_CONFIRMATION of the gap with a stronger search than the integrator's same-paragraph grep; the claim stays a gap (HYPOTHESIS as a rule) |
| CX-18 | V08/S04/P0222-P0226 (K) | Tomoe, a high-school beginner of Yuuko's own cohort, says Kaori and Yuuko helped her; 「勝気そうに見えるけど、意外に面倒見がええ」 [B]; she quotes マジエンジェル as Yuuko's phrase | Supports §18 REVEALED_NOT_NEW care. Clarifies that Tomoe is a peer, not a junior (§18 row "beginners and juniors") | INDEPENDENT_CONFIRMATION + ADDED_CONTEXT |

Searches that found **no** counterexample (limits of a ±1–±3-line grep): no public scolding by Yuuko in V07–V09 (YM-01 disconfirmer untested by this search); no voluntary hand-off of a crisis in office (YM-02 disconfirmer; P0489 shows refusal to delegate, P0500 is Natsuki's routing); no ironic politeness toward juniors or Kaori (§12 claim holds in this search). The middle-school acquaintance with Natsuki is confirmed at a "friend of a friend" level (「希美や優子はサブ友達くらいの感覚」, V13/S02/P0219); Natsuki also attended Minami but not its band (V13/S02/P0050). Natsuki on bass is confirmed (V12/S02/P0671), as are the six years with Mizore (V10/S13/P0048).

## 5. Failure-mode findings

**State collapse.**
- F-01 (material). Sincerity with Natsuki is restricted to RETIRED onward (§9.3, §13), against Y1 disclosure (CX-02). The thanks rule in §3 and §12 is stated without state or recipient scope, against RETIRED spoken thanks (CX-03). The draft's own YM-05 credits Natsuki with Y1 reasons, so the draft contradicts itself.
- F-02. YM-10 makes "in role" the switch for concealment; CX-01 shows open sobbing in role. Natsuki's dated perception (V13/S04/P0446) favours presidency-specific concealment *of strain*, which suggests the right selector is trigger × role, not role alone.
- F-03. The §2 knowledge column for Y2_KAORI_PARTISAN omits what she witnessed at V01/S05/P0687-P0692 (CX-09).

**Caricature.**
- F-04. Voice: でしょうが is listed as a Yuuko escalation form but is also Natsuki's (CX-14). The draft's own near-miss list (§12) should absorb it. Standard forms also carry her sincere, non-angry Y1 speech (V13/S02/P0896), so "standard-feminine = indignation peak" needs the same caveat the draft gives for calm reasoning.
- F-05. "Two-facedness" (§11) is an evaluative label filed as a blind spot without evidence of unawareness (section 3).
- Otherwise the draft resists caricature well: quiet turns, the Kaori-only はる, Natsuki-voice bleed and the condiment non-attribution are all guarded.

**Over-hedging / over-abstention.** No material failure. The draft predicts where evidence allows (§23) and abstains on genuine gaps. One [G] can be narrowed rather than left open: the YM-10 concealment question, using P0446 [B] and CX-01.

**Self-description taken as a full account of motive.**
- F-06. Cohesion-first leadership is explained in §4 and §18 by her own public post-mortem account (V09/S05/P0029 [C]) as "why it changed". YM-11 is built and named on a self-stated policy and marked OBSERVED. Both need their rivals (section 3) and, for YM-11, CANDIDATE_POLICY status or a rename to the observed part ("converts loss into a plan").

**Other characters' perception taken as fact.**
- F-07. "The mask breaks only with Natsuki" (YM-02) restates Natsuki's interior (V13/S04/P0444-P0446) as a rule (CX-01). "Yume shrinks in her presence" (YM-12) is not narrated in the cited lines (CX-12).

**Omitted ordinary life.** None material; §14 is broad and properly labelled.

**Mechanisms lacking arbitration.**
- F-08. YM-09, YM-10, YM-11 and YM-12 give no competing motives and no "which wins" (or "evidence cannot tell"). YM-04's arbitration is wrong for the office state (CX-10).

**Disconfirming observations that are not real tests.**
- F-09. YM-03's disconfirmer ("a comparable succession or reset") has no second instance in the corpus and no definition of "comparable". YM-11's ("deliberate low-effort participation") does not test the regret component at all. YM-10's is narrowed to "her own failure", which steps around the nearest observed case (CX-01). YM-04's "on seniority grounds" is evaded by the Yume case through a self-report of different grounds (CX-10); the draft should say why that case does not count, or revise.

**Locator and fact defects.** OCC-055 (CX-12); the §16 event and relay solo (CX-13); YM-08 reports Natsuki's interior as speech (section 6, N-02); YM-01's transfer limit ("untested for protégés other than Kaori and Mizore") contradicts its own office row on Yume.

## 6. Name-and-reference check (handoff §15.6)

**Sampled scope.** Opening (§1–§3); a substantial middle section (§7, YM-01–YM-12; §12); every relationship section (§9.1–§9.6, §13, §19); the longitudinal model §18 including the exit states UNI_MAINLINE and UNI_ENDSTATE; §20–§21 and §23. Checked against the windows in section 1 where a referent depended on the source.

**Overall.** Known people are named consistently; Yuuko is never reduced to "the president" where the name serves. Focalizers are named for most cited scenes. Material findings:

| ID | Location | Finding | Class | Repair |
|---|---|---|---|---|
| N-01 | §18, BUCHO_Y3_EARLY | "Mizore tells the former president she is working very hard (OCC-033)." The asker is 小笠原 (Haruka) (V07/S01/P0403-P0404). The draft never says Haruka was president; a reader may think of Asuka. | UNNECESSARY_GENERICIZATION | "Mizore tells Haruka, the former president, …" |
| N-02 | YM-08 Self-sufficiency | "Natsuki says she intervenes for her own satisfaction (P0445)." P0445 is Natsuki's focal thought, not speech (「だからこれは、夏紀の自己満足なのだ」), and "she" can be read as Yuuko. | INCORRECT_IDENTITY_OR_ATTRIBUTION (utterance vs thought) + AMBIGUOUS_REFERENT | "Natsuki privately thinks that her own intervention is self-satisfaction and that Yuuko could manage without her (P0445) [B]." |
| N-03 | §15 Conflict | "grabs Nozomi's collar, shoves her arm so that Nozomi and Natsuki fall": the arm is Natsuki's, raised to restrain Yuuko (V02/S04/P0239). | AMBIGUOUS_REFERENT | "throws off Natsuki's restraining arm, and Nozomi and Natsuki fall." |
| N-04 | §13 Kumiko row, near-miss | "黄前ちゃん and 久美子先輩 are juniors' reports." The located 黄前ちゃん lines are Tomoe's (V08/S03/P0049-P0055; V08/S04/P0226), and Tomoe is Yuuko's cohort, not a junior (V08/S04/P0222-P0226). The substantive caveat (not verified in Yuuko's speech) stands. | INCORRECT_IDENTITY_OR_ATTRIBUTION (minor) | Name the speaker(s) or say "other characters' address". |
| N-05 | §19 Natsuki→Yuuko row | "Natsuki knows her pairing rationale": whose rationale for what is unclear. | AMBIGUOUS_REFERENT | "Natsuki knows Asuka's rationale for pairing them." |
| N-06 | §9.2; §13 Kaori row | はる described as address to Kaori, but the cited case (V04/S10/P0039) is said about Kaori to Mizore; address to Kaori is V07/S01/P0972 (uncited). | INCORRECT_IDENTITY_OR_ATTRIBUTION (recipient) | Cite both; state "はる only of or to Kaori". |
| N-07 | §2 state table | Y2_KAORI_PARTISAN "does not know Kaori's private concession to Reina": whatever private scene is meant, she witnesses Kaori's concession at V01/S05/P0687-P0692. | INCORRECT_IDENTITY_OR_ATTRIBUTION (knowledge attribution; respects-knowledge-boundary question) | Add it to "She knows"; if a separate private scene is meant, name it. |
| N-08 | YM-12, §5, §8, §23 | "a crying junior", "the senior involved" (V13/S04/P0379-P0388) | SOURCE_REQUIRED_ANONYMITY (unnamed in the source; no name invented) | None. |
| N-09 | YM-01 retired row; §17 | "the current president", "the new president" | JUSTIFIED_ROLE_REFERENCE (deference to office is the point; Kumiko is named in §2 and §13) | None; optionally name Kumiko once in §17. |
| N-10 | YM-02, §17 | "the manager, Tomoe" | JUSTIFIED_ROLE_REFERENCE (routing to the manager's role is the point) | Optionally state Tomoe's cohort (§18 row). |
| N-11 | §2 "Seniors appoint her" | Collective agent; Asuka's design kept distinct and its knowledge boundary respected (§17, §20) | JUSTIFIED_ROLE_REFERENCE / KNOWLEDGE_BOUNDARY_REQUIRED | None. |

No defect was found in the exit-state sections (UNI_MAINLINE, UNI_ENDSTATE) or in §20–§21 beyond those listed. Concealment is not at issue for this subject.

## 7. Required revisions and optional improvements

**Required.**
- **RX-01 (tears, mask, distance).** Add CX-01 (V09/S05/P0248-P0253). Restate YM-10 with trigger as well as role as selectors, and give it competing motives and arbitration. Revise its disconfirmer so it does not step around CX-01. In YM-02, recast "the mask breaks only with Natsuki" as Natsuki's perception [B] bounded by CX-01. Revise the §15 distance claim. Add Reina's comfort to the §19 Reina row. Use V13/S04/P0446 [B] in the §21 tears [G].
- **RX-02 (sincerity and thanks by state).** Correct §9.3 and the §13 Natsuki row with the Y1 disclosure (CX-02). Scope the §3 and §12 thanks rule by state and recipient, using RETIRED spoken thanks (CX-03). Add the letter's recipient-side reason (CX-04) as a rival to YM-07's ratification pattern and to YM-09.
- **RX-03 (YM-05).** Add V10/S13/P0028-P0030 (CX-06). Add the pity reading of the P0032 fear, with V02/S04/P0328-P0330 and V04/S10 (CX-07). Add the sincere-self-assessment reading of P0036, with V09/S05/P0029. Revise "Mizore receives the least about motives" and the disconfirmer accordingly.
- **RX-04 (YM-06).** Reassess the evidence. P0756-P0760 answers Natsuki's need (P0758), and 「うちは？」 is embedded in an argument for Mizore's plural attachments (P0324). Keep the general want at [D] or HYPOTHESIS with these rivals, or fold the "not first rank" arbitration into YM-01 or §9.1.
- **RX-05 (OCC-055).** Correct the locator to V09/S04/P0641-P0646 and the state to BUCHO_Y3_CONTEST. Remove it as YM-12 adverse evidence: it precedes the persuasion and narrates reassurance, not shrinking. Re-use it in §9.4 as office care, with アンタ to a junior.
- **RX-06 (§16 and YM-12 facts).** The programme is the botanical-garden concert (V09/S05/P0008-P0009), not the ensemble contest. Her 故郷の空 solo is one leg of a relay (P0047). Add that she cedes the trumpet-only テキーラ solo to Yume, and use it in §17 and §21 as evidence against the self-interest reading. State there that her seating ruling kept her in the first part Taki gave Yume (V09/S04/P0262), so the rival is visibly considered before it is rejected.
- **RX-07 (YM-04 and knowledge state).** Add what Yuuko witnessed at V01/S05/P0687-P0692 to the §2 knowledge column. Record the loyalty-mediated rival for her V02 concession as HYPOTHESIS beside her stated merit reason (V02/S03/P0712). Correct the office arbitration (CX-10): in the one tested office case, condition and cohesion beat merit, contrary to her V02 principle, and she later named it an error. Explain why this does not trip the disconfirmer, or revise it. Bound §10's "the goal licenses merit" accordingly.
- **RX-08 (YM-11).** Add V10/S13/P0003 (CX-05). Restate it as a stated move-on rule applied after acknowledged regret. Mark the regret component CANDIDATE_POLICY, or rename the mechanism to its observed part. Replace the disconfirmer with one that tests the regret claim.
- **RX-09 (YM-03 and the cohesion derivation).** Record that the post-defeat plan was decided with Taki (V09/S05/P0031), and separate role duty from disposition. In §4 and §18, present the cohesion-first derivation as her public self-account [C], with Reina's reading (V09/S04/P0266 [B]) as rival. Give YM-03 a disconfirmer the corpus can actually supply.
- **RX-10 (YM-01 and YM-07 bounds).** Add CX-08: Natsuki's restraint fails, and is the arm Yuuko throws off, in the acute Y2 Mizore crisis. Record the anger/impulse rival for the Y2 row. Fix YM-01's transfer limit, which contradicts its own Yume row (V09/S04/P0262).
- **RX-11 (voice).** (a) はる: cite V07/S01/P0972 (address to Kaori) and V04/S10/P0039 (referent), state the rule as "only of or to Kaori", and drop "Kyoto-flavoured" (an accent-quality characterization §12 itself disclaims). (b) Move でしょうが to the shared/bleed list (V13/S02/P0903). (c) Add the letter's 私 (V10/S13/P0002) beside うち (P0005), and 副部長のアンタ (P0004) as a role-framed address to Natsuki.
- **RX-12 (name-and-reference).** Repair N-01 to N-07 as in section 6. N-02, N-06 and N-07 change attribution or knowledge state, so they are substantive corrections, not editorial repairs (§15.5).
- **RX-13 (§11).** Remove "two-facedness under power" from self-deception, or support it with evidence of unawareness. As it stands it is a REJECTED_INFERENCE as a blind spot; the Y1 public-restraint/private-complaint pattern belongs under YM-01 and §8.
- **RX-14 (arbitration and tests).** Give YM-09, YM-10, YM-11 and YM-12 competing motives and "which wins" (or "evidence cannot tell" as a recorded limit). Replace the non-test disconfirmers listed in F-09.

**Optional.**
- O-01. Record the stronger apology search (CX-17) and the related asymmetry: she waves off others' apologies (V09/S04/P0645) and prescribes apology to a junior (V13/S04/P0387 [B]). This sits naturally beside YM-09's "rule enforced on others".
- O-02. §2: add that Natsuki also attended Minami, outside the band (V13/S02/P0050), and the "friend of a friend" level of their middle-school acquaintance (P0219).
- O-03. Add Tomoe's observer view and cohort (CX-18). Retitle the §18 row so Tomoe is not read as a junior.
- O-04. Companion file, not the monograph: the reconciliation's OCC-014 note ("shakes off the president's calming hand") conflicts with V01/S05/P0250-P0251, where Kaori verbally restrains her (the monograph's YM-01 is right). I did not read P0242-P0247, so the integrator should reconcile.
- O-05. Limit for the author: the draft's scope split of the dependence conflict (YM-08, §21) depends on what V13/S04/P0349 refers to. That is not fixed within ±5 paragraphs, and I did not widen the reading under A4.

## 8. Verdict

**PASS_WITH_REQUIRED_REVISIONS.**

The draft is a careful, well-labelled, state-split model. Its epistemic labels and negative constraints are strong, it keeps many genuine [G]s, and it covers ordinary life well. Nothing in my sample shows invented events or a structurally unsound model. But the sample did find:
- **One locator, state and interpretation error** (OCC-055).
- **One factual error about the event** (§16).
- **One knowledge-state error** (§2).
- **An uncited in-office counterexample** that breaks three recipient and role rules at once (CX-01).
- **A state collapse** that contradicts the draft's own Y1 material (F-01).
- **An office arbitration that reverses the stated YM-04 rule** (CX-10).
- **Several mechanisms whose strongest rival is silently omitted** (YM-05, YM-06, YM-11, YM-03).

These must be repaired before the independent tests are run against the monograph. None requires rebuilding the model.
