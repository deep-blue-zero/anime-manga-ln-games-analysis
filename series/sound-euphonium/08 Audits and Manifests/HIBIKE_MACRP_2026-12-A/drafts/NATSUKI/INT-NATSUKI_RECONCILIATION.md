---
title: "INT-NATSUKI reconciliation record — Nakagawa Natsuki (中川夏紀)"
artifact_id: INT-NATSUKI-RECONCILIATION
artifact_type: macrp_reconciliation_record
run_id: HIBIKE-MACRP-2026-12-A
participant: INT-NATSUKI
role: integration author (reviser), wave 2
series: HIBIKE
character: Nakagawa Natsuki
character_japanese: 中川夏紀
created: 2026-12-06
updated: 2026-12-06
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# INT-NATSUKI reconciliation record — Nakagawa Natsuki (中川夏紀)

Companion files, both drafts in the same folder:
- `HIBIKE_NATSUKI_CHARACTER_MONOGRAPH.md` (the draft monograph);
- `INT-NATSUKI_LEDGER_CHANGES.md` (proposed ledger changes).

**Conventions.**
- Locators use `HIBIKE-VXX / SNN / P####`. In tables they are shortened to `VXX/SNN/P####`.
- Epistemic labels follow the scheme defined in monograph §1:
  - [A] direct observation;
  - [B] another focalizer's perception of her;
  - [C] her own self-explanation;
  - [D] pattern inference;
  - [E] interpretive inference;
  - [F] paratext;
  - [G] open.
- "Verified" means I opened the source window myself during this pass. "Specialist-inspected" means the finder's Receipt says it inspected the occurrence and I did not re-open it.

## 1. Receipt (W2 §5)

**Role.** Participant INT-NATSUKI, run HIBIKE-MACRP-2026-12-A, wave 2. I am the integration author (reviser) for Nakagawa Natsuki. I am not a reviewer and I have not seen any validation probe.

**Context separation.**
- I worked in my own context from the two packets.
- I did not receive or open any other wave-2 draft. A directory listing shows that a sibling folder `drafts/MAYU/` exists; I did not open it.
- A directory listing of the working plane showed the names `coordinator/`, `probes_custody/`, `logs/` and `tools/`. I opened none of them.
- **Read-log contamination.** Before Amendment A3 I kept a helper script and a read-log in the runtime's session scratchpad. That folder turned out to be shared with concurrent participants. Ranges I never requested (V09 S02/S04/S05 and V10 S11) appeared in my log, written by another process. I saw only those log lines (volume, section, range), never the text behind them. I then started a separate log. The ranges below are mine alone. My log now lives at `_scratch/INT-NATSUKI/readlog_INT-NATSUKI.tsv`, rebuilt from my own records without reopening the shared folder.
- No web access. No git.

**Amendment A3 disclosure** (scratch-space exposure).
- (a) **Did I list the shared scratchpad or its subfolders? No.**
  - I never ran a directory listing on the shared scratchpad or any subfolder of it.
  - I did run a create-if-absent `mkdir -p` on it, and I ran `cat`/`awk`/`sed` on specific files in it.
  - My `ls` commands listed only the working-plane `text/` and `drafts/` folders.
  - To answer accurately, I checked this against the runtime's record of my own tool calls, read only for this purpose.
- (b) **Did I open, read or run files there that I did not create?**
  - Every file I touched there was one I created:
    - `rd.py` — helper; I wrote it, then ran it;
    - `readlog.tsv` — my script created it on its first run; I read it with `cat`/`awk`;
    - `rd_nat.py` — my copy of `rd.py` with its own log path;
    - `readlog_natsuki.tsv` — its log.
  - **Disclosure:** `readlog.tsv` later contained lines appended by another process, and I read those lines (ranges only).
  - Because the folder was shared, I cannot rule out that another process modified `rd.py` between my writing it and later runs. Its outputs kept the expected format, and they matched the paragraph windows I asked for.
  - **I never saw, opened, read or ran any file named `draw.py`, or anything in a folder named `pd3`.**
  - After A3 arrived I stopped using the shared scratchpad. My only later scratch file is the read-log above, in `_scratch/INT-NATSUKI/`. I opened no other participant's folder there.

**Packets and governance read.**
- `packets/COMMON_PACKET_W2.md`; `packets/COMMON_PACKET.md` §2–§3; `packets/AMENDMENT_A1.md`; `packets/INT-NATSUKI.md`.
- Two amendments, each delivered mid-task by the coordinator. I verified both SHA-256 values before reading:
  - `packets/AMENDMENT_A2.md` (SHA-256 72f2706a…3118);
  - `packets/AMENDMENT_A3.md` (SHA-256 f9b76c8a…f642).
- `governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md` §5.5.1.
- `governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md` §15.6.
- `governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md` §7–§10.

**Baseline read** (read-only; all paths relative to `series/sound-euphonium/`).
- `00 Frameworks and Methods/HIBIKE_CHARACTER_MODELING_METHOD.md`, read in full (§10 format, §11 tiers, §15 anti-patterns).
- `03 Longitudinal Ledgers/`: all six ledgers, Natsuki-bearing sections only.
  - `HIBIKE_CHARACTER_STATE_LEDGER.md`: NATSUKI@V01–@V14_POSTGRAD and YUUKO@V13.
  - `HIBIKE_RELATIONSHIP_STATE_LEDGER.md`: Natsuki rows, V01–V14.
  - `HIBIKE_VOICE_REGISTER_LEDGER.md`.
  - `HIBIKE_BEHAVIOR_GESTURE_LEDGER.md`.
  - `HIBIKE_MUSIC_PEDAGOGY_PERFORMANCE_LEDGER.md`.
  - `HIBIKE_INSTITUTIONAL_STATE_LEDGER.md`.
- `02 Sequential Readings/`:
  - `HIBIKE_V13_DEEP_READING.md`: §1–§32, in parts.
  - `HIBIKE_V10_DEEP_READING.md`: §3 table, §13, and the revision line near l.1088.
  - `HIBIKE_V08_DEEP_READING.md`: §9, §13–§14 and §24.
  - `HIBIKE_V12_DEEP_READING.md` and the V11–V12 checkpoint: searched for Natsuki; zero hits.
- `04 Character Modeling/`: listing only. Other characters' monographs were not opened, and no text from them is used.

**Finding records seen.**
- Read in full:
  - `findings/S-PSY-NATSUKI.md`;
  - `findings/S-VOX-NATSUKI.md`;
  - `findings/S-REL-YUUKO-NATSUKI.md`.
- Searched for Natsuki name forms, with the matching passages read and cited as each participant's own observation:
  - S-REL-KANADE, S-PSY-KANADE, S-VOX-KANADE;
  - S-PSY-YUUKO, S-VOX-YUUKO;
  - S-PSY-NOZOMI, S-VOX-NOZOMI;
  - S-REL-MIZORE-NOZOMI;
  - S-PSY-MIZORE;
  - AUD-KAORI-F and AUD-KAORI-X.

  I did not read the Receipts of these searched records. Their "finder inspected" status below is therefore "per that record's text".
- **Optional record under A2:** `findings/S-RC.md` (roster census; SHA-256 verified as 2de8c4c5…540ce). I searched it for Natsuki forms and read:
  - the roster row (l.182);
  - corrections F-1 (V10/S10 focalizer) and F-2 (V13 focalization), l.316-330;
  - the Natsuki tier note (l.418-421);
  - the Tomoe rows (l.186, l.359, l.498).

  Its tier labels follow its own definitions and do not decide §6. F-1 matches my own V10/S10 verification. The Tomoe row adds context I did not re-verify: Tomoe's jaw-joint disclosure at V08/S04/P0903-0925.
- **Drafts seen:** none.

**Source windows actually read** (working-plane text; verification only; full-paragraph windows):

| Volume | Ranges | Paragraphs read | Volume total | Share |
|---|---|---|---|---|
| V02 | S04 P0066-0108 | 43 | 2645 | 1.6% |
| V03 | S04 P0729-0739; S04 P1064-1072 | 20 | 3073 | 0.7% |
| V08 | S03 P0612-0626; S03 P0915-0932; S04 P0493-0532; S04 P0940-0990 | 124 | 3308 | 3.7% |
| V09 | S04 P0048-0060; S04 P0489-0520; S04 P0640-0642; S04 P0745-0792; S05 P0130-0142 | 109 | 3213 | 3.4% |
| V10 | S10 P0001-0006; S10 P0026-0035; S10 P0112-0124 | 29 | 2366 | 1.2% |
| V12 | S02 P0316-0349; S02 P0700-0739 | 74 | 3315 | 2.2% |
| V13 | S01 P0001-0025; S02 P0695-0732; S03 P0250-0266; S03 P0274-0302; S03 P0330-0346; S04 P0346-0357; S04 P0440-0449; S04 P0495-0518; S04 P0560-0576; S04 P0708-0734; S05 P0001-0032 | 248 | 2760 | 9.0% |
| V14 | S07 P0001-0018; S07 P0030-0036; S07 P0055-0076 | 47 | 2166 | 2.2% |

- **Line-level searches** (grep, not windows; each shows one truncated line per hit):
  - V02 謝られる / 礼なんて (V02/S02/P0508);
  - V03 おかえりなさい / 来年は;
  - V09 合宿;
  - V11 夏紀 (3 hits);
  - V12 夏紀;
  - V13 私 in dialogue;
  - V13 S06 夏紀;
  - V14 夏紀;
  - section paragraph counts for V13.
- **Read order.** I read the finding records, the governance files, the method file and the baseline excerpts before these windows. All source reading was therefore post-baseline verification.

**Probe material seen.** None.

**Auto-loaded instructions observed** (none used as evidence):
- the workspace `AGENTS.md` (folder organization and version-control rules);
- a user auto-memory index listing notes about other projects;
- a git-status snapshot of an unrelated repository branch;
- a commit-attribution reminder.

The packet forbids git, so the git-related instructions were inapplicable.

**Latent-knowledge statement.** I have general background familiarity with this franchise from prior exposure. I used none of it as evidence. Every claim below rests on a working-plane locator, a baseline citation or a named specialist's record. Where adaptation-only material might intrude (for example scenes not present in the novels), I did not supply any.

**Model and effort settings.** Effort: UNKNOWN. The runtime exposed a model identifier, which is withheld from this draft because W2 §4 forbids naming a model in a draft. It is reported in the reply to the principal.

## 2. Occurrence register

**Columns.**
- Foc. = focalizer.
- Maps = specialist-local IDs and baseline citations.
- Ver. = **V** if I verified it in the source (the bracket gives the sub-range when partial); **S** if specialist-inspected only.

IDs are stable labels grouped by story state, not a strict chronology. Re-presentations (retellings, recollections, re-readings) are linked to their original and are **not** counted as independent support.

