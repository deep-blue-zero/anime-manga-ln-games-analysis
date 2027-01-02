---
study_id: historical-ethical-agents
artifact_id: HEA-HAN-01
artifact_type: historical_source_basis
scope: HAN_FEI
generation: HEA-V1
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
canonical_home: studies/historical-ethical-agents/subjects/han-fei/01_SOURCE_BASIS.md
---

# Han Fei: source basis

This file states what is known about Han Fei (韓非), through whom, and with what weight. The readings are in [02_SOURCE_READINGS.md](02_SOURCE_READINGS.md) and the claims in [03_EVIDENCE_LEDGER.jsonl](03_EVIDENCE_LEDGER.jsonl). The governing rules are in the [research method](../../HISTORICAL_RESEARCH_METHOD.md). The research was done under version 1.6 and the audit under version 1.8. At synthesis the file was brought under version 1.9 and changed where the [audit](04_INDEPENDENT_AUDIT.md) required it. Part C of the audit lists what was done. Parts D, E and F report the closing check, the second check and a reading of the wording that the second check had repaired.

## 1. Identity and scope

Han Fei was a lesser prince of the state of Han (韓) (HAN-C001). Qin put him to death (HAN-C002). According to Sima Qian this was in 234 or 233 BCE, after his king had sent him there as an envoy (HAN-C065). A book of fifty-five chapters, the *Han Feizi* (韓非子), carries his name. No primary source read here gives a year of birth. The registry's "c. 280" is a usual modern estimate (HAN-S47, introduction), and the grounds for it were not found.

The evidence falls into two parts that hardly touch. The book is long and says almost nothing about its author. The reports about the man are few and late, and most of them come from one historian who had read the book. The dossier therefore keeps three questions apart: what the chapters say, what Sima Qian's biography says, and what can be known about the man. A sentence in a chapter is evidence of a doctrine. It is not evidence that its author acted on it.

Four conventions are used throughout.

- "Han" without addition means the pre-imperial state (韓). The later empire (漢) is called the Han dynasty.
- Dates are BCE unless marked CE. The dates of later authors are the usual reference dates and are not argued here.
- The *Han Feizi* is cited by chapter and section of the digital text in the Thesaurus Linguae Sericae (TLS). "49.30a" is section 30a of chapter 49. Old editions are cited by *juan* (卷), the volumes of the traditional division.
- English renderings without a translator's name, here, in the readings and in the ledger, are the study's own. Those from the *Han Feizi* were compared with the translations of Christoph Harbsmeier (HAN-S30, HAN-S31).

## 2. Analysis units

| Unit | Code | Boundary | Result of the research |
| --- | --- | --- | --- |
| `hist:han-fei@hanfeizi-core-chapters` | `AT` | The voice of twenty-four chapters: 7, 9, 11-13, 17, 18, 22, 23, 30-39, 41, 45, 46, 49 and 50 | A cautious choice and not a boundary of authorship. Rich and usable as articulated thought, provided that the chapter is named each time. That Han Fei wrote all of it is disputed (HAN-C019) |
| `hist:han-fei@shiji-63` | `HR` | Han Fei as Sima Qian describes him in *Shiji* 63, with the historian's closing comment | Usable as a short portrait |
| `hist:han-fei@recoverable-person` | `HA` | The man, so far as evidence allows | Too thin for any judgement of conduct. Only his death has two independent lines of tradition. His birth and his embassy rest on one. The rest is contested, weak or unknown |
| `hist:han-fei@hanfeizi-outside-core` | `AT`, registered as "address only" | The thirty-one chapters that are not in the core: 1-6, 8, 10, 14-16, 19-21, 24-29, 40, 42-44, 47, 48 and 51-55 | Not one body of thought. The ledger uses the name so that a claim about such a chapter has a place. No construct is judged for the thirty-one as a whole |
| `hist:han-fei@hanfeizi-wider-corpus` | `AT`, retired | Twenty-four of the thirty-one, without 1, 2, 20, 21, 42, 53 and 55 | Was retired in the registry after the synthesis. The boundary was wrong, and the chapters inside it were never one body of thought |

Of the chapters outside the core, seven need separate treatment: 1, 2, 20, 21, 42, 53 and 55. Section 4.3 gives the reasons. Chapter 2 is the most important of them for the man.

**How claims are graded.** For the chapters a claim says what a chapter presents, and its certainty is certainty about the text. A chapter that says something says it, so most of these claims are established. That grade does not mean that the thing said is true, or that Han Fei wrote it. Authorship is one separate claim (HAN-C019). For the portrait the grade is likewise about what *Shiji* 63 says, and each such claim says so. Whatever is asserted of the man stands on the unit of the person, with its own witnesses. For every claim on the core, the limits say whether it would still stand on chapters 49 and 50 alone, the only two that every list accepts (Section 4.1). `WEAK` can mean a slight witness whom nobody contradicts, or a late story, or one that better evidence contradicts; the limits say which. A claim that would fall if a disputed word were read differently names the other reading and is graded no higher than `CONTESTED`. A claim that holds on every serious reading says so.

**Why the other chapters are not a unit.** The research kept twenty-four of them as a second text unit, `hanfeizi-wider-corpus`. The purpose was sound. They contain some of the statements most often used to defend the teaching (chs 14 and 54, on protecting the weak and bringing gain to the people) and some of the harshest (ch. 48, on covert killing; ch. 44, on ministers who remonstrate). Merged with the core, they would hide whether a verdict rested on the best attested chapters or on doubtful ones. Dropped, they would take evidence on both sides with them. But a unit of articulated thought has to be a bounded set of texts that can be read as one teaching. The core has a positive ground for that: a list on which five scholars are reported to agree, eleven titles in Sima Qian, and a quotation of ch. 13 as Master Han's. The other chapters have in common only that they are not on the list. They include a letter to a king (3), a subject's address (6), sayings in rhyme (5, 8), a dispute about Shen Dao (40), notes on the *Laozi* (20, 21) and pieces close to the *Book of Lord Shang* (53-55). They also disagree with one another on points that matter here:

- Ch. 14 wants power that leaves people no choice but to serve, and calls it dangerous to rely on their love (14.21a). In ch. 28 a ruler who has won people's hearts finds them eager without urging (28.3a).
- Ch. 5 gives the ruler the credit and his ministers the blame (5.9a). Ch. 27 warns, of penalties given in anger, that ruin which falls on one man for another's offence breeds hidden resentment (27.24a).
- Ch. 44 reports that a marquis who killed without measure reigned safely, because he knew how to use ministers (44.39a-40a). For ch. 47 a cruel ruler loses his state as surely as a soft one (47.28a-30a).

To ask what such a collection holds about any question would yield an average and not a view. The evidence is kept all the same. A claim that rests on one of these chapters names it and says that it lies outside the core, and the monograph and the readiness file cite it chapter by chapter, for the hard passages and the mild ones alike. A new address was needed because the old name covered twenty-four chapters and left ch. 2, with the charge against Han Fei, without a place. A single unit of all fifty-five chapters was also considered. It would answer what was read under Han Fei's name. It would not answer what one author thought, and it would join ch. 1, which promises the ruin of Han, to ch. 2, which asks that it be spared.

**Phases and further units considered.** The phase test requires dated evidence for conduct, a real change in the choices open to him, and a difference that merging would hide.

| Considered | Decision | Reason |
| --- | --- | --- |
| Life in Han before the mission | Rejected | One undated report of letters to the king and one line under the year 237 (HAN-C005, HAN-C007). No act can be examined |
| Mission and death in Qin, 234-233 | Rejected as a unit, treated as an episode | It is the only dated conduct, but the witnesses disagree on what he said, to whom, and why he died |
| Earlier and later stages of the teaching | Rejected | No chapter is dated. Zhou Xunchu and Zheng Liangshu proposed stages (HAN-S48 par. 16). Pines says of such proposals, his own included, that they cannot be proved (HAN-S35 p. 82 n. 17) |
| Han Fei in the *Zhanguo ce* story of Yao Jia | Rejected as a unit | One speech in one tale. It is used as a witness against the *Shiji* account (HAN-C012) |
| "Han Fei" in Han-dynasty debate | Rejected | A name for a policy that speakers attack or defend. It tells of reception and not of a person |

## 3. What can be known of the man

### 3.1 The witnesses

