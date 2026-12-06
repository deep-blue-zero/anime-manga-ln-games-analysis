---
title: "REV-F-KANADE — fidelity review of the Hisaishi Kanade character monograph draft v0.1"
artifact_id: REV-F-KANADE
artifact_type: macrp_fidelity_review
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "Reviewer A — fidelity (MACRP protocol §10.1; initiation §5.5.1 acceptance item 2; generic method §17)"
subjects: [Hisaishi Kanade]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
reviewed_artifact:
  path: "<working plane>/drafts/KANADE/HIBIKE_KANADE_CHARACTER_MONOGRAPH.md"
  sha256: 005ac52bf9f7a069c5c7ea93a3530f7ad18ba5439352e9d0dfa8ce15f6515c99
  companion_read: "drafts/KANADE/INT-KANADE_RECONCILIATION.md (sha256 bd0fd1ef97bb1601591b3968681ba9495028d098e74e1a4ac314c78b7f960172)"
  companion_hashed_not_opened: "drafts/KANADE/INT-KANADE_LEDGER_CHANGES.md (sha256 03717fa21e3defa07667a077ab6ade97bafcb66fb05c415470f18546042cb7dd)"
---

# REV-F-KANADE — fidelity review of the Kanade monograph draft v0.1

Conventions:
- Locators are `HIBIKE-VXX / SNN / P####`, shortened to `VXX/SNN/P####`. P numbers are section-local.
- Focalizer codes: K = Kumiko, Ka = Kanade, Ri = Ririka, Mi = Mirei, No = Nozomi.
- Review statuses (generic method §17): `PASS`, `PASS_WITH_BOUND`, `NEEDS_TARGETED_SOURCE_REVIEW`, `INSUFFICIENT_EVIDENCE`. Where a checked locator contradicts a claim, the status is `INSUFFICIENT_EVIDENCE` with the word **contradicted**.
- Japanese cues are kept under about 20 characters.
- This review checks fidelity only. It does not judge self-containment, completeness or simulation quality.

## 1. Receipt

**Role.**
- Participant REV-F-KANADE, Reviewer A (fidelity) for the Kanade monograph draft v0.1, run HIBIKE-MACRP-2026-12-A.
- I did not write the draft or any wave-1 record.

**Context separation.**
- I worked in my own subagent context. I received only the launch message: the packet list with hashes, the working plane and the rules.
- I received no diagnosis or conclusions from the principal. I observed no context compaction.

**Packets and hashes (all verified before work began).**

| File | SHA-256 | Match |
|---|---|---|
| packets/COMMON_PACKET_W2.md | 40eb9593…0c1 | yes |
| packets/COMMON_PACKET.md | 52dc497c…b31b | yes |
| packets/AMENDMENT_A3.md | f9b76c8a…f642 | yes |
| packets/AMENDMENT_A4.md | f4c38a14…4fb8 | yes |
| packets/REV-F-KANADE.md | a4838091…4b74082 | yes |
| drafts/KANADE/HIBIKE_KANADE_CHARACTER_MONOGRAPH.md | 005ac52b…5c99 | yes |

- I also read `packets/AMENDMENT_A1.md`, because the W2 header says it applies. No hash was supplied for it.
- I did not open AMENDMENT_A2 or any other participant's brief.

**Inputs actually inspected.**
- **Draft:** read in full.
- **Reconciliation record** (`INT-KANADE_RECONCILIATION.md`): read in full.
- **Ledger change set** (`INT-KANADE_LEDGER_CHANGES.md`): SHA-256 computed only. Not opened; not needed for the four tasks.
- **Governance (read-only):** MACRP protocol §7–§10, lines 289–448 of the file. I did not open the generic method §14–§19; the brief supplies the §17 status set.
- **Baseline (read-only):** `02 Sequential Readings/HIBIKE_V08_DEEP_READING.md`, lines 206–209, 356–359 and 412–415 only. These are the rows that errata E-01 to E-03 target, opened for the reconciliation spot-check. No other baseline file was opened.
- **Source (Amendment A4 windows).**
  - Each window is a located paragraph with at most about five paragraphs of context on each side.
  - Where two or more located paragraphs were close together, the windows merged. The longest merged window is 17 paragraphs (V08/S03/P0879-0895).
  - Counts below are distinct displayed paragraphs from my read log (`_scratch/REV-F-KANADE/readlog.tsv`).

| Volume (paragraphs) | Ranges displayed | Count / share |
|---|---|---|
| V08 (3,308) | S03 P0119-0125, P0164-0169, P0241-0251, P0689-0703, P0713-0717, P0755-0758, P0778-0785, P0823-0828, P0844-0848, P0879-0895, P0907-0911; S04 P0103-0105, P0315-0325, P0636-0641, P0675-0680, P0688-0691, P0955-0957, P0984-0987, P1041-1046, P1188-1190, P1192-1196, P1215-1217, P1225-1233, P1244-1253, P1266-1271, P1277-1282 | 174 ≈ 5.3% |
| V09 (3,213) | S02 P0251-0261; S03 P0072-0076; S04 P0053-0063, P0322-0332, P0905-0911, P1212-1218, P1423-1427, P1488-1493; S05 P0133-0140 | 71 ≈ 2.2% |
| V10 (2,366) | S05 P0001-0004, P0035-0038; S06 P0001, P0064-0070; S10 P0001-0002, P0031-0041; S12 P0759-0769, P0840-0850 | 51 ≈ 2.2% |
| V11 (3,495) | S02 P0436-0446, P0466-0476, P0806-0815; S03 P0244-0250, P0530-0534, P0664-0674, P1123-1128; S04 P0083-0092, P0562-0568, P0768-0775 | 86 ≈ 2.5% |
| V12 (3,315) | S02 P0144-0148, P0343-0349; S03 P0129-0139, P0376-0380, P0409-0413, P0461-0466, P0550-0560, P0564-0568, P0578-0588, P0977-0987, P1015-1021, P1222-1236; S04 P0417-0421, P0430-0436, P0438-0447, P0866-0869, P1093-1096, P1135-1138, P1213-1216 | 136 ≈ 4.1% |
| V14 (2,166) | S01 P0011-0020; S02 P0033-0037, P0094-0104; S06 P0002-0004, P0018-0022, P0030-0034, P0047-0053, P0056-0063, P0074-0080; S10 P0006-0009, P0029-0035, P0051-0055, P0060-0062, P0072-0087; S12 P0001-0003, P0042-0051; S13 P0075-0077, P0085-0087; S14 P0103-0113, P0269-0279, P0546-0552, P0559-0567; S15 P0066-0070, P0076-0079, P0084-0089 | 168 ≈ 7.8% |
| V13 | No paragraph read. One 13-character match snippet at V13/S03/P0370 was displayed to resolve a name hit; it is 奏法, not Kanade. | 0 |
| V01–V07 | none | 0 |

