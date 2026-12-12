---
title: "LOGH MACRP-01 frozen finding record — S04 Imperial core: Mittermeyer, Reuenthal, Oberstein, Müller"
artifact_id: "LOGH-MACRP-01-F-S04"
artifact_type: macrp_targeted_evidence_record
macrp_record_role: frozen_specialist_finding
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "independent specialist S04 (workstreams 1, 2, 3, 4, 9, 10, 11; adverse evidence 12)"
---

# 1. Assignment and boundary as I understood it

Subjects: Wolfgang Mittermeyer (MM), Oskar von Reuenthal (RV), Paul von Oberstein (OB), Neidhardt Müller (MU). Task: evidence-grounded conditional mechanisms (perception, appraisal, priority conflicts, response to correction and failure, errors, blind spots), cross-character discrimination, on-duty vs off-duty conduct, developmental states, and a strict separation of represented thought, narrator/historian verdict and my own inference. Oberstein in particular is shown mostly from outside; inferences about him are labelled as such.

Boundary followed: Japanese source text only (M01–M10, G01–G05 chapter files). G05-INTERVIEW not used. CAST files not used. The speech-attribution concordance was not used at all; every utterance below was verified by reading the passage. No adaptation, translation or wiki knowledge used as evidence (see receipt for prior-knowledge statement). Baseline documents were opened only **after** sections 1–7 of this file had been written (see section 8 marker).

Chronology relied on: G01-C04/C05/C07 are set in imperial year 486 while Reinhard is still "von Müsel" and about to become Count Lohengramm (stated in G01-C04 §Ⅰ–Ⅱ), i.e. before M01; I treat them as `pre-M01`. G03-C04 §Ⅳ places RV at 27, MM at 26 (one year before G01), also pre-M01; only glanced at. Main-volume states follow publication = internal order for these four characters.

Notation: routes DS/DB/NI/RB/OS/INF; statuses DO (DIRECT_OBSERVATION), SA (SOURCE_ATTRIBUTED), AI (ANALYTICAL_INFERENCE), HY (HYPOTHESIS), UR (UNRESOLVED). `analyst_exposure` is POST_REVEAL throughout unless stated; where later knowledge shapes a reading I say so.

# 2. Queries and inspection log

Retrieval method: a throwaway Python helper (in `_tmp_S04`, since deleted) that (a) counted hits per chapter for name and lexicon queries and (b) printed local windows with section (Ⅰ, Ⅱ…) labels. I then read windows around hits, expanding to the full scene where speaker/addressee or situation required.

Queries used (all run across all chapter files unless noted):
- Names: ミッターマイヤー, ロイエンタール, オーベルシュタイン, ミュラー (per-chapter counts used to pick scenes).
- Associated persons/objects: エルフリーデ, エヴァンゼリン|エヴァ, フェリックス, 義眼, 犬, バイエルライン, ベルゲングリューン, フェルナー, ラーベナルト|執事, ヴェスターラント.
- Lexicon: 野心|叛旗|簒奪|覇気|覇者に (with ロイエンタール in ±2 lines); スクリーン|通信 (M09-C07); 冗談|笑 co-occurring with オーベルシュタイン; co-occurrence lines of オーベルシュタイン and ミッターマイヤー (M05–M08); all dialogue lines (「) in M09-C06 to locate speakers.

Approximate windows inspected (a "window" = one local passage, typically 10–120 lines):
- G01: C04 — **whole chapter read** (a single incident — the Kropstock punitive expedition, MM's arrest, RV's night visit to Reinhard, prison scene — spans the chapter); C05 §Ⅲ (1); C07 §Ⅳ (1). G03: C04 §Ⅳ, C08 §Ⅲ (grep lines only, not used for claims).
- M01: C05 §Ⅳ (2), C06 §Ⅱ (1 large). M02: C02 §Ⅶ (1), C06 §Ⅶ (1), C08 §Ⅱ–Ⅲ (3), C09 §Ⅰ–Ⅲ (3).
- M03: C02 §Ⅲ–Ⅴ (3), C07 §Ⅳ–Ⅴ (1 large), C08 §Ⅵ (1), C09 §Ⅲ (1).
- M04: C06 §Ⅳ (1), C08 §Ⅲ–Ⅵ (3). M05: C01 §Ⅰ (1), C06 §Ⅲ (1), C08 §Ⅳ (2), C09 §Ⅱ–Ⅲ (1), C10 §Ⅲ (1).
- M06: C01 §Ⅱ (1), C04 §Ⅱ–Ⅲ (1 large). M07: C01 §Ⅰ (1), C09 §Ⅰ–Ⅲ (2).
- M08: C01 §Ⅲ (1), C04 (grep lines), C05 §Ⅰ (1), C08 §Ⅰ (1 small), C09 §Ⅰ (1).
- M09: C02 §Ⅰ (1), C04 §Ⅱ, §Ⅳ, §Ⅴ (3), C05 §Ⅱ–Ⅲ (2), C06 §Ⅰ–Ⅱ (1 large), C07 §Ⅱ (1), C08 §Ⅴ (1), C09 §Ⅰ (1).
- M10: C01 §Ⅰ, §Ⅲ (2), C03 §Ⅳ (1), C04 §Ⅱ (1), C05 §Ⅱ, §Ⅳ (2), C08 §Ⅰ–Ⅱ (2), C10 §Ⅲ (2).
Total roughly 60 windows. No whole chapter other than G01-C04 was read.

Deliberately uncited-by-anyone-I-know and counterexample-seeking searches: MM's role in the Lichtenlade coup (M02-C09) as a counterweight to "upright Mittermeyer"; MM's ultimatum at Heinessen (M05-C09); MM's near-assault on Lang (M09-C06); Müller's anger (M10-C08) against "mild Müller"; Müller's deference error (M03-C07); Oberstein's "really fine?" to Reinhard about the Lichtenlade executions (M02-C09); Reuenthal as the combative party with Oberstein while Mittermeyer restrains (M07-C01).

# 3. Observations

Japanese anchors are ≤25 characters; everything else is paraphrase.

## 3.1 Wolfgang Mittermeyer

**S04-O001** — MM@G01(pre-M01). G01-C04 §Ⅱ. Gaiden fiction. Situation: crisis, on duty, MM a rear admiral advising noble youths; he catches a noble captain who has raped and killed an old woman for a ring; the captain invokes his kinship to Duke Braunschweig. Route DB/NI/OS. Conduct: MM invokes the military code, offers the man the chance to draw, kills him only after being shot at. Narrator (OS): MM normally calculates enemy strength and outcomes; here anger had already crossed the dam, and the captain's appeal to lineage rather than argument was the final blow. Later, before Braunschweig, he knows his words cut off all retreat but "temperament drove out calculation" (気質は打算を駆逐 — abridged anchor). To RV afterwards: 「言わずにいられなかったのだ」. Interpretation: the trigger is power/privilege used to justify violence against the defenceless (DO for the conduct; the "temperament over calculation" gloss is SA-narrator). Capacity vs willingness: capacity to calculate explicitly asserted; willingness overridden. Outcome: imprisoned, near death; rescued via RV/Reinhard. Confidence HIGH. Related O002, O009, O011.

**S04-O002** — MM@G01. G01-C04 §Ⅱ (earlier) and §Ⅳ. DS/DB. He scolds the noble pupils repeatedly although the narrator says the moralizing wearies him; he cannot keep a blank face before atrocity. In prison he leaves food, joking that getting fat would make his wife dislike him; under torture he refuses to cry out, then baits Flegel into removing his cuffs by appeals to courage and throws him. Expression: deliberate provocation (narrator: "deliberately simple" taunt). Interpretation (AI): his bluntness is partly tactical — he chooses crude provocation when it works on a vain opponent. Confidence MODERATE.

**S04-O003** — MM@G01. G01-C07 §Ⅳ. DB. Viscount Kolbt (brother of the man MM executed) threatens to shoot him in battle; MM steps forward offering to settle it now; the viscount cries "unfair — you are the better shot"; the word **unfair** stops MM's second step and leaves him dumbfounded. RV then expels the man with a count. Interpretation (AI): a fairness appeal is an effective brake even when made in bad faith. Confidence MODERATE (single scene). Related O011.