**Sima Qian.** Sima Qian (about 145-90 BCE) wrote more than a century after the events. His *Shiji* reports on Han Fei's life in the biography (ch. 63), the annals of Qin (ch. 6), the table of the six states (ch. 15), the history of the house of Han (ch. 45) and the author's preface (ch. 130). It names him only as a writer, or quotes him, in the preface to the table of the twelve lords (ch. 14) and in the chapters on Li Si (ch. 87), Han Anguo (ch. 108) and the wandering swordsmen (ch. 124). These are one witness, with older material inside. For the period of the Warring States he says that the records of the other states had been burned and that he had only the annals of Qin, which he calls brief and without months or days (HAN-S11, preface). The entry for 233 speaks in Qin's own voice: 韓使非來，我殺非 ("Han sent Fei; we killed Fei"). That line is probably the nearest thing to a record from the time.

His interest is visible. He lists Han Fei among men who wrote because they were wronged, in a passage that begins from his own imprisonment (HAN-S13). About seven tenths of the section on Han Fei is a copy of chapter 12, on the difficulty of advising a ruler. It closes with pity for a man who knew the danger and did not escape it.

**The *Zhanguo ce*.** This collection of stories about political advisers was put together by Liu Xiang late in the first century BCE from older sets that overlapped and were damaged (HAN-S17, preface). Its story of Yao Jia ends with the execution of Han Fei. Liu Xiang valued such stories for the clever plans of their speakers. The hero of this one is Yao Jia, and Han Fei is the man whom he defeats.

**Chapter 2 of the *Han Feizi*.** It joins three papers: an unsigned memorial asking Qin to spare Han, a reply that attacks the memorial and calls its author "Fei", and a letter to the king of Han. The reply and the letter speak as Li Si. If the papers are genuine, this is the only evidence made by participants. If they were composed later, they show how someone imagined the affair.

**The other chapters.** Chapter 42 has a scene in which Master Han speaks with an elder. Chapter 3 is written in the first person to a king and refers to its writer as Fei. Neither can be dated.

### 3.2 The reported acts

| Reported act | Who reports it | Independent support | Result |
| --- | --- | --- | --- |
| Birth as a lesser prince of Han | *Shiji* 63, in the narrator's voice and in the accusers' | None | HAN-C001, well supported |
| A stammer, joined to skill in writing | *Shiji* 63 | None. Pines thinks that it may be a guess made from the book (HAN-S34 p. 100). Sima Qian describes the poet Sima Xiangru in almost the same words (HAN-S60), so it may belong to a type of portrait | No claim is made |
| Study with Xunzi beside Li Si | *Shiji* 63 | None. *Shiji* 74 and 87 name Li Si as a pupil and do not mention Han Fei | HAN-C006, contested |
| Letters of advice to the king of Han, not acted on | *Shiji* 63, with a hint in *Shiji* 130 | None. The author is the same | HAN-C005, weak. As a scene of the portrait HAN-C066 |
| A plan with the king of Han to weaken Qin, 237 | *Shiji* 6 | None. *Shiji* 63 says that the king had not used him before the crisis | HAN-C007, contested |
| Writing his chapters before he went to Qin | *Shiji* 63. *Shiji* 130 says instead that two of them came from a Qin prison | The same author contradicts himself. The editors of 1779 preferred the biography (HAN-S28) | Part of the portrait only (HAN-C020) |
| Embassy to Qin, 234 or 233 | *Shiji* 6, 15, 45 and 63 | None that is undisputed. Chapter 2 presents him there, but may not be genuine. The *Zhanguo ce* has him at court and knows of no embassy. Pines thinks that Sima Qian's account of the mission "could be a conjecture based on chapter 2" (HAN-S34 p. 100) | HAN-C065, well supported |
| A memorial asking Qin to spare Han | Chapter 2 | None. *Shiji* 63 does not mention it | HAN-C008, contested; the genuineness of the chapter is disputed |
| An attack on the diplomat Yao Jia before the king | *Zhanguo ce* | None. It reverses the roles in *Shiji* 63 | HAN-C012, weak |
| Denunciation of him by Li Si and Yao Jia | *Shiji* 63 names both. *Shiji* 6 names Li Si | The reply in chapter 2 has Li Si arguing against him, without asking for his death | HAN-C003, contested |
| Poison sent by Li Si, a refused hearing, the king's regret | *Shiji* 63 | None | HAN-C004, weak. As a scene of the portrait HAN-C068 |
| Death at the hands of Qin | *Shiji* 6, 15, 45 and 63 | *Zhanguo ce*, from a different tradition | HAN-C002, established |
| An answer to an elder who warned him of danger | Chapter 42 | None | HAN-C016, weak |

### 3.3 Where the accounts conflict

Four accounts of the death can be compared.

1. The Qin entry for 233: Han sent him and Qin killed him. No person is named (HAN-S11).
2. The annals of Qin as Sima Qian retells them, under the same year: Qin followed a plan of Li Si's, detained him, and he died at Yunyang (HAN-S10).
3. The biography: Li Si and Yao Jia wished him ill and accused him; the king handed him to the officers; Li Si sent poison; the king repented too late (HAN-S09).
4. The *Zhanguo ce*: Han Fei accused Yao Jia; Yao Jia answered well; the king kept Yao Jia and had Han Fei put to death. Li Si does not appear (HAN-S17).

The accounts agree that Qin put him to death. They do not agree on the king's part. The *Zhanguo ce* makes the death his order; in the biography he orders the arrest, his minister sends the poison, and his pardon comes too late. Nor do they agree on who began the quarrel. In one he is the victim of slander, and in the other he is the slanderer. The history of the house of Han places the mission in 234 (HAN-S12); the two Qin records place it in 233. The difference may be one of calendars or of a journey that crossed the turn of the year. No source read here settles it.

### 3.4 A life partly made from the book

Two features of the biography show that Sima Qian worked from the chapters. When he explains why Han Fei wrote, his sentences on scholars who confuse the law with their learning and swordsmen who break the prohibitions repeat 49.37a almost word for word, and those on feeding men who are not used and using men who are not fed repeat 50.18a. The account of a prince whose advice is ignored has the same shape as chapters 11 and 13, on advisers who cannot reach a ruler. Pines therefore suspects that most of the biography was drawn from the text, apart from the study with Xunzi and the death in Qin (HAN-S34 p. 100).

This does not prove the biography false. It means that the biography and the book cannot be used to confirm each other. A chapter that complains of blocked advisers is not evidence that he was one, and the report that he was one is not evidence that he wrote the chapter.

### 3.5 What was never recorded

No source read here reports that he held an office, judged a case, commanded troops or ordered a punishment (HAN-C013). None describes a wife, children, servants, pupils, friends or debts (HAN-C014). None says whether he went to Qin willingly or expected to die there (HAN-C015). These gaps concern exactly the kinds of conduct from which a judgement about a person is usually made.

## 4. Which chapters are his

### 4.1 The debate

**The book was put together by others.** The editors of the imperial library wrote in 1779 that his writings had first circulated as separate chapters, and that followers collected them after his death together with unfinished private papers. In their words, 名為非撰，實非非所手定也，以其本出于非，故仍題非名 ("it is called Fei's work, but it was not in fact fixed by Fei's own hand; since it came originally from Fei, it still bears his name"; HAN-S28). They deny that he arranged the book and affirm that its matter came from him. For them the two opening pieces about Qin were a sign of this. Modern scholars agree on the main point. Pines finds it highly likely that disciples preserved and edited the texts (HAN-S42 p. 2 n. 2), and allows for "Han Fei and his disciples, followers, or like-minded thinkers" as authors (HAN-S34 p. 103).

**Sorting the chapters.** Several scholars of the twentieth century tried to separate genuine chapters from doubtful ones. Sarkissian reports the points on which Rong Zhaozu, Liang Qixiong, Chen Qitian, Zheng Liangshu and Bertil Lundahl agree. They accept the eleven chapters that Sima Qian names and thirteen more. They reject chapters 1, 2, 42, 53 and 55, wholly or for the most part. Beyond that, he says, "it is difficult to find common ground" (HAN-S47 introduction and n. 4). None of the five studies was open to this search, so their arguments are known here only at second hand.

**A narrower agreement.** Other reports show that the agreement is much less solid than it sounds.