- Every volume is under the W2 bound of about 10%.

**Searches.** Grep-type searches displayed only locators, counts or short match snippets:
- Kanade name forms across V08–V14 (奏 excluding common compounds, and 久石). Output was locators and counts only.
- Quoted 黄前先輩 in V08.
- Quoted 夏紀先輩 in V08, with snippets of about 12 characters.
- Quoted 緑先輩 and 川島先輩 in V08–V14, with short snippets.
- Term-name checks in V08/S02/P0495-0545 and V08/S03/P0110-0135. Matched terms only; no text shown.
- Regex false positives (座奏, 奏法) were resolved by display. None of them entered the findings.

**Scratch and Amendment A3.**
- Helpers and logs are kept only in `_scratch/REV-F-KANADE/`: `show.py`, `cited.py`, `uncited.json`, `readlog.tsv`.
- **(a)** I never listed the runtime's shared session scratchpad or any of its subfolders.
- **(b)** I never opened, read or ran any file there. That includes any `draw.py` and anything in a `pd3` folder.
- I never opened another participant's `_scratch/` folder.

**Findings and drafts seen.**
- No file under `findings/`, apart from writing this one.
- No draft other than the Kanade draft and its reconciliation companion.

**Probe material seen.** None. I never opened `coordinator/` or `probes_custody/`.

**Auto-loaded instructions observed.**
- The workspace `AGENTS.md` (layout and Git-boundary rules).
- A user auto-memory index on unrelated topics.
- A Git-status snapshot of an unrelated branch.
- A commit-attribution reminder.
- Runtime tool and skill notices.
- None of these supplied character content. I ran no Git and used no web.

**Latent-knowledge statement.**
- I recognize the series and have general background familiarity with it and its adaptations.
- No recalled detail is used as evidence. Every judgment below rests on paragraphs I displayed, or is marked unchecked.
- Prior familiarity may have influenced where I looked. To limit this, my own sample (§4) was drawn by a mechanical rule.

**Observed model and effort settings.**
- The runtime reports the model identifier [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes].
- A numeric reasoning-effort value (40) appears in the runtime context. Its mapping to named effort levels is UNKNOWN.

## 2. Sampled scope

**What I checked.**
- **Occurrences.** About 55 of the draft's 89 occurrence IDs were checked at one or more load-bearing paragraphs. These are OCC-005, 006, 010, 011, 012, 016, 017, 019, 020, 024–026, 030, 031, 033, 035–038, 040, 044, 047–049, 052, 053, 055–058, 060–065, 067, 069, 071–083, 085, 088 and 089. "Checked" means the cue, speaker, focalizer, situation and chronology were inspected in the cited paragraph or its narrowest window. It does not mean the whole cited range was read.
- **Mechanisms.** All twelve (KM-1 to KM-12), each against the locators I could display.
- **States.** All nine §18 states, at their boundary locators where checkable.
- **Voice table.** Twelve of the sixteen §13 rows; §12 features sampled.
- **Other load-bearing claims.** §1–§6, §10–§11 and §14–§21.
- **Own sample.** Twelve uncited occurrences chosen by rule, plus one incidental (§4).
- **Reconciliation register.** Twenty-six rows spot-checked (§5).
- **Corpus boundary.** By name search: Kanade is named only in V08–V12 and V14. The single V13 hit is 奏法.

**What I did not check (limits; not to be read as verified).**
- **Corpus-wide and quantitative claims** rest on the wave-1 specialist concordance and inventories. I cannot verify them without reading most of Kanade's roughly 900 paragraphs, which A4 forbids. These are flagged under Task 1.
  - "≥91% polite to Kumiko".
  - "0 own-voice Kansai to seniors".
  - "私 only".
  - "No ですわ/わよ/のよ/わね anywhere".
  - "Never ごめん".
  - The §14 "specialist inventory (V08–V14)" items.
  - The gesture inventory.
- **Occurrences not opened:** OCC-001–004, 007–009, 013–015, 018, 021–023, 027–029, 032, 034, 039, 041–043, 045, 046, 050, 051, 054, 059, 066, 068, 070, 084, 086 and 087.
- **Paragraphs inside checked occurrences that I did not display.** These include:
  - V08/S02/P0466-0484 (arrival);
  - V08/S04/P1221, P1257-1263 and P1274-1276;
  - V11/S02/P0818-0832 (day-0 probing);
  - V12/S04/P0398-0399 (tailing);
  - V14/S01/P0001-0010 (including the P0004 dating);
  - V14/S06/P0082-0104 (motive probing; 私たち);
  - V14/S10/P0016-0028 and P0036-0050;
  - V14/S13/P0078-0081;
  - V14/S14/P0513-0545 and P0630-0641;
  - V14/S15/P0001-0065.
