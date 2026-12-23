---
title: "Targeted evidence record and remaining queue"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: macrp_targeted_evidence_record
status: draft_noncurrent
authority_state: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
run_id: COTE-MACRP-R-2026-12-A
source_boundary: Y3V05
created_at: '2026-12-22'
---

# Targeted evidence check of the corrections queue (MACRP-T)

Character authors reported points where the repository seemed to disagree with the Japanese novels. I checked each point against the cited passage and its surroundings, and split points that made several claims. This gives 71 decisions. The queue was right about many things, but not all: 16 times the repository was already correct, and 10 times the difference is only one of emphasis.

Most faults are in closed Year 1 and Year 2 documents. Those are not rewritten, so this file is where the correction lives. Five edits to current Y3V05 documents are proposed at the end. I changed no repository file.

| Result | Count |
|---|---|
| `REPO_CORRECT` | 16 |
| `REPO_ERROR` | 8 |
| `OVERSTATED` | 16 |
| `OMISSION` | 16 |
| `EMPHASIS_ONLY` | 10 |
| `SOURCE_CONTRADICTION` | 4 |
| `UNRESOLVED` | 1 |

Three limits apply. I reread passages, not whole volumes. A statement that something was "not found" rests on searches of the repository text. I did not check the claim that Sakayanagi's view in T06c goes back to her childhood; the Year 1 speech is enough to decide that row.

## Short names used below

| Name | Document |
|---|---|
| `Y1_V..`, `Y2_V..`, `V00` | The deep reading of that volume |
| `CORE_Y2`, `RIVALS_Y2`, `INST_Y2` | Year 2 character ledgers: class relational core; rivals and leaders; institutional actors |
| `ORDINARY_Y2`, `RULES_Y2` | Year 2 ledgers: ordinary life and counter-curriculum; institutional rules |
| `PROTOCOL_Y2` | Behavioral reconstruction protocol through Year 2 |
| `ADULTS_V5`, `TRACKER_V5`, `POLITY_V5`, `CLAIMS_V5` | Y3V05 ledgers: adults and institutions; handoff question tracker; class polity; longitudinal claims |
| `STATES_V5` | `COTE_Y3_V05_QUESTION_STATES.json` |
| `F_REVIEW`, `F_DELTA`, router | Eligibility review, eligibility supplement and evidence router of this run, beside this file |

## All items

Numbers in brackets after an action refer to the corrections at the end.