| Whose sorting, as reported | Accepted as Han Fei's own | Set apart | Source |
| --- | --- | --- | --- |
| Rong Zhaozu | Certain: 49, 50. Inferred: 36, 40, 41, 45, 46, 54, and probably 37-39 | Mixed with Daoist matter: 5, 8, 20, 21. With persuaders' matter: 1, 12, 30-35. With other hands: 2, 42. Not his: 6. Not always to be trusted: 3, 11, 22, 23. Shares text with the *Zhanguo ce*: 14. Undecided: the other twenty-four, among them 7, 9, 13, 17 and 18 | HAN-S53 n. 7, from Takeuchi |
| Kimura Eiichi (1944) | 11-14, 49, 50 | Debates of his circle: 36-43. Early followers: 4, 6, 7, 9, 10, 15-19, 44-48, 51, 52. Later followers: 5, 8, 20, 21, 24-29, part of 48, 54, 55. Collected tales: 10, 22, 23, 30-35. Other hands: 1-3, 53 | HAN-S53 n. 7, from Mori; HAN-S54 n. 3 |
| Takeuchi 竹内照夫 | 1, 3, 5, 8, 11, 12, 20-23, 30-41, 45, 46, 49, 50, 54 | Partly by others: 2, 14, 42. Very doubtful: 6. Only for comparison: Rong's twenty-four undecided chapters | HAN-S53 n. 7 |
| Bertil Lundahl (1992) | The greater part of the book | Not authentic: 1, 10, 20, 21, 24-29, 53-55. Probably by followers: three, of which 42 and 52 are accepted for their content and the third is not named | HAN-S55 p. 79 n. 19 |

Graziani too reports that Rong gave chapter 12 to a wandering persuader (HAN-S48 par. 16). Rong and Lundahl are also among Sarkissian's five. For Lundahl the reports agree on the core. On chapter 2 they need not conflict, because Emmerich does not name the third of the chapters that Lundahl gives to followers. For Rong the reports do not agree on the core, and unless he changed his mind they cannot both be exact. Only chapters 49 and 50 stand in every list.

**Doubts about the method.** The main test has been whether a chapter agrees with the rest in doctrine. Pines calls this test in general unconvincing (HAN-S35 p. 68) and the resulting lists less than satisfactory (HAN-S51 p. 341 n. 2). Graziani calls the division into authors "sound and tidy" but objects that it assumes that one man could not see a question from two sides (HAN-S48 par. 13). Goldin, as Pines quotes him, holds that the author's opinion "simply changes with his audience" (HAN-S34 p. 102). Pines concludes that for most chapters "a definitive answer is impossible" (HAN-S34 p. 103).

**What is not disputed.** No scholar read here denies him the whole book. Writings under his name were known by the second century BCE, chapter 11 among them (HAN-C018). The *Huainanzi* of about 139 BCE also quotes a judgement of 韓子 ("Master Han") on Duke Ping of Jin and his music master, which stands in other words at 36.45a-48a in the voice that answers the story (HAN-S18, ch. 11). Pines notes that no chapter seems to know of the unification of 221, and thinks it likely that they are no later than his lifetime (HAN-S34 p. 103).

### 4.2 The core and its limits

The core of this dossier is the list of twenty-four chapters as Sarkissian states it. Five things speak for it: the agreement that he reports; the fact that Sima Qian, about 130 years after the death, names eleven of the twenty-four; the quotation of a sentence of chapter 13 as Master Han's teaching inside chapter 42 (42.5a, from 13.13a); the attribution by name in *Huainanzi* 11 of a judgement found in chapter 36; and the lack of any sign of a later date that the scholars read here accept.

Four things limit it. Other reports of two of the five draw the line elsewhere (Section 4.1). The five scholars leaned on the same earlier list and the same kind of argument, so theirs is not five separate proofs. Doctrine was one of the tests, so the core is bound to look more consistent than the book. And Sima Qian's list shows what was read under the name about 100 BCE, not who wrote it.

The chapters can be sorted as follows.

| Standing | Chapters | How the dossier uses them |
| --- | --- | --- |
| Undisputed in every list reported here | 49, 50 | A claim that they support stands even if the rest of the core falls |
| Disputed, and in the core | 7, 9, 11-13, 17, 18, 22, 23, 30-39, 41, 45, 46 | The chapter is named, and the limits point to HAN-C019 |
| Disputed, and outside the core | 3-6, 8, 10, 14-16, 19-21, 24-29, 40, 43, 44, 47, 48, 51, 52, 54 | The chapter is named and is said to lie outside the core. Chs 20 and 21 are doubted more strongly than the rest |
| Generally rejected, wholly or for the most part | 1, 2, 42, 53, 55 | Used as witnesses. Nothing in them is given as his words without the doubt being stated. Takeuchi keeps 1, and finds work by others in 2 and 42. Lundahl keeps 42 for its content |

The core is a cautious choice and not a boundary of authorship. "The author" in this dossier means Han Fei, or writers so close to him that the evidence cannot tell them apart.

### 4.3 Chapters that need separate treatment

| Chapter | What it is | What is said about it | Use here |
| --- | --- | --- | --- |
| 1 (初見秦) | A speech urging a king of Qin to break up the league of his enemies. It ends with a promise to destroy Han | The *Zhanguo ce* gives it to Zhang Yi. Pines calls that surely wrong, since its events run to about 255-250, and finds Han Fei's authorship impossible to verify, though an earlier visit of his to Qin would be "plausible" (HAN-S34 p. 101; HAN-S43 p. 257). Wu Shidao noted on the *Zhanguo ce* that the name there should be Han Fei (HAN-S03). Sima Guang took it as his and condemned him for it (HAN-S26) | Outside the core. No claim about his loyalty may rest on it (HAN-C017) |
| 2 (存韓) | The memorial, the reply and the letter described in Section 3.1 | Pines calls the memorial Han Fei's, and the chapter the one with clear clues to his activities, because the reply names him (HAN-S34 pp. 100-101). The editors of 1779 supposed that it was an unfinished draft of his own (HAN-S28). The five scholars reject all or most of the chapter (HAN-S47 n. 4), but two of its three papers speak as Li Si, and Rong, one of the five, found works by others, connected with Han Fei's own, mixed into it. Kimura gives it to another hand (both in HAN-S53 n. 7) | Outside the core. Evidence on the man, always marked as contested |
| 20 (解老) and 21 (喻老) | Explanations of sayings from the *Laozi*, the first by argument, the second mostly by stories | Possibly by two different writers (HAN-S34 p. 103, reporting Queen). Wang and Chang held that Han Fei wrote both. Sarkissian finds virtually none of the ideas of the accepted chapters in them (HAN-S47, for both views) | Outside the core. Read for contrast. Ch. 20 praises a kindness that seeks no return (20.8a) |
| 22-23 (說林) and 30-35 (儲說) | Stores of anecdotes. Chapters 30-35 give short headings (經) and then the stories, often with a second version marked 一曰 ("another account") | Named by Sima Qian and accepted by the five. Du argues that many of the headings are later than the stories (HAN-S61) | In the core, under the rule stated below. If Du is right, the approval that a heading gives is that of whoever arranged the stories |
| 36-39 (難) | Stories followed by objections. In ch. 39 a second speaker answers each objection | Chen Qiyou took that second speaker for a critic of the Han dynasty. Pines argues against this and against any sign of a late date (HAN-S51 pp. 346 n. 24 and 360) | In the core. The second speaker is never called the author |
| 40 (難勢) | The view of Shen Dao on position, an attack on it, and a reply | Not on the agreed list | Outside the core. The attack belongs to the opponent |
| 42 (問田) | Two short dialogues. In the second an elder warns Master Han | Rejected by the five, wholly or for the most part, and he appears in it as a character with an honorific | Outside the core. A witness, undated, to his reputation (HAN-C016) |
| 53 (飭令) and 55 (制分) | Short pieces on orders, rewards and informers | Ch. 53 is probably another version of ch. 13 of the *Book of Lord Shang*, and ch. 55 shares that book's diction (HAN-S34 p. 103) | Outside the core |

**The rule for anecdotes.** Words in an anecdote are a character's words. A claim rests on them only where the heading, the verdict of the story or a comment in the author's own voice approves them. The ledger names the speaker in the note, because the code `NA`, which the method requires for texts, cannot show it.