- Under A4, none of these windows was widened.

## 3. Rule-by-rule table

### 3.1 Mechanisms (§7)

| Rule | Locators checked (result) | Label check | Status | Bound or defect |
|---|---|---|---|---|
| KM-1 Ability rule | V08/S03/P0887-0894 ✓; V08/S04/P1246 ✓; V14/S01/P0016-0017 ✓; V14/S10/P0033 ✓; V12/S03/P0566 ✓ (stronger than drafted: three euphoniums at Kyoto 「おかしい」); P0582 ✓; P0584 ✓; V12/S04/P0431-0434 ✓, P0443 ✓; V14/S10/P0076-0077 ✓ | [A]/[B] correct. The Taki-favouritism item is correctly [D]. | PASS_WITH_BOUND | P1246 frames the weak-senior problem socially (周りは気にする), so it supports "seniors ought to outplay juniors" only as the social premise. The arbitration order stays CANDIDATE. Own sample V09/S04/P0327 shows post-repair seating deferring to seniority, outside selection (§4, item 5). |
| KM-2 Pre-emptive threat management | V08/S04/P1227-1231 ✓; P1244 ✓; P1248 ✓ (explicit denial and 敵を作りたくない); P1250 ✓; P1253 ✓; P1268 ✓; P0678 ✓ [C]; P0986 ✓ | Self-report [B] is kept apart from Natsuki's [C] theory (P1227) and Kumiko's [C] readings | PASS | P1263 ("not middle school") not displayed |
| KM-3 Addressee-indexed register | V08/S03/P0166-0168 ✓; V08/S04/P0677 ✓, P1194 ✓, P1196 ✓; V12/S04/P0419 ✓; V14/S10/P0035 ✓; V09/S03/P0073-0075 ✓ (Kansai with Ririka); V08/S04/P0638 ✓ (Kansai aside to Ririka in front of Kumiko) | OK | PASS_WITH_BOUND | (1) "Plain predicates surface **only** inside self-disclosure" is too strict. V08/S03/P0881 has a plain exclamatory aside (あーあ…理解できないなー) inside a sulky, non-disclosure complaint to Kumiko. P0894 adds the coarse ほかのやつら in heated disclosure (RF-06). (2) The hostile third-person reference あの人/この人 is missing (V08/S04/P0677, P1196; V12/S04/P0419, P0431, P0433). (3) Concordance figures not re-run by me. |
| KM-4 Self-timed address change | **Timing:** P0697 precedes P0701 ✓ (switch inside the proximity staging, not a permission question, P0690-0697); V08/S04/P1281 ✓; V11/S02/P0811 ✓; V11/S03/P0244-0248 ✓; V14/S10/P0085 ✓; V14/S14/P0271-0272 ✓. **Midori limit:** V09/S04/P0062 「緑先輩のほうがすごいですけどね」 is attributed to **Motomu** by P0063 (張り合っているのか、求が即座に反応する). | Kumiko's theory correctly [C] (V11/S03/P0249-0250) | Timing claims: PASS. Midori "alternation" limit and adverse (OCC-031): INSUFFICIENT_EVIDENCE, **contradicted** | Kanade's attested Midori address is 川島先輩 in Y1 (V08/S04/P1246; V09/S04/P1217) and 緑先輩 in Y2 (V11/S03/P0532, P0534; V12/S03/P0552; V14/S02/P0036). That is a one-way switch, with its scene unlocated. The "not a one-way ratchet" limit is unsupported (RF-01). |
| KM-5 Kumiko-protective advocacy | V14/S01/P0019-0020 ✓; V12/S03/P0582 ✓; V12/S04/P0436-0440 ✓, P0447 ✓; V14/S06/P0052 ✓; V12/S03/P1225-1235 ✓; V14/S10/P0061-0062 ✓; V14/S14/P0546-0552 ✓ | Mostly correct | PASS_WITH_BOUND | "Closes in for the photo before Mayu can be invited" (P1235) is Kumiko's construal of the sequence. Mark [C]/[D]. Tailing (V12/S04/P0398-0399) unchecked. |
| KM-6 Pre-emptive acceptance | V12/S03/P0411 ✓, P0464 ✓; V12/S04/P0868 ✓; V14/S06/P0031 ✓, P0034 ✓; V14/S10/P0007-0009 ✓; inhibitors V09/S04/P1490-1492 ✓ and V12/S04/P0419-0420 ✓; mock tears V14/S10/P0031 ✓; weak Y1 instance V08/S03/P0909 ✓ [C] | OK | PASS | "Kumiko looks away to spare her" (P0868) adds a motive the text does not state. The pride reading there is Kumiko's [C]. |
| KM-7 Honest competition; results-conditioned concession | V14/S10/P0072-0087 ✓ (warrant P0076-0077; ケジメ/儀式 P0081; handshake P0083-0084); V12/S04/P0419 ✓; V11/S04/P0562-0568 checked; V11/S04/P0083-0092 checked | — | PASS_WITH_BOUND | (1) At V11/S04/P0566 the condemnation of holding back is **Kumiko's**. Kanade relays it (という主張なようです, P0567), jokes about her V08 conduct (P0565) and pledges with a handshake (P0567-0568). 反省しているらしい is Kumiko's [C] (RF-05). (2) "Presses Mayu not to withdraw (V11/S04/P0085-0086)": there Kanade only affirms that Mayu is a candidate. The はぁ？ at P0088 is Hazuki's (P0089). Pressing is not shown in P0083-0092 (RF-04). |
| KM-8 Information policy and threat inversion | V14/S01/P0011 ✓, P0013 ✓; V11/S03/P1125-1128 ✓ | — | Information habit: PASS. The "knowledge, not contact" arbitration: INSUFFICIENT_EVIDENCE, **contradicted** | P0013 represents two wishes: not to know (知りたくない) and to keep distance (できる限り距離を取りたい). The draft's split ("aversion wins only for personal knowledge"; "not of contact", R-03) contradicts her represented interior. What the evidence shows is a dissociation between represented aversion and strategic conduct (RF-02). Day-0 probing (V11/S02/P0818-0832) is unchecked. |
| KM-9 Closeness on her own terms | V14/S06/P0063 ✓ (interior); initiations V08/S03/P0691 ✓, V12/S03/P1223 ✓, P1235 ✓, V14/S14/P0549 ✓; crisis clinging V08/S04/P1271 ✓; accepts the necklace V14/S15/P0066 ✓ | OK | PASS_WITH_BOUND | The Y1 "received" evidence (V08/S04/P0639) is ambiguous. The frown follows にんまりと持ち上がる口角, Ririka's smirk after ignoring Kanade's warning, not the hug as such. valid_from Y1 for the aversion half rests on this alone among checked items (RF-10). |
| KM-10 Teasing; disclosure–retraction; recognition breach | V08/S04/P1268-1271 ✓; V09/S04/P1425 ✓; V14/S14/P0565-0566 ✓; V14/S15/P0077-0079 ✓, P0088-0089 ✓; V14/S12/P0045 ✓; V12/S02/P0349 ✓; V12/S04/P1137 ✓; V12/S03/P1021 ✓ | OK | PASS | — |
| KM-11 Office critique; friction ethic | V12/S03/P1016-1018 ✓; V14/S14/P0550-0552 ✓, P0560 ✓; V09/S04/P0907-0910 ✓ (聡明な夏紀先輩 irony); V12/S03/P0557-0588 ✓ | OK | PASS_WITH_BOUND | "Never a personal insult to the office-holder" (KM-11 arbitration) and §8 "Channels she never uses: … a personal insult to an office-holder" are contradicted in Y1. To Vice-President Natsuki's face: 下手な先輩は、存在自体が罪ですよ and doubts about her ability (V08/S04/P1246; her office named at P1248). Before Taki she calls her この人 (P1196). Earlier: nothing to learn from あの人 (P0677) (RF-03). |
| KM-12 Office ambivalence | V14/S06/P0020-0022 ✓; V14/S12/P0043-0050 ✓; V14/S13/P0076 ✓, P0086 ✓; V14/S14/P0563 ✓ | Interior [A] at S06; Ririka focalizes S12 (P0001 ✓) | PASS | — |

