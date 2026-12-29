---
title: "REV-X-KANADE — adversarial and name-and-reference review of the Kanade monograph draft v0.1"
artifact_id: "REV-X-KANADE"
artifact_type: macrp_adversarial_review
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "Reviewer B — adversarial and name-and-reference (MACRP protocol §10.1; handoff contract §15.6)"
subjects: [Hisaishi Kanade]
workstreams: [rival readings, counterexamples, failure modes, name-and-reference check]
reviewed_artifact: "drafts/KANADE/HIBIKE_KANADE_CHARACTER_MONOGRAPH.md"
reviewed_artifact_sha256: "005ac52bf9f7a069c5c7ea93a3530f7ad18ba5439352e9d0dfa8ce15f6515c99"
companion_files_read:
  - "drafts/KANADE/INT-KANADE_RECONCILIATION.md (sha256 bd0fd1ef97bb1601591b3968681ba9495028d098e74e1a4ac314c78b7f960172)"
  - "drafts/KANADE/INT-KANADE_LEDGER_CHANGES.md (sha256 03717fa21e3defa07667a077ab6ade97bafcb66fb05c415470f18546042cb7dd; headings only)"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# REV-X-KANADE — adversarial and name-and-reference review

Conventions: locators `VXX/SNN/P####` (= `HIBIKE-VXX / SNN / P####`). Focalizer codes: K = Kumiko, Ka = Kanade, Ri = Ririka, No = Nozomi. "Draft" = the monograph under review. KM-n, OCC-KANADE-nnn (shortened OCC-nnn), §n refer to the draft. Statuses: [A] direct, [B] self-report, [C] other's perception, [D]/[E] inference, [G] unresolved.

## 1. Receipt

**Role.** REV-X-KANADE, Reviewer B (adversarial, name-and-reference). I did not write the draft or its companions.

**Context separation.** Independent agent context. The principal gave only the brief and packet list; no diagnosis or conclusions.

**Packet verification.** SHA-256 verified and matching for `COMMON_PACKET_W2.md` (40eb9593…0c1), `COMMON_PACKET.md` (52dc497c…b31b), `AMENDMENT_A3.md` (f9b76c8a…642), `AMENDMENT_A4.md` (f4c38a14…4fb8), `REV-X-KANADE.md` (f8247fae…1fa7), and the draft (005ac52b…5c99). I also read `AMENDMENT_A1.md` because W2 incorporates it (no reference hash was supplied to me). I did not open A2 or any other participant's brief.

**Inputs actually inspected (files).**
- The draft, in full.
- `INT-KANADE_RECONCILIATION.md`, in full. `INT-KANADE_LEDGER_CHANGES.md`: heading list only (Grep of `^#`).
- Governance (read-only): MACRP protocol §7–§10.1; handoff contract §15 (incl. §15.6); generic character method §5–§8 and §14–§19 (`governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md`).
- Baseline under `series/sound-euphonium/`: not opened, except a directory listing of `00 Frameworks and Methods/` and the section-heading list of `HIBIKE_CHARACTER_MODELING_METHOD.md`.

**Source ranges actually displayed** (A4 windows: located paragraph with about ±5 paragraphs; two windows ran to +6). All displays logged in `_scratch/REV-X-KANADE/readlog.tsv`.
- V07: S02 P0080-0081 (false-positive check).
- V08 (149 ≈ 4.5%): S02 P0466-0475, P0476-0486; S03 P0119-0128, P0324-0326, P0379-0389, P0405-0406, P0411, P0421, P0523-0525, P0692-0702, P0758-0760, P0824-0828, P0884-0894; S04 P0636-0638, P0673-0680, P1038-1046, P1214-1218, P1226-1234, P1243-1253, P1258-1268, P1272-1282.
- V09 (58 ≈ 1.8%): S02 P0005-0007, P0234-0241; S03 P0073-0075, P0119-0124, P0588-0599; S04 P0052-0055, P1072-1074, P1484-1494; S05 P0231-0233, P0251-0255.
- V10 (26 ≈ 1.1%): S06 P0067; S10 P0031-0041; S12 P0165-0167, P1101-1111.
- V11 (64 ≈ 1.8%): S02 P0192-0199, P0237-0241; S03 P0282-0284, P0681-0687, P1102-1107; S04 P0080-0099, P0559-0568, P0779-0783.
- V12 (85 ≈ 2.6%): S02 P0342-0349; S03 P0376-0382, P0570-0574, P0577-0588, P0632-0636, P0682-0688, P0878-0887; S04 P0412-0421, P0438-0448, P0826-0830, P1080-1084.
- V13: S03 P0370 (false-positive check).
- V14 (133 ≈ 6.1%): S01 P0011-0021; S06 P0017-0023, P0029-0035, P0047-0064; S10 P0001-0009, P0029-0034, P0038-0042, P0071-0081; S12 P0042-0051; S14 P0268-0276, P0528-0531, P0544-0547, P0558-0568, P0633-0635; S15 P0030-0040, P0084-0090.
- **Locate-only searches** (locators printed, no text): Kanade-name counts per section (V07–V14); uncited Kanade-name paragraphs against the draft's locators; proximity searches near Kanade mentions for ごめん, あたし/わたくし/アンタ/あんた/お前, 黄前先輩, 中川先輩, 真由先輩, 黒江先輩, 夏紀先輩, 泣/涙, Kansai finals, ojousama finals, 上手, 屈辱/プライド/悔し; early 久美子先輩/黄前先輩 in V08.
- Order: I read the draft first (it is the object of review), then the source. I never consulted baseline interpretations of the passages I checked.