**S04-O004** — MM@M02. M02-C09 §Ⅱ. Main fiction. Admirals' council after Kircheis's death; OB proposes framing Prime Minister Lichtenlade as the hidden instigator. Route DS/DB/OS. MM reacts as if struck; says he would not want OB as an enemy because he could not win — narrator marks deep disgust. He nevertheless joins; at the chancellery he restrains soldiers out of respect for the old official's courage but still has the seal room ransacked, tells the official that authority rests on power, not power on authority, watches soldiers beat the man bloody, looks at the seal "without much feeling", laughs low and orders a doctor. Interpretation: MM's moral reflex does **not** forbid conspiracy, coercion or ransacking when the coalition's survival is framed as at stake; he records his revulsion verbally and mitigates locally (doctor). (DO conduct; AI pattern.) Counterexample to any "Mittermeyer never stoops to intrigue" claim. Confidence HIGH. Related O001 (contrast), O010.

**S04-O005** — MM@M02–M03. M02-C08 §Ⅱ; M03-C02 §Ⅲ. DS/OS. MM on OB: clever but "raises disorder on level ground"; one should not force changes to working human relations merely because they are illogical. M03-C02: MM attributes the Kempf appointment to OB; narrator: "more prejudice than reasoning, but not far off". Same chapter: narrator says even MM, who dislikes OB, grants that OB has no ambition for position. Interpretation: MM's appraisal of OB is temperamental dislike with accurate partial reads and a fair concession on motive. Confidence HIGH.

**S04-O006** — MM@M03 (back-story pre-M01). M03-C02 §Ⅳ. OS/DB/NI. Seven years of indecision before proposing to Evangeline, contrasted explicitly with battlefield decisiveness; buys yellow roses, chocolate and a rum sponge cake, considers a ring, cannot afford it; tension "beyond the battlefield". Later (M06-C04 §Ⅱ) he tells her he has never been so afraid. M09-C02 §Ⅰ: he now knows yellow roses were the wrong flower. Interpretation: decisiveness is domain-specific; in intimate stakes he is hesitant and inarticulate (DO + SA). Confidence HIGH.

**S04-O007** — MM@M03 (scene pre-M01, Kapchelanka). M03-C02 §Ⅳ. DS/NI. RV, drunk, tells of his mother; MM is caught between sympathy and wanting to defend women for his wife's sake, and his happiness "becomes a handicap"; next morning when RV asks him to forget, MM claims he remembers nothing; narrator leaves open whether RV smiles at the badness of the lie or at himself. Interpretation: MM's discretion is protective and silent (he never told even his wife, G01-C04 §Ⅰ; M07-C09 §Ⅰ repeats that only MM knows). His lying is poor (SA, framed through RV's possible reading). Confidence HIGH for discretion, MODERATE for "bad liar".

**S04-O008** — MM@M05. M05-C06 §Ⅲ; M05-C09 §Ⅱ. NI/DS. MM knows RV combines reason with an irrational passion that, linked to ambition, smells dangerous; he believes he alone knows and wants RV to "value himself". When Bayerlein voices the fear that the two might fight, MM's preceding silence is "short but serious", then he rebukes Bayerlein with a statement of friendship. Interpretation: MM suppresses publicly what he privately fears about his friend; loyalty governs speech before third parties. Confidence HIGH.

**S04-O009** — MM@M05. M05-C09 §Ⅲ. DS. Over Heinessen MM broadcasts an ultimatum threatening indiscriminate attack and fires a demonstration shot at the joint operations HQ building. Narrator: it is intimidation, hence the high-pressure tone. Interpretation: MM uses coercive threat as an instrument when it shortens war; his "upright" line concerns abuse of the defenceless, not coercion of governments. Confidence HIGH for conduct. Limitation: whether he would have executed the threat is untested.

**S04-O010** — MM@M04, M07. M04-C06 §Ⅳ: he would accept being hated as a conqueror but not despised as a looter. M07-C09 §Ⅰ: on RV's detention he tries to rush to his friend; Bayerlein and Bülow stop him; he yields to the older Bülow, complains that rank cannot buy the freedom to meet a friend, and produces a legalistic argument (Reinhard never forbade moving the exiled women) which the narrator calls clumsy and something MM would never use **for himself**. At the hearing he interrupts the emperor to impeach OB and Lang; Reinhard tells him his mouth is for commanding armies; he flushes and sits. Narrator: he expected punishment, not indulgence. Interpretation: on behalf of a friend MM breaks protocol and argues below his own standard; correction from the sovereign is accepted instantly. Confidence HIGH.

**S04-O011** — MM@M09 (state: RV in rebellion). M09-C06 §Ⅰ–Ⅱ. DS/DB/NI. Ordered to suppress RV, MM offers all his merits, asks for OB and Lang to be dismissed as a gesture of reconciliation, offers his own resignation so OB is not singly dishonoured, and nominates Müller and Kessler/Mecklinger as replacements; he withholds from the emperor his own picture of RV "walking deeper into the labyrinth by choice", judging it must not be said "for the emperor's sake and RV's". He accepts the order without voicing "unavoidable". To Bayerlein: he wants to lose to RV; he is "just a soldier"; the emperor's hands must not be soiled; RV and he may both fall but the empire survives. Then (inner speech) "OB is fine, but Lang alone I cannot forgive" — he goes armed to the ministry to kill Lang; Kessler stops him not by law ("law has always been powerless against him", MM retorts) but by reminding him who would guard the empire; MM yields and apologizes for the scene. Interpretation: when friendship and sovereign collide, MM first tries to dissolve the conflict at personal cost, then subordinates friendship to protecting the emperor's image and the state, and displaces aggression onto a third party (Lang) he judges legitimately guilty. Inhibitor that works: appeal to his irreplaceable responsibility by a respected peer. Confidence HIGH. Counterexample to G01's law-bound MM: here he is prepared to kill outside law.

**S04-O012** — MM@M09. M09-C04 §Ⅳ; M09-C07 §Ⅱ. NI/OS. He wants to say RV would rebel openly, not stab in the back "like someone", but holds back because higher rank narrows the tongue. Narrator: he could not perceive the conspiracy because he wished to live apart from intrigue; but as a statesman he saw that suppressing RV would launch a chain of mutual suspicion (purge/revolt). After RV's last call MM curses him as a "huge idiot" — narrator: the voice of a young officer, not a marshal — then, with coffee brought by a cadet, switches to cold analysis: RV's weakness is the absence of a trustworthy deputy, since subordinates' loyalty may lose direction in rebellion. Interpretation: MM separates grief from professional appraisal within minutes; his blind spot is covert plotting, not structural judgment. Confidence HIGH.

**S04-O013** — MM@M09–M10 (after RV's death). M09-C09 §Ⅰ; M10-C01 §Ⅰ, §Ⅲ. DB/OS. Receives the news without visible expression; drapes his cape on the body; insists he was not the victor (he had Wahlen and Bittenfeld, RV had no one); leaves the planet immediately; weeps with his back to his staff. In M10 he adopts Felix; sees RV's face in the child's smile, checks the eyes. Asks Evangeline whether he could be a politician; narrator: he has no political self-confidence, has never even considered it, wants to remain a pure soldier (also M09-C02 §Ⅰ). Interpretation: post-RV state = public composure, private grief, refusal of credit, reluctant drift toward politics. Confidence HIGH.

**S04-O014** — MM@M08. M08-C01 §Ⅲ; M08-C05 §Ⅰ. DS/OS/NI. On the Kümmel incident: MM says it was a pity OB didn't die — "a chance to prove he was human". On OB's offer to serve as hostage: MM's voice carries poison "unlike him". Narrator: MM's dislike of OB is temperamental; MM sees that RV and OB compete over the same "jewel" (each projecting an ideal onto Reinhard), but judges that telling either would be useless. Interpretation: MM's sarcasm is recipient-specific (OB); he diagnoses others' conflicts accurately but withholds intervention where he predicts no uptake. Confidence HIGH.

**S04-O015** — MM ordinary life, M06-C04 §Ⅱ; M09-C02 §Ⅰ; M02-C08 §Ⅱ; M03-C02 §Ⅳ; M10-C01. DB/OS. Rejects a 30-room merchant's mansion as not to his taste, rents a plain two-storey house a 10-minute walk from HQ; meets his wife alone without aide or orderly; they take an ordinary driverless taxi. Plays poker with RV over a coffee pot (wagering next day's wine); drinks black beer at a base bar with RV; wine at home with RV served with Evangeline's home-made sausage, cottage cheese and chicken jelly; coffee at home and on the bridge. Tells his wife her cooking has been missed. Category: plain-living choice = REPEATED_VOLUNTARY_CHOICE (mansion refusal + taxi + no retinue are separate occurrences in one chapter, consistent with G01 joke about not getting fat) — MODERATE; coffee = recurrent but often served (SITUATIONAL/ACCOMMODATION; preference UNKNOWN); wine with RV = SITUATIONAL (social with friend).

**S04-O016** — MM teasing/humour, M04-C06 §Ⅳ; M07-C01 §Ⅰ; M05-C01 §Ⅰ. DS. Calls RV "a worrier" with a grin; after stopping the RV–OB spat, teases that RV keeps taking his role of quarrelling with OB; calls younger admirals' bravado "lively" as a sour joke (narrator: 憎まれ口). Interpretation: humor toward peers is teasing and deflating, never cruel except toward OB/Lang/Flegel. Confidence MODERATE.

## 3.2 Oskar von Reuenthal

**S04-O017** — RV@G01. G01-C04 §Ⅰ–Ⅲ. OS/DB/NI. Back-story: wins three duels in one day after breaking off with a woman, demoted. Narrator via MM's view: RV never used power to subdue a woman; women approached him (MM's "partisan view", narrator hedges). On MM's arrest: RV mocks MM's moralizing ("正論家") but says half of it is aimed at what lives inside himself; then plans to save MM by any means "the limit of his brain, not general morality"; publicly declares that any death of MM before reaching the capital will be deemed murder; goes alone to Reinhard. Gives as reason that MM is a "pleasant man" whose loss drains life from the world. Interpretation: RV's loyalty to MM overrides rule-following and self-preservation; his means are instrumental and unconstrained by convention (DO + NI). Confidence HIGH.