| Id | Claim | What the source shows | Result | Touches | Action |
|---|---|---|---|---|---|
| T01 | `TRACKER_V5` and `STATES_V5`, Y1H-021 `ANSWERED_BY_DEVELOPMENT`: "earlier findings are carried forward". Behind it, `RIVALS_Y2`: "Loyal opposition becomes a second brain" | He does become a dissenter in Year 2. It does not last. He picks attendees who agree with him (`COTE:Y2V12.5:spine20:para0602`–`para0612`), silences Watanabe (`COTE:Y2V12.5:spine20:para0839`), and gives way when Ichinose rebukes him (`COTE:Y2V12.5:spine20:para0884`–`para0904`). Later he says nobody in the class contradicts her any more (`COTE:Y3V03:spine18:para0173`), though he still doubts the alliance in private (`COTE:Y3V03:spine18:para0179`–`para0195`). | `OVERSTATED` | Kanzaki portrait; Y1H-021 | `CORRECT_CURRENT_DOCUMENT` (4, 5) |
| T02a | `PROTOCOL_Y2` table: Himeno "unprofiled in current ledger", `STRUCTURAL_ONLY`; Calibration 22 leaves open whether she would speak first | The source gives her a voice and an inner life: blunt speech and a quick retort (`COTE:Y2V09:spine14:para0442`–`para0449`), her own reasons (`COTE:Y2V09:spine14:para0477`–`para0484`), a private walk home (`COTE:Y2V09:spine14:para0654`–`para0709`), and a narrated failure to object (`COTE:Y2V12.5:spine12:para0321`–`para0351`). | `OMISSION` | Himeno portrait and model | `RECORD_ONLY` |
| T02b | `F_REVIEW` omits a Year 3 mention of Himeno | She is named as class D's VIP among the survivors (`COTE:Y3V03:spine21:para0014`, `COTE:Y3V03:spine21:para0021`). It is a mention, not a scene. | `OMISSION` | Himeno eligibility; no change of outcome | `RECORD_ONLY` |
| T03a | `Y2_V05` §9.1: "returns to Airi’s desire to change her public presentation", citing spine12 0285–0365 | Airi is absent. Haruka talks to Kiyotaka about Kei and about the café, and calls Airi an uncut gem (`COTE:Y2V05:spine12:para0285`–`para0353`). The wish in this passage is Haruka's. | `REPO_ERROR` | Airi and Haruka portraits | `RECORD_ONLY` |
| T03b | Queue: repository reads the costume parcel as addressed to Haruka. Not found. `Y2_V07` says "Airi’s unused maid outfit" | The parcel is addressed to Kiyotaka and sent by a shop (`COTE:Y2V07:spine16:para0196`–`para0200`). Haruka recognises the outfit she was to wear to match Airi's (`COTE:Y2V07:spine16:para0208`). There is no message and the meaning is left open (`COTE:Y2V07:spine16:para0209`–`para0232`). | `OVERSTATED` | Haruka, Airi, Miyake portraits | `RECORD_ONLY` |
| T04a | Contract §3 token `TSUKISHIRO`; no given name anywhere in the repository | He introduces himself as 月城常成 (`COTE:V00:spine12:para0409`). The official Year 2 guidebook prints the reading Tokinari (p. 105). | `OMISSION` | Tsukishiro package name | `DEFER` (naming decision, see T22a) |
| T04b | "Yagami Takuya" used throughout | Attested: 八神拓也 (`COTE:Y2V01:spine13:para0470`). | `REPO_CORRECT` | None | `NONE` |
| T04c | `Y2_V05` E043 records Yagami's prior knowledge of Kushida but not that he and she never shared a past | The narration says so already in Y2V05 (`COTE:Y2V05:spine12:para0617`–`para0625`). The Y3V02 readings are right that only the listener's knowledge is new there (`COTE:Y3V02:spine14:para0647`–`para0676`). | `OMISSION` | Yagami, Kushida portraits | `RECORD_ONLY` |
| T05a | Queue: Kiryūin's given name unrecorded. The repository already has "Fuka" | 鬼龍院楓花 is attested (`COTE:Y2V11:spine12:para0476`, `COTE:Y2V04:spine18:para1132`). I found no text calling it unrecorded. | `REPO_CORRECT` | None | `NONE` |
| T05b | Queue: `Y1_V05` "spine:45" does not exist | It is a documented numbering difference. The Year 1 source map gives Volume 5 an offset of −1, so artifact spine 45 is source spine 44; the file name `part0043.html` is right. | `REPO_CORRECT` | Router: use the offset table below | `NONE` |
| T05c | `Y2_V11`: Amasawa's "attack is partly staged rather than a clean attempt at victory" | What she faked was not knowing the rules. She meant the attack: Nagumo is sure of it (`COTE:Y2V11:spine18:para0198`) and it is called plain venting (`COTE:Y2V11:spine18:para0241`–`para0250`; `COTE:Y2V11:spine18:para0274`–`para0276`). | `OVERSTATED` | Amasawa, Nagumo portraits | `RECORD_ONLY` |
| T05d | `Y2_V11`: Nagumo's risk is "comparatively bounded and self-financed" | The narration does say he pays himself (`COTE:Y2V11:spine17:para0392`; `COTE:Y2V11:spine13:para0494`–`para0497`). Kiryūin replies that such money is the year's blood and sweat (`COTE:Y2V11:spine13:para0546`–`para0547`). | `EMPHASIS_ONLY` | Nagumo portrait | `NONE` |
| T06a | `Y1V09-E046` gives Kamuro's plea as plain testimony | The narrator suspects Sakayanagi's script at once (`COTE:Y1V09:spine14:para0269`–`para0273`) and it is confirmed (`COTE:Y1V09:spine16:para1073`–`para1091`). The same reading says so in its prose; only the row is bare. | `OMISSION` | Kamuro, Sakayanagi portraits | `RECORD_ONLY` |
| T06b | `RIVALS_Y2`: Sakayanagi "recognizes Kamuro as friend only after loss" | Conscious recognition does come later. But she had already stopped the draw to expel Yamamura instead, and Kamuro saw through it (`COTE:Y2V10:spine17:para0141`–`para0157`). | `OMISSION` | Sakayanagi, Kamuro, Yamamura portraits | `RECORD_ONLY` |
| T06c | `RIVALS_Y2`, Y2V04.5 row: Hesse talk is `GENUINE_DEVELOPMENT` | She is repeating what she said at the end of Year 1 (`COTE:Y2V04.5:spine13:para0086`–`para0088`; `COTE:Y1V11:spine20:para0654`). | `REPO_ERROR` | Sakayanagi portrait | `RECORD_ONLY` |
| T06d | `RIVALS_Y2` presents her private priority over class A as a late sequence | She already says it, as a hypothetical, at the end of Year 1 (`COTE:Y1V11.5:spine12:para0819`–`para0828`). | `OMISSION` | Sakayanagi portrait; Y1H-028 | `RECORD_ONLY` |
| T07 | Evidence tables in `Y2_V08` to `Y2_V12_5` | 1,232 rows share 142 descriptions. See the section below. | `REPO_ERROR` | Every later document that cites those rows | `DEFER` |
| T08a | `Y2_V12`: "Kitō’s defeat/anger is embodied" | Sakayanagi had told him beforehand to seize and disarrange Katsuragi's tie if he lost. It was not frustration alone (`COTE:Y2V12:spine17:para0216`–`para0221`). | `OMISSION` | Kitō, Sakayanagi, Katsuragi portraits | `RECORD_ONLY` |
| T08b | `F_REVIEW`: Kitō's basketball scene is "role-bound" | The scene is richer than that (hidden skill, lying, taunting), but he is acting on orders (`COTE:Y1V11:spine18:para0248`–`para0286`). | `EMPHASIS_ONLY` | Kitō portrait | `NONE` |
| T08c | `Y1_V04_5` §8.4: Yamauchi's rejection "produces modest growth" | The narrator says he has grown (`COTE:Y1V04.5:spine26:para0220`–`para0235`). Soon after he joins the plan to film the girls' changing room (`COTE:Y1V04.5:spine33:para0068`–`para0165`; `COTE:Y1V04.5:spine35:para0097`–`para0115`). The moment is real; lasting growth is not shown. | `OVERSTATED` | Yamauchi portrait | `RECORD_ONLY` |
| T09a | `Y2_V05`: Keisei "ultimately supports the Airi choice" | True: Airi's vote was unanimous, and he is later said to have agreed (`COTE:Y2V06:spine18:para0012`). The yes vote he confesses, however, was on Haruka (`COTE:Y2V05:spine17:para0898`–`para0943`), and this is not said. | `OMISSION` | Yukimura portrait | `RECORD_ONLY` |
| T09b | `CORE_Y2` §9.7: "Keisei carries continuity across the rupture" | He is estranged from Haruka first (`COTE:Y2V06:spine14:para1303`–`para1309`; `COTE:Y2V06:spine18:para0012`) and their reunion is hesitant (`COTE:Y2V07:spine18:para0057`–`para0060`). | `OVERSTATED` | Yukimura portrait | `RECORD_ONLY` |
| T09c | `CORE_Y2` §9.6: Akito's "particular loyalty" | He narrates that he loves Haruka and would give up Airi for her (`COTE:Y2V06:spine11:para0019`–`para0044`), and he doubts the parcel's kindness (`COTE:Y2V07:spine16:para0229`–`para0241`). Neither is stated. | `OMISSION` | Miyake portrait | `RECORD_ONLY` |
| T09d | Origin of Miyake's archery (no repository claim at issue) | He tells friends that a helpful senior did archery (`COTE:Y1V07:spine12:para0048`). In private he says he saw it on television and wanted to pass the time (`COTE:Y2V06:spine11:para0009`). | `SOURCE_CONTRADICTION` | Miyake portrait: give both | `RECORD_ONLY` |
| T10a | `Y2_V11` headings on Yamamura: "existence precedes usefulness"; "the right to matter before the result is known" | Her own grievance is still put in terms of value and use (`COTE:Y2V11:spine18:para0129`), and in Year 3 she looks for something only she can do (`COTE:Y3V02:spine16:para0151`–`para0153`). | `OVERSTATED` | Yamamura portrait | `RECORD_ONLY` |
| T10b | `Y2_V11` §6: Yamamura "asks for" **hesitation** | The word 躊躇 is the narration's (`COTE:Y2V11:spine18:para0131`). Her speech says the same thing: she was cut away in an instant (`COTE:Y2V11:spine18:para0129`). She asks for nothing. | `EMPHASIS_ONLY` | Yamamura portrait: do not quote the word as hers | `NONE` |
| T10c | Wang's arrival in Japan. `Y1V09-E029` rests on her own account | Kiyotaka reports class hearsay that she came in primary school (`COTE:Y1V08:spine13:para0046`–`para0047`). She says it was as she entered middle school (`COTE:Y1V09:spine13:para0116`). Her account wins. | `REPO_CORRECT` | Wang portrait: use her account | `NONE` |
| T11a | Router: Katsuragi's cave confrontation at Y1V03 "spine:24" | Also a documented offset (+1). The scene is `COTE:Y1V03:spine25:para0119`–`para0135`; the cited 0110–0137 fits. | `REPO_CORRECT` | Katsuragi portrait | `NONE` |
| T11b | `F_REVIEW`: for Manabu, "Life after graduation is absent" | Asahina says he is at the university Nagumo will enter (`COTE:Y2V11:spine13:para0418`–`para0419`). | `OMISSION` | Manabu portrait | `RECORD_ONLY` |
| T11c | `F_REVIEW`: later evidence for Manabu "by effect only (letters, remembered model)" | The only letter the text search finds is one Suzune wrote to him and never delivered (`COTE:Y2V07:spine13:para0141`–`para0163`). It is hers, not evidence from him. | `REPO_ERROR` | Manabu, Suzune portraits | `RECORD_ONLY` |
| T12a | `Y2_V11` §13: Hashimoto, "optionality as a substitute for belonging" | Fair at that boundary, but he also claims he would have gone down with his class had Kiyotaka joined it (`COTE:Y2V11:spine20:para0169`). The narrator doubts all he says (`COTE:Y2V11:spine20:para0181`–`para0182`). He also shields juniors (`COTE:Y2V11:spine14:para0286`–`para0297`). | `EMPHASIS_ONLY` | Hashimoto portrait: one reading among others | `NONE` |
| T12b | `Y2_V11`: Morishita's forest gag "creates nonstrategic relational texture" | She had been waiting for a chance to ask about Hashimoto and expected Kiyotaka to come looking; he calls her a schemer (`COTE:Y2V11:spine17:para0239`–`para0246`). | `OVERSTATED` | Morishita portrait | `RECORD_ONLY` |
| T13a | `Y2_V09_5`: Matsushita "protects a legitimate counterclaim", his right to stay hidden | Her motive is stated: she wants his future usefulness to the class and does not want hostility to build up (`COTE:Y2V09.5:spine14:para0162`–`para0163`; also `COTE:Y2V09.5:spine14:para0303`). | `OMISSION` | Matsushita portrait | `RECORD_ONLY` |
| T13b | `CORE_Y2` §10.1: Satō as "independent moral witness" | Supported: she gives her opinion without deference (`COTE:Y2V09:spine18:para0069`–`para0072`). Kei keeps one secret from her (`COTE:Y3V01:spine19:para0190`), and the ledger already notes her limited access. | `REPO_CORRECT` | Satō, Kei portraits | `NONE` |
| T13c | Satō's home life is not recorded | She misses her cat, which her mother now looks after (`COTE:Y1V07.5:spine14:para0319`). | `OMISSION` | Satō portrait | `RECORD_ONLY` |
| T14a | `Y2_V02`: "Ike’s Boy Scout background" | He says it himself (`COTE:Y2V02:spine13:para0734`) and narration repeats it (`COTE:Y1V08:spine11:para0035`). Earlier he had implied he was only a family camper (`COTE:Y1V03:spine17:para0526`–`para0531`). | `SOURCE_CONTRADICTION` | Ike portrait: mention both | `RECORD_ONLY` |
| T14b | `POLITY_V5`: "Shinohara's move against Kushida" | The wording reports Wang's own regret (`COTE:Y3V05:spine13:para0255`). In Y3V04 the narrator leaves chance or calculation open (`COTE:Y3V04:spine19:para0271`–`para0273`), but Kiyotaka later confirms the direction (`COTE:Y3V05:spine12:para0545`). | `REPO_CORRECT` | Shinohara portrait: keep the V04 doubt | `NONE` |
| T14c | `Y3V04-E051`: "Wang's care contradicts claims that she hates Kushida" | Correct, and already phrased as a claim. Shinohara makes it (`COTE:Y3V04:spine17:para0121`); Kiyotaka had assumed it too (`COTE:Y3V04:spine16:para0051`); Wang answers it (`COTE:Y3V04:spine16:para0053`). | `REPO_CORRECT` | Wang portrait | `NONE` |
| T15a | `Y2_V12` §4.1: Hoshinomiya's "trauma becomes active sabotage" | There is a vow (`COTE:Y2V12:spine11:para0027`–`para0034`) and one request to throw the exam, which is refused (`COTE:Y2V12:spine14:para0411`–`para0449`). She later denies it was serious (`COTE:Y2V12.5:spine15:para0362`–`para0365`). Attempted corruption, yes; sabotage carried out, no. | `OVERSTATED` | Hoshinomiya portrait | `RECORD_ONLY` |
| T15b | `Y2_V05`: Chabashira's "exact old wound disclosed" | Right: Y1V03 gave only a part of it, a mistake that ruined her class (`COTE:Y1V03:spine31:para0180`–`para0185`), and `Y1V03-E029` records that. The exact story comes in `COTE:Y2V05:spine18:para0023`–`para0069`. | `REPO_CORRECT` | Chabashira portrait | `NONE` |
| T15c | Her old class (no repository claim at issue) | Class D when the mistake fell (`COTE:Y1V03:spine31:para0180`–`para0185`), but class 3-B in Y2V05 (`COTE:Y2V05:spine18:para0023`). | `SOURCE_CONTRADICTION` | Chabashira portrait | `RECORD_ONLY` |
| T15d | Her years as a teacher (no repository claim at issue) | Fourth year, second class (`COTE:Y1V11.5:spine12:para0214`; compare `COTE:Y1V06:spine12:para0059`). A year later, eighth year after two classes (`COTE:Y2V12:spine12:para0019`). | `SOURCE_CONTRADICTION` | Chabashira, Mashima portraits | `RECORD_ONLY` |
| T15e | Queue: two conflicting accounts of who was to be expelled | Hoshinomiya says she chose to cut someone unneeded (`COTE:Y2V05:spine14:para0154`). Chabashira says the leader volunteered (`COTE:Y2V05:spine18:para0042`–`para0048`). One describes a vote, the other the person; both can be true. | `EMPHASIS_ONLY` | Chabashira, Hoshinomiya portraits | `NONE` |
| T16a | `ORDINARY_Y2` §5.11: Amasawa "increasingly wants ordinary school life after White Room return becomes unavailable" | She already says so before that (`COTE:Y2V04:spine12:para0022`–`para0023`; `COTE:Y2V04:spine13:para0169`). | `REPO_ERROR` | Amasawa portrait | `RECORD_ONLY` |
| T16b | `Y2_V04`: Tsubaki's motive is "class-C and year-group preservation" | The class part stands (`COTE:Y2V04:spine17:para0395`). She dismisses saving failing groups of her year as pointless (`COTE:Y2V04:spine17:para1023`–`para1025`). | `OVERSTATED` | Tsubaki portrait | `RECORD_ONLY` |
| T16c | `Y2_V03`: "Tsubaki recognizes that Yagami has been secretly moving" | Correct (`COTE:Y2V03:spine19:para0119`–`para0125`). Yagami later says he used her plan for his own ends (`COTE:Y2V04.5:spine16:para0709`), which limits what her insight was worth. | `EMPHASIS_ONLY` | Tsubaki, Yagami portraits | `NONE` |
| T16d | `Y2_V11` §14: "She says she has an elder sister"; table: motive "locally established" | She speaks inside a hypothetical. The narrator only thinks it sounds like her own experience (`COTE:Y2V11:spine19:para0060`–`para0070`). | `OVERSTATED` | Tsubaki portrait | `RECORD_ONLY` |
| T17a | `Y2_V05` §10.1: Hirata "no longer makes universal preservation everyone else’s burden" | His conduct supports it (`COTE:Y2V05:spine17:para0185`–`para0189`). The cost is underplayed: he wonders whether they should have run out of time (`COTE:Y2V06:spine13:para0329`–`para0346`) and later says he never digested it (`COTE:Y3V01:spine14:para0549`). | `EMPHASIS_ONLY` | Hirata portrait | `NONE` |
| T17b | `Y3V01-JP006`: Kiyotaka "notices changed address" | He dates it from the spring party (`COTE:Y3V01:spine14:para0551`). In fact Hirata says 清隆くん in `COTE:Y2V06:spine13:para0256`, `COTE:Y2V08:spine13:para0038` and `COTE:Y2V09.5:spine16:para0406`, but 綾小路くん in `COTE:Y2V05:spine17:para0189`, `COTE:Y2V09.5:spine16:para0526` and `COTE:Y2V12:spine14:para0072`. | `OMISSION` | Hirata portrait: no clean date for the change | `RECORD_ONLY` |
| T17c | `CORE_Y2` and the Year 2 relationship ledger underweight Hirata nearly shooting Hashimoto | They end before it happens (`COTE:Y3V03:spine20:para0419`–`para0435`). The Y3V03 reading, class core, ability and relationship ledgers all record it. | `REPO_CORRECT` | Hirata, Hashimoto portraits | `NONE` |
| T18a | `Y3V04-E055`: Ibuki has "one unfinished wish" | The regret is unnamed in that scene (`COTE:Y3V04:spine18:para0089`), but the prologue names it: to punch Kiyotaka once (`COTE:Y3V04:spine11:para0014`–`para0015`). | `REPO_CORRECT` | Ibuki portrait | `NONE` |
| T18b | Ishizaki's divided loyalty | He answers it aloud (`COTE:Y3V05:spine16:para0665`–`para0678`). The Y3V05 polity and relationship ledgers say so. | `REPO_CORRECT` | Ishizaki portrait | `NONE` |
| T19a | `Y2_V08` rows: Sudō's confession "converts externally motivated effort into self-owned development" | He was already studying mostly alone in the spring (`COTE:Y2V01:spine12:para0448`–`para0453`). The refusal scene shows no such conversion (`COTE:Y2V08:spine14:para0740`–`para0760`). | `OVERSTATED` | Sudō portrait | `RECORD_ONLY` |
| T19b | `F_REVIEW`: no row names Sudō in Y3V04 | True of the evidence rows. The text does recall his warning about a possible traitor (`COTE:Y3V04:spine12:para0401`–`para0404`). | `OMISSION` | Sudō portrait | `RECORD_ONLY` |
| T19c | Queue: repository calls Kōenji indifferent to class A. No such claim found | He had prepared a way to buy his place but had not decided to use it (`COTE:Y1V08:spine11:para0818`–`para0834`). `CLAIMS_V5` LC-10 already records his father's class A condition. | `REPO_CORRECT` | Kōenji portrait | `NONE` |
| T20a | `Y1_V04_5` §10.3: Ichinose's frugality is "political, not merely personal" | The wording leaves room for a personal cause. Her confession later supplies the household one (`COTE:Y1V09:spine16:para0914`–`para0919`). | `EMPHASIS_ONLY` | Ichinose portrait | `NONE` |
| T20b | `Y2_V10`: Ichinose is tempted to target Kei, then restrains herself | The reading already gives both reasons in the source: the class comes first, and she can overwrite the relationship anyway (`COTE:Y2V10:spine16:para1001`–`para1008`). | `REPO_CORRECT` | Ichinose portrait | `NONE` |
| T21a | `Y2_V09`: Watanabe and Amikura among those who "begin building an internal second brain" | They came by chance (`COTE:Y2V09:spine14:para0542`–`para0548`) and argued against Kanzaki (`COTE:Y2V09:spine14:para0424`–`para0429`). They agree only that Kiyotaka should ask Ichinose (`COTE:Y2V09:spine14:para0486`–`para0490`). | `OVERSTATED` | Watanabe, Kanzaki portraits | `RECORD_ONLY` |
| T21b | Queue: `F_DELTA` omits Amikura | She is there twice, with a reason for deferral and a trigger. | `REPO_CORRECT` | None | `NONE` |
| T21c | `Y2_V08`: "Ryūen protects Nishino/Yamamura from harassment" | True, but Nishino had already put herself in front of Yamamura and broken free (`COTE:Y2V08:spine14:para0551`–`para0553`), and led her away (`COTE:Y2V08:spine14:para0578`). | `OMISSION` | Nishino, Yamamura portraits | `RECORD_ONLY` |
| T21d | Untagged lines to Hiyori in the Y3V05 corridor. The deep reading gave one of them to Nishino outright, now corrected to "most likely" | Nishino is likely: Ishizaki has just been hushed and she was asking (`COTE:Y3V05:spine16:para0571`–`para0592`). There is no tag. Only a tagged later edition or a statement from the author would settle it. | `UNRESOLVED` | Nishino portrait: write "probably" | `NONE` |
| T22a | `ADULTS_V5`: "Mashima Tomonari"; contract tokens `MASHIMA_TOMONARI`, `KIRIYAMA_IKUTO` | See the section below. The kanji are official; Ikuto is right; Tomonari is wrong and should be Tomoya. | `REPO_ERROR` | Mashima package and file names | `CORRECT_CURRENT_DOCUMENT` (1); token needs a decision |
| T22b | `RULES_Y2` §9.3: Kiriyama uses privilege "to constrain Nagumo’s future use of that system" | He forces the issue into the open (`COTE:Y2V09:spine17:para0296`–`para0301`). The binding limit is Horikita's ruling (`COTE:Y2V09:spine17:para0312`–`para0321`), which Nagumo had agreed to accept (`COTE:Y2V09:spine17:para0308`–`para0310`; `COTE:Y2V09:spine17:para0322`). | `OVERSTATED` | Kiriyama, Suzune, Nagumo portraits | `RECORD_ONLY` |
| T22c | `ADULTS_V5`: Mashima "gains an ordinary, considerate and slightly indiscreet side", listed as revised in V5 | His private side is old: teased about dating (`COTE:Y1V04:spine23:para0011`), out drinking (`COTE:Y2V04.5:spine16:para0187`–`para0226`), asking a pupil's help with a woman he likes (`COTE:Y2V09.5:spine12:para0267`–`para0296`). | `REPO_ERROR` | Mashima portrait | `CORRECT_CURRENT_DOCUMENT` (2, 3) |
| T22d | `INST_Y2`: Mashima's "Conscience becomes operational through procedure" | In Year 1 he broke procedure to protect a pupil, was fined, and says he would do it again (`COTE:Y1V11.5:spine12:para0784`–`para0804`). In Y2V11 procedure makes him the executor of a wager that shocks him (`COTE:Y2V11:spine20:para0290`–`para0313`). | `OVERSTATED` | Mashima portrait | `RECORD_ONLY` |
| T23a | `Y2V03-E084` (graded as text fact): "Eiichirō eventual suicide" | Nanase breaks off; Kiyotaka draws the conclusion (`COTE:Y2V03:spine21:para0222`–`para0224`). Y3V02 shows him alive but unconscious (`COTE:Y3V02:spine11:para0003`–`para0017`). The Y3V02 documents already revise this. | `OVERSTATED` | Nanase, Atsuomi portraits | `RECORD_ONLY` |
| T23b | Queue: Y3V05 documents say Nanase "struck first" | They do not. They say first *confirmed* hostile act and give her reason, as in the source (`COTE:Y3V05:spine17:para0286`). | `REPO_CORRECT` | Nanase, Ishigami portraits | `NONE` |
| T23c | `V00` §12.1: Mika is kept alive because she "protects the experiment’s provenance and future credibility" | Credibility is right, but it is his own with his backers: she might expose his lack of attachment, and her vanishing would bring other risks (`COTE:V00:spine29:para0054`–`para0057`). Proof of the experiment is not given as a reason here. | `OVERSTATED` | Atsuomi portrait | `RECORD_ONLY` |
| T23d | `V00`: "Atsuomi’s ambition is terminal" | The sentence already names national supremacy as an end. The source adds a plan of fifty or a hundred years and real indecision between it and his own career (`COTE:V00:spine68:para0005`–`para0018`). | `EMPHASIS_ONLY` | Atsuomi portrait | `NONE` |
| T24a | `Y1V05-E030`: Ryūen's sudden release of the rope at "spine:29", p 0294–0317 | The spine is the documented offset, but the paragraphs are wrong: they cover the first round. The release is `COTE:Y1V05:spine28:para0344`–`para0353`. | `REPO_ERROR` | Ryūen portrait | `RECORD_ONLY` |
| T24b | `RIVALS_Y2` dates Ryūen's search for a meaningful victory to Y2V12.5 | The ledger also says he always valued strong opponents. His boredom at having no equal is already told in `COTE:Y1V07:spine10:para0033`–`para0037`. | `EMPHASIS_ONLY` | Ryūen portrait | `NONE` |

