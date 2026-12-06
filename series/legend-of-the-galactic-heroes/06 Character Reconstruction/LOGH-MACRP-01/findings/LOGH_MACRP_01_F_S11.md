---
title: "LOGH MACRP-01 frozen finding record — S11 Japanese linguistic behavior: Imperial, Goldenbaum and third-force speakers"
artifact_id: "LOGH-MACRP-01-F-S11"
artifact_type: macrp_targeted_evidence_record
macrp_record_role: frozen_specialist_finding
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "independent specialist S11 — workstream 6 (linguistic behavior), verbal side of workstream 7 (humor), adverse evidence (12)"
---

# 1. Assignment and boundary as understood

**Role.** I am independent specialist S11. My remit is the Japanese linguistic behavior of Imperial, Goldenbaum and third-force speakers. Specifically:

- self-reference;
- address and naming;
- politeness level;
- characteristic structures;
- relationship-specific and emotion-conditioned register shifts;
- verbal humor.

I also report adverse evidence. For each subject the record gives a register matrix and evidence-backed "would sound wrong if" constraints (§4.1, §4.2).

**Subjects**

- Reinhard, in all states including the Müsel gaiden.
- Kircheis, Annerose, Hilda, Mittermeyer, Reuenthal, Oberstein.
- Müller, Bittenfeld, Mecklinger, Wahlen, Lutz, Kessler, Fahrenheit, Merkatz.
- Count Mariendorf, Rubinsky, Kesselring, Boltik, Lang, Lennenkamp, Kempf, Braunschweig, Benemünde, Dominique.
- Other figures with enough speech. Out-of-scope figures get lead notes only.

**Questions to settle**

1. Reinhard's self-reference by addressee and period.
2. Reinhard's address to Kircheis, Annerose, Hilda, the admirals, Oberstein, Yang and enemies.
3. Kircheis's address to Reinhard.
4. Hilda's register to Reinhard as adviser, secretary and empress.
5. Mittermeyer–Reuenthal, private versus public.
6. Oberstein: constancy or variation.
7. Rubinsky and Kesselring, private versus negotiation.

**Source boundary**

- Admitted: M01–M10 and G01–G05 from the working-plane Japanese text in `logh_text/`.
- I never opened the CAST or INTERVIEW files. My scripts exclude them.
- I used the concordance only as a retrieval aid. I found it wrong often enough that nothing here rests on it; §6.4 lists the traps.
- No adaptations, translations, web or repository material.
- I wrote §§1–7 before opening any baseline document. The marker is at §8.

**Chronology relied on, and how I established it from the text**

- **G01 and G03 are pre-M01.** Reinhard is still "Müsel", addressed as ミューゼル准将 at G03-C02 §Ⅱ L169.
- **G05-GOLDEN** contains the childhood first meeting (§0 L335). It also has a later early-officer episode with an assassin sent on Benemünde's behalf (§0 L881–899).
- **G05-SILVER** is the pair's first campaign (§0 L385).
- **G05-MORNING** is set two years after cadet school (§Ⅲ L213).
- **G05-DISHONOR** comes just after Reinhard inherits the Lohengramm title (§0 L19). That places it before M01-C01, where he is already Count Lohengramm.
- **Reinhard is emperor by M06-C01.** M06-C01 §Ⅲ L263 places the Kümmel incident 14 days after accession.
- **The wedding is M10-C01 §Ⅲ.**

**Text-specific caveats**

- **Ruby glosses are stripped** from the working text: there are 2,978 empty `()` markers, as in 卿(), 皇帝(), 皇妃() and 伯爵令嬢(). Any special reading given in ruby is therefore unrecoverable, and I analyse written forms only.
- **Two exceptions** are visible in the running text. The narrator spells out the 〝マイン・カイザー〟 reading at M07-C09 §Ⅱ L131. フロイライン appears in katakana 99 times, from M04-C01 §Ⅰ L187.
- **Counts are distributions.** I report them as approximate, after deduplication by reading.
- **No claim here concerns performed voice.** Where the narrator reports how something sounded, such as the later testimony on Reuenthal's pronunciation of マイン・カイザー (M07-C09 §Ⅱ L131), I note it as narrator hearsay only.

# 2. Queries and inspection log

## 2.1 Query families

All queries were deterministic regex retrieval over `logh_text/`. A small local script returned key-word-in-context (KWIC) lines and section-aware windows.

- **Q1 First-person forms.** おれ(たち), 私(ども), 小官, わたくし, わたし, 自分, ぼく, わし, 吾々/我々/われわれ, 予, 余, 臣. Every hit was checked by reading, because わし also matches inside くわしく and 予 inside compounds.
- **Q2 Address forms.** 卿(ら), 貴官, お前/おまえ, きさま, あなた, きみ, 閣下, 陛下, わが皇帝, 殿下, 提督, 元帥, フロイライン, どの, さま, さん.
- **Q3 Pronominal 予.** `(?<![一-龥])予(?=[はがのにをもとへ、。！？…」]|自身|一人|ひとり)`. 220 dialogue hits. None is Reinhard's before M06; the only pre-M06 users are Friedrich IV in G01 and G03.
- **Q4 余 as a pronoun.** 5 hits: Friedrich IV in M01-C06 ×3 and Rudolf in M01-PRO ×2.
- **Q5 Name and vocative queries.** フロイライン and 伯爵令嬢 (104 lines); ラインハルトさま (24 lines in the main series); 姉上 and 姉さん (about 61); ジーク (about 30); 疾風ウォルフ, ウォルフガング, オスカー and ウォルフ in dialogue (4, 14 and 22 lines); 卿 within three lines of キルヒアイス before M03 (29 lines); third-person キルヒアイス in Reinhard's dialogue (19 lines).
- **Q6 Speaker surveys.** These listed dialogue lines whose neighbouring narration (1–2 non-blank lines) names the subject. Every listing was then read for real speaker and addressee. Approximate lines listed:

  | Subject | Lines listed (approx.) |
  |---|---|
  | Kircheis | 127 |
  | Hilda | 129 |
  | Mittermeyer | 126 |
  | Reuenthal | 110 |
  | Bittenfeld | 110 |
  | Merkatz | 114 |
  | Müller | 95 |
  | Kesselring | 84 |
  | Lennenkamp | 59 |
  | Lang | 47 |
  | Kempf | 42 |
  | Boltik | 30 |
  | Dominique | 30 |
  | Braunschweig | 28 |
  | Fahrenheit | 27 |
  | Benemünde | 17 |
  | Rubinsky | 132 |
  | Wahlen, Lutz, Kessler and Mecklinger, combined | about 170 |

- **Q7 Counterexample queries.**
  - おれ or 小官 near Oberstein: 10 hits, none his.
  - 卿 from Reinhard to Kircheis: none.
  - Given names between Mittermeyer and Reuenthal: none as a vocative.
  - Hilda's sentence-final わ in M06–M10: 13 lines, classified in O028.
  - わし in Merkatz's speech after M02.
  - おれ in Rubinsky's speech.
- **Q8 Humor lexicon in narration lines naming the subject.** The pattern was 冗談|ユーモア|諧謔|軽口|からか|揶揄|皮肉. Hits by subject:

  | Subject | Hits | Read |
  |---|---|---|
  | Reinhard | 66 | partly |
  | Oberstein | 19 | all |
  | Müller | 8 | all |
  | Wahlen | 5 | all |
  | Hilda | 4 | — |
  | Lutz | 1 | — |

## 2.2 Approximate inspection per volume

The figures are KWIC lines or windows read in context, reconstructed from my query log.

| Volume | ≈ windows/lines | Main targets |
|---|---|---|
| M01 | 75 | Reinhard 私/卿; childhood flashback (C01 §Ⅱ); Kircheis 閣下/ラインハルトさま (C09 §Ⅱ); Oberstein's first audience (C06 §Ⅱ); Rubinsky/Boltik (C03 §Ⅰ, C07 §Ⅰ, C10 §Ⅲ); Friedrich IV 余 (C06 §Ⅲ) |
| M02 | 85 | Hilda's first audience (C02 §Ⅳ); Kircheis youth (C02 §Ⅱ), rupture (C08 §Ⅰ) and death (C09 §Ⅰ); card game (C08 §Ⅱ); Merkatz–Schneider (C02 §Ⅵ, C08 §Ⅳ); Braunschweig (C02 §Ⅵ, C04, C06); Oberstein's あなた (C09 §Ⅲ) |
| M03 | 60 | Reinhard soliloquies; 伯爵令嬢 (C04 §Ⅲ); drinking (C02 §Ⅳ, C09 §Ⅳ); Oberstein's dog (C02 §Ⅴ); Kesselring with Remscheid, Henslow and Schumacher (C03 §Ⅳ, C04 §Ⅰ, C07 §Ⅵ); Rubinsky–Kesselring (C09 §Ⅱ); Kempf (C04 §Ⅳ, C07 §Ⅳ, C08 §Ⅴ); Müller's apology (C09 §Ⅲ) |
| M04 | 65 | Hilda/Annerose (C01 §Ⅰ–Ⅱ); first フロイライン; black beer (C06 §Ⅰ); Boltik (C01 §Ⅲ, C02 §Ⅰ); Lang–Oberstein (C06 §Ⅳ); Kesselring with Julian and Degsby (C07 §Ⅳ–Ⅴ) and the revolt (C09 §Ⅱ); Merkatz with Murai and Schneider (C04 §Ⅴ) |
| M05 | 65 | Reinhard's dream (C05 §Ⅳ); Emil; Yang audience (C10 §Ⅱ); Reuenthal–Lennenkamp (C02 §Ⅲ); Mittermeyer–Hilda (C09); Rubinsky–Dominique (C03 §Ⅳ); Bittenfeld/Turneisen (C06 §Ⅳ) |
| M06 | 55 | Onset of 予, Mariendorf, Kümmel (C01); Oberstein–Ferner (C05 §Ⅰ); Lennenkamp (C02 §Ⅱ, C05 §Ⅱ, C07 §Ⅲ); Wahlen and the assassin (C06 §Ⅱ); Emil jokes (C08 §Ⅲ); Lang (C08 §Ⅱ) |
| M07 | 55 | Reuenthal audience (C09 §Ⅱ); Bittenfeld's contrition and the keigo remark (C07 §Ⅱ); Hilda as secretary (C03, C06, C07, C09 §Ⅴ); Kessler–Mecklinger (C09 §Ⅳ); Streit and Lutz (C05 §Ⅱ); Rubinsky–Dominique (C09 §Ⅵ) |
| M08 | 45 | The おれ remark (C05 §Ⅰ); Fahrenheit (C03); Lang–Rubinsky and Lutz's marriage (C08 §Ⅰ); Wahlen/Lutz (C01 §Ⅱ); Bittenfeld's rebuke (C01 §Ⅲ); Merkatz わし (C06 §Ⅵ) |
| M09 | 60 | Proposal and Mariendorf (C02 §Ⅳ, C09 §Ⅴ); Mittermeyer–Lang–Kessler (C06 §Ⅱ); Wahlen's arm (C07 §Ⅴ); Reuenthal's death (C08 §Ⅴ); Ferner (C04 §Ⅴ, C09 §Ⅲ); Lutz's request (C04 §Ⅲ); Hilda–father |
| M10 | 60 | Renaming and wedding (C01 §Ⅱ–Ⅴ); Oberstein–Bittenfeld (C03 §Ⅳ); Bittenfeld detained (C04 §Ⅱ); Kessler–Marika (C06); Mecklinger and the doctor (C07 §Ⅳ); Wahlen–Julian (C09 §Ⅲ); deathbed (C10 §Ⅱ–Ⅳ); Rubinsky's おれ (C03 §Ⅲ) |
| G01 | 30 | Reinhard to superiors (C01 §Ⅰ, C05 §Ⅱ); Annerose (C03, C05, C06); Friedrich IV 予 (C06); Benemünde (C05 §Ⅳ, C06); Mittermeyer's oath (C04 §Ⅳ) |
| G03 | 35 | Kircheis with family and peers (C05); Lüneburg quarrel and Kessler (C06 §Ⅲ); the cake (C05 §Ⅴ); Grimmelshausen (C05 §Ⅰ); Friedrich IV (C06 §Ⅰ) |
| G05 | 30 | GOLDEN, SILVER, MORNING, DISHONOR: anchors and Reinhard–Kircheis exchanges |
| G02, G04 | 0 | Only incidental hits in global counts; Yang/Julian-centred, outside my subjects |

**Contiguous scene windows read in full.** No whole chapter was read; each of these is a single short scene.

- M01-C09 §Ⅱ L365–459: the 閣下 scene.
- M02-C08 §Ⅰ L49–127: the rupture.
- M04-C01 §Ⅱ L277–345: Annerose–Hilda.
- M04-C06 §Ⅰ L39–87: black beer.
- M04-C09 §Ⅱ L107–199: Kesselring's revolt.
- M05-C10 §Ⅱ L53–211: Yang audience, read in parts.
- M07-C09 §Ⅱ L81–159: Reuenthal audience.
- M08-C08 §Ⅰ L85–147: Lang–Rubinsky.
- M10-C01 §Ⅱ L101–141: renaming.
- G03-C06 §Ⅲ L241–295: Lüneburg.
- M09-C06 §Ⅱ L151–273: Mittermeyer–Lang–Kessler, read in parts.

# 3. Observations

**Compact field labels**

- ST: subject@state.
- LOC: locator.
- SC: source class.
- S→A (aud.): speaker → addressee (audience).
- MODE: focalizer/narrator mode.
- SIT/OPP: situation / opportunity.
- C: conduct and expression.
- INT: interior evidence.
- I: interpretation, with epistemic status. All interpretations are `analyst_exposure: POST_REVEAL` unless stated.
- ALT: alternatives.
- REL: related observations.
- T+/T−: transfer supported / unsupported.
- CONF: confidence.
- LIM: limitations.

The evidence route is given in brackets.

## 3.1 Reinhard

**S11-O001: childhood naming choice**

