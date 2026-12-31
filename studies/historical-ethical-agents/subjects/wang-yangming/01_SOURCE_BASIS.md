---
study_id: historical-ethical-agents
artifact_id: HEA-WYM-01
artifact_type: historical_source_basis
scope: WANG_YANGMING
generation: HEA-V1
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
canonical_home: studies/historical-ethical-agents/subjects/wang-yangming/01_SOURCE_BASIS.md
---

# Wang Yangming: source basis

Method: [Historical Research Method](../../HISTORICAL_RESEARCH_METHOD.md), version 1.8 for the research, version 1.9 for the audit and the synthesis. The readings are in [the companion file](02_SOURCE_READINGS.md) and the claims in [the ledger](03_EVIDENCE_LEDGER.jsonl). An [independent audit](04_INDEPENDENT_AUDIT.md) checked the one hundred claims of the research. The synthesis then corrected the ledger, this file and the readings, and added twelve claims (WYM-C101 to WYM-C112). A closing check then tested all 112 claims at the sources (04, Part D), and a second check the 26 that it had corrected (04, Part E). All of this was done on 31 December 2026 by language models of one family. No specialist has reviewed it.

## 1. Identity and scope

Wang Shouren 王守仁, styled Bo'an 伯安 and known by the literary name Yangming 陽明, was born in Yuyao, Zhejiang, and passed the metropolitan examination in 1499. The chronological biography kept by his disciples gives his birth as the thirtieth day of the ninth month of Chenghua 8 and his death as the twenty-ninth day of the eleventh month of Jiajing 7 (31 October 1472 and 9 January 1529 by this study's calculation). His father, Wang Hua, was a minister in Nanjing. He was made Earl of Xinjian on the ninth day of the eleventh month of Zhengde 16 (7 December 1521; WYM-S46), heard of it a month later, and received the posthumous name Wencheng in 1567.

The dossier judges two objects: the teaching stated in the *Chuanxilu* 傳習錄 (*Record of Transmitted Practice*), and his public career from the memorial of 1506 to his death. A third address holds a few claims about his teaching in texts outside that book. The dossier does not attempt a full biography. The examination years, the offices of 1500 to 1506, the poems of travel, and most of the correspondence on scholarly method were read only in part or not at all.

Dates follow the sources, which use reign year, month and day. Western equivalents were calculated for this study from new-moon times and mean solar terms. The calculation reproduces the accepted dates of his birth, his death and the rising of the Prince of Ning, and may be wrong by a day elsewhere. "Zhengde 13/1/3" means the third day of the first month of the thirteenth year of Zhengde.

## 2. Analysis units

| Unit | Code | Boundary | Result of the test |
| --- | --- | --- | --- |
| `hist:wang-yangming@chuanxilu` | AT | The three-part *Chuanxilu* as printed in the *Complete Works* of 1572, juan 1 to 3 | Holds as a portrait of a text. It has three layers of unequal closeness: talks noted by pupils and printed in his lifetime (part one, 1518); his own letters (part two), of which a pupil printed a first set in 1524, while the part as it stands was chosen and arranged by Qian Dehong after his death; talks noted by pupils and edited by Qian Dehong for printing in 1556, twenty-seven years after his death (part three). Each claim names its layer |
| `hist:wang-yangming@official-career-1506-1529` | HA | From the memorial for the arrested Nanjing officials (winter 1506) to his death on the way home from Guangxi (9 January 1529) | Holds. The person, the archive and the kinds of decision are continuous. The coverage is uneven: the evidence on killing is concentrated in fourteen months of 1517 and 1518, three months of 1519 and seven months of 1528. Every claim names the phase that supports it |
| `hist:wang-yangming@teaching-outside-chuanxilu` | AT | His essays, his letters outside the *Chuanxilu*, and the "Inquiry on the Great Learning" | Address only. It holds WYM-C082 to WYM-C084. No question is judged for it as a whole: the texts were read in part, and they differ in kind, date and editor |

**The first unit was not widened.** Several texts that state the same teaching lie outside the *Chuanxilu*: the "Inquiry on the Great Learning" (WYM-S08), the "Record of the Hall for Loving the People", the epitaph for Fang Lin on the four classes of people, the fan written for his son, and most letters. The research lane had tagged them to the career unit by date and proposed to widen the first unit to include them. The audit advised against this (04, B.5): the unit is named after one book, the pieces are of different kinds, and an essay is not conduct in office. The integrator registered the third address instead. These texts serve as parallel evidence, and each use says that they come from outside the book.

**Phases considered and not made into separate units.**

| Phase | Decision | Reason |
| --- | --- | --- |
| Without power: protest, prison and exile, then a county magistracy, 1506 to 1510 | Kept inside the career unit | A short period, important for its contrast with the later years. Too little dated conduct survives for it to stand alone. Until Luling he had no one under his orders except three servants; at Luling he had the powers of a magistrate |
| Posts in Beijing, Nanjing and Chuzhou, late 1510 to 1516 | Inside the unit, but unused | No claim about his conduct rests on these years |
| Frontier command in southern Jiangxi, 1517 to 1518 | Kept inside the career unit | The richest record of lethal decisions and of local government. Splitting it off would separate the killing from the letters of self-examination written in the same weeks |
| Victor under suspicion: the rebellion of the Prince of Ning and its aftermath, 1519 to 1521 | Kept inside the career unit | Different enemy and different constraints, but the same office and the same kinds of order |
| Without office at Shaoxing, 1522 to 1527 | Kept inside the career unit | He held a title but no post. The years supply most of his mature letters and his silence on the Great Rites |
| Supreme commander in Guangxi, 1527 to 1529 | Kept inside the career unit | The negotiated settlement and the surprise attack fall within ten weeks of each other and must be read together |
| Offices of 1500 to 1506 | Outside the unit | Only passing mentions were read. A specialist should open the records of his service in the Ministry of Justice |