## T01. Kanzaki as loyal opposition

The label on question Y1H-021 can stay, because it asks whether he *can* become a dissenter and in Year 2 he does. The trouble is the phrase "carried forward", which lets a reader think he still is one. The Y2V12.5 deep reading already saw the change and speaks of his exhaustion; the tracker did not pick it up. The proposed edit limits the answer without changing the category, so no counts need to change. The older texts nested inside the JSON file are copies of earlier volumes' records and should stay as they are.

## T05b, T11a, T24a. Year 1 spine numbers

The router is not wrong when its Year 1 spine numbers differ from the source texts. The Year 1 readings used different starting numbers, and the Year 1 source map records this. I compared every Year 1 locator that carries a file name:

| Volumes | To get the source spine from the repository spine |
|---|---|
| Y1V01 to Y1V04 | add 1 |
| Y1V04.5, and Y1V06 to Y1V11.5 | no change |
| Y1V05 | subtract 1 |

One frozen note is itself wrong: the Year 1 source inventory says the offset for Volume 5 is 0, while the source map says −1. The map is right.

## T07. Repeated descriptions in the late Year 2 evidence tables

The complaint is correct. In seven volumes the evidence rows do not describe their own passages. A few general sentences are repeated down the table, and in Y2V10 to Y2V12.5 the rows are "micro-routes" placed at even intervals.