- **ST** Reinhard@childhood (pre-M01).
- **LOC** M01-C01 §Ⅱ L235–263, a flashback; G05-GOLDEN §0 L335, L363.
- **SC** Main fiction (flashback); gaiden.
- **S→A** Reinhard → Kircheis, at their first meeting. Annerose is present at L243.
- **MODE** Direct dialogue.
- **SIT/OPP** Ordinary and domestic; a first naming choice, so a real opportunity.
- **C**
  - Uses ぼく + きみ, and 姉さん/父さん for family (M01-C01 §Ⅱ L249; G05-GOLDEN §0 L363).
  - Calls Kircheis's given name vulgar (「ジークフリードなんて、俗な名だ」, L235) and announces he will use the surname (L239) [DS].
  - Annerose uses the short form ジーク (L243).
- **I**
  - DIRECT_OBSERVATION: surname address is a declared, reasoned choice.
  - ANALYTICAL_INFERENCE: his invariant surname-only address in every later state continues it.
- **REL** O003, O019, O025.
- **T+** Surname-only address to Kircheis throughout.
- **T−** ぼく in any adult state (none found).
- **CONF** HIGH.
- **LIM** The childhood speech is narrated retrospectively.

**S11-O002: pre-M01 deference upward as performance**

- **ST** Reinhard@G01, G05 (pre-M01).
- **LOC** G01-C01 §Ⅰ L107; G01-C05 §Ⅱ L137; G05-SILVER §0 L127.
- **SC** Gaiden.
- **S→A** Reinhard → the fleet commander in council (G01-C01), the War Minister (G01-C05) and a superior inquiry (G05-SILVER).
- **MODE** Direct dialogue plus narrator commentary.
- **SIT/OPP** On duty, as the junior.
- **C**
  - 私 with humble forms, for example ございません, おりました, and the self-deprecating 「私ごとき弱輩」 (G01-C01 §Ⅰ L107).
  - One sarcastic 小官, hedged with "いちおうは" (G01-C05 §Ⅱ L137) [DS].
- **INT/OS** The narrator says he feigned mediocrity, made up for lacking sincerity with deference, and sold courtesy when needed while holding it contemptible (「礼儀作法は必要に応じて売った」, the narration after L107) [NI/OS].
- **I**
  - SOURCE_ATTRIBUTED: his humble register upward is instrumental.
  - ANALYTICAL_INFERENCE: his upward keigo is no evidence of an attitude of deference.
- **ALT** Ordinary military etiquette. This is compatible, not exclusive.
- **REL** O015 (polite irony to a socially superior culprit).
- **T+** Humble register upward while he lacks power.
- **T−** Humble register after M01, when almost no interlocutor outranks him.
- **CONF** HIGH.
- **LIM** Few superior-facing scenes.

**S11-O003: おれ + お前 with the living Kircheis**

- **ST** Reinhard@G01–M02.
- **LOC**
  - Main series: M01-C01 §Ⅱ L281; M01-C03 §Ⅱ (answering at L357: 「おれたちは家族だぞ」); M01-C09 §Ⅱ L435–455; M02-C08 §Ⅰ L97–127; M02-C09 §Ⅰ L159.
  - Gaiden: G01-C01 §Ⅱ L259; G05-DISHONOR §0 L19, L33, L743; G05-SILVER §0 L235.
- **S→A** Reinhard → Kircheis, alone or as the only intimate present.
- **MODE** Direct dialogue.
- **SIT/OPP** Off duty, or a private aside on duty. Repeated opportunity.
- **C**
  - おれ + お前, written おまえ in G05, with plain forms.
  - At the M02 crisis the pair carries reproach: 「お前はいったい、おれのなんだ？」 (M02-C08 §Ⅰ L113) [DS].
- **I** DIRECT_OBSERVATION. The pattern is a CANDIDATE_POLICY, searched across G01, G03, G05, M01 and M02.
- **REL** O008, O009 (counterexample), O019.
- **CONF** HIGH.

**S11-O004: the present addressee referred to by name, in the third person**

- **ST** Reinhard@G03–G05 (Kircheis) and M03–M08 (Hilda).
- **LOC**
  - Kircheis:
    - G03-C02 §Ⅳ L305, teasing: 「キルヒアイスの苦労性が、またはじまった」.
    - G03-C05 §Ⅱ L165: third person, then お前 within the same turn.
    - G03-C05 §Ⅴ L515: sulking.
    - G03-C08 §Ⅲ L255, L259, inviting an opinion: 「キルヒアイスはどう思う？」.
    - G05-GOLDEN §0 L129.
  - Hilda: M03-C04 §Ⅲ L179; M04-C03 §Ⅰ L27; M07-C06 §Ⅰ L35; M07-C09 §Ⅴ L411; M08-C01 §Ⅰ L63, §Ⅱ L137; M08-C07 §Ⅰ L49.
- **MODE** Direct dialogue, addressee present.
- **C** He uses the person's name or title in place of "you". The uses are three: to tease, to invite an opinion, and to remark that the person seems to want to say something (the Hilda cases).
- **I**
  - DIRECT_OBSERVATION: the pattern recurs across two addressees.
  - ANALYTICAL_INFERENCE, limited: name-for-pronoun substitution is unmarked in Japanese generally. Only the specific uses (a teasing frame; "the Fräulein seems to have something to say") individuate him.
- **ALT** An ordinary politeness or intimacy device.
- **CONF** MODERATE.
- **LIM** I did not compare frequencies with other speakers.

**S11-O005: public and official speech, M01–M05: 私 + 卿/卿ら**

- **ST** Reinhard@M01–M05, plus the gaiden.
- **LOC**
  - M01: C01 §Ⅰ L79, L127, L141, L169; C06 §Ⅱ L119–153; C07 §Ⅴ L475; C09 §Ⅰ L167, L271, §Ⅱ L365–371.
  - M02: C06 §Ⅱ L215, §Ⅶ L653; C08 §Ⅱ L221; C09 §Ⅰ L171, §Ⅱ L249, §Ⅲ L509–513.
  - M03-C09 §Ⅲ L235; M04-C06 §Ⅱ L115 (吾々 to the admirals), L151; M05-C06 §Ⅴ L413–417, L449.
  - Gaiden: G01-C09 §Ⅳ L377; G03-C08 §Ⅰ L123, §Ⅳ L335 (卿ら with わが節度); G05-SILVER §0 L477.
- **S→A** Reinhard → admirals, staff, officials, prisoners.
- **SIT** On duty, ordinary and crisis.
- **C**
  - 卿 with a surname-only vocative, and 私.
  - Under shock, at the news of Kircheis's death, 卿 + 私 persist: 「噓をつくな、ミッターマイヤー。卿は噓をつい…」 (M02-C09 §Ⅰ L171).
  - Even to an assassin in G05-GOLDEN §0 L899 he says 「卿の仕事は私を殺すことだろう」 [DS].
- **I** DIRECT_OBSERVATION; CANDIDATE_POLICY. 卿 is his default second person for any officer or noble who is neither intimate nor despised, and it survives grief and danger.
- **CONF** HIGH.

**S11-O006: emperor, M06–M10: 予 to everyone**

- **ST** Reinhard@M06–M10.
- **LOC**
  - First instance: M06-C01 §Ⅱ L123, to Count Mariendorf.
  - M06: C01 §Ⅲ L185, L259–263; C04 §Ⅰ L85–127; C08 §Ⅲ L229–249, L293 (a decree).
  - M07: C07 §Ⅱ L173, §Ⅳ L277; C09 §Ⅱ L151–157, §Ⅶ L519.
  - M08: C03 §Ⅴ L373–381; C07 §Ⅳ L291.
  - M09: C02 §Ⅳ L333, L347; C05 §Ⅲ L225; C09 §Ⅳ L209, §Ⅴ L305–313.
  - Hilda, throughout (O011).
- **C**
  - 予 regardless of addressee: Emil, Hilda, admirals, mutineers, proclamations.
  - Also when flustered before Hilda's father: 「予は、予は」 (M09-C02 §Ⅳ L333).
- **I**
  - DIRECT_OBSERVATION; CANDIDATE_POLICY.
  - Of the 220 予 hits, none is Reinhard's before M06.
  - The switch follows his office, not his relationships.
- **LIM** The ruby on 予 is unrecoverable, so its reading is assumed by convention.
- **CONF** HIGH.

**S11-O007: emperor-period 私**

- **LOC**
  - M10-C10 §Ⅱ L185: to Annerose at the deathbed, with 姉上.
  - M06-C01 §Ⅲ L191: the body-double remark, transmitted through Mecklinger's written record.
- **I**
  - DIRECT_OBSERVATION for L185; SOURCE_ATTRIBUTED for L191.
  - ANALYTICAL_INFERENCE: Annerose is the one interlocutor for whom his pre-imperial 私 + 姉上 frame survives to the end.
- **ALT** The memoirist may have regularised the pronoun at L191.
- **CONF** MODERATE.

**S11-O008: おれ in soliloquy, inner speech and to the dead**

- **LOC**
  - Soliloquy: M03-C02 §Ⅴ L357; M03-C08 §Ⅱ L165; M06-C08 §Ⅲ L265; M09-C09 §Ⅱ L73.
  - Half to himself with Hilda present: M04-C01 §Ⅰ L99.
  - To the dead Kircheis: M04-C09 §Ⅴ L505; M05-C04 §Ⅴ L479; M05-C08 §Ⅲ L267; M08-C05 §Ⅰ L119.
  - Flashbacks: M08-C03 §Ⅰ L67; M10-C04 §Ⅰ L95; M10-C05 §Ⅳ L285.
- **OS** At M08-C05 §Ⅰ L109 the narrator says he used that first person before someone other than the dead (「その一人称を、故人以外の前でもちいた」) and did not notice [OS/NI].
- **I**
  - SOURCE_ATTRIBUTED: by M08, おれ is reserved for the dead Kircheis.
  - DIRECT_OBSERVATION: soliloquy keeps おれ in the emperor period (M06-C08 §Ⅲ L265; M09-C09 §Ⅱ L73). 予 is a public form that never reaches his inner speech.
- **CONF** HIGH.

**S11-O009: dream complaint to Kircheis with 私 + お前 (counterexample)**

- **ST** Reinhard@M05: pre-coronation, feverish.
- **LOC** M05-C05 §Ⅳ L449–453.
- **MODE** Speech in a dream. The narrator frames it as grumbling and selfishness.
- **C** Kircheis appears smiling in the dream (L449). Reinhard complains 「お前が生きていてくれたら、私は」…, using 私 + お前 (L451).
- **I** DIRECT_OBSERVATION. This is the one attested counterexample to "おれ always with Kircheis".
- **ALT**
  - By M05 the public 私 may be habitual enough to surface in sleep.
  - Or this is authorial inconsistency.
  - UNRESOLVED.
- **CONF** HIGH for the text; the interpretation is OPEN.

**S11-O010: Annerose: 姉上 + 私 + です/ます, G01 to M10**

- **LOC**
  - G01-C03 §Ⅴ L341; G01-C05 §Ⅴ L389–417; G01-C06 §Ⅱ.
  - M01-C03 §Ⅲ L425; M01-C10 §Ⅱ L189; M02-C09 §Ⅲ L433–463.
  - M10-C01 §Ⅱ L111; M10-C10 §Ⅱ L165–185.
  - As a child: 姉さん.
- **C**
  - Polite verb forms with 私, plus plain teasing inserts such as 「ひどいな、姉上」 (G01-C05 §Ⅴ).
  - He asks her directly whether she loved Kircheis (M02-C09 §Ⅲ L463).
  - She addresses him as ラインハルト, with わたし.
- **I**
  - DIRECT_OBSERVATION; CANDIDATE_POLICY.
  - This is the only relationship where he keeps polite verb forms while being both intimate and dominant in status.
  - No 予 to her is attested.
- **CONF** HIGH.
- **LIM** Few emperor-period scenes with Annerose.

**S11-O011: Hilda: progression of address, and the failed relaxation**

- **LOC and C, stage by stage**
  - **M02.** 伯爵令嬢()マリーンドルフ + 私 + あなた, with one honorific twist, 「ごいっしょさせていただこう」 (M02-C02 §Ⅳ L345–415).
  - **M03.** 伯爵令嬢 (M03-C04 §Ⅲ L179–217).
  - **M04.** 伯爵令嬢マリーンドルフ (M04-C01 §Ⅰ L83, L105), then フロイライン・マリーンドルフ (L187), then フロイライン + あなた. Examples: M04-C03 §Ⅰ L27; M04-C06 §Ⅲ L263; M05-C06 §Ⅴ L475–481; M05-C10 §Ⅲ L323.
  - **Emperor.** 予 + フロイライン + あなた (M07-C03 §Ⅰ; M07-C06 §Ⅰ; M08-C01; M08-C05 §Ⅰ L87–93; M08-C07 §Ⅰ L49–57; M09-C04 §Ⅲ L195–207; M09-C09 §Ⅴ L305–313).
  - **Renaming scene (M10-C01 §Ⅱ).** He notes that the old form no longer fits (「もうこの呼びかたはおかしいな」, L127). He proposes ヒルダ and asks to be called ラインハルト (L133).
  - **After the scene.** The narrator (L141) says that he later called her 皇妃 and she again called him 陛下. Then 「フロイライン、いや、ヒルダ」 (§Ⅴ L363), with the narrator's statement that even after marriage he never relaxed his speech toward her, unlike his speech to Kircheis (「結婚したのちも、言葉づかいを崩すことがなく」, L365). Also 「フロイライン、ではない、皇妃は」 (M10-C04 §Ⅰ L13) and 皇妃 + あなた (M10-C10 §Ⅳ L363).
- **Rebuff** When she touches on Annerose, he answers coldly that it is none of her concern (M07-C09 §Ⅴ L427).
- **I**
  - DIRECT_OBSERVATION, and SOURCE_ATTRIBUTED from the narrator at L141 and L365.
  - ANALYTICAL_INFERENCE: change in this relationship is expressed by renaming (title → フロイライン → ヒルダ/皇妃), never by dropping pronoun or politeness level. He keeps あなた and 予, with habitual self-repairs of the name (フロイライン、いや…).
- **CONF** HIGH.

**S11-O012: admirals, and the father-in-law**

- **LOC and C**
  - 卿/卿ら with surname vocatives (M05-C06 §Ⅴ L449; M07-C07 §Ⅱ L173; M08-C03 §Ⅴ L373–381).
  - A title in formal inquiry: ロイエンタール元帥 (M07-C09 §Ⅱ L157).
  - At the wedding, to Count Mariendorf: 卿, a proposal to call him 父上 (「マリーンドルフ伯、これからは卿を父上と」), and the plain-polite closing よろしくお願いする (M10-C01 §Ⅲ L159).
  - Mariendorf declines: 「私は陛下の臣でございます」 (L163). The narrator explains that being called 父上 would feel unbearably incongruous to him (L165) [NI for Mariendorf].
