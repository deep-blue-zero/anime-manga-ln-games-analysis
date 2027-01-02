---
study_id: historical-ethical-agents
artifact_id: HEA-ASH-01
artifact_type: historical_source_basis
scope: ASHOKA
generation: HEA-V1
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
canonical_home: studies/historical-ethical-agents/subjects/ashoka/01_SOURCE_BASIS.md
---

# Ashoka: source basis

This file states what is known about Ashoka, through whom, and with what weight. The readings are in [02_SOURCE_READINGS.md](02_SOURCE_READINGS.md) and the claims in [03_EVIDENCE_LEDGER.jsonl](03_EVIDENCE_LEDGER.jsonl). The governing rules are in the [research method](../../HISTORICAL_RESEARCH_METHOD.md), version 1.9. The file was first written under version 1.8. The synthesis brought it into line with the [independent audit](04_INDEPENDENT_AUDIT.md), and Part C of that file lists the changes. Parts D and E list those of the closing check and of the second check, and Parts I and J the gravest of two readings on 1 January 2027.

## 1. Identity and scope

The king who had the edicts cut calls himself *Devānaṃpriya Priyadarśin*, "Beloved of the Gods, of kindly look" (the study's rendering; the spelling differs from site to site). One version of Minor Rock Edict I, at Maski, is headed as a proclamation "of Devānaṃpriya Aśoka" (ASH-S24, pp. 174-175; diacritics supplied by the study). The copies at Gujarra, Nittur and Udegolam have the name too (ASH-S25, p. 35; ASH-S38, p. 36 n. 47). A Sanskrit inscription of about 150 CE names "Aśoka the Maurya" (ASH-S13), and Buddhist books in Sanskrit, Pali and Chinese tell stories of a king Aśoka of Pāṭaliputra. Most scholars read here take these for one man, and so does this study. Two do not, or only with reserve. Herman Tieken thinks that the inscriptions may have been put together after the king's death, that Buddhists may have inserted the name locally, and that several of the texts are later (ASH-S38, pp. 31-37). Christopher Beckwith, as a reviewer reports him, gives many of the minor inscriptions to a second and later king (ASH-S39, n. 6). The question has a claim of its own (ASH-C066), and Section 3.1 sorts the texts.

The edicts date events by full years since the king's anointing. "Anointed eight years" is therefore the ninth year of the reign (ASH-S41, p. 49), and this dossier writes "eight years after the anointing". They give no other date. Absolute dates rest on the five Greek kings named in Rock Edict XIII. Tieken calls this reasoning circular (ASH-S38, p. 39). Gombrich puts that edict in 256 or 255 BCE and quotes 268-239 for the reign (ASH-S31, pp. 2 and 6). Strauch has 268-232 (ASH-S37, p. 129). Reay and colleagues give 274-232 (ASH-S15). The registry has about 268-232. No claim here depends on the choice.

Two facts about the record shape everything that follows.

1. **Nearly all contemporary evidence is the king's own word.** He decided what was cut, or his officials did in his name. No subject, neighbour, victim or opponent of his reign has left a text that was found.
2. **The contemporary record starts late.** Its earliest dated event is the conquest of Kalinga, eight years after the anointing. Its latest is Pillar Edict VII, twenty-seven years after. How he came to the throne, how he ruled before Kalinga and how he died are known almost only from legends written down centuries later.

## 2. Analysis units

| Unit | Code | Boundary | Result of the research |
| --- | --- | --- | --- |
| `hist:ashoka@edict-policy` | `AT` | What the inscriptions argue, define, recommend and value: *dhaṃma*, conquest by *dhaṃma*, restraint of speech, *nijhati* against rules, the duty of a king | Holds. The corpus is small and bounded. Most of it is undisputed as royal text, and Section 3.1 names the parts that are not |
| `hist:ashoka@reign-as-inscribed` | `HA` | Orders issued, gifts made, acts reported and feelings declared by Ashoka, as his inscriptions give them. Their dated events run from eight to twenty-seven years after the anointing. The unit also holds whatever else is asserted of the king himself and not of a portrait: tests of whether a legend is true of him, and the years before the eighth | Holds. Rich on what he ordered, thin on what was carried out, silent on what it cost. For the years before the eighth it has only one total of releases (ASH-C018) and weak claims from the legends |
| `hist:ashoka@northern-avadanas` | `HR` | The Ashoka of the northern Buddhist books: the Sanskrit *Aśokāvadāna* and the Chinese T 2043 and T 2042, with what Faxian and Xuanzang were told in India | Usable. Established for a named text only, never for the king |
| `hist:ashoka@pali-chronicles` | `HR` | The Ashoka of the Sri Lankan books: *Dīpavaṃsa*, *Mahāvaṃsa* and *Samantapāsādikā* | Usable, with the same limit. The three are one family |

### 2.1 Can `AT` and `HA` be kept apart?

Both rest on one body of texts, so the line cannot be drawn between documents. It can be drawn between kinds of sentence. Seven kinds were found.

| Kind of sentence | Example | Unit | Rung and agency | What it can establish |
| --- | --- | --- | --- | --- |
| A value, definition or argument | "all sects may reside everywhere" (RE VII A, Hultzsch); restraint in speech (RE XII) | `AT` | `UTTERANCE`, `NA` | That the text says so |
| An order that the stone itself publishes | Three days for prisoners under sentence (PE IV); white robes for those who split the Saṃgha | `HA` | `DECISION`, `ORDERED` | That the order was issued. It does not show that anyone obeyed |
| A gift or visit that the stone records on the spot | Barabar caves; Lumbini | `HA` | `EVENT`, `DIRECT` or `ORDERED` | That the king claimed the act there and then. This is as close to the act as the record comes |
| An act reported as done elsewhere | Wells and trees (RE II, PE VII); twenty-five releases of prisoners (PE V) | `HA` | `EVENT`, `ORDERED` | One party's report. Never more than well supported |
| A feeling the king says he has | *anusocana* over Kalinga (RE XIII); never content with his own effort (RE VI) | `HA` | `UTTERANCE`, `DIRECT` | That he said it to the public. Whether he felt it is a separate question |
| A reason that the king gives | Why he had wells dug (RE II, PE VII); the next world as the aim of his effort (RE X) | `HA` | `STATED_REASON`, `DIRECT` | That he gave this reason to this audience. Two reasons for one act can both be on record |
| A claim of success | People have improved; the king's hunters have stopped; *dhaṃma* has conquered as far as five Greek kings (RE IV, XIII; Kandahar) | `HA` | `UTTERANCE`, `DIRECT` | That he said it. The success itself has no outside support from his own time |

With this test the two units can be separated in practice. One sentence sometimes does two jobs. "What can be forgiven is to be forgiven" is a value and also a message to a particular neighbour. Such a sentence is entered once, under the job that the claim is about.

**A difficulty for the method.** Every edict belongs to one party. By Section 2.4 of the method, no act that rests on the edicts alone can therefore be graded above well supported. That is right for the wells and the medical care. It also caps the conquest of Kalinga, which hardly anyone doubts. The ledger follows the rule and says so.

### 2.2 Why there are two portraits

Strong distinguishes two main recensions of the legend, one from Sri Lanka and one from northern India, each with its own viewpoint (ASH-S33, pp. 143-145). The texts read here bear this out. They differ in people, dates, plot and purpose.

| | Northern *avadāna* cycle | Sri Lankan chronicles |
| --- | --- | --- |
| Texts | Sanskrit *Aśokāvadāna*; Chinese T 2043 (in English) and T 2042 (in French); stories told to Faxian and Xuanzang | *Dīpavaṃsa*, *Mahāvaṃsa*, *Samantapāsādikā* |
| Guide of the king | The monk Samudra in the prison, then Upagupta | Nigrodha, then Moggaliputta Tissa |
| Violence before conversion | Rival brother, ministers, women, the prison | Ninety-nine or a hundred brothers |
| Violence after conversion | All the Ājīvikas of one city killed; a lay follower of the Nirgranthas (the Jains) burned with his kin; a price on Nirgranthas' heads; the queen burned, and the people of Taxila put to death. In Kashmir, a plan to drown monks | A minister kills monks; the king asks whether he is guilty |
| Scenes without killing | He feigns a sentence of death on his brother; bows to monks of every birth; pardons a palace woman; gives the order his palace women, his ministers, his son and himself, and buys them back; gives half a fruit | He feigns a sentence of death on his brother; stops feeding sixty thousand brahmans and followers of other schools and feeds monks instead; asks his children before they enter the order (the last two not in the *Dīpavaṃsa*) |
| Interest of the text | How deeds bear fruit; what is dangerous in a king | The purity and the descent of the Sri Lankan order |

Both earlier lanes proposed two units in place of one, and the registry now has them. The Chinese pilgrims Faxian and Xuanzang are too slight for a unit of their own. What they were told of the king in India goes with the northern unit. Every statement names its text. Section 9 lists the claims of each unit.

### 2.3 Phases considered

| Phase considered | Decision | Reason |
| --- | --- | --- |
| Before Kalinga (to year 8) | Rejected | No contemporary evidence for any single act. Pillar Edict V counts releases of prisoners from the anointing on, in one total (ASH-C018). The "fierce Ashoka" is a figure in later books |
| Before and after the change of heart | Rejected | The contrast comes from Rock Edict XIII itself, a later statement by the same king. It has a dated end and no dated evidence for the earlier side |
| The first edicts (years 10-14) and the pillar edicts (years 26-27) | Rejected | The dates are good, and there are differences of stress. His office, his power and his declared commitments are the same. The differences are treated as chronology in 02 |
| After year 27 | Rejected | Nothing contemporary. The stories of his last days are portraits |

## 3. The inscriptions

"Versions read" means read in the original in Hultzsch's transliteration, with his English. A name in brackets was used only for the point noted.

| Group | Versions read | Regnal year stated | Language and script | What the text is |
| --- | --- | --- | --- | --- |
| Major Rock Edicts I-XIV | Girnar, Kalsi, Shahbazgarhi; (Dhauli and Jaugada for V; the fragments at Mansehra for XIII, in the scan, pp. 82-83) | 8 (event in XIII), 10 (event in VIII), 12 (III, IV), 13 (event in V) | Regional Prakrits. Brahmi script at Girnar, Kalsi, Dhauli and Jaugada; Kharoṣṭhī at Shahbazgarhi and Mansehra | A series of proclamations to subjects, officers and descendants |
| Separate Edicts I-II | Dhauli, Jaugada, which lack XI-XIII | None. Hultzsch puts the first in the year of RE III (12) and calls both contemporaneous with RE XIII (p. liv). Fussman takes the first for the later of the two (p. 637). Barua puts both late, not before year 32 (ASH-S44, pp. 57 and 59) | Eastern Prakrit, Brahmi | Instructions to officers, on the two rocks to those at Tosali and Samāpā in Kalinga. A copy also stood at Sannati in the south (ASH-C068) |
| Minor Rock Edict I-II | Rupnath, Brahmagiri; (Maski, Gujarra) | None. More than two and a half years after he became a lay follower, which scholars put at about 10 to 12 (ASH-C067) | Prakrit, Brahmi | A proclamation about his own religious effort, sent on by officers |
| Bairat (Bhabra) letter | One copy | None. Year 11 for Hultzsch (p. xlvii), between 20 and 27 for Strauch (ASH-S37, p. 141) | Eastern Prakrit, Brahmi | A letter to the Saṃgha |
| Pillar Edicts I-VI | Delhi-Topra; compared with Lauriya-Nandangarh and Rampurva for II-VI | 26 | Eastern Prakrit, Brahmi | A second series, more personal, looking back |
| Pillar Edict VII | Delhi-Topra | 27 | As above | A review of the reign |
| Schism edict | Kosambi, Sanchi, Sarnath | None. From its place on the Kosambi pillar Hultzsch puts it after Pillar Edicts I-VI (p. xlvii), and Strauch before them, in about year 20 (ASH-S37, pp. 141 and 151) | As above | An order to officers about monks and nuns |
| Queen's edict | Kosambi pillar | None | As above | An order about entries in a register of gifts |
| Lumbini and Nigali Sagar | Both | 20; 14 and 20 (the second restored) | As above | Records of royal visits and gifts |
| Barabar caves | All three | 12, 12, 19 | As above | Deeds of gift |
| Kandahar bilingual | One rock | 10 | Greek and Aramaic | A short report of success |
| Kandahar Greek block | End of XII, start of XIII | 8 (event) | Greek | A free Greek version |
| Laghman | Two rocks, the first in French, and both in Japanese after Itō Gikyō (ASH-S51) | 10; 16 | Aramaic | Short notices. What they say is disputed (02, Section 3.6) |

**Known sites that were not read.** Rock Edicts: Erragudi, of which only RE XIII (ASH-S43, pp. 34-36) and the two bans of RE I (pp. 13-14) were read, with Sircar's English; fragments at Sopara; Sannati, with RE XII and XIV and both Separate Edicts (ASH-S37, p. 161). Minor Rock Edict I: Bairat, Erragudi, Gavimath, Jatinga-Ramesvara, Palkigundu, Rajula-Mandagiri, Sahasram and Siddapura (ASH-S25, pp. 26-28), and later finds at Nittur, Udegolam and Panguraria (ASH-S29, pp. 636-637). Pillar Edicts: Meerut, Allahabad and Lauriya-Araraj (ASH-S25, pp. 29-30). Aramaic: Taxila, Pul-i Darunta, and a version of Pillar Edict VII at Kandahar (ASH-S29, pp. 637 and 639).

**Who drafted, cut and read them.** The edicts speak for the king, and often in the first person. Several hands stood between him and the reader.

- He gave orders by word of mouth, and his council could dispute or amend them (RE VI F).
- Texts travelled through governors. The southern versions of Minor Rock Edict I open with greetings from a prince and officers at Suvarṇagiri and end "Written by Chapaḍa the writer" (Brahmagiri A and R).
- He admits that a text may be incomplete because of the place, because of its content, or "by the fault of the writer" (RE XIV E, Hultzsch's English for the last).
- The Greek was made by people who knew Greek philosophy and court style. Louis Robert hears a second writer from line 12 on (ASH-S27, p. 138). Fussman thinks that local governors had the Greek and Aramaic versions made, and that the Kandahar bilingual was composed on the spot (ASH-S29, p. 637). A sentence found only there may be the governor's and not the king's.
- Gombrich hears "unrevised dictation" in the clumsy style (ASH-S31, p. 3). Fussman argues that provincial officials explained, adapted and sometimes replaced what they were sent (ASH-S29, pp. 636-640).
- The order to carve the texts is the only one whose execution can be followed. Fussman infers from the known copies that it was well obeyed in years 12 and 13 and poorly by year 27 (ASH-S29, pp. 639-640).

The working rule is that the edicts carry the king's authority and that their first-person sentences are his official words. No argument rests on a single particle of the wording, or on a word found at one site only.

**Who heard them.** The Separate Edicts were to be listened to on fixed days (I, V-W; II, N-O, at Dhauli). By whom is not said. Strauch thinks it likely that they were proclaimed aloud where people gathered (ASH-S37, p. 156), and for Fussman the edicts in general were made to be recited before the assembled people (ASH-S29, pp. 634-635). The Schism edict had one copy for the officers and one for the lay followers (Sarnath G-H). Rock Edicts IV, V, VI and XIII name his sons and later descendants as readers. Few subjects could have read a rock, so what most of them learned depended on officers.

### 3.1 Undisputed and disputed texts

| Standing | Texts | The doubt |
| --- | --- | --- |
| Undisputed as the words of the king who calls himself Priyadarśin | Rock Edicts I-XIII; Pillar Edicts I-VI | None was found about whose words they are. Tieken thinks that the stones were perhaps cut after his death from older documents, whose wording the compilers revised freely (ASH-S38, pp. 30-32) |
| Undisputed as texts of a ruling king | Lumbini; Nigali Sagar | Tieken leaves open which king (pp. 38-39) |
| Disputed | Rock Edict XIV | Tieken: perhaps composed for the carving (p. 37) |
| Disputed | Separate Edicts I-II | Tieken: "Other candidates" for later texts (p. 37) |
| Disputed | Pillar Edict VII | Tieken: it "might well be a later fabrication" (p. 37). He grants that a fragment at Kandahar speaks against a local origin, though not against a later date (pp. 33-34) |
| Disputed | The letter at Bairat | Tieken: "a fabrication" (p. 37) |
| Disputed | The gifts at Barabar | Hultzsch cannot decide "with certainty" who gave them (p. xxix). Tieken leaves it open too (p. 39) |
| Disputed | The name Aśoka in the Minor Rock Edicts | Tieken: perhaps inserted by Buddhists at a few places (pp. 36-37) |
| Disputed as a class | The minor inscriptions | Beckwith, as reported: many belong to a later King Aśoka (ASH-S39, n. 6). Which texts he counts was not seen |
| Generally rejected | None | |

The Greek and Aramaic texts are the work of the same government. They were made locally from the king's texts or composed on the spot, so their exact words need not be his.

For the doubters speaks that other kings bore the usual title (ASH-S24, p. xxx), that the name stands in a few copies of the Minor Rock Edicts only, and that Pillar Edict VII survives whole on one pillar. Against them speak the heading at Maski, the offices and dates that run through the rock and the pillar edicts, and the judgement of a later specialist, who finds Tieken's conclusions "questionable" (ASH-S37, p. 138 n. 17). The study follows the majority. Every claim that rests mainly on a disputed text says so in its `limits`.

## 4. Source records

Works are listed once. "P" stands for the private folder that holds the downloads. No download is in Git.

### 4.1 Ashoka's inscriptions (one family, one party)

Class `P1` throughout. They are the king's published words. That makes them first-hand for what he wanted read, and gives no guarantee that they are true.

| ID | Work | Access | Edition and link |
| --- | --- | --- | --- |
| ASH-S01 | Major Rock Edicts I-XIV | ORIGINAL, TRANSLATION | Hultzsch's transliteration and English, on [Bibliotheca Polyglotta, vol. 362](https://polyglotta.uio.no/index.php?page=volume&vid=362) (University of Oslo). Disputed passages were checked against the scanned book, E. Hultzsch, *Inscriptions of Asoka*, Corpus Inscriptionum Indicarum I, new edition (Oxford, 1925), [archive.org](https://archive.org/details/inscriptions-of-asoka) |
| ASH-S02 | Separate Edicts I-II, Dhauli and Jaugada | ORIGINAL, TRANSLATION | The same, [vol. 364](https://polyglotta.uio.no/index.php?page=volume&vid=364); Hultzsch pp. 92-100, 111-118 |
| ASH-S03 | Minor Rock Edicts I-II | ORIGINAL, TRANSLATION | The same, [vol. 399](https://polyglotta.uio.no/index.php?page=volume&vid=399) and [vol. 400](https://polyglotta.uio.no/index.php?page=volume&vid=400); Maski in Hultzsch pp. 174-175 |
| ASH-S04 | Calcutta-Bairat inscription | ORIGINAL, TRANSLATION | The same, [vol. 383](https://polyglotta.uio.no/index.php?page=volume&vid=383) |
| ASH-S05 | Pillar Edicts I-VII | ORIGINAL, TRANSLATION | The same, [vol. 370](https://polyglotta.uio.no/index.php?page=volume&vid=370); Hultzsch pp. 119-137 |
| ASH-S06 | Schism edict at Kosambi, Sanchi and Sarnath | ORIGINAL, TRANSLATION | The same, [vol. 377](https://polyglotta.uio.no/index.php?page=volume&vid=377); Hultzsch pp. 159-164 |
| ASH-S07 | Queen's edict | ORIGINAL, TRANSLATION | The same, [vol. 375](https://polyglotta.uio.no/index.php?page=volume&vid=375); Hultzsch pp. 158-159 |
| ASH-S08 | Rummindei (Lumbini) and Nigali Sagar pillars | ORIGINAL, TRANSLATION | The same, [vol. 378](https://polyglotta.uio.no/index.php?page=volume&vid=378); Hultzsch pp. 164-165 |
| ASH-S09 | Barabar cave inscriptions | ORIGINAL, TRANSLATION | The same, [vol. 401](https://polyglotta.uio.no/index.php?page=volume&vid=401); Hultzsch pp. 181-182 |
| ASH-S10 | Kandahar bilingual | ORIGINAL (Greek), TRANSLATION | Greek and English in Maniscalco (ASH-S28), pp. 252-253. The Aramaic was read only in French, as Dupont-Sommer (ASH-S12, p. 170) and Yailenko (ASH-S49, p. 243 n. 10) translate it |
| ASH-S11 | Kandahar Greek version of RE XII-XIII | ORIGINAL, TRANSLATION | First edition in Schlumberger (ASH-S27), pp. 131-132, with French. Greek and English in Maniscalco (ASH-S28), pp. 256-257 |
| ASH-S12 | Aramaic inscription of Laghman | TRANSLATION | A. Dupont-Sommer, "Une nouvelle inscription araméenne d'Asoka", *CRAI* 1970, 158-173, [DOI 10.3406/crai.1970.12491](https://doi.org/10.3406/crai.1970.12491). His French, p. 163. He calls part of the reading unsettled |

**Two misprints in the online text.** In Rock Edict XIII K, Bibliotheca Polyglotta prints "the hundredth part of the thousandth part". The book has "the hundredth part or the thousandth part" (p. 69), and the Prakrit agrees with the book. In M the book renders one verb as "converts" in the text (p. 69), as "instructs" in the introduction (pp. liii-liv), and as "induces to meditate" in a note (p. 69 n. 4).

**The book's own corrections.** At the end of the volume Hultzsch changes some of his English. He puts "exhorts" for "converts" in Rock Edict XIII M, and "exhortation" for "conversion" in Pillar Edict VII and for "instruction" on p. li. In the Schism edict at Sarnath he now thinks that "dispatch ye (an officer) everywhere" (I) and the like words of J probably mean an order to expel. The online text does not have these changes. The dossier names them where they matter.

**Number of witnesses.** Fourteen stones with one edict on them are one witness. They show how far the text was spread. They do not make its contents more certain.

### 4.2 Evidence that Ashoka did not make

| ID | Work | Class | Access | Edition and link | Criticism |
| --- | --- | --- | --- | --- | --- |
| ASH-S13 | Junagadh rock inscription of Rudradaman, year 72, about 150 CE | R2 | ORIGINAL, TRANSLATION | F. Kielhorn, *Epigraphia Indica* VIII (1905-06), no. 6, pp. 36-49, [archive.org](https://archive.org/details/mpl.411.754.epi.8.212) | Cut on the same rock as the Girnar edicts, about four centuries after them, for a ruler of another dynasty who had no reason to flatter Ashoka. How he knew the lake's history is not said |
| ASH-S14 | Hathigumpha inscription of Kharavela, king of Kalinga | R2 | TRANSLATION | K. P. Jayaswal and R. D. Banerji, *Epigraphia Indica* XX, no. 7, pp. 71-89, [archive.org](https://archive.org/details/mpl.411.754.epi.20.1321) | The only long text of an ancient Kalingan king. Badly worn. The editors' readings and dates are disputed. Used for what it does not mention |
| ASH-S15 | Reay et al., *Frontiers in Geochemistry* 3 (2025), on the soils of Lumbini | SC | ORIGINAL (English) | [DOI 10.3389/fgeoc.2025.1507366](https://doi.org/10.3389/fgeoc.2025.1507366), CC BY | A scientific paper that summarizes the excavation reports. Those reports (Coningham et al. 2013 and others) were not open |
| ASH-S16 | Pliny, *Natural History* 6.65-66, finished 77 CE | R2 | ORIGINAL, TRANSLATION | Latin at [LacusCurtius](http://penelope.uchicago.edu/Thayer/L/Roman/Texts/Pliny_the_Elder/6*.html); English by Bostock and Riley, 1855, in the [Perseus repository](https://github.com/PerseusDL/canonical-latinLit/tree/master/data/phi0978/phi001) | Copies older Greek reports of India. He does not name his source for the sentence used. It describes a king with his own army, so the report should be older than the conquest. The people are *Gangaridum Calingarum*, and Solinus gives the same army to the Gangarides alone (ASH-S48, p. 155). That this is the Kalinga of the edicts is an inference |
| ASH-S36 | Kauṭilya, *Arthaśāstra* (also called *Kauṭilīya*), II.26, XII.1 and XIII.5 | R2 | TRANSLATION | R. Shamasastry (Bangalore: Government Press, 1915), on Wikisource: [book II](https://en.wikisource.org/wiki/Arthashastra/Book_II), [book XII](https://en.wikisource.org/wiki/Arthashastra/Book_XII), [book XIII](https://en.wikisource.org/wiki/Arthashastra/Book_XIII) | A handbook of rule that does not mention Ashoka. Its date is wholly uncertain (ASH-S29, p. 623), so it may follow the edicts as well as they it. Used for the meaning of conquest by *dhaṃma*, and for what may have been customary with prisoners, animals and conquered land |
| ASH-S48 | Megasthenes, fragments, about 300 BCE | R2 | TRANSLATION | J. W. McCrindle, *Ancient India as Described by Megasthenês and Arrian* (Calcutta, 1877), read as a scan | A Greek envoy at the court of Ashoka's grandfather, known only from later excerpts. Used for roads and hunters (pp. 86-87), and for the notes on Pliny and Solinus (pp. 135 and 155) |

### 4.3 The legends

Class `R2` for the man, primary for the portrait.

| ID | Work | Access | Edition and link | Date, community, purpose |
| --- | --- | --- | --- | --- |
| ASH-S17 | *Aśokāvadāna*, Sanskrit | ORIGINAL | S. Mukhopadhyaya's edition (New Delhi, 1963) as an electronic text, [GRETIL](https://gretil.sub.uni-goettingen.de/gretil/corpustei/sa_azokAvadAna.xml). Locators give the last page mark (a-av) before the passage. English is the study's own, checked against ASH-S18 and against the summaries in ASH-S33 and ASH-S34 | Northern Indian Buddhists. Strong places it in north-western India in the second century CE (ASH-S33, p. 148). Guruge puts the earliest northern book on Ashoka at 150-50 BCE and the parts of this collection between the first and the fourth century CE (ASH-S32, pp. 188-189). Teaches the fruit of deeds and praises gifts to the order |
| ASH-S18 | *Biographical Scripture of King Aśoka*, Chinese, T 2043 | TRANSLATION | Li Rongxi (Berkeley: Numata Center, 1993), free from the [publisher](https://bdkamerica.org/download/1857) | A translation made by Saṃghapāla in 512 CE from an Indian text close to ASH-S17. The end of one scene was also read in Chinese, on [Wikisource](https://zh.wikisource.org/wiki/%E9%98%BF%E8%82%B2%E7%8E%8B%E7%B6%93) (ASH-C074) |
| ASH-S19 | *Dīpavaṃsa* VI-VIII and XII, Pali | ORIGINAL, TRANSLATION | Electronic text, [GRETIL](https://gretil.sub.uni-goettingen.de/gretil/2_pali/3_chron/dipavmsu.htm), with misprints; H. Oldenberg, 1879, [archive.org](https://archive.org/details/dpavasaanancien01oldegoog) | Sri Lankan monks, end of the fourth century CE (ASH-S20, p. x) |
| ASH-S20 | *Mahāvaṃsa* V, XI and XII, Pali, with Geiger's introduction | ORIGINAL, TRANSLATION | Electronic text, [GRETIL](https://gretil.sub.uni-goettingen.de/gretil/2_pali/3_chron/mahava_u.htm), with misprints; W. Geiger, 1912, [archive.org](https://archive.org/details/mahavamsagreatch00geigrich) | Sri Lankan monks, beginning of the sixth century (Geiger, p. xii). A history of the island as the home of the true teaching |
| ASH-S21 | *Samantapāsādikā*, historical introduction, Pali | ORIGINAL | Takakusu and Nagai's edition as an electronic text, [GRETIL](https://gretil.sub.uni-goettingen.de/gretil/2_pali/4_comm/samp_1ou.htm). English is the study's own | Buddhaghosa's commentary on the monastic code, fifth century |
| ASH-S22 | Faxian, *Record of Buddhist Kingdoms*, chapters X, XXVII, XXXII | TRANSLATION | J. Legge, 1886, [Project Gutenberg 2124](https://www.gutenberg.org/ebooks/2124) | A Chinese monk in India soon after 400 CE. He reports what guides told him |
| ASH-S23 | Xuanzang, *Record of the Western Regions*, books III, VI, VIII, X and XI, and one page of book IX (Beal II, p. 167) | TRANSLATION | S. Beal, *Si-yu-ki* (London, 1884), vol. I for book III, read as a scan, and vol. II, [archive.org](https://archive.org/details/siyukibuddhistre02hsua) | A Chinese monk in India about 630-645 CE. The same limits |
| ASH-S47 | *A-yü wang chuan*, Chinese, T 2042 | TRANSLATION | J. Przyluski, *La légende de l'empereur Açoka* (Paris, 1923), French, [archive.org](https://archive.org/details/lalegendedelempe00przy) | The older Chinese form of the northern legend, translated about 300 CE (p. XI). Read for one story (pp. 412-413), two short scenes (pp. 423-425) and the end of another story (p. 293) and, in Przyluski's own study, for the Tibetan Tāranātha's late legend of new conquests (p. 103), and searched for Kalinga. It is reported and not quoted. Until 2 January 2027 the link led to a print that has only the first part of the book |

### 4.4 Editors, translators and scholars

| ID | Work | Access | Link | Use and limits |
| --- | --- | --- | --- | --- |
| ASH-S24 | E. Hultzsch, introduction and notes to the edition of 1925 | ORIGINAL (English) | As ASH-S01 | Standard for the text. Read in its introduction, pp. xxviii-lv, in the notes to the passages used and in the list of corrections. He takes the edicts at their word and sees a sincere convert |
| ASH-S25 | D. C. Sircar, *Inscriptions of Asoka* (Delhi, 1957) | TRANSLATION | [archive.org](https://archive.org/details/mpl.411.754.sir.4015) | A rival English version by a leading epigraphist. Government of India publication. Read for the passages used |
| ASH-S26 | S. Dhammika, *The Edicts of King Asoka* (Kandy: Buddhist Publication Society, 1993) | TRANSLATION | [Access to Insight](https://www.accesstoinsight.org/lib/authors/dhammika/wheel386.html) | A second rival version, by a Buddhist monk for general readers. Often smooths hard words |
| ASH-S27 | D. Schlumberger, with L. Renou and L. Robert, "Une nouvelle inscription grecque d'Açoka", *CRAI* 1964, 126-140 | ORIGINAL (French) | [DOI 10.3406/crai.1964.11695](https://doi.org/10.3406/crai.1964.11695) | First edition of the Greek block |
| ASH-S28 | F. Maniscalco, "A New Interpretation of the Edicts of Aśoka from Kandahar", *Annali di Ca' Foscari. Serie orientale* 54 (2018), 239-264 | ORIGINAL (English) | [DOI 10.30687/AnnOr/2385-3042/2018/01/011](https://doi.org/10.30687/AnnOr/2385-3042/2018/01/011), CC BY | Carries the Greek. Doubts that Kandahar was under Mauryan rule |
| ASH-S29 | G. Fussman, "Pouvoir central et régions dans l'Inde ancienne", *Annales* 37 (1982), 621-647 | ORIGINAL (French) | [DOI 10.3406/ahess.1982.282876](https://doi.org/10.3406/ahess.1982.282876) | Read whole. The best open account of how the edicts travelled |
| ASH-S30 | R. Thapar, "Aśoka and Buddhism as Reflected in the Aśokan Edicts", in *King Aśoka and Buddhism*, ed. A. Seneviratna (Kandy: Buddhist Publication Society, 1994), 15-36 | ORIGINAL (English) | BuddhaNet edition, [urbandharma.org](http://www.urbandharma.org/pdf/king_asoka.pdf) | Read whole. The ideology of a mixed empire. Her book on Ashoka was not open |
| ASH-S31 | R. Gombrich, "Aśoka: The Great Upāsaka", same volume, 1-14 | ORIGINAL (English) | The same | Read whole |
| ASH-S32 | A. W. P. Guruge, "Emperor Aśoka and Buddhism: Unresolved Discrepancies between Buddhist Tradition & Aśokan Inscriptions", 37-91, and "Emperor Aśoka's Place in History", 182 onward, same volume | ORIGINAL (English) | The same | Read in the parts on Kalinga and the conversion (pp. 37-63 and 80), on the date of the legends (pp. 188-189) and on the king's place in the order (pp. 210-211). He defends the Pali tradition |
| ASH-S33 | J. S. Strong, "Images of Aśoka", same volume, 141-181 | ORIGINAL (English) | The same | Read pp. 141-152 |
| ASH-S34 | J. S. Strong, "Aśoka's Wives and the Ambiguities of Buddhist Kingship", *Cahiers d'Extrême-Asie* 13 (2002), 35-54 | ORIGINAL (English) | [DOI 10.3406/asie.2002.1176](https://doi.org/10.3406/asie.2002.1176) | Read pp. 35-42 and 47-51 |
| ASH-S35 | R. A. Yelle, *Modern Asian Studies* 56 (2022), 749-775 | ORIGINAL (English) | [DOI 10.1017/s0026749x21000160](https://doi.org/10.1017/s0026749x21000160), CC BY-NC-ND | The sceptical reading: civil religion, a term taken from Patrick Olivelle, and policing. Works from ASH-S26 rather than the Prakrit. Read in the sections on Ashoka |
| ASH-S37 | I. Strauch, "Aśoka and the Use of Writing in Ancient India", in *The Ancient World Revisited: Material Dimensions of Written Artefacts* (Berlin: De Gruyter, 2024), 129-162 | ORIGINAL (English) | [DOI 10.1515/9783111360805-005](https://doi.org/10.1515/9783111360805-005), CC BY-NC-ND | A recent survey with a table of sites. The source for Sannati |
| ASH-S38 | H. Tieken, "The Dissemination of Aśoka's Rock and Pillar Edicts", *Wiener Zeitschrift für die Kunde Südasiens* 46 (2002), 5-42 | ORIGINAL (English) | [DOI 10.1553/wzksxlvis5](https://doi.org/10.1553/wzksxlvis5) | The fullest open case against one author and one time. A minority view |
| ASH-S39 | J. Blomqvist, review of C. I. Beckwith, *Greek Buddha* (Princeton, 2015), *Bryn Mawr Classical Review* 2016.02.32 | VIA | [BMCR](https://bmcr.brynmawr.edu/2016/2016.02.32/) | Reports Beckwith's division of the inscriptions in one note. The book was not read |
| ASH-S40 | B. Gaál and I. Tóth, "Some 'Major' Trends in Aśoka's Minor Rock Edicts", *Acta Orientalia Hung.* 71 (2018), 81-97 | ORIGINAL (English) | [DOI 10.1556/062.2018.71.1.6](https://doi.org/10.1556/062.2018.71.1.6) | Used for the sites of the Separate Edicts |
| ASH-S41 | J. Filliozat, *Studies in Asokan Inscriptions*, tr. R. K. Menon (Calcutta, 1967) | ORIGINAL (English) | [archive.org](https://archive.org/details/mpl.411.754.fil.m.5638) | Used for the conversion, the tour and the count of years |
| ASH-S42 | J. Bloch, *Les inscriptions d'Asoka* (Paris, 1950) | ORIGINAL (French) | Internet Archive, private upload | The strongest rival translation. The scan's text cannot be used. The closing check read the text, translation and notes (pp. 91-172) and part of the introduction (pp. 28-43) by eye from page images. The second check opened again every page that 03 and 05 cite. No machine check of these quotations was possible. The scan was put online by a private account. Bloch died in 1953, and the term of protection in France is 70 years after the author's death. The position elsewhere was not examined |
| ASH-S43 | D. C. Sircar, *Asokan Studies* (Calcutta, 1979) | TRANSLATION | [archive.org](https://archive.org/details/in.gov.ignca.67068), from the library of the Archaeological Survey of India | Prints copies found after 1925. Read for RE XIII at Erragudi, pp. 34-36, and for the two bans of RE I there, pp. 13-14 |
| ASH-S44 | B. M. Barua, *Asoka and his Inscriptions* (Calcutta, 1946), read in the second edition of 1955 | ORIGINAL (English) | [archive.org](https://archive.org/details/in.ernet.dli.2015.537290), from the Digital Library of India | Read for pp. 199-201 and 256-259, on justice and custom. The rest was only searched, for disputed words and for the Separate Edicts. That search led to pp. 57, 59, 117, 147, 148, 156, 157, 162, 163, 175, 204, 212, 222 and 282, and to part 2, pp. 12 and 24 |
| ASH-S45 | K. R. Norman, "Aśoka and Capital Punishment", *JRAS* 107 (1975), 16-24 | ORIGINAL (English) | [DOI 10.1017/S0035869X00132319](https://doi.org/10.1017/S0035869X00132319) | Only the first page and the notes are open. The argument itself was not read |
| ASH-S46 | H. Tieken, "Aśoka and the Buddhist Saṃgha", *BSOAS* 63 (2000), 1-30 | ORIGINAL (English) | [DOI 10.1017/S0041977X00006431](https://doi.org/10.1017/S0041977X00006431) | Only the first page is open. Used for its report of Bechert |
| ASH-S49 | V. P. Yailenko, "Les maximes delphiques d'Aï Khanoum et la formation de la doctrine du dhamma d'Asoka", *Dialogues d'histoire ancienne* 16.1 (1990), 239-256 | ORIGINAL (French) | [DOI 10.3406/dha.1990.1467](https://doi.org/10.3406/dha.1990.1467) | Used for one translation of the Aramaic at Kandahar |
| ASH-S50 | V. A. Smith, *Asoka, the Buddhist Emperor of India*, third edition (Oxford, 1920) | TRANSLATION | [archive.org](https://archive.org/details/asokabuddhistemp00smit) | Only searched. Used for three rival readings and one remark. In PE I he has "intense dread" and takes the king to speak to all, and not to his officials only (pp. 198-199). In PE IV G the king's agents serve him, and the officers are not told to obey them (p. 202). In RE XIII Q Tāmraparṇī is a river in the far south of India and not Ceylon (p. 188). Of Lumbini he remarks that the pillar and the northern legend have the same words, and he takes the legend for a memory of the same journey (p. 40) |
| ASH-S51 | S. Kubota, "Asoka's Laghman Inscription" (in Japanese), *Journal of Indian and Buddhist Studies* 28.1 (1979), 446-443 | VIA | [DOI 10.4259/ibk.28.446](https://doi.org/10.4259/ibk.28.446) | Gives both Aramaic stones at Laghman in the reading of Itō Gikyō, whose own articles were not open. The English is the study's own. The journal counts its pages backwards |

The volume that holds ASH-S30 to ASH-S33 was issued by a Buddhist society, and its page numbers follow the BuddhaNet edition. N. A. Jayawickrama's essay in it, on the edicts and the third council (pp. 92-110), was read at pp. 100-105 and is used once, in the limits of ASH-C024. He defends the Pali account of the council. The file carries that edition's imprint. No sentence about free distribution was found in it, but BuddhaNet lists the book among its [free e-books](https://www.buddhanet.net/ebooks_hist_art/). Its own address for the file led to another book on 2 January 2027. The copy that was read stands on the site of Kusala Bhikshu, a Buddhist monk in Los Angeles.

For ASH-C078 to ASH-C080 and ASH-C082 further pages were read: ASH-S50 at pp. 26-28, 42, 182 and 208, and ASH-S44 at pp. 28, 30, 31 and 125-127.

## 5. Families and parties

| Family | Members | Party |
| --- | --- | --- |
| F1 Ashoka's inscriptions | ASH-S01 to ASH-S12 | The king and his administration |
| F2 Junagadh | ASH-S13 | A later dynasty in western India |
| F3 Hathigumpha | ASH-S14 | A later king of Kalinga |
| F4 Excavation at Lumbini | ASH-S15 | None |
| F5 Greek reports of India | ASH-S16, ASH-S48 | None |
| F6 Northern legend | ASH-S17, ASH-S18, ASH-S47; much of ASH-S22 and ASH-S23 | Buddhist |
| F7 Sri Lankan legend | ASH-S19, ASH-S20, ASH-S21 | Buddhist |
| Not a witness to Ashoka | ASH-S36 | Used for comparison only |

Three points about dependence matter.

- **The Greek and Aramaic texts are not outside witnesses.** They come from the same government. They do show how somebody close to the king understood his key words.
- **The three Pali works are one family.** Geiger traces the *Dīpavaṃsa* and *Mahāvaṃsa* to one lost Sinhalese chronicle, and says that Buddhaghosa used the *Dīpavaṃsa* together with that same material (ASH-S20, pp. x-xi).
- **F6 and F7 are separate families and one party.** Both were written by Buddhist monks who had the same interest in a king redeemed by their religion. Where they agree that he was violent before his conversion, that agreement serves both. It counts for less than two independent witnesses would.

**What rests on more than one family.** Very little. That he governed Kathiawar rests on F1 and F2. That he went to the Buddha's birthplace rests on F1, and the northern legend (F6) tells of the same visit. No source read says whether its author knew the pillar. The legend has him at the tree of awakening too, which Rock Edict VIII may mean (ASH-C037). The archaeological article (F4) repeats what the pillar says. That he was a patron of Buddhism rests on F1, F6 and F7. Everything about the war in Kalinga, prisoners, borderers and self-reproach rests on F1 alone. The Buddhist missions, often called his greatest work, are told only in F7. One chapter there gives them to an elder of the order. Another has the king himself send the message of the doctrine to the king of Laṅkā (ASH-C064).

## 6. Language and terms

The Prakrit, Greek, Sanskrit and Pali quotations were read by the study and checked against published translations. Such reading is an analyst's reading and not verified philology. Aramaic and Chinese were read only in translation, but for the end of one scene in Chinese (ASH-C074). The French is quoted from the page.

| Term | Rendering used | Rival | Does the claim depend on it? |
| --- | --- | --- | --- |
| *dhaṃma* | Left in the original. The edicts define it as "few sins, many virtuous deeds, compassion, liberality, truthfulness, (and) purity" (PE II C, Hultzsch) and as conduct toward parents, elders, friends, ascetics, slaves and animals | Hultzsch "morality"; Sircar "Dharma"; others "Law", "righteousness", the Buddha's teaching | Yes, for the question whether he spread Buddhism. The Greek has εὐσέβεια, "piety", and the Aramaic a word for "truth" (ASH-S28, p. 247). Neither is a Buddhist term. ASH-C075 gives the definition |
| *anusocana* (Shahbazgarhi), *anuśaya* (Kalsi), *anutāpa* | "Repentance" (Hultzsch, Sircar) | "Deep remorse" (Dhammika). Bloch has "obsession" for *anuśaya* and "regret" for *anusocana* (ASH-S42, p. 126 n. 6). The Greek has ἔλεος καὶ οἶκτος, "pity and compassion", which is grief for others and need not mean guilt | No, as the claim is now worded: "repentance or regret" (ASH-C004). That he called the conquest a wrong is stronger than any version read |
| *dhrama-śilana* (RE XIII C, as Shahbazgarhi seems to read); *dhaṃmavāya* in other copies | "Zealous study" of *dhaṃma* (Hultzsch, p. 68) or its practice (his note, p. 24 n. 14) | "An intense practice of the duties relating to Dharma", and "zealous discussion" for the other copies (Sircar 1957, p. 52); "a strong inclination" (Dhammika). The Greek has σπουδήν τε καὶ σύντα[ξ]ιν, "zeal and order", toward piety (Maniscalco, p. 256) | Not for ASH-C007. Yes for whether his first response was study or conduct |
| *anutape pi ca prabhave* | "the power (to punish them) which Devānāṁpriya (possesses) in spite of (his) repentance" (Hultzsch) | Bühler: "power to torment them" (ASH-S24, p. 69 n. 5). Bloch: remorse is the reason that is given to them (ASH-S42, p. 129) | Yes, for whether there is a warning. The three English versions have one, and Bloch's has none |
| *na ca haṃñeyasu* | "And may not be killed" (Hultzsch, Sircar, Dhammika) | Bloch: "et cessent de tuer", that they stop killing. Fussman rejects this on grammar and says that nearly all authors translate the passive (p. 627 and n. 34). Norman takes the passive too (ASH-S45, n. 2) | Yes, for the threat of death. ASH-C006 names the passive as the reading that it follows and is graded contested |
| *pāsaṃḍa* | "Sect", with no blame attached | "Religion" (Dhammika); "heresy" in later Sanskrit | No |
| *dhaṃma-vijaya* | "Conquest by *dhaṃma*" | A mild form of overlordship, in which a king who submits keeps his throne (ASH-S29, p. 628; compare the "just conqueror", content with obeisance, in ASH-S36) | Yes, for whether he gave up supremacy over his neighbours. *Vijaya* is also the word used for Kalinga. The claims say only what the edict says |
| *dāsa-bhaṭaka* | "Slaves and servants" (Hultzsch). The Greek has δούλοις καὶ μισθωτοῖς, "slaves and hired workers" (study's rendering) | "Servants and employees" (Dhammika), which hides slavery | Yes. The literal rendering is adopted |
| *akasmā* (Separate Edict I) | "Undeserved" in Y; "accidentally" in K (Hultzsch) | In Y "unnecessary" (Sircar 1957, p. 58), "unjust" (Dhammika), "sans raison", without reason (Bloch, p. 139), "sudden" (Barua, ASH-S44, p. 201). In K "without cause" (Dhammika); "sans raison" for the release (Bloch). In K the release itself is disputed, since Barua has "imprisonment (or death)" and prefers death (p. 201 with n. 1) | No. ASH-C014 has "arbitrarily", which holds on all of them. ASH-C013 rests on J and leaves K out |
| *palikilesa* | "Harsh treatment" (Hultzsch) | "Torture" (Senart, Lüders; Bloch, p. 137; Barua, p. 201); "trouble" (Bühler). See Hultzsch's note on the passage | Yes, for what the officials were doing |
| *pata-vadha* | "Condemned to death" (Hultzsch, Sircar, Thapar, Bloch) | Norman takes *vadh-* here in a special sense and holds that the death penalty had been abolished (VIA ASH-S29, n. 34, and ASH-S31, p. 3). One of his open notes quotes a Sanskrit gloss for beating and the cutting off of limbs, *na māraṇaṃ*, "not killing" (ASH-S45, n. 8; study's rendering) | Yes, for the claim that the penalty remained (ASH-C016, contested). ASH-C015 is worded to hold on both readings |
| *nijhati* | Left in the original in ASH-C028 | Hultzsch: "conversion" (his text of PE VII), "instruction" (p. li n. 3), "exhortation" (his corrections). "Persuasion" (Dhammika; Barua, ASH-S44, p. 157); "conviction" (Gombrich, p. 5); "examen de conscience", self-examination (Bloch, p. 172 n. 25); "reflection", in Buddhist Sanskrit (Thomas, in Hultzsch, p. 137 n. 1). For the verb in RE XIII M, literally "induces to meditate" (Hultzsch, p. 69 n. 4) and "exhorts" (his corrections) | Yes, for what he ranks above rules: winning people's agreement, teaching them, or their own self-examination |
| *paṭivedaka* (RE VI) | "Reporters" (Hultzsch) | "Informateurs", informants (Fussman, p. 628); people "with a petition to make or a message" (Strong, ASH-S34, p. 40 n. 7) | Yes, for whether subjects could petition him. The word names those who report |
| *desaṃ va sachhāya* and *[kā]raṇaṃ va [a]locetpā* (RE XIV E) | "On account of the locality" and "because (my) motive was not liked" (Hultzsch) | For the first, "par omission d'un détail", by leaving out a detail (Bloch, p. 134 with n. 6, quoted by Fussman, p. 637). For the second, "in consideration of the object" (Dhammika); "faute de considérer le fond", for want of attention to the substance (Bloch); "a special reason for abridgment was believed to exist" (Sircar 1957, p. 56); "weil ich an einem Anlaß [scil. das Betreffende da zu schreiben] keinen Gefallen gefunden hatte", because I had not liked an occasion to write the matter there (Schneider, in ASH-S38, p. 9) | Yes, for who left Rock Edict XIII out of Kalinga. That stays open |
| *hida*, *idha* | "Here", meaning in the king's territory (Hultzsch, p. 2 n. 3) | The capital (Tieken, ASH-S38, pp. 11-12), with the royal household (Sircar 1957, p. 19); the palace or, rather, the places where the edict was posted (Bloch, p. 91 n. 5) | Yes, for how wide the ban on sacrifice was, and the ban on gatherings, if the word covers it too. ASH-C026 and ASH-C027 leave it open |
| *dhaṃma-yuta* (RE V, PE IV) | "Devoted to morality" (Hultzsch) | A class of officials (Lüders and V. A. Smith, in Hultzsch, p. 124 n. 6). In RE V K Sircar ties it only to those who are set free (1957, p. 43). Fussman keeps the usual sense and thinks that on the western border the officers only protected the devoted (n. 28) | Yes, for whether the officers' help was tied to devotion, and for whom they checked (ASH-C029, ASH-C062) |
| *ghaṭita* (RE XIV B) | "Suitable" (Hultzsch) | "Put together" (Senart, in Hultzsch, p. 26 n. 3; Sircar 1957, p. 55; Bloch, p. 133, quoted by Fussman, p. 637) | Yes, for ASH-C010 |
| *etadathā* (PE VII W) | "For the following purpose" (Hultzsch; so too Sircar 1957, p. 74, and Dhammika) | A word that announces what follows, the appointment of officers (Bloch, p. 170 n. 15). Elsewhere he glosses it "à cette fin", to this end (p. 124 n. 14) | Yes, for whether the comforts on the roads were meant to lead people to *dhaṃma*. ASH-C031 names the usual reading and is graded contested |
| *bhaṭamayesu* (RE V K) | "Servants and masters" (Hultzsch) | "The servile class and the community of traders and agriculturists" (Sircar 1957, p. 43); "soldiers, chiefs" (Dhammika). Bloch finds it very obscure and leaves a gap (p. 104 n. 10) | Not for ASH-C029. Yes for whether any order of his concerned slaves |
| *samatā* (PE IV K) | "Impartiality" (Hultzsch, Sircar) | "Uniformity" (Dhammika; Barua, ASH-S44, p. 282; Bloch, p. 165, who allows both senses, p. 164 n. 10) | No. ASH-C017 holds on both |
| *kśamitaviya* (RE XIII L), *khamitave* (SE II H) | "To be forgiven" (Hultzsch, Sircar, Dhammika) | To be patient with (Bloch, pp. 129 and 141); to tolerate (Barua, ASH-S44, p. 162, on the second) | No, for ASH-C006 and ASH-C019. Yes, for whether he speaks of pardon |
| *cikīchā* (RE II A) | "Medical aid". Hultzsch, Sircar and Dhammika have "medical treatment" | Most probably medicines (Bloch, p. 94 n. 6); "provision" (Bhandarkar, in Hultzsch, p. 4 n. 2) | For how organised the help was. The edict also names herbs for people and animals (B; ASH-C030) |
| *abhihāla*, *ata-patiya* (PE IV) | "Rewards"; "left to their discretion" (Hultzsch) | "Judging"; "under my authority" in one of two places (Bloch, p. 164); "petitions" (Dhammika) | No. ASH-C017 holds on all |
| *samāja* (RE I) | "Festival meeting" (Hultzsch) | Some of them perhaps contests of animals (Hultzsch, p. li); gatherings with meat (Sircar 1957, p. 19); religious or lay feasts (Bloch, p. 91 n. 10) | No, as ASH-C027 is worded |
| *Saṃbodhi* (RE VIII C) | The place of the Buddha's awakening, as Bhandarkar suggested (Hultzsch, p. 15 n. 1) and Hultzsch (p. xliii) and Bloch (p. 112 n. 6) accept | "Complete Awakening" as a goal, with no place (Filliozat, p. 44) | Not for ASH-C038, which rests on Lumbini. Yes for any earlier pilgrimage |
| *dasaṇe* (RE VIII E, Girnar) | "Visiting" (Hultzsch, Dhammika) | "Meeting", of the old (Sircar 1957, No. VIII); "audience", in which the king lets himself be seen and does not go to see (Bloch, p. 112 with n. 8) | No. ASH-C037 has "meet" |
| *bhākhati*, *bhetave*, of the Saṃgha | To "break up" the order (Hultzsch); "splitting" in this dossier | A schism in the whole community, or a division within one monastery (Bechert, in ASH-S46) | Not for the order. Yes for how much it covered (ASH-C024) |
| *saṃghe upayīte* (MRE I E at Brahmagiri; other copies have other forms of the verb) | "Drew near to the Buddhist order" in ASH-C079, the literal sense, which leaves the manner open. "Visited the Saṁgha" (Hultzsch, after Senart) | Entered the order as a monk (V. A. Smith, ASH-S50, p. 26; Bühler, in Hultzsch, p. xliv). "Je me suis présenté à la communauté", I presented myself to the community (Bloch, p. 146). "Devoutly attached to the Sangha" (Sircar 1957, p. 33) | No, as ASH-C079 is worded. Yes, for whether he was ever a monk |
| *agrabhuṭi* (RE XIII G) | "Those who receive high pay" (Hultzsch) | Superiors or elders (Bloch, p. 126 n. 7) | No (ASH-C065) |
| *cakhu-dāne* (PE II D) | "The gift of the eye", the literal sense (Hultzsch, p. 121 n. 5). For most translators it means insight (Hultzsch; Bloch, p. 162 with n. 4) | Eyes spared from punishment (Sircar 1957, p. 68; Dhammika, n. 40, as the likelier sense) | No. ASH-C016 names both readings |
| *pachūpagamana* (PE VI F) | "Visiting (the people) personally" (Hultzsch); going to the communities in person (Bloch, p. 168; Sircar 1957, p. 73) | "The personal adherence (to the sects)" (Senart); "the approach through one's own free will" (Bühler) (Hultzsch, p. 130 n. 3); "personal adherence to one's own creed" (V. A. Smith, ASH-S50, p. 208) | No. ASH-C037 rests on RE VIII, and ASH-C080 names both readings |
| *bhaya* (PE I C) | Left in the original in ASH-C077. "Fear", with "(of sin)" supplied (Hultzsch); "great fear of sin" (Sircar 1957, p. 68); "much fear (of evil)" (Dhammika); "intense dread" (V. A. Smith, ASH-S50, p. 198); "fear of public opinion" (Barua, ASH-S44, pp. 175 and 212) | "Circonspection", caution (Bloch, p. 161) | No, as ASH-C077 is worded. Yes, for whether he asked people to be afraid |
| *chuda* (RE IX C) | "Vulgar" (Hultzsch) | "Offensive", for the word at Shahbazgarhi (Hultzsch, p. l); "trivial" (Sircar 1957, p. 47) | For how harsh the judgement on women's rites is (ASH-C041) |
| *tē*, for which *kṛitē* is supposed (ASH-S13, line 8) | "For" Ashoka (Kielhorn, by conjecture) | *aṃte*, "after the reign of Aśoka" (Barua, ASH-S44, pp. 147-148 with n. 2) | Yes, for whether the conduits at Girnar belong to the reign. ASH-C032 names Kielhorn's reading and is graded contested |

## 7. What was sought, and what is missing

### 7.1 People affected by his decisions

| People | Where the study looked | Result |
| --- | --- | --- |
| Kalingans killed, deported or left alive | All versions of RE XIII; the Separate Edicts; Hathigumpha; Pliny; Xuanzang on Kalinga; the legends | No voice. They appear only in the conqueror's text, as numbers and as brahmans, śramaṇas, members of other communities and householders who lived rightly. A later Kalingan king boasts of recovering an image taken by a Nanda king and says nothing about Ashoka's war. One phrase in his editors' text, *Muriya-kala-vochhinaṃ* ("cut off in the time of Muriya", study's rendering), concerns sacred texts (ASH-S14, line 16). It names no king and no war. Xuanzang heard in Kalinga that the country had once been emptied, and he gives a sage's curse as the cause (ASH-S23, Beal II, p. 208) |
| Forest peoples | RE XIII M-N; PE V | No voice. Spoken of as people to be pacified and, on the usual reading, warned |
| Peoples named inside the realm, such as the Yonas, Kambojas and Andhras | RE V J; RE XIII R | No voice. The king says that they follow his instruction (ASH-C078) |
| Prisoners and the condemned | SE I; RE V; PE IV and V | No voice. Numbers of releases, not of prisoners |
| Slaves and servants | RE IX, XI, XIII; PE VII; the Greek block | No voice. Named as people to be treated properly |
| The king's hunters and fishermen, and others who lived by hunting and fishing | Kandahar bilingual; Laghman; RE I; PE V | No voice. The bilingual counts it as a success that the king's own hunters and fishermen stopped (ASH-C069). What they lived on afterwards is not said |
| Subjects with a grievance | All the texts | No voice. Complaints are met only in the legends and are invented speech: in the northern one the citizens of Taxila say that wicked ministers insult them (after a-av 104) |
| Monks and nuns accused of splitting the order | The Schism edict; the Pali chronicles | No voice. The chronicles are written by those who claim descent from the winning side |
| Women of his household | Queen's edict; RE V, IX, XII; PE VII | Queen Kāluvākī is named in an order about her gifts. Whether she asked for it, issued it or was only its subject is disputed (ASH-S07 C with Hultzsch p. 159 n. 4; ASH-S34, p. 42 with n. 16). Nothing else in her voice was found |
| Ājīvikas and Nirgranthas | Barabar; PE VII; the legends | No statement of their own about Ashoka was found. Jain traditions were not searched |

### 7.2 Kinds of record

- **Lost.** Oral orders, the registers of gifts, reports from officers, the perishable originals of the edicts, and whatever envoys carried abroad.
- **Probably never made.** Lists of the dead or deported, or petitions in writing.
- **Silent.** No Greek or Latin author read here mentions Ashoka. The search covered Pliny book 6 for Kalinga only. It was not a search of Greek literature.
- **Searched by the audit.** The other Chinese version, T 2042, in French, for Kalinga and for the story of the monks at the Ganges; Hultzsch's whole text for slaves.
- **Not searched.** Tibetan, Khotanese, Burmese and Thai versions of the legend; Jain and Brahmanical texts; coins; the later cave gifts of Daśaratha; Tamil and Kannada material; the inscriptions found since 1925 apart from those that Sircar prints.

### 7.3 Refused or unavailable

| Host or work | What happened |
| --- | --- |
| Epigraphy at packhum.org; Encyclopaedia Iranica; CORE; SSRN; Brill; OAPEN; DOAB; *Economic and Political Weekly* (Thapar 2009); the ARYS journal (Calandra 2026); Durham's repository (Coningham et al. 2013); JIABS at Heidelberg (Basham 1982); Scroll.in; Mojeek | 403 |
| OpenAlex, Semantic Scholar | 429, too many requests |
| Persée PDFs; DuckDuckGo; scholar.archive.org; ScholarSpace (Sugandhi 2003); Taylor and Francis (Smith and Mohanty 2025, on the ancient city near Dhauli, an open-licence article) | A browser or human check, which was not bypassed. Persée's text pages were open and were used |
| Harvard University Press; BuddhaNet (it answered on 2 January 2027); Serval; eScholarship | No usable reply |
| bps.lk; one copy of *Epigraphia Indica* VIII | 404. Another copy was used |
| ZDMG repository (Tieken 2006); Leiden handles | Lead to a portal without the text |
| Tieken 2000; Norman 1975 | Not open at the publisher beyond the first page and, for Norman, the notes. Those were read (ASH-S45, ASH-S46) |
| Sarma and Rao 1993 on Sannati | Lending only |
| J. Bloch, *Les inscriptions d'Asoka* (1950) | An open scan exists, but its machine text is unusable. Pages 28-43 and 91-172 were read as images (ASH-S42) |

### 7.4 Leads not opened

These support nothing here.

- The body of K. R. Norman, "Aśoka and Capital Punishment", *JRAS* 1975, beyond its first page and notes. It would test ASH-C016. The most useful single thing to open next.
- K. R. Norman, "Aśokan Inscriptions from Sannati", *South Asian Studies* 7 (1991). The edition of the southern copy. Through ASH-S37 and ASH-S40 it is known that Rock Edicts XII and XIV and both Separate Edicts stood there (ASH-C068). Whether XIII did, and to whom the Separate Edicts were addressed there, is not known.
- R. Thapar, *Aśoka and the Decline of the Mauryas*; H. Falk, *Asokan Sites and Artefacts*; P. Olivelle, *Ashoka: Portrait of a Philosopher King*; N. Lahiri, *Ashoka in Ancient India*; Upinder Singh on political thought in the edicts; T. Lubin on Ashoka and domestic ritual; R. Lingat; H. Tieken on RE XII and XIII, and his later book *The Aśoka Inscriptions: Analysing a Corpus* (Delhi, 2023), which Strauch names and had not seen (ASH-S37, p. 138 n. 17); C. I. Beckwith, *Greek Buddha*, beyond the review; J. S. Strong, *The Legend of King Aśoka*.
- Excavation reports for Sisupalgarh, Dhauli and Jaugada.

## 8. Limits

1. The record is a king's record. It shows what he ordered and what he wished to be thought. It rarely shows what happened.
2. The study found no evidence that could check the figures for Kalinga, and none that could check whether his orders reduced suffering.
3. The most important unopened scholarship is in books still in copyright. The rival readings are represented by articles and essays.
4. Most of the English quoted is Hultzsch's, from 1925. His brackets mark words he supplied. They are kept where they matter.
5. Ashoka's fame is an influence that cannot be removed. So is the wish to correct it.
6. The record is thin on two matters that the study asks about. The king claims two changes of habit at some small cost: tours to meet people where earlier kings had hunted (RE VIII), and abstention from living beings (Kandahar). Both rest on his own word, and on most readings of RE VIII F he found more pleasure in the first. No case is known in which a promise or a rule of his was tested at a cost. Few passages bear on whether people were used as means. The ledger is thin there because the evidence is.

## 9. Claims by unit

| Unit | Claims |
| --- | --- |
| `hist:ashoka@edict-policy` | ASH-C008, ASH-C012, ASH-C020, ASH-C021, ASH-C028, ASH-C036, ASH-C041, ASH-C042, ASH-C043, ASH-C046, ASH-C065, ASH-C075 to ASH-C077, and ASH-C061 and ASH-C066 with the next unit |
| `hist:ashoka@reign-as-inscribed` | ASH-C001 to ASH-C007, ASH-C009 to ASH-C011, ASH-C013 to ASH-C019, ASH-C022 to ASH-C027, ASH-C029 to ASH-C035, ASH-C037 to ASH-C040, ASH-C044, ASH-C045, ASH-C047, ASH-C048, ASH-C058 to ASH-C064, ASH-C066 to ASH-C069, ASH-C078 to ASH-C080 |
| `hist:ashoka@northern-avadanas` | ASH-C049 to ASH-C053, ASH-C070, ASH-C072, ASH-C074, ASH-C083, and ASH-C057 and ASH-C071 with the next unit |
| `hist:ashoka@pali-chronicles` | ASH-C054 to ASH-C056, ASH-C073, ASH-C081, ASH-C082, and ASH-C057 and ASH-C071 with the unit above |

ASH-C058 to ASH-C060 ask whether anything in the legends is true of the king. They are graded apart from the stories. Leaving those three and the contested missions (ASH-C064) aside, only three claims about what was done in his reign have some support from outside his own inscriptions. ASH-C032 (contested) has it from a later inscription. ASH-C037 and ASH-C038 have it from the northern legend, and ASH-C038 also from Xuanzang, who saw the pillar some nine centuries later. For ASH-C067 (unresolved) the Pali chronicles give a date. ASH-C001 and ASH-C002 have outside support too, but for nothing that was done in his reign: the first for his name and the second, if Pliny's people are the same, for the earlier independence of Kalinga.