**Findings/drafts seen.** The draft and its two companions only. I never opened `findings/` except to write this file, and opened no other draft.

**Probe material seen.** None. I never opened `coordinator/` or `probes_custody/`.

**Amendment A3 disclosure.** (a) I never listed, opened or used the runtime's shared session scratchpad or any of its subfolders. (b) I opened, read or ran no file there; in particular no `draw.py` and nothing in a `pd3` folder. My helpers (`show.py`, `find.py`, `near.py`, `count.py`, `uncited.py`) and read log are in `_scratch/REV-X-KANADE/`. One `ls` of the working plane's `_scratch/` displayed the names of other participants' folders; I opened none of them.

**Auto-loaded instructions observed.** Workspace `AGENTS.md` (layout and git rules); a user auto-memory index on unrelated topics; an environment git-status snapshot of an unrelated branch; a commit-attribution reminder; tool and skill listings. None supplied character content. I ran no git and used no web.

**Latent-knowledge statement.** I recognize the series and have general background familiarity with it and its adaptations. Its influence on where I looked cannot be excluded. No recalled detail is used as evidence; every finding below rests on a paragraph I displayed or on the draft's own text.

**Model/effort.** The runtime exposes the model identifier [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]. Effort: UNKNOWN (not exposed as a named setting).

## 2. Sampled scope

**Draft sections reviewed in full:** §1–§24. **Adversarial focus:** §3 thesis; §4; §5.1–5.6; all twelve KM cards; §8; §9.1–9.6; §11–§13; §15; §18–§21; §23.

**Source checks chosen by rule:**
1. Load-bearing or contested locators behind the thesis and KM cards (V08 middle school, stairwell and repair; V12 bench talk and gym; V14/S01, S06, S10, S12, S14, S15).
2. The one specialist-only locator carrying a KM-7 response (V11/S04/P0085-0086).
3. Absolute claims tested by counterexample search: never ごめん; 私 only, never アンタ/お前; no ojousama finals; no Kansai to seniors; the address timeline (黄前先輩, 久美子先輩, 中川先輩, 夏紀先輩, 黒江先輩, 真由先輩); no Kanade in V13; no Mayu- or Natsuki-focalized appraisal.
4. A name-search sample of uncited Kanade paragraphs. About 300 Kanade-name paragraphs are uncited; I opened about 20 windows among them.

**What this sample cannot show.**
- It does not verify the ~40 OCC rows marked "S" in draft §22, except OCC-052.
- It does not exhaust the uncited paragraphs.
- It does not attribute all 24 located 夏紀先輩 paragraphs in V08 (4 checked), all ~20 Kansai-marked paragraphs near Kanade in V11–V14 (about 6 checked), or every located ごめん and pronoun hit (unattributed ones listed in §4).
- It does not test Kanade references that use no name (e.g. ユーフォの後輩).

## 3. Rival readings

Key: KEPT = the draft records the rival; REJ = rejected with evidence; OMIT = silently omitted; PART = partly kept.