- **I**
  - DIRECT_OBSERVATION.
  - ANALYTICAL_INFERENCE: in M10-C01 Reinhard twice initiates kinship naming (Hilda, Mariendorf). Both times the addressee deflects it or the form reverts.
- **CONF** HIGH.

**S11-O013: Oberstein**

- **C**
  - 卿 normally.
  - きさま once, in fury, when Oberstein's counsel touched Kircheis and Annerose (M02-C09 §Ⅲ L399). Oberstein's answer uses あなた: 「こわいのですか、姉君が」 (L407–415).
  - As emperor: 予 + 卿 (M06-C04 §Ⅰ L85–127).
  - To Hilda, late, he says he never liked Oberstein (M10-C04 §Ⅰ L39, L51).
- **I** DIRECT_OBSERVATION.
- **CONF** HIGH.

**S11-O014: Yang**

- **LOC** M05-C10 §Ⅱ L157–211; M05-C06 §Ⅴ L513.
- **C**
  - Face to face: 私 + 卿 + ヤン提督, with irony at L171. Yang answers with 閣下 and あなた.
  - About the absent Yang, in soliloquy, he uses お前 (M05-C06 §Ⅴ L513).
- **I**
  - DIRECT_OBSERVATION: Yang receives the same 卿 as Reinhard's own admirals.
  - ANALYTICAL_INFERENCE: in Reinhard's speech お前 marks intimacy or soliloquy, not insult. It goes to Kircheis, to Emil, and to absent figures.
- **CONF** HIGH for the forms; MODERATE for the inference.

**S11-O015: adversaries and contempt**

- **C**
  - **Lüneburg.** 卿 drops to きさま. The narrator notes he no longer used even the pronoun 卿 (「もはや卿という二人称すら使わず」, G03-C06 §Ⅲ L241–247).
  - **Others held in contempt.** きさまたち to thugs (G05-SILVER §0 L113); お前 to Lynch (M02-C02 §Ⅰ L49, L75).
  - **The exposed school principal**, a socially superior culprit: a polite imperative, 「悪あがきはおやめなさい」 with ですよ. The narrator says his voice was closer to pity than to a sneer (G05-MORNING §Ⅵ L611).
  - **An assassin:** still 卿 + 私 (G05-GOLDEN §0 L899).
- **I** ANALYTICAL_INFERENCE: the descent to きさま is triggered by contempt plus provocation, not by enmity or danger as such.
- **ALT** Age and setting: the G05-MORNING politeness may reflect his cadet-era status.
- **CONF** MODERATE–HIGH.

**S11-O016: Emil, humor, and keigo indifference**

- **C**
  - お前 to Emil throughout (M05-C04 §Ⅰ L111; M05-C05 §Ⅳ L425, L443; M05-C06 §Ⅴ L499; M09-C09 §Ⅱ L83).
  - He jokes with Emil (M06-C08 §Ⅲ L229, L241).
- **OS**
  - The narrator says he was thought to lack humor (L243).
  - After Bittenfeld's archaic apology (M07-C07 §Ⅱ L155), the narrator says the emperor was indifferent to honorific usage (「敬語の用法には無関心だった」, L157).
- **I**
  - SOURCE_ATTRIBUTED, and consistent with his attested speech: plain forms + 予 + 卿 and few honorifics.
  - Two attested exceptions are the いただこう to Hilda (M02) and よろしくお願いする to Mariendorf (M10).
- **CONF** HIGH.

**S11-O017: 余 is never Reinhard's; Goldenbaum emperors**

- **C**
  - Friedrich IV uses 余 + そち in M01-C06 §Ⅲ L251, L277, L291.
  - He uses 予 + そなた in G01-C06 §Ⅲ L211, §Ⅳ L373 and G03-C06 §Ⅰ L33, L37.
  - Rudolf uses 余 (M01-PRO L91).
- **I**
  - DIRECT_OBSERVATION: 余 is never Reinhard's.
  - HYPOTHESIS: the 余/予 alternation reflects orthographic practice by publication order (M01 against the later gaiden) rather than characterization. UNRESOLVED.
- **CONF** HIGH for the distribution.

## 3.2 Kircheis

**S11-O018: from 閣下 to ラインハルトさま**

- **ST** Kircheis@M01.
- **LOC** M01-C09 §Ⅱ L389–459.
- **S→A** Kircheis → Reinhard, alone after a victory.
- **SIT** Private, but just after an official exchange.
- **C**
  - Kircheis says 閣下 (L389, L403).
  - Reinhard tells him to stop (「閣下はよせ」).
  - Kircheis moves to ラインハルトさま + あなた (L407). His criticism stays wrapped in keigo (L411, L427, L431).
  - He closes with 「はい、ラインハルトさま」 (L453) and the reply about who else could take the universe (L459) [DS].
- **I** DIRECT_OBSERVATION: the switch is audience- and role-conditioned. 閣下 is the default as soon as the frame is official, even with no third party present.
- **REL** O019, O020.
- **CONF** HIGH.

**S11-O019: private ラインハルトさま + 私 + keigo**

- **LOC**
  - M01-C01 §Ⅱ L279; M01-C06 §Ⅳ L325; M02-C08 §Ⅰ L49–107.
  - Dying: M02-C09 §Ⅰ L133, L137, L145.
  - Recollected: M09-C02 §Ⅲ L203, L209.
  - In front of Lynch: M02-C02 §Ⅰ L43.
  - In represented thought: M02-C06 §Ⅶ L673.
- **C**
  - Keigo is invariant in private.
  - Intimacy is carried by the name and by content (candour), not by register.
  - In the G03 cake episode he teases within keigo: 「私を赦してくださる気がおありなら」 (G03-C05 §Ⅴ L519).
- **I** DIRECT_OBSERVATION; CANDIDATE_POLICY. All 127 first-person lines surveyed were checked; there is no おれ or お前 to Reinhard.
- **CONF** HIGH.

**S11-O020: the rupture formula**

- **LOC** M02-C08 §Ⅰ L119.
- **C** After being demoted from his privileged access, Kircheis answers with a formal title: 「私は閣下の忠実な部下です、ローエングラム侯」. The narrator says something precious cracked.
- **I**
  - DIRECT_OBSERVATION.
  - ANALYTICAL_INFERENCE: the office title is used as distancing. Kircheis encodes hurt by returning to the public register, not by raising his voice or dropping keigo.
- **CONF** HIGH.

**S11-O021: first person graded by audience**

- **C**
  - わたくし + 元帥閣下, asking to withdraw, with Oberstein present at an official audience: 「元帥閣下、わたくしは隣室に」 (M01-C06 §Ⅱ L141).
  - 私 with Reinhard (O019).
  - As a child to Reinhard, ぼく + です/ます (M02-C02 §Ⅱ L115). The narrator says he was deferential from then on (L117).
  - ぼく to his schoolmate Martin and to his parents (G03-C05 §Ⅴ L487, §Ⅳ L395).
  - 自分 introducing himself to a stranger (G05-DISHONOR §0 L93).
- **I** DIRECT_OBSERVATION: a four-step ladder (わたくし / 私 / 自分 / ぼく) selected by audience. He is the only subject in my set with attested わたくし and ぼく in adult or near-adult states.
- **CONF** HIGH for the forms. For わたくし, LOW frequency (one instance).

**S11-O022: Annerose; repartee**

- **C**
  - To Annerose: アンネローゼさま + 私 (M01-C03 §Ⅲ L431–459; G03-C05 §Ⅰ L15; G05-MORNING §Ⅳ L373).
  - Dry repartee: he jokes that he would long since have hanged himself if he minded every sarcasm (G03-C07 §Ⅰ L99); also G05-DISHONOR §0 L749.
  - Suppressed laughter while repairing Reinhard's sulk (G03-C05 §Ⅴ L513–519).
