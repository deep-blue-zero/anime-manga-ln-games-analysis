---
study_id: historical-ethical-agents
artifact_id: HEA-SOC-01
artifact_type: historical_source_basis
scope: SOCRATES
generation: HEA-V1
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
canonical_home: studies/historical-ethical-agents/subjects/socrates/01_SOURCE_BASIS.md
---

# Socrates: source basis

This file states what is known about Socrates, through whom, and with what weight. The readings are in [02_SOURCE_READINGS.md](02_SOURCE_READINGS.md) and the claims in [03_EVIDENCE_LEDGER.jsonl](03_EVIDENCE_LEDGER.jsonl). The governing rules are in the [research method](../../HISTORICAL_RESEARCH_METHOD.md), version 1.1. This file was corrected after the [independent audit](04_INDEPENDENT_AUDIT.md); Part C of that file lists what was changed.

## 1. Identity and scope

Socrates, son of Sophroniscus, of the Athenian deme Alopeke, was born about 470 and put to death in 399 BCE (SOC-S38 2.40 and 2.44; SOC-S45 p. 12).

He left no philosophical writing (SOC-C003). Everything said about his reasons, his manner and most of his acts comes from other people. Most of them were friends who wrote after his death, in a kind of literature that allowed invention. The central question of the dossier is therefore double. It asks what each portrait shows, and it asks separately what, if anything, can be recovered about the man.

## 2. Analysis units

| Unit | Code | Boundary | Result of the research |
| --- | --- | --- | --- |
| `hist:socrates@plato-early-dialogues` | `HR` | Socrates as written by Plato in the *Apology*, *Crito*, *Euthyphro*, *Charmides*, *Laches*, *Protagoras*, *Gorgias*, *Hippias Minor*, *Meno* and *Republic* 1, with the narrative frame of the *Phaedo* and the speech of Alcibiades in the *Symposium* | Rich and usable as a portrait |
| `hist:socrates@xenophon-memorabilia` | `HR` | Socrates as written by Xenophon in the *Memorabilia*, *Apology*, *Symposium* and *Oeconomicus* | Rich and usable as a portrait |
| `hist:socrates@aristophanes-clouds` | `HR` | The character in the *Clouds*, with later jokes in *Birds* and *Frogs* | Usable as a comic portrait |
| `hist:socrates@aristotle-reports` | `HR` | Aristotle's scattered statements about Socrates | Registered with the status PROPOSED. Thin. Mostly about method and doctrine, with one refusal and one exchange in court (SOC-C067, SOC-C069) |
| `hist:socrates@recoverable-person` | `HA` | The man, so far as evidence from more than one portrait or outside all of them allows | A small set of public facts and refusals; motives mostly lost |

**How claims are graded.** For the first four units a claim says only what a text presents, and its certainty is certainty about the text. Its agency code describes what the figure does in the scene, and is `NA` where he only states a view. Anything asserted of the man is a separate claim on the last unit, with its own witnesses and its own certainty. A claim that rests on his devoted companions alone is never graded higher than well supported (Section 5).

**The label "early dialogues".** The registry name assumes that a group of Plato's dialogues is both early and close to Socrates. That assumption is contested (SOC-S44 section 2.2; SOC-S45 pp. 14-18). It is kept as a name only. Passages from the *Symposium*, *Theaetetus*, *Phaedo* and *Republic* 5 and 8 are marked as lying outside the group, and no argument here depends on a date of composition.

**The other Socratics.** Aeschines of Sphettus and Antisthenes also wrote Socratic dialogues. What was read of them is a few sentences carried by later authors. They are used as witnesses and are too slight for a unit.

**Phases considered for the man.** The phase test requires dated evidence for conduct, a real change in the choices open to him, and a difference that would be hidden by merging.

| Phase considered | Decision | Reason |
| --- | --- | --- |
| Early interest in natural science | Rejected | Rests on *Phaedo* 96a-99d and later compilers. The *Clouds* may reflect it or may simply use a comic type. No conduct is dated |
| Soldier, about 432-422 | Rejected | Only Socratic authors name the campaigns, and nothing is recorded that he decided there except to stay in line and help a comrade |
| Public acts, 406-403 | Rejected as a unit, treated as episodes | The best-attested conduct, but it consists of two refusals and falls under one set of declared commitments |
| Trial and prison, 399 | Rejected as a unit | The witnesses disagree on the very points that would define it: the penalty he proposed and his reason for accepting death |

A single `HA` unit is more honest. Splitting it would multiply labels without adding evidence.

## 3. The *Sokratikoi logoi* as a genre

Aristotle had no common name for prose mimes and "the Socratic dialogues", and grouped them as imitation (SOC-S30 1447b, Fyfe). He was writing within a generation or two of the authors. Three consequences follow.

1. A scene is not a transcript. Plato sets conversations before his own birth. Xenophon says in places that he was present where this is hard to believe (SOC-S59).
2. The authors answered one another. Agreement between Plato and Xenophon can mean that one read the other. Hogenmüller (SOC-S51) argues this for Xenophon's account of the refusal to escape, and Dorion (SOC-S45, p. 10) for the oracle at Delphi.
3. The genre was apologetic. After 399 there was a public argument about whether the city had been right. Polycrates wrote a prosecution speech, and Isocrates, Xenophon and probably Plato wrote with such attacks in mind (SOC-S34 4-6; SOC-S57).

Fiction does not make the texts useless for history. Two different arguments are made for the *Apology*. Kapellos argues that Plato was in court himself and that the other companions would have noticed a false account of the Arginusae affair (SOC-S49, pp. 32-34). Dorion reports a wider argument from Kahn and others, that several hundred hearers of the trial kept Plato close to the facts, and rejects it (SOC-S45, p. 17). The working rule here is that acts done in public, before many people, and reported in more than one kind of text, can be recovered. When all the texts come from his friends, such an act is well supported and no more. Private speeches and inner reasons normally cannot be recovered.

## 4. Source records

Links to Greek and English texts go to the Perseus Digital Library's files at one fixed revision (`7d430e754771db61a4ae6dc3e79965bf937623e9` of `PerseusDL/canonical-greekLit`). "P1 portrait" means that the text is primary evidence for the portrait. It does not mean that Socrates wrote it. All ancient texts are read in modern critical or school editions based on medieval manuscripts.

### 4.1 Plato