| # | Mechanism / attribution | Strongest rival the source supports | Draft | Evidence |
|---|---|---|---|---|
| RR-1 | V08 audition misses (KM-2; §21): (a) self-protection, her stated account; (b) sparing Natsuki | **(a2) Face: yield first to escape humiliation.** In the same speech Kanade gives a second, distinct reason: if her effort will be dismissed anyway and nobody wants her, yielding first spares her humiliation (屈辱的な思いをせずに済む, V08/S04/P1253). This differs from avoiding enmity (P1248). It ties the misses to the pride norm (プライド, V08/S04/P1045) and to the Y2 pre-emptive acceptance script (KM-6). Also unused: her immediate rebuttal of Natsuki's theory, 自意識過剰ですよ (P1228). | OMIT for (a2); KEPT for (b) and Kumiko's villain-role reading (P1261) | V08/S04/P1228, P1248, P1253 [B]; P1045 [B] |
| RR-2 | KM-6 kept separate from the V08 crisis ("a different threat") | One appraisal may run through both: pre-empt a rejection so as not to be seen rejected (P1253 → わかってましたから, V12/S03/P0464). The draft asserts separation without arbitrating. | OMIT | as RR-1; V12/S03/P0464 |
| RR-3 | KM-5: the parity claim | **Attachment-driven revision of her own earlier appraisal.** In April her private interior moves from "Mayu is better than me" to "compared with Kumiko? 上位互換": Mayu as a superset of Kumiko (V14/S01/P0019-0020). By results night it is near-parity (V14/S06/P0052). In public she claims parity, adds an office, service and cohesion tiebreak (V12/S03/P0582), and says a truly contest-driven director would not give Mayu the soli (ありえなくないですか, P0579). That last line is stronger than parity. Her own bias flag (V12/S04/P0447) fits this rival. A further rival: 上位互換 may be a fear-framed thought, not a settled ranking. | PART: the bias flag is kept; the April→summer shift and P0579 are not arbitrated. §3 says "upward-compatible replacement" while §20 says "her stated view is parity". | V14/S01/P0019-0020 [A]; V14/S06/P0052 [A]; V12/S03/P0579, P0582 [A]; V12/S04/P0447 [B] |
| RR-4 | KM-7: honest-competition norm owned from the V08 repair; V11/S04 = "condemns holding back" [A] | **Relay or strategic reading at V11.** At the pledge she voices the norm as Kumiko's: Kumiko gets terribly angry at holding back (すごく怒るんです, V11/S04/P0565), "that is her position" (という主張なようです, P0567). The reflection is Kumiko's inference (反省しているらしい, P0568 [C]). Own-voice condemnation first appears in summer, to Kumiko, out of Mayu's hearing (V12/S04/P0419). Own-voice endorsement of the merit rule as what "saved" her appears at V12/S04/P0443-0445. | OMIT (V11 coded as owned [A]) | V11/S04/P0560-0568; V12/S04/P0414-0419, P0443-0445 |
| RR-5 | KM-7 at Mayu's first withdrawal idea | The draft has her "pressing Mayu not to withdraw" (OCC-052). In source the push-back is Hazuki's (わけわからんで, V11/S04/P0092; P0094), followed by Kumiko's question (P0098). Kanade's only depicted line, P0086, affirms Mayu's candidacy *before* the idea is raised (P0087). Within P0087-0099 she does not react to the offer. | Wrong attribution (see §6 N-06) | V11/S04/P0083-0099 |
| RR-6 | KM-7 warrant: the result, "not doctrinal agreement" | **An affective layer.** Asked whether she never came to like Mayu, she answers いえ at once (V14/S10/P0072-0074). The source leaves open whether this denies the framing or affirms liking [G]. | OMIT | V14/S10/P0072-0074 |
| RR-7 | KM-8: aversion only to *knowing* Mayu, early only; the baseline's "avoidance" corrected | **Approach–avoidance including distance.** The same interior says she wants to keep as much distance as possible (できる限り距離を取りたい, V14/S01/P0013), beside 知りたくない. Proximity recoil follows at V14/S06/P0063. Strategic probing (day 0) and surveillance (summer) coexist with a wish for distance. | REJ (overcorrected): the draft rejects contact avoidance; P0013 supports it | V14/S01/P0013 [A]; V14/S06/P0063 [A] |
| RR-8 | KM-3: the polite frame holds; plain forms only inside disclosure | **Arousal, not disclosure, releases plain finals.** Plain sentence-finals also occur in accusation of Natsuki (周りは気にする, V08/S04/P1246), in advocacy for Mirei to Kumiko (美玲は正しいんだから, with ほかのやつら, V08/S03/P0894), and in assertion to Kumiko (ひとつもない, V12/S04/P0414). | OMIT (P1246 is misfiled as "disclosure") | as cited |
| RR-9 | KM-1 valid_from V08/S03/P0122-0123 ("non-recognition is wrong") | That passage is a clarifying reformulation of Mirei's question (seniority priority?). It states no value. The doctrine is first voiced at V08/S03/P0887-0894 and V08/S04/P0675. | OMIT (over-read) | V08/S03/P0120-0125 |
| RR-10 | V08 contempt for Natsuki: weak playing (V14/S01/P0014) vs seniority (V08/S04/P1244) | Multi-sourced in the draft (R-26) | KEPT | — |
| RR-11 | 「頑──」, the gold-day handshake, そのままで, professed dislike, 同族嫌悪, cohesion vs friction | — | KEPT (§21) | — |
| RR-12 | KM-12: whether the vice-presidency consoled | By her own same-period criterion, being asked means being valued for record and ability (満更でもない, V14/S06/P0020). A [D] partial-recognition reading is supportable. | KEPT as OPEN (slight over-abstention; optional O-9) | V14/S06/P0020-0022; V14/S12/P0043-0050 |