- **I** DIRECT_OBSERVATION. His humor is responsive (answering Reinhard's teasing) and repairs within keigo.
- **CONF** HIGH.

## 3.3 Annerose

**S11-O023: register map**

- **C**
  - To Reinhard: ラインハルト + わたし + polite-intimate speech (M01-C03 §Ⅲ L425; M02-C09 §Ⅲ L433–453).
  - To Kircheis: ジーク, every attested instance (M01-C01 §Ⅱ L243; M01-C03 §Ⅲ ×7; G01-C03 §Ⅴ L339; G01-C05 §Ⅱ L197; G05-GOLDEN §0 L377).
  - To Hilda: フロイライン(・マリーンドルフ) + です/ます (M04-C01 §Ⅱ L277–325).
  - A reciprocal first-name agreement: Annerose at L331; Hilda answers 「わたしのこともヒルダとお呼びください」 (L333).
  - Later: 「フロイライン・マリーンドルフ、いえ、ヒルダさん」 (M09-C09 §Ⅴ L325); ヒルダさん (M10-C01 §Ⅱ L101; M10-C03 §Ⅱ L117); and the solemn 皇妃ヒルデガルド (M10-C03 §Ⅱ L93).
  - She calls herself a sinful woman (M04-C01 §Ⅱ L293).
  - She asks Hilda to look after Reinhard (M09-C09 §Ⅴ L329). The narration notes she said this to only two people, Kircheis and Hilda.
- **I**
  - DIRECT_OBSERVATION. Her naming of Hilda moves along a formality gradient by explicit agreement, with self-repairs (いえ).
  - Her naming of Kircheis (ジーク) is unique to her.
- **CONF** HIGH.

## 3.4 Hilda

**S11-O024: family, servants and cousin**

- **C**
  - To her father: お父さま + わたし + plain feminine forms with わ (M02-C02 §Ⅲ L259–289; M09-C02 §Ⅳ L277–405; M09-C09 §Ⅱ L125). She keeps honorifics for the Emperor even in these private talks.
  - Her father to her: ヒルダ / お前, with old-man forms such as 〜でしてな and かね (M06-C01 §Ⅰ L55, §Ⅱ L135–165; M09-C09 §Ⅱ L115, L137).
  - To her cousin Heinrich: plain + わ (M06-C01 §Ⅲ L215). He calls her ヒルダ姉さん and uses ぼく (M06-C01 §Ⅲ L269, §Ⅳ L377).
  - Servants and Konrad: M02-C02 §Ⅲ L195; M04-C01 §Ⅱ L339, L345.
- **I** DIRECT_OBSERVATION. This is the attested contrast against her speech to Reinhard.
- **CONF** HIGH.

**S11-O025: to Reinhard as marquis and prime minister, M02–M05**

- **C**
  - 閣下, 宰相閣下 or ローエングラム公, with です/ます and residual わ.
  - Examples: M02-C02 §Ⅳ L337, L373; M03-C04 §Ⅲ L175, L181 (「こわいですわ」); M04-C01 §Ⅰ L23, L135, L153 (an apology), L189; M04-C03 §Ⅰ L35–39 (a confrontation); M04-C06 §Ⅲ L259; M05-C03 §Ⅲ L229; M05-C06 §Ⅴ L483.
- **I** DIRECT_OBSERVATION. A polite register that still admits わ and occasional candour.
- **CONF** HIGH.

**S11-O026: to the Emperor, M06–M10**

- **C**
  - 陛下 with ございます, 存じます, くださいまし; わたくし at M08-C07 §Ⅰ L49.
  - Instances: M07-C05 §Ⅱ L119; M07-C06 §Ⅰ L43 (「意地の悪いおっしゃりようをなさいます」); M07-C07 §Ⅳ L331; M08-C01 §Ⅰ L75, §Ⅱ L159; M08-C04 §Ⅲ L261; M08-C05 §Ⅰ L83, L87; M09-C02 §Ⅲ L231, L245; M09-C06 §Ⅳ L383; M09-C09 §Ⅴ L309, L321; M10-C01 §Ⅴ L367; M10-C03 §Ⅰ L27, §Ⅱ L77; M10-C04 §Ⅰ L29–69; M10-C10 §Ⅳ L357.
  - Sentence-final わ in M06–M10, all 13 lines found by the Q7 search:
    - To the Emperor: only a relaxed aside, 「とてもいい子ですわね」 (M07-C03 §Ⅰ L97), and a slip about Annerose that she regrets (M07-C09 §Ⅴ L423).
    - An imagined line to him in represented thought (M09-C04 §Ⅰ L17).
    - The rest go to her father, Heinrich and Mittermeyer, or are soliloquy (M09-C06 §Ⅴ L479); or belong to Eva, Annerose or Marika.
- **I** DIRECT_OBSERVATION; CANDIDATE_POLICY. Her politeness rises with his office (O025 → O026). わ toward him survives only where her guard drops.
- **CONF** HIGH.

**S11-O027: the renaming, and matching another's frame**

- **C**
  - In the renaming scene she answers 「はい、陛下」 (M10-C01 §Ⅱ L135), then 「はい、ラインハルト……さま」 (L139). She later reverts to 陛下 (narrator, L141).
  - Earlier, with Annerose, she corrects herself to match Annerose's intimate frame: 「ローエングラム公、いえ、ラインハルトさま」 (M04-C01 §Ⅱ L317).
  - Teasing Mittermeyer with わ (M09-C09 §Ⅳ L245).
- **I**
  - DIRECT_OBSERVATION: she adapts the name to the listener's frame.
  - With Reinhard she cannot hold the given name without さま and hesitation.
- **CONF** HIGH.

## 3.5 Mittermeyer and Reuenthal

**S11-O028: the sober private register: surname + 卿 + おれ, mutual; not peculiar to the pair**

- **LOC**
  - The card game (M02-C08 §Ⅱ L261, L263): Mittermeyer 「おれの勝ちだな…卿のおごりだぞ」; Reuenthal 「おれもフォーカード」.
  - M03-C09 §Ⅳ L371–401; M06-C04 §Ⅱ L357–385; M07-C01 §Ⅰ L121–125, §Ⅴ L479–517; M08-C04 §Ⅰ L73–89; M09-C05 §Ⅳ L451; M09-C07 §Ⅱ L139–175.
- **C** Mutual おれ + 卿 with plain forms, from leisure to grave consultation.
- **Comparison**
  - Mittermeyer to Müller (「おれや卿が死んでも」, M02-C09 §Ⅱ L189).
  - Bittenfeld to Müller (M10-C01 §Ⅲ L199).
  - Fahrenheit to Bittenfeld (M08-C03 §Ⅱ L113).
- **I** DIRECT_OBSERVATION. 卿 + おれ is the general private register among Imperial admirals of comparable rank, not a mark of this friendship. What individuates the pair is O029 and O030.
- **CONF** HIGH.

**S11-O029: お前 only while drinking and bantering about women**

- **LOC** M03-C02 §Ⅳ L289–291; M04-C06 §Ⅰ L55–85.
- **SIT** Off duty, after heavy drinking.
- **C**
  - Reuenthal, having drunk too much, says お前 (M03-C02 §Ⅳ L289–291).
  - Over black beer they trade お前 (「お前がおれ以上に女を知って」). The narrator calls the exchange undignified. It ended in a fistfight that neither remembered.
- **I** DIRECT_OBSERVATION. お前 between them is conditioned on alcohol. The narrator marks it as a lapse.
- **REL** O028.
- **CONF** MODERATE (two episodes).

**S11-O030: names**

- **C**
  - No given-name vocatives in either direction (Q5 search of all dialogue lines).
  - Reuenthal's only ウォルフ is inside the ironic epithet 疾風ウォルフ (M02-C08 §Ⅱ L267; M08-C04 §Ⅰ L73, L81; M09-C07 §Ⅱ L141; his dying words, M09-C08 §Ⅴ L481).
  - Full names appear only in formal reference and self-naming:
    - Mittermeyer's oath, 「わが友オスカー・フォン・ロイエンタールとともに」 (G01-C04 §Ⅳ L505).
    - Mittermeyer recommending him to Hilda (M05-C09 §Ⅰ L111).
    - Mittermeyer's self-naming in a threat (M04-C09 §Ⅲ L235) and in a proclamation (M05-C09 §Ⅲ L165).
    - Reuenthal's dying instruction to Elfriede (M09-C08 §Ⅴ L453).
- **I** DIRECT_OBSERVATION. Intimacy is carried by the epithet and the banter, not by first names.
- **CONF** HIGH.

**S11-O031: public register**

- **C**
  - In public they refer to each other by title.
  - Mittermeyer frames the friendship as a private matter: 「ロイエンタール元帥とおれとの友誼は」…私事 (M09-C07 §Ⅰ L15). He uses おれ even there, while referring to his friend by title.
- **I** DIRECT_OBSERVATION.
- **CONF** HIGH.

**S11-O032: Mittermeyer, other addressees**

- **C**
  - **To Reinhard:** 小官(ら) or 私 with 閣下, 陛下 or わが皇帝, and ございます.
    - M05-C06 §Ⅴ L447: a polite request to be told the reasoning.
    - M10-C01 §Ⅲ L237: 玉体をおはこびになる…ございません.
    - M07-C07 §Ⅳ L309; M07-C09 §Ⅱ L121.
  - **To Kessler, apologising after the Lang incident:** 「見苦しいところをお目にかけた」 with つぐなわせていただく (M09-C06 §Ⅱ L267–271).
  - **To Hilda:** フロイライン + 私 (M05-C09 §Ⅰ L57–111, §Ⅲ L259; M09-C09 §Ⅳ L229–265).
  - **To Bayerlein:** おれ + 卿, joking (M08-C07 §Ⅲ L227).
  - **Dark humor:** M09-C06 §Ⅱ L183.
  - **To Eva:** おれ + エヴァ/エヴァンゼリン. Eva answers with ウォルフ(さま)/あなた, です/ます and わ (M03-C02 §Ⅳ L241–253; M09-C02 §Ⅰ L33; M09-C06 §Ⅴ L493–499; M10-C01 §Ⅰ L57–61).
- **I** DIRECT_OBSERVATION.
- **CONF** HIGH.

**S11-O033: Reuenthal, other addressees**

- **C**
  - **To Reinhard:** 私 + わが皇帝/陛下 + ございます (M07-C09 §Ⅱ L129–159; M07-C07 §Ⅳ L307; M08-C04 §Ⅲ L247).
  - **あなた to the Emperor** occurs only in represented inner speech (M08-C07 §Ⅱ L123).
  - **His formal written-style statement** uses 自分こと… (M07-C09 §Ⅱ L81–89).
  - **To Lennenkamp:** a proverb-like barb (M05-C02 §Ⅲ L209), a cold insult (L223), then after Lutz mediates (L231) the apology 「私も言いすぎたようだ」 (L235).
  - **To Müller:** 「お手数だが、ミュラー上級大将」 (M07-C09 §Ⅱ L99).
  - **To Lang:** きさま (M06-C08 §Ⅱ L179).
  - **To Elfriede:** おれ + お前 (M06-C04 §Ⅲ L419–427).
  - **To Bergengrün:** 卿 (M09-C03 §Ⅰ L133). In thought, 卿 to the dead Yang (L139).
- **I** DIRECT_OBSERVATION. His irony and contempt are delivered within the 私/卿 public register. Only Lang is downgraded to きさま.
- **CONF** HIGH.

## 3.6 Oberstein

**S11-O034: 私 invariant; never おれ or 小官; 卿 and plain である style with classical negatives**

- **LOC**
  - M01-C06 §Ⅱ L147–177: as a colonel before a marshal.
  - M03-C02 §Ⅴ L403, L407: to a sentry.
  - M06-C05 §Ⅰ L11: to Ferner, 私 + 卿.
  - M07-C01 §Ⅰ L99.
  - M10-C01 §Ⅲ L233: 「兇事はそうはいかぬ」, … いかぬ.
  - M10-C03 §Ⅳ L409.
  - M10-C10 §Ⅲ L313–315: dying.
  - To Lang: 卿 + plain, for example せいぜいはげむことだ (M04-C06 §Ⅳ L307, L351).
- **Search** Q7 found 10 hits for おれ or 小官 near his name; none is his. They belong to Reinhard, Mittermeyer, Reuenthal, Ferner and Bittenfeld.
- **Contrast** His subordinate Ferner uses 小官 + 尚書閣下 to him (M09-C04 §Ⅴ L341; M09-C09 §Ⅲ L173–177).
- **I** DIRECT_OBSERVATION; CANDIDATE_POLICY. His register does not vary across rank, from colonel before a marshal to minister before subordinates.
- **CONF** HIGH.

**S11-O035: あなた as an instrument of admonition; 貴官 before allegiance**

- **C**
  - あなた to Reinhard, pre-coronation, at provocation or admonition (M01-C06 §Ⅱ L177, L189, L193; M02-C09 §Ⅲ L407–415).
  - His default to Reinhard is 閣下 or 陛下 with keigo (M05-C10 §Ⅲ L259; M06-C04 §Ⅰ L91, L125).
  - To Kircheis, before allegiance: 貴官 + キルヒアイス大佐 (M01-C03 §Ⅱ L325, L341; M01-C06 §Ⅱ L201).
  - To Count Mariendorf, an icy question, 「国務尚書のご令嬢ですかな」 (M06-C01 §Ⅱ L139). The narrator says it was too grave to be a joke (L141).
- **I** DIRECT_OBSERVATION; ANALYTICAL_INFERENCE. あなた works as a calculated step outside court honorifics when he presses an unwelcome truth.
- **CONF** MODERATE–HIGH.

**S11-O036: under hostility**

- **LOC** M10-C03 §Ⅳ L333–413.
- **C** He keeps the title and plain formal speech while Bittenfeld escalates to きさま (Bittenfeld at L359: おれの艦隊だけで…).
- **OS, added after opening the baseline** The narrator states that the more Bittenfeld flared up, the colder and sterner Oberstein became (M10-C03 §Ⅳ L361). I found this by a source check while verifying the speaker of L359. It does not derive from the baseline.
- **Also**
  - A sentry: 「私の犬にみえるか」 (M03-C02 §Ⅴ L407), which the narrator says he said as if oddly impressed.
  - Aphorisms: 「犬には犬の餌、猫には猫の餌」 (M06-C05 §Ⅱ L199); M10-C10 §Ⅲ L313.
- **I** DIRECT_OBSERVATION. He does not mirror escalation. Only one full confrontation of this kind was read.
- **CONF** MODERATE.

**S11-O037: humor (adverse evidence included)**

- **OS**
  - He is "generally believed" to lack humor entirely (「ユーモアの感覚が完全に欠落している」, M02-C02 §Ⅱ L157).
  - Young staff officers could not joke around him (M02-C02 §Ⅶ L681).
  - Against this, the narrator hedges: one cannot assert that, on seeing Lang, he was not suppressing "a very poor stirring of humor" (M04-C06 §Ⅳ L291).
- **Dog episodes**
  - The account of his night trips to the butcher is Müller's hearsay (M03-C02 §Ⅴ L411).
  - Bittenfeld's jibe follows (L415).
  - His dying instruction is that the dog be fed chicken (M10-C10 §Ⅲ L315).
- **I** SOURCE_ATTRIBUTED, both the general belief and the narrator's ironic hedge. UNRESOLVED whether any inner humor exists. In speech I found no joke by him.
- **CONF** MODERATE.

## 3.7 Other Imperial admirals

**S11-O038: Müller**

- **C**
  - A formal self-accusing apology: 「小官こと…この罪、万死に値します」 (M03-C09 §Ⅲ L225).
  - Also 吾ら and 私 to Reinhard (M05-C04 §Ⅰ L71; M05-C06 §Ⅴ L421–425).
  - To Yang, 小官 in his self-introduction, then 私 with 貴官 and あなた (M05-C10 §Ⅱ L53, L61).
  - To peers: です/ます with titles, even in jest (M04-C06 §Ⅰ L39, L87; the narrator marks L87 as without malice).
  - おれ in a private vow (M03-C08 §Ⅵ L527).
  - The narrator marks irony in his voice as uncharacteristic (「彼らしからぬ皮肉のひびき」, M05-C01 §Ⅰ L37).
  - Humor under stress: a clumsy joke under attack (M09-C05 §Ⅱ L151); a half-joking change of subject beside the detained Bittenfeld (M10-C04 §Ⅱ L223).
- **I** DIRECT_OBSERVATION. He is the most consistently polite of the admirals toward peers.
- **CONF** HIGH.

**S11-O039: Bittenfeld**

- **C**
  - **Archaic court contrition to the Emperor after failure:** 「宸襟をさわがせたてまつり」…許したまわんことを (M07-C07 §Ⅱ L155); M08-C03 §Ⅴ L377.
  - **A defiant rhetorical question:** 勝利か死か、ですか、わが皇帝 (L385).
  - **Forcefully polite to Reinhard:** M07-C01 §Ⅵ L533–561.
  - **きさま to juniors:**
    - 「ばかか、きさまは」 to Turneisen (M05-C06 §Ⅳ L361), which the narrator calls a too-honest expression.
    - The rebuke of a staff officer (M08-C01 §Ⅲ L209–219), which the staff silently approve (L221).
  - **To peers:** おれ + 卿 + 提督, as in the riddle with Wahlen (M09-C08 §Ⅲ L207–217) and to Müller (M10-C01 §Ⅲ L189, L199).
  - **Rhetoric:** a taunt (M05-C06 §Ⅳ L377); hyperbolic threats, such as wanting to flay Rubinsky (M10-C01 §Ⅴ L299).
  - **Detained (M10-C04 §Ⅱ L183–201):** an ironic 閣下 to a guard, and jokes about poison. The narrator cannot tell boldness from insensitivity.
- **I** DIRECT_OBSERVATION. His register is the widest in my set: archaic humble to plain abusive.
- **CONF** HIGH.

**S11-O040: Wahlen**

- **C**
  - 私 + 卿 even to a captured assassin (M06-C06 §Ⅱ L203, L211).
  - 卿 + plain to Julian in negotiation: 「卿とは、たしか地球で会ったことがあるな」 (M10-C09 §Ⅲ L245, L249).
  - Deadpan: 「問題が悪い。出題者に反省をもとめたい」 (M09-C08 §Ⅲ L219).
  - After losing his artificial arm he jokes, and the narrator marks it: 「つねに重厚な司令官が冗談口をたたいた」 (M09-C07 §Ⅴ L441–445).
  - Teasing Bittenfeld (narration, M10-C06 §Ⅴ L349).
  - きさま + おれたち only when his patience with Bittenfeld runs out (M10-C10 §Ⅱ L119).
  - An unspoken thought at M08-C01 §Ⅱ L115.
- **I**
  - DIRECT_OBSERVATION.
  - SOURCE_ATTRIBUTED: joking is rare for him.
- **CONF** HIGH.

**S11-O041: Lutz**

- **C**
  - Mediating between Reuenthal and Lennenkamp (M05-C02 §Ⅲ L231).
  - Reading the Emperor's will (M07-C05 §Ⅱ L89).
  - おれ to his subordinate Wehler (L153–163) and to Holzbauer, announcing his marriage plan: 「おれは来年にでも結婚することにした」 (M08-C08 §Ⅰ L39–43).
  - A reported quip that Eisenach uses his mouth only for eating and drinking, though he presumably kisses his wife (M08-C08 §Ⅰ L35).
  - A black-humor remark about delivering an address at Oberstein's funeral (M08-C01 §Ⅱ L119).
  - To Reinhard: 私 + 陛下, citing a private reason, 私事ながら…妹の夫 (M09-C04 §Ⅲ L175). The narrator calls it a successful flank attack (L177).
- **I** DIRECT_OBSERVATION. Dry humor, mostly reported.
- **CONF** MODERATE–HIGH.

**S11-O042: Kessler**

- **C**
  - As a colonel, he defuses the Reinhard–Lüneburg quarrel with a polite fiction: 「両閣下とも、酔っておられる」 (G03-C06 §Ⅲ L287–295).
  - To Reinhard: 私 + 閣下 + あなた (G03-C08 §Ⅰ L73–119); M04-C01 §Ⅰ L47.
  - Teasing Mecklinger as a collector: おれ + 提督 (M07-C09 §Ⅳ L255–307). Mecklinger answers earnestly (L309–311).
  - Restraining Mittermeyer: 「おちつかれよ、元帥」, with 小官 + 卿 + あられよ (M09-C06 §Ⅱ L261, L265).
  - To Marika: 「では、つづけていてくれ」 and おれ + きみ + フロイライン・フォイエルバッハ (M10-C06 §Ⅱ–Ⅲ L143, L211). She calls him 大佐さん.
  - To the Empress and Annerose: 小官 + the highest honorifics (M10-C06 §Ⅳ L279).
- **I** DIRECT_OBSERVATION. A diplomatic register: polite fictions and archaic imperatives to a superior in crisis.
- **CONF** HIGH.

**S11-O043: Mecklinger**

- **C**
  - After grabbing an army doctor by the collar, he apologises: 「失礼、軍医どの、すこし興奮してしまったようだ」 (M10-C07 §Ⅳ L269–283). The narrator calls him 紳士のメックリンガー.
  - Rebuking Grillparzer with 卿 and an aphorism; the narrator calls his voice rather sorrowful (M09-C08 §Ⅲ L267–279).
  - His memoir voice is formal である style: M06-C01 §Ⅲ L189–195; M06-C02 §Ⅱ L199; M06-C05 §Ⅰ L39–43; M08-C08 §Ⅰ L13; M09-C03 §Ⅱ L205, §Ⅲ L263; M09-C04 §Ⅰ L51.
- **I** DIRECT_OBSERVATION. He repairs quickly after an emotional breach.
- **CONF** HIGH.

**S11-O044: Fahrenheit, Kempf, Lennenkamp**

- **Fahrenheit**
  - 私 to Reinhard on surrender (M02-C09 §Ⅰ L51).
  - Private おれ, with あのお人 for Merkatz (M07-C01 §Ⅴ L441).
  - おれ + 卿 to Bittenfeld (M08-C03 §Ⅱ L113).
  - Self-mocking おれ at the end (M08-C03 §Ⅳ L271), with the narrator noting self-derision.
- **Kempf**
  - Warm plain speech to his son: 「あたりまえだ、帰ってくるさ」 (M03-C04 §Ⅳ L265).
  - Under pressure, the coarse ミュラーの孺子, which the narrator says startled his subordinates (「その粗野な言いかたは」, M03-C07 §Ⅳ L443).
  - A sudden muttered plan that his subordinate reads as mental imbalance (M03-C08 §Ⅴ L385).
- **Lennenkamp**
  - A test question to his subordinate Ratzel: 吾々 + どちらかね (M06-C02 §Ⅱ L185).
  - Polite capitulation to Oberstein, 「ぜひご教示いただきたい」, after an inner struggle the narrator describes (M06-C05 §Ⅱ L171).
  - 私 + きさまら to his captors (M06-C07 §Ⅲ L575).
- **I** DIRECT_OBSERVATION. For all three, emotion-conditioned shifts are narrator-marked.
- **CONF** MODERATE, given the small samples.

**S11-O045: Merkatz**

- **C**
  - わし + 卿 + plain to his aide Schneider in private reflection:
    - M02-C02 §Ⅵ L545, L549.
    - M02-C08 §Ⅳ L421–459, ending 「卿にわしの身柄をあずける」.
    - M08-C06 §Ⅵ L581: still わし, years later.
  - 私 with formal conditions to the noble coalition (M02-C02 §Ⅵ L533).
  - 私 + 閣下 to Yang on arrival (M02-C09 §Ⅵ L779).
  - 小官 in the Iserlohn council (M03-C01 §Ⅲ L219).
  - 私 to Murai (M04-C04 §Ⅴ L283).
  - But also 私 to Schneider in a wry aside (M04-C04 §Ⅴ L333).
- **I** DIRECT_OBSERVATION. わし is confined to private speech with Schneider. 私 appears in both public and private.
- **CONF** MODERATE–HIGH.

## 3.8 Goldenbaum nobility and court

**S11-O046: Braunschweig, Benemünde, Friedrich IV, Lichtenlade, Count Mariendorf**

- **Braunschweig**
  - Plain and commanding; uses 金髪の孺子 in council (M02-C04 §Ⅰ L63).
  - Archaic わし + おった in a rage: 「最後に馬脚をあらわしおった」 (M02-C04 §Ⅵ L625).
  - Accepts Merkatz's conditions (M02-C02 §Ⅵ L535) and calls him 提督 in the third person (M02-C06 §Ⅳ L363).
  - His first words on meeting Merkatz after the defeat are a reproach (M02-C06 §Ⅵ L521).
- **Benemünde**
  - わたし + そなた + archaic おろう to Dr. Glaser: 「そなた、知っておろうな？」 (G01-C05 §Ⅳ L315).
  - Sarcastic hyper-honorifics about the Emperor's "busyness" to Lichtenlade (G01-C06 §Ⅰ L33). He rebukes her with あなた + ますぞ (L37).
  - Imperious plain speech to her escort (G01-C06 §Ⅲ L231).
- **Friedrich IV:** see O017.
- **Lichtenlade:** a reported reply to the Emperor containing 臣 (M01-C06 §Ⅰ L21, 伝えられた).
- **Count Mariendorf:** see O012 and O024. To the Emperor he uses 私 + 陛下 + ございます (M10-C01 §Ⅲ L163).
- **I** DIRECT_OBSERVATION.
- **CONF** MODERATE, given the small samples.

## 3.9 Third force (Fezzan) and Lang

**S11-O047: Rubinsky: first person and address**

- **C**
  - 私 in all speech to others through M08:
    - To Boltik (M01-C03 §Ⅰ L29, L115).
    - To Kesselring (M03-C09 §Ⅱ L139, L155; M04-C06 §Ⅴ L429).
    - At gunpoint (M04-C09 §Ⅱ, before L129).
    - To Dominique (M05-C03 §Ⅳ L311; M07-C09 §Ⅵ L485).
  - おれ in soliloquy: 「それともおれか……」 (M01-C10 §Ⅲ L285); M03-C09 §Ⅱ L207.
  - きみ to Kesselring and to Boris Konev (M03-C09 §Ⅱ L139, L155; M02-C07 §Ⅰ L19–59).
  - お前 + ルパート once he invokes kinship: 「私はお前の父親だ」 (M04-C09 §Ⅱ L147–177).
  - お前 to Dominique (M05-C03 §Ⅳ L279–321; M07-C09 §Ⅵ L485, L495).
  - **Late register drop:** おれ to Dominique, 「ルパートを売ったように、おれも売るつもりか」 (M10-C03 §Ⅲ L285).
- **I**
  - DIRECT_OBSERVATION.
  - ANALYTICAL_INFERENCE: in M10-C03 his soliloquy register reaches an interlocutor for the first time in my windows.
  - The cause (illness, suspicion, intimacy) is UNRESOLVED.
  - The illness reading relies on later text and is therefore `analyst_exposure: POST_REVEAL`. A character reports his brain tumour at M10-C05 §Ⅳ L267, and the narrator confirms it at M10-C09 §Ⅳ L321.
  - *I verified the tumour locators after opening the baseline, by a source search. They do not derive from the baseline.*
- **CONF** HIGH for the forms.

**S11-O048: Rubinsky in negotiation**

- **C**
  - さよう…ますな to Remscheid (M01-C07 §Ⅰ L31).
  - To the Grand Bishop: self-introduction plus ご機嫌うるわしくあられましょうか (M01-C10 §Ⅲ L223). The narrator marks the humility as unlike him (「ルビンスキーとは思えないほどの腰の低さ」).
  - 主教猊下 and ますな/ませんかな to Degsby (M03-C03 §Ⅲ L335–373), then contempt in private to Kesselring (L381).
  - To Lang:
    - A calculated title repair, 「局長、ではない、次官閣下」, with ですぞ (M08-C08 §Ⅰ L97). The narrator notes that the title flattered Lang's vanity (L85).
    - Flattery: さすがに軍務尚書の片腕と称されるラング閣下 (L147).
  - A reported quip about counting his lovers by the dozen (M01-C07 §Ⅰ L17).
- **I** DIRECT_OBSERVATION. His negotiation register is polite with flattery and old-fashioned さよう/ますな. Contempt is kept for private speech with his aide.
- **CONF** HIGH.

**S11-O049: Kesselring, front stage**

- **C**
  - **To Remscheid:** a polite opening that pushes, 失礼ながら…そうですな (M03-C03 §Ⅳ L407). He presents himself as the Landesherr's instrument (L413, L419).
  - **To Henslow:**
    - 閣下/どの + あなた + polished irony (M03-C03 §Ⅳ L455–513; M03-C07 §Ⅵ L553–593).
    - Flattering while, the narrator says, inwardly cursing Henslow's dullness (L491) [NI].
  - **To Schumacher:** 私 + あなた + ですがね. A cynical aphorism about the vanity of the loser's contempt for the winner (M03-C04 §Ⅰ L27–49).
  - **Recurring flattery-as-pressure:** 「聡明なあなたにはおわかりでしょうが」 (M03-C04 §Ⅰ L31) and 「賢明なあなたにはおわかりでしょう」 (M03-C07 §Ⅵ L593).
  - **To Julian at a party:** ですな + ミンツ少尉 repeated. The narrator says he called the name pointedly, with mockery and superiority (「ことさらに名を呼ぶ」, M04-C07 §Ⅳ L335–341).
  - **To Rubinsky:** 私 + 閣下/自治領主閣下 + ironic polish (M03-C03 §Ⅳ L523–527; M03-C09 §Ⅱ L117, L143, L159).
  - **The veiled kinship challenge:** 矛盾ですな…私はあなたの息子なんですよ, still in keigo (M03-C09 §Ⅱ, before L207).
- **I** DIRECT_OBSERVATION. Excessive courtesy is his weapon, and the narrator repeatedly attributes contempt beneath it.
- **CONF** HIGH.

**S11-O050: Kesselring, backstage, and the revolt**

- **C**
  - After a TV call with Rubinsky he mutters that if he worries, it is not for "your" sake (「それはあんたのためではないさ」, M04-C07 §Ⅴ L367).
  - With Degsby, in private:
    - A polite opening: 「どうですかな、デグスビイ主教」 (L371).
    - Then あんた + plain + 私 while pressuring him (L375–399).
  - **The revolt, M04-C09 §Ⅱ:**
    - Rubinsky still says きみ + 私 (before L129).
    - Kesselring switches to おれ + あんた; the narrator notes it (「声と言葉が、粗野なものに一変した」, L129).
    - Rubinsky invokes kinship with お前 + ルパート (L147).
    - Kesselring flushes and erupts: 「気やすくおれの名を呼ぶな」 (L153).
    - He dies with あんた + おれ (L195).
- **I**
  - DIRECT_OBSERVATION.
  - ANALYTICAL_INFERENCE: あんた is his backstage form for those he despises. It appears in muttering and in coercion before it reaches Rubinsky's face.
  - The trigger for the full eruption is the use of his given name with paternal お前.
- **CONF** HIGH.

**S11-O051: Boltik**

- **C**
  - To Reinhard: 私ども + 閣下 + ございます, with compliant formulae such as これは手きびしいおっしゃりようで and おどろきましたな (M04-C01 §Ⅲ L381–437).
  - Then, back in his office, 「金髪の孺子め、とほうもない恫喝を」… (M04-C02 §Ⅰ L15).
  - The narrator states that, as diplomats often do, he wore different masks inside and outside the office (「かぶる面の種類がおのずとことなる」, L11).
  - Ingratiating to Rubinsky in M01 (M01-C03 §Ⅰ L67).
- **I** DIRECT_OBSERVATION, plus SOURCE_ATTRIBUTED from the narrator.
- **CONF** HIGH.

**S11-O052: Lang**

- **Upward**
  - To Oberstein: 私 + 総参謀長どの (M04-C06 §Ⅳ L297).
  - Stammering servility under insult: 「わ、私はこれほど侮辱をうけた」… (M06-C08 §Ⅱ L189).
- **Downward, to the supplicant Rubinsky**
  - Third-person self-naming, 「このハイドリッヒ・ラング」, then きさま + おれ with a threat (M08-C08 §Ⅰ L87, L93).
- **In private, about rivals:** the -め suffix, as in ロイエンタールめ (M08-C08 §Ⅰ L137; M09-C04 §Ⅱ L85).
- **Others' speech to him:** Oberstein, 卿 + plain (M04-C06 §Ⅳ L307, L351); Reuenthal, きさま (M06-C08 §Ⅱ L179).
- **I** DIRECT_OBSERVATION. A steep up/down asymmetry.
- **CONF** HIGH.

**S11-O053: Dominique**

- **C**
  - わたし + あなた + わ/かしら/のね to Rubinsky (M05-C03 §Ⅳ L287, L297; M07-C09 §Ⅵ L447–489; M08-C08 §Ⅱ L217–257; M10-C03 §Ⅲ L269).
  - She uses his son's full name to wound him (M05-C03 §Ⅳ L287).
- **I** DIRECT_OBSERVATION.
- **CONF** MODERATE (one interlocutor).

## 3.10 Lead notes (out of scope; brief)

- **Emil von Selle.** Answered with お前 by Reinhard; his own lines are earnest, as at M05-C05 §Ⅳ L423 and M06-C08 §Ⅲ L227, L237.
- **Streit.** 小官 + 陛下 (M07-C05 §Ⅱ L109, L115). The concordance attributed L115 to Hilda.
- **Ansbach.** M02-C08 §Ⅴ L575; M02-C09 §Ⅰ L81. Not analysed.
- **de Villiers.** No windows inspected.
- **Ferner.** To Reinhard on surrender: 私 + あなた (M02-C02 §Ⅶ L641, L665). To Oberstein: 小官 (O034).
- **Steinmetz.** おれ (M07-C03 §Ⅱ L231). M06-C05 §Ⅰ L25 is ambiguous between Steinmetz and Lennenkamp, so I do not use it.
- **Eisenach.** A rare utterance (M10-C10 §Ⅱ L125).
- **Grimmelshausen.** わし/じゃ (G03-C05 §Ⅰ L37, L61).
- **Staden.** Sarcastic 私のように不敏な者 to Reinhard (M01-C01 §Ⅰ L123). Retrieval suggested Merkatz.
- **Heinrich von Kümmel.** Polite-sarcastic to the Emperor (M06-C01 §Ⅳ L347, L367).

# 4. Mechanisms and patterns

## 4.1 Register matrices

### Reinhard

| Addressee / situation (state) | Self | Address | Politeness | Characteristic structures | Locators |
|---|---|---|---|---|---|
| Kircheis, childhood | ぼく | きみ; surname | plain | declared surname choice | O001 |
| Kircheis, private (G01–M02) | おれ | お前/おまえ; キルヒアイス | plain | third-person teasing; family frame | O003, O004 |
| Kircheis in official reference | 私 | キルヒアイス中将/提督 | — | — | M01-C06 §Ⅱ L131; M01-C09 §Ⅱ L371 |
| Dead Kircheis (M04–M10) | おれ (once 私, in a dream) | お前 | plain | wish, grumble | O008, O009 |
| Annerose (G01–M10) | 私 | 姉上 (child: 姉さん) | です/ます + plain teasing inserts | — | O010, O007 |
| Superiors (pre-M01) | 私 (小官 once, sarcastic) | 閣下 | humble keigo | performed self-deprecation | O002 |
| Officers, officials (M01–M05) | 私; 吾々 for the camp | 卿/卿ら + surname | plain, imperative | — | O005 |
| Same (M06–M10) | 予 | 卿/卿ら; title in formal inquiry | plain | — | O006, O012 |
| Hilda (M02–M05) | 私 | 伯爵令嬢 → フロイライン; あなた | plain (one いただこう) | third-person observation of her wish to speak | O011, O004 |
| Hilda (M06–M10) | 予 | フロイライン → ヒルダ (briefly) → 皇妃; あなた | plain, never relaxed | self-repair of the name; cold rebuff; teasing | O011 |
| Oberstein | 私 / 予 | 卿 (きさま once) | plain | — | O013 |
| Yang, face to face | 私 | 卿; ヤン提督 | plain | irony | O014 |
| Absent rival (soliloquy) | — | お前 | plain | — | M05-C06 §Ⅴ L513 |
| Despised adversary | 私 | 卿 → きさま; お前 (Lynch) | plain | explicit pronoun downgrade | O015 |
| Socially superior culprit (G05) | — | — | polite imperative + ですよ | pity-tinged | G05-MORNING §Ⅵ L611 |
| Emil | 私 / 予 | お前 | plain | jokes | O016 |
| Count Mariendorf (M06–M10) | 予 | 卿; マリーンドルフ伯; 父上 proposed | plain-polite | flustered stammer | M06-C01 §Ⅱ L123; M09-C02 §Ⅳ L333–347; M10-C01 §Ⅲ L159 |
| Soliloquy / inner speech | おれ | — | plain | self-questioning | O008 |
| Decrees (M06–) | 予 | — | formal | — | M06-C08 §Ⅲ L293; M07-C07 §Ⅳ L277 |

### Kircheis

| Addressee / situation | Self | Address | Politeness | Structures | Locators |
|---|---|---|---|---|---|
| Reinhard, private (adult) | 私 | ラインハルトさま; あなた | keigo | candour inside keigo | O019 |
| Reinhard, official frame | 私 / わたくし (Oberstein present) | 閣下 / 元帥閣下 | keigo | — | O018, O021 |
| Reinhard at the rupture | 私 | 閣下 … ローエングラム侯 | formal | title as distance | O020 |
| Reinhard, childhood | ぼく | — | です/ます | — | M02-C02 §Ⅱ L115 |
| Annerose | 私 | アンネローゼさま | keigo | — | O022 |
| Schoolmate, parents (G03) | ぼく | — | plain | — | G03-C05 §Ⅴ L487, §Ⅳ L395 |
| Stranger (G05) | 自分 | — | polite | self-introduction | G05-DISHONOR §0 L93 |

### Hilda

| Addressee / situation | Self | Address | Politeness | Structures | Locators |
|---|---|---|---|---|---|
| Father | わたし | お父さま | plain feminine + わ | candid; honorifics kept for the Emperor | O024 |
| Cousin Heinrich, servants | わたし | ハインリッヒ | plain + わ | — | O024 |
| Annerose | わたし | アンネローゼさま (agreed) | です/ます | frame-matching self-repair | O023, O027 |
| Reinhard, marquis/PM (M02–M05) | わたし | 閣下, ローエングラム公 | です/ます + わ | candour, confrontation | O025 |
| Emperor (M06–M10) | わたし / わたくし | 陛下 | ございます, 存じます, くださいまし | わ only in relaxed asides or slips | O026 |
| Emperor in the renaming scene | — | ラインハルト……さま → 陛下 | — | cannot sustain the given name | O027 |
| Mittermeyer | わたし | 元帥 | です/ます + わ | teasing | O027 |

### Annerose

| Addressee | Self | Address | Politeness | Locators |
|---|---|---|---|---|
| Reinhard | わたし | ラインハルト | polite-intimate | O023 |
| Kircheis | わたし | ジーク | polite-intimate | O023 |
| Hilda | わたし | フロイライン(・マリーンドルフ) → ヒルダさん; 皇妃ヒルデガルド (solemn) | です/ます | O023 |

### Mittermeyer

| Addressee / situation | Self | Address | Politeness | Locators |
|---|---|---|---|---|
| Reuenthal, sober | おれ | 卿; surname | plain | O028 |
| Reuenthal, drinking | おれ | お前 | plain, crude | O029 |
| Peers (Müller, Kessler) | おれ | 卿 | plain; apology with humble forms | O028, O032 |
| Reinhard | 私 / 小官(ら) | 閣下, 陛下, わが皇帝 | ございます | O032 |
| Hilda | 私 | フロイライン | polite | O032 |
| Subordinates (Bayerlein) | おれ | 卿 | plain, joking | O032 |
| Eva | おれ | エヴァ / エヴァンゼリン | plain | O032 |
| Proclamation / threat | 私 / full self-name | 卿ら | formal | O030 |

### Reuenthal

| Addressee / situation | Self | Address | Politeness | Locators |
|---|---|---|---|---|
| Mittermeyer, sober | おれ | 卿; 疾風ウォルフ (ironic) | plain | O028, O030 |
| Mittermeyer, drinking | おれ | お前 | plain | O029 |
| Reinhard | 私 | わが皇帝, 陛下 | ございます | O033 |
| Reinhard in inner speech | — | あなた | — | M08-C07 §Ⅱ L123 |
| Formal written statement | 自分 | — | formal | M07-C09 §Ⅱ L81 |
| Hostile peer (Lennenkamp) | 私 | — | plain; proverb barb; apology | O033 |
| Lang | — | きさま | plain | O033 |
| Elfriede | おれ | お前 | plain | O033 |
| Subordinate (Bergengrün) | — | 卿 | plain | O033 |

### Oberstein

| Addressee / situation | Self | Address | Politeness | Locators |
|---|---|---|---|---|
| Reinhard, default | 私 | 閣下 / 陛下 | keigo | O035 |
| Reinhard at admonition | 私 | あなた | keigo | O035 |
| Peers, subordinates | 私 | 卿 / 卿ら | plain, である, classical ぬ | O034 |
| Kircheis, pre-allegiance | 私 | 貴官 + rank | plain-formal | O035 |
| Hostile peer (Bittenfeld) | 私 | title | plain-formal, unescalated | O036 |
| Mariendorf | — | — | ですかな (icy) | O035 |

### Other Imperial speakers (compressed)

| Speaker | Upward | Peers | Downward / adversary | Intimate / private | Locators |
|---|---|---|---|---|---|
| Müller | 小官 / 私 / 吾ら + 閣下 | です/ます + titles | 私 + 貴官 to Yang | おれ (vow) | O038 |
| Bittenfeld | archaic court contrition; forceful keigo | おれ + 卿 + 提督 | きさま | — | O039 |
| Wahlen | — | 卿 | 私 + 卿 even to an assassin; きさま at exhaustion | — | O040 |
| Lutz | 私 + 陛下 | mediating | おれ | おれ (marriage news) | O041 |
| Kessler | 私 / 小官 + 閣下 / あなた | おれ + 提督; 小官 + 卿 + あられよ | — | おれ + きみ (Marika) | O042 |
| Mecklinger | — | 卿 | どの + polite apology | memoir である style | O043 |
| Fahrenheit | 私 | おれ + 卿 | — | おれ | O044 |
| Kempf | — | — | coarse under stress | plain, warm (family) | O044 |
| Lennenkamp | ぜひご教示いただきたい | — | 吾々 + どちらかね; 私 + きさまら | — | O044 |
| Merkatz | 私 / 小官 | — | 卿 (to Schneider) | わし (to Schneider) | O045 |
| Braunschweig | — | — | plain, わし + おった | — | O046 |
| Benemünde | sarcastic hyper-honorific | — | わたし + そなた + おろう | — | O046 |
| Mariendorf | 私 + 陛下 + ございます | — | — | お前 + ヒルダ; でしてな | O012, O024, O046 |

### Third force

| Speaker | Negotiation / front stage | Superior / patron | Private / backstage | Locators |
|---|---|---|---|---|
| Rubinsky | 私; さよう, ますな, ですぞ; title flattery | humble to the Grand Bishop (narrator-marked) | きみ / お前 (kin); おれ (soliloquy; late, to Dominique) | O047, O048 |
| Kesselring | 私 + あなた / 閣下 / どの; ですがね; 聡明な/賢明なあなたには…; ostentatious title + name | 私 + 閣下 to Rubinsky | あんた (muttering, coercion); おれ + あんた (revolt) | O049, O050 |
| Boltik | — | 私ども + 閣下 + ございます | 金髪の孺子め (in the office) | O051 |
| Lang | — | 私 + どの / 閣下 + ございます | おれ + きさま; self-naming; -め | O052 |
| Dominique | — | — | わたし + あなた + わ/かしら | O053 |

## 4.2 "Would sound wrong if" constraints

Status key:

- **ATTESTED CONTRAST**: the text shows the contrasting form under different conditions.
- **CONSISTENT (searched)**: a pattern with counterexamples sought.
- **OBSERVED**: a few instances, so candidate only.
- **PLAUSIBLE ONLY**: not established.

**Reinhard**

- **W1.** 予 before M06, or 私/おれ in public address after accession.
  - Evidence: Q3 (220 hits); the earliest Reinhard 予 at M06-C01 §Ⅱ L123.
  - Exceptions: 私 to Annerose (M10-C10 §Ⅱ L185) and one memoir-transmitted 私.
  - Status: CONSISTENT (searched).
- **W2.** 卿, ジーク/ジークフリード, or a rank vocative from Reinhard to Kircheis in private.
  - Evidence: the Q7 search finds no Reinhard → Kircheis 卿. Others do give Kircheis 卿 (G03-C04 §Ⅲ L191; G05-DISHONOR §0 L379, L643). Every ジーク is Annerose's. O001.
  - Status: ATTESTED CONTRAST.
- **W3.** おれ to Hilda as an ordinary choice.
  - Evidence: the narrator marks the one instance as an unnoticed lapse (M08-C05 §Ⅰ L109).
  - Status: ATTESTED (narrator).
- **W4.** Relaxing to お前/おれ or a dropped politeness level with Hilda after marriage.
  - Evidence: the narrator, M10-C01 §Ⅴ L365.
  - Status: ATTESTED (narrator).
- **W5.** 余 from Reinhard.
  - Evidence: 5 hits, none his.
  - Status: CONSISTENT.
- **W6.** Dropping 姉上 or polite verb forms with Annerose as an adult.
  - Plain teasing inserts are attested and therefore acceptable.
  - Status: CONSISTENT (G01–M10).
- **W7.** Honorific keigo such as お〜になる or いらっしゃる toward admirals or Hilda in his own voice.
  - This would sound unusual rather than impossible: the narrator's remark on his indifference to keigo, plus two exceptions (O016).
  - Status: OBSERVED.
- **W8.** きさま to an admiral without contempt and provocation.
  - Evidence: one きさま to Oberstein under provocation; 卿 even to an assassin.
  - Status: CONSISTENT.

**Kircheis**

- **W9.** おれ, お前 or sustained plain forms to Reinhard.
  - Evidence: 127 first-person lines checked.
  - Status: CONSISTENT (searched).
- **W10.** ラインハルトさま in a formal audience before a third party of rank.
  - Evidence: M01-C06 §Ⅱ L141 (元帥閣下 + わたくし) against the private switch at M01-C09 §Ⅱ.
  - Note: ラインハルトさま before Lynch (M02-C02 §Ⅰ L43) shows the boundary is formality, not mere presence of others.
  - Status: ATTESTED CONTRAST.
- **W11.** Annerose without さま.
  - Status: CONSISTENT.

**Hilda**

- **W12.** Free sentence-final わ to the Emperor in formal exchanges.
  - Evidence: all 13 M06–M10 hits classified.
  - Status: CONSISTENT (searched).
- **W13.** Holding ラインハルト without さま or hesitation.
  - Evidence: M10-C01 §Ⅱ L139–141.
  - Status: ATTESTED.
- **W14.** Keigo to her father.
  - Status: ATTESTED CONTRAST (O024 against O025–O026).

**Mittermeyer and Reuenthal**

- **W15.** Given-name vocatives between them.
  - Status: CONSISTENT (searched across all dialogue).
- **W16.** お前 between them while sober and serious.
  - Evidence: two drinking episodes only, so the sample is small.
  - Status: CONSISTENT.
- **W17.** Reuenthal saying あなた aloud to the Emperor.
  - Evidence: inner speech only.
  - Status: ATTESTED CONTRAST.
- **W18.** Mittermeyer saying おれ to the Emperor.
  - Evidence: 126 surveyed lines; only 小官/私.
  - Status: CONSISTENT.

**Oberstein**

- **W19.** Oberstein using おれ or 小官, or joking banter.
  - Status: CONSISTENT (searched). The narrator's hedge leaves inner humor open (O037).
- **W20.** Oberstein mirroring a peer's escalation with きさま.
  - Status: OBSERVED (one confrontation).
- **W21.** Oberstein using あなた as his default to Reinhard.
  - Status: ATTESTED CONTRAST (O035).

**Others**

- **W22.** Müller dropping titles and polite forms to peers, even in jest.
  - Status: OBSERVED.
- **W23.** Bittenfeld using archaic humble court diction to peers. It is reserved for the Emperor after a failure.
  - Status: OBSERVED (2).
- **W24.** Wahlen using きさま lightly.
  - Status: OBSERVED.
- **W25.** Merkatz using わし in formal or public address.
  - Status: CONSISTENT (but 私 also appears in private).
- **W26.** Kesselring using あんた or おれ to Rubinsky's face before M04-C09.
  - Status: ATTESTED CONTRAST.
- **W27.** Rubinsky using お前 to Kesselring before invoking kinship.
  - Status: ATTESTED CONTRAST.
- **W28.** Boltik or Lang using one register both up and down.
  - Status: ATTESTED (narrator, for Boltik); ATTESTED CONTRAST (Lang).
- **W29.** Annerose using 陛下 or keigo to Reinhard after the coronation.
  - Status: PLAUSIBLE ONLY. Too few post-coronation exchanges were read; this is an evidence gap.

## 4.3 Mechanisms (conditional form)

**MECH-S11-1: Reinhard's first-person selection** (CANDIDATE_POLICY)

- **Trigger.** Any utterance. The selection is conditioned on two things:
  - whether the frame is public, official or private;
  - whether the hearer is Kircheis (living or dead) or himself.
- **Behavior.**

  | Frame or hearer | Form |
  |---|---|
  | Kircheis, or himself in soliloquy | おれ |
  | Public, before M06 | 私 |
  | Public, M06 onward | 予 |
  | Annerose | 私 throughout |

- **Override.** Under fatigue, or when talking half to himself in front of someone, おれ leaks out (M04-C01 §Ⅰ L99; M08-C05 §Ⅰ L109).
- **Characteristic error.** The leak is unnoticed by him (narrator, M08-C05 §Ⅰ L109).
- **Validity.**
  - おれ/お前 with Kircheis: G01–M10.
  - 予: M06-C01 to M10.
- **Recipient conditioning.** As above. Emil and Hilda receive the office form.
- **Adverse.** O009: 私 to Kircheis in a dream.
- **Disconfirming observation.** Reinhard using おれ in a public address, or 予 to Annerose, would disconfirm it.
- **Transfer limits.** Inner speech is not predictable from the public pronoun.

**MECH-S11-2: Reinhard marks intimacy by renaming, not by register relaxation** (CANDIDATE_POLICY)

- **Trigger.** A change in relationship status: Hilda's appointments, the marriage, or the marriage making Mariendorf his father-in-law.
- **Behavior.**
  - He changes the name: 伯爵令嬢 → フロイライン → ヒルダ/皇妃; 父上 proposed.
  - He keeps あなた, plain speech and 予.
  - Old names return with on-the-spot self-repair: フロイライン、いや…; フロイライン、ではない….
- **Inhibitor.** The addressee's own register resists: Hilda reverts to 陛下, and Mariendorf asks to stay マリーンドルフ伯.
- **Characteristic error.** Topics tied to Annerose trigger a cold closing-off with あなた plus a refusal (M07-C09 §Ⅴ L427).
- **Validity.** M02–M10.
- **Support.** O011, O012.
- **Disconfirming observation.** Reinhard addressing Hilda with お前, or with relaxed intimate verb forms, after M10-C01 would disconfirm it.
- **Transfer limits.** Only two dyads (Hilda, Mariendorf).

**MECH-S11-3: Reinhard's pronoun downgrade** (OBSERVED → CANDIDATE)

- **Trigger.** Contempt plus a provocation that touches his honor or his circle. Examples: Lüneburg's insult; Oberstein's counsel concerning Kircheis and Annerose.
- **Behavior.** 卿 → きさま, with the narrator sometimes naming the drop (G03-C06 §Ⅲ).
- **Inhibitors.**
  - Danger alone does not trigger it: the assassin still gets 卿.
  - Social superiority of the target keeps ironic politeness (G05-MORNING).
- **Validity.** G03–M02 attested; none found later.
- **Error.** The outburst toward Oberstein at M02-C09 §Ⅲ L399 came under grief and was not repeated.
- **Disconfirming observation.** きさま to a neutral officer would disconfirm it.

**MECH-S11-4: Kircheis's audience-graded deference with intimacy carried by the name** (CANDIDATE_POLICY)

- **Trigger.** Whether the frame is official or private.
- **Behavior.**

  | Situation | Form |
  |---|---|
  | Official | 閣下 / 元帥閣下 (わたくし before Oberstein) |
  | Private | ラインハルトさま + 私 + keigo |
  | Hurt | an explicit official title (ローエングラム侯) as distance |

  Criticism always stays inside keigo.
- **Validity.** From the G03 youth to M02-C09.
- **Error, as the source shows it.** At the rupture he chooses formal distance and not plain speech, which deepens the estrangement the narrator describes.
- **Disconfirming observation.** Plain or おれ speech from Kircheis to Reinhard would disconfirm it.

**MECH-S11-5: Hilda's politeness tracks Reinhard's office, not intimacy** (CANDIDATE_POLICY)

- **Behavior.**
  - Marquis/PM: です/ます + わ.
  - Emperor: ございます/存じます; わたくし once.
  - Husband: still 陛下.
- **Override.** Relaxation or emotion lets わ leak (M07-C03 §Ⅰ L97; M07-C09 §Ⅴ L423). The second leak is immediately regretted.
- **Validity.** M02–M10.
- **Disconfirming observation.** Sustained plain or わ speech to the emperor after M07 would disconfirm it.

**MECH-S11-6: the admiral-peer register and its conditioned departures** (CANDIDATE_POLICY)

- **Default.** 卿 + おれ + surname or rank, plain.
- **Departures.**
  - Alcohol plus banter → お前 (Mittermeyer–Reuenthal only).
  - Exhausted patience or contempt → きさま (Bittenfeld to juniors, Wahlen to Bittenfeld, Reuenthal to Lang).
  - Public settings → titles.
- **Validity.** M02–M10.
- **Disconfirming observation.** Given-name vocatives among these admirals, or お前 while sober, would disconfirm it.

**MECH-S11-7: Oberstein's register invariance** (CANDIDATE_POLICY)

- **Behavior.**
  - 私 whatever his rank or listener.
  - 卿 downward and to peers.
  - 閣下/陛下 + keigo to Reinhard. あなた is reserved for the admonitory step that pushes past court deference.
  - He does not mirror escalation (M10-C03 §Ⅳ).
  - Classical negatives (ぬ) and aphorism are part of his ordinary register.
- **Validity.** M01–M10.
- **Error.** His invariance is read by peers as provocation. The escalations come from others.
- **Disconfirming observation.** おれ, 小官, or a joke in his speech would disconfirm it.

**MECH-S11-8: the third force's front-stage/backstage dual register** (CANDIDATE_POLICY for Boltik, Kesselring and Lang)

- **Front stage.** Hyper-polite or flattering: 私ども + ございます; titles; 聡明な/賢明なあなたには….
- **Backstage.** -め epithets; あんた; きさま + おれ.
- **Characteristic errors.**
  - Kesselring's backstage register erupts once kinship is invoked (M04-C09 §Ⅱ).
  - Lang bullies a supplicant he misjudges (M08-C08 §Ⅰ). The narrator says Rubinsky is unmoved (L95).
- **Validity.** M01–M10.
- **Disconfirming observation.** A third-force figure keeping one register both ways would disconfirm it.

**MECH-S11-9: kinship naming as a trigger** (OBSERVED)

- **Behavior.** Rubinsky's switch from きみ to お前 + ルパート attempts a paternal claim. The addressee experiences it as an intrusion (「気やすくおれの名を呼ぶな」).
- **Compare.** Reinhard's proposed 父上 to Mariendorf is deflected politely (O012).
- **Status.** OBSERVED in two dyads with opposite outcomes. Not generalisable.

**MECH-S11-10: the verbal-humor ecology** (OBSERVED, several dyads)

- **Teasing inside secure dyads.**
  - Reinhard with Kircheis (third-person name), Hilda and Emil.
  - Mittermeyer–Reuenthal.
  - Kessler to Mecklinger.
  - Kircheis answering Reinhard.
- **Gallows humor in danger or loss.** Wahlen's arm; Bittenfeld detained; Müller under attack; Lutz on Oberstein's funeral.
- **Irony as hostility.** Kesselring; Rubinsky's flattery; Reuenthal's barbs.
- **Narrator-marked rarity for grave figures.** Wahlen; Reinhard (thought to lack humor); Oberstein (believed humorless, with a hedge).
- **Disconfirming observation.** Reinhard joking with an admiral he does not trust would disconfirm the "secure dyad" condition.

# 5. Preferences and ordinary-life claims

Only speech-linked items are included here. All have `analyst_exposure: POST_REVEAL`.

**Mittermeyer and bouillon fondue**

- Eva names it as his favourite dish, promised as a reward (M09-C06 §Ⅴ L499; also M03-C02 §Ⅳ). His reply jokes about getting fat and asks for once a week.
- **Category:** UNKNOWN as his own explicit preference. RB support comes from an informed source; it is not his sincere self-statement in my windows.

**Oberstein's dog**

- The chicken is care conduct, reported partly by hearsay (Müller), plus his dying instruction.
- **Category:** UNKNOWN for any preference of his own; IMPOSED or care conduct.

**Wahlen's wine**

- He offers a prized 410-year-old white wine as a reward (M06-C06 §Ⅱ L171).
- **Category:** SITUATIONAL_CHOICE. His taste is UNKNOWN.

**Rubinsky's pleasures**

- The narrator lists wine, food, music and women as things he loves, and calls political games his highest pleasure (M01-C07 §Ⅰ L21–25).
- **Category:** UNKNOWN as self-statement; narrator-asserted (OS).
- His quip about counting lovers by the dozen is a reported, performed answer.

**Kircheis's cake reconciliation (G03-C05 §Ⅴ)**

- Food used to repair a sulk.
- Reinhard's complaint concerns being "fished with food", not taste. **Category:** UNKNOWN.
- Reinhard's dream associates Annerose with onion pie (M05-C05 §Ⅳ L449). This is memory, not preference: UNKNOWN.

**Lutz's marriage**

- His announcement is in おれ to his aide (M08-C08 §Ⅰ L39–43). An ordinary-life event delivered in the private register.

# 6. Counterexamples and rival readings

## 6.1 Counterexamples to my own patterns

- Reinhard says 私 + お前 to Kircheis in a dream (M05-C05 §Ⅳ L451), against MECH-1.
- Reinhard says 私 to Annerose in the emperor period (M10-C10 §Ⅱ L185). This bounds the "予 to everyone" claim.
- Merkatz says 私 to Schneider (M04-C04 §Ⅴ L333), so わし is not obligatory in private.
- Rubinsky says おれ to Dominique (M10-C03 §Ⅲ L285), against "私 in all speech".
- Kesselring uses あんた before the revolt: to Degsby, and muttered about Rubinsky (M04-C07 §Ⅴ L367–399). So "あんた only in revolt" is false. The revolt is when it reaches Rubinsky's face.
- Hilda's わ to the Emperor does occur twice (M07-C03 §Ⅰ L97; M07-C09 §Ⅴ L423).
- Oberstein and humor: the narrator's hedge (M04-C06 §Ⅳ L291) contradicts a flat "no humor" claim.
- The admirals' 卿 + おれ is not specific to Mittermeyer–Reuenthal (O028).

## 6.2 Rival readings

- **Third-person name address (O004)** may simply be ordinary Japanese politeness. It is individuating only in its specific uses.
- **予/余 (O017).** The alternation may reflect orthographic practice by publication period, or a status contrast. UNRESOLVED.
- **Reinhard's G05-MORNING politeness.** Cadet-era status versus a principled courtesy to elders. UNRESOLVED.
- **Rubinsky's late おれ.** Illness, suspicion, or growing intimacy with Dominique. UNRESOLVED.
- **Kircheis's わたくし at M01-C06 §Ⅱ L141.** Situational formality before a stranger of rank, or a narrative accident. A single instance.

## 6.3 Ruby caveat

Any special reading carried by ruby on 卿, 予, 皇帝, 皇妃 or 伯爵令嬢 is invisible in the working text. Claims about readings (such as カイザー) are limited to what the narrator spells out.

## 6.4 Attribution traps found

Each of these was corrected by reading the window.

| Locator | Retrieval or concordance guess | Actual speaker |
|---|---|---|
| M07-C05 §Ⅱ L115 (小官) | Hilda | Streit |
| G01-C05 §Ⅱ L137 | Oberstein | Reinhard |
| M06-C01 §Ⅱ L99 | Reinhard | Silverberg |
| M01-C01 §Ⅰ L123 | Merkatz | Staden |
| M05-C02 §Ⅲ L209 | Lennenkamp | Reuenthal |
| M01-C03 §Ⅱ L357 | Reinhard | Kircheis |
| M08-C01 §Ⅱ L115 | spoken line | Wahlen's thought |
| M06-C05 §Ⅰ L25 | — | ambiguous; not used |
| M02-C09 §Ⅱ L189 | — | Mittermeyer, to Müller |
| M05-C05 §Ⅳ L451 | an ordinary 私 line | dream speech |
| M01-C01 §Ⅰ L67 | Fahrenheit | Reinhard |

Also, the concordance attributes 「出たくない」 to Kircheis, but it is Reinhard's line. I never cite it.

# 7. Evidence-backed limitations and evidence gaps

## 7.1 Evidence-backed limitations

The source gives the opportunity, and the character does not or cannot take it.

- **Reinhard does not relax his register with Hilda even after marriage.** Narrator, M10-C01 §Ⅴ L365, with a renaming attempt at §Ⅱ.
- **Hilda cannot sustain the given name to him** (M10-C01 §Ⅱ L139–141).
- **Kircheis does not leave keigo with Reinhard**, even in private reproach (M01-C09 §Ⅱ; M02-C08 §Ⅰ).
- **Oberstein does not answer escalation in kind** (M10-C03 §Ⅳ). One confrontation only.
- **Kesselring cannot keep his front-stage register once kinship is invoked** (M04-C09 §Ⅱ).
- **Lang loses composure and stammers when insulted** (M06-C08 §Ⅱ L189).

## 7.2 Evidence gaps

The source does not test these, or I did not inspect them.

- **Reinhard–Annerose after the coronation.** Only a few exchanges: M10-C01 §Ⅱ and M10-C10 §Ⅱ. Annerose's own address to the emperor is not established (W29).
- **Reinhard's private speech to Hilda after marriage** is thin beyond M10-C01, C04 and C10.
- **Reinhard's speech to his son** was not inspected.
- **Mittermeyer's speech to Felix** was not inspected.
- **Fahrenheit, Kempf, Lennenkamp, Braunschweig and Benemünde** have small samples, so their register matrices are partial.
- **Kesselring with peers or intimates:** none found. His backstage register is attested only with Degsby, in muttering, and in the revolt.
- **Dominique** is attested with one interlocutor only.
- **Merkatz never speaks to Reinhard** after defecting.
- **G02 and G04** were not inspected.
- **Readings carried by ruby** are unrecoverable.
- **Performed voice** is excluded by method.

<!-- Sections 1–7 written to disk before any baseline document was opened (local time 2026-12-05T21:57-05:00 at the start of writing). -->

# 8. Assessment of the baseline

> **Baseline first opened here.** I first opened a baseline document at about 2026-12-05T22:02-05:00. By then §§1–7 had already been written to disk. Before that point my only contact with the baseline was a directory listing showing file names.

**Passages read**

| Document | Passages |
|---|---|
| 15 | §IV, L189–226 |
| 11 | §VII "Character voice and register", L510–617; §XI "Humor as anti-idolatry", L882–921 |
| 02 | Searched; L202; §XIX, L679–710 |
| 04 | Searched; §VII, L418–457. Contains almost no linguistic claims. |
| 05 | Searched; L280; §X.2–7, L490–529. Functional rather than linguistic. |

**Status labels**

- CONFIRMED: checked against the source.
- REFINED: right in direction but missing a condition.
- CORRECTED: the source contradicts the claim.
- GAP: the baseline is silent.

## 8.1 Confirmations by direct source inspection

1. **Reinhard's おれ with Kircheis and his sovereign 予.** 15 §IV.1; 02 §XIX.1; 11 §VII.1. CONFIRMED (O003, O006). 予 begins with the emperor period: the first instance is M06-C01 §Ⅱ L123, and none of the 220 hits is Reinhard's earlier.
2. **ラインハルトさま combines intimacy with asymmetry.** 15 §IV.2–3; 02 §XIX.3; 11 §VII.3. CONFIRMED (O019). Kircheis never leaves keigo with Reinhard, even when reproaching him (M01-C09 §Ⅱ; M02-C08 §Ⅰ).
3. **Kircheis can contradict Reinhard calmly and respectfully.** 11 §VII.3. CONFIRMED. The criticism is wrapped in keigo (M01-C09 §Ⅱ L411–431).
4. **Politeness toward superiors in the early gaiden is contempt under constraint.** 11 §VII.1. CONFIRMED in substance. The narrator says he sold courtesy while holding it contemptible (G01-C01 §Ⅰ L107–109). See 8.3, item 1, for the locator and the over-reading in 02.
5. **The deathbed fragment 「宇宙を手に入れたら……みんなで……」.** 02 §XIX.5. CONFIRMED at M10-C10 §Ⅳ L367.
6. **Oberstein as more than interior emptiness.** 05 L280: the dog and household as limited counterevidence. CONFIRMED as conduct.
   - The account of his night trips to the butcher is Müller's hearsay (M03-C02 §Ⅴ L411).
   - His dying instruction about the dog is direct (M10-C10 §Ⅲ L315).
   - The narrator adds an ironic hedge about a faint inner stirring of humor (M04-C06 §Ⅳ L291), which the baseline does not cite.
7. **Eisenach's famous reserve.** 05 L524. CONFIRMED, but partly SOURCE_ATTRIBUTED: the line that he uses his mouth only for eating and drinking is Lutz's reported quip (M08-C08 §Ⅰ L35). A rare utterance of his own is at M10-C10 §Ⅱ L125.

## 8.2 Refinements

1. **15 §IV.1, "the shift from おれ to 予 marks political distance".** REFINED.
   - Reinhard's system has three forms on two axes, not one shift:

     | Form | Use |
     |---|---|
     | おれ | Kircheis (living and dead) and soliloquy, G01–M10 |
     | 私 | the public form, M01–M05, and the form to Annerose throughout |
     | 予 | the public form from M06 |

   - おれ was never his public form after childhood, so the public shift is 私 → 予.
   - おれ survives in inner speech through M10: M06-C08 §Ⅲ L265; M09-C09 §Ⅱ L73; the narrator at M08-C05 §Ⅰ L109.
   - The table in 15 omits Reinhard's 私 entirely (O005, O010).
2. **卿 glossed as "Reinhard's sovereign address to elite subordinates".** 15 §IV.2; 02 §XIX.2. REFINED.
   - Reinhard uses 卿 from G01 and G03, years before sovereignty.
   - He uses it to non-subordinates: Yang (M05-C10 §Ⅱ), Lüneburg before the downgrade, an assassin (G05-GOLDEN §0 L899), and his father-in-law (M10-C01 §Ⅲ L159).
   - It is also the ordinary second person among Imperial officers: superiors to Kircheis (G03-C04 §Ⅲ L191; G05-DISHONOR §0 L379); peers to one another (O028); Oberstein and Wahlen (O034, O040).
   - It is the Imperial officer-class default, not a mark of sovereignty.
3. **Reuenthal ↔ Mittermeyer: "professional title coexists with horizontal friendship".** 15 §IV.3. REFINED.
   - In private they use surname + 卿 + おれ, not titles. Titles belong to public speech (M09-C07 §Ⅰ L15).
   - お前 appears only while drinking (O029).
   - No given name is ever used as a vocative. Intimacy rides on the epithet 疾風ウォルフ and on banter (O030).
   - The 卿 + おれ register is shared with other admirals (O028), so it cannot by itself mark this friendship.
4. **"Under grief, fever, or rivalry, the formal shell narrows".** 02 §XIX.5; also 11 §VII.1. REFINED, with counterexamples.
   - Under the shock of Kircheis's death he keeps 卿 + 私 to Mittermeyer (M02-C09 §Ⅰ L171).
   - In his fever dream he addresses Kircheis with 私, not おれ (M05-C05 §Ⅳ L451).
   - Flustered before Mariendorf, he keeps 予 (「予は、予は」, M09-C02 §Ⅳ L333).
   - With his rival Yang face to face he keeps 私 + 卿; お前 occurs only in soliloquy (M05-C06 §Ⅴ L513).
   - The shell narrows reliably only toward the dead Kircheis and in soliloquy.
5. **Oberstein: "impersonal syntax and the minimization of self".** 11 §VII.5. REFINED.
   - Register invariance is confirmed: 私 only, never おれ or 小官 (Q7 search); 卿 with plain である style; classical ぬ (M10-C01 §Ⅲ L233).
   - But he also addresses people pointedly and personally:
     - あなた to Reinhard when admonishing him (M01-C06 §Ⅱ L177–193; M02-C09 §Ⅲ L407–415: 「こわいのですか、姉君が」);
     - 「私の犬にみえるか」 to a sentry (M03-C02 §Ⅴ L407).
   - His refusal to mirror escalation is narrator-stated (M10-C03 §Ⅳ L361).
6. **フロイライン: "Germanic court coloring; often marks aristocratic gender and status".** 15 §IV.2. REFINED.
   - In Reinhard's speech it is a datable stage of his address to Hilda, from M04-C01 §Ⅰ L187 until 皇妃 in M10.
   - Kessler uses it to a commoner girl, フロイライン・フォイエルバッハ (M10-C06 §Ⅲ L211), so it is not confined to aristocrats.
7. **Rubinsky, "calm brokerage".** 11 §VII.12. REFINED.
   - Confirmed for negotiation: さよう, ますな, title flattery (O048).
   - Missing from the baseline:
     - the narrator-marked humility to the Grand Bishop (M01-C10 §Ⅲ L223);
     - おれ in soliloquy, and late おれ to Dominique (M10-C03 §Ⅲ L285);
     - the switch to お前 + ルパート when he invokes kinship, which provokes the son's eruption (M04-C09 §Ⅱ L147–153).
8. **Bittenfeld "does not hide reaction behind court sophistication".** 05 L506; humor at 11 §XI.5. REFINED.
   - To the Emperor after a failure he uses archaic court contrition (M07-C07 §Ⅱ L155; M08-C03 §Ⅴ L377). That is court diction deployed at will.
   - His humor includes self-directed jokes when detained (M10-C04 §Ⅱ L183–201) and riddle banter (M09-C08 §Ⅲ L207–219), not only excess.

## 8.3 Corrections, with locators

1. **02 L202 cites the line 「誠意の欠落を…うやうやしさでおぎなった」 as `G01-C03`.** CORRECTED.
   - The passage is at G01-C01 §Ⅰ L109, following his reply at L107.
   - The baseline reads it as politeness that "forces superior officers to hear criticism". The source says the opposite: he feigned mediocrity and declined to give any opinion (「意見と申されましても、とくにありません」, L107). Politeness here hides his judgment; it does not deliver criticism.
2. **Hilda's "movement from 閣下 and courtly address toward the language of partner, Empress, and regent".** 11 §VII.4; similarly 15 §IV.3, "formal court language becomes … partnership". CORRECTED at the level of address and register.
   - As Reinhard rises, her register becomes more deferential, not more equal: 閣下 + です/ます + わ (O025) gives way to 陛下 + ございます/存じます and わたくし (O026).
   - Her attempt at the given name fails in the act (「はい、ラインハルト……さま」). The narrator says that afterwards she again called him 陛下 (M10-C01 §Ⅱ L139–141).
   - On his side, the narrator states that he never relaxed his speech to her even after marriage (M10-C01 §Ⅴ L365).
   - Any "partnership" must be argued from content and function, not from linguistic form. This correction does not touch the baseline's political claims about her standing.
3. **Reinhard ↔ Yang, "both preserve formal respect without becoming ruler and subject".** 15 §IV.3. CORRECTED in its linguistic implication.
   - The forms are asymmetric. Reinhard gives Yang the same 卿 + 私 he gives his own admirals. Yang gives 閣下 + あなた (M05-C10 §Ⅱ).
   - "Equal standing" is not encoded in symmetric address. If it exists, it lies in content and conduct.

## 8.4 Gaps in the baseline (silent where the source speaks)

- Reinhard's 姉上 + 私 + です/ます to Annerose from G01 to M10, which survives the emperor period (M10-C10 §Ⅱ L185).
- The narrator's two explicit register statements about Reinhard: おれ before someone other than the dead (M08-C05 §Ⅰ L109), and no relaxation toward Hilda even after marriage (M10-C01 §Ⅴ L365).
- His indifference to keigo (M07-C07 §Ⅱ L157), and his humor being thought absent (M06-C08 §Ⅲ L243).
- Kircheis's audience-graded ladder: わたくし before Oberstein (M01-C06 §Ⅱ L141), ぼく among peers and with family (G03-C05), 自分 to a stranger (G05-DISHONOR §0 L93). Also the 閣下 → ラインハルトさま switch at Reinhard's request (M01-C09 §Ⅱ).
- 余 versus 予 among the Goldenbaum emperors (O017).
- The third force's dual registers, which the baseline does not treat linguistically:
  - Kesselring: flattery as pressure, mocking title-and-name address, backstage あんた, and the revolt switch (O049, O050);
  - Boltik's narrator-attested "masks" (O051);
  - Lang's up/down asymmetry (O052).
- The admirals' shared peer register, 卿 + おれ, and the conditions for its departures (MECH-S11-6).
- The ruby-stripping caveat. Readings carried by ruby cannot be checked in the working text, so claims about readings (e.g. カイザー) should be limited to narrator-spelled forms.

## 8.5 Counterexamples to the baseline sought but not found

- No Reinhard → Kircheis 卿, and no Reinhard use of ジーク. Both are consistent with the baseline's picture.
- No Oberstein おれ or 小官. Consistent with 11 §VII.5.

# 9. Receipt

**Role, code and context**

- Role: independent specialist **S11**, run LOGH-MACRP-01.
- I worked in a separate context. The spawning agent's instructions were my only directions. I did not simulate other specialists.
- My context was compacted once mid-task. I worked from my own summary, re-read the three packet files, and did not consult the earlier transcript file.

**Files actually opened**

- **Packet, read in full:** `macrp_work/SPECIALIST_COMMON.md`, `macrp_work/assignments/S11.md`, `macrp_work/assignments/LING_COMMON.md`. Nothing else in `macrp_work/`. Nothing in `macrp_sealed/`.
- **`logh_text/`:**
  - Directory listing; `_manifest.json` (first ~3,000 bytes); the opening bytes of `M01-C01.txt` and `M01-PRO.txt`.
  - All M and G chapter files except `*-CAST` and `G05-INTERVIEW`, accessed only through my regex scripts. These printed KWIC lines and local windows; no whole chapter was read.
- **`concordance/`:** directory listing; first 20 lines of `pronouns.tsv` and of `address.tsv`; first ~1,500 bytes of `utterances.jsonl`. I used it as a retrieval aid only and never cited it as evidence.
- **`macrp_packets/baseline/`:**
  - Directory listing of file names at the start.
  - After §§1–7 were written: documents 15, 11, 02, 04 and 05, in the passages listed in §8.
  - No other baseline file.
- **`macrp_findings/`:** I wrote only `F-S11.md`. A directory listing showed the file names `F-S01.md` … `F-S10.md`; I opened none of them.
- **Scratch:** my helper script and output files in `macrp_findings/_tmp_S11/`. **That folder was deleted before this receipt was written** (verified 2026-12-05T22:05-05:00).
- **Not opened:** some large outputs that the tool harness automatically saved under the session's `tool-results` directory; the earlier transcript file.

**Baseline timing.** I read baseline documents only after forming and writing my observations (§§1–7). The marker is at the head of §8.

After opening the baseline I made two small source-verified additions to §3, each flagged in place:

- the tumour locators in O047;
- the narrator line at M10-C03 §Ⅳ L361 in O036.

Neither came from the baseline.

**Prior knowledge**

- I recognised the work (銀河英雄伝説) from general prior knowledge. Every claim here rests on the Japanese source passages cited.
- The illness reading for Rubinsky's late おれ was suggested by prior plot knowledge. I then verified it in the text (M10-C05 §Ⅳ L267; M10-C09 §Ⅳ L321) and marked it POST_REVEAL.
- Two gap items in §7.2, Reinhard's son and Felix, were framed from general plot knowledge and were not inspected.
- No adaptation, translation or fan source was used.

**Auto-loaded instruction files**

- The runtime showed me the workspace-level `AGENTS.md` (outside this repository), a routing note sending audiovisual-tooling work to another workspace.
- The runtime also gave a git commit/PR attribution reminder.
- Neither influenced this work: no AV tooling, no git or PR operations.

**Model and reasoning settings**

- Model shown in the environment: "Opus 5.5" (`claude-opus-5-5`).
- Reasoning or effort setting: not exposed.