| ID | Work | Class | Access | Edition, translation and link | Family |
| --- | --- | --- | --- | --- | --- |
| SOC-S01 | Plato, *Apology* | P1 for the portrait; R1 for the trial | ORIGINAL and TRANSLATION | Burnet, OCT 1905; Fowler, Loeb 1914. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg002/tlg0059.tlg002.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg002/tlg0059.tlg002.perseus-eng2.xml) | W1 Plato |
| SOC-S02 | Plato, *Crito* | P1 portrait; R2 for the conversation | ORIGINAL and TRANSLATION | Burnet 1905; Fowler 1914. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg003/tlg0059.tlg003.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg003/tlg0059.tlg003.perseus-eng2.xml) | W1 Plato |
| SOC-S03 | Plato, *Phaedo* (outer frame, 59b-61b, 89a-91c, 96a-99d, 115a-118a) | P1 portrait; R2 for the death scene | ORIGINAL and TRANSLATION | Burnet 1905; Fowler 1914. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg004/tlg0059.tlg004.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg004/tlg0059.tlg004.perseus-eng2.xml) | W1 Plato |
| SOC-S04 | Plato, *Euthyphro* | P1 portrait | ORIGINAL and TRANSLATION | Burnet 1905; Fowler 1914. [Greek, grc1](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg001/tlg0059.tlg001.perseus-grc1.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg001/tlg0059.tlg001.perseus-eng2.xml) | W1 Plato |
| SOC-S05 | Plato, *Charmides* | P1 portrait | ORIGINAL and TRANSLATION | Burnet 1903; Lamb, Loeb 1927. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg018/tlg0059.tlg018.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg018/tlg0059.tlg018.perseus-eng2.xml) | W1 Plato |
| SOC-S06 | Plato, *Laches* | P1 portrait | ORIGINAL and TRANSLATION | Burnet 1903; Lamb 1924. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg019/tlg0059.tlg019.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg019/tlg0059.tlg019.perseus-eng2.xml) | W1 Plato |
| SOC-S07 | Plato, *Protagoras* | P1 portrait | ORIGINAL and TRANSLATION | Burnet 1903; Lamb 1924. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg022/tlg0059.tlg022.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg022/tlg0059.tlg022.perseus-eng2.xml) | W1 Plato |
| SOC-S08 | Plato, *Gorgias* | P1 portrait | ORIGINAL and TRANSLATION | Burnet 1903; Lamb 1925. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg023/tlg0059.tlg023.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg023/tlg0059.tlg023.perseus-eng2.xml) | W1 Plato |
| SOC-S09 | Plato, *Meno* | P1 portrait | ORIGINAL and TRANSLATION | Burnet 1903; Lamb 1924. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg024/tlg0059.tlg024.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg024/tlg0059.tlg024.perseus-eng2.xml) | W1 Plato |
| SOC-S10 | Plato, *Hippias Minor* | P1 portrait | ORIGINAL and TRANSLATION | Burnet 1903; Fowler 1926. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg026/tlg0059.tlg026.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg026/tlg0059.tlg026.perseus-eng2.xml) | W1 Plato |
| SOC-S11 | Plato, *Symposium* (215a-222b) | P1 portrait | ORIGINAL and TRANSLATION | Burnet 1910; Lamb 1925. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg011/tlg0059.tlg011.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg011/tlg0059.tlg011.perseus-eng2.xml) | W1 Plato |
| SOC-S12 | Plato, *Theaetetus* (149a-151d, 210b-d) | P1 portrait | ORIGINAL and TRANSLATION | Burnet 1905; Fowler 1921. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg006/tlg0059.tlg006.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg006/tlg0059.tlg006.perseus-eng2.xml) | W1 Plato |
| SOC-S13 | Plato, *Republic* (Book 1; 455c-456b; 469b-c; 563b) | P1 portrait | ORIGINAL and TRANSLATION | Burnet 1905; Shorey, Loeb 1935-37. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg030/tlg0059.tlg030.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg030/tlg0059.tlg030.perseus-eng2.xml) | W1 Plato |
| SOC-S14 | Plato (?), *Letter* 7 (324b-325c) | R1 if by Plato; otherwise R2. Authorship disputed | ORIGINAL and TRANSLATION | Burnet 1915; Bury, Loeb 1929. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg036/tlg0059.tlg036.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg036/tlg0059.tlg036.perseus-eng2.xml) | W1 Plato |
| SOC-S66 | Plato, *Phaedrus* (230d, 242b-243b) | P1 portrait, outside the early group | ORIGINAL and TRANSLATION | Burnet; Fowler 1914. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg012/tlg0059.tlg012.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg012/tlg0059.tlg012.perseus-eng2.xml) | W1 Plato |
| SOC-S67 | *Clitophon* (407a-410e), transmitted among Plato's works, authorship disputed | P1 for its own portrait | ORIGINAL and TRANSLATION | Burnet 1905; Bury, Loeb 1929. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg029/tlg0059.tlg029.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg029/tlg0059.tlg029.perseus-eng2.xml) | W1 Plato, or a contemporary reader of his circle |
| SOC-S70 | Plato, *Menexenus* (235d) | P1 portrait; used only to trace a quotation in Aristotle | ORIGINAL and TRANSLATION | Burnet 1903; Bury 1929. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg028/tlg0059.tlg028.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0059/tlg028/tlg0059.tlg028.perseus-eng2.xml) | W1 Plato |

*Author, date and genre.* Plato was an Athenian of a wealthy and politically prominent family, related to Critias and Charmides. He was in his twenties when Socrates died. The works were written over the following decades. The *Apology* is in the form of a court speech and the rest are dialogues, for readers who knew the characters. *Distance.* He names himself as present at the trial (34a, 38b) and as absent from the death (*Phaedo* 59b). Most scenes are set in his childhood or before his birth. *Interests.* Devotion to Socrates, defence of the circle, and his own philosophical purposes. *Disputes.* Whether the *Apology* is closer to fact than the dialogues is an old question: Dorion (SOC-S45, pp. 14-18) argues against the exemption, and Kapellos (SOC-S49, pp. 33-34) for its value on Arginusae. *Letter* 7 may not be by Plato. It is never used alone.

*Translation faults noticed.* In the Perseus text, Fowler's version of *Apology* 32b leaves out "καὶ ἐναντία ἐψηφισάμην" ("and I voted against it", study's rendering), and at 38b it prints Aristobulus where the Greek has Apollodorus.

The *Clitophon* is a short complaint addressed to Socrates by a man who admires his exhortations and cannot find out what follows from them. Whoever wrote it, it is an early reader's criticism from close to the circle.

### 4.2 Xenophon