No sentence about "his career" should stand without the phase that supports it (04, B.5). The ledger names the phase at the head of each claim's limits.

**How claims are graded.** For the *Chuanxilu* unit, certainty says only how sure it is that the text contains the stated view. Whether Wang spoke the words noted by a pupil is a different question, and the `limits` field says so where it matters. For the career unit, certainty concerns the act or statement itself. Two witnesses count as two only if they are independent. His disciples count as one party whatever their number, and his own reports are the evidence of an interested party. When a report says that he ordered something, only the order is treated as established, not that it was obeyed.

## 3. What kind of record this is

Three things shape everything that follows.

1. **Almost all of it passed through friendly hands.** Even the memorials and orders, which are his own official papers, survive for this study only in the *Complete Works*, which Qian Dehong and other disciples selected and arranged after his death. The Qing imperial catalogue says that the parts after the *Chuanxilu* were "皆守仁歿後，德洪所編次" ("all put in order by Dehong after Shouren's death"; this study's rendering) and that the biography was compiled by Qian and Wang Ji (WYM-S42). Qian's own preface to the literary works says that views of Wang's youth that were not yet settled were "盡刪而去之" ("all deleted and removed"; this study's rendering; WYM-S01, preface to the *Literary Record*). He also says that when he printed the public papers he kept two thirds of them. A younger man, Shen Qiyuan, later gathered 138 that had been left out, and they stand in juan 30 and 31 (WYM-S43). One of these is the order of 12 April 1528, the only paper found which shows that villages attacked in May had been accepted before. What else is missing is mostly unknown.
2. **The hostile court record was read only in part.** The *Veritable Records* of the Zhengde reign judged his conduct at Nanchang harshly. The research lane knew them only where Wang Shizhen quotes or paraphrases them in order to refute them (WYM-S21). The audit read six entries from the two reigns in images of a Ming manuscript copy (WYM-S44, WYM-S45). They show that Wang Shizhen had left out what tells for Wang at Nanchang: he forbade the killing and had offenders beheaded. The entries on the campaigns of 1517 and 1518 and on most months of 1528 have not been seen.
3. **The people he fought left no words of their own.** What the bandit chiefs, their families, the people of the Guangxi gorge and the townspeople of Nanchang thought is known only from officials who defeated, governed or pitied them. Three groups of villages of the gorge appear in one clause, as people who had come out to ask for terms. Section 9 lists what was looked for.

One feature works in the opposite direction. The disciples kept passages that do him no credit by later standards or by his own: the deception of 1519 and the couriers who by one account died of it, the sale of captured families, the order offering captured women as a reward, his admission that his pupils and he only talked about the unity of knowledge and action. Statements of that kind, preserved by a party that wished him well, carry special weight.

## 4. Source records

Classes: P1 = the person's own text or official paper; P2 = record made at the time by others; P3 = notes of his talk made by a hearer; R1 = early account by someone who knew him; R2 = later narrative or testimony; SC = modern scholarship; RF = reference work or edition. Access: ORIGINAL = read in Chinese (or, for modern works, in the language of publication); VIA = known only through the source named. "Read" means that the passages used were read with about a page on either side. "Searched" means that the rest of the text was searched for named words: names of people and places, and words for captives, sale, families, surrender, massacre, burning, regret, fault, servants, taxes, women and children. The closing check added words for shame, pity and grief in all 38 juan of the *Complete Works*, in the edition of 1572 and in the *Siku* copy. No juan was read from first line to last.

Every link to Chinese Wikisource below is to a fixed revision. Some of those pages assemble their text from page scans that may still be corrected, so a later reader may see small changes.

### 4.1 His own papers