### 4.4 What the division changes

Some of the best known sentences are not in the core. These stand only outside it: that law exists so that the strong do not bully the weak (14.37a-38a); that punishment is the root of love (54.1a); that every law has its cost (47.19a-21a); that the system fails in one generation of a thousand (40.21a); that a ruler takes the credit and ministers the blame (5.9a-10a); that a minister is to be like a hand to the body (6.21a); that an unworthy ruler must not be encroached upon (51.5a); and that a minister whose open execution would do harm be killed by covert means (48.17a).

The core has the two handles, the hiding of the ruler's wishes, publication and equal reach of the law, heavy penalties for small faults, the people compared to infants, the five vermin, the demand that only the guilty be punished, the refusal of famine relief by a king of Qin, the killing of recluses, and the tears of a ruler at an execution. The division thus moves evidence in both directions. It does not make the author of the core milder or harsher than the author of the book.

## 5. Text and variants

The bibliography of the Han dynasty's imperial library lists 韓子五十五篇 ("Han Zi, fifty-five chapters"; HAN-S21), the same number as today. Sarkissian dates the compilation to 26-8 BCE (HAN-S47). Nothing older than printed books survives for the whole text, so far as this search could find. Three forms were compared.

- The *Sibu congkan* facsimile reproduces a hand copy of a Song print whose preface is dated 1165 CE. It keeps old readings and many plain errors.
- The *Siku quanshu* copy of the 1770s CE follows a Ming print of Zhou Kongjiao, compared with that of Zhao Yongxian, who had used a Song print (HAN-S28). It is smoother and has been corrected by editors.
- The punctuated reading text on Chinese Wikisource and the TLS text are modern. Wikisource does not name its base edition.

All fifty-five chapters were read in full in the reading text. The passages used in claims were then compared in the two old editions. The variants that touch a claim are these.

| Passage | Variant | Effect |
| --- | --- | --- |
| 2.1a, 2.7a, 2.8a | The *Sibu congkan* has a wrong character in each: 暗 for 職, 弊 for 幣, 轉 for 韓 | None. The sense is clear from the *Siku quanshu* |
| 11.16a | 僇 ("execute") is corrupt in the *Sibu congkan* | None |
| 12.24a | Both old editions have 周澤未渥 ("favour is not yet deep") where the reading text, the TLS text and *Shiji* 63 have 既渥 ("is now deep") | None. What follows supposes that trust has been won |
| 18.21a | 雖拂於民，必立其治 ("though it goes against the people, he must establish his order"). The *Sibu congkan* has 心 for 必: "though it goes against the people's hearts, he establishes his order" | None. Both say that the people's wishes are overridden |
| 19.55a | The old editions have 富國 ("enrich the state") where the reading text has 害國 ("harm the state") | The sentence is not quoted |
| 33.17a | 獄治臣 ("were judging my case") in the *Sibu congkan* and the TLS text, 欲治臣 ("were about to deal with me") in the *Siku quanshu* | None for the judge's pity |
| 34.50a | In the old editions the tame crow's lower jaw is cut, in the reading text its wing feathers | Only the comparison with ministers is used |
| 38.26a | 小誅 ("small punishment") is 小謀 ("small scheme") in the *Sibu congkan* | The passage is cited only as contrary evidence |
| 42.7a | 廢先王之教 ("put aside the teaching of the former kings"). The *Siku quanshu* has 先生 ("you, sir") for 先王 | None for HAN-C016, which rests on the end of the sentence |
| 46.12a | Both old editions say that with an unkind ruler and disloyal ministers one can **not** become hegemon. The reading text and the TLS drop the negative | Decisive for the sense, so the sentence is not used |
| 47.20a | The *Sibu congkan* lacks 無 ("not"), which turns the sentence round | The argument requires the negative, which the other texts have |
| 50.31a | 悍勇 ("fierce men") or 悍虜 ("fierce slaves"). *Shiji* 87 quotes it with 格虜 | None for the point about strictness |

## 6. Source records

"Primary" below means primary for the question named. A text can be the best evidence for a teaching and poor evidence for a man. "ORIGINAL" means that the text itself was opened, in Chinese or in English as written. All pages were opened on 31 December 2026. The last column says how much was read. Where a work was only searched, the strings were 韓非, 韓子 and, in the *Shiji*, 非 near 韓, and the passages found were read with the text around them.

### 6.1 The *Han Feizi*