**S04-O018** — RV@G01. G01-C05 §Ⅲ. DS/OS. Offers Reinhard intelligence "from a woman" and proposes a slander strategem (spread that the marchioness is pregnant), first asking whether a "not straightforward" method is acceptable; adds a cold remark about women bearing children of men they do not love; asked whether that is his philosophy, he says it is "only prejudice" that he does not impose on others. Reinhard reads conflicting waves beneath the calm, partly from watching MM. Interpretation: RV labels his misogyny as prejudice — a self-aware, bounded claim (DS); he volunteers covert means. Confidence HIGH.

**S04-O019** — RV@M03 (pre-M01 scene). M03-C02 §Ⅳ. NI/DS. The mother episode (an attempt to blind the infant's dark eye) is narrated as a scene he "cannot remember" yet holds as if tangible; narrator: root of deep distrust of women. Next morning he asks MM to forget. Interpretation: core wound narrated by narrator (SA) with a represented memory-image (NI). Confidence HIGH as text; causal sufficiency is narrator claim.

**S04-O020** — RV@M02. M02-C09 §Ⅱ–Ⅲ. DS/DB/NI. Proposes consulting OB, warns of retaliation if OB seeks private gain; jabs OB about the absent No.2; on the Lichtenlade frame-up, mutters that he is "not wholly innocent" — narrator: to convince himself. Arrests Lichtenlade (later, M06-C04, recalls the book title on the old man's bed with near-laughter). Asked by Reinhard about executing males over ten, RV hesitates, asks whether those nine and under are spared — narrator: perhaps an indirect plea; RV dislikes unnecessary bloodshed. Reinhard says RV and others may challenge him whenever they think they can win; RV feels a shudder; cannot judge for whom the change is good. Interpretation: RV rationalizes complicity; shows restraint preference about killing; the "challenge me" remark is a stored seed later cited by RV himself (O027). `analyst_exposure` POST_REVEAL: the seed reading depends on M09-C07. Confidence HIGH.

**S04-O021** — RV@M04. M04-C06 §Ⅳ (NI); M04-C08 §Ⅲ (NI). Narrated interiority: an ambition to overthrow the superior has swum in him "for about a year"; not an obsession; he would abandon it if Reinhard proves the better; Reinhard must keep proving himself. M04-C08: he will not neglect a feint mission because a man who fails tasks will not be followed if he raises a banner against the hegemon; reputation grows from results. Interpretation: ambition is conditional and coexists with diligent service; diligent service is partly instrumental to that ambition (NI, DO-as-represented). Confidence HIGH.

**S04-O022** — RV@M04. M04-C08 §Ⅳ. DB/DS. Surprised by Yang's sortie, RV rushes forward (narrator: excess fighting spirit); Schönkopf's boarders reach him; he duels calmly. Afterwards he self-mocks (no better than Ophresser), orders withdrawal, says he was baited by eagerness for credit, tells Bergengrün it is not his fault — "I got too hot". Narrator: Yang would have recognized his stature. Interpretation: RV's characteristic military error = overreach when a decisive personal prize (capture Yang) appears; his correction = immediate self-attribution and protection of subordinates. Confidence HIGH. Related MU contrast O040.

**S04-O023** — RV@M05. M05-C09 §Ⅱ. NI. Hilda's request to strike Heinessen leaves him unable to answer at once; his earlier thought "what if I didn't turn back" becomes live; he reads Bayerlein's alert as a possible threat, observes MM, infers it is Bayerlein's own initiative; agrees, offering to go to MM himself rather than summon him (to avoid being thought to take a hostage); restrains his heart. Hilda (focalizer) sees a storm. Interpretation: under opportunity RV is tempted and self-restrains; he models others' suspicion and acts to defuse it. Confidence HIGH.

**S04-O024** — RV@M06 (Elfriede). M06-C04 §Ⅱ–Ⅲ. DS/DB. Tells MM he took a new woman "by force, with power and violence", joking OB or Lang would be pleased; MM rebukes the self-presentation; RV accepts like advice; truth: she tried to kill him (Lichtenlade relative). RV told her he arrested Lichtenlade and directed the executions. MM: why degrade yourself? RV: he is normal until he knows it is useless — after that, "warped" (ゆがんでいる。わかっているのだ). With Elfriede he talks of his mother's hand, then argues that inherited power is the vilest thing and usurpation "ten thousand times better"; when she predicts he will betray his lord, he becomes interested and says Reinhard at nine years younger took the universe while he never had the will to overthrow the dynasty — "that is why I fall short". Interpretation: (a) self-incriminating disclosure as a recurrent move; (b) whether "by force" is factual or provocation is UR — the later passage confirms a sexual relationship without settling coercion, and contradicts G01's "never by power" claim only if taken literally; (c) the inheritance/usurpation view is consistent with G01-C04 speech about nobles. Confidence HIGH (a), UR (b).

**S04-O025** — RV@M07. M07-C01 §Ⅰ. DS/OS. RV duels verbally with OB over Yang, recasting OB's offer ("you two hold real military power and can remove me") as incitement to privatize the army; narrator: this is OB-style argument; MM swallows his own shout to restrain RV; RV later admits it was childish; narrator: OB's chill provoked combativeness beyond his rational control. Interpretation: with OB specifically RV loses restraint; MM then becomes the restrainer — reversal of G01 roles (RV telling MM not to be rash). Confidence HIGH.

**S04-O026** — RV@M07 (accusation). M07-C09 §Ⅰ–Ⅱ. DS. To Müller: being said to plunder or abuse the people would be his greatest shame; being said to aim at the throne is "rather a warrior's pride" in a turbulent age; he dislikes the word "excuse" but accepts audience. To Reinhard: keeping her was his folly; the pregnancy story is false; had he known he would have had it aborted, since he has "no qualification to be a parent". Reinhard asks about their old oath; RV: not a single day forgotten. Bergengrün (focalizer) senses a too-subtle shading. Interpretation: under accusation RV chooses provocative candor over safe exculpation; honour axis: abuse of the weak = shame; ambition = not shame (DS). Confidence HIGH. Related O017 (MM shares the "abuse of weak" axis).

**S04-O027** — RV@M09 (rebellion). M09-C04 §Ⅴ (NI/OS); M09-C07 §Ⅱ (DS/NI). Deliberating, he thinks that if the emperor were OB's and Lang's puppet it would be an anticlimax, imagines detaining the emperor in Heinessen, judges OB an unworthy opponent; he has studied the territory's resources for war "with OB as the hypothetical enemy". He sends the invitation partly to see the emperor's reaction, yet reasons that either answer (not coming / coming) could mean distrust or a trap. To MM's plea: he does not wish to fight MM, but must, because otherwise the emperor will not fight him; he lived to fight the emperor; he refuses MM staking himself; he is tempted to tell MM about Reinhard's "challenge me" remark and does not; then, with a deliberately ambitious face, offers co-rule; MM: "drunk on a blood-coloured dream"; RV: it is his dream, not MM's; "take care of the emperor — my true feeling". Narrator: he keeps the Golden Lion banner on his bridge, wishing perhaps to be its true guardian — a reason the revolt lacked thoroughness. Interpretation: (a) a no-exit appraisal: all signals from the emperor are read as confirming danger (AI from NI); (b) the operative motive he states is the wish for a worthy contest with Reinhard, not the throne (DS; whether operative = UR); (c) he performs ambition to end MM's persuasion (narrator: ことさらに野心的な表情をつくって). Historian verdicts in M09-C04 §Ⅴ ("eternal malcontent") are SA. Confidence HIGH for (a)(c) as represented; (b) UR.

**S04-O028** — RV@M09 (death). M09-C08 §Ⅴ. NI/DS. Dying, he wants no interruption; meets Elfriede and the child, feels his negative feeling toward women evaporating; inner address to the child: grandfather and father both sought what cannot be obtained; tells her to take the child to MM; offers her his blaster; finds she left; asks the cadet to hold the baby and pour two whiskies; speaks to the empty glass, reproaching MM for being late. Last words recorded ambiguously (M09-C09 §Ⅰ, historian-level uncertainty). Interpretation: at death his self-irony turns on his own softening ("dying as a good man"), and his final orientation is to the "few he respected". Confidence HIGH as text.

**S04-O029** — RV competence and ordinary life. M08-C08 §Ⅰ (Mecklinger, OS: great soldier, able administrator); M08-C05 §Ⅰ (during Reinhard's illness he commands the whole expedition flawlessly, speaks almost no private words, often takes white wine and cheese for breakfast, worrying MM — narrated habit, situational under stress); M07-C09 §Ⅰ (offers Müller after-breakfast coffee); M06-C04 §Ⅱ (visits MM less often than vice versa; always flowers for the wife, as courtesy and nothing more). Preference: white wine/cheese breakfast = SITUATIONAL (stated habit in one campaign); flowers = REPEATED_VOLUNTARY_CHOICE as etiquette (narrator: 決まっていた). Confidence MODERATE.

## 3.3 Paul von Oberstein

**S04-O030** — OB@M01. M01-C05 §Ⅳ. DS/NI. Warns Seeckt "this is a trap"; rebuffed, he dismisses Seeckt with contempt and leaves the bridge; escaping, he thinks death-cries are pointless — only the living can plan revenge — and chooses Reinhard as the only candidate. Interpretation: one of the very few represented-thought passages for OB: survival as instrumental, loyalty as a chosen bet on capacity. Confidence HIGH.

**S04-O031** — OB@M01. M01-C06 §Ⅱ. DS/DB/NI. Demands Kircheis leave; shows his artificial eye; declares hatred of Rudolf and the dynasty; when Reinhard orders arrest, says "so you are only this much", taunts Kircheis that he cannot shoot an unarmed man; narrator: "half performance, half sincere"; he "knew he had won the bet". Interpretation: OB stakes his life on a reading of Reinhard; he deliberately separates Reinhard from Kircheis from the first minute (DO). Confidence HIGH.

**S04-O032** — OB@M02 (Westerland). M02-C06 §Ⅶ. DS. Stops Reinhard from preventing the nuclear strike: let it happen, film it, it will shorten the war and save more lives; "for 25 billion subjects, and faster hegemony". Afterward, asked whether there was no other way: "perhaps there was, but my wisdom could not find it"; now exploit the situation. Interpretation: explicit consequentialist rationale (DS); admits possible alternatives without regret display. Status of sincerity of the humanitarian clause: UR (no interior given). Confidence HIGH for conduct.

**S04-O033** — OB@M02. M02-C08 §Ⅱ; M02-C09 §Ⅱ–Ⅲ. DS/OS. No-Number-2 doctrine: not to purge Kircheis but to rank him with RV/MM; "loyalty to No.1 must not be substitutable". Reinhard: right in logic, why does it never move anyone? After the death: OB tells the admirals they have talked long without conclusion; proposes Lichtenlade as the fabricated "big culprit" because Reinhard psychologically needs one; justifies No.2 doctrine again: equals check each other. Later, alone with Reinhard: "the Lichtenlade clan — are you really sure?" and accepts the answer; a "hard to describe" glint as he bows. Interpretation: (a) OB reads Reinhard's psychology accurately and uses it; (b) the "really sure?" question is UR: scruple, test of resolve, or record-keeping. Confidence HIGH (a), UR (b).

**S04-O034** — OB@M03, M06, M05. M03-C02 §Ⅲ, §Ⅴ (OS/NI-narrated plan): consults Ferner; aims to multiply No.3s, dispersing power; accepts Streit's hire for political effect but would cut him down if he grew too strong; asks Reinhard about the child emperor ("for now, yes"). M06-C01 §Ⅱ: needles Count Mariendorf about Hilda as empress candidate; does not laugh at his deflection; withdraws. M05-C10 §Ⅲ: opposes RV as High Commissioner (stated reason: needed at home); a private reason told to Ferner ("RV is a bird of prey; keep him chained within sight") — narrator: some say this is a later invention (SA, hedged). Interpretation (AI): OB's suspicion extends to all concentration of power around Reinhard, including in-laws; its instrument is placement and dispersion rather than elimination, until a trigger. Confidence MODERATE–HIGH.

**S04-O035** — OB off duty. M03-C02 §Ⅴ. DS/RB. No family; looked after by an orderly and an elderly butler couple. An old stray Dalmatian follows him; a guard asks if it is his; OB, "oddly impressed", repeats "so it looks like my dog" and takes it in. The story that he goes himself at night to buy soft chicken is reported by Müller at the admirals' club (hearsay marker そうな); MM and RV say nothing "out of restraint"; Bittenfeld jibes. M10-C10 §Ⅲ: his last instructions are where his will is and that the dog should get chicken and be allowed to do as it likes. Interpretation: one consistent private attachment across M03→M10 (RB then DS). The motive of the adoption (pity, acceptance of the label, indifference) is UR. Preference category: care for the dog = REPEATED_VOLUNTARY_CHOICE (two independent attestations), chicken-buying = RB (hearsay). Confidence MODERATE.

**S04-O036** — OB@M07–M09. M07-C01 §Ⅰ: argues every recruit to Reinhard must be tested; tells RV/MM that if he seems unfair, they hold the means to remove him; then, attacked, says his fairness is for the emperor alone to judge. M07-C09 §Ⅰ (Mecklinger record, SA): no private gain; subjective selfless loyalty; excellent administrator; the core problem is suspicion fused with loyalty; MM's quoted verdict "thinks every other senior vassal a rebel in reserve"; OB used Lang as a tool he never respected, hence never suspected. M09-C04 §Ⅱ (OS): OB alone perceived Lang as Rubinsky's instrument. M09-C06 §Ⅱ: tells Lang he may go as envoy to RV and Lang will accompany him; sips coffee; to Lang's fear: "I doubt you are hated more than I am" — narrator: no irony, a scholar's statement of fact. Interpretation: OB applies to himself the same instrumental logic he applies to others (offers himself as removable; plans to walk into the rebel's base); the Lang-as-tool error is attributed by a narrator-historian (SA). Confidence HIGH (conduct), SA (Mecklinger's causal claim).

**S04-O037** — OB@M08. M08-C05 §Ⅰ. DS/OS. Proposes luring Yang by sending a senior vassal as hostage-envoy (who would then be killed in retaliation, justifying conquest); "if no other candidate, I will go". Narrator: what keeps OB from being merely cold is casting himself among the victims, and the composure of saying so; MM and RV acknowledge it but cannot praise it. Confidence HIGH. Related O036, O039.

**S04-O038** — OB@M10 (hostage policy). M10-C03 §Ⅳ; M10-C04 §Ⅱ; M10-C05 §Ⅱ, §Ⅳ. DS/DB/OS. Mass detention of ~5,000 former Alliance officials; makes the three admirals wait 40 minutes; "噂にもとづいて批判されるとは心外" then "I did not say it is untrue"; justifies: better to use ten-thousand-odd political prisoners than lose a million soldiers; insults the admirals' record against Yang; after Bittenfeld seizes him, brushes off dust "mineral-calm", hands Bittenfeld's fleet to Müller; then: the emperor's pride left millions of bones in the corridor; the empire is not the emperor's private property; afterwards invokes the emperor's mandate to end discussion — the admirals feel this inconsistent (Ferner, focalizer: right, and for that reason hated). Refuses to see Bittenfeld's staff; tells Müller he governs himself by imperial order and law and will make no concession to mutiny; nevertheless lets Müller visit Bittenfeld (Müller suspects motive). After the prison riot, Reinhard rebukes him; OB "admits his own fault with a very brief reply" (御意). Narrator (M10-C05 §Ⅱ): OB knew most and judged best, but was indifferent to sharing information even with Wahlen/Müller; OB probably wanted a younger monarch to educate. Interpretation: (a) OB's principle (state over the sovereign's pride) is stated and consistent with Westerland and M08-C05; (b) his error is relational: he provokes avoidable crises by contempt and secrecy, then holds to law/mandate; (c) he does accept blame from the sovereign without defence. Confidence HIGH; the "younger monarch" item is SA-narrator speculation (思われる).

**S04-O039** — OB@M10 (death). M10-C10 §Ⅲ. DS/OS. Tells the admirals he lured the Earth Church remnants by spreading that the emperor would destroy Earth; to Mecklinger's outrage: the emperor will die anyway; the dynasty continues; he "borrowed the emperor's cooperation". Killed by a bomb meant for the emperor's room; refuses surgery as hypocritical waste; final words: will, dog, butler's name. Narrator: whether a calculated self-sacrifice or a miscalculation, those who knew him split, and neither side was sure. Interpretation: the end exactly tests the "self-inclusion" mechanism and leaves its intentionality UR. Confidence HIGH (conduct), UR (intent).

## 3.4 Neidhardt Müller

**S04-O040** — MU@M03 (Iserlohn). M03-C07 §Ⅳ–Ⅴ. DS/NI/OS. Saves his battered fleet by moving his flagship across the field; Kempf calls him indecisive and sends him to the rear; Müller is ashamed, reflects, but (narrator) is not without pride and suspects Kempf of hoarding glory. Hearing that Yang may be absent, he tells a younger officer that honouring a superior enemy is no shame; he weighs deception possibilities (NI); fears he may be "running wild on uncertain information"; deploys a trap; Kempf orders it reversed; Müller consults his staff officer, who says a deputy must follow the commander; Müller: "you are right… I discard my ego" and withdraws the order. Narrator: he was wrong; historians said RV or MM would have persisted; MM answered that this is hindsight and he could have done no better. Interpretation: MU's characteristic error = deference to formal hierarchy overriding a correct independent read, enabled by genuine self-doubt (NI). MM's defence of him is a notable cross-character datum (MM refuses hindsight blame). Confidence HIGH.

**S04-O041** — MU@M03. M03-C08 §Ⅵ; M03-C09 §Ⅲ. DS/DB. Badly injured, jokes with the surgeon that "immortal" should be his epitaph; on Kempf's death and apology, falls into a charged silence then swears revenge on Yang "years from now — I lack the strength now"; addresses the survivors by audio only so they won't see his bandages; promises to bring them all home. Before Reinhard he kneels, takes all blame, asks leniency for subordinates, faints when forgiven. Interpretation: under catastrophe: private emotion, public composure, morale management, full assumption of responsibility. Confidence HIGH.

**S04-O042** — MU@M05 (Vermilion). M05-C08 §Ⅳ. DB/OS. Returns first because his task finished early; arrives with ~60% of his force; when his flagship is lost he accepts transfer and orders the captain into the shuttle (stopping a suicide); changes flagship three times. Narrator: having been badly beaten by Yang, Müller had learned flexible responses from defeat (contrast: the undefeated Reinhard is bound by glory). Interpretation: developmental marker M03→M05 (SA-narrator, consistent with conduct). Confidence HIGH.

**S04-O043** — MU@M05–M06. M05-C01 §Ⅰ (DS/OS): replies to MM's sour joke with an irony "unlike him"; narrator: younger officers target him as the one to overtake. M04-C06 §Ⅳ: "modestly proposes to stop thinking" — it depends on Reinhard; RV is privately provoked by that phrase into ambition-thoughts. Interpretation: MU's default is deference to the sovereign's judgment; ironically it prompts RV's opposite reflection. Confidence MODERATE.

**S04-O044** — MU@M07. M07-C09 §Ⅰ–Ⅱ. DB/OS. Brings RV the summons; RV reads the bad news in his eyes before he speaks — narrator: intelligent but unable to act/pretend. As examiner he is courteous, allows Bergengrün to attend to avoid a secret-trial look, drums fingers silently at RV's provocative line, offers him direct audience. Interpretation: transparency of affect is a stable trait (OS + DB). Confidence MODERATE–HIGH.

**S04-O045** — MU@M08 (funeral delegation). M08-C09 §Ⅰ. DS/OS (Julian focalizer). Courteous to Frederica (Yang "our strongest and best enemy"); addresses Julian with an honorific despite age; offers, while admitting he has no political authority, to carry a peace/submission message; Julian's counter-question ("would you change flags if your emperor died?") convinces him at once and he apologizes; sees departing transports, promises safe passage, warns Julian that defectors may help the Empire. Julian thinks he seems kind to subordinates (思われた). Interpretation: generosity that slightly oversteps mandate, instant correction on a principled argument, practical warning to an enemy. Confidence HIGH.

**S04-O046** — MU@M09 (Urvashi). M09-C05 §Ⅱ–Ⅲ. DS/DB. Shields Reinhard and Emil with his body ("excuse me, Majesty"), jokes clumsily that his back's hide is thick; asked whether RV has rebelled, refuses to slander a comrade but insists on the emperor's duty to avoid danger, offering to atone later if he slandered; mediates between Reinhard and Lutz ("let us get to Brünhild first"); argues to stay behind ("you have a fiancée, I am unencumbered"); apologizes "punctiliously" for calling Lutz foolish; yields to Lutz's correction. Interpretation: protective, comrade-protecting, duty-framed persuasion; yields to a senior's correct argument. Confidence HIGH.

**S04-O047** — MU@M10. M10-C03 §Ⅳ; M10-C04 §Ⅱ; M10-C08 §Ⅰ–Ⅱ; M10-C10 §Ⅲ. DS/DB/OS. Doesn't know OB's intent; notes jailing political prisoners reduces capacity for ordinary criminals and may harm order (practical). Confronts OB with emotion "at the limit of control": Bittenfeld's men will not accept another commander; argues from the emperor's pride and evident will for a frontal battle (OB counters). Drives himself to OB's office; argues that preventing the explosion is also a vassal's duty; persuades Bittenfeld via the emperor's health and the empress's pregnancy. Hearing the emperor's disease is untreatable, shouts at the physician — narrator: even the "mild" Müller can explode; MM, "originally shorter-tempered", restrains him because Müller erupted first. In the palace crisis, "suppressing his self with desperate effort", he proposes following Kessler's lead to avert a brawl with OB. Interpretation: (a) MU's mediating appeal is consistently framed as role-duty to the emperor; (b) his mildness is a default, not a ceiling. Confidence HIGH.

# 4. Mechanisms and patterns

## 4.1 Mittermeyer

**MECH-MM-1 — Privilege-shielded cruelty → override of calculation.** Status: CANDIDATE_POLICY.
- Trigger: an actor who is protected by rank, lineage or office abuses the defenceless, or uses that protection as an argument (O001, O002, O011-Lang; also MM's view of Trunicht in M06-C04 §Ⅱ as merchant of his own character).
- Appraisal: moral outrage plus contempt for the appeal to protection.
- Competing priorities: safety/career calculation (explicitly within his capacity) vs. temperament/justice. Under this trigger the second wins (G01) — until an override.
- Behaviour family: open denunciation, lethal force within a legal frame (G01), or outside it (M09 Lang attempt).
- Inhibitors/overrides: (i) a fairness appeal, even in bad faith (O003); (ii) a respected peer or senior reminding him of irreplaceable responsibility (Bülow M07-C09, Kessler M09-C06); (iii) the friend's direct request not to be rash (G01-C04, accepted).
- Counterconditions: does **not** fire for coalition-necessary intrigue against the powerful (Lichtenlade, O004) or coercion of governments (O009); there he complies with visible disgust and local mitigation.
- Characteristic error: burns his own line of retreat; acts before securing allies (G01). 
- Developmental validity: G01→M09 (no weakening observed; the extra-legal form appears only at M09).
- Disconfirmer: a scene where MM, with clear opportunity and no override, tolerates abuse of the defenceless by the powerful. Not found.
- Transfer limit: does not predict his conduct toward impersonal state coercion.

**MECH-MM-2 — Friend vs sovereign: dissolve first, then subordinate, then displace.** Status: OBSERVED (one long episode, prefigured M07-C09).
- Trigger: friend endangered by the sovereign's order or suspicion.
- Sequence observed: protocol breach / advocacy for the friend (M07-C09), offering personal cost (merits, resignation), proposing removal of third-party culprits, withholding damaging private knowledge of the friend from the sovereign; when an explicit order stands, compliance; justification shifts to protecting the sovereign's image and the state; aggression displaced onto a guilty third party (Lang) (O010, O011).
- Priority under forced choice: emperor/state > friend; but friend > MM's own career at every earlier step.
- Error: displacement can become extra-legal (Lang).
- Disconfirmer: MM refusing an explicit order for the friend.
- Recipient conditioning: toward RV only; no evidence for other friends.

**MECH-MM-3 — Structural clarity, covert blindness.** CANDIDATE_POLICY. Strong at structural/military appraisal (purge-revolt chain M09-C04; RV's lack of deputy M09-C07; Müller's hindsight defence M03-C07) and at diagnosing others' conflicts (RV–OB "same jewel", M08-C01); blind to covert plots by choice (M09-C04 narrator); withholds diagnoses when he predicts no uptake. Error: under-detects manipulation (Lang/Rubinsky). Adverse: G01 shows calculation is in his repertoire; his blindness is about intrigue, not intelligence.

**MECH-MM-4 — Correction uptake.** CANDIDATE_POLICY. From sovereign: instant (M07-C09). From respected peer with responsibility frame: yields, apologizes, offers atonement (M09-C06). From friend: accepts (G01). From subordinate: brushes off verbally, accepts silently (Bayerlein M05-C09, M07-C09 where Bülow carries it).

## 4.2 Reuenthal

**MECH-RV-1 — Accusation/hatred → escalating candor that supplies grounds.** CANDIDATE_POLICY (G01-C05, M06-C04, M07-C09, M09-C07).
- Trigger: being hated or accused, especially by people he despises or who claim moral standing.
- Appraisal: exculpation is beneath him (dislikes "excuse"); provoking is truthful.
- Behaviour: tells the avenger his exact role; tells the emperor he would have aborted the child; tells the examiner that aiming at the throne is a warrior's pride.
- Self-knowledge: explicit (he knows it is "warped", M06-C04).
- Inhibitor: MM's rebuke works briefly (M06-C04).
- Error: gives Lang/OB material; makes rescue harder for MM.
- Disconfirmer: an accusation he answers with full, careful exculpation. M07-C09 is partly that (he denies the pregnancy claim cleanly), so the mechanism is a tendency within otherwise precise answers.

**MECH-RV-2 — Conditional ambition with a no-exit appraisal.** OBSERVED→CANDIDATE across M04–M09.
- Trigger: (a) opportunity (M05-C09), (b) perceived rise of OB/Lang over a weakened emperor (M09-C04), (c) Reinhard's own "challenge me" invitation (seeded M02-C09, recalled M09-C07).
- Appraisal: ambition is legitimate in a turbulent age (DS M07-C09); Reinhard must keep proving superiority (NI M04-C06); OB is unworthy as an opponent.
- Priority conflict: loyalty/oath (never forgotten), friendship with MM, self-respect, wish for a worthy contest. In M05 restraint wins; in M09, once violence has happened and the signals are ambiguous, the contest/pride priority wins.
- Characteristic error: reads every possible imperial response as threat (M09-C04 §Ⅴ) and therefore cannot be reassured; fails to send the conciliatory acts the emperor wanted (Reinhard's list in M09-C06 §Ⅰ). Half-commitment (keeps the banner) weakens the revolt (narrator).
- Disconfirmer: a moment where, given reassurance, he moves toward reconciliation. Not found after Urvashi.
- Note: the throne itself is never stated by him as the goal in M09; contest with Reinhard is. UR.

**MECH-RV-3 — Error ownership downward, overreach on a prize.** OBSERVED (M04-C08) with support from G01-C04 (taking risks for MM). Overreaches when a decisive personal coup appears; corrects immediately and shields subordinates.

**MECH-RV-4 — Armour off only with MM.** CANDIDATE_POLICY (M03-C02, M06-C04, M09-C07, M09-C08). With MM: confession (once, drunk), acceptance of rebuke, refusal to let MM pay for him, son entrusted to him, last words to him. With OB: loss of self-control (M07-C01, M08-C01).

## 4.3 Oberstein (all labelled inference unless DS)

**MECH-OB-1 — Aggregate-outcome calculus with self-inclusion.** CANDIDATE_POLICY (Westerland, Lichtenlade frame-up, Yang lure, hostage policy, Earth Church lure).
- Stated rule (DS): fewer total deaths / faster stability justify ugly means; the empire is not the sovereign's property (M02-C06, M10-C03).
- Self-inclusion (DS/DB): offers himself as hostage (M08-C05), as envoy into the rebel base (M09-C06), as removable by the marshals (M07-C01); stakes his life at first meeting (M01-C06); refuses surgery as waste (M10-C10).
- Error profile: discounts relational and symbolic costs (hatred, morale, "correct but unmoving", Ferner's "right and therefore hated"); relies on secrecy (M10-C05) and on a despised tool (Lang) whose poison he misjudged (SA Mecklinger); his detention plan led to a riot he admitted as his fault.
- What we cannot tell: whether his humanitarian clauses are operative motives or justificatory (UR); whether his death was a chosen substitution (UR, narrator explicit).
- Disconfirmer: OB pursuing a course that costs more total lives for his own safety or status. Not found.

**MECH-OB-2 — Suspicion of concentrated power around the sovereign.** CANDIDATE_POLICY. Targets: Kircheis (No.2), RV/MM (no further promotion), Streit, Mariendorfs, RV as commissioner. Instrument: dispersion, placement, then elimination when triggered. MM's "everyone a rebel in reserve" (SA, via Mecklinger) is the hostile summary; Mittermeyer's own concession that OB lacks ambition is the counterweight.

**MECH-OB-3 — Affect display minimal; no visible response to insult.** CANDIDATE_POLICY (M02-C09 ignored MM's disgust "at least on the surface"; M10-C03 brushes off dust; does not laugh M06-C01). Inference about interior is not licensed beyond M01-C05 thought and narrated plans.

## 4.4 Müller

**MECH-MU-1 — Quick deference to a principled or hierarchical correction.** CANDIDATE_POLICY (Orlau M03-C07, Julian M08-C09, Lutz M09-C05; Reinhard M04-C06 "stop thinking").
- Error: deference that overrides a correct read (Yang trap 799). Developmental qualification: by M05 he has learned tactical flexibility (retreat, flagship transfer), but no observation shows him defying a superior later; the deference trait may persist.
- Disconfirmer: Müller persisting against a superior on his own read. Closest is M10-C03 (arguing with OB) — but there he argues for a comrade, not for his own plan, and yields to the mandate.

**MECH-MU-2 — Duty-framed mediation.** CANDIDATE_POLICY (M09-C05, M10-C03/C04, M10-C10). Persuades by invoking the emperor's welfare and a vassal's duty; defends comrades' reputation; practical about consequences (prison capacity, street fight).

**MECH-MU-3 — Composed exterior, transparent affect.** CANDIDATE_POLICY: cannot hide bad news (M07-C09), jokes under fire (M03-C08, M09-C05), erupts rarely and when the emperor is at stake (M10-C08) or a comrade is wronged (M10-C03).

## 4.5 Cross-character discrimination

| Dimension | MM | RV | OB | MU |
|---|---|---|---|---|
| Trigger of strongest reaction | abuse of the weak shielded by privilege | hatred/accusation; OB's ascendancy; challenge from Reinhard | threats to the regime's stability | danger to emperor; wrong to a comrade |
| Means he accepts | open force; coercion of states; conspiracy only under coalition necessity, with disgust | covert means for a friend (G01); contest in the open (M09) | any means if aggregate outcome favours it, including himself as cost | conventional; within mandate |
| Response to correction | instant from sovereign/peer; atones | accepts from MM; owns tactical errors; resists moral correction from enemies | accepts sovereign's rebuke tersely; ignores peers' moral outrage | instant, apologetic, even when he was right |
| Risk tolerance | high personal, low for subordinates' honour | high when a prize appears | high with own life; low with regime | moderate; protective |
| Humor | teasing peers; venom only for OB/Lang/Flegel | self-mocking, cynical aphorism | none shown | self-deprecating, clumsy |
| Interiority access | substantial NI | substantial NI incl. ambition | almost none after M01 | some NI (M03-C07) |
| Politics | avoids; no self-confidence | considers sovereignty legitimately won by ability | statecraft as core | defers to Reinhard |

Genuine similarities preserved: MM and RV share the honour axis "abuse of the defenceless is the worst shame" (O001, O026; also both despise inherited privilege, G01-C04, M06-C04). MM and MU both refuse hindsight blame and both protect comrades. OB and RV both claim to see Reinhard's needs better than others ("same jewel", MM's diagnosis).

Restrainer role is relational, not fixed: G01 RV restrains MM; M07-C01 MM restrains RV; M10-C08 MM (narrator: shorter-tempered than Müller) restrains Müller because Müller erupted first. Do not encode "MM is the hothead" without this condition.

# 5. Preferences and ordinary life (claims)

| Subject | Claim | Category | Evidence | Confidence |
|---|---|---|---|---|
| MM | Plain living (modest house, no retinue, taxi) | REPEATED_VOLUNTARY_CHOICE | O015 (M09-C02) + G01 prison joke | MODERATE |
| MM | Devotion to Evangeline; values her cooking | EXPLICIT_PREFERENCE (DS to wife) | M09-C02 §Ⅰ, M03-C02, M06-C04 | HIGH |
| MM | Coffee as routine beverage | SITUATIONAL / ACCOMMODATION (often served) | M02-C08, M09-C07, M10-C01 | UNKNOWN as preference |
| MM | Poker with RV | SITUATIONAL (one scene) | M02-C08 | LOW |
| MM | Black beer / wine | SITUATIONAL (with RV) | M03-C02, M05-C06, M06-C04 | UNKNOWN |
| RV | Flowers as fixed gift to MM's wife | REPEATED_VOLUNTARY_CHOICE (etiquette, narrator 決まっていた) | M06-C04 | MODERATE |
| RV | White wine and cheese for breakfast | SITUATIONAL (one campaign, stress) | M08-C05 | LOW |
| RV | Whisky set for two at death | SITUATIONAL | M09-C08 | — |
| OB | Keeps and cares for an old dog to the end | REPEATED_VOLUNTARY_CHOICE | M03-C02, M10-C10 | MODERATE |
| OB | Buys chicken for the dog himself | hearsay (RB via Müller, そうな) | M03-C02 | LOW |
| OB | Coffee | SITUATIONAL | M09-C06 | UNKNOWN |
| MU | Coffee with Julian | SITUATIONAL (host-arranged) | M08-C09 | UNKNOWN |
| MU | Unmarried, calls himself unencumbered | DO (self-report) | M09-C05 | HIGH |

No favourite foods, hobbies or reading habits are established for any of the four. I invented none.

# 6. Counterexamples and rival readings

- "Mittermeyer the incorruptible": M02-C09 (frames Lichtenlade with disgust; "authority follows power"; old official beaten), M05-C09 (ultimatum), M09-C06 (near-murder of Lang). Rival reading: these are coalition/war necessities and a single loss of control; my reading: his moral trigger is specific (abuse of the defenceless by the protected), not a general ban on dirty means.
- "Müller is mild": M10-C08 shouting at the physician; M10-C03 emotion at the limit before OB. Rival: mild default with eruptions only for the emperor/comrades — compatible.
- "Reuenthal the cool one": M04-C08 overreach; M07-C01 "childish" combativeness with OB; G01-C04 he restrains MM but in M07 MM restrains him.
- "Oberstein the cold schemer without scruple": M02-C09 "really sure?" (UR); M03-C02 dog; self-inclusion (M08-C05, M09-C06); M07-C01 offering peers the means to remove him. Rival: these are instrumental performances; text gives no interior to decide.
- "Reuenthal never coerced women" (G01, filtered through MM, narrator hedges as partisan) vs M06-C04 "by force, power and violence" (RV's own provocative self-report). UR.
- Historian verdicts on RV ("eternal malcontent", "lacked decisiveness") vs Julian's "ruler of consolidation born in a founding age" vs RV's own self-image (child of turbulence) — all SA; the text presents them as competing.
- OB's private reason re RV ("bird of prey… chain him") is flagged by the narrator as possibly a later invention; do not use as OB's interiority.

# 7. Evidence-backed limitations and evidence gaps

Evidence-backed limitations:
- MM: cannot perceive covert plots (M09-C04, narrator, with opportunity); lacks confidence/competence claims in politics (M10-C01, NI); cannot keep a poker face over moral outrage (G01).
- RV: cannot let himself be reassured once suspicion is mutual (M09-C04 §Ⅴ reasoning; M09-C06 absence of conciliatory acts, per Reinhard); cannot refrain from provocative candor (self-acknowledged M06-C04).
- OB: cannot make correct arguments persuasive (Reinhard M02-C08; Ferner M10-C03); does not share information even with top commanders (M10-C05); misjudged Lang's danger (SA).
- MU: cannot act/feign (M07-C09); deferred against his own correct read (M03-C07).

Evidence gaps (never tested in what I inspected):
- MU's private life, family, politics beyond deference; his conduct in a command where he outranks everyone present.
- OB's interiority after M01-C05; his reaction to any personal loss; any humor.
- RV's hobbies, reading, conduct with servants beyond the cadet at death; his administrative decisions in detail (only Mecklinger's summary).
- MM's conduct under a long peace; MM as a father beyond infancy scenes; his conduct as a politician (never realized).
- Transferable non-military practical competence: only MU's prison-capacity remark and driving himself; MM's household is managed by Evangeline; OB's household by the butler couple. Competence outside the military is largely untested for all four.


# 8. Assessment of the baseline

**Marker: I first opened any baseline document here, after sections 1–7 were fully written.** What I read: baseline 05 §§VI–IX (Oberstein, Reuenthal, Mittermeyer, Müller); baseline 04 §VII (MM/RV), §VIII (Oberstein and relation), and the Felix and Evangeline passages; baselines 09, 10 and 13, searched by the four names, with only the matching lines and their immediate context read. To check baseline locators I then opened more source windows: M01-C03/C05/C06/C10 (義眼 hit lines); M03-C02 §Ⅳ; M04-C02 §Ⅳ; M04-C09 §Ⅲ; M06-C04 §Ⅰ; M09-C02 §Ⅱ; M09-C05 §Ⅳ; M09-C07 §Ⅵ; M10-C07 §Ⅳ; M10-C09 §Ⅱ. None of these windows changed sections 3–7. The only new evidence is the M09-C02 item in 8.3, recorded here as found after reading the baseline.

## 8.1 Where the baseline and my record agree

- Müller learns from defeat (05 §IX; 09 L746; 13 L105). This matches the narrator in M05-C08 and my MU-1/MU-3. The claim is narrator-attributed (SA), not represented thought.
- The text does not prove Oberstein is unfeeling, and he is not driven by personal cruelty (04 §VIII; 10 L699). This agrees with my OB-3 (minimal display, not proven absence) and with M04-C02 §Ⅳ (the dog).
- Westerland: Oberstein later concedes that another method may have existed but not within his knowledge (10 L302). This agrees with my record.
- Mittermeyer bans the killing of civilians, rape and looting under summary court-martial (10 L522/L831): verified at M04-C09 §Ⅲ L232. The G01-C04 citation also fits: the formal charge there is 部下射殺の罪.
- Mittermeyer's domestic life (04): the ordinary house on Fezzan is consistent with M09-C02.
- Mittermeyer's loyalty to Reinhard wins over friendship when the two conflict (09 L558; 10 §XI.4). This agrees with MM-2, but the baseline compresses its sequence. In the text Mittermeyer first tries to dissolve the conflict (intercession, and an offer to fetch Reuenthal in person), only then subordinates the friend, and then displaces the aggression onto a third party (Lang, M09-C06).

## 8.2 Where the baseline is thin or flattens a pattern (adverse evidence, workstream 12)

1. **"Upright Mittermeyer" is under-qualified.** Baseline 05, 10 (L991: "direct, candid, proportionate") and 13 (L103: "speed and surprise more than elaborate intrigue") leave out four things:
   - his active part in the Lichtenlade frame-up (M02-C09), with disgust but without refusal;
   - his ultimatum at Heinessen (M05-C09);
   - his near-assault on Lang (M09-C06);
   - his clumsy legalism, which he uses only to protect a friend.
   His moral trigger is narrow and conditional: the protected or privileged abusing the defenceless (MM-1). It is not a general aversion to dirty means. The fairness brake seen in G01-C07 is also missing from the baseline.
2. **Oberstein's self-inclusion is only hinted at** (05: "treated himself as part of state machinery"). The baseline lacks:
   - OB-1: he counts himself among the costs, by offering peers the means to remove him (M07-C01), at M08-C05 and at M09-C06;
   - his "really sure?" question to Reinhard about the Lichtenlade executions (M02-C09; UR);
   - his admission of fault for the prison riot (M10-C05);
   - the M09-C02 scene in 8.3.
3. **Müller's errors and anger are missing.** The baseline's "resilient defensive commander" holds, but it omits:
   - his deference against his own correct reading (M03-C07), and Mittermeyer's refusal to blame him in hindsight;
   - his duty-framed mediation (MU-2);
   - his open anger at M10-C08.
   This leaves Müller close to the generic loyal admiral that the assignment asks us to discriminate against.
4. **Reuenthal.** Baseline 10 §XI says Reuenthal had "multiple opportunities to communicate" and that "pride changes uncertainty into inevitability". This is a defensible moral reading, but the baseline presents it more firmly than the text does. My RV-2 records the no-exit appraisal as Reuenthal's own reasoning in M09-C04 §Ⅴ (NI). Whether that appraisal was mistaken or accurate stays UNRESOLVED. The baseline also does not record his self-incriminating candor when accused (RV-1: M04-C08 aftermath, M06-C04), which is his most predictable behaviour under suspicion.
5. **The restrainer role is relational, and the baseline treats it as fixed.** Baseline 04/05 cast Mittermeyer as the warm partner and Reuenthal as the cool one. The text shows the role moving: Reuenthal restrains Mittermeyer in G01-C04, Mittermeyer restrains Reuenthal in M07-C01, and Mittermeyer restrains Müller in M10-C08.
6. **Reuenthal's mother wound** (05: "M09 makes explicit"). It is already explicit in M03-C02 §Ⅳ and again in M06-C04 §Ⅲ. M09-C05 §Ⅳ adds the father's line and the household question.
7. **Reuenthal's refusal to involve civilians during the rebellion** (09 L873; 10 L839). The only passage I inspected that bears on this is M09-C07 §Ⅵ. There, Murai reports to Julian that Reuenthal treats the war as an Imperial private war with no connection to the populace. That is a third-party report filtered through the Iserlohn side (RB/SA). It does not establish a decision against "scorched earth". The baseline treats the claim as established; I found nothing more in what I inspected.

## 8.3 New observation found while verifying a baseline locator (after baseline reading)

- **S04-O048** (post-baseline). Subject: Oberstein@M09. Locator: M09-C02 §Ⅱ L144–158. Route: DS/DB. Status: DO.
  - Situation: an assassin denounces Reinhard over Westerland.
  - Conduct: Oberstein steps in front of the Emperor and tells the man not to resent the Emperor, since he himself had urged the toleration (anchor 「皇帝をお怨みするにはあたらぬ」). He then gives the arithmetic: had the civil war lasted three months longer, the additional dead would have been no fewer than ten million.
  - Interpretation: this supports OB-1 (he includes himself as the bearer of blame) and OB-2 (he shields the sovereign). It is AI. Whether the motive is protecting the Emperor's legitimacy or simple accuracy about authorship is UNRESOLVED; no interior is given.
  - Confidence: HIGH for the conduct, MODERATE for the mechanism link.

## 8.4 Baseline locators that point to the wrong chapter

| Baseline | Claim | Baseline locator | Verified locator |
|---|---|---|---|
| 05 §VIII | MM's arrest after the G01 execution | G01-C06 | G01-C04 (G01-C06 is a later scene) |
| 05 §VIII | MM's political self-doubt | M10-C02 | M10-C01 §Ⅰ |
| 05 §VI | Oberstein's artificial eyes | M01-C04 / C07 | 義眼 hits are in M01-C03, C05, C06 and C10; main scene M01-C06 §Ⅱ. "Born blind" was not verified by my queries (盲 / 生まれつき with Oberstein in M01: no hit). |
| 05 §VII | RV's mother wound "made explicit" in M09 | M09 | First explicit at M03-C02 §Ⅳ; again at M06-C04 §Ⅲ; M09-C05 §Ⅳ adds the father |
| 04 §VII | MM–RV bond scene | M06-C05 | M06-C04 §Ⅰ L18 |
| 04 §VIII | Doubting Oberstein's emotions is prejudice | M06-C05 | M06-C04 §Ⅰ L16 |
| 04 §VIII | Dog, butler and wine | M04-C03 | M04-C02 §Ⅳ L238 |
| 04 §VII | RV asks whether he could have had a peaceful household | M09-C06 | M09-C05 §Ⅳ L410 |
| 04 §VII | MM addresses the dead RV with the "drink in Valhalla" line | M10-C08 | M10-C07 §Ⅳ L300. M10-C08 §Ⅱ L146 has MM recalling RV's 「皇帝を頼む」; M10-C09 §Ⅱ L214 is another address to the dead |
| 10 L314 | Oberstein's "three months / ten million" claim | M09-C03–05 | M09-C02 §Ⅱ L154–158 |

Locators I checked and found correct: 10 L522/L831 (M04-C09 for the looting ban; G01-C04 for the G01 incident); 09 L784–786 (M05-C05–C08 for Vermilion, roughly); 09 L855 (M09-C05 for the Uruvasi plot).

## 8.5 Baseline claims I could not verify (not inspected; neither confirmed nor refuted)

- 04: Evangeline naming Felix, and Hilda asking whether Evangeline consented. I did not inspect that scene.
- 10 L727: Oberstein anticipating that the hostage policy would provoke Reinhard's personal intervention. The text offers this as a possibility; I did not test it.
- 13 L66 ("perceptive about others; fatalistically selective about himself") and 13 L199–201 (one-line summaries). These are interpretive compressions, compatible with my record but too general to predict behaviour. Each one fits every behaviour in my sample, so as stated none is a mechanism.
- 09/13: the effectiveness and risk-tolerance columns. Out of scope, and grades are not something I may produce.

# 9. Receipt

- **Role and code:** independent specialist S04, run LOGH-MACRP-01 (Imperial core: Mittermeyer, Reuenthal, Oberstein, Müller). I worked in a separate context, on the parent agent's instruction. I did not simulate other specialists and did not see the principal's diagnosis or any other finding file.
- **Files opened:**
  - Packet: `scratchpad/macrp_work/SPECIALIST_COMMON.md` and `scratchpad/macrp_work/assignments/S04.md` only.
  - Source: windows of `scratchpad/logh_text/*.txt` chapter files as logged in section 2. G01-C04 was the only chapter read whole. The post-baseline verification windows are listed in the section 8 marker.
  - Baseline, in `scratchpad/macrp_packets/baseline/`: 05 (§§VI–IX), 04 (§§VII–VIII, Felix/Evangeline), 09, 10 and 13 (name search plus local context). I also ran a directory listing of the baseline folder, which shows file names only.
  - Not opened: the concordance; CAST files (not used as evidence); anything else in `macrp_work/`; `macrp_sealed/`; other files in `macrp_findings/`; any repository, git history or web.
- **Baseline timing:** all baseline reading took place after sections 1–7 were written. No baseline content shaped my observations or mechanisms. Section 8 and O048 come after the baseline.
- **Prior knowledge:** I recognized the work, its characters and its main plot from general knowledge. That knowledge guided which names and scenes to search for (for example the Lichtenlade coup, the Lang incident and the epithets). Every claim in this file rests on Japanese source passages I inspected. The epithets 疾風ウォルフ and 鉄壁ミュラー are used only as text-attested terms. Where I noticed a recalled detail I could not find in the text, I left it out or flagged it as unverified (for example Oberstein "born blind" in 8.4). I used no adaptation material.
- **Auto-loaded instruction files:** the workspace-level `AGENTS.md` (outside this repository), a routing note for audiovisual-tooling work. It is unrelated to this task and did not influence the work.
- **Model and reasoning settings:** the runtime names the model as Opus 5.5 (`claude-opus-5-5`). Reasoning effort and other settings are not exposed.
- **Scratch:** the helper script and scratch files were kept in `scratchpad/macrp_findings/_tmp_S04/`. That folder was deleted before finishing. The only file written is this output file.