| ID | Work and class | Access | Edition and link | Family | Criticism; how far read |
| --- | --- | --- | --- | --- | --- |
| WYM-S01 | *Wang Wencheng gong quanshu* 王文成公全書 (*Complete Works*), 38 juan. RF | ORIGINAL | Facsimile in the *Sibu congkan* of the printing of Longqing 6 (1572) by the censor Xie Tingjie; transcription at [preface](https://zh.wikisource.org/w/index.php?oldid=2661514), [contents](https://zh.wikisource.org/w/index.php?oldid=2661516) | Disciples' edition | The container for WYM-S02 to WYM-S18. Compiled by Qian Dehong and Wang Ji after his death. The transcription has no punctuation and drops some characters; see WYM-S19 |
| WYM-S02 | Memorials to the throne, juan 9 to 15. P1 | ORIGINAL | [9](https://zh.wikisource.org/w/index.php?oldid=2661526), [10](https://zh.wikisource.org/w/index.php?oldid=2661527), [11](https://zh.wikisource.org/w/index.php?oldid=2661528), [12](https://zh.wikisource.org/w/index.php?oldid=2661529), [13](https://zh.wikisource.org/w/index.php?oldid=2661530), [14](https://zh.wikisource.org/w/index.php?oldid=2661531), [15](https://zh.wikisource.org/w/index.php?oldid=2661532) | His own voice; interested | Written to a court that could reward or punish him. The numbers of killed and captured are also the basis of rewards. The texts read do not say who drafted them. They fix what he told the court and, against his interest, much that he did. About thirty read in part; the rest searched |
| WYM-S03 | Public orders, notices and replies to subordinates, juan 16 to 18 and 28. P1 | ORIGINAL | [16](https://zh.wikisource.org/w/index.php?oldid=2661533), [17](https://zh.wikisource.org/w/index.php?oldid=2661534), [18](https://zh.wikisource.org/w/index.php?oldid=2661535), [28](https://zh.wikisource.org/w/index.php?oldid=2661545) | His own voice; official | The best evidence for what he ordered. They do not show that an order was carried out. Notices to the public also threaten and persuade. Juan 28 adds papers found later, among them those from Luling. About forty read in part; the rest searched |
| WYM-S04 | Letters, juan 4 to 6, 21, 26 and 27. P1 | ORIGINAL | [4](https://zh.wikisource.org/w/index.php?oldid=2661521), [5](https://zh.wikisource.org/w/index.php?oldid=2661522), [6](https://zh.wikisource.org/w/index.php?oldid=2661523), [21](https://zh.wikisource.org/w/index.php?oldid=2661538), [26](https://zh.wikisource.org/w/index.php?oldid=2661543), [27](https://zh.wikisource.org/w/index.php?oldid=2661544) | His own voice; private or semi-public | Chosen by disciples, who removed what they judged immature (see Section 3). Julia Ching counts about 160 surviving letters to about a hundred people. Year headings were added by editors and are not always right: the letter on "bandits in the heart" is headed Dingchou (1517) but was written on the eve of the attack of Zhengde 13/1/7. Letters received are mostly lost except where he quotes them. Letters used were read whole or nearly whole; the rest searched |
| WYM-S05 | Essays, prefaces, inscriptions, offerings, rules for students, poems, juan 7, 8, 19, 20 and 22 to 26. P1 | ORIGINAL | [7](https://zh.wikisource.org/w/index.php?oldid=2661524), [8](https://zh.wikisource.org/w/index.php?oldid=2661525), [19](https://zh.wikisource.org/w/index.php?oldid=2661536), [20](https://zh.wikisource.org/w/index.php?oldid=2661537), [23](https://zh.wikisource.org/w/index.php?oldid=2661540), [24](https://zh.wikisource.org/w/index.php?oldid=2661541), [25](https://zh.wikisource.org/w/index.php?oldid=2661542), [26](https://zh.wikisource.org/w/index.php?oldid=2661543) | His own voice; literary | Inscriptions, offerings and poems follow the manners of their kinds. They show what he chose to say, not simply what he felt. Pieces used were read; the poems were searched, and a few on the campaigns read |
| WYM-S06 | *Chuanxilu*, part two (juan 2): letters to Gu Lin, Zhou Chong, Lu Cheng, Ouyang De, Luo Qinshun and Nie Bao, and two instructions for schools. P1 | ORIGINAL | [juan 2](https://zh.wikisource.org/w/index.php?oldid=2661518); English in WYM-S34 | His own voice; chosen by disciples | Nan Daji printed a first set of letters in 1524. The part as it stands is Qian Dehong's arrangement: he left out two letters, added the second to Nie Bao, and says that he turned the part into questions and answers. The letters to Gu Lin (1525), Ouyang De (1526) and Nie Bao (1526 and 1528) are later than Nan's printing. The words are Wang's own; Luo Qinshun quoted two of the letters in 1528 almost as they stand (WYM-S31). Closest layer of the *Chuanxilu* to its author. The letters used were read in long extracts; the rest searched |
| WYM-S08 | "Inquiry on the Great Learning" 大學問, juan 26. P1 or P3 | ORIGINAL | [juan 26](https://zh.wikisource.org/w/index.php?oldid=2661543) | Taken down by Qian Dehong | Qian's notes say that Wang gave this lesson to new pupils by word of mouth, let it be written down in the eighth month of 1527, and then wrote that he did not wish it to go out lightly. Read in extracts |
| WYM-S19 | *Wang Wencheng quanshu* 王文成全書, *Siku quanshu* copy. RF | ORIGINAL | Juan 9: [818312](https://zh.wikisource.org/w/index.php?oldid=818312); other juan N at revision 818303 + N, except juan 33, [5850360](https://zh.wikisource.org/w/index.php?oldid=5850360) | Copy of WYM-S01 | An eighteenth-century court copy of the same work, so not an independent witness. Used to supply characters that the transcription of WYM-S01 drops and to compare dates. It has slips of its own: it dates the proclamation to the Litou bandits a year too late |
| WYM-S20 | Reports by officers and petitions by local people, quoted inside his memorials. P2 | VIA WYM-S02 | As WYM-S02 | Officers under his command; local petitioners | The officers reported deaths for which they would be rewarded. The petitioners' words were shortened and arranged by officials. They are the only trace of several events, among them the families burned in three camps in 1517 and the deaths from hunger in the hills of the Eight Stockades in 1528 |
| WYM-S43 | Public papers of the three campaigns left out of the first collection 三征公移逸稿, juan 30 and 31. P1 | ORIGINAL | [30](https://zh.wikisource.org/w/index.php?oldid=2661547), [31, first part](https://zh.wikisource.org/w/index.php?oldid=2661548), [31, second part](https://zh.wikisource.org/w/index.php?oldid=2661549) | His own voice; official; gathered by Shen Qiyuan | 138 orders and replies by the editors' headings. Qian's note is dated Longqing 4/8/1 (1570). As orders they prove what was ordered. The research lane did not use them; the audit read or searched them, and the passages used here were read again |

### 4.2 The teaching as noted by hearers

| ID | Work and class | Access | Edition and link | Family | Criticism; how far read |
| --- | --- | --- | --- | --- | --- |
| WYM-S07 | *Chuanxilu*, part one (juan 1) and part three (juan 3). P3 | ORIGINAL | [juan 1](https://zh.wikisource.org/w/index.php?oldid=2661517), [juan 3](https://zh.wikisource.org/w/index.php?oldid=2661519); English in WYM-S34 | Disciples: Xu Ai, Lu Cheng, Xue Kan (part one); Chen Jiuchuan, Huang Zhi, Huang Xingzeng, Qian Dehong and others (part three) | Part one was printed at Ganzhou in 1518, while he lived and governed there. Its first note-taker, Xu Ai, reports that Wang objected to a private record of his words, comparing his teaching to medicine given for a particular illness. Part three was printed in 1556. Qian says that he cut a circulated collection to a third, then added sayings "其語之不背者" ("whose words did not go against" the teaching; this study's rendering) and dropped what was "影響不真" ("shadowy and not true"). It is therefore a selection by one disciple with a view of what the teaching was. Read around each passage used; the rest searched |

### 4.3 Disciples, friends and allies

| ID | Work and class | Access | Edition and link | Family | Criticism; how far read |
| --- | --- | --- | --- | --- | --- |
| WYM-S09 | Chronological biography 年譜, juan 32 to 34, with supplements in 35 and 36, by Qian Dehong with others; completed in 1563. R1 and R2 | ORIGINAL | [32](https://zh.wikisource.org/w/index.php?oldid=2661550), [33](https://zh.wikisource.org/w/index.php?oldid=2661551), [34](https://zh.wikisource.org/w/index.php?oldid=2661552), [35](https://zh.wikisource.org/w/index.php?oldid=2661553), [36](https://zh.wikisource.org/w/index.php?oldid=2661554) | Disciples | Begun by several pupils and finished thirty-four years after his death. Qian joined him only in 1521 and used documents and other pupils' memories for earlier years. Devotional; includes wonders. It also keeps awkward facts. Read in long extracts for 1506 to 1529 |
| WYM-S10 | Account of conduct 行狀 by Huang Wan, juan 37. R1 | ORIGINAL | [juan 37](https://zh.wikisource.org/w/index.php?oldid=2661555) | Disciple, colleague, father-in-law of his son | Presented as written for the burial of 1529, but the received text mentions the affair of the Datong mutiny and disputes of the 1530s, so it was finished or revised later, by a man who had been attacked for his sake. Full on the stratagems of 1519. Read in extracts |
| WYM-S11 | Epitaph 墓誌銘 by Zhan Ruoshui, juan 37. R1 | ORIGINAL | [juan 37](https://zh.wikisource.org/w/index.php?oldid=2661555) | Friend and rival teacher; uses WYM-S10 | Independent on what Wang told him at Chuzhou about the pretended drowning; otherwise he says that he works from Huang's account. Read |
| WYM-S12 | "Record of the letters that sowed distrust in the campaign against Chenhao" 征宸濠反間遺事, juan 38, by Qian Dehong, 1535. R1 | ORIGINAL | [juan 38](https://zh.wikisource.org/w/index.php?oldid=2661556) | Disciples; from Long Guang, an aide who took part | Written sixteen years after the event from drafts and memories supplied by Long Guang. Qian says that he had found nothing on the matter in the memorials and official papers. Read almost whole |
| WYM-S13 | Memorial in his defence by Lu Cheng 辯忠讒以定國是疏, juan 38, 1522. R1 | ORIGINAL | as WYM-S12 | Disciple; advocate | Lists six charges in order to answer them, which preserves the charges. Numbers for Nanchang are an advocate's. Read |
| WYM-S14 | Memorial by Huang Wan on rewards for the campaign 明軍功以勵忠勤疏, juan 38. R1 | ORIGINAL | as WYM-S12 | Disciple; advocate | Second statement by the author of WYM-S10, and the earlier of the two. It asks the throne to recall Wang from Guangdong and Guangxi, so it was written in 1527 or 1528. Read |
| WYM-S15 | Memorial by Huo Tao on the Guangxi campaign 地方疏, juan 38. R1 | ORIGINAL | as WYM-S12 | Guangdong official; ally at court | Written by a man from the region who wanted the bandits crushed. He repeats the critics' question before answering it. Read |
| WYM-S16 | Record of a portrait by Xu Jie 陽明先生畫像記, juan 38. R2 | ORIGINAL | as WYM-S12 | Admirer; later grand secretary | Hearsay from old men of Ji'an and Ganzhou about twenty years after the event. Read |
| WYM-S17 | Record of the pacification of Litou by Fei Hong 平浰頭記, juan 38. R1 | ORIGINAL | as WYM-S12 | Former grand secretary; commissioned text | Follows Wang's own report closely, so it adds little as a witness to the end of Chi Zhongrong. Read |
| WYM-S49 | Obituary notice to the pupils 訃告同門 by Qian Dehong and Wang Ji, early 1529, juan 37. R1 | ORIGINAL | as WYM-S10 | Disciples, both parties to the dispute over the four sentences | The earliest account of the evening when Wang judged between them, and the only one that both signed. Read |
| WYM-S18 | Epitaph for his father Wang Hua by Yang Yiqing, juan 37. R1 | ORIGINAL | as WYM-S10 | Senior official; friend of the family | Used for the flogging and for the father's words to his son. Read in part |

### 4.4 Court record, critics and later historians

| ID | Work and class | Access | Edition and link | Family | Criticism; how far read |
| --- | --- | --- | --- | --- | --- |
| WYM-S21 | *Yanshantang bieji* 弇山堂別集, juan 27, by Wang Shizhen (1526 to 1590): critical notes that quote or paraphrase the *Veritable Records* of the Zhengde reign and reply to them. P2 inside R2 | VIA for the *Records*; ORIGINAL for the reply | [juan 27](https://zh.wikisource.org/w/index.php?oldid=14182336) | *Records*: court compilers under Yang Tinghe, Fei Hong and Dong Qi. Reply: historian with access to the *Records* | Wang Shizhen says that the compilers disliked Wang Shouren. He quotes them to refute them, so harsh wording is unlikely to be softened. Set beside the original entry on Nanchang (WYM-S44), his quotation leaves out that Wang forbade the killing and had offenders beheaded |
| WYM-S44 | *Wuzong shilu* 武宗實錄 (*Veritable Records* of the Zhengde reign), juan 20 and 176, Ming manuscript copy in the National Library of China. P2 | ORIGINAL | Page images at archive.org, items nlc-892-cbm0106-366470 (image 28) and nlc-892-cbm0106-366485 (images 74 and 79 to 81) | Court compilers under Yang Tinghe, Fei Hong and Dong Qi | Hostile to Wang by the judgment of Wang Shizhen (WYM-S21). Read by eye by the auditor, who added the punctuation; the synthesis used his transcript. The copy has a gap from the autumn of 1517 to the sixth month of 1518 |
| WYM-S45 | *Shizong shilu* 世宗實錄 (*Veritable Records* of the Jiajing reign), juan 94 and 98, the same manuscript copy. P2 | ORIGINAL | As WYM-S44, items nlc-892-cbm0107-366497 (images 151 and 152) and nlc-892-cbm0107-366498 (images 21 and 22) | Court compilers; quotes the emperor | The emperor's words on the campaign of 1528 are the court's own record. They come from a ruler who in the second of the two answers forbids Wang's teaching. Read as WYM-S44 |
| WYM-S46 | *Shizong shilu*, juan 1 to 20, in an open transcription. P2 | ORIGINAL | [juan 8](https://zh.wikisource.org/w/index.php?oldid=2125014) | As WYM-S45 | Used for the date of the earldom. The rest searched by the auditor |
| WYM-S47 | *Guangdong tongzhi* 廣東通志, *Siku quanshu* copy, juan 60: Zhu Yunming 祝允明, record of the Pavilion of Manifest Loyalty 顯忠亭記; Wang Shizhen, record of the pacification of Cengang 平岑岡寇記. R1 and R2 | ORIGINAL | [juan 60](https://zh.wikisource.org/w/index.php?oldid=14230366) | Zhu: man of letters, writing at the request of the family of the magistrate Wang Tianyu. Wang Shizhen: as WYM-S22 | The pavilion was built in 1524. Zhu praises the magistrate, and what he says of the troops at Nanchang serves that praise, but he does not depend on Wang or his pupils. Both texts read |
| WYM-S48 | *Houjian lu* 後鑒錄, middle part: the court's verdicts on the prince's followers. P2 | ORIGINAL | [text](https://zh.wikisource.org/w/index.php?oldid=1753887) | Judicial record; the page names no compiler | Used for the list of prisoners already dead and for the charge against Ji Yuanheng. Hits read |
| WYM-S22 | Life of Wang Shouren by Wang Shizhen, in Jiao Hong's *Guochao xianzheng lu* 國朝獻徵錄, juan 9. R2 | ORIGINAL | [juan 9](https://zh.wikisource.org/w/index.php?oldid=2432353) | Same author as the reply in WYM-S21; uses the biography | Admiring of his skill, sceptical of his candour. Read in extracts |
| WYM-S23 | Anonymous life in the same collection. R2 | ORIGINAL | as WYM-S22 | Unknown author | Preserves the wording of Gui E's attack. Read in part |
| WYM-S24 | *Ming shi* 明史, juan 195 (his biography), completed in the eighteenth century. R2 | ORIGINAL | [juan 195](https://zh.wikisource.org/w/index.php?oldid=14172234) | Qing official history; draws on earlier lives | Two centuries later. Where it agrees with the biography it is not a second witness. It also had the *Records*. Read whole or nearly so |
| WYM-S25 | *Ming shi*, other juan. R2 | ORIGINAL | [17](https://zh.wikisource.org/w/index.php?oldid=14172178), [117](https://zh.wikisource.org/w/index.php?oldid=14172062), [188](https://zh.wikisource.org/w/index.php?oldid=14172218), [196](https://zh.wikisource.org/w/index.php?oldid=14250967), [197](https://zh.wikisource.org/w/index.php?oldid=14172238), [200](https://zh.wikisource.org/w/index.php?oldid=14172248), [220](https://zh.wikisource.org/w/index.php?oldid=14172296), [283](https://zh.wikisource.org/w/index.php?oldid=14172446), [304](https://zh.wikisource.org/w/index.php?oldid=14172497), [317](https://zh.wikisource.org/w/index.php?oldid=14172525) | As WYM-S24 | Lives of Gui E, Xi Shu, Zhang Yong and others; the chapter on the native officials of Guangxi; juan 196 also for the beating of the officials who protested in the Great Rites dispute; juan 188 for a censor punished in 1506 for the same cause as Wang. Searched for his name; hits read |
| WYM-S26 | *Mingshi jishi benmo* 明史紀事本末, juan 39, 47, 48 and 53, by Gu Yingtai, early Qing. R2 | ORIGINAL | [39](https://zh.wikisource.org/w/index.php?oldid=1554430), [47](https://zh.wikisource.org/w/index.php?oldid=1318659), [48](https://zh.wikisource.org/w/index.php?oldid=1318664), [53](https://zh.wikisource.org/w/index.php?oldid=1502164) | Compilation from earlier books | Its account of Litou follows his report; its account of the couriers follows WYM-S10. Read in extracts |
| WYM-S27 | *Yanjiao jiwen* 炎徼紀聞, juan 1 and 2, by Tian Rucheng. R2 | ORIGINAL | [1](https://zh.wikisource.org/w/index.php?oldid=1341044), [2](https://zh.wikisource.org/w/index.php?oldid=1341045) | Official who served in Guangxi within about ten years; critic from the side of severity | Collected what "elders" and fellow officials said. He blames Wang for sparing the Tianzhou chiefs, so his report that Wang promised not to kill them is not flattery. Misdates the gorge campaign. Read in extracts |
| WYM-S28 | *Gujin tushu jicheng* 古今圖書集成, Fangyu huibian, Zhifang dian, juan 1452. R2 | ORIGINAL | [juan 1452](https://zh.wikisource.org/w/index.php?oldid=1938769) | Imperial encyclopedia; copies Guangxi local records | Eighteenth-century compilation. The source of its anecdotes is only partly named. Hits read |
| WYM-S29 | *Jinyan* 今言, juan 4, by Zheng Xiao, preface 1566. R2 | ORIGINAL | [juan 4](https://zh.wikisource.org/w/index.php?oldid=1497697) | Official and historian; favourable | Short notes by a man of the next generation. Hits read |
| WYM-S30 | *Wanli yehuo bian* 萬曆野獲編, juan 20, by Shen Defu. R2 | ORIGINAL | [juan 20](https://zh.wikisource.org/w/index.php?oldid=2631711) | Late Ming collector of court gossip | Used for Lu Cheng and the Great Rites. Hits read |
| WYM-S31 | Letters by Luo Qinshun, appendix to *Kunzhi ji* 困知記: to Wang Yangming, summer 1520 and winter 1528; to Ouyang De, autumn 1534. P2 | ORIGINAL | [appendix](https://zh.wikisource.org/w/index.php?oldid=14255025) | Critic; scholar of the Zhu Xi school | A courteous opponent who names a chronological error. Read in extracts. The second letter to Wang is dated in the season of his death |
| WYM-S32 | *Mingru xue'an* 明儒學案, juan 10 and 13, by Huang Zongxi. R2 | ORIGINAL | [10](https://zh.wikisource.org/w/index.php?oldid=14214801), [13](https://zh.wikisource.org/w/index.php?oldid=14214804) | Heir of the school | Background only |
| WYM-S33 | *Ming tongjian* 明通鑑, juan 54, by Xia Xie. R2 | ORIGINAL | [juan 54](https://zh.wikisource.org/w/index.php?oldid=2550858) | Nineteenth-century annals | Used for the accusation of 1522. Hits read |
| WYM-S50 | *Analects* 論語, 17.3 and 20.2, received text. RF | ORIGINAL | [book 17](https://zh.wikisource.org/w/index.php?oldid=1075085), [book 20](https://zh.wikisource.org/w/index.php?oldid=2175814) | The text every examination candidate knew by heart | Used only for the source of a saying discussed in the *Chuanxilu* and of a phrase in his papers of 1517 and 1521. Passages read |
| WYM-S42 | *Siku quanshu zongmu tiyao* 四庫全書總目提要, juan 171, notice of the *Complete Works*. R2 | ORIGINAL | [juan 171](https://zh.wikisource.org/w/index.php?oldid=13501348) | Qing court bibliographers | States who edited each part. Read |

### 4.5 Translations and modern scholarship

| ID | Work and class | Access | Edition and link | Criticism; how far read |
| --- | --- | --- | --- | --- |
| WYM-S34 | Frederick Goodrich Henke, *The Philosophy of Wang Yang-ming* (Chicago: Open Court, 1916). Translation | TRANSLATION | [text](https://archive.org/download/philosophyofwang00wangiala/philosophyofwang00wangiala_djvu.txt) | The only complete English *Chuanxilu* found openly readable. Often loose; it takes 大人 ("great person") as "adult". Cited only where checked against the Chinese |
| WYM-S35 | Julia Ching, *The Philosophical Letters of Wang Yang-ming* (Canberra: ANU Press, 1972). Translation | TRANSLATION | [PDF](https://openresearch-repository.anu.edu.au/bitstreams/d00818c1-d86f-48ba-bf22-3bda1f3c7c6e/download) | Scholarly translation of sixty-seven letters from the same edition as WYM-S01, with notes. Used for the letters it contains |
| WYM-S36 | George L. Israel, "The Trouble with Wang Yangming", *Made in China Journal* 6.3 (2021), from p. 54. SC | ORIGINAL | [doi](https://doi.org/10.22459/MIC.06.03.2021.05), [PDF](https://press-files.anu.edu.au/downloads/press/n9864/pdf/05_china_column_israel.pdf) | Survey of political readings by the author of a monograph on the campaigns. Read whole |
| WYM-S37 | George L. Israel, "Wang Yangming in Beijing, 1510-1512", *Journal of Chinese History* 1.1 (2017), pp. 59-91. SC | ORIGINAL | [doi](https://doi.org/10.1017/jch.2016.21) | Skimmed for method and bibliography |
| WYM-S38 | Dong Ping, *Historical Background of Wang Yang-ming's Philosophy of Mind* (Singapore: Springer, 2020), chapters 4 and 6. SC | ORIGINAL | [chapter 4](https://doi.org/10.1007/978-981-15-3036-4_4), [chapter 6](https://doi.org/10.1007/978-981-15-3036-4_6) | Admiring; follows the biography closely and seldom tests it. Chapter 4 read in extracts, chapter 6 searched |
| WYM-S39 | Charles Kian Hoe Wong, "New Military Culture of the Mid-Ming Literati: Its Origins, Development, and Legacy" (DPhil thesis, University of Oxford, 2020). SC | ORIGINAL | [doi](https://doi.org/10.5287/ora-zbkkpkxa1) | On officials as commanders. Searched for the campaigns; hits read |
| WYM-S40 | Bryan W. Van Norden, "Wang Yangming", *Stanford Encyclopedia of Philosophy*, 2014, revised 17 September 2024. SC | ORIGINAL | [entry](https://plato.stanford.edu/entries/wang-yangming/) | Introduction to the philosophy. Read |
| WYM-S41 | "Wang Yangming (Wang Shou-Jen)", *Internet Encyclopedia of Philosophy*. SC | ORIGINAL | [entry](https://iep.utm.edu/wangyang/) | Introduction; favourable on the official career. Read in part |

## 5. Families, parties and dependencies

**One party: the disciples.** Xu Ai, Lu Cheng, Xue Kan, Chen Jiuchuan, Huang Xingzeng, Huang Honggang, Ouyang De, Nie Bao, Qian Dehong, Wang Ji, Huang Wan and Long Guang loved him, defended him under attack, and later edited one another's memories. However many of them say a thing, they count here as one witness. Xu Jie and Huo Tao are allies of a looser kind and are not used as independent support for his good character.

**What stands apart from them.**

- The *Veritable Records* of the Zhengde reign (WYM-S44, and quoted in WYM-S21), compiled at a court where several ministers disliked him, and those of the Jiajing reign (WYM-S45), which quote an emperor who had turned against him.
- Zhu Yunming, who wrote for the family of a magistrate who died at Nanchang (WYM-S47).
- Zhan Ruoshui, where he reports what Wang himself told him (WYM-S11).
- Luo Qinshun, an opponent in argument (WYM-S31).
- Tian Rucheng, who thought him too lenient in Guangxi (WYM-S27).
- Gui E and the other ministers whose memorials are quoted in WYM-S22 to WYM-S25. They were rivals, so their hostility is as interested as the disciples' praise.
- Officers and petitioners quoted inside his memorials (WYM-S20). They were his subordinates, but they sometimes say what he does not.

**Chains of copying that must not be counted twice.**

| Event | First source | Later texts that follow it |
| --- | --- | --- |
| Seizure of Chi Zhongrong, 1518: questioned and jailed (WYM-C049, WYM-C050, WYM-C105) | His memorial of Zhengde 13/4/20 (WYM-S02) | Fei Hong (WYM-S17); *Jishi benmo* 48 (WYM-S26) |
| Seizure of Chi Zhongrong, 1518: about ninety men killed at dawn (WYM-C050) | Biography (WYM-S09) | Wang Shizhen's life (WYM-S22); *Ming shi* 195 (WYM-S24) |
| Couriers of 1519: household men paid, betrayed on purpose, and killed by the prince (WYM-C065) | Long Guang through Qian Dehong (WYM-S12) | None found |
| Couriers of 1519: actors paid so that their families would be provided for (WYM-C065) | Huang Wan (WYM-S10, S14) | The Jiangxi dispatch of 1567 on the return of his title (printed in juan 38); *Jishi benmo* 47 (WYM-S26); Dong Ping (WYM-S38) |
| Killing of civilians at Nanchang, 1519 (WYM-C068) | *Veritable Records* (WYM-S44); separately, the charges listed by Lu Cheng (WYM-S13); separately again, Zhu Yunming (WYM-S47) | *Ming shi* 195 and *Jishi benmo* 47 give shorter versions whose source they do not name |
| Attack on the Guangxi gorge, 1528 (WYM-C090 to WYM-C095) | His memorial and the officers' report inside it (WYM-S02, S20) | Huang Wan, the biography, *Ming shi* 317, *Jishi benmo* 39. Tian Rucheng gives a different, smaller figure for heads taken in the gorge. That villages attacked had first been accepted is known only from an order that the first editors left out (WYM-S43; WYM-C101, WYM-C102) |

**His own reports about himself.** For acts that tell against him, or that he had no reason to invent, his memorials are strong evidence even though they stand alone. For motives and for the conduct of his enemies they are the word of one party.

## 6. Language and text

- The Chinese was read by the research analyst without a specialist in Ming official prose or in the recorded talk of the period. Readings of administrative terms and of the late colloquial passages should be checked by such a specialist before publication.
- Quotations from the *Complete Works* follow the transcription of the 1572 edition, which has no punctuation. Variant characters are given in their common printed forms. Where the transcription drops a character, the missing one is supplied from the *Siku* copy and put in square brackets. No other changes were made.
- English renderings are this study's own unless a translator is named. Henke and Ching are quoted only where their version was compared with the Chinese.
- The heading of a paper can carry a wrong or doubtful date. The proclamation to Litou is headed with the fifth month of 1517 in the edition of 1572 and of 1518 in the *Siku* copy, while his memorial of 1518 and the biography put it in the ninth month of 1517 (WYM-C044). The report of victory of 1528 is headed with the tenth month in the edition of 1572 and with the seventh in the *Siku* copy. The seventh is right, since the next memorial, of the twelfth day of that month, takes the victory as known.
- *Zei* 賊 and *zhai* 寨 are the officials' words for people they called bandits and for their settlements. *Yao* and *Zhuang* are written in the sources as 猺 and 獞, with the sign for a dog; *She* is written 輋 in the edition used. The dossier writes "the people whom the officials called bandits" where the distinction matters and otherwise "bandits" as a term of the documents.
- Numbers such as "3,168 followers" are tallies of heads and prisoners made for rewards. They are not counts of all the dead: several reports say that those who fell, starved or drowned were beyond counting. The round figures for the starved and the drowned in 1528 are estimates by the officers who had pursued them.

## 7. What was sought and not obtained

| Sought | Result |
| --- | --- |
| *Veritable Records* of the Zhengde and early Jiajing reigns | The research lane reached them only through WYM-S21. The audit found that the page images at archive.org can be read and read six entries (WYM-S44, WYM-S45); Chinese Wikisource has juan 1 to 20 of the Jiajing reign (WYM-S46). Not seen: the campaigns of 1517 and 1518, where the copy has a gap, and most months of 1528. The database of Academia Sinica needs a session, and ctext.org and the Korean database refused access |
| *Guoque* 國榷, juan 49 to 54 | Not on Chinese Wikisource |
| Huang Wan's *Mingdao bian* 明道編 (his later criticism of Wang) and Chen Jian's *Xuebu tongbian* 學蔀通辨 | Not found in an open transcription. Two hostile or disappointed voices are therefore missing |
| Wing-tsit Chan's translation of 1963 | Not openly readable; not used |
| Israel's monograph and dissertation on the campaigns, Leo Shin on the Guangxi frontier, Timothy Brook on the Annam accusation, Tu Wei-ming, Ivanhoe, Angle, Shimada, Qian Mu, Chu Hung-lam | Not openly readable in the time available. Known only through the works that cite them; see Section 8 |
| HTML pages of *Made in China Journal* | Refused (403); the publisher's open PDF was used instead |
| Local gazetteers of Ganzhou, Longnan, Heping, Chongyi, Nanchang and Xunzhou | Not found as open text. The research lane used the Guangxi extracts in WYM-S28. The audit also read what the provincial gazetteers of Guangdong, Guangxi and Jiangxi and the collection *Yuexi wenzai* say of him (04, A.2); only WYM-S47 supports a claim |

## 8. Leads not opened

Nothing below supports a claim.

- **WYM-L01.** Leo K. Shin, *The Making of the Chinese State* (2006), on the Guangxi campaign and the frontier peoples; cited by Israel (WYM-S36).
- **WYM-L02.** George L. Israel, *Doing Good and Ridding Evil in Ming China* (2014) and the dissertation behind it, the fullest study in English of the campaigns.
- **WYM-L03.** Timothy Brook's essay on the later accusation that Wang had crossed into Annam; cited by Wong (WYM-S39).
- **WYM-L04.** Wang Ji's own account of the four sentences, which gives his side of the conversation of 1527.
- **WYM-L05.** Huang Wan's *Mingdao bian*, for a disciple who turned critic.
- **WYM-L06.** Chen Jian's *Xuebu tongbian*, for the case against the compilation of Zhu Xi's letters.
- **WYM-L07.** The *Veritable Records* for the months not yet read, above all 1517, 1518 and most of 1528, for the ministry's own tallies, the memorials against him and the court's debate on Guangxi.
- **WYM-L08.** Genealogies and stelae of the Chi 池, Xie 謝 and Lan 藍 families, and Yao and Zhuang oral or ritual texts from the gorge.

A specialist would open WYM-L02, L07 and L08 first.

## 9. People affected: whose words survive

| People | What was looked for | What was found |
| --- | --- | --- |
| Those called bandits in southern Jiangxi, among them people described as She and Yao | Names of chiefs and places, and the words for surrender, petition, complaint and family in the juan listed in Section 4, *Ming shi* and *Jishi benmo* | No text of their own. A few words of Chi Zhongrong are reported in the memorial and the biography. Petitions from settlers against them are quoted, and one of these admits that some had been settled there by an earlier governor to clear hill land. The families burned in three camps in 1517 appear in one sentence of an officers' report, as the reason why few heads could be handed in |
| Women and children taken in 1517, 1518 and 1528 | The words for captives, dependents, sale, women and return | Numbers and rules for disposal. No name and no words |
| Couriers of 1519 and their families | Accounts of the stratagem | Long Guang's complaint, sixteen years later, that trusted household men had been killed and their service left out of the report. No names |
| Townspeople of Nanchang | Words for killing, looting, resentment | Gladness at his coming and resentment afterwards, both reported by the *Veritable Records*; a thankful population reported by the *Ming shi*. No testimony by a resident |
| Residents of Luling, 1510, and of Dongxiang, 1521 | Petitions, proposals and replies | A resident's proposal to widen the lanes, which he adopted in part, and a request about the garrison, which he refused, both in his notice (juan 28). Chen He and others of Dongxiang had petitioned; only his reply survives (juan 31) |
| Lu Su and Wang Shou of Sien and Tianzhou, and their followers | Petitions and later behaviour | Their petitions, as summarised in his memorials; their reported fear that he would deceive them; a shrine at Tianzhou reported later |
| People of the gorge and the Eight Stockades | Same words, and *Ming shi* 317 | No words of their own. An order says that the people of Xiantai, Huaxiang and Shima came out and asked for terms (juan 30). The dead are described by the officers who pursued them |
| Registered households under the ten-family system | Complaints, evasion, petitions | No petition found. His own notice anticipates that people would dislike the system, and in 1528 he heard that officials used the registers to extort and harass (juan 30) |
| Ji Yuanheng and his family | Lives, epitaphs, petitions | Reported words of his wife in prison (*Ming shi* 195); no text by Ji on the mission |
| His servants, wives and sons | Letters, biography | His letters about servants; no reply from any of them |

The searches covered the Chinese texts listed in Section 4 and nothing in Yao, She, Zhuang or Vietnamese. That no voice was found there says nothing about what such records may hold.