### 3.2 State boundaries (§18) and chronology

| State | Checked | Status | Note |
|---|---|---|---|
| Y1_ENTRY | 黄前先輩 at V08/S03/P0245 (own sample) before the P0697 switch | PASS_WITH_BOUND | Arrival window P0466-0484 not displayed |
| Y1_DEFENDED | V08/S03/P0697 → V08/S04/P1254; P0986; P1244-1253 | PASS | — |
| Y1_REPAIRED | V08/S04/P1268-1281; V09/S04/P1425; V09/S05/P0134-0140 | PASS | — |
| Y1_WINTER | V10/S05/P0001-0004; V10/S12/P0759-0769 | PASS_WITH_BOUND | Thin, as stated. V10/S10/P0036 adds a datum (§4, item 6). |
| Y2_SPRING_THREAT | V11/S02/P0810-0813 (second-year, P0813); V14/S01/P0014 | PASS_WITH_BOUND | V14/S01 dating (P0004) not displayed. P0014 (当時三年生だった中川夏紀) is consistent with in-time Y2 interior. |
| Y2_DEMOTED | V12/S03/P0411; same day as V14/S06/P0022 ✓ | PASS | — |
| Y2_POST_NATIONALS | V14/S10/P0085-0087; V14/S14/P0270-0272 | PASS | — |
| Y2_VP | V14/S12/P0043-0050; V14/S13; V14/S14 | PASS | — |
| Y2_HANDOFF | V14/S15/P0085-0089 | PASS | "Equal eye level" (P0087) as parity is [D], correctly in §15 |

- **V11–V12 mainline vs V14.** The draft keeps them distinct. It treats V14/S01, S06 and S10 as same-period interior published later, and it forbids reading them as Kumiko's knowledge. No backport found. PASS.
- **V13.** There is no Kanade in V13; the only name-search hit is a false positive. PASS.
- **Retellings.** V12/S03/P0572 and V12/S04/P0355 are re-presentations and are not counted. The V14/S10 recollection (OCC-079) is counted once. OCC-063 and OCC-076 are cross-focalized and independent. PASS.

### 3.3 Voice-table rows (§13)