| ID | Work | Class | Access | Edition and link | How far read |
| --- | --- | --- | --- | --- | --- |
| HAN-S01 | *Han Feizi*, core chapters | P1 for the teaching of the text; authorship contested | ORIGINAL | Punctuated text, [Chinese Wikisource](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90); [Sibu congkan](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90_%28%E5%9B%9B%E9%83%A8%E5%8F%A2%E5%88%8A%E6%9C%AC%29); [Siku quanshu](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90_%28%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC%29); [TLS text](https://raw.githubusercontent.com/tls-kr/tls-texts/master/data/tls/KR3c0005.xml) | Whole; decisive passages in all four forms |
| HAN-S02 | *Han Feizi*, chapters outside the core other than those of HAN-S03 to HAN-S08: 3-6, 8, 10, 14-16, 19, 24-29, 40, 43, 44, 47, 48, 51, 52 and 54 | P1 for the teaching of the text; authorship open | ORIGINAL | The same | Whole; decisive passages in all four forms |
| HAN-S03 | *Han Feizi* 1, with its double in *Zhanguo ce*, Qin 1 | P1 for the speech; speaker unknown | ORIGINAL | [Ch. 1](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90/%E5%88%9D%E8%A6%8B%E7%A7%A6); [Zhanguo ce, Qin 1](https://zh.wikisource.org/wiki/%E6%88%B0%E5%9C%8B%E7%AD%96_%28%E5%A3%AB%E7%A6%AE%E5%B1%85%E5%8F%A2%E6%9B%B8%E6%9C%AC%29/%E7%A7%A6/%E4%B8%80) | Whole chapter; the double compared at its beginning and end, with Wu Shidao's notes |
| HAN-S04 | *Han Feizi* 2, memorial (2.1a-12a) | P1 if it is his; otherwise R2 | ORIGINAL and TRANSLATION | [Ch. 2](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90/%E5%AD%98%E9%9F%93) | Whole |
| HAN-S05 | *Han Feizi* 2, reply (2.13a-21a) and letter (2.22a-34a) under Li Si's name | P2 if genuine; otherwise R2 | ORIGINAL and TRANSLATION | [Ch. 2](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90/%E5%AD%98%E9%9F%93) | Whole |
| HAN-S06 | *Han Feizi* 20 and 21 | P1 for two unnamed commentators | ORIGINAL | [Ch. 20](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90/%E8%A7%A3%E8%80%81); [Ch. 21](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90/%E5%96%BB%E8%80%81) | Whole |
| HAN-S07 | *Han Feizi* 42 | R2 | ORIGINAL | [Ch. 42](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90/%E5%95%8F%E7%94%B0) | Whole |
| HAN-S08 | *Han Feizi* 53 and 55 | P1 for unnamed authors | ORIGINAL | [Ch. 53](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90/%E9%A3%AD%E4%BB%A4); [Ch. 55](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90/%E5%88%B6%E5%88%86) | Whole |

*Author, date and genre.* Essays, memorials to a ruler, collections of anecdotes, disputes over stories, and commentary. If the author is Han Fei they were written before 233. Most chapters address a ruler. Chapters 11 to 13 speak about advisers and partly to them. *Distance.* None for the teaching. For the author's life the distance is unknown, because the chapters outside 2, 3 and 42 do not speak of it. *Transmission.* See Section 5. *Interests.* The chapters argue that rulers need men who understand law and method. A man of that kind gains if he is believed. The author says as much about others, and not about himself (HAN-C062). *Disputes.* See Section 4.

### 6.2 Sima Qian

| ID | Work | Class | Access | Edition and link | How far read |
| --- | --- | --- | --- | --- | --- |
| HAN-S09 | *Shiji* 63, section on Han Fei and closing comment | R2 for the man; P1 for the portrait | ORIGINAL | [Shiji 63](https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7063) | Whole |
| HAN-S10 | *Shiji* 6, annals of the First Emperor | R2, with older annals inside | ORIGINAL | [Shiji 6](https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7006) | Searched |
| HAN-S11 | *Shiji* 15, table of the six states, with preface | R2. Entries in the Qin column go back to Qin's own annals | ORIGINAL | [Shiji 15](https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7015) | Preface; years 238-230 |
| HAN-S12 | *Shiji* 45, house of Han | R2, source unnamed | ORIGINAL | [Shiji 45](https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7045) | Last reigns; rest searched |
| HAN-S13 | *Shiji* 130, author's preface; the same list of writers in his letter, *Hanshu* 62 | R2 for the man; P1 for Sima Qian's view | ORIGINAL | [Shiji 130](https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7130); [Hanshu 62](https://zh.wikisource.org/wiki/%E6%BC%A2%E6%9B%B8_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7062) | Searched |
| HAN-S14 | *Shiji* 87, Li Si | R2 | ORIGINAL | [Shiji 87](https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7087) | Opening, the exchange with the Second Emperor and the memorial; rest searched |
| HAN-S60 | *Shiji* 117, Sima Xiangru | R2, for comparison only | ORIGINAL | [Shiji 117](https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7117) | Sentence on the stammer |
| HAN-S15 | *Shiji* 74, Xunzi | R2 | ORIGINAL | [Shiji 74](https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7074) | Notice of Xunzi |

*Author, date and genre.* Sima Qian (about 145-90 BCE), court historian of the Han dynasty, writing a general history. *Distance.* About 130 years. *Transmission.* A printed tradition with medieval commentary. The Wikisource text is the site's own collated version. *Interests.* He served a court that had barred students of Han Fei from office in 140 (HAN-S20). He had himself been imprisoned and castrated by sentence, and he names this in the passage that lists Han Fei among wronged writers. The first fact would favour a verdict against the teaching and the second would favour pity for the man. The biography gives both. *Disputes.* Whether the prison origin of two chapters can be right: the editors of 1779 call the statement a slip (HAN-S28), and Pines cannot verify it and doubts it (HAN-S35 p. 82).

### 6.3 Other early accounts of the man

| ID | Work | Class | Access | Edition and link | How far read |
| --- | --- | --- | --- | --- | --- |
| HAN-S16 | Three commentaries on *Shiji* 63: Pei Yin (5th century CE), Sima Zhen and Zhang Shoujie (both 8th century CE) | R2 | ORIGINAL | [Shiji with three commentaries, 63](https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98%E4%B8%89%E5%AE%B6%E8%A8%BB/%E5%8D%B7063) | Section on Han Fei |
| HAN-S17 | *Zhanguo ce*, Qin 5, story of Yao Jia, with Liu Xiang's preface | R2 | ORIGINAL | [Zhanguo ce, Qin 5](https://zh.wikisource.org/wiki/%E6%88%B0%E5%9C%8B%E7%AD%96_%28%E5%A3%AB%E7%A6%AE%E5%B1%85%E5%8F%A2%E6%9B%B8%E6%9C%AC%29/%E7%A7%A6/%E4%BA%94); [preface](https://zh.wikisource.org/wiki/%E6%88%B0%E5%9C%8B%E7%AD%96_%28%E5%A3%AB%E7%A6%AE%E5%B1%85%E5%8F%A2%E6%9B%B8%E6%9C%AC%29/%E5%8A%89%E5%90%91%E6%9B%B8%E9%8C%84) | Whole story and preface; section searched |

*Author, date and genre.* The *Zhanguo ce* is a set of anonymous tales of advice and argument, arranged by Liu Xiang late in the first century BCE. *Distance.* Unknown. The tale may be older than Sima Qian or younger. *Transmission.* Liu Xiang says that his sets were disordered, overlapped and had damaged characters. *Interests.* The tale defends an adviser of low birth and doubtful past, and its moral is that a ruler should look only at what a man can do for him. Han Fei is needed as the accuser. *Disputes.* Pei Yin quotes the tale as a comment on *Shiji* 63, so the conflict between the two stories was seen early. Pines notes that Li Si has no part in it (HAN-S34 p. 100 n. 1).

### 6.4 Early notices of the book

| ID | Work | Class | Access | Edition and link | How far read |
| --- | --- | --- | --- | --- | --- |
| HAN-S18 | *Huainanzi* 6, 11 and 20 (presented about 139 BCE) | R2 for the man; primary for reception | ORIGINAL | [Ch. 6](https://zh.wikisource.org/wiki/%E6%B7%AE%E5%8D%97%E5%AD%90/%E8%A6%BD%E5%86%A5%E8%A8%93); [ch. 11](https://zh.wikisource.org/wiki/%E6%B7%AE%E5%8D%97%E5%AD%90/%E9%BD%8A%E4%BF%97%E8%A8%93); [ch. 20](https://zh.wikisource.org/wiki/%E6%B7%AE%E5%8D%97%E5%AD%90/%E6%B3%B0%E6%97%8F%E8%A8%93) | Searched; the story of Duke Ping in ch. 11 read with its setting |
| HAN-S19 | *Shiji* 108, Han Anguo; also 14, table of the twelve lords, and 124, wandering swordsmen | As S18 | ORIGINAL | [Shiji 108](https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7108); [14](https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7014); [124](https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7124) | Opening of 108 and 124; 14 searched |
| HAN-S20 | *Hanshu* 6, first year of Jianyuan (140 BCE) | As S18 | ORIGINAL | [Hanshu 6](https://zh.wikisource.org/wiki/%E6%BC%A2%E6%9B%B8_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7006) | Entry for the year |
| HAN-S21 | *Hanshu* 30, catalogue of the imperial library | As S18 | ORIGINAL | [Hanshu 30](https://zh.wikisource.org/wiki/%E6%BC%A2%E6%9B%B8_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7030) | Section on the *fa* writers |
| HAN-S59 | Library notices on the *Xunzi* and on the *Han Feizi*, the first by Liu Xiang (77-6 BCE), in Yan Kejun, *Quan Han wen* 37 | As S18 | ORIGINAL | [Quan Han wen 37](https://zh.wikisource.org/wiki/%E5%85%A8%E6%BC%A2%E6%96%87/%E5%8D%B7%E4%B8%89%E5%8D%81%E4%B8%83) | Both notices. That on the *Han Feizi* repeats *Shiji* 63. Yan notes that the Song print gives no name and that he suspects Liu Xiang |
| HAN-S22 | *Hanshu* 56, Dong Zhongshu's answers to the emperor | As S18 | ORIGINAL | [Hanshu 56](https://zh.wikisource.org/wiki/%E6%BC%A2%E6%9B%B8_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7056) | Searched |

*Author, date and genre.* A philosophical compendium made at a prince's court; histories by Sima Qian and Ban Gu (32-92 CE); a library catalogue based on the work of Liu Xiang and his son. *Distance.* About a century from the author to the first notice. *Interests.* The *Huainanzi* and Dong Zhongshu attack the teaching. The order of 140 excludes its students from office. The catalogue states a merit and a fault. *Use.* They prove that writings under his name circulated, what they were blamed for and, in the *Huainanzi*, that one judgement was quoted as his beside one ascribed to Confucius. Apart from what they take from Sima Qian they know nothing about his life.

### 6.5 Later critics and defenders

| ID | Work | Class | Access | Edition and link | How far read |
| --- | --- | --- | --- | --- | --- |
| HAN-S23 | Huan Kuan, *Yantielun* (on a court debate of 81 BCE) | R2 for the man; primary for reception | ORIGINAL | [Juan 2](https://zh.wikisource.org/wiki/%E9%B9%BD%E9%90%B5%E8%AB%96/%E5%8D%B702); [juan 10](https://zh.wikisource.org/wiki/%E9%B9%BD%E9%90%B5%E8%AB%96/%E5%8D%B710) | Chs 7-12 and 55-60 whole |
| HAN-S24 | Yang Xiong (53 BCE-18 CE), *Fayan* 4 and 6 | As S23 | ORIGINAL | [Fayan 4](https://zh.wikisource.org/wiki/%E6%B3%95%E8%A8%80/04); [Fayan 6](https://zh.wikisource.org/wiki/%E6%B3%95%E8%A8%80/06) | Searched |
| HAN-S25 | Wang Chong (27-about 97 CE), *Lunheng* | As S23 | ORIGINAL | [Ch. 29, "Against Han Fei"](https://zh.wikisource.org/wiki/%E8%AB%96%E8%A1%A1/29); [61](https://zh.wikisource.org/wiki/%E8%AB%96%E8%A1%A1/61); [82](https://zh.wikisource.org/wiki/%E8%AB%96%E8%A1%A1/82); [83](https://zh.wikisource.org/wiki/%E8%AB%96%E8%A1%A1/83) | Ch. 29 whole; ten others searched |
| HAN-S26 | Sima Guang (1019-1086 CE), *Zizhi tongjian* 6 | As S23 | ORIGINAL | [Juan 6](https://zh.wikisource.org/wiki/%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91_%28%E7%B6%AD%E5%9F%BA%E6%96%87%E5%BA%AB%E9%BB%9E%E6%A0%A1%E6%9C%AC%29/%E5%8D%B7006) | Entry for 233 and comment |
| HAN-S27 | Su Shi (1037-1101 CE), essay on Han Fei | As S23 | ORIGINAL | [Han Fei lun](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E8%AB%96_%28%E8%98%87%E8%BB%BE%29) | Whole |
| HAN-S28 | Notice of the *Siku quanshu* editors (1779 CE) and comments of the Qianlong emperor | SC of its day; primary for reception | ORIGINAL | [Notice](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90_%28%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC%29/%E6%8F%90%E8%A6%81); [imperial comments](https://zh.wikisource.org/wiki/%E9%9F%93%E9%9D%9E%E5%AD%90_%28%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC%29/%E5%BE%A1%E8%A3%BD%E8%AE%80%E9%9F%93%E5%AD%90) | Whole |
| HAN-S29 | Zhang Taiyan (1869-1936 CE), *Guogu lunheng*, "Yuan dao" 2 and 3 | As S23 | ORIGINAL | [Part 2](https://zh.wikisource.org/wiki/%E5%9C%8B%E6%95%85%E8%AB%96%E8%A1%A1/%E5%8E%9F%E9%81%93%E4%B8%AD); [part 3](https://zh.wikisource.org/wiki/%E5%9C%8B%E6%95%85%E8%AB%96%E8%A1%A1/%E5%8E%9F%E9%81%93%E4%B8%8B) | Part 3 whole; part 2 searched |

*Interests.* The *Yantielun* is a literary record of a real debate, written by a man who favoured the scholars. Its officials defend state monopolies and harsh law with Han Fei's words, and its scholars oppose both. Yang Xiong, Wang Chong, Sima Guang and Su Shi write as Confucians, although Wang Chong agrees with Han Fei on one case, that of Zichan and the weeping widow. The emperor writes as a ruler warned against persuaders. Zhang Taiyan writes at the end of the empire about what a state may ask of a person. *Dependence.* All of them know the man from Sima Qian and the teaching from the book. They are not independent witnesses to either.

### 6.6 Translations

| ID | Work | Class | Access | Edition and link | How far read |
| --- | --- | --- | --- | --- | --- |
| HAN-S30 | C. Harbsmeier, English translation of the *Han Feizi*, 1997 | SC | TRANSLATION | Manuscript, Oslo 1997, in the [TLS data](https://raw.githubusercontent.com/tls-kr/tls-data/master/translations/en/KR3c0005-en.xml) | Every passage used in a claim |
| HAN-S31 | C. Harbsmeier, revised translation, Leiden: Brill, 2025 | SC | TRANSLATION | [TLS data](https://raw.githubusercontent.com/tls-kr/tls-data/master/translations/en/KR3c0005-en-4439b8c5.xml), covering chs 1-5, 10 and parts of 6 and 49 | Passages used from those chapters |
| HAN-S32 | W. K. Liao, *The Complete Works of Han Fei Tzu*, London 1939 and 1959 | SC | VIA HAN-S46 and HAN-S50 only | Archive.org copies are lending copies and were not opened | Sentences quoted by others |

Harbsmeier's version of 1997 is complete and often literal. It is an unpublished draft, so it is used as a check on sense and is seldom quoted.

### 6.7 Modern scholarship

All items were opened in full text unless the last column says otherwise. The class is SC throughout. Entries of the *Stanford Encyclopedia of Philosophy* (SEP) are used as evidence for their named authors' views.

| ID | Work | Link | How far read, and used for |
| --- | --- | --- | --- |
| HAN-S33 | Y. Pines, "Legalism in Chinese Philosophy", SEP, 2014, revised 7 April 2023 | [SEP](https://plato.stanford.edu/entries/chinese-legalism/) | Whole. The tradition of *fa*, dates, literature |
| HAN-S34 | Y. Pines, "Han Feizi: The World Driven by Self-Interest", in *Dao Companion to China's fa Tradition*, Springer 2024, pp. 99-138, doi 10.1007/978-3-031-53630-4_5 | [Author's site](http://yuri-pines-sinology.com/wp-content/uploads/2024/09/Pines-4-Han-Feizi-978-3-031-53630-4_5.pdf) | Whole. Biography, authorship, main themes, translations |
| HAN-S35 | Y. Pines, "Submerged by Absolute Power: The Ruler's Predicament in the *Han Feizi*", in *Dao Companion to the Philosophy of Han Fei*, Springer 2013, pp. 67-86, doi 10.1007/978-94-007-4318-2_4 | [Author's site](http://yuri-pines-sinology.com/files/hfz-absolute-power.pdf) | Whole. The ruler's limits; survey of earlier views |
| HAN-S36 | Y. Pines, "Worth vs. Power: Han Fei's 'Objection to Positional Power' Revisited", *Asiatische Studien* 74.3 (2020), pp. 687-710, doi 10.1515/asia-2019-0040 | [Author's version](http://yuri-pines-sinology.com/wp-content/uploads/2020/09/Han-Feizi-Nanshi-prefinal-version.pdf), cited by its own pages | Whole. Ch. 40 |
| HAN-S37 | Y. Pines, "Serving All-under-Heaven: Cosmopolitan Intellectuals of the Warring States Period", *Modern Asian Studies* 58 (2024), pp. 1017-1042, doi 10.1017/S0026749X24000155 | [Publisher](https://doi.org/10.1017/S0026749X24000155) | Parts on Han Fei. Service in foreign states |
| HAN-S38 | Y. Pines, "Tao Jiang on the Fa Tradition", *Philosophy East and West* 73.2 (2023), pp. 449-458 | [Author's site](http://yuri-pines-sinology.com/wp-content/uploads/2023/08/Review-of-Tao-Jiang-on-fajia-PHE-final.pdf) | Whole. Impartiality as a moral value |
| HAN-S39 | Y. Pines, "The *fa* Tradition and Its Modern Fate", in the volume of S34, from p. 487 | [Author's site](http://yuri-pines-sinology.com/wp-content/uploads/2024/09/Pines-17-Fa-traditions-modern-fate-the-case-of-the-Book-of-Lord-Shang-978-3-031-53630-4_18.pdf) | Parts on Han Fei. Modern uses |
| HAN-S40 | Y. Pines, "The *fa* Tradition Versus Confucianism", in the volume of S34, from p. 517, doi 10.1007/978-3-031-53630-4_19 | [Author's site](http://yuri-pines-sinology.com/wp-content/uploads/2024/09/Pines-18-The-Fa-tradition-and-Confucianism-978-3-031-53630-4_19.pdf) | Whole. Shared ground with Confucians |
| HAN-S41 | Y. Pines, "Friends or Foes: Changing Concepts of Ruler-Minister Relations and the Notion of Loyalty in Pre-Imperial China", *Monumenta Serica* 50 (2002), pp. 35-74 | [Author's site](http://yuri-pines-sinology.com/files/friends-or-foes.pdf) | Part on Han Fei; the scan is poor, so it is paraphrased only |
| HAN-S42 | Y. Pines, "Introduction: The *fa* Tradition in Chinese Philosophy", in the volume of S34 | [Author's site](http://yuri-pines-sinology.com/wp-content/uploads/2024/09/Pines-Introduction-The-fa-tradition-in-Chinese-Philosophy-978-3-031-53630-4_1.pdf) | Whole. Also his summaries of chapters by Harris, Song Hongbing, Lau and Lüdke, and Lewis |
| HAN-S43 | Y. Pines, "Reassessing Textual Sources for Pre-Imperial Qin History", pp. 236-263 | [Author's site](http://yuri-pines-sinology.com/files/qin-sources-for-kuczera-volume.pdf) | Part on ch. 1 |
| HAN-S44 | P. R. Goldin, "Persistent Misconceptions about Chinese 'Legalism'", version of 2016; first in *Journal of Chinese Philosophy* 38.1 (2011), pp. 88-104 | [Author's page](https://ealc.sas.upenn.edu/sites/default/files/bio/%5Buser-raw%5D/papers/Persistent%20Misconceptions%20about%20Chinese%20Legalism%202016.pdf), cited by its own pages | Whole. Against the label; whose interest is served |
| HAN-S45 | P. R. Goldin, "Xunzi", SEP, 2018, revised 2 June 2025 | [SEP](https://plato.stanford.edu/entries/xunzi/) | Section 9 and n. 14. The discipleship |
| HAN-S46 | K. Winston, "The Internal Morality of Chinese Legalism", Harvard Kennedy School working paper RWP05-041, 2005; printed in *Singapore Journal of Legal Studies*, December 2005, pp. 313-347 | [Working paper](https://research.hks.harvard.edu/publications/getFile.aspx?Id=183), cited by its printed pages | Whole. Law for a public good |
| HAN-S47 | H. Sarkissian, *Laozi: Re-visiting Two Early Commentaries in the Hanfeizi*, MA thesis, University of Toronto, 2001 | [Repository](https://utoronto.scholaris.ca/server/api/core/bitstreams/232a24b7-2430-4336-80c1-36cf09a7beb4/content) | Introduction and notes. Lists of accepted and rejected chapters |
| HAN-S48 | R. Graziani, "Rhetoric that Kills, Rhetoric that Heals", *Extrême-Orient, Extrême-Occident* 34 (2012), pp. 41-78, doi 10.4000/extremeorient.252 | [OpenEdition](https://journals.openedition.org/extremeorient/252), cited by paragraph | Whole. Ch. 12, ch. 2, the ruler as a figure |
| HAN-S49 | S. Angle, "Social and Political Thought in Chinese Philosophy", SEP, 2016, revised 13 January 2022 | [SEP](https://plato.stanford.edu/entries/chinese-social-political/) | Section 2.9 |
| HAN-S50 | C. Yin, C. Cao and G. Yao, study of translators' styles in English versions of the *Han Feizi*, *Humanities and Social Sciences Communications* 2026, doi 10.1057/s41599-026-08122-x | [Publisher](https://doi.org/10.1057/s41599-026-08122-x) | Read for quotations of Liao |
| HAN-S51 | Y. Pines, "*Han Feizi* and the Earliest Exegesis of *Zuozhuan*", *Monumenta Serica* 70.2 (2022), pp. 341-365, doi 10.1080/02549948.2022.2131797 | [Author's site](http://yuri-pines-sinology.com/wp-content/uploads/2023/08/Han-Fei-and-Zuozhuan-final.pdf) | Whole. Chs 36-39 |
| HAN-S52 | P. R. Goldin, "When *Zhong* Does Not Mean 'Loyalty'", *Dao* 7 (2008), pp. 165-174, doi 10.1007/s11712-008-9064-y | [Author's page](https://ealc.sas.upenn.edu/sites/default/files/bio/%5Buser-raw%5D/papers/When%20Zhong%20%E5%BF%A0%20Does%20Not%20Mean%20Loyalty.pdf) | Pp. 165-168. The word 忠 |

The items that follow were added at synthesis. The audit had found them.

| ID | Work | Link | How far read, and used for |
| --- | --- | --- | --- |
| HAN-S53 | Utaguchi Hajime 謡口明, 「『韓非子』における儒家思想の受容」, *Bungakubu kiyō* 文学部紀要 (Bunkyo University) 14-1 (2000), pp. 118-98, numbered backwards | [Repository](https://bunkyo.repo.nii.ac.jp/records/482) | Pp. 103-99 with notes 4-8. Reports of Rong Zhaozu, Kimura and Takeuchi on authorship |
| HAN-S54 | Maekawa 前川正名, 「『韓非子』の「諫諍」について」, *Chūgoku kenkyū shūkan* 中国研究集刊 30 (2002), pp. 29-42 | [doi](https://doi.org/10.18910/60936) | Searched. Remonstrance; Kimura's sorting in n. 3 |
| HAN-S55 | R. Emmerich, "Rhetorik in China. Han Feizi (ca. 280-233 v. Chr.) über Schwierigkeiten politischer Berater", in *Literatur und Recht*, 2023, pp. 73-106 | [doi](https://doi.org/10.1007/978-3-662-66928-0_5) | Pp. 76-81, 91 and 103-104. The life; Lundahl's results; the ethics of ch. 12 |
| HAN-S56 | E. L. Harris, "Critiquing Heavily Normative Conceptions of Harmony: Thoughts from the *Han Feizi*", *Journal of Confucian Philosophy and Culture* 33 (2020), pp. 155-179 | [doi](https://doi.org/10.22916/jcpc.2020..33.155) | Whole. The strength of the state as the end |
| HAN-S57 | H. Schneider, "Han Fei and Justice", *Cambridge Journal of China Studies* 9.4 (2014), pp. 20-37 | [doi](https://doi.org/10.17863/cam.1507) | Whole. Procedure and morality |
| HAN-S58 | Ishikawa 石川英昭, 「韓非子の法思想（二）」, *Kagoshima daigaku hōgaku ronshū* 鹿児島大学法学論集 16.2 (1983), from p. 51 | [CiNii record](https://cir.nii.ac.jp/crid/1050845763812189568) | Pp. 52-58 and 63-64. Technique and the ruler |
| HAN-S61 | Heng Du, "The Mastery of Miscellanea: Information Management and Knowledge Acquisition in the 'Chu shuo' Chapters of the *Hanfeizi*", *Journal of the American Oriental Society* 140.1 (2020), from p. 115 | [doi](https://doi.org/10.7817/jameroriesoci.140.1.0115) | Pp. 115-117. Headings and stories in chs 30-35 |

**A bias of access.** Twelve of the twenty items from HAN-S33 to HAN-S52 are by one scholar, Yuri Pines, because he makes his papers freely available. Most books on Han Fei are not open. The seven later items widen the range and do not remove the bias. Where another scholar is known only through Pines, or through anyone else, the reference says so.

## 7. Witness families and parties

A family is a set of sources that go back to one origin. A party is a group with a common interest.

| Family | Members | Party | What it can support |
| --- | --- | --- | --- |
| W1 The book | S01, S02, S06, S08 | The author, and the followers who kept the text | The teaching. Almost nothing about the life |
| W2 Sima Qian | S09-S15, S60 | A court historian with sympathy for wronged writers | The portrait. For the man, one witness |
| W2a Qin's annals inside W2 | Entry of 233 in S11, probably that in S10 | The court that killed him | The embassy and the death |
| W2b History of Han inside W2 | S12 | A record of the defeated house, origin unknown | The embassy and the death, with another year |
| W3 The tale of Yao Jia | S17 | Admirers of an adviser of low birth | The death by royal order. For the quarrel, one hostile tale |
| W4 The papers in chapter 2 | S04, S05 | A petitioner for Han, and his opponent | If genuine, the plea and the charge against it |
| W5 The scene in chapter 42 | S07 | Someone who called him Master | How he was remembered |
| W6 Early notices of the book | S18-S22 | Mostly opponents of the teaching | That writings under his name were known |
| W6a Liu Xiang's notices | S59 | A librarian who had read Sima Qian | A later report of the discipleship, not shown to be independent |
| W7 Later critics | S16, S23-S29 | Officials, Confucians, an emperor, a modern scholar | Reception. All depend on W1 and W2 |
| W8 Modern scholars | S30-S58, S61 | | Interpretation |

Only one fact about his life rests on two families that do not depend on each other: Qin put him to death (W2a and W3). His birth, his studies, his letters, his embassy and its year, the prison and the manner of his death rest on W2 alone. W4 may be independent, but it can be used for the man only if it is genuine, and that is disputed.

## 8. Language

### 8.1 Key terms

| Term | Rendering here | A credible rival | Does the claim survive the rival? |
| --- | --- | --- | --- |
| 法 *fa* | "law" for published rules with rewards and penalties | "Standards" or "methods". Goldin holds that *fa* is wider than law (HAN-S44 p. 7). Lau and Lüdke find that in legal documents it often does mean law (HAN-S42 p. 10, VIA Pines) | Yes. The claims on publication and equal reach rest on passages that speak of writing, offices and punishment (38.61a, 34.92a-95a) |
| 術 *shu* | "technique": the ruler's private means of testing ministers | "Methods", "art of government" | Yes. The text defines it at 38.61a-62a |
| 勢 *shi* | "position", the power that comes with a place | "Power", "advantage" | Yes |
| 利 *li* | "gain", whoever gains: the ruler, the state, a minister, the people or a coffin-maker | "Profit" for some and "benefit" for others, which praises or blames the gainer | Yes. The text uses one word, and so does this dossier |
| 刑德 *xing*, *de* | "punishment and favour" | *De* elsewhere means virtue | Yes. The text defines both at 7.1a |
| 仁義 *renyi* | "humane duty" where the text defines it as one thing (36.51a-53a), otherwise "humaneness and duty" | "Benevolence and righteousness", "morality" | Yes |
| 仁 *ren* | "kindness" or "humaneness" | "Benevolence", "humanity" | It matters for 35.3a. 不仁 could be read as "inhumane", a call to cruelty. Harbsmeier has "not being personally kindly", and the stories that follow are about refusing favours. The milder sense is used |
| 忠 *zhong* | "devotion" | "Loyalty". Goldin shows that the word is not always loyalty to a superior (HAN-S52 pp. 165-167) | Yes. At 36.13a a ruler shows *zhong* to those below, where "loyalty" would not fit |
| 公, 私 *gong*, *si* | "public", "private" | *Gong* as "the ruler's" | Partly. At 33.13a and 49.37a "public" can mean the ruler's side. Claims about public good do not rest on this word alone |
| 誅 *zhu* | "punish" | "Execute" | Where death is meant and matters, the note says so from the context. In *Shiji* 63 the accusers advise 不如以過法誅之, which can mean "better to punish him under the law for some fault" or "better to put him to death". No claim depends on it |
| 除, 去 *chu*, *qu* | "get rid of", "remove" | "Destroy", or on the other side "dismiss" | Yes. HAN-C031 says that the means is not stated. In the heading of ch. 34 *chu* is illustrated by a killing (34.2a-3a), so the harsher sense cannot be ruled out in ch. 49 |
| 民 *min* | "the people", "commoners" | "Subjects" | Yes |

### 8.2 Where Liao misleads

W. K. Liao's translation of 1939 and 1959 was still the only complete one in English when Winston wrote in 2005 (HAN-S46 p. 45 n. 37), and he quotes it often. It could not be opened here. Three of the sentences that Winston takes from it support his argument that the teaching has a moral side (HAN-S46 pp. 32-35). In each the Chinese says less.

1. Liao: "it is human nature … that everybody loves respect" (Winston p. 32). The Chinese is 人情皆喜貴而惡賤 ("it is in people's nature to like being high and to hate being low", 38.5a). It is part of a complaint that a duke honoured a man who would not report another's offence. Esteem is the subject, so "respect" is not far off, but the sentence says what people want for themselves and not how they should be treated.
2. Liao: "The enlightened ruler makes people public-spirited" (Winston p. 35). The Chinese is 明君使人無私 ("the enlightened ruler causes men to have no private dealings", 38.34a). The next words forbid making a living by deceit. The passage goes on 故忠臣盡忠於公 ("so the devoted minister gives all his devotion to the public", 38.35a), which is nearer to Liao. The means named are bans, rewards and penalties, and not the forming of character.
3. Liao: "manifest public justice to gentry and commoners" (Winston p. 35). The Chinese is 其賞罰無私。使士民明焉，盡力致死 ("his rewards and punishments are without partiality; let officers and people see this clearly, and they spend their strength to the death", 46.11a-12a). Justice is seen to be done so that men will die for the state.

These three do not destroy Winston's argument, which rests more on chapter 14. They show that a sentence from Liao should not be used as evidence of moral language without the Chinese.

### 8.3 Limits

The readings are a model's readings of classical Chinese, made with a published translation at hand. A model's reading of an original text is an analyst's reading. It is not verified philology. The commentaries of Wang Xianshen, Chen Qiyou and others, on which specialists rely for difficult passages, were not available. The passages most exposed to error are short maxims (ch. 48), verse-like chapters (5, 8) and headings without stories (30.1a).

## 9. What was sought, refused, missing or never made

**Refused or unavailable.** No refusal was worked around.

| Sought | Where | Result |
| --- | --- | --- |
| Liao's complete translation | Internet Archive; University of Virginia; an Indiana University site | Lending copies only; access refused or an invalid certificate |
| Chinese text with parallel passages | Chinese Text Project | Check against automated visitors; not used |
| Bárcenas's dissertation; a book by Goldin | ScholarSpace, University of Hawai'i | Check against automated visitors; not used |
| Articles by Galvany, Jacoby, Kallinikos, Kern and others | Journal and university sites, SSRN, PhilPapers, MDPI, CORE | Refused, or no file |
| Open books on Han Fei | OAPEN, DOAB, De Gruyter | Refused or empty |
| Hu Shi's argument on authorship; modern prefaces to the *Han Feizi* | Chinese Wikisource | Not found |
| Other work by Graziani | HAL | Record without a file |
| Searches by index | OpenAlex, Semantic Scholar, DuckDuckGo, Wayback Machine | Stopped by limits |

**Kinds of record left out of this search.** Excavated legal and administrative documents of Qin and the early Han dynasty; seals and inscriptions of the state of Han; archaeology; modern scholarship in Chinese after Zhang Taiyan, and in Japanese beyond the three items of Section 6.7. The *Xunzi* and the *Book of Lord Shang* were not read, except where a scholar quotes them. A negative statement in this dossier covers only the texts named in Section 6.

**Destroyed.** Sima Qian says that Qin burned the historical records of the other states and that those of the Zhou house were lost with them (HAN-S11, preface). If the state of Han kept records about its prince, they probably went in this way.

**Never made, or not known to have been made.** No court record of the accusation, no letter to a friend or a relative, no memoir by a pupil, and no statement by anyone who was punished, conscripted or silenced under measures like those that the chapters recommend. The silence of these people is a fact about the record. It is not evidence that they agreed.

## 10. Leads not opened

Nothing below supports any statement in this dossier.

- Editions with full commentary: Wang Xianshen, *Han Feizi jijie*; Chen Qiyou, *Han Feizi xin jiaozhu* (2000).
- The studies of authorship by Rong Zhaozu, Liang Qixiong, Chen Qitian, Zheng Liangshu (1993) and Lundahl (1992), and by Hu Shi.
- Sarah Queen (2013) on chapters 20 and 21; Masayuki Sato (2013) on the discipleship; Kaizuka Shigeki on the same.
- Philosophical debate in English: Eirik Lang Harris, Eric Hutton, Owen Flanagan and Jing Hu, A. P. Martinich, Alejandro Bárcenas, and Tao Jiang's *Origins of Moral-Political Philosophy in Early China*. One article by Harris is now read (HAN-S56). Tao Jiang is known here through Pines, and the reference says so.
- Older syntheses: Hsiao Kung-chuan, Wang Hsiao-po and Leo S. Chang (1986), A. C. Graham (1989). They are cited here only through Pines and Sarkissian.
- Open studies that the audit found and that are not used in a claim: Liu (*American Political Science Review*, 2025), Milburn (*Early China*, 2025), Pitner (*Journal of the American Oriental Society*, 2017, on the stammer as a type of portrait) and Shibuya (2022, on ch. 49).

## 11. Limits of this basis

- The man is almost unknown. A reader who wants a biography will find that most of its usual parts are missing or are stories told more than a century later.
- The book can be studied well, but a claim about "Han Fei's view" is always a claim about the author of the chapters named.
- One analyst read the text for the research and another for the audit. Two more read the core again, in the closing check and in the second check. They read it in a language in which small words can turn a sentence round. All are models of one family. No specialist has checked the readings.
- Modern opinion is known unevenly, and a large part of it through one scholar.
- Han Fei's reputation as a teacher of severity, and as a victim of his own teaching, is very old and very well known. It cannot be hidden from anyone who reads this file, and it may colour the choice of passages. The ledger sets passages that point the other way beside those that made the reputation.