## 4. Counterexamples

Uncited or under-read occurrences that contradict or bound the draft's rules. "Status" uses W2/COMMON §3 dispositions. "Recovery" = source evidence the draft never cites. "Integration" = inside a range the draft cites but not used.

| ID | Locator (foc.) | Observation | Bounds / contradicts | Status |
|---|---|---|---|---|
| CX-01 | V11/S04/P0086-0099 (K) | Push-back against Mayu's withdrawal is Hazuki's (P0092, P0094) and Kumiko's (P0098). Kanade is silent within the window after P0087. | KM-7 response range; OCC-052; §23 sketch | MATERIAL_CORRECTION (integration) |
| CX-02 | V11/S04/P0565-0568 (K) | Norm voiced as Kumiko's, with jest; reflection is Kumiko's [C] | §4 developmental row "[A]"; KM-7; E2 | MATERIAL_CORRECTION of status (integration) |
| CX-03 | V08/S04/P1253 (K) | Second self-stated reason: yielding spares humiliation | §21 row 1; KM-2 arbitration; KM-6 transfer limit | RIVAL_INTERPRETATION (integration) |
| CX-04 | V08/S04/P1228 (K) | Immediate denial of Natsuki's theory | §21 evidence column (supports (a)) | ADDED_CONTEXT (integration) |
| CX-05 | V14/S01/P0013 (Ka) | Wish for maximal distance from Mayu | KM-8 "aversion wins only for personal knowledge"; R-03 | NEW_COUNTEREXAMPLE to the draft's correction (integration) |
| CX-06 | V14/S01/P0019-0020; V14/S06/P0052; V12/S03/P0579 | April superset appraisal, then summer parity; public claim stronger than parity | KM-5 adverse field; §20 "stated view is parity"; KM-1 and KM-5 disconfirmers | UNRESOLVED_CONFLICT (integration) |
| CX-07 | V08/S04/P1246; V08/S03/P0894; V12/S04/P0414 (K) | Plain finals in accusation, advocacy and assertion to seniors; rough やつら | KM-3; §3 "never changes form"; §12 near-miss 5; §13 "not morphological" | MATERIAL_CORRECTION (narrow; integration) |
| CX-08 | V08/S04/P1246, P1248, P1253 (K) | 中川先輩 and あなた alternate within the reckoning | §12 "あなた/貴方 replaces name-plus-先輩" | INCREASED_SPECIFICITY |
| CX-09 | V08/S02/P0468-0475 (K) | She attended Nationals at the Nagoya venue in person (名古屋の会場まで, P0470), bought the DVD and rewatched it. She says she wanted to play euphonium at Kitauji with these seniors. Epithets: 赤い眼鏡の先輩 (P0468), 銀色のユーフォニアムの先輩 (P0473). Kumiko supplies the name あすか (P0474). Kanade wished for Asuka's instruction (P0475). | §5.6 and §18 "on DVD"; §19 Asuka row; missing entry motive | MATERIAL_CORRECTION (integration: inside OCC-001) |
| CX-10 | V12/S03/P0570-0572 (K) | In Y2 she still calls Asuka あの赤眼鏡の先輩; Kumiko again supplies あすか先輩 | §16, §19 knowledge form | KNOWLEDGE_BOUNDARY (integration) |
| CX-11 | V10/S12/P1110-1111 (K) | Her self-assembled ensemble placed second in both votes and was not chosen; the clarinet quartet was. Her reaction is undepicted under name search; Reina's speculation only [C]. | §4 opportunity note ("never faced a fair personal non-selection" in Y1) | NEW_COUNTEREXAMPLE (bounding; recovery) |
| CX-12 | V11/S03/P1104-1105 (K) | Mock crying (泣き真似) with Kumiko, called a routine (お約束) by Kumiko | KM-6 recipient conditioning (mock tears as a Mayu device) | NEW_COUNTEREXAMPLE (recovery) |
| CX-13 | V14/S06/P0048 (Ka) | On her non-selection night she sets out to tease Kumiko (ちょっかいでも), assuming Kumiko feels as she does | KM-6 disconfirmer ("seeking comfort") left undefined; covert contact-seeking | INCREASED_SPECIFICITY (integration) |
| CX-14 | V12/S04/P0418 (K) | Stamping (地団太) in Y2 anger | §15 lists stamping as Y1 only | NEW_COUNTEREXAMPLE (minor; integration) |
| CX-15 | V08/S04/P1246 (K) | 存在自体が罪, with doubt of her ability, said face to face to Vice-President Natsuki | §8 "channels she never uses: … personal insult to an office-holder" | NEW_COUNTEREXAMPLE (integration) |
| CX-16 | V08/S03/P0120-0125 (K) | Clarifies Mirei's question; asserts no value | W1 and KM-1 valid_from; KM-11 "takes over meeting questions" as critique | MATERIAL_CORRECTION of status (integration) |
| CX-17 | V10/S10/P0036 (No) | Natsuki, retired, picks a café "that Kanade mentioned before" | §14 ordinary life; §9.3 and §19 Natsuki in Y1_WINTER; §1 list of non-Kumiko viewpoints | NEW_EVIDENCE (recovery; minor) |
| CX-18 | V09/S05/P0253 (K) | Kanade hands the crying Natsuki a pocket tissue | §9.3 care toward Natsuki | NEW_EVIDENCE (recovery; minor) |
| CX-19 | V14/S14/P0558 (K) | Identity claim: more adroit than Kumiko (久美子先輩より器用) | §5.4 | NEW_EVIDENCE (minor; recovery) |
| CX-20 | V12/S03/P0634-0636 (K) | Other second-years protest her Kansai non-selection | Context for her faction report (P0588) and peer standing | ADDED_CONTEXT (recovery; minor) |
| CX-21 | V12/S02/P0346 (K) | The ice cream is pushed on her; eating is not depicted in P0342-0349 | §14 "eating it was IMPOSED_CONDUCT" | INCREASED_SPECIFICITY (minor) |