| Row | Status | Note |
|---|---|---|
| Kumiko, Y1_ENTRY (黄前先輩) | PASS | V08/S03/P0245 (own sample); sleeve tug at P0246 |
| Kumiko, from P0697 | PASS_WITH_BOUND | Plain aside at V08/S03/P0881 (RF-06). ≥91% not rechecked. |
| Kumiko, retired | PASS | V14/S14/P0546-0567; V14/S15/P0088 |
| Natsuki, Y1_DEFENDED | PASS_WITH_BOUND | Cue P1246 ✓. Add あの人/この人 (P0677, P1196). |
| Natsuki, Y1_REPAIRED onward | PASS_WITH_BOUND | V10/S12/P0768 ✓. "Mock threats": 「おん？ 表出る？」 (V09/S04/P0057) is Natsuki's Kansai line; Kanade answers 野蛮な解決方法 (P0058) (RF-07). |
| Mayu, Y2 threat/demoted | PASS | V11/S03/P0247 ✓; V14/S10/P0035 ✓; elliptic polite question V14/S06/P0078 ✓ |
| Mayu, from V14/S10/P0085 | PASS | V14/S14/P0270 真由先輩 ✓ |
| Ririka | PASS | V09/S03/P0075 ✓; V14/S06/P0031-0034 ✓ |
| Midori | INSUFFICIENT_EVIDENCE, **contradicted** | See KM-4 (RF-01) |
| Taki | PASS_WITH_BOUND | V08/S04/P1196 is direct to Taki ✓. V12/S03/P0557 (私は滝先生が悪いと思います) is said to Kumiko, not to Taki (RF-08). |
| Juniors | PASS_WITH_BOUND | V12/S02/P0146 ✓ (釜屋さん). P0379 is Kumiko's hedged guess (ようだ…かもしれない), correctly [C]. |
| Other seniors | PASS | V08/S04/P0690 ✓. Honorific keigo to Hazuki, Riko and Gotou at V08/S04/P0321-0324 (own sample). |
| Mirei, Satsuki, Motomu, Yume | not checked | — |

### 3.4 Other load-bearing claims