| Volume | Rows | Different descriptions |
|---|---|---|
| Y2V08 | 168 | 21 |
| Y2V09 | 168 | 19 |
| Y2V09.5 | 176 | 22 |
| Y2V10 | 180 | 24 |
| Y2V11 | 180 | 22 |
| Y2V12 | 180 | 21 |
| Y2V12.5 | 180 | 13 |
| **Total** | **1,232** | **142** |

V00 and Y2V01 to Y2V07 have no repeats. A row from the seven volumes is therefore not evidence for the sentence attached to it. The prose of those readings is not affected in the same way, though T05c, T12b, T16d and T19a show it also needs checking.

Deferred: rewriting all rows means rereading the seven volumes, about 28,900 paragraphs or 3.9 million characters. A smaller first step is to repair only the rows that later documents cite. Until then, cite the source passage directly and never one of these rows alone.

## T22a. The names 生叶 and 智也

Neither name occurs in any of the 35 novel texts. Both are printed in the official Year 2 guidebook, *Second List*, which is in the admitted corpus. Its pages are pictures, so a text search cannot find them. I read the pages by eye.

| Person | Guidebook reading | Page | File and image |
|---|---|---|---|
| 桐山生叶 | きりやま いくと, Ikuto Kiriyama | 87 | `part0084.xhtml`, `embed0082_HD.jpg` |
| 真嶋智也 | ましま ともや, Tomoya Mashima | 104 | `part0101.xhtml`, `embed0099_HD.jpg` |
| 坂上数馬 | さかがみ かずま, Kazuma Sakagami | 104 | same page |
| 月城常成 | つきしろ ときなり, Tokinari Tsukishiro | 105 | `part0102.xhtml`, `embed0100_HD.jpg` |
| 坂柳成守 | さかやなぎ なりもり, Narimori Sakayanagi | 106 | `part0103.xhtml`, `embed0101_HD.jpg` |