**Absolute claims tested, no counterexample found** (counts are located paragraphs near Kanade mentions):
- **ごめん:** 16 located, 10 attributed. None is Kanade's; they belong to Kumiko, Mirei, Natsuki, Mayu, Ririka and Yume. Not displayed: V08/S03/P0655, P0657, P0831; V09/S04/P0021, P0031; V14/S12/P0006.
- **あたし/アンタ/お前/あんた:** 15 located, 9 attributed. They belong to Natsuki, Yuuko, Mayu, and Ririka as quoted by Shuuichi. Not displayed: V08/S02/P0683, P0690, P0703; V08/S04/P1205, P1239; V09/S04/P1424.
- **ですわ/わよ/のよ/わね:** 0 located.
- **黄前先輩 after V08/S03/P0697:** 3 located, all Mirei's.
- **久美子先輩 before P0697:** all four are Ririka's (V08/S03/P0384, P0406, P0411, P0421).
- **真由先輩 before V14/S10:** 6 located. All are first-years' (Kaho and others) or Kumiko's narration.
- **黒江先輩 after V14/S10/P0085:** none.
- **中川先輩 after V08/S04/P1281:** none.
- **First 夏紀先輩:** confirmed at V08/S04/P1281, inside a complaint.
- **Kansai with 久美子先輩:** 5 located. Ririka (2), Yayoi (1), Suzume (1), and Kanade's polite-frame impersonation of Natsuki (V09/S04/P0053).
- **V13:** the single hit is 奏法 (V13/S03/P0370). The no-V13-Kanade claim stands under name search.
- **Address switch:** P0697 precedes the forced-choice question at P0701, as the draft says.

## 5. Failure-mode findings