| ID | Work | Class | Access | Edition, translation and link | Family |
| --- | --- | --- | --- | --- | --- |
| SOC-S15 | Xenophon, *Memorabilia* | P1 portrait; R1 for the man | ORIGINAL and TRANSLATION | Marchant, OCT 1921; Marchant, Loeb 1923. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0032/tlg002/tlg0032.tlg002.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0032/tlg002/tlg0032.tlg002.perseus-eng2.xml) | W2 Xenophon |
| SOC-S16 | Xenophon, *Apology* | P1 portrait; R2 for the trial (names Hermogenes as informant) | ORIGINAL and TRANSLATION | Marchant, OCT; Todd, Loeb 1923. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0032/tlg005/tlg0032.tlg005.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0032/tlg005/tlg0032.tlg005.perseus-eng2.xml) | W2 Xenophon, in part W1 |
| SOC-S17 | Xenophon, *Symposium* | P1 portrait | ORIGINAL and TRANSLATION | Marchant, OCT; Todd 1923. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0032/tlg004/tlg0032.tlg004.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0032/tlg004/tlg0032.tlg004.perseus-eng2.xml) | W2 Xenophon |
| SOC-S18 | Xenophon, *Oeconomicus* | P1 portrait | ORIGINAL and TRANSLATION | Marchant, OCT; Marchant 1923. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0032/tlg003/tlg0032.tlg003.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0032/tlg003/tlg0032.tlg003.perseus-eng2.xml) | W2 Xenophon |
| SOC-S19 | Xenophon, *Hellenica* (1.7; 2.3-2.4) | R2, by a contemporary historian | ORIGINAL and TRANSLATION | Marchant 1900; Brownson, Loeb 1918-21. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0032/tlg001/tlg0032.tlg001.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0032/tlg001/tlg0032.tlg001.perseus-eng2.xml) | W2 Xenophon |
| SOC-S20 | Xenophon, *Anabasis* (3.1.4-7) | R1 | ORIGINAL and TRANSLATION | Marchant 1904; Brownson, Loeb 1921-22. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0032/tlg006/tlg0032.tlg006.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0032/tlg006/tlg0032.tlg006.perseus-eng2.xml) | W2 Xenophon |

*Author, date and genre.* Xenophon was an Athenian cavalryman, soldier and historian. The four Socratic works are recollections, a defence and two dialogues, written in the fourth century for a general educated public. The *Hellenica* is a history and the *Anabasis* a memoir told in the third person. *Distance.* He knew Socrates before 401, when he left for Asia, and was abroad at the trial. In the *Apology* he names Hermogenes as his informant. *Interests.* He answers accusations directly and wishes to show Socrates as pious, useful and law-abiding. This makes his concessions valuable: he grants the association with Critias and Alcibiades (*Memorabilia* 1.2.13; the severe words about them at 1.2.12 are the accuser's), the harsh remarks on relatives (1.2.53) and the self-praise (*Apology* 32). *Disputes.* Nails and Monoson (SOC-S44, section 2.1) doubt how close he was to Socrates. Sanders (SOC-S47) replies that the arguments for distance fail. Cropp (SOC-S54) reports Hansen's view that the unnamed accuser of *Memorabilia* 1.2 is more probably a real prosecutor than Polycrates.

*Translation faults noticed.* Marchant's English leaves out "ἔφη γε ὁ κατήγορος" ("said the accuser", study's rendering) at *Memorabilia* 1.2.12, so that the accusation reads as Xenophon's own. At 2.3.14 "anticipate the malevolence of an enemy" softens a phrase that means being first in doing enemies harm.

### 4.3 Comedy