The repository gives no source for either name; they first appear in a cast list in the Year 1 method document. So "Ikuto" is right but was unsourced. "Tomonari" is wrong. The Volume 0 reading's "Narumori" for the chairman is also wrong and should be Narimori; that document is closed, so the correction is recorded here.

**A decision is needed on identifiers.** I have not put the contract into the corrections block, because changing it alone would leave it out of step with the draft portraits. In `00 Frameworks and Methods/COTE_MACRP_INTEGRATION_AND_RECONSTRUCTION_CONTRACT_V1.md`, §3, each token below occurs once:

- `MASHIMA_TOMONARI` should become `MASHIMA_TOMOYA`. The contract says identifiers never change once made, so this should happen before the index is published. His portrait and model files, their front matter, and mentions in other drafts (at least Chabashira's) must change with it.
- `TSUKISHIRO` should become `TSUKISHIRO_TOKINARI` under the contract's own rule, since a given name is attested. If the short token is kept, record the full name as an alias.
- `SAKAGAMI` and `SAKAYANAGI_CHAIRMAN` could become `SAKAGAMI_KAZUMA` and `SAKAYANAGI_NARIMORI`. Neither has a portrait, so this is less urgent.

## T22c, T22d. Mashima outside and against his office

The Y3V05 adults ledger treats his private side as new. It is not: it goes back to Year 1. The ledger's other point, that he does not contest the decision in V5, is right, but a reader should know that he had once promised to do exactly that. In Y1V11.5 he had just been fined for stopping a match against the rules because a pupil could have been hurt. "Conscience through procedure" therefore describes only part of him; at his clearest he acts against procedure.

## Points where the novels disagree with themselves

Four items are contradictions in the source, not repository faults: the origin of Miyake's archery (T09d), Ike's scouting (T14a), Chabashira's old class (T15c) and her years as a teacher (T15d). Portraits should give both statements and not choose silently. The first two may be explained by what each speaker chose to tell his listeners, but the text does not say so.

## Applying the corrections

Corrections 4 and 5 carry the same sentence and must be applied together. Correction 3 ends with the start of the next sentence, so the words "The school is shown limiting a handicap" follow directly after "**Revised:**". Each old text occurred exactly once in its file when I checked. If the delivery records list file checksums, they need refreshing afterwards.

## Corrections to current documents

1. `04 Year 3 Rolling Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_ADULTS_INSTITUTIONS_THROUGH_Y3V05.md`
Old:
```text
## Mashima Tomonari: official restraint with small leaks
```
New:
```text
## Mashima Tomoya: official restraint with small leaks
```

2. `04 Year 3 Rolling Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_ADULTS_INSTITUTIONS_THROUGH_Y3V05.md`
Old:
```text
This is an addition to a figure earlier ledgers described mainly through his office. It does not show him using that office to contest a decision.
```
New:
```text
Earlier ledgers described him mainly through his office, but his private side is not new. He is teased about dating in Year 1 (`COTE:Y1V04:spine23:para0011`), drinks with his old schoolmates (`COTE:Y2V04.5:spine16:para0187`–`para0226`) and asks Kiyotaka for help with a woman he likes (`COTE:Y2V09.5:spine12:para0267`–`para0296`). What V5 adds is his care for an isolated pupil. V5 does not show him using his office to contest a decision, as he had undertaken to do at the end of Year 1 (`COTE:Y1V11.5:spine12:para0775`–`para0804`).
```

3. `04 Year 3 Rolling Second Pass/03 Rolling Ledgers/COTE_CHAR_LEDGER_ADULTS_INSTITUTIONS_THROUGH_Y3V05.md`
Old:
```text
- **Revised:** Mashima gains an ordinary, considerate and slightly indiscreet side.
```
New:
```text
- **Continued:** Mashima's ordinary side was already visible in Years 1 and 2; V5 adds his care for an isolated pupil and two small indiscretions.
- **Revised:**
```

4. `04 Year 3 Rolling Second Pass/03 Rolling Ledgers/COTE_Y3_HANDOFF_QUESTION_TRACKER_THROUGH_Y3V05.md`
Old:
```text
Kanzaki supplies no new opposition episode; earlier findings are carried forward.
```
New:
```text
Kanzaki supplies no new opposition episode. The carried answer covers his emergence as a dissenter in Year 2, not a lasting role: he gives way when Ichinose rebukes him (`COTE:Y2V12.5:spine20:para0884`–`para0904`), and in Y3V03 he says that nobody in class D contradicts her any more (`COTE:Y3V03:spine18:para0173`).
```

5. `04 Year 3 Rolling Second Pass/04 Source Maps and Support/COTE_Y3_V05_QUESTION_STATES.json`
Old:
```text
Kanzaki supplies no new opposition episode; earlier findings are carried forward.
```
New:
```text
Kanzaki supplies no new opposition episode. The carried answer covers his emergence as a dissenter in Year 2, not a lasting role: he gives way when Ichinose rebukes him (`COTE:Y2V12.5:spine20:para0884`–`para0904`), and in Y3V03 he says that nobody in class D contradicts her any more (`COTE:Y3V03:spine18:para0173`).
```

## What was applied, and what is still open

The five corrections above were applied on 2026-12-22, together with the identifier `MASHIMA_TOMOYA` in the contract. `TSUKISHIRO` keeps its short form, because the contract says that a name learned later becomes an alias. Portraits and models were written or corrected from the source rows in this file.

Three further corrections to the Volume 5 documents came from the same check: the origin of Hiyori's role, which the call in `COTE:Y3V04:spine18:para0157`–`para0171` shows to be Ryūen's gamble; Ishigami's denial at `COTE:Y3V02:spine19:para0175`, which limits the claim that he does not lie; and the untagged line on Hiyori's stubbornness, formerly given to Nishino outright.

**Open MACRP-T queue.** None of these holds back a portrait. Each needs its own authorization.

| Item | Why it matters | Smallest useful step |
|---|---|---|
| Evidence tables of Y2V08 to Y2V12.5 (T07) | 1,232 rows carry 142 descriptions, so a row does not show what its passage says | Repair only the rows that later documents cite |
| Prose of the same seven readings | Four checked points went wrong there (T05c, T12b, T16d, T19a) | Sample each reading against the source |
| Ichinose, `COTE:Y2V12.5:spine20:para0569`–`para0583` | No independent reviewer opened this passage, and her portrait discusses consent around it | One reviewer checks the portrait's sentences on it |
| Sakayanagi's belief in warmth (T06c) | Whether it goes back to childhood was not checked | Read the childhood passages in Y1V11 and V00 |
| Year 1 source inventory, offset for Volume 5 | A frozen note gives 0 where the source map has −1 | Record it in the next Year 1 maintenance |

The speaker of the untagged lines to Hiyori (T21d) cannot be settled by more reading.