| Mode | Finding | Where | Severity |
|---|---|---|---|
| State collapse | §4 lists the honest-competition norm as owned "[A]" at V11/S04. Source shows relay through Kumiko at V11, then own voice from V12 (CX-02). §15 restricts stamping to Y1 (CX-14). The negative constraint "never apply self-limitation to second-year states" rests on an opportunity that never recurs: in Y2 she is never the stronger player against a well-liked senior. | §4, KM-2, KM-7, §15, §20 | Material (KM-7); minor (§15) |
| Caricature (politeness as the voice) | The draft guards well against Kansai, ojousama and sarcasm caricature. It over-polishes the register, though: "keigo … never changes form" and "hostility is lexical, not morphological" erase the plain-final, rough-lexis peaks (CX-07). "Plain" is used both for plain forms and for "unadorned". §3 and §13 call the handoff line "plain" although it is polite (もちろんです, V14/S15/P0088; narration 茶化す響きは微塵も, P0089). A simulator could realize it in plain form, against KM-3. | §3, KM-3, §12 NM-5, §13, §23 | Material |
| Over-hedging / over-abstention | Mostly well calibrated. Slight over-abstention on the vice-presidency's recognition value (RR-12). | §21 row 9 | Optional |
| Self-description as full account | The V08 motive is reduced to one self-report (P1248). Her second self-report (P1253, humiliation) is dropped (RR-1). | KM-2, §21 | Material |
| Others' perception as fact | KM-10: "Teasing juniors costs her (they fear her)" rests on Kumiko's hedged guess (ようだから…かもしれない, V12/S03/P0379) and adds an unattested causal link. KM-11: "Underestimates Kumiko's need to help" carries no label. §3: "From that she learned to expect that being right can still make her the person everyone resents" states an inferred causal link as fact. The reconciliation (R-25) itself classes the resentment as a forecast. | KM-10, KM-11, §3 | Material (§3, KM-10); minor (KM-11) |
| Omitted ordinary life | Small recoverable items: the café channel with retired Natsuki (CX-17), the tissue (CX-18). Live attendance at Nationals and the entry motive are omitted from personal history (CX-09). | §5.6, §9.3, §14 | Material (CX-09); minor (others) |
| Mechanisms lacking arbitration | **KM-5:** the April superset appraisal against the later parity claim (RR-3). **KM-2 vs KM-6:** shared pre-emption structure, separation asserted without arbitration (RR-2). **KM-8:** distance-seeking against strategic probing (RR-7). **KM-11:** "critique wins" contradicts its own recipient row (never to Taki's face); deference wins face to face. | KM-2, KM-5, KM-6, KM-8, KM-11 | Material (KM-5); minor (others) |
| Disconfirmers that are not real tests | **KM-1** ("preferring a weaker player for social reasons without acknowledging it"): her self-assessed parity is the contested judgement, so her own advocacy can never trigger it. **KM-5** tests one direction only (Kumiko privately above Mayu). The observed asymmetry runs the other way: privately Mayu above Kumiko in April, publicly parity later. **KM-10** ("repeated unhedged affection in low-stakes banter"): "unhedged" is undefined, and she repeatedly declares liking for Kumiko in banter (V11/S03/P1102; V12/S03/P1224). **KM-6** ("seeking comfort"): undefined for covert contact-seeking (CX-13). **KM-2** ("self-sabotage after V08"): there is no opportunity in Y2. | KM-1, KM-2, KM-5, KM-6, KM-10 | Material |
| Attribution | Hazuki's conduct is attributed to Kanade (CX-01). The KM-7 appraisal names the wrong injured party (P0419: insult to Kumiko, mockery of Kitauji, not "the stronger player"). | KM-7, §22 OCC-052, §23 | Material |

## 6. Name-and-reference check (handoff §15.6)

**Sampled scope.**
- Opening: §1–§3.
- Middle: §5.5–5.6, §7 (all KM cards), §8, §12–§13, §16.
- Every major relationship: §9.1–§9.6 and every row of §19.
- Exit state and conclusion: §18 (Y2_POST_NATIONALS to Y2_HANDOFF), §20–§23.

**Classified findings.**

| ID | Class | Location | Finding | Repair |
|---|---|---|---|---|
| N-01 | JUSTIFIED_ROLE_REFERENCE | §3 "a well-liked third-year" (Natsuki) | Seniority is Kanade's own stated ground (三年生だからです, V08/S04/P1244). Kanade herself credits Natsuki with 人望 (P1248). | Keep |
| N-02 | JUSTIFIED_ROLE_REFERENCE | §6, §11 "favouring a third-year" (Mayu) | Seniority is the point of her question (V12/S03/P0584) | Keep; optionally add "(Mayu)" |
| N-03 | SOURCE_REQUIRED_ANONYMITY | §5.6 middle-school rival | Unnamed in source (あの子, V08/S03/P0887-0891); correctly unnamed | Keep |
| N-04 | KNOWLEDGE_BOUNDARY_REQUIRED (partly met) | §5.6, §18 Y1_ENTRY, §19 Asuka row | The draft records only "silver-euphonium senior … from the DVD". Kanade's own forms are 赤い眼鏡の先輩 (V08/S02/P0468; still in Y2 at V12/S03/P0570) and 銀色のユーフォニアムの先輩 (P0473). Kumiko supplies the name (P0474; V12/S03/P0571). She saw the performance live as well as on DVD (P0470). | RX-08 |
| N-05 | KNOWLEDGE_BOUNDARY_REQUIRED (met) | §2, §17 Kumiko's VP verdict | Correctly locked. The draft also keeps her voiced suspicion (V14/S12/P0048). | Keep |
| N-06 | INCORRECT_IDENTITY_OR_ATTRIBUTION | KM-7 response range; §22 OCC-052 | "Presses Mayu not to withdraw (V11/S04/P0085-0086)": the push-back is Hazuki's (P0092, P0094); Kanade's P0086 precedes the withdrawal idea | RX-01 |
| N-07 | INCORRECT_IDENTITY_OR_ATTRIBUTION | KM-7 appraisal; §23 Mayu sketch | "Holding back insults the stronger player": P0419 names Kumiko (侮辱) and Kitauji (愚弄) as the injured parties | RX-03 |
| N-08 | INCORRECT_IDENTITY_OR_ATTRIBUTION (stance owner) | §4 developmental row; KM-7; §10 E2 | The V11 anti-holding-back norm is voiced as Kumiko's (V11/S04/P0565, P0567); "reflection" is Kumiko's inference (P0568) | RX-02 |
| N-09 | AMBIGUOUS_REFERENT | §5.5, §8 "a minimal apology under teasing pressure (P1279)" | The presser is Natsuki (V08/S04/P1277-1278). Unnamed, in passages that also feature Kumiko. | Name Natsuki |
| N-10 | AMBIGUOUS_REFERENT | §16 "Natsuki seeks her help, and help keeps flowing her way" | "her way" reads as either woman; the reconciliation says help flows Kanade → Natsuki | Rewrite with names |
| N-11 | — | §9, §19, §20–§23 | No UNNECESSARY_GENERICIZATION found. Taki, Ririka, Mirei, Satsuki, Motomu, Midori, Hazuki, Suzume and Kaho are named. "The juniors" and "the first-years" are justified group labels with names given. | — |

## 7. Required revisions and optional improvements

**Required.**
- **RX-01 (KM-7, OCC-052; N-06).** Remove "Presses Mayu not to withdraw (V11/S04/P0085-0086)" from KM-7 and from OCC-052's summary. Recode OCC-052 as follows: Kanade affirms Mayu's candidacy (P0086); at Mayu's first withdrawal idea (P0087) the push-back is Hazuki's (P0092, P0094) and Kumiko's (P0098); Kanade's reaction is not depicted within P0087-0099 (opportunity note). Drop OCC-052 from KM-7's supporting list.
- **RX-02 (KM-7 status; §4; E2; N-08).** Re-label the V11/S04/P0564-0568 development. Keep the conduct as [A] (pledge, handshake, 本気でいきましょう). Mark the norm as relayed through Kumiko at V11 (P0565, P0567). Mark the reflection as [C] (P0568). Date her own-voice ownership from V12/S04/P0419 and P0443-0445. Keep the relay or strategic reading as a rival.
- **RX-03 (KM-7 appraisal, recipient conditioning, §23; N-07).** Replace "insults the stronger player and the band" with "an insult to Kumiko and a mockery of Kitauji" (V12/S04/P0419). Condition the Mayu-withdrawal sketch by state and audience:
  - April–May: logistic reassurance, the norm relayed through Kumiko, and a pledge to Mayu (V11/S04/P0565-0567);
  - summer: condemnation voiced to Kumiko, out of Mayu's hearing (V12/S04/P0414-0419);
  - after the national audition: face-to-face interrogation (V14/S10/P0023-0062).
- **RX-04 (V08 motive; KM-2; §21; KM-6).** Split her self-account into:
  - (a1) avoiding enmity (P1248);
  - (a2) avoiding humiliation by yielding first (P1253).
  Add P1228 to the evidence for (a). Keep (b) sparing Natsuki and Kumiko's villain-role reading (P1261). Change KM-2's arbitration from "safety won" to "safety and face won". Either justify KM-6's "different threat" limit or record the shared pre-emption appraisal as a [D] rival.
- **RX-05 (KM-5, KM-1, §3, §20).** Record the April→summer appraisal shift as [A] interior: V14/S01/P0019-0020 → V14/S06/P0052. Add V12/S03/P0579 to KM-5's adverse evidence. Arbitrate the shift, or keep three rivals open [G]: re-appraisal; attachment-driven revision (consistent with P0447); a fear-framed thought. Make the disconfirmers real tests. KM-5 must test both directions. KM-1 must not depend on her self-assessed parity, e.g. "advocating a non-merit tiebreak while her own contemporaneous private appraisal ranks the rival higher".
- **RX-06 (KM-8; R-03).** Restore the contact-distance wish (V14/S01/P0013; V14/S06/P0063). Model it as approach–avoidance: personal distance and non-inquiry, coexisting with strategic probing and surveillance. Do not frame the baseline "avoidance" as simply wrong.
- **RX-07 (KM-3, §3, §12 NM-5, §13, §23).** State that the polite frame dominates and is restored within turns, but that plain finals, and occasionally rough lexis, surface at peak arousal in accusation, advocacy and assertion, not only in disclosure (V08/S04/P1246; V08/S03/P0894; V12/S04/P0414). State that あなた alternates with 中川先輩 rather than replacing it. Replace "plain" with "unadorned" or "unteasing" wherever it means delivery, especially for the handoff line (もちろんです, polite).
- **RX-08 (§5.6, §18, §19; N-04).** Record:
  - live attendance at Nationals plus repeated DVD viewing (V08/S02/P0470);
  - her stated entry motive [B], with its rival (flattery; Kumiko-focal) open;
  - her epithets for Asuka (P0468, P0473; V12/S03/P0570);
  - Kumiko supplying the name (P0474; V12/S03/P0571).
- **RX-09 (§4 opportunity note).** Replace "never faced a fair personal non-selection" with: "no personal seat non-selection in Y1; one fair group non-selection (V10/S12/P1110-1111) whose reaction is undepicted (evidence gap)".
- **RX-10 (KM-2, §20).** Keep "no post-V08 self-sabotage" as a [D] prediction. Ground it in her Y2 own-voice merit statements, and add an opportunity note: the V08 trigger never recurs in Y2.
- **RX-11 (W1, KM-1 valid_from, KM-11).** Recode V08/S03/P0122-0123 as a clarifying question [A], with any value inference marked [D]. Date the voiced doctrine from V08/S03/P0887-0894 (or V08/S04/P0675).
- **RX-12 (labels).** §3: mark the "learned to expect … resents" link [D] and phrase it as a forecast. KM-10: mark "juniors fear her" [C] (hedged) and drop or mark [E] the teasing→fear causal link. KM-11: mark "underestimates Kumiko's need to help" [D].
- **RX-13 (disconfirmers and recipient rows).** Operationalise "unhedged" (KM-10) and "seeking comfort" (KM-6; see V14/S06/P0048). Correct KM-6's recipient row: mock crying is a routine with Kumiko too (V11/S03/P1104-1105).
- **RX-14 (§8 "channels she never uses").** Drop or restrict "personal insult to an office-holder" in view of V08/S04/P1246 to Vice-President Natsuki. Convert the list into observations with opportunity notes. Only "Kansai surge in anger" and "plain tirade" had tested opportunities, and even "plain" needs RX-07's bound. "Physical aggression" is untested.
- **RX-15 (N-09, N-10).** Name Natsuki as the teaser at V08/S04/P1277-1279. Rewrite §16's "help keeps flowing her way" with names.

**Optional.**
- O-1: Add V10/S10/P0036 (café channel with retired Natsuki; Nozomi-focal) and V09/S05/P0253 (tissue) to §9.3, §14 and Y1_WINTER.
- O-2: Add V14/S10/P0073-0074 (immediate いえ) as an affective rival to the purely result-warranted concession [G].
- O-3: Add V14/S14/P0558 (more adroit than Kumiko) to §5.4.
- O-4: Extend §15 stamping to Y2 (V12/S04/P0418).
- O-5: KM-4: "denies that a switch is recent" → "says it has been a while and teases Kumiko for not noticing" (V14/S14/P0272).
- O-6: §14 ice cream: "imposed receipt"; eating not depicted (V12/S02/P0346).
- O-7: KM-11 arbitration conditioned by addressee (deference to Taki face to face).
- O-8: Note the second-years' protest on her behalf (V12/S03/P0634-0636) as context for P0588.
- O-9: KM-12: by her own V14/S06/P0020 criterion, being asked meets the condition for recognition [D]. Keep "whether it consoled" open.

**Limits of this review (could not be checked under A4).**
- Kanade's response to Mayu's first withdrawal idea after V11/S04/P0099.
- Her reaction to the V10 ensemble non-selection outside name-search hits.
- 20 of the 24 located 夏紀先輩 paragraphs in V08 (pre-P1281) were not attributed.
- About 14 Kansai-marked paragraphs near Kanade in V11–V14 were not attributed.
- All "S" rows in draft §22 except OCC-052, including the open V08/S03/P0768-0800 and the Midori attribution at V09/S04/P0062.
- References to Kanade without her name.

## 8. Verdict

**PASS_WITH_REQUIRED_REVISIONS.**

The draft is unusually careful about state boundaries, knowledge locks, address timing and the Kansai and ojousama caricatures. Every absolute voice claim I tested held: no ごめん, no アンタ/お前, no ojousama finals, no Kansai to seniors, and the address chronology.

It needs revision before acceptance for five reasons:
- **Misattributed conduct (RX-01).** One KM-7 response is Hazuki's.
- **Status error on a developmental claim (RX-02).** The V11 anti-holding-back norm is voiced as Kumiko's.
- **Omitted self-reported motive (RX-04).** The humiliation-avoidance reason at V08/S04/P1253 is dropped.
- **Unarbitrated rival appraisal at the core of KM-5 (RX-05).** April's 上位互換 conflicts with the later parity claim.
- **Overcorrections and over-polish.** KM-8 overcorrects (RX-06), the KM-3 register rule is over-polished (RX-07), and several disconfirmers cannot fail (RX-05, RX-13).

None requires new source reading beyond the ranges listed here, and none overturns the bounded Tier-A scope.