| ID | Work | Class | Access | Edition, translation and link | Family |
| --- | --- | --- | --- | --- | --- |
| SOC-S21 | Aristophanes, *Clouds* (423 BCE, partly revised later) | P1 portrait; P3 for the man | ORIGINAL and TRANSLATION | Hall and Geldart, OCT 1906; Hickie 1853. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0019/tlg003/tlg0019.tlg003.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0019/tlg003/tlg0019.tlg003.perseus-eng2.xml) | W3 Comedy |
| SOC-S22 | Aristophanes, *Birds* (1280-83, 1553-64) | P3 | ORIGINAL and TRANSLATION | Hall and Geldart; anonymous translation revised in Oates and O'Neill 1938. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0019/tlg006/tlg0019.tlg006.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0019/tlg006/tlg0019.tlg006.perseus-eng2.xml) | W3 Comedy |
| SOC-S23 | Aristophanes, *Frogs* (1491-99) | P3 | ORIGINAL | Hall and Geldart. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0019/tlg009/tlg0019.tlg009.perseus-grc2.xml) | W3 Comedy |
| SOC-S24 | Eupolis, fr. 352 Kock | P3 | VIA the scholars quoted in Kock | Kock, *Comicorum Atticorum Fragmenta* I. [archive.org text](https://archive.org/download/comicorumatticor01kockuoft/comicorumatticor01kockuoft_djvu.txt) | W3 Comedy |

*Author, date and genre.* Aristophanes staged the *Clouds* in 423, when Socrates was in his forties. The text that survives was partly rewritten after its failure. Comedy exaggerated living people before an audience that knew them by sight. *Interests.* Laughter, competition for a prize, and a stock figure of the useless or dangerous intellectual. *Value.* This is the only substantial evidence from Socrates's lifetime. It cannot have been shaped by the trial. Eupolis is independent of Aristophanes, though he writes in the same genre. The fragment was read in Kock's collection, where it rests on later scholars who quote it.

### 4.4 Aristotle

| ID | Work | Class | Access | Edition, translation and link | Family |
| --- | --- | --- | --- | --- | --- |
| SOC-S25 | Aristotle, *Metaphysics* (987b1-4; 1078b17-32; 1086b2-7) | R2 | ORIGINAL and TRANSLATION | Ross 1924; Tredennick, Loeb 1933-35. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0086/tlg025/tlg0086.tlg025.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0086/tlg025/tlg0086.tlg025.perseus-eng2.xml) | W4 Aristotle |
| SOC-S26 | Aristotle, *Nicomachean Ethics* (1116b3-5; 1127b22-26; 1144b17-30; 1145b21-27) | R2 | ORIGINAL and TRANSLATION | Bywater 1894; Rackham, Loeb 1926. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0086/tlg010/tlg0086.tlg010.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0086/tlg010/tlg0086.tlg010.perseus-eng2.xml) | W4 Aristotle |
| SOC-S27 | Aristotle, *Eudemian Ethics* (1216b2-10; 1235a37-b1) | R2 | ORIGINAL and TRANSLATION | Susemihl 1884; Rackham, Loeb 1935. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0086/tlg009/tlg0086.tlg009.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0086/tlg009/tlg0086.tlg009.perseus-eng2.xml) | W4 Aristotle |
| SOC-S28 | Aristotle, *Politics* (1260a20-24) | R2 | ORIGINAL and TRANSLATION | Ross 1957; Rackham, Loeb 1944. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0086/tlg035/tlg0086.tlg035.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0086/tlg035/tlg0086.tlg035.perseus-eng2.xml) | W4 Aristotle |
| SOC-S29 | Aristotle, *Rhetoric* (1357b; 1367b; 1390b30; 1393b4-8; 1398a24; 1398b31; 1415b; 1417a19-21; 1419a8) | R2 | ORIGINAL and TRANSLATION | Ross 1959; Freese, Loeb 1926. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0086/tlg038/tlg0086.tlg038.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0086/tlg038/tlg0086.tlg038.perseus-eng2.xml) | W4 Aristotle |
| SOC-S30 | Aristotle, *Poetics* (1447b) | R2, on the genre | ORIGINAL and TRANSLATION | Kassel 1965; Fyfe, Loeb. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0086/tlg034/tlg0086.tlg034.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0086/tlg034/tlg0086.tlg034.perseus-eng2.xml) | W4 Aristotle |
| SOC-S31 | Aristotle, *Sophistical Refutations* (183b) | R2 | TRANSLATION | Pickard-Cambridge. [Internet Classics Archive](http://classics.mit.edu/Aristotle/sophist_refut.3.3.html) | W4 Aristotle |

*Author, date and genre.* Aristotle was born in 384, fifteen years after the execution, and came to Athens to study with Plato. His remarks are made in passing, in treatises and lecture notes. *Interests.* He uses Socrates as a stage in the history of philosophy or as an example. *Dependence.* Much could come from reading Plato: the denial of weakness of will (*Nicomachean Ethics* 1145b) uses words close to *Protagoras* 352c, and the claim about women resembles *Meno* 71-73. Dorion (SOC-S45, pp. 10-11) follows this line, while allowing that the statement that Socrates did not separate the forms cannot come from Plato's dialogues. He also reports a little conduct in the *Rhetoric*: a refusal to go to King Archelaus, with its reason, and an exchange with Meletus at the trial. The exchange follows Plato's *Apology* 27c-d. The same book quotes what "Socrates" says "in the funeral oration" (1415b), and the thought is that of Plato's *Menexenus* 235d. In Aristotle, then, the name can mean Plato's character. The refusal has no known source. Aristotle counts as a separate voice about interpretation. For conduct he is a possible witness of unknown dependence, and nothing about the man is held to be certain on his word.

### 4.5 Court speeches, historians and Polycrates

| ID | Work | Class | Access | Edition, translation and link | Family |
| --- | --- | --- | --- | --- | --- |
| SOC-S32 | Andocides 1, *On the Mysteries* (90-94) | P3 for Leon's death | ORIGINAL and TRANSLATION | Maidment, Loeb 1941. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0027/tlg001/tlg0027.tlg001.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0027/tlg001/tlg0027.tlg001.perseus-eng2.xml) | W5 Court speeches |
| SOC-S33 | Aeschines 1, *Against Timarchus* (173) | P1 for what was said in court in 346/5; R2 for Socrates | ORIGINAL and TRANSLATION | Adams, Loeb 1919. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0026/tlg001/tlg0026.tlg001.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0026/tlg001/tlg0026.tlg001.perseus-eng2.xml) | W5 Court speeches |
| SOC-S34 | Isocrates, *Busiris* (4-6) | R2; carrier for Polycrates | ORIGINAL and TRANSLATION | Van Hook, Loeb 1945. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0010/tlg010/tlg0010.tlg010.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0010/tlg010/tlg0010.tlg010.perseus-eng2.xml) | W6 Polycrates and replies |
| SOC-S35 | Lysias 12 (52) and 13 (44) | P3 for the killings under the Thirty | ORIGINAL and TRANSLATION | Lamb, Loeb 1930. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0540/tlg012/tlg0540.tlg012.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0540/tlg012/tlg0540.tlg012.perseus-eng2.xml); [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0540/tlg013/tlg0540.tlg013.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0540/tlg013/tlg0540.tlg013.perseus-eng2.xml) | W5 Court speeches |
| SOC-S36 | Thucydides (1.63; 4.96; 5.10) | R2, by a contemporary historian | ORIGINAL and TRANSLATION | Jones, OCT; Crawley. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0003/tlg001/tlg0003.tlg001.perseus-grc2.xml), [English, eng6](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0003/tlg001/tlg0003.tlg001.perseus-eng6.xml) | W7 Thucydides |
| SOC-S63 | Hyperides, *Against Autocles*, fr. 55 Kenyon | R2 for Socrates; P1 for what was said in court | VIA Gregory of Corinth, as printed in Kenyon | Kenyon, *Hyperidis orationes et fragmenta* (1906). [archive.org text, uncorrected scan](https://archive.org/download/hyperidisoetfrag00hypeuoft/hyperidisoetfrag00hypeuoft_djvu.txt) | W5 Court speeches |
| SOC-S64 | [Aristotle], *Constitution of the Athenians* (34.1) | R2, from the school of Aristotle | ORIGINAL | Kenyon 1920. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0086/tlg003/tlg0086.tlg003.perseus-grc2.xml) | W11 Athenian constitutional history |
| SOC-S65 | Isocrates 16, *On the Team of Horses* (29-30) | R2; written for Alcibiades's son | ORIGINAL and TRANSLATION | Van Hook 1945. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0010/tlg004/tlg0010.tlg004.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0010/tlg004/tlg0010.tlg004.perseus-eng2.xml) | W5 Court speeches |

Andocides, Lysias and Thucydides matter mostly for the setting. Andocides (1.94) is the one early text outside the Socratic circle and Xenophon that reports Leon's death. He names a Meletus as the arrester. Whether this was the Meletus who prosecuted Socrates is asserted by some scholars and was not settled by anything opened. In the same section he adds that Leon's sons cannot prosecute for the killing, because the laws are applied only from the year in which democracy was restored. That sentence is almost all that survives about the people whom the arrest harmed.

Aeschines's sentence (1.173) belongs to a prosecution in 346/5. The speaker wanted a precedent for punishing a man for what his pupils might do. It proves that the link with Critias was still a usable argument, and it does not prove what the jurors of 399 thought (SOC-C019). Hyperides, a politician of the same century, told a court that their ancestors had punished Socrates "ἐπὶ λόγοις" ("for words", study's rendering; SOC-S63). Only that line survives.