| Claim | Status | Note |
|---|---|---|
| §1 focalization profile (five Ka sections; Ri at V14/S12) | PASS_WITH_BOUND | V10/S05, V14/S01, S06, S10 and S15 show Kanade interior in my windows; V14/S12/P0001 is Ririka's. Add: Natsuki mentions Kanade in a Nozomi-focalized section (V10/S10/P0036). |
| "No Mayu- or Natsuki-focalized appraisal of Kanade" | PASS_WITH_BOUND | By name search. Kanade is named only in the listed sections; V10/S06 (座奏) and V13 (奏法) are false positives. Unnamed references cannot be excluded. |
| §2 backport rules | PASS_WITH_BOUND | Every identifiable quoted 夏紀先輩 in V08 before P1281 is Kumiko's or Hazuki's (S03/P0757; S04/P0104, P0985, P1189, P1216, P1232). V08/S04/P0956 is unattributed in my window. |
| §2 knowledge locks | PASS | Kanade is absent from V14/S13/P0075-0087 |
| §3 thesis | PASS_WITH_BOUND | "From that she learned to expect that being right can still make her the person everyone resents" is an inference linking the middle-school story to the P1248 forecast. Label it [D] (RF-12). |
| §4 stable and developmental tables | PASS_WITH_BOUND | Row "Self-limitation → honest-competition norm" cites V11/S04/P0564-0568 as "condemns holding back": re-attribute (RF-05). The "Closeness" row: see KM-9. |
| §5 wants, fears, pride norm, identity, personal history | PASS | W1–W3 cues ✓; P1045 ✓; P0887-0891 ✓ (practised only in club hours, P0887); V10/S05/P0001-0004 ✓; V12/S04/P0435-0436 ✓ (self-ascription prompted by Kumiko) |
| §6 attention and perception | PASS_WITH_BOUND | Checked: P0016, P0052, P0075, P1230, P0441. V08/S03/P0879 ✓ (expected Kumiko to smooth things over, なあなあに処理). |
| §10 E1–E7 | PASS_WITH_BOUND | E3's 「相手に合わせる必要なんて」 (V08/S03/P0883) is said **to Kumiko about Mirei**, not to Mirei (RF-11). E2, E4, E5, E6 and E7 ✓. |
| §11 blind spots | PASS | P0678 [C], P0986, P1230 vs P0441, P0063 ✓ |
| §12 voice features | PASS_WITH_BOUND | Own sample confirms これはこれは (V11/S02/P0442), あらあら (V14/S14/P0107) and 可愛い後輩 (V14/S12/P0050; V14/S14/P0104). "Thanks … often followed by a probe" is bounded by V12/S03/P0137 (followed by a polite decline). |
| §14 preferences | PASS_WITH_BOUND | Drink-bar ✓ (V14/S12/P0002, Ririka's narration). Tanning ✓ (V14/S14/P0279). Party food ✓ (own sample V14/S02/P0097-0099). Crowds: see RF-09. Ice cream: P0346 shows the ice cream pushed on her; eating is not shown in my window. The tropézienne is not named in P0035 itself. |
| §15 nonverbal | PASS | V08/S03/P0886, P0892-0893 ✓; temple V08/S04/P1042, V14/S06/P0053 ✓; snort V14/S10/P0075 ✓; curtsy V11/S02/P0814 ✓ |
| §16 musical behaviour | PASS_WITH_BOUND | Rank ✓; non-selections ✓. Kyoto A is corroborated by V11/S04/P0769. V10/S12/P0622 unchecked. |
| §17 authority | PASS | S12/S13 rationale split ✓ |
| §20 negative constraints | PASS_WITH_BOUND | Consistent, except the "never … insult to an office-holder" family (RF-03) |
| §21 uncertainties | PASS_WITH_BOUND | Lean (a) for 頑── is supported: the reformulation 己の決めた道を貫き通す方 (V14/S10/P0053) paraphrases a 頑固-type word. Handshake hearsay ✓ (らしい, P1215); Ririka's attributed remark is the interpretation, and the handshake report itself is unattributed. Midori row: remove (RF-01). |
| Epistemic separation | PASS_WITH_BOUND | Generally rigorous. Lapses: P1235 construal; P0868 "to spare her"; V11/S04/P0568 reflection [C] presented as development. |
| Cues ≤ ~20 characters | PASS | Automated check: no Japanese run in the draft exceeds 18 characters |

**Task 1, boundary and selection.**
- Every checked locator lies inside V08–V12 and V14.
- Most resolve to the cited content. Defects are listed under RF-01, 04, 05, 07, 08, 09, 11.
- Claims whose verification needs a reread are the concordance and inventory claims listed in §2. They are corpus-wide negatives and percentages over Kanade's whole distribution. They are acceptable only as attributed to the wave-1 specialist concordance, not as reviewer-verified.

## 4. Own-sample results

**Rule.**
- Compute all Kanade name hits in V08–V14. Exclude paragraphs within five of any locator cited by the monograph or the reconciliation record.
- Per volume, take the uncited hits at the 25th and 75th percentile positions of the hit list: 12 items.
- Read each under A4. One incidental item found during the R-14 check is added as item 3.
- The sample spans ordinary life and two decisive-adjacent scenes. Decisive scenes are almost all already cited.

| # | Locator (foc.) | State, situation | Prediction tested | Result |
|---|---|---|---|---|
| 1 | V08/S03/P0245-0251 (K) | Y1_ENTRY; basic practice | §13 黄前先輩 before P0697; §16 legato; pride norm (asks seniors, not juniors) | **Consistent.** 黄前先輩 with a sleeve tug. She asks Kumiko about a slur that will not go smooth and notes the advice in her score. That is a new [B] support for the legato item (V08/S04/P0600 [C]). Kumiko: she is good at relying on others [C]. |
| 2 | V08/S04/P0320-0324 (K) | Y1; ordinary banter | KM-3 polite to all seniors | **Consistent.** Honorific questions to Hazuki, Riko and Gotou (なさって, おっしゃって), with a light tease. |
| 3 | V08/S03/P0823-0824 (K) | Y1; Mirei scene (incidental) | KM-10: contradiction draws displeasure or counter-analysis | **Consistent (bounded).** She frowns when Kumiko rebuts her rant; reaction only. |
| 4 | V09/S02/P0256-0260 (K) | Y1 summer; bus | KM-3; §6 institutional attention | **Consistent.** Polite analytic remarks on teachers' circumstances and the Kansai field. |
| 5 | V09/S04/P0327 (K) | Y1 camp, after the repair; seating | KM-1 (ability-led placement) | **Bounded.** Kanade and Natsuki settled the seating so that Natsuki sits beside Kumiko, although Kanade is the better player. Kumiko guesses this is seniority-related 遠慮 [C]. It is outside the selection domain the draft limits KM-1 to. It also shows seniority accommodation persisting after the repair. |
| 6 | V10/S10/P0036 (No) | Y1 winter; Natsuki and Nozomi | §19 continued tie with the retired Natsuki | **Consistent (hearsay).** Natsuki picks a café "Kanade mentioned before". This is a new ordinary-life datum (a café with galettes) and evidence of their post-retirement contact. |
| 7 | V10/S12/P0845 (K) | Y1 winter | §16 ensemble design | **Consistent (weak test).** She is rehearsing her ensemble elsewhere. |
| 8 | V11/S02/P0438-0442 (K) | Y2 April; first-years visiting | §12 set phrases; KM-3 | **Consistent.** Elliptic polite question; これはこれは; invites them to continue. |
| 9 | V11/S03/P0669 (K) | Y2 spring | [C] perception of strategic teasing | **Consistent.** Kumiko would suspect Kanade of mischief by design (確信犯). |
| 10 | V12/S03/P0132-0139 (K) | Y2 camp, before results | KM-4 and KM-8 distance; §13 Mayu row; §12 thanks | **Consistent / bounded.** Polite deflection of Mayu's request that Kanade teach her; she says she has nothing to teach Mayu. ありがとうございます is followed by a decline, not a probe. The narration says the relationship is not deepening. |
| 11 | V12/S03/P0982 (K) | Y2; Kumiko with Taki | KM-11: critique never to Taki's face | **Consistent.** Kumiko used "Kanade and the others" as her excuse before Taki. Knowledge note: Kanade's critique reached Taki only through Kumiko. |
| 12 | V14/S02/P0097-0099 (Mi) | Y2; party | §14 stylish party food; self-praise | **Consistent.** Her cream-cheese takoyaki with honey is praised; smug でしょうね; banana with cream cheese. |
| 13 | V14/S14/P0104-0108 (K) | Y2_VP; trip planning | §12 self-praise bit and あらあら; teasing Ririka | **Consistent.** |

- No sampled occurrence contradicts a mechanism.
- Two are bounding: item 5 (seniority accommodation outside selection) and item 10 (the thanks-then-probe pattern).
- The address-form searches run for RF-01 found Kanade's Y2 緑先輩 uses at V11/S03/P0532 and P0534 and V12/S03/P0552. These are inside cited ranges, but the draft did not register the address. They contradict the KM-4 Midori limit.

## 5. Reconciliation spot-check

| Row | Source check | Disposition supported? |
|---|---|---|
| R-02 | V14/S01/P0014 (Natsuki was a third-year last year); V11/S02/P0813 (二年生の久石奏) | **Yes.** The correction of "third-year" holds. P0004 dating not displayed. |
| R-03 | V14/S01/P0013 | **Partly.** NEW_COUNTEREXAMPLE to blanket avoidance holds. "Not of contact" is contradicted by できる限り距離を取りたい (RF-02). |
| R-04 | V08/S03/P0690-0703 | **Yes.** |
| R-05 | V09/S04/P0062-0063; V08/S04/P1246; V09/S04/P1217; V11/S03/P0532 | **No.** P0062 is Motomu's. The "Midori alternates" NEW_COUNTEREXAMPLE should be withdrawn (RF-01). |
| R-06 | V11/S02/P0811 | **Yes.** |
| R-07 | V08/S04/P1194, P1196, P1246, P1253; V12/S04/P0419, P0447 | **Yes, with bound** (V08/S03/P0881; RF-06) |
| R-08 | V08/S04/P0690-0691 | **Yes.** |
| R-10 | V08/S03/P0716; V10/S12/P0768-0769; V11/S03/P1125-1127 | **Yes.** |
| R-11 | V11/S04/P0773 | **Yes.** |
| R-13 | V08/S03/P0122-0123; term-name check of V08/S02/P0495-0545 (no hits) | **Yes.** |
| R-14 / E-03 | V08/S03/P0779-0784; P0823-0827; baseline V08 reading line 414 | **Needs adjustment.** The "likes Mirei better" line is at P0780 and the offer to side with her at P0784; both are now verified. But the baseline range P0810-0848 contains Kumiko's intervention (P0825-0827) and Kanade's reaction to it (P0823-0824). E-03 should add P0779-0784 for the cited sentence, not replace the baseline range wholesale (RF-13). |
| R-15 | V12/S04/P0440 | **Yes.** |
| R-17 | V12/S03/P0566 | **Yes.** |
| R-18 | V12/S03/P0582; V14/S06/P0052 | **Yes.** |
| R-19 | V12/S03/P0584 | **Yes.** |
| R-20 | V12/S03/P1016-1018 | **Yes.** |
| R-22 | V08/S03/P0908-0909 | **Yes.** 慰めは is Kumiko's supplied word [C]. |
| R-23 | V09/S04/P1490-1492 | **Yes.** |
| R-24 | V08/S04/P1227, P1248 | **Yes.** Keep both readings. |
| R-25 | V08/S03/P0887-0891; V08/S04/P1248 | **Yes.** |
| R-27 | V08/S04/P1045; V09/S05/P0134-0140 | **Yes.** |
| R-28 | V10/S12/P0760-0762 | **Yes.** |
| R-30 | V14/S06/P0063; V08/S04/P0639 | **Partly.** The Y1 valid_from rests on an ambiguous frown (RF-10). |
| R-34 | V14/S12/P0043, P0048; V14/S06/P0020-0022 | **Yes** (OPEN) |
| R-37 | V14/S10/P0076-0077 | **Yes.** |
| R-39 | V14/S10/P0053 | **Yes.** The reformulation supports the lean. |
| R-40 | V12/S04/P1215 | **Yes** (OPEN). Ririka voices the interpretation; the handshake report itself is unattributed らしい. |

- 26 rows checked: 20 supported, 4 supported with a bound or partly, 1 needing adjustment (R-14) and 1 not supported (R-05).

## 6. Required revisions and optional improvements

### 6.1 Required (fidelity)

- **RF-01 (material). Midori address misattribution.**
  - V09/S04/P0062 is Motomu's line (P0063).
  - Remove the Midori "alternation" from:
    - KM-4 limits and adverse (OCC-031 as Midori evidence);
    - §13 Midori row and its near-miss;
    - §21 Midori row;
    - the §24 open item;
    - the OCC-031 situation text;
    - reconciliation R-05 and D-10.
  - Replace with: 川島先輩 in Y1 (V08/S04/P1246; V09/S04/P1217), then 緑先輩 in Y2 (V11/S03/P0532, P0534; V12/S03/P0552; V14/S02/P0036). This is a one-way switch with its scene unlocated (gap).
  - Restate KM-4's gate count as recognition-gated in 2 of 4 senior cases, with Midori's timing unknown.
- **RF-02 (material). KM-8 arbitration and R-03.**
  - V14/S01/P0013 represents both not wanting to know Mayu and wanting distance (できる限り距離を取りたい).
  - Replace "aversion wins only for personal knowledge … not contact" with: "represented aversion (knowing and proximity) coexists with strategic probing and surveillance; conduct does not follow the represented wish".
  - Revise the §22 claim row "Avoidance = of personal knowledge of Mayu" to match.
- **RF-03 (material). "Never a personal insult to an office-holder."**
  - This appears in KM-11 arbitration, in §8 as an "evidence-backed limitation", and implicitly in §20.
  - It is contradicted by V08/S04/P1246 (to Vice-President Natsuki: a weak senior's existence is a sin; doubts her ability), P1196 (この人 before Taki) and P0677 (あの人).
  - Restrict the claim to the post-repair period, and to critique of officers' conduct of office toward Kumiko, Natsuki after the repair, and Taki. Remove it from the "never" list.
- **RF-04. KM-7 support "Presses Mayu not to withdraw (V11/S04/P0085-0086)".**
  - In P0083-0092 Kanade only affirms that Mayu is a candidate (P0086). The はぁ？ at P0088 is Hazuki's (P0089).
  - Mark OCC-052 NEEDS_TARGETED_SOURCE_REVIEW (P0093-0099 unread), or drop it from KM-7 support until checked.
- **RF-05. V11/S04/P0564-0568 attribution.**
  - The condemnation of holding back is Kumiko's (P0566). Kanade relays it (P0567), jokes about her own V08 conduct (P0565) and pledges with a handshake (P0567-0568). The reflection is Kumiko's [C] (P0568).
  - Correct KM-7's response range and the §4 developmental row. Kanade's first voiced condemnation in the checked evidence is V12/S04/P0419.
- **RF-06. KM-3, §12 near-miss 5, R-07: "only inside self-disclosure".**
  - Change "only" to "mainly".
  - Add the plain exclamatory aside inside a polite complaint (V08/S03/P0881).
  - Add the coarse plain outburst in heated disclosure (V08/S03/P0894, ほかのやつら).
- **RF-07. "Mock threat 表出る (V09/S04/P0057)".**
  - This is Natsuki's Kansai line; Kanade replies at P0058.
  - Correct OCC-031. Remove "mock threats" from Kanade's moves in the §13 Natsuki row unless a Kanade instance is cited.
- **RF-08. §13 Taki row: "2 direct segments" cites V12/S03/P0557.**
  - P0557 is said to Kumiko about Taki.
  - Replace it with a direct-to-Taki locator, or state "1 checked direct segment (V08/S04/P1196)".
- **RF-09. §14 "Crowds: REPEATED_VOLUNTARY_CHOICE (avoids)".**
  - V14/S06/P0049-0050 shows an aimless walk away from the plaza. The distance she keeps is from the insects at the lamps (そこからできるだけ距離を取り).
  - Downgrade to SITUATIONAL_CHOICE. Rest the repeat on V14/S15/P0034-0035 only after it is checked.
- **RF-10. KM-9 and §4, Y1 "being closed upon is unwelcome" (V08/S04/P0639).**
  - The frown is narrated against Ririka's smirk after the arm hug and her ignoring Kanade's warning.
  - Mark this Y1 support [D]/ambiguous, and keep the interior basis at V14/S06/P0063.
- **RF-11. §10 E3 and §21 row.**
  - 「相手に合わせる必要なんて」 (V08/S03/P0883) is said to Kumiko about Mirei.
  - Change "To Mirei" to "About Mirei, to Kumiko"; likewise "the same stance to Mirei" in §21.
- **RF-12. §3 thesis causal sentence.**
  - Label as [D] the link from the middle-school displacement to "being right can still make her resented" (V08/S04/P1248 is a forecast).
- **RF-13. Reconciliation E-03 / R-14.**
  - The cited sentence is verified at V08/S03/P0779-0784.
  - Do not replace the baseline P0810-0848 wholesale: it contains Kumiko's intervention (P0825-0827).
  - Add the precise locator; keep the remainder OPEN until P0810-0822 is checked.

### 6.2 Optional improvements

- **Hostile third-person reference.** Add あの人/この人 to the voice model: Natsuki (V08/S04/P0677, P1196) and Mayu (V12/S04/P0419, P0431, P0433).
- **§16 and V08/S03/P0249-0251.** Add Kanade's own report of slur difficulty [B], and Kumiko's "good at relying on others" [C], under pedagogy received.
- **§14, §19 and V10/S10/P0036.** Café recommendation to the retired Natsuki (hearsay, Nozomi-focalized). Add Nozomi to the §1 list of other focalizers.
- **KM-1 / KM-2 transfer note.** Post-repair seniority-deferring seating (V09/S04/P0327 [C]).
- **KM-5 appraisal.** The jellyfish characterization of Mayu, borrowed from Midori (V12/S03/P0550-0552).
- **Stronger KM-1 adverse item.** At V12/S03/P0566 she calls the three-euphonium Kyoto line-up, in which she herself made A, 「おかしい」.
- **KM-7 cue.** Add 完敗です (V14/S10/P0077).
- **§21 handshake row.** Add a third reading: onlookers saw a handshake whose words they did not hear (V12/S04/P1215 vs V14/S10/P0083-0084).
- **KM-6.** Drop "to spare her" (V12/S04/P0868) or label it [D].
- **§14 ice-cream row.** Record that the ice cream was pushed on her; whether she ate it is not shown in P0343-0349.

## 7. Verdict (fidelity property only)

**PASS_WITH_REQUIRED_REVISIONS.**

**Reasons.**
- **Boundary and chronology are sound.** Every checked locator lies in V08–V12 or V14. V13 and V01–V07 are correctly excluded. V14 in-time interiors are separated from Kumiko's knowledge, re-presentations are not double-counted, and cue lengths comply.
- **The core is faithful.** In my windows, the mechanisms that carry the model rest on correctly located, correctly labelled source:
  - the ability rule and its middle-school origin;
  - the V08 self-limitation, its stated motive and the repair;
  - pre-emptive acceptance;
  - the parity-plus-office advocacy with self-flagged bias;
  - the results-warranted concession;
  - the recognition breach;
  - office ambivalence.
- **The draft's own major corrections hold up in source:**
  - the 久美子先輩 timing;
  - the V14/S01 second-year dating;
  - the two-euphonium object;
  - the 5 mm fringe;
  - the P0440 locator and speaker;
  - the S03 locus of the selection question.
- **The own sample (12 plus 1) contradicts nothing.** Two items bound existing rules.
- **Required revisions remain, none of them architectural.**
  - A misattributed line (V09/S04/P0062) generates a false counterexample. It has propagated into a mechanism limit, the voice table, the uncertainty register and the reconciliation register (RF-01).
  - One arbitration claim contradicts Kanade's represented interior (RF-02).
  - One "never" claim is contradicted by a decisive V08 scene (RF-03).
  - Several supports are misattributed or do not resolve to the cited content (RF-04, 05, 07, 08, 09, 11).
  - Each correction is local and does not overturn a mechanism's core.
- **Limit on this verdict.** It covers only the sampled scope in §2. The corpus-wide concordance and inventory claims were not verified and should remain attributed to the wave-1 specialists.