| ID | Locator | Foc. | Situation (one line) | Maps | Re-presentations | Ver. |
|---|---|---|---|---|---|---|
| OCC-NATSUKI-001 | V13/S02/P0050, P0219 | Natsuki (retro) | Same middle school as the other three; Yuuko and Nozomi were 「サブ友達」; did not know Mizore | S-REL F-01; S-PSY @MS | — | S |
| OCC-NATSUKI-002 | V13/S02/P0244-0249 | Natsuki (retro) | Middle-school jump-rope episode; objects to moralised collective failure | S-PSY @MS, §3.4 | — | S |
| OCC-NATSUKI-003 | V13/S02/P0290-0293 | Natsuki (retro) | MS graduation without loss; 「自分の時間を他人に盗られるのは嫌」; longs to be a school-liking person | S-PSY wants | — | S |
| OCC-NATSUKI-004 | V13/S02/P0381, P0663-0672, P0724 | Natsuki (retro) | Joins band: club weakness as deciding factor, and 「相手が、希美だったから」 | S-PSY @Y1; S-REL F-02 | — | V (P0724) |
| OCC-NATSUKI-005 | V04/S07/P0062-0115 | Riko | Y1 retrospective: sax→euphonium, 「初心者です」, croquette-sandwich spite, obeys Riko's steering | S-PSY @Y1; S-VOX F-L03, F-L07, F-B07, T2; BEHAVIOR ledger V04 | — | S |
| OCC-NATSUKI-006 | V13/S02/P0519-0572 | Natsuki (retro) | Y1 talk with Kaori: 私 + standard-leaning polite; Kaori's pressing unsettles her (P0572) | S-VOX F-L01, F-L02; AUD-KAORI-F/X; S-PSY shame | — | S |
| OCC-NATSUKI-007 | V13/S02/P0589-0604 | Natsuki (retro) | Silent at the A-member meeting; 「三年生たちに近い」; outsider in the group; nearly pleads not to be left (P0602) | S-PSY @Y1, §3.3; S-VOX F-L08 | — | S |
| OCC-NATSUKI-008 | V13/S02/P0695-0732 | Natsuki (retro) | The "push": distrust of reform (P0699 「時間の無駄」); withholds own stake (P0725); 「希美自身が信じた選択が」 + back pat (P0726-0729); names it 罪 (P0732) | S-PSY §3.12, M3; S-REL F-04; S-VOX F-L10; V13 reading §8 | veiled in OCC-022 (V02/S04/P0098, P0102); referred to in OCC-082 (V13/S04/P0733) | V |
| OCC-NATSUKI-009 | V13/S02/P0739-0775 | Natsuki (retro) | Post-exodus confrontation with third-years: insult, gesture; freezes when an uninvolved peer may pay (P0766-0775) | S-PSY M1; S-REL F-05; S-VOX F-L04; V13 reading §10 | retold to Kumiko in OCC-022 (V02/S04/P0085-0090) | S (retelling V) |
| OCC-NATSUKI-010 | V13/S02/P0778-0819 | Natsuki (retro) | Asuka stages an apology and rescues her; origin of the debt | S-PSY @Y1; S-REL F-05; ledger/Asuka citations P0788-0820 | debt cited in OCC-030 (V13/S03/P0189) | S |
| OCC-NATSUKI-011 | V13/S02/P0858-0870 | Natsuki (retro) | Yuuko grabs her collar; she stays so as not to erase Nozomi's influence | S-REL F-02; RELATIONSHIP ledger cites P0867-0870 | — | S |
| OCC-NATSUKI-012 | V13/S02/P0876-0895 | Natsuki (retro) | Yuuko tells her of Mizore's dependence on Nozomi | S-REL F-03 | — | S |
| OCC-NATSUKI-013 | V13/S03/P0522-0527 | Natsuki (retro) | After Nozomi quits, she rehearses Mizore's blame; root of her discomfort with Mizore | S-PSY §3.12; S-REL-MIZORE-NOZOMI F6 | — | S |
| OCC-NATSUKI-014 | V13/S03/P0360-0362 | Natsuki | Good at memorising scores; could not read bass clef in Y1 | S-PSY competence | — | S |
| OCC-NATSUKI-015 | V01/S03/P0015-0017, P0043, P0129 | Kumiko | Asleep or slumped at practice; narration サボり癖 | S-VOX F-B02, F-O02 | — | S |
| OCC-NATSUKI-016 | V01/S03/P0460 | Kumiko | Weak mouthpiece buzzing (Takuya's remark) | S-PSY competence | — | S |
| OCC-NATSUKI-017 | V01/S05/P0086-0124 | Kumiko | Audition aftermath: no retaliation; arm grip; McDonald's treat capped at 100 yen; "chocolate side" | S-PSY @V01, M2; S-VOX F-O01, F-L05, F-B03; S-REL F-21; V1-V01-C017 | recalled in OCC-077 (V13/S04/P0497-0505) | S |
| OCC-NATSUKI-018 | V01/S05/P0155-0195 | Kumiko | Tells juniors the club's history; 「特別」 about Asuka (P0163-0168) | S-VOX F-L08; S-REL F-20 | — | S |
| OCC-NATSUKI-019 | V02/S02/P0485-0548 | Kumiko | Brokers Nozomi's return through Asuka (「両方です」); deflects thanks (P0508 「礼なんて」) | S-PSY @V02-V03, M4; S-REL F-20 | — | S (P0508 line seen) |
| OCC-NATSUKI-020 | V02/S03/P0298-0315 | Kumiko | Gives Yuuko accurate reassurance about Mizore, eyes averted | S-REL F-06 | — | S |
| OCC-NATSUKI-021 | V02/S04/P0396-0438 | Kumiko | Yuuko reframes the reassurance as 「うちのこと大好きやねんな」; she deflects | S-REL F-06 | — | S |
| OCC-NATSUKI-022 | V02/S04/P0066-0108 | Kumiko | "罪滅ぼし" walk: 「希美はさ、うちの憧れやったの」; 「時間の無駄」; insult retold; 「不完全燃焼」; 「遠くから見てただけ」; gentle touch (P0107); apology (P0108) | S-PSY §3.12; S-REL F-04, F-21; CHARACTER_STATE @V02; V02 reading §4.23 | contains the retelling of OCC-009 (P0085-0090) | V |
| OCC-NATSUKI-023 | V02/S04/P0233-0258 | Kumiko | Sides with Nozomi against Yuuko; Kumiko calls them 「天敵」 | S-REL F-07 | — | S |
| OCC-NATSUKI-024 | V02/S04/P0364-0369 | Kumiko | Mizore–Nozomi exchange before Y2 Kansai, Natsuki present | S-PSY-NOZOMI / S-VOX-NOZOMI | re-presented at V13/S03/P0290-0297 (verified), with added retrospective interior (P0292 「夏紀だって同罪」, P0296 similarity to Mizore) | S (re-presentation V) |
| OCC-NATSUKI-025 | V13/S03/P0278-0289 | Natsuki (retro) | Y2 summer: Mizore confides in Yuuko and Natsuki (「三人だけの秘密」); Natsuki's harsh interior about Mizore (P0287-0289) | S-REL-MIZORE-NOZOMI F4; S-PSY-YUUKO B10 | — | V |
| OCC-NATSUKI-026 | V13/S03/P0298-0300 | Natsuki (retro) | After OCC-024, repeatedly and gently stops Yuuko from making Nozomi notice; reasons (P0299); factional line (P0300) | S-PSY @VP (placement), M3; S-REL-M-N F5; V13 reading §15.2 | — | V |
| OCC-NATSUKI-027 | V03/S03/P0668-0711 | Kumiko | Densely annotated score as Asuka's substitute; insists Asuka will come | S-PSY competence; S-REL F-20 | — | S |
| OCC-NATSUKI-028 | V03/S04/P0729-0739 | Kumiko | Cuts off Asuka's apology: 「謝られるとか、そんなん嫌です」; 「先輩、おかえりなさい」 | S-PSY M4; S-REL F-20 (cites S03, wrong) | — | V |
| OCC-NATSUKI-029 | V03/S04/P1064-1072 | Kumiko | Answers Riko's burnout worry with 「来年もあんのに」; silent tears and red ears at Takuya's line | S-PSY @V02-V03, M8 | — | V |
| OCC-NATSUKI-030 | V13/S03/P0115-0189 | Natsuki (retro) | Y2-winter talk with Asuka: no resentment of Kumiko (P0122); earned-outcome rule (P0166); brake role (P0168); hidden joy (P0185); debt (P0189) | S-PSY @V01, @VP-APPOINT, M2; S-REL F-08 | — | S |
| OCC-NATSUKI-031 | V04/S12/P0016-0035 | Takuya (Gotou) | VP appointment meeting: surname greeting, reluctance, 「進行どうぞ、部長」 | S-PSY @VP-APPOINT; S-VOX F-L03; S-REL F-08 | — | S |
| OCC-NATSUKI-032 | V07/S01/P0270-0291 | Kumiko | Meeting tempo control as VP | S-PSY @VP | — | S |
| OCC-NATSUKI-033 | V07/S02/P0329-0370 | Kumiko | Routes Kumiko to Asuka for coaching; ghost-story teasing | S-PSY M7; S-VOX F-H01 | — | S |
| OCC-NATSUKI-034 | V08/S03/P0612-0626 | Kumiko | 「休憩時間は休めって言ってんのに」; Yuuko 「頼り方を知らない」; 「ぶん殴ってでも無理に休ませる」; 「ふうん、高坂さんが」 (P0625) | S-PSY-YUUKO B4; S-REL F-09; V08 reading §24 (wrong locator) | — | V |
| OCC-NATSUKI-035 | V08/S03/P0652-0665 | Kumiko | Weak marching playing; apologises sincerely after Riko's scold | S-PSY §3.7 | — | S |
| OCC-NATSUKI-036 | V08/S03/P0753-0759 | Kumiko | Delegates the Mirei follow-up to juniors | S-PSY M7 | — | S |
| OCC-NATSUKI-037 | V08/S03/P0915-0932 | Kumiko | Thanks Kumiko (「黄前相談所ってば優秀ー」); hair-mussing as thanks | S-PSY M4 | — | V |
| OCC-NATSUKI-038 | V08/S04/P0493-0532 | Kumiko | Schedule quarrel with Yuuko: 「副部長サマの話を聞きなさい」, 「あすか先輩は副部長や」; Nozomi 「前から過保護なとこある」 (P0513); Yuuko gives way reluctantly (P0517); same university target | S-PSY-YUUKO; S-PSY M6; S-REL M-02 | — | V |
| OCC-NATSUKI-039 | V08/S04/P0600 | Kumiko | High register succeeds about 30% of the time (Kumiko's estimate) | S-PSY competence | — | S |
| OCC-NATSUKI-040 | V08/S04/P0957-0973 | Kumiko | Tomoe gives up playing to manage: weak punch, voice trembles (「一緒にＡで出ようって言うてたやん」), 「そう思う自分に腹立つわ」, blush, 「ありがと」; Kanade witnesses (P0963) | not in any specialist record as a Natsuki scene except S-PSY-KANADE (P0963); S-RC gives the context of Tomoe's disclosure (P0903-0925, not re-verified); V08 reading §9 cites only P0883-0941 | — | V |
| OCC-NATSUKI-041 | V08/S04/P0983-0990 | Kumiko | Chops Hazuki on the head, then comforts her; B-member bond | S-VOX F-B03 (P0996 head rub nearby) | — | V |
| OCC-NATSUKI-042 | V08/S04/P1028-1046 | Kumiko | Asks Kanade to teach her | S-PSY §3.7, M7; S-VOX T8 | — | S |
| OCC-NATSUKI-043 | V08/S04/P1141-1282 | Kumiko | Kanade audition crisis: 「副部長として」, withdrawal threat, demand for her true feelings, pin to the wall; flick (P1275); token apology; 中川先輩→夏紀先輩 (P1281) | S-PSY M1, M2; S-VOX F-L04, F-B03; S-REL F-23, M-10; S-REL-KANADE; S-VOX-KANADE; BEHAVIOR V08 l.269; V08 reading §13-14 | — | S |
| OCC-NATSUKI-044 | V08/S04/P1333-1339 | Kumiko | First A: disbelief, trembling | S-PSY §3.9 | — | S |
| OCC-NATSUKI-045 | V09/S02/P0005-0012 | Kumiko | Accepts Kanade's lip correction compliantly | S-PSY §3.7; S-VOX F-L06 | — | S |
| OCC-NATSUKI-046 | V09/S04/P0048-0060 | Kumiko | Kanade parodies her vague coaching; 「表出る？」 banter since the audition | S-PSY pedagogy; S-VOX-KANADE / S-PSY-KANADE (P0053) | — | V |
| OCC-NATSUKI-047 | V09/S04/P0489-0557 | Kumiko | Yuuko's fever: 「どんな権限があって」; trumpet matter routed to Tomoe; 「そんなにうちらは信用できひん？」; forehead check; 「聞き分けのない部長さんだこと」 (P0514); 「マジで怒るで」 | S-REL F-09; S-PSY M6; S-VOX F-L11; RELATIONSHIP V09 l.379-381 | — | V (P0489-0520) |
| OCC-NATSUKI-048 | V13/S03/P0330-0346 | Natsuki (retro) | Y3 summer camp: Nozomi confides jealousy of Mizore, 「夏紀にだけは言うけどさ」; rest lost to wind | S-PSY state 6; S-REL F-16; S-REL-M-N F9; S-PSY-NOZOMI | — | V |
| OCC-NATSUKI-049 | V09/S04/P0745-0792 | Kumiko | Camp last day: yanks out hair tie; sends Kumiko (「うちはあの子を甘やかしてまう」); bitten lip; 「その話、聞いた。希美から」 (P0770); Nozomi resents the proxy (P0782-0789) | S-PSY M3, M7; S-REL F-16, F-18, M-04; V09 reading (recusal framed as strength) | — | V |
| OCC-NATSUKI-050 | V09/S04/P0907-0937 | Kumiko | Proposes separating musical leadership from the VP role | S-PSY M7 | — | S |
| OCC-NATSUKI-051 | V13/S04/P0393-0453 | Natsuki (retro) | Y3 summer night: follows withdrawn Yuuko, 「ただの嫌がらせ」, head to shoulder, 「……疲れた」, 「夏紀の自己満足」 | S-REL F-10, YN-03; S-PSY M6; S-VOX T5 | — | V (P0440-0449) |
| OCC-NATSUKI-052 | V09/S04/P1307-1322 | Kumiko | Hug-fight with Yuuko after Kansai results; Yuuko comforts her by counter-attack | S-REL YN-03, YN-13; S-VOX F-B03 (P1311) | — | S |
| OCC-NATSUKI-053 | V09/S04/P1418-1428 | Kumiko | First Kansai backstage: calls herself the worst of the three euphoniums; joy framed as luck; pats Kanade's head (P1421) | S-PSY §3.9; S-VOX F-B03 | — | S |
| OCC-NATSUKI-054 | V09/S05/P0130-0142 | Kumiko | 「だって教えることないやん」; 「むしろうちに教えてほしい」; Kanade helps | S-PSY pedagogy; S-REL-KANADE KN-05 | — | V |
| OCC-NATSUKI-055 | V09/S05/P0253-0255 | Kumiko | Visible tears at Tomoe's speech | S-PSY M8 | — | S |
| OCC-NATSUKI-056 | V09/S05/P0338-0362 | Kumiko | Successor dinner: 高坂さん (P0338); Yuuko 「コイツとは言ってないでしょ！」 (P0356); head pat (P0361); チーム黄前 | S-VOX F-L02; S-REL F-08, F-21 | — | S |
| OCC-NATSUKI-057 | V13/S01/P0001-0025 | Natsuki | Retirement ceremony after the Kansai loss: wantedness joke, deliberate smile for 「応援してる」, 「私は今日、吹奏楽部を引退した」 | S-PSY @POST-RETIREMENT; S-VOX F-H03 | — | V |
| OCC-NATSUKI-058 | V10/S01/P0048-0078 | Nozomi | Nozomi notes Natsuki never speaks to Mizore as casually as of Yuuko; 「アイツ…泣いとる」; touch to Yuuko | S-REL F-15; S-VOX F-L06, F-B03 | — | S |
| OCC-NATSUKI-059 | V10/S07/P0057-0073 | Haruka | Asuka's rationale for the pair; 「演奏面は難あり」 | S-PSY competence; S-REL F-08 | — | S |
| OCC-NATSUKI-060 | V10/S10/P0001-0124 | **Nozomi** | Christmas Eve with Nozomi: unlit-illumination ethic and praise of Yuuko (P0028-0030); burnout; fear of 「誰かの好きを踏みにじってても」 adulthood (P0117-0123); lips stiffen (P0124) | S-VOX F-L10; S-REL F-24; S-PSY @POST-RETIREMENT; V10 reading §3 l.125, §13, l.1088 | recalled by Nozomi at V13/S06/P0034-0036 | V (P0001-0006, P0026-0035, P0112-0124) |
| OCC-NATSUKI-061 | V10/S12 (P0769, P0775, P0788) | Kumiko | Joins internal ensemble; mock 「それはドーモ」; head ruffle | S-VOX F-L04, F-H02; S-PSY | — | S |
| OCC-NATSUKI-062 | V10/S13/P0002-0084 | Yuuko | Yuuko writes the letter: detour home, 「部長スイッチ」, puppy-film crying (P0067) | S-REL F-11; S-PSY M8 | read by Natsuki in OCC-078 (a new reception occurrence) | S |
| OCC-NATSUKI-063 | V13/S02/P0016-0024 | Natsuki | Graduation questionnaire stalls at 『私は、』; "the relied-upon self was me on tiptoe" | S-PSY @V13-GRAD; S-VOX F-L01, F-L09 | — | S |
| OCC-NATSUKI-064 | V13/S02/P0128-0181 | Natsuki | Punk/rock and CD ritual; stated clothing taste | S-VOX F-O01/F-O02 | — | S |
| OCC-NATSUKI-065 | V13/S02/P0934-0981 | Natsuki | Guitar history; taught Yuuko; chilled by Midori's guitar; 「柄にもなく全力でやり切った」; no wish to strive like that again (P0969) | S-PSY §3.8, §3.11; S-VOX F-O01 | — | S |
| OCC-NATSUKI-066 | V13/S02/P1024-1050 | Natsuki | Presidency counterfactual; 「部活に残れと言えばよかった」 (P1031); guilt must not insult others (P1033); accepts the gig for both; Yuuko objects to being decided for (P1039) | S-REL F-04, F-13; S-PSY §3.7 | — | S |
| OCC-NATSUKI-067 | V13/S03/P0250-0266 | Natsuki | Imagined boyfriend of Yuuko's (「お前の何倍も優子のことを知っている」); generalised to Mizore and Nozomi (P0255); refuses double dates (P0264) | S-REL F-14; RELATIONSHIP V13 l.528; V13 reading §17.2 | — | V |
| OCC-NATSUKI-068 | V13/S03/P0372-0373 | Natsuki | "Something sprouts" in the burnt-out part (guitar) | S-PSY §3.11 | — | S |
| OCC-NATSUKI-069 | V13/S03/P0532-0539 | Natsuki | Denies being a good person; Mizore 「私にとって夏紀はいい人だから」 (P0539) | S-PSY M5; S-PSY-MIZORE | — | S (P0539 line seen) |
| OCC-NATSUKI-070 | V13/S03/P0560-0576 | Natsuki | Mizore tells her she loved Nozomi but hated that self | S-REL F-17 | — | S |
| OCC-NATSUKI-071 | V13/S03/P0583-0595 | Natsuki | Ferris wheel: can be "good" only with Mizore; suppresses a retort she would give Yuuko | S-REL F-15 | — | S |
| OCC-NATSUKI-072 | V13/S03/P0720-0724 | Natsuki | Nozomi: 「いちばん変わったのが夏紀」; she deflects | S-PSY §3.12, §3.9 | — | S |
| OCC-NATSUKI-073 | V13/S04/P0237-0248 | Natsuki | Nozomi thanks her for the return; half-genuine reply; 罪滅ぼし never to be told; 「誰にも奪われたくない」 | S-PSY M3, M4; S-REL F-04, F-16 | — | S |
| OCC-NATSUKI-074 | V13/S04/P0319-0333 | Natsuki | First hears Yuuko chose guitar because Natsuki plays, and spread attachments after the exodus | S-REL F-19 | — | S |
| OCC-NATSUKI-075 | V13/S04/P0346-0357 | Natsuki | Fixes Yuuko's hood; agrees Yuuko could manage alone (「やろうな」); 「ムカつくからさ」 | S-REL F-10; S-PSY M6 | — | V |
| OCC-NATSUKI-076 | V13/S04/P0389-0392 | Natsuki | Her model of banter as making the president credible; still "in Asuka's palm" | S-REL F-12; V13 reading §22 | — | S |
| OCC-NATSUKI-077 | V13/S04/P0495-0518 | Natsuki | Kumiko's tearful thanks; recalls V01 interior (「たかが部活ごときで」, 「おびえる久美子を見ているとムカついた」); 「大げさやな。大したことしてへんのに」; wants to deny but keeps 「カッコいい先輩のフリ」; 「部活に入った意味があったわ」 | S-PSY @V01, M4, M5; S-REL M-03 (untested there) | its P0497-0505 re-presents OCC-017 | V |
| OCC-NATSUKI-078 | V13/S04/P0524-0542 | Natsuki | Reads Yuuko's letter alone; texts only 『手紙読んだ』; declines to write back; no tears at the ceremony; puppy film | S-REL F-11; S-VOX F-L09; S-PSY M8 | reception of OCC-062 | S |
| OCC-NATSUKI-079 | V13/S04/P0547-0562 | Natsuki | Breakfast alone (うめぇ); pastel skirt (P0554); sudden solitary crying, 「涙の条件は一人になること」 | S-PSY M8; S-VOX F-O01, F-L05 | — | V (P0560-0562) |
| OCC-NATSUKI-080 | V13/S04/P0563-0576 | Natsuki | Next day: 「手紙も読んだ。ありがと」; teases about keeping the letter; both carry guitars; Yuuko always draws level | S-REL F-11; S-PSY M4 (adverse) | — | V |
| OCC-NATSUKI-081 | V13/S04/P0681-0695 | Natsuki | Home: pastel roomwear, thin sleepwear, unsweetened carbonated water | S-VOX F-O01/F-O02 | — | S |
| OCC-NATSUKI-082 | V13/S04/P0706-0734 | Natsuki | Sleepover I: refuses future office (P0711); VP only for Asuka (P0712); juniors' 「いい人」 (P0713); Mizore 「ちょっと苦手」 and 「あの子のすごさが、刺さる」; denies 嫉妬 (P0724) but 「痛ましい努力の理由がうらやましかった」 (P0729); kindness = indifference/atonement (P0731-0733); 「めちゃくちゃ身勝手な人間やねん」 | S-PSY §3.3, M5; S-REL F-04, F-15, F-23; CHARACTER_STATE V13 | — | V (P0708-0734) |
| OCC-NATSUKI-083 | V13/S04/P0736-0770 | Natsuki | Sleepover II: Yuuko's flat contradiction; 「いいヤツでしょうが」; Yuuko 「アンタを選ぶ」; Natsuki's reply only when unseen; hidden wish to be the only one | S-REL F-11; S-PSY §3.3; S-VOX F-L10 | — | S |
| OCC-NATSUKI-084 | V13/S04/P0779-0819 | Natsuki | Pedicure insistence (「任せっぱなしはムカつく」); gig; stage 〜ぜ; ritual double-peace | S-REL F-13; S-VOX F-L03, F-H02 | — | S |
| OCC-NATSUKI-085 | V13/S05/P0001-0032 | Natsuki | After-party: eats Mizore's crab sticks, Mizore thanks her; Yuuko kicks her; 「もしかして嫉妬か？」; pride in the VP photo beside Yuuko (P0019-0020); Q13 「中川夏紀は、身勝手だ。」 / 「そんな自分も嫌いじゃない」 | S-PSY @V13-GRAD; S-REL F-14 | — | V |
| OCC-NATSUKI-086 | V13/S06/P0016-0071 | Nozomi | Amusement park: Nozomi reads her bangs-twisting and pout; ドーモ | S-VOX F-H03, F-L04 | P0034-0036 re-presents OCC-060 | S |
| OCC-NATSUKI-087 | V12/S02/P0276-0349 | Kumiko | OG visit (uni Y1, August): 「いや、これ割り勘ですけど」; Kumiko changed; Mizore-concert invitation framed as 「みぞれが喜ぶやろうなって思って」; 高坂さん (P0328); same university as Yuuko and Nozomi (P0330); hair ruffle; ice pushed on Kanade (「若者はたんと食え」) | S-PSY @UNI-Y1, #12; S-VOX F-L02, F-L07, F-O01 | — | V (P0316-0349) |
| OCC-NATSUKI-088 | V12/S02/P0671-0739 | Kumiko | Bass in the band (P0671); at Mizore's concert watches Yuuko (P0702); 「過保護か」 (P0712); chin grab; 「おせっかい」 aside (P0730); leans on Yuuko (P0739) | S-PSY #12; S-VOX F-B06, F-L06; S-REL F-22 | — | V (P0700-0739) |
| OCC-NATSUKI-089 | V14/S07/P0001-0112 | Natsuki | Uni-Y1 September: bass in a girls' band with Yuuko; job suits her (「費やした時間が、賃金として視覚化される」); organises the trip by chat; licence camp with Yuuko; drives; 「相変わらず、優子はみぞれに甘かった」; decides to drive back herself | S-PSY @UNI-Y1; S-VOX F-L09, F-O01; S-REL F-18; CHARACTER_STATE @V14_POSTGRAD | — | V (P0001-0018, P0030-0036, P0055-0076) |
| OCC-NATSUKI-090 | V14/S01/P0014 | Kanade | Kanade's retrospective admission that she slighted Natsuki's playing | S-REL-KANADE; S-PSY competence | — | S (grep line seen) |

**Re-presentation rule applied.** The following carry no independent support:
- V13/S03/P0290-0297 is a re-presentation of OCC-024;
- V02/S04/P0085-0090 is a re-presentation of OCC-009;
- V13/S04/P0497-0505 is a re-presentation of OCC-017;
- V13/S06/P0034-0036 is a re-presentation of OCC-060.

Two re-presentations nonetheless add **new focal interior**, attributed to the later telling state:
- the V13 retellings add retrospective interior (P0292, P0296, P0499-0505);
- V02/S04/P0085-0090 adds her V02-state self-account.

## 3. Reconciliation register

Column key:
- **Insp.** = the finder inspected the source, per its Receipt. "Y*" means per the record's text; I did not read that record's Receipt.
- **INT** = my own verification: V = verified and holds; V≠ = verified and differs; — = not re-opened.
- **Trans.** = transition.
- **Homes:** MONO §n = monograph section. CS / REL / VOX / BEH / MUS / INST = the six ledgers. ERR = reading erratum.

| Row | Finding (finder) | OCC | Baseline claim or locator | Insp. | INT | Disposition | Trans. | Homes |
|---|---|---|---|---|---|---|---|---|
| R01 | Collateral-cost brake; self-borne cost licenses escalation (S-PSY M1) | 009, 022, 043 | V13 reading §10; INST externality-sensitive dissent | Y | V for the retelling (022); 009 and 043 — | INDEPENDENT_CONFIRMATION + ADDED_CONTEXT | PRESERVE | MONO §7 NM1, §10; CS @Y1; INST |
| R02 | Earned-outcome rule (S-PSY M2) | 017, 030, 043 | V1-V01-C017 nonretaliation | Y | — | INDEPENDENT_CONFIRMATION + INCREASED_SPECIFICITY | STRENGTHEN | MONO §7 NM2; CS @V01 |
| R03 | Non-binding counsel, disclosure restraint (S-PSY M3) | 008, 026, 073, 077 | V13 reading §8, §15.2 | Y | V (008 P0725-0729; 026; 077) | INDEPENDENT_CONFIRMATION + ADDED_CONTEXT (P0725: withholds her stake so as not to bind) | STRENGTHEN | MONO §7 NM3; CS @Y1, @GRAD |
| R04 | Care by teasing; deflection of thanks and apology (S-PSY M4) | 019, 028, 037, 040, 051, 077, 080 | CS V13 care policy | Y | V (028, 037, 040, 051 partial, 077, 080) | NEW_EVIDENCE: 040 Tomoe 「ありがと」 (Y3); 077 deflect, then accept outwardly | REVISE (split into NM4 care / NM5 receipt; receipt = deflect-then-brief-accept, not block) | MONO §7 NM4–NM5; CS @VP/V08 |
| R05 | Self-deprecating framing (S-PSY M5) | 053, 069, 077, 082, 085 | CS V13 motive-purity | Y | V (077, 082, 085) | INDEPENDENT_CONFIRMATION | PRESERVE | MONO §7 NM12, §11 |
| R06 | Anti-overfunctioning (S-PSY M6) | 034, 038, 047, 051, 075 | CS V08–V09; REL V09 | Y | V | INDEPENDENT_CONFIRMATION + ADDED_CONTEXT (038 contest-then-concede in V08) | STRENGTHEN | MONO §7 NM6 |
| R07 | Route to the better agent (S-PSY M7, CANDIDATE) | 033, 036, 042, 047, 049, 050 | separate instances in INST and V07–V09 readings | Y | V (047 P0496-0500; 049) | INCREASED_SPECIFICITY; NEW_COUNTEREXAMPLE for reception (049 P0782-0789) | PRESERVE as CANDIDATE_POLICY | MONO §7 NM7; INST |
| R08 | Delayed private affect (S-PSY M8) | 029, 040, 049, 055, 062, 078, 079 | BEH "do not infer emotional absence" | Y | V (029, 040, 049, 079) | INDEPENDENT_CONFIRMATION; NEW_EVIDENCE: 040 trembling voice and blush in a semi-private Y3 moment | PRESERVE, qualified | MONO §7 NM8, §15 |
| R09 | V02 「なんとも思わんかった」 has "no compatible reading" (S-PSY §3.12) | 008, 009, 022 | CS @V02 spectator; V02 reading §4.23 | Y | V≠ | RIVAL_INTERPRETATION. A compatible reading exists: あの子ら = the quitting group, and within the same talk she admits Nozomi's leaving left her 「不完全燃焼」 (P0094) | REVISE (to rival readings, [G]) | MONO §18 @V02, §21 |
| R10 | Natsuki knew of Nozomi's jealousy "during V08–V09" (S-PSY state 6) | 048, 049 | none | Y | V≠ | MATERIAL_CORRECTION. The confession is at the Y3 summer camp, which V09 S04 narrates; V08 precedes it. P0770 shows Nozomi confiding in her at camp. Order versus the last-day scene is [G] | REVISE (valid_from = Y3 camp; absent in @VP/V08) | MONO §18; CS @VP/V09 |
| R11 | Restraint of Yuuko over Nozomi/Mizore placed in the Y3 VP state (S-PSY) | 024, 026 | V13 reading §15.2 | Y | V≠ | MATERIAL_CORRECTION (chronology). P0298 places it after the pre-Y2-Kansai exchange; repeated; no stated end | REVISE (valid_from late Y2) | MONO §18; CS @V02 |
| R12 | "No jealousy" self-report [B] vs suppressed comparison [D] (S-PSY) | 065, 082 | not tested in baseline | Y | V | INCREASED_SPECIFICITY. P0729 [A] 「うらやましかった」 follows the 嫉妬 denial: her lexicon separates 嫉妬 from envy | STRENGTHEN (rival raised to an [A]-supported qualification) | MONO §11, §21 |
| R13 | Blind spot: she does not register her likeness to Mizore [E] (S-PSY) | re-presentation of 024 (V13/S03/P0296), 082 | none | Y | V≠ | NEW_COUNTEREXAMPLE (partial). She does think she and Mizore may be alike (drawn by Nozomi's brightness, staying on) | REVISE (narrow to the guilt-keeping parallel only) | MONO §11 |
| R14 | Pedagogy given "low" (S-PSY) vs inverted pedagogy (S-REL-KANADE KN-05) | 042, 046, 054 | MUS has no pedagogy-given limit | Y / Y* | V | INCREASED_SPECIFICITY; both hold | REVISE (specify) | MONO §16; MUS |
| R15 | Musical competence vector (S-PSY §3.8) | 014, 016, 027, 035, 039, 044, 053, 059, 090 | MUS PERSISTENT_LIMITATION | Y | — | NEW_EVIDENCE (recovery; external focalizers) | PRESERVE at [B] | MONO §16; MUS |
| R16 | Bounded self-acceptance endpoint (S-PSY) | 085 | CS V13 | Y | V | INDEPENDENT_CONFIRMATION. Dating: after graduation (album; post-gig party) | PRESERVE | MONO §18 @GRAD-END |
| R17 | University state; guitar vs bass open (S-PSY open question 6) | 080, 087, 088, 089 | CS @V14_POSTGRAD | Y | V | INCREASED_SPECIFICITY. Resolved: guitar at V13 (P0576); bass in the university band (V12/S02/P0671; V14/S07/P0006) | STRENGTHEN | MONO §16, §18; MUS |
| R18 | Retirement scene placement [D] (S-PSY) | 057 | CS @POST-RETIREMENT | Y | V | INCREASED_SPECIFICITY. After the failed Kansai (P0010-0013); relation to V09 S05 and V10 S01 still [G] | PRESERVE [D] | MONO §18 |
| R19 | First person: 私 with Kaori (n=1), written 私 (S-VOX F-L01) | 006, 057, 063 | VOX "uniform うち" | Y | V (057 P0025 written self-statement) | INCREASED_SPECIFICITY; one more written 私 (057) | PRESERVE (CANDIDATE_POLICY) | MONO §12–13; VOX |
| R20 | 高坂さん, three occurrences (S-VOX F-L02, T9) | 034, 056, 087 (+V03/S03/P0733 per S-VOX) | none | Y | V (034 P0625 is a fourth occurrence; 087 P0328) | INDEPENDENT_CONFIRMATION + NEW_EVIDENCE | STRENGTHEN (4 occurrences, Y2–uni) | MONO §13, §20; VOX |
| R21 | Ironic politeness; drops under "genuine anger" (S-VOX M1) | 038, 043, 047, 087 | VOX V13 Yuuko-dyad only | Y | V≠ | NEW_COUNTEREXAMPLE: 047 P0514 in a 本気の口論 and 038 P0499/P0505 in a quarrel. It persists as pressure in controlled caretaking conflict and drops only in moral outrage (009, 043) | REVISE (inhibitor narrowed) | MONO §7 NM9, §12 |
| R22 | V10 S10 focalizer is Nozomi (S-VOX F-L10; S-REL F-24; S-PSY-NOZOMI, S-VOX-NOZOMI; S-RC F-1) | 060 | V10 reading §3 l.125, §13, l.1088; CS @POST-RETIREMENT/V10 | Y | V | MATERIAL_CORRECTION | DOWNGRADE (interior framing → utterance [A] + self-explanation [C]) | ERR (V10); CS; MONO §1, §18 |
| R23 | Near-miss traps T1–T9 (S-VOX F-L12) | 005, 006, 017, 043, 051, 087 | VOX, BEH | Y | partly V | INDEPENDENT_CONFIRMATION | PRESERVE (T9 strengthened) | MONO §13, §20 |
| R24 | Preference table (S-VOX F-O02) | 017, 064, 079, 081, 085, 089 | BEH V13 ordinary calibration | Y | V (085, 089) | INDEPENDENT_CONFIRMATION + NEW_EVIDENCE | PRESERVE | MONO §14 |
| R25 | Rough affiliative touch; disconfirmer "soft touch to a junior, non-crisis" (S-VOX M3) | 022, 037, 041, 053, 077, 087 | BEH V13 | Y | V≠ | NEW_COUNTEREXAMPLE: V02/S04/P0107 「優しく触れる」 to Kumiko during an emotional disclosure | REVISE (default rough; gentle touch possible in a confiding moment) | MONO §7 NM10, §15 |
| R26 | Requests framed by someone else's benefit (S-VOX F-L07) | 087, 089 | none | Y | V | INDEPENDENT_CONFIRMATION | PRESERVE [D] | MONO §12 |
| R27 | Messaging voice: initiator and closer (S-VOX F-L09) | 078, 089 | VOX V14 "middle ground" | Y | V (089 P0031) | INCREASED_SPECIFICITY | PRESERVE | MONO §12; VOX |
| R28 | Prior acquaintance (S-REL F-01) | 001, 005 | none | Y | — | ADDED_CONTEXT | PRESERVE | MONO §19 |
| R29 | Why she joined and stayed; who knows it (S-REL F-02) | 004, 011 | REL cites P0867-0870 | Y | V (P0724) | INCREASED_SPECIFICITY | PRESERVE | MONO §18 knowledge |
| R30 | Yuuko as first informant on Mizore–Nozomi (S-REL F-03) | 012 | none | Y | — | NEW_EVIDENCE | PRESERVE | MONO §18 @Y1 |
| R31 | The push and guilt routing (S-REL F-04) | 008, 022, 073, 082 | CS guilt; causality open | Y | V (008, 022, 082) | INDEPENDENT_CONFIRMATION + INCREASED_SPECIFICITY | STRENGTHEN | MONO §5, §11, §19 |
| R32 | Asuka debt origin (S-REL F-05) | 009, 010, 030 | Asuka/REL citations | Y | — | INDEPENDENT_CONFIRMATION | PRESERVE | MONO §19 |
| R33 | Y2 cross-allegiance in open conflict (S-REL F-07) | 023 | CS records the pattern only at V09 | Y | — | NEW_EVIDENCE | PRESERVE | MONO §19; REL V02 |
| R34 | Asymmetric knowledge of the pair's design (S-REL F-08) | 030, 031, 059, 076, 082 | V04, V10, V13 readings | Y | V (082 P0712) | INCREASED_SPECIFICITY | PRESERVE | MONO §17–18 |
| R35 | Jurisdiction fight contested, domain-routed, ratified later (S-REL F-09) | 034, 047 | REL V09 "standing to force Yuuko to rest"; V09 reading "permission to override" | Y | V | MATERIAL_CORRECTION (partial) | REVISE | REL V09; MONO §7 NM6, §17 |
| R36 | Intervention motive-owned, not incapacity (S-REL F-10) | 051, 075 | CS YUUKO@V13 "until Natsuki forcibly creates permission" | Y | V | MATERIAL_CORRECTION | REVISE | CS YUUKO@V13; MONO §7 NM6 |
| R37 | Gratitude routing by state; direct thanks P0569 (S-REL F-11) | 062, 078, 080, 083 | CS V13 letter | Y | V (080) | NEW_EVIDENCE | PRESERVE | MONO §7 NM5, §19 |
| R38 | Exclusivity group-scoped (S-REL F-14) | 067, 085 | REL V13 l.528 "exclusivity pressure"; V13 reading §17.2 | Y | V | MATERIAL_CORRECTION | DOWNGRADE | REL V13; ERR (V13 §17.2); MONO §9 |
| R39 | Register with Mizore vs Yuuko; 苦手 (S-REL F-15) | 058, 071, 082 | REL Natsuki↔Mizore "low-pressure and literal" | Y | V (082) | NEW_COUNTEREXAMPLE | REVISE | REL V13; MONO §19 |
| R40 | Nozomi confides; proxy resented (S-REL F-16) | 048, 049, 073 | V09 reading frames recusal as strength | Y | V (048, 049) | NEW_EVIDENCE (adverse) | REVISE (add adverse reception) | REL V09; MONO §7 NM7 |
| R41 | Secrets Natsuki holds that Yuuko is not shown to hold (S-REL F-17) | 048, 070 | disclosures cited, routing unmodelled | Y | V (048) | ADDED_CONTEXT | PRESERVE | MONO §18 knowledge |
| R42 | Cross-allegiance persists into university (S-REL F-18) | 023, 049, 089 | CS V09 | Y | V (049 P0766; 089 P0035) | INDEPENDENT_CONFIRMATION + NEW_EVIDENCE | STRENGTHEN | MONO §19 |
| R43 | Apology refusal cited at V03/S03/P0733-0738 (S-REL F-20) | 028 | — | Y | V≠ | specialist locator error (correct: V03/S04/P0729-0739) | REVISE (locator) | MONO §22 |
| R44 | Refusal of future office (S-REL F-23) | 082 | none | Y | V | NEW_EVIDENCE | PRESERVE | MONO §17; INST |
| R45 | Contest-then-concede (S-REL M-02) | 038, 047, 051, 066 | none | Y | V (038, 047) | INDEPENDENT_CONFIRMATION + NEW_EVIDENCE (038 is a V08 occurrence) | STRENGTHEN | MONO §19 |
| R46 | Kumiko's thanks "untested" (S-REL M-03 transfer limit) | 077 | CS cites V13/S04/P0495-0518 | Y | V | INCREASED_SPECIFICITY: deflects, then accepts outwardly; inwardly wants to deny | REVISE (fill gap) | MONO §7 NM5 |
| R47 | V08 reading §24 locator wrong (S-PSY-YUUKO B4) | 034 | V08 reading §24: V08/S04/P0470-P0530 | Y* | V | MATERIAL_CORRECTION (locator → V08/S03/P0620-P0622) | REVISE | ERR (V08) |
| R48 | V08 schedule correction "rejected" by Yuuko (S-PSY-YUUKO) | 038 | — | Y* | V≠ | REVISE: Yuuko resists, then reluctantly changes the schedule (P0517, Kumiko's reading) | REVISE | MONO §19 |
| R49 | Natsuki restrains Yuuko in Y2 summer (S-PSY-YUUKO B10) | 025, 026 | — | Y* | V≠ | Conflation: the confidences are Y2 summer; the restraint follows the pre-Kansai exchange | REVISE | MONO §18 |
| R50 | Restraint also factional allegiance (S-REL-MIZORE-NOZOMI F5) | 026 | V13 reading §15.2 "disclosure jurisdiction" | Y* | V | RIVAL_INTERPRETATION. Both reasons are stated (P0299, P0300) | OPEN (keep both) | MONO §10, §21 |
| R51 | Confidant in Y2 summer; two confidants at the same camp (S-REL-M-N F4, F9) | 025, 048 | — | Y* | V | INDEPENDENT_CONFIRMATION | PRESERVE | MONO §18 |
| R52 | 苦手意識, the "したたか" model, mispredictions (S-REL-M-N F6) | 013, 025, 082 | — | Y* | V (025 P0287-0289; 082) | INDEPENDENT_CONFIRMATION | PRESERVE | MONO §19 |
| R53 | V13/S03/P0290-0297 re-presents V02/S04/P0364-0369 (S-PSY-NOZOMI) | 024 | V13 reading; REL Nozomi<->Mizore counts it as V13 evidence | Y* | V (the V13 side: 「二年生の関西大会前」) | MATERIAL_CORRECTION (occurrence counting) | REVISE | ERR (V13); REL |
| R54 | Camp-confession order is [G] (S-PSY-NOZOMI) vs assumed knowledge (S-PSY) | 048, 049 | — | Y* / Y | V | UNRESOLVED_CONFLICT on order; resolved on period (see R10) | OPEN (order) | MONO §18, §21 |
| R55 | KANADE_NATSUKI@V08 causal clause unattributed; "Natsuki → Kanade has no interior" (S-REL-KANADE BK-11) | 043, 090 | REL l.299-303 | Y* | — | MATERIAL_CORRECTION (attribution), PERSISTENT_LIMITATION | REVISE | REL V08; MONO §19, §21 |
| R56 | 中川先輩→夏紀先輩 (P1281); Kanade witnesses Natsuki's grief (P0963) (S-VOX-KANADE / S-PSY-KANADE) | 040, 043 | — | Y* | V (P0963) | ADDED_CONTEXT | PRESERVE | MONO §19 |
| R57 | Kaori's address 中川さん→夏紀ちゃん (V03/S04/P0107); Kaori unsettles her (AUD-KAORI) | 006 | — | Y* | — | ADDED_CONTEXT | PRESERVE (unverified) | MONO §19 |
| R58 | BEH "Natsuki→Kanade: confrontation/restraint" (S-VOX F-B03) | 043, 053 | BEH V08 l.269 | Y | — | ADDED_CONTEXT (flick P1275; pat P1421) | REVISE | BEH V08 |
| R59 | CS @V02 "insufficiently involved spectator" (S-PSY baseline #1) | 008, 022 | CS l.187 | Y | V | MATERIAL_CORRECTION as fact; accurate as her V02 self-account | REVISE | CS @V02; MONO §18 |
| R60 | V12 Natsuki absent from V12 reading (S-PSY #12; S-VOX) | 087, 088 | V12 reading; V11–V12 checkpoint | Y | V | NEW_EVIDENCE (recovery) | STRENGTHEN | CS new @UNI-Y1/V12; REL; MONO §18 |
| R61 | INT recovery: Tomoe scene | 040 | V08 reading §9 stops at P0941 | — | V | NEW_EVIDENCE | new | REL new row; CS @VP/V08; BEH; MONO §7, §19 |
| R62 | INT recovery: Hazuki comfort, B-member bond | 041 | none | — | V | NEW_EVIDENCE | new | REL; MONO §19 |
| R63 | INT recovery: 「来年もあんのに」 Y2 forward investment | 029 | none | — | V | NEW_EVIDENCE (counterexample to the "どうでもいい" pose) | new | CS @V03; MONO §18 |
| R64 | INT: V13 retelling of the V01 care motive (P0497-0505) | 077 | S-PSY @V01 note | Y | V | ADDED_CONTEXT. Her retrospective motive self-attribution stays [C], not fact | PRESERVE [C] | MONO §11, §18 |
| R65 | INT: V13 S05 after-party ordinary and pride | 085 | none | — | V | NEW_EVIDENCE | new | BEH; MONO §14 |

## 4. Disagreements between specialists

| # | Disagreement | Parties | Source resolution / kept rivals |
|---|---|---|---|
| D1 | When Natsuki restrains Yuuko from making Nozomi notice Mizore | S-PSY (Y3 VP state) vs S-PSY-YUUKO (Y2 summer) | **Resolved from source.** V13/S03/P0278 dates Mizore's confidences to Y2 summer. P0290-0297 retells the pre-Y2-Kansai exchange. P0298 places the repeated restraint after it. valid_from late Y2, continuing; no stated end. Both placements are partly wrong. |
| D2 | Locator of the apology refusal | S-REL F-20 (V03/S03) vs S-PSY (V03/S04) | **Resolved:** V03/S04/P0729-0739 (verified). |
| D3 | V02 self-account: minimisation vs sincere omission | S-PSY (curated self-presentation; "no compatible reading" for なんとも思わんかった) vs the S-PSY rival (b) and my check | **Kept rivals [G]**, with S-PSY's strong form rejected. Within V02 she admits unease at Nozomi's leaving (P0094) and discloses her insult and its collateral harm (P0085-0090). She omits the advice act (OCC-008). 「遠くから見てただけ」 corresponds to V13's 「遠くから冷笑した自分自身」 (V13/S04/P0733): V13 confesses sneering, not mere watching. |
| D4 | Whether NATSUKI@V08–V09 knows Nozomi's jealousy | S-PSY (yes, V08–V09) vs S-PSY-NOZOMI (order [G]) | **Partly resolved.** The confession is at the Y3 summer camp (V13/S03/P0340), which V09 S04 narrates (camp runs to its last day, V09/S04/P0640-0747). So V08 states lack it. P0770 shows Nozomi confiding in her during the camp. Whether the confession precedes the last-day dispatch (P0756-0773) is [G]; it is likely [E]. |
| D5 | Pedagogy | S-PSY ("low", weak verbal coaching) vs S-REL-KANADE (inverted pedagogy) | **Both hold** (verified V09/S04/P0048-0060; V09/S05/P0130-0142). Her verbal coaching is vague and parodied, and she openly asks outclassing juniors to teach her. |
| D6 | Mock-politeness inhibitor | S-VOX M1 ("genuine anger" drops it) vs source | **Narrowed:** it persists in serious caretaking conflict (V09/S04/P0514; V08/S04/P0499, P0505). It drops in moral outrage (V08 Kanade; Y1 seniors, per S-VOX). |
| D7 | Touch roughness | S-VOX M3 (rough; soft touch would disconfirm) vs source | **Narrowed:** V02/S04/P0107 「優しく触れる」. Rough remains the default with juniors. |
| D8 | Yuuko's response to the V08 schedule correction | S-PSY-YUUKO ("rejects") vs source | **Resolved:** she resists, then reluctantly changes the schedule (V08/S04/P0517, Kumiko's reading). |
| D9 | Possessiveness scope | baseline (exclusivity pressure) vs S-REL F-14 | **Resolved:** V13/S03/P0255 generalises the irritation to Mizore and Nozomi. She also refuses Yuuko's double-date fantasy (P0264), but internally only. |
| D10 | Why she restrains Yuuko | V13 reading §15.2 (disclosure jurisdiction) vs S-REL-M-N F5 (factional allegiance) | **Kept both.** P0299 gives jurisdiction and belief-based reasons; P0300 gives the factional line. The text offers several reasons and ranks none. |
| D11 | Retirement-scene placement | S-PSY [D] | **Narrowed:** after the Kansai loss (V13/S01/P0010-0013). Relative to V09 S05 / V10 S01, [G]. |

## 5. Baseline errors in frozen artifacts (erratum candidates)

Frozen readings and checkpoints are not edited. Each erratum is routed to a mutable home. Ledger texts are in `INT-NATSUKI_LEDGER_CHANGES.md`; the monograph carries the corrected reading. The run's acceptance tranche should assign a reading-erratum register if one does not exist.

| ID | Frozen artifact and place | Error type | Correction | Evidence | Routed to |
|---|---|---|---|---|---|
| E-01 | `HIBIKE_V10_DEEP_READING.md` §3 table (l.125 "S10 \| Natsuki"), §13 ("Natsuki uses that sight to think…", "Her deeper fear…") | focalizer | S10 is Nozomi-focal. Natsuki's ethic and fear are utterances [A] carrying self-explanation [C]; Nozomi's guesses are [B] | V10/S10/P0003, P0035, P0116 | CS @POST-RETIREMENT/V10 (LC-CS-06); MONO §1, §18 |
| E-02 | same reading, revision near l.1088 ("Nozomi can now name positive feeling toward Yuuko", citing S10/P0028-P0035) | speaker | The spoken praise of Yuuko (P0030) is Natsuki's. Nozomi's own line is the tease at P0031, which Natsuki rejects (P0032) | V10/S10/P0030-0032 | REL V10 (LC-REL-05) |
| E-03 | `HIBIKE_V08_DEEP_READING.md` §24 | locator | V08/S04/P0470-P0530 → V08/S03/P0620-P0622 (「頼り方を知らない」; forced-rest pledge) | verified | CS @VP/V08 (LC-CS-04) |
| E-04 | `HIBIKE_V13_DEEP_READING.md` (Nozomi–Mizore evidence counting S03/P0290-P0297 as V13 evidence) | occurrence counting | A re-presentation of V02/S04/P0364-0369; only its added Natsuki interior is V13 evidence | V13/S03/P0290 「二年生の関西大会前」 | REL V13 (LC-REL-09) |
| E-05 | `HIBIKE_V13_DEEP_READING.md` §17.2 (possessiveness) | scope | Possessive irritation is group-scoped (P0255); "exclusivity pressure" is not supported | V13/S03/P0250-0266 | REL V13 (LC-REL-07) |
| E-06 | `HIBIKE_V13_DEEP_READING.md` §15.2 | rival omitted | Add the factional-allegiance reason (P0300) beside disclosure jurisdiction | V13/S03/P0298-0300 | REL V13 (LC-REL-08); MONO §21 |
| E-07 | `HIBIKE_V09_DEEP_READING.md` (recusal presented as strength; cites V09/S04/P0756-0773 only) | adverse evidence omitted | Nozomi identifies the dispatcher, calls it 過保護, and refuses both channels (P0782-0789) | verified | REL V09 (LC-REL-04) |
| E-08 | `HIBIKE_V09_DEEP_READING.md` ("trusted counterpart with permission to override her") | overstatement | Standing contested in the scene (P0495, P0499) and ratified later | V09/S04/P0489-0520 | REL V09 (LC-REL-03) |
| E-09 | `HIBIKE_V02_DEEP_READING.md` §4.23 (per S-PSY; not re-opened by me) | state conflation risk | Accurate as Natsuki's V02 self-account. It must not be read as a fact about Y1 (OCC-008) | V02/S04/P0102; V13/S02/P0726-0732 | CS @V02 (LC-CS-02) |
| E-10 | `HIBIKE_V12_DEEP_READING.md` and V11–V12 checkpoint | omission | No Natsuki entries, although V12/S02 carries a substantive uni-Y1 state | V12/S02/P0276-0349, P0671-0739 | CS new @UNI-Y1/V12 (LC-CS-09) |

Mutable-ledger errors (not frozen, so corrected directly by change entries):
- CS @V02 "spectator" (LC-CS-02);
- CS YUUKO@V13 "until Natsuki forcibly creates permission" (LC-CS-10);
- REL Natsuki<->Mizore "low-pressure and literal" (LC-REL-06);
- REL V09 "standing to force Yuuko to rest" (LC-REL-03);
- REL V13 "exclusivity pressure" (LC-REL-07);
- REL KANADE_NATSUKI@V08 causal clause (LC-REL-02);
- BEH V08 "Natsuki→Kanade: confrontation/restraint" (LC-BEH-02).

## 6. Qualification recommendation (initiation §5.5.1)

**Recommendation:** `QUALIFIED_PENDING`, **project-local Tier A**, bounded as stated below. The draft is `simulation_readiness: draft_unvalidated` until independent review and sealed testing.

**Deciding evidence (from evidence, not prominence).**
1. **Focal interior.**
   - Dense Natsuki-focal interior across V13 S01–S05 (retirement, Y1/Y2 recollection, graduation, post-graduation) and V14 S07 (university).
   - Convergent external focalization across V01–V12 (Kumiko chiefly; also Riko, Takuya, Haruka, Nozomi, Yuuko, Kanade).
2. **All five Tier A contexts are evidenced.**

   | Context | Evidence |
   |---|---|
   | Ordinary | V13 S02–S05; V12 S02; V14 S07 |
   | Stressed | Y1 confrontation (OCC-009); Kanade crisis (OCC-043); fever (OCC-047); solitary grief (OCC-079) |
   | Intimate | Yuuko (OCC-051, -075, -080, -082/083); Nozomi (OCC-008, -048, -060); Mizore (OCC-025, -070, -071) |
   | Competitive | V01 audition (OCC-017); V08 audition and first A (OCC-043/044); Kansai (OCC-053) |
   | Institutional | VP (OCC-031–034, -038, -047, -049, -050) |

3. **Cross-state behaviour links back.** V13 recollections date and explain V02–V09 behaviour:
   - the push (OCC-008) explains V02 「罪滅ぼし」;
   - the Asuka debt (OCC-010/030) explains VP acceptance;
   - the camp confession (OCC-048) explains the V09 dispatch.

   This lets the model state knowledge per state instead of backporting.
4. **Mechanisms.** Each core mechanism (NM1–NM8) has at least two distinct supporting occurrences and at least one recorded counterexample or boundary. Several boundaries were sharpened by verification (R04, R08, R21, R25).

**Largest gaps** (evidence gaps, not limitations):
- No real-time interior for any V01–V12 event. V13 interior is retrospective and self-critical, so it can colour earlier states.
- No focal competitive or euphonium-practice interiority.
- Family is thin (mother only; one address form).
- University rests on V12/S02 (external) and V14/S07 (focal) only.
- No Natsuki-side interior toward Kanade.
- The V07 soli designation shows no Natsuki reaction in any inspected window.
- The V02/V03 interior is unresolved: rival readings of the V02 self-account; V03 wish to play nationals [G].

**Bounds on the tier.** Tier A applies to V13-anchored states and to state-addressed simulation with the knowledge tables. Simulations set in V01–V12 must use the external-evidence profile and must not voice V13 self-theory.

**Next review trigger.** Any of:
- independent Reviewer A/B review of this draft;
- the run's sealed tests;
- any newly located source passage that changes the V02 or V09 knowledge states (D3, D4);
- the acceptance tranche's decision on errata E-01 to E-10.

**Roster census (A2).** S-RC also lists Natsuki as Tier A, but under its own census definitions, so I did not use it as a deciding input. It agrees with this recommendation and names the same two gaps: V13 sampling under A1, and the loss of V10/S10 as interior evidence.

**Named-subject check (handoff §15.6).**
- **Scope:** every reference to a person in monograph §§3–23, and the situation column of the occurrence register above. Scanned in full by the author at drafting; an independent check is pending.

| Reference | Classification | Action |
|---|---|---|
| "the Y1 third-years" (OCC-009) | JUSTIFIED_ROLE_REFERENCE | Group referent; no individual named in the cited windows |
| "an uninvolved peer" threatened with punishment (V13/S02/P0766-0775) | JUSTIFIED_ROLE_REFERENCE | Hypothetical referent |
| Collateral harm in the V02 retelling | was AMBIGUOUS_REFERENT | Named in the retelling (V02/S04/P0090) as Riko and Takuya (Gotou); kept named |
| "Takuya, Gotou" listed as two peers (draft monograph NM1) | INCORRECT_IDENTITY_OR_ATTRIBUTION | Corrected before hashing: Takuya is addressed by the surname 後藤; one person |
| "Outsiders read it as rudeness" (NM9) | UNNECESSARY_GENERICIZATION | Corrected to Riko and Takuya |
| her mother; an older cousin; "the juniors" who call her いい人 (V13/S04/P0713, reported by Yuuko) | JUSTIFIED_ROLE_REFERENCE | Unnamed in the cited windows |
| imagined boyfriend of Yuuko's (V13/S03/P0252-0254) | JUSTIFIED_ROLE_REFERENCE | No referent exists |
| "another specialist" (Kaori's address forms) | JUSTIFIED_ROLE_REFERENCE | Participant role (AUD-KAORI), not a character |
| Focalizer of V04/S12 | AMBIGUOUS_REFERENT | Recorded as "Gotou" by one specialist and "Takuya" by another; unified as Takuya (Gotou) |

No SOURCE_REQUIRED_ANONYMITY or KNOWLEDGE_BOUNDARY_REQUIRED cases arose.

## 7. Was Natsuki treated principally as a component of another character's development?

**Answer: agree, with qualification.** The agreement is localised to V01–V12. The V13 and ledger treatment is largely autonomous.

- **Autonomous treatment (the qualification).**
  - The CHARACTER_STATE ledger keeps Natsuki-owned states from V01 through V14.
  - The V13 deep reading models her in her own right: pseudo-neutrality, the collateral-harm brake, the motive-purity blind spot, disclosure jurisdiction.
  - The behaviour, music and institutional ledgers carry V13 ordinary calibration.

  S-PSY reached the same judgment (§3.14).
- **Componentisation (the agreement).**
  - The V01–V12 deep readings retain her mostly where she serves another arc: Kumiko's observer and brake models, Kanade's arc (V08), Yuuko's arc and succession (V09).
  - The V12 reading has no Natsuki at all, although V12/S02 has a substantive scene (OCC-087/088).
  - Material that is hers was not retained:
    - the Tomoe exchange (OCC-040);
    - the Hazuki comfort (OCC-041);
    - her Y2 forward investment (OCC-029);
    - the adverse reception of her V09 recusal (OCC-049);
    - her competence vector and pedagogy limits.
- **Reverse componentisation.** S-PSY-YUUKO notes, and I agree on the verified V13/S04 passages, that the baseline's V13 arc frames her partly as the instrument that exposes Yuuko's hidden dependence. The CS YUUKO@V13 phrase "until Natsuki forcibly creates permission" makes Natsuki a function of Yuuko's need, against the source's motive-owned framing (OCC-051, -075).
- **Integration failure.** Even where the baseline is autonomous, V13 revelations are not linked back to V02–V09 knowledge states:
  - the push behind V02 「罪滅ぼし」;
  - the camp confession behind the V09 dispatch;
  - the Y2-onward restraint of Yuuko.

  That linking is the main integration contribution of this draft.

## Revision 0.2 (2026-12-06)

This section is appended for the revision round. Sections 1–7 above are the record as reviewed. They are not rewritten. Where a row, erratum or table entry below differs from the text above, this section supersedes it for draft 0.2 of the monograph (`HIBIKE_NATSUKI_CHARACTER_MONOGRAPH.md`, `version: '0.2'`). The reviewed copies are preserved beside this file:

| Preserved file | SHA-256 |
|---|---|
| `HIBIKE_NATSUKI_CHARACTER_MONOGRAPH_v0.1_REVIEWED.md` | ea18fa3216de1e8eec85f4e589ae17a28eca2c043ff6b85d7ab070cfbdba988c |
| `INT-NATSUKI_RECONCILIATION_v0.1_REVIEWED.md` | 640958f117d5fb07febc7d654beb050801ee07ac07ec6620378a3622934060fd |
| `INT-NATSUKI_LEDGER_CHANGES_v0.1_REVIEWED.md` | adddf16bec2c1ab3394798646d024a96ff048d27038cd08f0420d33d1f537501 |

### R0.2-1. Receipt addendum

**Instructions read, with hashes verified before use.**

| File | SHA-256 |
|---|---|
| `packets/REVISION_ROUND.md` | 6a7ed202df8eef1198bd849d45f1691c641418ccec7b9057cc92edb7fe4cdf9c |
| `packets/AMENDMENT_A3.md` | f9b76c8a2267a8d80079a9f47c710012da460bcb9b84d7e63f88f1f26a12f642 |
| `packets/AMENDMENT_A4.md` | f4c38a14cb5e236693e550ec2b47ee1f2ae88b06f63c32d82a781808f9514fb8 |

**Reviews read in full, with hashes verified.**

| File | Review | Verdict | SHA-256 |
|---|---|---|---|
| `findings/REV-F-NATSUKI.md` | fidelity | PASS_WITH_REQUIRED_REVISIONS | a11126204175d8a39a0823bbac836edbeba6fe2480d0f6cc0075e7150d5bb463 |
| `findings/REV-X-NATSUKI.md` | adversarial and name-reference | PASS_WITH_REQUIRED_REVISIONS | cba06738ea24d631a47921c37ef762b503d7bb355615c9ebb845c8334424688b |
| `findings/REV-S-NATSUKI.md` | self-containment | PASS_WITH_REQUIRED_REVISIONS | b8c4bd12f52e47eb51f8f149732b2ae9ed83f1e7ce2266ddbb0af05e17c21af0 |

The reviewed draft's hash (ea18fa32…) matched the hash the reviews name.

**Other inputs this round.**
- My own three v0.1 files.
- Source paragraphs, within the A4 bound (below).
- My working record for this round shows no other input opened.
- `coordinator/`, `probes_custody/`, the web and git were not opened. No other participant's draft or scratch folder was opened.

**A3 statement for this round.**
- All helper scripts and intermediate files were kept in `_scratch/INT-NATSUKI/`. This includes the reader, the search helper, both logs and the draft parts.
- The runtime's shared session scratchpad was not listed, opened or used in this round.
- My earlier A3 answers, in the Receipt above, stand unchanged.

**Source reading under A4.** Each window was centred on a cited, contested or load-bearing locator, with at most about five paragraphs on each side. Windows of the earlier round are listed in §1 and are not repeated here.

| Volume / section | Ranges read (paragraphs) | Count | Centred on |
|---|---|---|---|
| V13/S02 | 585-595; 715-724; 742-747; 750-761; 766-773 | 47 | the Y1 meeting (RF-07); P0720 (RX-01); P0744-0745, P0747, P0752-0756, P0769-0773 (RF-01, RX-02, RX-08) |
| V13/S04 | 441-449; 725-734; 736-747; 753-762 | 41 | P0445 (RX-04); P0729-0733 (RX-06, RX-07); P0738-0747 (RF-05); P0757-0760 (RF-04) |
| V13/S05 | 27-32 | 6 | Q13 endpoint (RF-03) |
| V13/S03 | 288-294; 338-343 | 13 | P0291 (RF-10); P0340-0342 (camp confession) |
| V08/S04 | 1194-1204; 1225-1231 | 18 | P1197-1203 (RF-02, RX-03); P1229-1231 (RX-07) |
| V08/S02 | 266-270; 442 | 6 | P0269 (public VP greeting, XO-03); P0442 (contrabass year, RF-09) |
| V09/S04 | 494-501; 784-790 | 15 | P0496/P0500 (RX-05, N-02); P0786-0789 (RX-05) |
| V10/S10 | 7-10; 26-30 | 9 | P0007-0010 (RS-04); P0026 (dry laugh) |
| V12/S02 | 342-347 | 6 | P0343 speaker (RS-06) |
| **Total** | | **161** | |

Two windows were re-read at the end to check the wording of the state model: V09/S04 494-501 (again) and V09/S04 745-749 (inside an earlier window). Both checked locators already cited.

**Disclosure.** In V13/S02 (P0742-0773) and V13/S04 (P0725-0762), adjacent windows were each centred on a separate cited locator. Each window was within the bound. Their union, however, forms a contiguous stretch longer than a single window allows. I record this rather than treat the union as compliant.

**Name and term searches** (33 in total; each hit shown as a search line of 60–80 characters):
- **Dating:**
  - 二年生の関西大会前 and おこがましい (V13/S03);
  - 卒業式, and ノーカン / 子犬 (V10/S13);
  - month and season terms (V10/S12);
  - 府大会 and 全国大会 (V03, V13).
- **Roles and years:**
  - Ｂ (V13/S03);
  - 軽音部 (V13/S02);
  - 副部長 (V08);
  - name–instrument and name–year co-occurrence patterns for the orientation primer (V01–V03, V07–V08);
  - 久石奏, 黄前久美子 and 小日向夢 (V08–V09);
  - 和歌山 (V14/S07).

Where a claim rests only on a search line, the monograph says so ("search line").

**Could not be checked under the bound** (recorded as limits; the reading was not widened):
- why Nozomi's Y2 return had to pass through Asuka;
- the reason for Asuka's V03 absence;
- the content of Nozomi's V09 talk with Kumiko;
- Yume's school year; the roles of Satsuki and Niiyama-sensei;
- Natsuki's address forms for Hazuki, Midori and Motomu;
- a line to Mizore longer than the 「なー」 echo;
- the exact V10/S12 paragraph date of the internal ensemble round (the section opens in October);
- Natsuki's first person in chat [G].

### R0.2-2. Occurrence register: amendments and new rows

**Amended rows.**

| ID | Amendment | Review item |
|---|---|---|
| OCC-NATSUKI-007 | Locator extended to V13/S02/P0585-0604. Situation relabelled: a club meeting at which a third-year rebukes the first-years from Minami Middle School. Silent; bites her lip; feels closer to the third-years (verified P0585-0592). It is **not** an A-member meeting. Ver.: V (P0585-0595) | RF-07, RS-04 |
| OCC-NATSUKI-009 | Situation revised. A deliberate opening insult (P0744-0745, P0747), then argument in a polite shell (P0752-0760). Freezes when a senior names her low-brass year-mates as a group and says someone may quit in her place (P0766-0773). "An uninvolved peer" is withdrawn. Ver.: V (P0742-0747, P0750-0761, P0766-0773) | RF-01, RX-02, RX-08, N-01 |
| OCC-NATSUKI-022 | Marked as a **retelling** of OCC-009 for the insult and its harm. It is not independent support for NM1 | RF-01 |
| OCC-NATSUKI-029 | "Silent tears" → "eyes blur briefly; ears redden" (P1070-1072). Trigger: Takuya's 来年 line (P1069) | O-08, O-06 |
| OCC-NATSUKI-043 | Ver.: V (P1194-1204, P1225-1231); the rest S. Adds spoken 私 and です/ます to Taki (P1197, P1203), and 失礼 for the thrown audition (P1229) | RF-02, RX-03, RX-07 |
| OCC-NATSUKI-047 | Locators: others plus Niiyama-sensei care for the collapsed junior (P0495-0496); Tomoe for Yume and trumpet matters (P0500). Verified | RX-05, N-02 |
| OCC-NATSUKI-049 | Reception is **ambivalent**: Nozomi says the dispatcher should have come herself (P0786), and that kindness from Natsuki now would be hard to bear (P0789). The second confirms Natsuki's appraisal | RX-05 |
| OCC-NATSUKI-055 | "Visible tears" → "sniffling, red nose" (S) | O-08 |
| OCC-NATSUKI-057 | P0025 is a first-person narration line, not a written self-statement | RF-03 |
| OCC-NATSUKI-061 | V10/S12 opens in October after the retirement (P0001; ensemble preparation P0007, search lines). State: RETIRED | RX-10 |
| OCC-NATSUKI-062 | The letter is written on the eve of graduation (P0002). The puppy film is Yuuko's counter-tease on graduation morning; Natsuki answers 「ノーカン」 (P0064-0068; search lines). State: GRAD | RX-10, N-05, O-08 |
| OCC-NATSUKI-083 | Ver.: V (P0736-0747, P0753-0762). Want: to be one-and-only; denied aloud (P0757), admitted in narration (P0758). Yuuko's choice (P0760) answers it. Yuuko argues by effect and denies sainthood (P0738, P0740, P0747); she does not call Natsuki いい人 | RF-04, RF-05 |
| OCC-NATSUKI-085 | Q13 is what she *would* write, a counterfactual represented thought. The second clause is parenthesised (P0028-0032, verified) | RF-03 |

**New rows.** Ver. R = located by a reviewer and not re-read by me. These rows support context, voice and ordinary-life entries only. No mechanism rests on an R row alone.

| ID | Locator | Foc. | Situation (one line) | Maps | Re-presentations | Ver. |
|---|---|---|---|---|---|---|
| OCC-NATSUKI-091 | V08/S02/P0266-0270 | Kumiko | Public VP greeting: full name, euphonium, joined in high school, 「うちみたいなやつも多い」; tsukkomi on Yuuko (P0267) | REV-F extra sample 4; REV-X XO-03 | — | V |
| OCC-NATSUKI-092 | V09/S03/P0598-0600 | Kumiko | Mock-polite 「…ないんですかねぇ」 to Yuuko; swimsuit choice | REV-F O-02, extra sample 6 | — | R |
| OCC-NATSUKI-093 | V09/S03/P0617 | Kumiko | High-fives Hazuki and Reina | REV-F O-03 | — | R |
| OCC-NATSUKI-094 | V03/S03/P0725-0733 | Kumiko | Gag-gift tip; 「アンタならやれる」 to Kumiko; 高坂さん | REV-F O-05; REV-X XO-04 | — | R |
| OCC-NATSUKI-095 | V04/S04/P0049-0052 | Midori (section) | Low-brass lunch; teases Riko | REV-X CX-14 | — | R |
| OCC-NATSUKI-096 | V04/S11/P0095-0100, P0131-0136 | not checked | Class crepe stall; teases Yuuko | REV-X CX-14; REV-F extra sample 3 | — | R |
| OCC-NATSUKI-097 | V10/S09/P0049-0053 | not checked | Chops on Satsuki's and Hazuki's heads | REV-X CX-14; REV-F extra sample 8 | — | R |
| OCC-NATSUKI-098 | V10/S11/P0019-0024 | Riko | Remark on Riko and Takuya's long-distance relationship; Riko reads the teasing as consideration | REV-X CX-14; REV-F extra sample 9 | — | R |
| OCC-NATSUKI-099 | V14/S13/P0041 | speaker not fixed | Later members' 「アクセル役とブレーキ役」 model of the pair | REV-F O-04, extra sample 10 | — | R |
| OCC-NATSUKI-100 | V14/S14/P0023 | Kumiko | Reported remark that Gotou and Riko will marry sometime | REV-F extra sample 11 | — | R |
| OCC-NATSUKI-101 | V12/S03/P0570; V12/S04/P0355, P0443 | Kumiko | Re-presentations: Kanade's competence theory; Kanade's self-protection remark recalled; the ability-only rule recalled | REV-X CX-09, XO-08; REV-F O-01 | re-presents OCC-043 for P0355 and P0443 | R |

### R0.2-3. Reconciliation register: revised rows

Columns as in §3. Only changed cells are given.

| Row | Change | Disposition (revised) | Trans. (revised) | Evidence | Review item |
|---|---|---|---|---|---|
| R01 | **Split.** The escalation half is supported by OCC-009 (Y1, deliberate, cost on herself) and OCC-043 (V08). The brake half has one occurrence, OCC-009 (P0766-0773): an involuntary freeze after an explicit threat, resolved by Asuka. OCC-022 is a retelling and is removed from support. The v0.1 count was my error | escalation: INDEPENDENT_CONFIRMATION; brake: MATERIAL_CORRECTION of my v0.1 count | escalation PRESERVE (OBSERVED, n=2); brake DOWNGRADE to CANDIDATE_POLICY, valid Y1 | V (V13/S02/P0744-0745, P0754, P0756, P0766-0773; V08/S04/P1194-1204, P1225-1231) | RF-01 (escalation narrowing declined in part), RX-08 |
| R02 | Competing motives added: half-indifference (V13/S04/P0726); effort-deficit premise (V13/S03/P0166, search line); affront at a thrown seat (V08/S04/P1229). V13/S03/P0122 re-presents OCC-017 and is not independent. Non-resentment is scoped to states where she judges her effort insufficient. The Y3 invested-loss case is untested | INDEPENDENT_CONFIRMATION + ADDED_CONTEXT + RIVAL_INTERPRETATION | STRENGTHEN → PRESERVE (scoped) | V (P0726, P1229) | RX-07, RF-01 |
| R03 | Rival added: conflict avoidance, with Nozomi already broken before the counsel (V13/S02/P0720). Her causal role is her own retrospective attribution [C]. The rule is recipient-scoped: it does not protect Yuuko from her (V13/S02/P1036-1039, R) | INDEPENDENT_CONFIRMATION + ADDED_CONTEXT + RIVAL_INTERPRETATION | STRENGTHEN (scoped) | V (P0720, P0725-0732) | RX-01, RF-06, RX-09 |
| R05 | Disconfirmer added (accepting a specific kind act as kindness without discount). Yuuko does not call her いい人: she argues by effect and denies sainthood (V13/S04/P0738, P0740, P0747). Endpoint rival: absorption of Yuuko's 「身勝手な理屈」 (P0738) [E] | INDEPENDENT_CONFIRMATION + RIVAL_INTERPRETATION | PRESERVE | V | RF-05, RX-11, XO-09 |
| R06 | Split into NM6a (bodily-load override of Yuuko in office; OBSERVED) and NM6b (drawing out Yuuko's concealed feeling; one scene, CANDIDATE). "Contest-then-concede in both directions" is retracted. Recipient named as Yuuko | INDEPENDENT_CONFIRMATION (NM6a) + RIVAL_INTERPRETATION (NM6b) | STRENGTHEN (NM6a); OPEN (NM6b) | V (V09/S04/P0489-0520; V13/S04/P0441-0449) | RX-04, RS-07, N-04 |
| R07 | Attribution corrected: P0496 = others plus Niiyama-sensei; P0500 = Tomoe. Reception is ambivalent (P0786 vs P0789), not a counterexample | INCREASED_SPECIFICITY + ADDED_CONTEXT (ambivalent reception) | PRESERVE as CANDIDATE_POLICY | V (P0494-0501, P0784-0790) | RX-05, N-02 |
| R08 | V03: "eyes blur briefly", not tears. V09/S05: sniffling (S). Added: blurred vision at Yuuko's choice (V13/S04/P0762) | INDEPENDENT_CONFIRMATION + NEW_EVIDENCE | PRESERVE, qualified | V (P0762) | O-08, XO-06 |
| R09 / D3 | The claim that V13/S04/P0733 corrects 「遠くから見てただけ」 is withdrawn. The referent of the 冷笑 clause is [E]/[G], most plausibly the Y2 effort climate (P0727-0728). The only established tension between the V02 account and V13 is the omitted counsel (V13/S02/P0726-0729). D3 keeps both rivals [G] | RIVAL_INTERPRETATION | OPEN | V (V13/S04/P0725-0734) | RX-06, N-03 |
| R16 | The endpoint is a counterfactual represented thought ("what she would write for Q13"), not a text. The second clause is parenthesised | INDEPENDENT_CONFIRMATION + INCREASED_SPECIFICITY | PRESERVE | V (V13/S05/P0027-0032) | RF-03 |
| R19 | P0025 is a narration line; written 私 rests on V13/S02/P0019 alone (S). Spoken 私 with です/ます to Taki in an official frame (V08/S04/P1197, P1203). うち in the public VP greeting (V08/S02/P0269). The 私 tier is now n=2 scenes; selector: formal address to a teacher or a non-intimate senior | INCREASED_SPECIFICITY + NEW_EVIDENCE | PRESERVE (CANDIDATE_POLICY) | V (V08 sides) | RF-02, RF-03, RX-03 |
| R21 | The inhibitor is rank-conditioned. Toward seniors in moral outrage the polite shell persists as insolence (V13/S02/P0752-0760). It drops toward a junior in fury (V08 Kanade). The v0.1 disconfirmer is met by the Y1 scene | NEW_COUNTEREXAMPLE (to my v0.1 inhibitor) | REVISE | V | RX-02 |
| R31 | The "push" is her retrospective self-attribution [C]; objective causality [G]. Nozomi quit days later with the departing group. 罪 attaches to her contentment with Nozomi's momentary smile (P0731-0732) | INDEPENDENT_CONFIRMATION + RIVAL_INTERPRETATION | STRENGTHEN → PRESERVE with rival | V (P0712, P0720, P0725-0732) | RF-06, RX-01 |
| R36 | **Downgraded.** The baseline phrase is not shown false. Natsuki's own framing (自己満足, V13/S04/P0445) and a rival motive (privileged access to Yuuko's concealed fragility, P0445-0448 [E]) are added beside it | MATERIAL_CORRECTION → ADDED_CONTEXT + RIVAL_INTERPRETATION | REVISE → PRESERVE + ADD | V (P0441-0449) | RX-04 |
| R37 | Her direct thanks to Yuuko (P0569) dates the change to **GRAD**, not RETIRED | NEW_EVIDENCE | PRESERVE (state corrected) | V | RX-10, RS-03 |
| R40 | Reception is ambivalent, not adverse: complaint (P0786) versus refusal of her coming (P0789); the appraisal behind the recusal is confirmed | NEW_EVIDENCE (ambivalent reception) | REVISE (ambivalence added) | V (P0784-0790) | RX-05 |
| R53 | Locator of 「二年生の関西大会前」 corrected from P0290 to **P0291** | MATERIAL_CORRECTION (occurrence counting) | REVISE | V (search line and window P0288-0294) | RF-10 |

### R0.2-4. Errata: revised entries

| ID | Revision |
|---|---|
| E-04 | Evidence locator: V13/S03/**P0291** 「二年生の関西大会前」 (not P0290) |
| E-07 | Error type "adverse evidence omitted" → **"reception evidence omitted"**. Correction: Nozomi identifies the dispatcher and calls it 過保護. Her reception is ambivalent. She says the dispatcher should have come herself (P0786). She also says kindness from Natsuki would be hard to bear now (P0789), which confirms Natsuki's appraisal |
| E-09 | Correction narrowed. The V02 account is accurate as a self-account, and must not be read as a Y1 fact. The established Y1 tension is the omitted counsel only (V13/S02/P0726-0729). V13/S04/P0733 is **not** cited as a correction (referent [E]/[G]) |

### R0.2-5. Qualification and named-subject table: updates

**Qualification.** The recommendation is unchanged: `QUALIFIED_PENDING`, project-local Tier A, bounded.
- **Mechanism statement corrected.** Most core mechanisms (NM2–NM5, NM6a, NM8) have at least two distinct supporting occurrences. The NM1 brake and NM6b rest on one occurrence each and are CANDIDATE_POLICY; NM7 stays CANDIDATE_POLICY.
- **Gaps revised.**
  - Removed: "The V07 soli designation shows no Natsuki reaction". The designation is unlocated and has been deleted from the monograph.
  - Added: the Y3 invested-loss case for NM2 is untested.
  - Added: UNI-state overrides and life-choice counsel have no evidence.
- **"External-evidence profile"** is replaced by a concrete rule (monograph §18 preamble): V01–V12 states use only her words and actions [A] and others' readings [B].
- **Next review trigger.** Draft 0.1 has received its three reviews. Draft 0.2 awaits review; no sealed test has been run.

**Named-subject table.**

| Reference | Classification (revised) | Action |
|---|---|---|
| "an uninvolved peer" (V13/S02/P0766-0775) | UNNECESSARY_GENERICIZATION, with a knowledge-boundary note (was JUSTIFIED_ROLE_REFERENCE) | The threat names her low-brass year as a group (P0766). The would-be quitter is an unnamed 誰か (P0769); in-scene the victim is unspecified. The V02 retelling names Riko and Takuya (V02/S04/P0090) (N-01) |
| "Yume monitoring to Tomoe" (V09/S04/P0496) | INCORRECT_IDENTITY_OR_ATTRIBUTION | Others plus Niiyama-sensei at P0496; Tomoe at P0500 (N-02) |
| Referent of the 冷笑 clause (V13/S04/P0733) | AMBIGUOUS_REFERENT | Marked [E]/[G], with both readings (N-03) |
| "A peer leader" (NM6 trigger) | UNNECESSARY_GENERICIZATION | Named as Yuuko; transfer to other peers untested (N-04) |
| Yuuko's letter placed in RETIRED | KNOWLEDGE_BOUNDARY_REQUIRED | Moved to GRAD (V10/S13/P0002) (N-05) |
| Kumiko's いい人 label | JUSTIFIED | Locator V13/S04/P0504 added (N-06) |
| "Midori" as the contrabass junior whose guitar chills her (V13/S02/P0976-0981) | AMBIGUOUS_REFERENT, resolved by cross-volume inference | Role reference used. The identification is an inference [E]: Midori was the only contrabass player in the year below until Motomu joined (V08/S02/P0442, verified) (RF-09) |
| "the A-member meeting" (OCC-007) | INCORRECT_IDENTITY_OR_ATTRIBUTION (event type) | Relabelled as the club meeting at which a third-year rebukes the Minami first-years (RF-07) |
| "Yuuko calls her いい人" | INCORRECT_IDENTITY_OR_ATTRIBUTION | Yuuko removed from the list (RF-05) |

The other §6 entries stand (N-07).

### R0.2-6. Disagreements: revised entries

| # | Revision |
|---|---|
| D3 | Both rivals kept [G]. The V13/S04/P0733 correction claim is withdrawn (R09). |
| D6 | The inhibitor is by rank. Toward seniors in outrage the polite shell persists (V13/S02/P0752-0760). It drops toward a junior in fury (V08 Kanade). It persists as pressure in caretaking conflict with Yuuko. |
| D12 (new) | **RF-01 vs the source on the escalation scope.** REV-F asks to narrow NM1 escalation to V08. **Resolved from source, partly declined:** the Y1 escalation was deliberate and its cost fell on her (V13/S02/P0744-0745, P0754, P0756, P0773). Escalation stays OBSERVED with n=2. The brake is downgraded as REV-F asks. |
| D13 (new) | **Reception of the V09 proxy.** The v0.1 reading was adverse; REV-X reads ambivalence. **Resolved from source** (P0786, P0789): ambivalent, with the appraisal confirmed. |