The *Constitution of the Athenians* reports the condemnation of the generals in one sentence and says nothing of anyone's refusal (34.1). It confirms the event from outside the Socratic circle and leaves Socrates's part in it to his friends (SOC-C004).

Polycrates's *Accusation of Socrates* is lost. What was read about it is a few lines of Isocrates, a sentence of Favorinus carried by Diogenes (2.39), and modern discussion (SOC-S48; SOC-S60; SOC-S54). Isocrates blames Polycrates for giving Socrates a pupil, Alcibiades, whom nobody had known to be educated by him. Favorinus noticed that the speech mentioned Conon's rebuilding of the walls, some years after the trial, so that it cannot be the speech delivered in court. No attempt is made here to reconstruct it from *Memorabilia* 1.2 or from later defences.

### 4.6 Other Socratics and later writers

| ID | Work | Class | Access | Edition, translation and link | Family |
| --- | --- | --- | --- | --- | --- |
| SOC-S37 | Aeschines of Sphettus, *Alcibiades* | P1 for that portrait; R1/R2 for the man | VIA Aelius Aristides, *To Plato: In Defence of Oratory* | Dindorf 1829, vol. 2, marked pages 17-21. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0284/tlg045/tlg0284.tlg045.perseus-grc2.xml) | W8 Other Socratics |
| SOC-S38 | Diogenes Laertius 1.16; 2.18-47; 2.60-61; 2.65; 2.105; 3.34-36; 6.18 | R2 | ORIGINAL and TRANSLATION | Hicks, Loeb 1925. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0004/tlg001/tlg0004.tlg001.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0004/tlg001/tlg0004.tlg001.perseus-eng2.xml) | W9 Late compilers |
| SOC-S39 | Plutarch, *Aristides* 1 and 27, and *Alcibiades* 1-7 | R2 | ORIGINAL and TRANSLATION | Perrin, Loeb 1914 and 1916. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0007/tlg024/tlg0007.tlg024.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0007/tlg024/tlg0007.tlg024.perseus-eng2.xml); [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0007/tlg015/tlg0007.tlg015.perseus-grc2.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0007/tlg015/tlg0007.tlg015.perseus-eng2.xml) | W9 Late compilers |
| SOC-S40 | Athenaeus 5.55-62; 13.2 (Herodicus; a fragment of Antisthenes) | R2; carrier for W8 | ORIGINAL and TRANSLATION | Gulick, Loeb 1927-41 (Greek); Yonge 1854 (English). [Greek, grc4](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0008/tlg001/tlg0008.tlg001.perseus-grc4.xml), [English, eng2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0008/tlg001/tlg0008.tlg001.perseus-eng2.xml) | W9 Late compilers |
| SOC-S41 | Diodorus Siculus 14.5.1-3 | R2 | ORIGINAL and TRANSLATION | Oldfather, Loeb. [Greek, grc4](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0060/tlg001/tlg0060.tlg001.perseus-grc4.xml), [English](https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0084:book=14:chapter=5) | W9 Late compilers |
| SOC-S42 | Cicero, *De fato* 10 | R2; carrier for the Zopyrus story | ORIGINAL (Latin) | [The Latin Library](https://www.thelatinlibrary.com/cicero/fato.shtml) | W9 Late compilers |
| SOC-S43 | Aristoxenus, *Life of Socrates*, frr. 25-31 Müller | R2; names his father Spintharus as informant | VIA Plutarch, Synesius, Diogenes Laertius, and Porphyry in Cyril and Theodoret, in Müller's Latin and Greek | Müller, *Fragmenta Historicorum Graecorum* II. [archive.org text](https://archive.org/download/fragmentahistori02mueluoft/fragmentahistori02mueluoft_djvu.txt) | W10 Aristoxenus |
| SOC-S68 | Libanius, *Declamation* 1, *Apology of Socrates* (17, 57-59, 72, 164-166, 182) | R2; a school exercise of the fourth century CE | ORIGINAL | Foerster 1909. [Greek](https://raw.githubusercontent.com/OpenGreekAndLatin/First1KGreek/7d1ceb0a8849a07f79705836bd573917432bd173/data/tlg2200/tlg00501/tlg2200.tlg00501.opp-grc1.xml) | W9 Late compilers |
| SOC-S69 | Cicero, *Tusculan Disputations* 4.80 | R2; carrier for the Zopyrus story | ORIGINAL (Latin) | Pohlenz 1918. [Latin](https://raw.githubusercontent.com/PerseusDL/canonical-latinLit/b90cd90b1721c76bbf692540a9d006a2373c1e8a/data/phi0474/phi049/phi0474.phi049.perseus-lat2.xml) | W9 Late compilers |
| SOC-S71 | Seneca, *De beneficiis* 5.6 | R2; reports a tradition without naming its source | ORIGINAL (Latin) and TRANSLATION | Latin from a site that does not name its edition; Stewart 1887. [Latin](https://la.wikisource.org/wiki/De_beneficiis/Liber_V), [English](https://en.wikisource.org/wiki/On_Benefits/Book_V) | W9 Late compilers |
| SOC-S72 | Aelius Aristides, *To Plato: In Defence of Oratory*, speaking for himself (marked page 56) | R2 | ORIGINAL | Dindorf 1829, vol. 2. Same file as SOC-S37: [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0284/tlg045/tlg0284.tlg045.perseus-grc2.xml) | W9 Late compilers |
| SOC-S73 | Dio Chrysostom, *Orations* 13.30 and 43.8 | R2; names no source | ORIGINAL and TRANSLATION | von Arnim 1893; Cohoon, Loeb 1939; Crosby, Loeb 1946. [Greek, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0612/tlg001/tlg0612.tlg001.perseus-grc2.xml), [English of 13](http://penelope.uchicago.edu/Thayer/E/Roman/Texts/Dio_Chrysostom/Discourses/13*.html), [English of 43](http://penelope.uchicago.edu/Thayer/E/Roman/Texts/Dio_Chrysostom/Discourses/43*.html) | W9 Late compilers |
| SOC-S74 | Epictetus, *Discourses* 4.1.160, and fragment 11, from Arrian's hortatory talks | R2; names no source | ORIGINAL | Schenkl, Teubner 1916. [Greek of the *Discourses*, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0557/tlg001/tlg0557.tlg001.perseus-grc2.xml), [Greek of the fragment, grc2](https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/7d430e754771db61a4ae6dc3e79965bf937623e9/data/tlg0557/tlg003/tlg0557.tlg003.perseus-grc2.xml) | W9 Late compilers |

*Aeschines of Sphettus* was a companion of Socrates. A few sentences of his *Alcibiades* are quoted by the orator Aristides about five centuries later, in a polemic against Plato. The quotations are presented as exact. *Antisthenes* survives here in one line carried by Athenaeus.

*Aristoxenus* wrote a hostile life in the late fourth century and named his father Spintharus, who by his account had met Socrates, as informant. Diogenes, Plutarch, Porphyry and Christian writers pass on scraps. The hostility is plain. So is his value: apart from comedy, he is almost the only source for the man's character that did not come through admirers.

*Diogenes Laertius* compiled his *Lives* some six centuries after the trial. He names many earlier authors, and his worth is that of the author named. He is used for the text of the indictment, which he takes from Favorinus, for Demetrius of Byzantium, Idomeneus and Aristoxenus, and as evidence of how the legend grew. Unsourced sayings are not used for conduct.

*Diodorus* alone tells that Socrates tried to stop the arrest of Theramenes. *Plutarch*, *Athenaeus* and *Cicero* carry the stories about Myrto, the doubts about the campaigns, and the tale of the physiognomist Zopyrus. Cicero tells that tale twice. In *De fato* 10 Alcibiades laughs at the reading of faults in Socrates's face. In the *Tusculans* 4.80 Socrates answers that the faults were born in him and that reason cast them out. *Libanius* wrote a defence of Socrates as a rhetorical exercise about 750 years after the trial, and it is evidence for the legend only. *Seneca*, in the first century CE, *Dio Chrysostom* and *Epictetus*, a generation or two later, *Aristides*, in the second, and *Libanius*, in the fourth, say that King Archelaus invited Socrates. Seneca introduces the reply with "traditur" ("is reported"), and none names a source.

### 4.7 Modern scholarship

| ID | Work | Class | Access | Edition, translation and link | Family |
| --- | --- | --- | --- | --- | --- |
| SOC-S44 | Debra Nails and S. Sara Monoson, "Socrates", *Stanford Encyclopedia of Philosophy* (2005, rev. 26 May 2022) | SC for interpretation, RF otherwise | ORIGINAL (web text) | [SEP](https://plato.stanford.edu/entries/socrates/) | Modern scholarship |
| SOC-S45 | Louis-André Dorion, "The Rise and Fall of the Socratic Problem", in Morrison (ed.), *Cambridge Companion to Socrates* (2011), pp. 1-18 read | SC | ORIGINAL | [open repository copy](http://repository.edulll.gr/edulll/bitstream/10795/1977/2/1977_theriseandthefalofthesocraticproblem.pdf) | Modern scholarship |
| SOC-S46 | Louis-André Dorion, "Did Socrates intend to commit suicide?", *Araucaria* 26/57 (2024), 183-202; pp. 183-190 read | SC | ORIGINAL | [doi](https://doi.org/10.12795/araucaria.2024.i57.09) | Modern scholarship |
| SOC-S47 | Sanders, "Plato, Xenophon, and Socrates' Inner Circle", *Classical Quarterly* (2025), shorter note | SC | ORIGINAL | [doi](https://doi.org/10.1017/S0009838825100943) | Modern scholarship |
| SOC-S48 | Viidebaum, "Isocrates on Socrates", ch. 4 of *Creating the Ancient Rhetorical Tradition* (2021); pp. 92-102 read | SC | ORIGINAL | [doi](https://doi.org/10.1017/9781108873956.006) | Modern scholarship |
| SOC-S49 | Aggelos Kapellos, "Xenophon and Lysias on the Arginousai Trial", *Erga-Logoi* 7.2 (2019), 19-44; pp. 28-36 read in part | SC | ORIGINAL | [journal PDF](https://www.ledonline.it/index.php/Erga-Logoi/article/download/1660/1247) | Modern scholarship |
| SOC-S50 | Gera, "Porters, Paidagogoi, Jailers, and Attendants: Some Slaves in Plato", *Scripta Classica Israelica* 15 (1996), 90-101 | SC | ORIGINAL | [journal PDF](https://scriptaclassica.org/index.php/sci/article/download/4319/3813) | Modern scholarship |
| SOC-S51 | Boris Hogenmüller, "The influence of Plato's *Crito* and *Phaedo* on Xenophon's *Apology of Socrates*", *Kentron* 31 (2015), 127-138; read in part | SC | ORIGINAL | [doi](https://doi.org/10.4000/kentron.347) | Modern scholarship |
| SOC-S52 | Guimarães, Pio and Cornelli, "'Of Course, You Know Her!' (Pl. Phd. 60a)", SciELO preprint 8904 (2024); pp. 1-3 and 11-13 read | SC | ORIGINAL | [doi](https://doi.org/10.1590/SciELOPreprints.8904) | Modern scholarship |
| SOC-S53 | Pierre Brulé, review of Robin Waterfield, *Why Socrates Died* (2009) | SC | ABSTRACT for Waterfield | [BMCR 2009.10.30](https://bmcr.brynmawr.edu/2009/2009.10.30/) | Modern scholarship |
| SOC-S54 | Martin Cropp, review of M. H. Hansen, *The Trial of Sokrates from the Athenian Point of View* (1995) | SC | ABSTRACT for Hansen | [BMCR 1997.02.29](https://bmcr.brynmawr.edu/1997/1997.02.29/) | Modern scholarship |
| SOC-S55 | Gail Rickert, review of Gregory Vlastos, *Socrates, Ironist and Moral Philosopher* (1991) | SC | ABSTRACT for Vlastos | [BMCR 1992.03.20](https://bmcr.brynmawr.edu/1992/1992.03.20/) | Modern scholarship |
| SOC-S56 | David M. Johnson, review of Morrison (ed.), *Cambridge Companion to Socrates* | SC | ABSTRACT for Ober, Griswold, Konstan and other contributors | [BMCR 2011.07.13](https://bmcr.brynmawr.edu/2011/2011.07.13/) | Modern scholarship |
| SOC-S57 | Michael C. Stokes, review of Gabriel Danzig, *Apologizing for Socrates* (2010) | SC | ABSTRACT for Danzig | [BMCR 2011.03.77](https://bmcr.brynmawr.edu/2011/2011.03.77/) | Modern scholarship |
| SOC-S58 | Carol Poster, review of John Beversluis, *Cross-Examining Socrates* (2000) | SC | ABSTRACT for Beversluis | [BMCR 2001.02.22](https://bmcr.brynmawr.edu/2001/2001.02.22/) | Modern scholarship |
| SOC-S59 | Gabriel Danzig, review of Bandini and Dorion (eds.), Xénophon, *Mémorables* I (Budé, 2000) | SC | ABSTRACT for Dorion's introduction | [BMCR 2005.05.30](https://bmcr.brynmawr.edu/2005/2005.05.30/) | Modern scholarship |
| SOC-S60 | David Mirhady, review of Niall Livingstone, *A Commentary on Isocrates' Busiris* (2001) | SC | ABSTRACT for Livingstone | [BMCR 2004.09.37](https://bmcr.brynmawr.edu/2004/2004.09.37/) | Modern scholarship |
| SOC-S61 | Ambury, "Socrates", *Internet Encyclopedia of Philosophy* | RF | ORIGINAL (web text) | [IEP](https://iep.utm.edu/socrates/) | Modern scholarship |
| SOC-S62 | Jakub Filonik, "Athenian Impiety Trials: A Reappraisal", *Dike* 16 (2013), 11-96; pp. 54-58 read | SC | ORIGINAL | Journal reference. Published open access by the journal at [riviste.unimi.it](https://riviste.unimi.it/index.php/Dike); no DOI was found | Modern scholarship |
| SOC-S75 | W. J. M. Starkie, *The Clouds of Aristophanes* (London: Macmillan, 1911); apparatus and notes on 177-179, 497-500, 717-719, 804-812, 856-859, 876, 886-888, 1103-1112 and 1497-1499 read (pp. 48-49, 124-125, 168-169, 183-185, 192, 197, 200, 242-244, 310, 320-322) | SC | ORIGINAL | [archive.org](https://archive.org/details/cloudsofaristoph00aris_0) | Modern scholarship |
| SOC-S76 | Mogens Herman Hansen, *The Trial of Sokrates from the Athenian Point of View*, Historisk-filosofiske Meddelelser 71 (Copenhagen: Royal Danish Academy of Sciences and Letters, 1995); pp. 2-34 read | SC | ORIGINAL | [publisher](https://publ.royalacademy.dk/books/203/1328) | Modern scholarship |

The books and chapters of Vlastos, Kahn, Waterfield, Ober, Griswold, Beversluis, Danzig and Livingstone were **not** read directly. Their positions are given only as a named reviewer, or Dorion, reports them. Hansen's study was found open only on 1 January 2027, when the last corrections were judged. The dossier still cites the review by Cropp (SOC-S54) for most of it, and the study itself (SOC-S76) for Socrates's loyalty to the constitution. These corrections were compared with the study.

## 5. Witness families

Families share a source. Parties share a side. Both are needed here, because three of the families are one party.

| Family | Members | Depends on | Party |
| --- | --- | --- | --- |
| W1 Plato | SOC-S01-SOC-S14, SOC-S66, SOC-S67, SOC-S70 | Own memory of the trial; otherwise unknown | Devoted companions |
| W2 Xenophon | SOC-S15-SOC-S20 | Own memory before 401; Hermogenes; probably Plato's works | Devoted companions |
| W3 Comedy | SOC-S21-SOC-S24 | Common knowledge in the city | Mockers |
| W4 Aristotle | SOC-S25-SOC-S31 | Largely Plato; perhaps talk in the Academy | The Academy. No quarrel with Socrates, and taught by one of the devoted |
| W5 Court speeches | SOC-S32, SOC-S33, SOC-S35, SOC-S63, SOC-S65 | Public memory | Speakers with cases of their own, not about Socrates's thought |
| W6 Polycrates and replies | SOC-S34, perhaps the accuser in SOC-S15 1.2 | The debate after 399 | Accusers, seen through their opponents |
| W7 Thucydides | SOC-S36 | Own inquiry | None. Silent on Socrates |
| W8 Other Socratics | SOC-S37, Antisthenes in SOC-S40 | Own acquaintance; also rivals and readers of one another | Devoted companions |
| W9 Late compilers | SOC-S38-SOC-S42, SOC-S68, SOC-S69, SOC-S71-SOC-S74 | Everything above and lost works | That of the author whom each repeats |
| W10 Aristoxenus | SOC-S43, SOC-S38 2.19-20 | Spintharus | Hostile biographer |
| W11 Constitutional history | SOC-S64 | Athenian chronicles | None. Silent on Socrates |

W1, W2 and W8 are three families and one party. An act or trait attested only by them is well supported at best, however many of them report it and whatever kind of book they report it in. The *Hellenica* is a history, and its author is the Xenophon of the *Memorabilia*. A point is called certain only where the devoted and at least one other party agree, or where a text proves its own content.

Four things about the man pass that test: his trial and execution, his poverty, his association with Critias and Alcibiades, and the public knowledge that he had been put to death for something connected with his talk or his pupils. His talking comes close, since comedy and friends both know it. That he talked in public is told by friends.

## 6. How independent are the convergent episodes?

An event and his part in it must be asked about separately.

| Episode | Who reports it | Independence | Judgement |
| --- | --- | --- | --- |
| Trial and execution, 399 | W1, W2, W5, W9 | Several families and more than one party, one hostile | Certain (SOC-C001) |
| Poverty | Comedy and friends; Demetrius of Phalerum denies it | Independent and opposed in outlook | Certain (SOC-C014) |
| Association with Critias and Alcibiades | The accuser, a court orator, friends | More than one party | Certain. What it amounted to is disputed (SOC-C017, SOC-C018) |
| Condemnation of the generals, 406 | *Hellenica*, Plato, *Constitution of the Athenians* | One witness outside the circle | The event is certain in outline; the numbers are not (SOC-C005) |
| His refusal at that trial | Plato; Xenophon three times, once in the *Hellenica* | One party. The outside witness does not mention him | Well supported. The accounts differ on his office, his act and the number of generals (SOC-C004) |
| Leon's death | Andocides, Xenophon's *Hellenica*, Plato | More than one party | Certain (SOC-C006) |
| His refusal to arrest Leon | Plato, Xenophon, *Letter* 7 | One party. Andocides and the *Hellenica* mention Leon without Socrates | Well supported (SOC-C007) |
| Proud manner of the defence | Plato, Xenophon, and by Xenophon's report all who wrote on it | One party. Both writers explain it, and Xenophon is embarrassed by it | Well supported. The reason is unknown (SOC-C073, SOC-C023) |
| Asking without stating his own answer | Plato and Xenophon in similar words but with different reasons, Aristotle; Aeschines of Sphettus on having no subject to teach | One party, perhaps one source, with Aristotle probably dependent | Well supported as a reputation. Xenophon denies it, and the reason is disputed (SOC-C075) |
| Military service | Plato; Antisthenes on one battle; Xenophon in general terms only | One party. Xenophon never names the battles for him | Service well supported; places unequally (SOC-C012); the rescue and the prize contested (SOC-C013) |
| Refusal to escape | Plato and Xenophon; Idomeneus on who urged it | Xenophon may depend on Plato | Well supported as an outcome; reasons not recoverable (SOC-C021) |
| Penalty proposed at the trial | Plato and Xenophon | They contradict each other | Contested (SOC-C022) |
| Refusal of Archelaus | Aristotle; later Seneca, Dio Chrysostom, Epictetus, Aristides, Diogenes and Libanius | No early companion mentions it in the texts read. The *Archelaus* of Antisthenes is lost | Weak (SOC-C068) |
| Ban on talking with the young | Xenophon alone | None | Weak (SOC-C010) |
| Rebuke of Critias | Xenophon alone | None | Weak (SOC-C076) |
| Attempt to save Theramenes | Diodorus alone | None, and Xenophon is silent where he had reason to speak | Weak (SOC-C011) |

## 7. Language limits

Greek passages that carry an argument were read in the editions listed, with a published translation beside them. The Latin of Cicero and Seneca and Müller's Latin and Greek for Aristoxenus were read directly. The *Sophistical Refutations* was read in English only. For parts of Diogenes Laertius and Athenaeus the translation carried the reading. Readings of the Greek are those of the analyst. They are not verified philology, and no apparatus criticus or commentary was available, except Starkie's for a few passages of the *Clouds* (SOC-S75). Renderings marked "study's rendering" have not been checked by a specialist.

Four words need care.

- *Eironeia* (εἰρωνεία) in *Republic* 337a is an accusation of dissembling. "Irony" suggests an openly shared joke, which is a later sense.
- *Adikein* and *kakōs poiein* (ἀδικεῖν, κακῶς ποιεῖν) at *Crito* 49c are treated by Socrates as the same thing. English "do wrong" and "harm" are not. The claim that no one may be harmed depends on this equation, which the text states.
- *Ophelimos* (ὠφέλιμος), "useful" or "beneficial", covers moral benefit in Xenophon. "Useful" alone makes *Memorabilia* 1.2.51-55 and 2.7 sound colder than the Greek must.
- *Nomizein* (νομίζειν) in the indictment may mean to believe in the gods or to honour them by custom. The claim about the charge survives either sense.

## 8. What was sought, and what is missing

**Refused or unavailable.** These hosts did not serve the item asked for, and nothing was done to get round them:

- chs.harvard.edu timed out;
- 403 responses: princeton.edu and ssrn.com (Ober's working paper), pdxscholar (Kelly), philpapers.org (Anderson, "Socrates as Hoplite"), assets.cambridge.org (excerpt of Kahn), thebritishacademy.ac.uk (Vlastos), cairn.info (Stone), orb.binghamton.edu (Havelock), nrs.harvard.edu (Lanni);
- royalacademy.dk (Hansen's monograph) returned 404; the publication site of the same academy has it (SOC-S76);
- degruyter.com (Bremmer), Project MUSE (Lesher), phil.muni.cz (Kalaš), helvia.uco.es (Pentassuglio) and rhm.uni-koeln.de (Beghini on *Letter* 7) did not return a readable text;
- penelope.uchicago.edu could not be read because its certificate did not verify, and the check was not bypassed. Dio's thirteenth and forty-third orations were later read there over plain http (SOC-S73).

The journal *Dike* (riviste.unimi.it) first returned 429 to the research lane. The audit was able to download Filonik's article, and pp. 54-58 were then read. The article's own page later answered with a check for automated visitors, which was not bypassed.

A scan of Vlastos's 1991 book on archive.org was left alone because it is a recent work under copyright with no sign of permission.

**Lost.** The speeches delivered in 399; Polycrates's pamphlet; nearly all of Aeschines of Sphettus, Antisthenes and Phaedo; the comedies of Ameipsias and Eupolis that made fun of Socrates; and Aristoxenus's *Life*.

**Never made, or never kept.** No statement survives from Xanthippe, from Myrto if she existed, from any of the three sons, from an enslaved person in his house or his friends' houses, from Leon's family about Socrates (Andocides 1.94 mentions his sons only to say that they have no remedy), or from any person he refuted who wrote in his own name. Every such person is known only through a writer who had a use for them. This is the largest gap in the evidence for conduct.

**Silence.** No source read shows Socrates commenting on the justice of the campaigns in which he fought. Reviewing Vlastos, Rickert asks why the divine sign did not hold him back (SOC-S55). The record would not necessarily have kept such a comment. The point is untested and is not turned into a finding.

## 9. Leads not opened

These are bibliographical pointers. They support nothing in this dossier.

- Primary: P.Oxy. 1608 and the collected fragments of Aeschines of Sphettus; Giannantoni's *Socratis et Socraticorum Reliquiae*; Libanius's *Apology of Socrates* beyond the sections read (17, 57-59, 72, 164-166, 182); pseudo-Plato, *Axiochus*; Ameipsias beyond the lines in Diogenes 2.28.
- Modern: Vlastos (1991); Kahn (1996); Brickhouse and Smith on the trial; Burnyeat on impiety; Nails, *The People of Plato* (2002); Waterfield (2009); Danzig (2010, 2014); Johnson on Xenophon's Socratic works (2021); Ober's and Griswold's chapters in the *Cambridge Companion*; Dover's edition of the *Clouds*; work on the homicide case in the *Euthyphro*; Wallace (2013), whom Filonik cites on the failure to help Leon; Beghini on *Letter* 7.

A specialist would open first the fragments of Aeschines of Sphettus and Antisthenes, because they are the best control on Plato and Xenophon, and then a commentary on *Memorabilia* 1.2.

## 10. Limits of this basis

The author of this file knew Socrates's reputation in advance, and so did every scholar cited. Plato's writing is so good that it tends to become the measure of the others. Two safeguards were used: each portrait was described before being compared, and the evidence that friends conceded or that enemies supplied was listed on purpose. The independent audit found one speaker wrongly identified and several passages left out in both directions, and these have been corrected. Auditor, researcher and synthesist are contexts of one model family. No outside specialist has reviewed the result.
