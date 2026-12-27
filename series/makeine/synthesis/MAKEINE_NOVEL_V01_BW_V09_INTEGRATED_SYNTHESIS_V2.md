---
title: "Makeine — Integrated Novel-Boundary Literary Synthesis (V01–BW_V09), version 2"
artifact_id: MAKEINE_NOVEL_V01_BW_V09_INTEGRATED_SYNTHESIS_V2
artifact_type: integrated_synthesis
series: makeine
source_stream: NOVEL
source_boundary: "MK-NOVEL-RUN-01 COMPLETE (V01-BW_V09; 16/16 units; 26/26 held packages reconciled; completion_commit 5da7b99d73862ca2bdaf82f9c06e22737b75cc45)"
version: "2.0"
status: canonical
supersedes: [series/makeine/synthesis/MAKEINE_NOVEL_V01_BW_V09_INTEGRATED_SYNTHESIS.md]
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: false
authority_generation: MAKEINE-NOVEL-RECONCILIATION-01
run_id: MK-NOVEL-RUN-01
basis_commit: "211f92f70406dfd41d19ccea87b0859ce129a3f0"
frozen_reading_boundary_commit: "5da7b99d73862ca2bdaf82f9c06e22737b75cc45"
downstream_evidence_basis_commit: "211f92f70406dfd41d19ccea87b0859ce129a3f0"
canonical_home: series/makeine/synthesis/MAKEINE_NOVEL_V01_BW_V09_INTEGRATED_SYNTHESIS_V2.md
created: 2026-12-06
last_updated: 2026-12-06
recommended_reasoning_class: PREMIUM_QUALITY_FIRST
reasoning_escalation_rationale: "Attributable reconciled successor to the novel-boundary integrated synthesis. It converges the frozen PR #777 reconciliation (adjudications, review amendments and coordinator decisions), the reconciled qualification of 72 roster subjects, and the corrected specialist findings, checked against the Japanese source. Every downstream literary claim, prediction status and qualification statement for the novel boundary converges here."
---

# Makeine — Integrated Novel-Boundary Literary Synthesis (`V01`–`BW_V09`), version 2

This is the standalone integrated literary synthesis of the finite Japanese prose boundary of 負けヒロインが多すぎる！
by 雨森たきび, `V01` through `BW_V09`. It supersedes version 1
([MAKEINE_NOVEL_V01_BW_V09_INTEGRATED_SYNTHESIS.md](MAKEINE_NOVEL_V01_BW_V09_INTEGRATED_SYNTHESIS.md)). It
incorporates the PR #777 reconciliation: the frozen adjudications (`RC-ADJ-…`), their review amendments, the
coordinator decisions D-01 to D-08, and the reconciled qualification of character subjects. The Japanese text
controls throughout. Where version 1 and the reconciliation disagree, this document follows the reconciliation and
records the change in the closing table.

## 0. Authorship, exposure and limitations

- **Author.** Reconciliation Phase V author S01, Claude Opus 5.5 (`claude-opus-5-5`), in a fresh context.
  - This is the same model family as Crew A and the reconciliation coordinator, so the reading is not independent of
    theirs.
  - It is independent of version 1's authoring model (Gemini 4 Neon).
  - Prior training exposure to the series cannot be excluded. No recall is used as evidence.
- **Source witness.** Every new or changed claim was checked against Crew A's reading copies of the Japanese text,
  using the reconciliation search and context tools. Locators are given in repository host-file form
  (`V09 [s029:p0673]`), converted from Crew A form with the reconciliation converter.
- **Inputs.**
  - Version 1 of this synthesis.
  - The frozen adjudication set: 193 records, 88 of them indexed to this artifact; the rest were searched by subject
    name.
  - The freeze amendments and coordinator dispositions.
  - The 72 qualification decisions.
  - Coordinator decisions D-01 to D-05 at authorship; D-06 to D-08 applied in the 2026-12-06 content-boundary sweep.
  - The claim ledger's prediction rows, for wording restoration.
- **How other crews are cited.** Crew A and Crew B are the two independent PR #777 review bodies: Crew A, a Claude
  Opus 5.5 primary-source reading frozen before any exposure to the Gemini analysis; Crew B, a fresh Gemini 4 Neon
  adversarial verification of the Gemini corpus against the source. Neither is canonical. Crew A is cited by record ID and package
  (`audits/MAKEINE_PR777_CREW_A_INDEPENDENT_READING/`). Crew B is cited by record ID only (`Crew B CB-NNN`, D-01).
- **Searches run at authorship** (results reported where used):
  - ママ and お母さん, for Nagi's address;
  - 待ちますよ; 少し妬いちゃいました; 紅の生徒会長; ２年もあれば; 全国獲ったら; 信用してないけど;
    見られると……はずかしい; かぶってる;
  - 白玉劇場; 行政には; 愛の形は様々だ; マネタイズ; 言えるわけないじゃん; 別れよう; 向山大池; 天星愛.
  - Other counts restated here come from the adjudication records, which report their own searches.
- **Exposures.** The Official Anime Guide was not opened. No anime, manga, translation, wiki, web source or Crew B
  prose was used. The context was compacted once during authorship; verification notes were carried across.
- **Limitations.**
  - At authorship, the domain synthesis successors, the revised and new monographs, the `_V2` reconstruction models
    and their fresh validation records were still being written in parallel. This document links their
    paths and restates the reconciled findings on its own rather than depending on them.
  - The front matter must occupy the first bytes of the file, so this section follows the title.
  - Version 1 claims that could not be re-verified at authorship were removed, not carried forward. The closing table
    lists them.

## 1. Boundary, corpus and epistemic discipline

### 1.1 Finite corpus

The boundary is the held Japanese prose corpus through `BW_V09`. Reaching its end is not narrative completion: the
`V09` afterword announces a tenth volume (`V09 [s041]`), and `V10` onward lies outside authorisation. The
package-level accounting below is inherited unchanged from the frozen boundary checkpoint and the source register
([MAKEINE_SOURCE_REGISTER.md](../source-inventory/MAKEINE_SOURCE_REGISTER.md),
[MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md](../checkpoints/MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md)).

| Corpus class | Held packages | Accepted units | Disposition |
| :--- | ---: | ---: | :--- |
| Main numbered volumes (`V01`–`V09`, `V08_5`) | 10 | 10 | Complete Japanese prose witnesses, including the post-afterword stories |
| First-year short-story collection (`SSS`) | 1 | 1 | `MK-SS-SSS` |
| `V01`–`V06` BOOKWALKER bonuses (incl. `MK-BW-V05-ALT`) | 7 | (within `SSS`) | Same-work witnesses of `SSS` stories; events counted once |
| Post-`V06` BOOKWALKER bonuses | 5 | 5 | `BW_V07`, `BW_V08`, `BW_V08_5`, `BW_ARTWORKS`, `BW_V09` |
| Duplicate `MK-BW-SSS` | 1 | (within `BW_V07`) | Duplicate of `MK-BW-V07` |
| Art book `MK-REF-ARTWORKS` | 1 | 0 | Non-narrative paratext |
| Official Anime Guide `MK-REF-ANIME-GUIDE` | 1 | 0 | Withheld and uninspected |
| **Total** | **26** | **16** | |

Disclosure dating follows publication of each witness. A fact first disclosed in a BOOKWALKER bonus is disclosed at
that bonus's co-publication date, not at the later `SSS` collection. Treating the bonuses only inside the `SSS` cannot
support "first disclosed in `SSS`" claims. Komari's pen name 久遠ウサギ, for example, is a `V02` disclosure
(`V02 [s016:p0072]`) (RC-ADJ-B19-01).

### 1.2 Governing disciplines

1. **Hypotheses, not endgames.**
   - `H1` denotes a non-romantic explanation (friendship, club, civic, familial, comic or performative); `H2` a
     romantic one.
   - Possessiveness, jealousy and rivalry form a separate axis. They are not by themselves evidence for `H2`
     (RC-ADJ-B06-02, B06-03, B22-07).
   - Sincere, explicit declarations of romantic love are recorded as what they are. The examples below are those
     this synthesis relies on; the list is not exhaustive. Year 1 has Yanami's to Hakamada Sousuke
     (「草介のことずっと好きだった！　今でも好き！…」, `V01 [s034:p0429]`), Komari's to Tamaki and Yakishio's to
     Ayano (§2.1). In year 2:
     - Basori Tiara's 「温水さん、好きです」 (`V08 [s037:p0516]`), clarified as romantic and joined to a request to
       date (`V08 [s039:p0005]`). It is the only sincere explicit declaration addressed to Nukumizu Kazuhiko
       in the admitted corpus (RC-ADJ-B22-01).
     - Houkobaru Hibari's spoken 「弘人のことが好きって言えなかった。父さんにも──小春にも」 (`V09 [s037:p0252]`)
       and 「……やっと言えた」 (`V09 [s037:p0254]`).
     - Sakurai Hiroto's ──ずっと好きだった、ひばり。 (`V09 [s039:p0032]`). It is unbracketed, so the text does not
       state that it was spoken. That he said it and she heard it is strongly implied: words he meant to take to the
       grave "became a secret between the two of them" (`V09 [s039:p0030]`–`[s039:p0031]`). The section then breaks
       (RC-ADJ-B05-01).
     - Mizushima Koharu's 「ヒロくん大好き！　本気で好きだった！…」 to Sakurai, as she ends their relationship
       (`V09 [s035:p0379]`).
   - Where feeling is unconfessed, disavowed or mixed, both hypotheses stay open. This synthesis prescribes no pairing.
2. **Late disclosure is not change.** A motive or history disclosed late in publication is not a new development in
   the character. Examples:
   - `SSS [s081:p0145]`–`[s081:p0148]`: Nukumizu aimed for Tsuwabuki in his third middle-school year because his sister, Nukumizu Kaju, admired it and he
     feared that if he went elsewhere she would give it up to follow him (`SSS [s081:p0147]`).
   - `V08_5 [s031:p0155]`: Yanami's free indirect ……変わるのは怖い。 It belongs to May of her first year, before
     `V01`, and concerns piercing and, figuratively, Hakamada Sousuke. Her next thought counters it
     (`V08_5 [s031:p0156]`). No later passage links it to Nukumizu (RC-ADJ-B01-10).
   - `V09`: the Houkobaru–Sakurai–Mizushima history from Mizushima Koharu's sixth-grade year onward (RC-ADJ-B04-01, B13-02).
3. **No calendar year is fixed.**
   - No narrative passage states the year.
   - The weekday-date passages are mutually consistent, but they fix a recurring set of admissible years, not one.
     Within the Reiwa range, school year 1 could begin in 2020 or 2026, and 2021 and 2027 share a calendar.
   - This synthesis therefore speaks of "year 1" and "year 2" (RC-ADJ-B19-09, B19-10).
4. **Written register is not performed voice.** Orthography, ellipses, stutter marks and dialect forms establish
   written register only, never pitch, timbre or performance.
5. **Witness hygiene.**
   - The former council president is rendered 放虎原ひばり (Houkobaru Hibari).
   - Author-side slips and prose-versus-plate discrepancies are kept as textual and visual witness phenomena. They are
     neither harmonised nor read as character traits (§6.3).
6. **Epistemic layers and channel.** Each claim keeps its layer visible:
   - what happens;
   - what is said, by whom and to whom;
   - what the narrator believes;
   - what other characters believe;
   - what is strongly implied;
   - what is plausible but unestablished.

   Speech, narration, free indirect thought, written messages and paratext are kept apart. No authorial intention is
   stated as observation (RC-XW-LIT-040). The `V06` afterword is a caution here: the author says he took Yanami for an
   『正統派ヒロイン』 until about the second volume (`V06 [s039:p0008]`).
7. **Content boundary (D-04, D-04a).**
   - No statement here characterises, ranks or speculates about sexual or intimate contact involving minor
     characters, or frames minors in sexualised terms.
   - Narrated physical acts are stated as narrated, in non-graphic terms, and left unranked.
   - Where the text leaves something unstated, this synthesis says so and goes no further.

## 2. Literary thesis (interpretation)

The following is an interpretive thesis, a plausible inference from the whole boundary. It is not an authorial
statement or a textual fact:

> *Makeine* takes romantic defeat as its starting condition and follows the losers into ordinary provincial life. In
> its second year the narrator's own deferral of an explicit confession becomes the object of his self-assessment,
> while the people around him begin to plan departures.

**Rival reading.**
- A serial and genre reading (Crew B CB-039; RC-ADJ-B16-06) accounts for the placement of many features:
  - recaps at volume openings;
  - forward-looking closing formulae;
  - the premise kept in titles, headings and paratext;
  - evenly spread catchphrases;
  - an open answer at corpus end.
- A thematic component is supported where the evidence goes beyond placement:
  - content that changes at a fixed placement;
  - withholding specific to one focalizer;
  - explicit narrated treatment of deferral (`V07 [s039:p0110]`–`[s039:p0116]`; `V08 [s039:p0050]`–`[s039:p0052]`;
    `V08_5 [s033:p0084]`);
  - the explicit refusal of the misreading convention at `V08 [s039]` (RC-ADJ-B16-02).
- The evidence partly discriminates between the readings. It favours a thematic component without excluding the
  serial one.

### 2.1 Year 1 (`V01`–`V06`, `SSS`)

**Losses.** Year 1 is built from several distinct losses:
- Yanami Anna's loss of her childhood friend Hakamada Sousuke to Himemiya Karen (`V01`).
- Komari Chika's confession to the graduating president Tamaki Shintarou, 「す、好き、です！」 (`V01 [s030:p0561]`),
  and its rejection at the `V01` weekend club camp, held before the summer holidays (RC-ADJ-B07-06), with the
  aftermath in `V03`.
- Yakishio Lemon's love for Ayano Mitsuki, who is dating Asagumo Chihaya (`V02`). She tells him 「好きだよ、光希」
  in a third-person segment that Nukumizu does not witness, and he thanks her (`V02 [s035:p0382]`–`[s035:p0385]`).
  Her interior is rendered in `V02 [s034]`–`[s035]` (RC-ADJ-B21-02).
- Shikiya Yumeko's confrontation and later reconciliation with Tsukinoki Koto. Within `V02`–`V04` their only direct
  on-page contacts are `V04 [s022]` and the Koto-focal `V04 [s028]` (RC-ADJ-B20-01); they meet again in the `V06`
  intermission (`V06 [s022:p0023]`–`[s022:p0062]`).
- Nukumizu Kaju's fear of separation from her brother, which she frames to him in separation terms (`V05`;
  RC-ADJ-B06-03).
- Yakishio's crisis in `V06`, driven by her coach's pressure and her own guilt (RC-ADJ-B09-06).

**A recurring theme: autonomy.** Across these losses runs the right to decide and to disclose one's own affairs
(RC-ADJ-B16-05). Its explicit special case is consent. It runs against Nukumizu's care-motivated interventions,
which are rebuked as 余計なお世話 yet often productive, and against surveillance gags that mostly carry no
consequence. Version 1's "non-possessive witness" is a cognate frame for the restraint strand.
- **`V01`.** Yanami rejects his unilateral ending (「そういう雑な終わりって嫌かな、少し」, `V01 [s034:p0119]`). She
  demands consultation (「…ちゃんと事前にコンセンサスを取ってください！」, `V01 [s036:p0015]`) and names the
  friendship: 「…そもそも友達でしょ。私たち」 (`V01 [s038:p0042]`).
- **`V02`.**
  - Nukumizu declines Asagumo Chihaya's request to investigate a club-mate: 「悪いけど、君だけでやってくれるかな。部活仲間を疑うようなことはしたくない」
    (`V02 [s022:p0155]`).
  - His narration resolves 俺だけは彼女の涙を忘れないでいようと、そう決めた。 (`V02 [s033:p0003]`).
  - It places the club outside Yakishio's settlement: 焼塩は自分の問題にちゃんと自分で決着をつけた。俺たちは最後まで外野の立場だ。
    (`V02 [s037:p0170]`).
- **`V03`.** Komari receives 『俺、ずっと一緒にいるから』 (`V03 [s036:p0787]`). It is a written message, withheld
  from the narration at `V03 [s036:p0709]` and disclosed only at `p0787` (RC-ADJ-B17-02). It is not speech.
- **`V05`.** Nukumizu tells Kaju: 「大丈夫、俺たちには誰にも触れられない積み重ねがあって。…」 (`V05 [s003:p1069]`).
- **`V06`.** His narration looks forward with Yakishio: いままでとは違う関係をもう一度積み直すのは不安だが、少し楽しみでもある。
  (`V06 [s037:p0142]`).
- **`SSS`.** The phrase 特別ではない普通の日々 belongs to the `SSS` afterword (`SSS [s094:p0006]`–`[s094:p0011]`). It
  is authorial paratext, not a narrative thesis.

**The narrator's self-labels** (RC-ADJ-B16-03, B16-04). Version 1 claimed that the narrator's five "defensive" labels
fall to zero in `V06`. The recount (story / heading / paratext) is:

| Term | Story | Heading | Paratext |
| :--- | ---: | ---: | ---: |
| モブ | 0 | 0 | 0 |
| 負けヒロイン | 17 | 5 | 38 |
| 勝ちヒロイン | 4 | 0 | 2 |
| 背景 | 15 (12 self-referential) | | |
| 背景キャラ | 5 | | |
| ボッチ / ぼっち | 8 (incl. `V05 [s001:p0045]`) | | |

- The absence of モブ is lexical. It says nothing about the self-framing, which `V01` states through 背景キャラ, 背景役
  and 観察者.
- None of the 17 story uses of 負けヒロイン applies to Nukumizu himself; both heroine terms label others.
- The `V06` zero on the five tracked terms is real but an artefact of term selection. Outsider self-description
  continues through:
  - 陰キャ, which rises in `V07`–`V08`;
  - 部外者 (`V06 [s021:p1073]`);
  - past-tense friendlessness;
  - a warm 観察者 (`V08 [s023:p0361]`);
  - 外野 and 外側 in `V09`.
- The self-image does change, from programmatic outsiderhood to comic group identity alongside acknowledged
  friendships, but it lags his conduct.

**Couples continue.** Defeat does not end anyone's story. The established couples (Hakamada Sousuke–Himemiya Karen,
Ayano–Asagumo, Tamaki–Tsukinoki) continue, and so do the defeated heroines' school, club and family lives.

### 2.2 Year 2 (`V07`–`BW_V09`): deferral

1. **`V07`: Shiratama Riko and the deferral credo.**
   - Riko calls herself 「…ここで時間切れになるのを待っているような卑怯者なんです。だから」
     (`V07 [s035:p0021]`), says 「……待ちますよ、私」 (`V07 [s035:p0051]`), and resolves
     「…この先５年だって１０年だって、隠し通してみせます」 (`V07 [s035:p0053]`).
   - Nukumizu's narration then states the credo ──先送り。結論をだすことだけが解決じゃない。
     (`V07 [s039:p0110]`), applies it to her case, and adds 俺は今の自分を信じない。 (`V07 [s039:p0113]`).
   - Here postponement is endorsed for others (RC-ADJ-B03-05).
2. **`V08`: the election and the confession.**
   - **Tiara's other-report.** Tiara diagnoses 「──志喜屋先輩には、自分の大切なモノをあきらめるクセがあるんです」
     and identifies with it: 「見れば分かりますよ。私も同じですから」 (`V08 [s033:p0142]`, `[s033:p0149]`). This
     is her report about Shikiya, based on observation and self-identification. It is not Shikiya's self-knowledge
     (RC-ADJ-B10-06).
   - **The election.** The sequence is explicit, but the narration states no cause for the blackout
     (`V08 [s033:p0108]`–`[s033:p0119]`) and none for the result. Hibari reads the result as the stronger feeling
     winning (`V08 [s036:p0023]`). The newspaper's claim that Nukumizu orchestrated the intrusion is called a デマ
     (`V08 [s040:p0102]`–`[s040:p0103]`), though he at once concedes it is not all デマ (`V08 [s040:p0105]`).
     Tiara is elected; the epithet 紅の生徒会長 enters the narration at
     `V08 [s035:p0011]`.
   - **The confession.** Tiara confesses on the 向山大池 bridge (`V08 [s037:p0398]`, `[s037:p0516]`,
     `[s039:p0005]`). He has never been told this before (`V08 [s039:p0022]`).
   - **The deferral is co-produced** (RC-ADJ-B03-01):
     - His spoken non-answer comes first.
     - Tiara interrupts and is the first to propose an interim arrangement:
       「──まずは友達から始めませんか？」 (`V08 [s039:p0039]`); 「そして……いつか私を好きになってもらえたら」
       (`V08 [s039:p0047]`).
     - He accepts, and only then promises to think about it (`V08 [s039:p0056]`).
     - She ratifies a pending reply and asks that it come soon (`V08 [s039:p0058]`–`[s039:p0060]`).
   - **The 人影 is withheld in two layers** (RC-ADJ-B03-04):
     - It is absent from the event narration and from the illustration.
     - It is disclosed the next day in explicit recollection, where Nukumizu links it to the moment he tried to say
       yes (`V08 [s040:p0280]`–`[s040:p0282]`). Only Yanami is present, and her face is hidden.
     - No passage through `BW_V09` identifies or revisits it.
     - Structural cues point to Yanami and to Shikiya. None is evidential for identity (§6.2).
3. **`V08_5`: recognition.**
   - His narration calls his position キープ, then acquits himself comically:
     ……いやでも、相手から先送りにしてきたんだし俺は悪くないよな。うん。 (`V08_5 [s011:p0005]`–`[s011:p0006]`).
   - The first "cannot continue" statement follows (`V08_5 [s033:p0083]`–`[s033:p0084]`). He states a selective half-truth,
     先送りを望んだのは天愛星さんだ, and at once qualifies it: このままでいいとは思わない; 甘えさせてもらっている.
   - He restates it as でも俺と天愛星さんは、いつまでもこのままではいられない。 (`V08_5 [s045:p0415]`).
   - The recognition dates from `V08_5`, not `V09` (RC-ADJ-B03-02). Of his references to the pending reply, only two
     are spoken: to Tiara (`V08 [s039:p0056]`) and to Sakurai (`V09 [s021:p0623]`).
4. **`V09`: the trio as counterpoint.** Nukumizu witnesses only part of the Houkobaru–Sakurai–Mizushima plot
   (RC-ADJ-B05-04). What reaches him, and how:

   | What | Channel |
   | :--- | :--- |
   | Hibari's admission 「弘人の恋人は私の友人で幼馴染だ。私がその関係性に甘えていたのは間違いない」 (`V09 [s017:p0341]`) | Told to him |
   | Hibari's plan: she will be the 憎まれ役 so that Sakurai and Koharu meet at the fireworks — 「…では次は私の番だ。憎まれ役になる覚悟はできている」 (`V09 [s031:p0047]`) | Told to him |
   | Koharu's account that Hiroto has long liked Hibari (`V09 [s029:p0763]`–`[s029:p0770]`) | Reported to him; he cannot decode it |
   | Koharu's public 「別れよう！」 (`V09 [s035:p0382]`) | Witnessed |

   - 介錯 occurs once in the corpus, in his own narration, as the role he assigns himself:
     そして俺に与えられた役割は──介錯なのだ、と。 (`V09 [s031:p0070]`). It is neither Hibari's word nor her role
     (RC-ADJ-B04-04, B15-02).
   - The rainy night, the fathers' confrontation, the veranda scene and the post-afterword coda `V09 [s042]` are
     third-person only, with no access for Nukumizu.
   - **The coda `V09 [s042]`.** It is Sakurai-focal and set in the spring of his first middle-school year
     (RC-ADJ-B05-03). Its 始まりがウソだって、本当になればそれでいい。 (`V09 [s042:p0048]`) is his unbracketed free
     indirect thought. 「……これでいいんだよね、ひば姉」 (`V09 [s042:p0049]`) is a soliloquy heard by no one. Only
     the reader has it.
   - **The counterpoint.** That Nukumizu applies the trio's lesson to himself is strongly implied by the sequence, not
     stated (RC-ADJ-B05-04, amended). Yanami's advice 「──楽にしてあげなよ」 (`V09 [s021:p0533]`) urges ending a
     held position; its object is not stated (RC-ADJ-B17-03).
5. **The close of `V09`** (RC-ADJ-B03-03). The final main-chapter beats run in this order:
   - the three friends' futures (`V09 [s040:p0122]`);
   - the line that no one can stay where they are (`V09 [s040:p0123]`);
   - his image of Tiara (`V09 [s040:p0124]`);
   - the murmur 「このままじゃいけないよな……」 (`V09 [s040:p0125]`), spoken unconsciously and to no one
     (`V09 [s040:p0126]`);
   - 夏はまだ始まったばかりだ。 (`V09 [s040:p0127]`).

   After these come the afterword, the coda `V09 [s042]` and the colophon, so the murmur is not the closing beat. Its
   referent is not fixed:
   - most suggested: the pending answer to Tiara (adjacency, and the echo of `V08_5 [s045:p0415]`);
   - credible rival: a general refusal of stasis drawn from the trio;
   - credible rival: his unsettled relations with several girls (`V09 [s039:p0067]`–`[s039:p0073]`), including his
     unanswered question 友達とか、恋人とか。 (`V09 [s039:p0071]`).

   The murmur restates the `V08_5` recognitions. It is not a new decision, and no action follows. By the end of
   `V09` he has given Tiara no answer.
6. **How the text evaluates deferral** (RC-ADJ-B03-05).
   - In the trio plot it evaluates deferral through consequence.
   - It evaluates Nukumizu's own deferral only through his self-assessment and through placement, with no
     consequences within the boundary.
   - "Stalling has lost its innocence" is a plausible inference about the thematic design, not an explicit verdict.
     The ethical reading and the serial-equilibrium reading remain credible rivals.
7. **女の敵 is not a verdict on deferral** (RC-ADJ-B22-06, B15-08, B16-06, B10-05).
   - **Count and order.** The label occurs 26 times; it is 24 times diegetic if the chapter title 女の敵ってだれのこと？, which appears twice
     (`V08 [s009:p0008]`, `[s037:p0001]`), is counted as paratext.
     - First use, in both disclosure order and story time: Tiara to Yakishio in Nukumizu's absence, as banter about
       his obliviousness — 「ええ、いわゆる女の敵ですね」 (`V04 [s024:p0049]`).
     - First with him present: Yanami (`V06 [s024:p0684]`).
     - First addressed to him: Komari (`V07 [s019:p0213]`).
   - **The newspaper did not coin it.** The `V08` school newspaper moved an existing in-group label into a public
     written channel (`V08 [s025:p0163]`), where Nukumizu first takes it to mean Sakurai (`V08 [s025:p0164]`).
   - **Distribution.** Thirteen of the 26 uses are in `V08`, but the label runs from `V04` to `V09`.
   - **Shikiya's token.** Shikiya's `V08` token is what Nukumizu believes he heard, a faint whisper nearly drowned by
     traffic: ──女の敵、と。 (`V08 [s031:p0125]`).
   - **What it is.** It is a running comic label for perceived conduct with several girls.

### 2.3 Departures

Year 2 places most of the cast's futures outside the club. Each item states its channel.

- **Tsukinoki Koto and Tamaki Shintarou** have graduated.
  - Koto passes 名愛学院 経営学科 (`V06 [s013:p0062]`).
  - Tamaki passes a university, reported by message (`V06 [s024:p0325]`). That it is the Nagoya national university
    is an inference from `V06 [s013:p0077]`, not a stated fact (RC-ADJ-B20-01).
- **Houkobaru Hibari** will leave for Tokyo; the plan includes a trading company (`V09 [s037:p0223]`,
  `[s037:p0244]`–`[s037:p0247]`). After the veranda night she tells Nukumizu: 「なるようになった。これで私も、心置きなく旅立てる」
  (`V09 [s040:p0081]`).
- **Sakurai Hiroto.** Spoken to Hibari alone, and told to no one before (「話すのはひばりが初めてだよ」,
  `V09 [s037:p0228]`), his plan has a fixed order: university, then a return to Toyohashi
  (「だから大学を卒業したら豊橋に戻って、この土地で生きていきたい」, `V09 [s037:p0236]`).
  - He hates the town and loves it (`V09 [s037:p0230]`, `[s037:p0233]`), and offers to take everything on so that
    she can leave: 「ひば姉は全部置いていって。心残りも罪悪感も思い出も。僕が全部引き受けるから」
    (`V09 [s037:p0247]`).
  - "Stays in Toyohashi" erases the university departure (RC-ADJ-B04-03).
  - His father's threatened transfer would place him in Hibari's grandparents' station-front apartment
    (`V09 [s037:p0096]`). Nothing says "out of Toyohashi", and the outcome is never stated
    (RC-ADJ-B04-05).
- **Komari Chika** tells Tamaki alone that she is thinking of leaving for Tokyo after graduation:
  「そ、卒業したら──東京、出ようと思って」 (`V08_5 [s034:p0173]`). Private universities are impossible for her
  family, so she is researching scholarships and dormitories, and the plan is to stay between them.
  - The only reason stated is financial, and it concerns the means. The text gives no motive for going to Tokyo
    (RC-ADJ-B08-07, amended).
  - Why she tells Tamaki is given in third-person narration: a need to tell someone that she cannot explain, and a
    wish for this once-loved senior to hear it (`V08_5 [s034:p0180]`–`[s034:p0182]`).
  - Through `V09` Nukumizu does not learn of it.
- **Yakishio Lemon** reports offers from ekiden-strong universities (`V08_5 [s036:p0037]`). The corpus ends before
  the Interhigh (`V09 [s040:p0089]`).
- **Nukumizu.** His parents have told him to leave home after graduation:
  「はい。実家には戻らない覚悟で、できるだけ遠くに行けって」 (`V08_5 [s034:p0102]`).
- **Nukumizu's unspoken reflection** (`V09 [s029:p0007]`–`[s029:p0013]`) records his beliefs, not facts
  (RC-ADJ-B08-08):
  - hedged impressions of Ayano and Sakurai;
  - Yakishio's aim for a sports recommendation;
  - a conjecture that Komari is secretly getting ahead in exam preparation;
  - for Yanami, nothing: they have never discussed 進路.
- **Yanami's post-school plans** are an explicit evidence gap. Her mentions of 将来 are jokes or advice
  (RC-ADJ-B01-12, amended).

Reading the club's comedy as shadowed by finite time is an interpretation that this placement supports. The text does
not state it.

## 3. Cross-domain convergence

The domain successors treat these findings at length:
- [Narration, Language and Multimodal Synthesis, version 2](MAKEINE_NOVEL_NARRATION_LANGUAGE_AND_MULTIMODAL_SYNTHESIS_V2.md);
- [Ordinary Life, Regional Ecology and Comedy Synthesis, version 2](MAKEINE_NOVEL_ORDINARY_LIFE_REGIONAL_ECOLOGY_AND_COMEDY_SYNTHESIS_V2.md);
- [Directed Relationships and Romantic Psychology Synthesis, version 2](MAKEINE_NOVEL_DIRECTED_RELATIONSHIPS_AND_ROMANTIC_PSYCHOLOGY_SYNTHESIS_V2.md).

The integrated findings are stated below.

### 3.1 Narration and focalization

- **Nukumizu's reliability** (RC-ADJ-B15-01).
  - As a recorder he is reliable: he reports the words, gestures and reactions that let the reader see more than he
    concludes.
  - As an interpreter of feelings between third parties he is mostly reliable, with one admitted avoidance
    (`V09 [s029:p0486]`–`[s029:p0489]`).
  - His interpretive failures concentrate on feelings directed at him, and the heroine concerned shifts by unit. They
    also concentrate on his own motives.
  - On his own feelings the late volumes move from misreading to declared opacity (`V08 [s040:p0282]`–`[s040:p0283]`;
    `V09 [s029:p0776]`).
  - His reading improves once a feeling has been declared: after the confession he infers, in question form, that
    Tiara is jealous (`V09 [s035:p0244]`–`[s035:p0246]`).
  - In the `V08` Sakurai-focal coda, Sakurai does not know why he changes topic twice (`V08 [s042:p0032]`,
    `[s042:p0036]`). At the button moment he holds back thoughts he will not pry into, and their content is unstated
    (`V08 [s042:p0052]`) (amended).
- **Third-person passages** (RC-ADJ-B15-03).
  - **In-chapter counts:**

    | Unit | Passages |
    | :--- | :--- |
    | `V01` | 0 |
    | `V02` | 2 |
    | `V03` | 0, plus an epilogue |
    | `V04` | 1 |
    | `V05` | 2 |
    | `V06` | 2 |
    | `V07` | 0 |
    | `V08` | 0 |
    | `V09` | 14 ◇-bounded segments; version 1 counted 13 and 17, and the count depends on segmentation |

    There are also 26 Intermissions and third-person post-afterword stories in `V03`–`V09`.
  - **Trend:** fenced in `V01`; then sporadic in-chapter passages; then a main body wholly in the first person, with
    Intermissions and post-afterword stories (`V07`–`V08`); then the `V09` step change.
  - **Function:** these passages disclose interiors, events and others' readings beyond Nukumizu's horizon. They are
    not a neutral "autonomous truth".
  - **Proleptic stance.** An explicitly later narrating stance appears at `BW_V08 [s002:p0150]`–`[s002:p0152]` and at
    `V02 [s014:p0024]`, so version 1's "unique retrospective prolepsis" is contradicted (RC-ADJ-B15-06, base). No
    consistent narrating frame is established.
  - **Tables of contents.** The omission of the 追憶 coda from the `V09` table of contents is the house pattern from
    `V04` on, not a distinctive signal (RC-ADJ-B15-06, amended).
- **Cover and focal heroine.** The relation is partial (RC-ADJ-B15-04, amended):
  - strong in `V02`, `V05` and `V09`;
  - split in `V06`, whose in-chapter passages belong to Koto (`V06 [s021:p0806]`) and Yakishio
    (`V06 [s024:p0542]`);
  - weak in `V07`;
  - absent in `V08`.

  Thematic, commercial and serial explanations are compatible. The author's stated aim of putting the three heroines
  on covers by volume 3 (`V09 [s041:p0012]`) supports the commercial or serial rival.
- **Interior access by character.**
  - **Shiratama Riko** is never focal. The narration nowhere renders her thoughts in free indirect or reported form
    (RC-ADJ-B21-03). Nukumizu's narration この女はすべて計算づくなのだ (`V07 [s040:p0141]`) is narrator belief.
  - **Shikiya Yumeko**'s thoughts are rendered only in `V01 [s033]` (RC-ADJ-B21-04). Elsewhere there is her spoken
    self-report in Koto's focal section (`V04 [s028:p0112]`), others' inferences and narrator conjecture. The
    premise that her inner thought is ellipsis-free is contradicted: the one candidate free indirect line opens with
    an ellipsis (`V01 [s033:p0011]`), and narrator idiom is not her idiolect
    (RC-ADJ-B10-02).
  - **Yakishio Lemon**'s interior is rendered in `V02`, `V06`, `V08_5` and `SSS` (RC-ADJ-B21-02). No rendered
    feeling is named as directed at Nukumizu. In `V06` an unnamed 不確かな感情 drives her contest with him
    (`V06 [s024:p0562]`). Her bewilderment at Komari's assumption (`V06 [s024:p0617]`) supports the momentary
    sincerity of her spoken denial (`V06 [s024:p0618]`) without settling the unnamed feeling. Nothing comparable
    exists from `V08_5` on.
  - **Komari Chika** has no rendered feeling toward Nukumizu (RC-ADJ-B21-01). Her only interior with him as object is
    a shared, comic puzzle in `BW_V07`.
  - **Sakurai Hiroto**'s interior is rendered from `V08` on, most often about Hibari (RC-ADJ-B21-05).
  - **Other narrators.** Outside embedded writings and afterwords, no section has a first-person narrator other than
    Nukumizu. First-person lines inside third-person sections are momentary free indirect discourse
    (RC-ADJ-B21-06).

### 3.2 Written language

- **そういうとこ** (RC-ADJ-B18-06, B18-02).
  - Distribution:
    - 53 idiomatic passages (54 voicings, counting both voices of the one unison line, `V09 [s029:p0700]`), or 51 passages without the
      two echo questions, from 11 speakers;
    - by speaker (voicings): Yanami 26, Yakishio 11, Nukumizu 6, Komari 3, Tiara 2, and one each for Tsukinoki, Kaju, 陽奈,
      Sakurai, Shiratama and Koharu.
  - Four speakers already use it in `V01`, and its earliest targets other than Nukumizu are in `V01`.
  - The text itself thematises its spread (`V08 [s031:p0247]`). Yanami and Koharu say it in unison:
    「「そういうとこだよ温水君！」」 (`V09 [s029:p0700]`).
  - Yakishio's そーゆー spelling and Yanami's standard spelling are tendencies, not speaker invariants.
- **Bespoke glosses** (RC-ADJ-B18-10). Between `V06` and `BW_V09` exactly two ruby glosses diverge semantically from
  the standard reading: 鎮魂歌 glossed レクイエム (`V08_5 [s016:p0009]`) and 小宇宙 glossed コスモ (`V08_5 [s016:p0082]`). Both
  are in the narrator's mock-epic diction. "Zero bespoke glosses" holds only by excluding them, and a pop-culture
  allusion is not established. The BW witnesses carry no ruby and cannot show absence.
- **Komari's speech** (RC-ADJ-B08-05). Seventeen of her lines are free of stutter marks, among them 「もう一本、いくぞ」
  to Nukumizu (`V09 [s040:p0109]`). Fifteen are addressed to Nukumizu and two to Tamaki. No written line of
  hers contains a stutter form. Version 1's "1 / 22" ratio is not reproduced.
- **Kaju's register** (RC-ADJ-B06-08, B06-09, B06-10).
  - Her baseline to her brother is です/ます. Plain forms surface at moments of jealous doubt, vulnerability, relief
    or play.
  - With Gondou Asami she speaks plain as a strong tendency, not an exclusive rule. She echoes いかんのよ twice
    in one scene (`V06 [s027:p0032]`, `[s027:p0039]`).
  - Her first person is overwhelmingly 佳樹. 私 occurs twice in speech. Institutional self-introductions use no
    pronoun.
- **Gondou Asami** is the only character who speaks distinctive East Mikawa dialect (RC-ADJ-B18-04).
  - It is her default with Kaju and her peers. She suppresses it toward Nukumizu, adults and outsiders, where it
    leaks under fluster.
  - Addressee predicts its use better than stress does.
  - いかんて is unattested. Houkobaru Hibari uses none.
  - The text never names the dialect.
- **Houkobaru Hibari** (RC-ADJ-B04-06).
  - She uses keigo only to adults in authority. Her default is a stylised authoritative plain register (だ, ではないか,
    たまえ, 君).
  - Ordinary colloquial speech appears on two axes:
    - by addressee, with her parents (`V09 [s018:p0055]`–`[s018:p0061]`);
    - by situation, with Sakurai when she is undone or speaking privately: her plea to him to stay (cited by
      locator only, `V09 [s035:p0204]`); 「……やっと言えた」 (`V09 [s037:p0254]`); 「お願い。明日の朝まで──私をひば姉と呼ばないで」
      (`V09 [s039:p0028]`).
  - No colloquial lines to Koharu were found.
- **Basori Tiara** (RC-ADJ-B03-07, B22-02, B22-03).
  - She speaks です/ます to everyone outside her family. Plain speech is attested to her younger brother at home
    (`V04 [s031:p0021]`–`[s031:p0037]`; `V08 [s017:p0303]`).
  - **Before her permission:** Nukumizu says 天愛星さん aloud 33 times, against 93 spoken 馬剃さん. She answers with a
    near-ritual 「下の名前で呼ばないでください」. In 16 of its 17 instances, and in the playful variant, she addresses it
    to him straight after his own spoken 天愛星さん. The `V06` instance is narrated as her answer to Hibari's
    「大丈夫か天愛星君」 (`V06 [s033:p0087]`–`[s033:p0089]`), which follows Nukumizu's third-person use
    (`V06 [s033:p0086]`). The only other objection is her public-assembly rebuke of Shikiya,
    「それと志喜屋先輩っ！　人前で、私を下の名前で呼ばないでくださいっ！」 (`V08 [s035:p0005]`) (RC-ADJ-B22-02
    (post-freeze correction PFC-01)).
  - **The permission:** the day after her confession she grants him alone the given name:
    「温水さんなら構いませんよ、下の名前で呼んでも」 (`V08 [s040:p0208]`).
  - **After it:** his speech has no spoken 天愛星(さん) against 12 馬剃さん, while narration keeps 天愛星さん
    throughout. The change is a reversal, and its motive is unestablished.
- **Pronouns.**
  - Yanami Anna says あたし exactly three times, all to Nukumizu at moments of mild face-threat or surprise
    (`V02 [s020:p0229]`; `SSS [s028:p0075]`; `SSS [s067:p0025]`). "Rare and affect-linked" is plausible; "strictly
    an acute stung spike" is contradicted for two of the tokens (RC-ADJ-B18-03).
  - Yakishio Lemon says 私 three times, all to Nukumizu (`V01 [s020:p0099]`; `V06 [s013:p0286]`;
    `V06 [s015:p0291]`), and 私たち once (`V02 [s028:p0155]`). A rule framed as breaches of her あたし paradigm must
    list four loci (RC-ADJ-B18-01).
- **Address by given name.**
  - Riko says 和彦さん 20 times, only in `V08_5 [s024]` and `V09 [s017]`. Eleven uses are before the deceived
    audience; eight are alone with Nukumizu, as a voluntary extension of the pretence; one is at a classroom door
    before her classmates (`V09 [s017:p0090]`). The form belongs to the pretence and its audiences, extended at her
    discretion. It is not confined to one window (RC-ADJ-B11-09).
  - Shikiya says 「和彦……どうかした……？」 once in the corpus, inside a role-play in which 和彦 is also his cover
    name (`V07 [s025:p0758]`). He answers in role (`V07 [s025:p0759]`) (RC-ADJ-B22-04).
- **Family address.** Yakishio's sister Nagi calls their mother ママ (`V08_5 [s023:p0030]`). No Nagi お母さん was
  found in `V06` or `V08_5`, so version 1's contrast does not hold (RC-XW-LIT-038, verified at authorship).

### 3.3 Ordinary life, place, calendar and comedy

- **Preference basis.** The five-way discipline still applies: genuine taste, economic constraint, relational
  accommodation, domestic caretaking and comic performance.
  - Komari's 「あ、飽きる飽きないじゃ、ない。安いか、否か──そ、それだけだ」 (`SSS [s035:p0021]`) is a stated price
    criterion.
  - Asagumo's 「お気になさらず、単なる糖分補給です。…」 (`V02 [s022:p0119]`) is comic performance.
- **The Yanami household** (RC-ADJ-B02-12).
  - **Established:**
    - Her mother works at the 市役所 (`V05 [s003:p1625]`) and drives.
    - Yanami is an only child.
    - Her father's income is irregular and comic, all by her own report.
    - The family dines out and spends on ordinary treats. Hardship cues are episodic and comic, and she twice rebuts
      the assumption that she lacks money.
  - **Not established:**
    - affluence, chronic poverty or any debt;
    - consequences of the past 印鑑 episode (`V08 [s013:p0065]`);
    - that it is the Toyohashi city hall.
  - **Version 1 errors.** Her "insistence" on ¥500 is contradicted: Nukumizu asked for the money
    (`V08 [s037:p0095]`–`[s037:p0098]`). Version 1's "structural debt triggered by 印鑑" has no textual basis.
- **Place.**
  - 向山大池 is about fifteen minutes by bicycle from Tsuwabuki (`V04 [s034:p0267]`). Its bridge is the scene of
    Tiara's confession (`V08 [s037:p0398]`).
  - Nukumizu places Yakishio's home near Toyohashi Park, within walking distance of his own (RC-ADJ-B09-07).
  - A discount store with a Santa-hat penguin sign is described, but not named; the brand is extra-textual
    (RC-ADJ-B19-09).
- **Calendar** (RC-ADJ-B19-09, B19-10).
  - The year is unstated. The `V09` fireworks are late for a diegetic reason, 今年は準備の都合でいつもより一週遅いが
    (`V09 [s033:p0023]`); no Olympic Games is named or implied.
  - The `V08` banknotes (渋沢栄一 and 北里, without denominations or dates; `V08 [s025:p0004]`–`[s025:p0005]`) are
    anachronistic only on an external assumption about the year. They are consistent if year 2 falls in 2027.
- **Comedy and gravity** (RC-ADJ-B16-01, B16-02).
  - **Examples by mode:**
    - comic sophistry: Koikawa Tsukushi's label 白玉劇場, in her focal narration, for Riko's performance (`BW_V08_5 [s002:p0408]`);
    - register collision: Shikiya's 「行政には……勝てない……」 (`V07 [s025:p0739]`), and Hibari's
      「愛の形は様々だ。…」 after she assumes Tiara and Shikiya are a couple (`V05 [s001:p1351]`–`[s001:p1353]`);
    - mercenary narration: Koikawa's マネタイズの予感 (`BW_V08_5 [s002:p0147]`);
    - narratorial deadpan: すごいぞ八奈見。この女、恋愛以外は運がいい。 (`V09 [s021:p1003]`), after Yanami draws
      the event character on Nukumizu's game account.
  - **Relation to romantic peaks.** Through `V07`, romantic peaks are regularly followed by a comic turn that frames
    rather than erases them.
  - **Comedy and grief.** No examined comic turn ridicules grief. Comedy around grief comes from the griever,
    accompanies it, or sits across a focalizer break. Version 1's "never trivialises pain" becomes "no located
    instance".
  - **Changes in position:**
    - sincere chapter-final beats from `V04`;
    - narratorial forward-looking closes in `V06`, `V07` and `V09`;
    - the first undeflated romantic close, with the misreading convention explicitly refused, at `V08 [s039]`;
    - comedy before reflection at the close of `V09`.
  - **Bonus frames** are not exempt from tenderness: `BW_ARTWORKS` ends undeflated. No single device governs the
    final beats.

### 3.4 Directed relationships

Relations are asymmetric. Each direction is stated with its channel, and nothing here settles a pairing.

- **Nukumizu and Yanami Anna** (RC-ADJ-B01-01, B01-02, B01-06, B01-07, B01-08, B22-07, B20-06).
  - **Yanami toward him.**
    - Across `V03`–`V09`, whenever he is linked with another girl, she needles, shows displeasure and intervenes. She
      frames these reactions as club rules, alliance (抜け駆け) or envy, projects jealousy onto him, and never calls
      herself jealous.
    - She kicks him six times in `V09`:
      - three follow another girl's attention to him, or his to her (Koharu's praise; his compliment to Tiara;
        Tiara's completed feeding of a lozenge);
      - one follows Tiara's arrival on an outing he double-booked;
      - one follows his botched praise of Yanami;
      - one has no stated trigger.
      She gives no reason for any of them (RC-ADJ-B01-07, amended).
    - Her one explicit possessive claim needs its sequence:
      - 「付きあってませんが！」 (`V09 [s029:p0664]`) answers Koharu's direct question. It precedes the claim and is
        not a walkback.
      - 「温水君は私のなんですけどっ?!」 (`V09 [s029:p0673]`) answers Koharu's use of that denial and her pulling
        Nukumizu toward the hotel.
      - She at once disowns "that meaning" without saying which: 「いや待って。違うの。そういう意味じゃなくて。ねえ、分かるよね？」
        (`V09 [s029:p0677]`).
      - She rejects his club-standing gloss (`V09 [s029:p0684]`), and tells Koharu it is "not OK" while "not like
        that" (`V09 [s029:p0693]`).
      - No line withdraws the claim or states her meaning.
    - Only the first disclaimer is immediate, and none asserts a non-romantic sense. Version 1's "instant walkbacks"
      is rejected.
    - Elsewhere the narration labels her reactions 嫉妬 (e.g. `V04 [s030:p0047]`, `V07 [s015:p0038]`,
      `V07 [s017:p0384]`); at the `V09` claim scene it records no such label, and his narration denies any claim on
      him (`V09 [s029:p0682]`).
    - In her own focal section she is relieved, なぜか, that nothing happened with Yakishio (`V08_5 [s049:p0076]`).
    - **Status.** Possessive and jealous friction is explicit. Its romantic meaning is unestablished.
  - **Nukumizu toward her.** His narration reports reactions tied to Yanami. From `V08_5` on each is uncaused or
    marked なぜか, and he names no feeling. Examples:
    - a glance at the door when her name lights his phone (`V09 [s017:p0024]`);
    - 目を奪われた (`V09 [s021:p0528]`);
    - a damp palm (`V09 [s021:p0764]`);
    - なぜが俺は胸が詰まって、言葉が出なくなる。 (`V09 [s029:p0476]`).
  - The door glance shows her on his mind, not what he feels.
  - The voice of ここにはいないだれかの声 that he longs to hear (`V09 [s029:p0776]`) is unnamed. Yanami is one
    candidate (RC-ADJ-B20-06, amended).
  - In `BW_V09` he privately resolves to tell Himemiya to watch out for her (`BW_V09 [s002:p0234]`).
- **Nukumizu and Basori Tiara** (RC-ADJ-B22-01, B03-01, B03-06, B03-09, B22-02).
  - **Tiara toward him.**
    - She is an explicit suitor: confession, dating request, and the interim arrangement she proposes (§2.2).
    - In `V09` she says 「……少し妬いちゃいました」 (`V09 [s017:p0057]`).
    - She offers him food from her own hand twice: the shaved-ice spoon, intercepted by Yanami
      (`V09 [s035:p0077]`–`[s035:p0081]`), and the blueberry lozenge, completed (`V09 [s035:p0234]`–`[s035:p0243]`).
  - **Nukumizu toward her.**
    - His narration hypothesises her jealousy in question form. It casts the flirting as her 誤解 and defers
      ("enjoy the moment"; `V09 [s035:p0246]`–`[s035:p0256]`).
    - Her actual jealousy is plausible but unconfirmed.
    - He gives no answer through `V09`.
  - **The `BW_V09` photograph.** Tiara protests being photographed and deletes the photo. Nukumizu covertly restores
    it against her evident wish and hides this from Yanami (`BW_V09 [s002:p0210]`–`[s002:p0280]`).
    The frame is comic, with no consequence or explicit evaluation; his motive is unstated and not characterised
    (D-04).
- **Nukumizu and Yakishio Lemon** (RC-ADJ-B09-07, B09-10, B07-04).
  - **Her denial and later hints.** She denies romantic feeling explicitly, to Komari:
    「待って小鞠ちゃん。あたし、ぬっくんのことは友達として好きだけど、恋愛感情とかそういうのはないよ」
    (`V06 [s024:p0618]`). Later she gives an ambiguous hint: 「２年もあれば、あたしの髪も伸びるかな……って」
    (`V06 [s035:p0102]`).
  - **The hug condition.** She attaches a hug to winning the nationals: 「それじゃ、全国獲ったらハグしてもらおっかな」
    (`V08 [s040:p0130]`). No passage returns to it (RC-ADJ-B20-05).
  - **The Nagoya night (`V08_5`).**
    - She organises it under a toothbrush pretext (`V08_5 [s034:p0410]`); the returned set strongly implies the
      pretext was false (`V08_5 [s049:p0021]`).
    - At the 恋人の聖地 she does something at the heart-card fence and hides it (`V08_5 [s036:p0069]`–`[s036:p0086]`).
      What she did is withheld; `V09 [s027:p0122]` is only a cut-off allusion.
    - She murmurs to him 「ぬっくんには、小鞠ちゃんと八奈ちゃんがいるもんなー」 (`V08_5 [s036:p0119]`).
    - Watching him, she says 「────浮気だよ」 into the phone to Yanami (`V08_5 [s036:p0132]`–`[s036:p0134]`).
  - **The shampoo (`V09`).** Her shampoo stays at his house. He thinks of returning it because they are not
    dating (`V09 [s039:p0067]`), then uses it. She notices and whispers a tease about it (`V09 [s040:p0030]`).
    He decides he was being teased (`V09 [s040:p0033]`).
  - **Status.** Her aims are not disclosed. That she provokes Yanami is shown in conduct. The catalyst reading and the
    veiled-claim reading are both plausible; romantic interest is unestablished.
- **Nukumizu and Komari Chika** (RC-ADJ-B07-02, B07-03, B07-06, B07-07).
  - **The `V05` chocolate.** She makes him taste chocolate from her own bag. It includes one redder cassis heart he did
    not see made (`V05 [s002:p0158]`–`[s002:p0206]`). The recipient is him alone. Its meaning is unstated, and it is
    never called 本命.
  - **浮気者.** Each of her 浮気者 follows his turning to another group for help. The disloyalty-to-side sense is the
    reading anchored in her own words. A romantic undertone is available, but the word alone is not evidence of
    romantic feeling.
  - **Trust.** She tells him 「し、信用してないけど、信じてる」 (`V08 [s025:p0038]`).
  - **Status.** An unacknowledged attachment is strongly implied by accumulation and by third-party readings, several
    of them romantic. Its romantic nature is not stated and remains unestablished (amended).
  - **The `V09` sparklers.** They rhyme in detail with the `V01` camp. ──前回の合宿で、小鞠の恋は終わった。
    (`V09 [s040:p0103]`) names no object, but by the corpus it is her love for Tamaki. His narration hedges that she
    may have changed most in the year (`V09 [s040:p0104]`). Reading the echo as closing her Tamaki arc and turning to
    his deferred answer is plausible. It is not evidence about her feeling toward him.
- **Nukumizu and Shikiya Yumeko** (RC-ADJ-B21-04, B22-04, B06-06, B10-07).
  - **Conduct and speech in the shown scenes:**
    - her 「見られると……はずかしい……」 (`V06 [s033:p0206]`);
    - the single 和彦 in role-play (§3.2);
    - her question to Kaju, 「温水君……私のこと……なにか言ってた……？」 (`V08_5 [s028:p0049]`);
    - at the `V09` fireworks, 「それは分かる……けど……不満……」 (`V09 [s035:p0046]`), then, as she turns to go, his unvoiced wish ──もう少しだけ。 (`V09 [s035:p0060]`); she vanishes into
      the crowd before the words leave his mouth (`V09 [s035:p0061]`) (RC-ADJ-B10-07).
  - **Interior.** Her interior after `V01` is labelled inference.
  - **The neck mark.** He later finds a glittery pink mark on his neck (`V09 [s039:p0050]`). He surmises, hedged and
    broken off, that it dates from the `V09 [s035]` encounter with Shikiya (in narration:
    ひょっとしてこれ、志喜屋さんに絡まれてるときに──, `V09 [s039:p0052]`). The text does not say how the mark got there.
    `口紅……？` (`V09 [s039:p0053]`) is untagged. Its owner and occasion remain his surmise; an alternative-owner rival
    in RC-ADJ-B10-07 is not carried forward (D-04, D-08).
- **Nukumizu and Shiratama Riko** (RC-ADJ-B11-05, B11-09, B11-10, B21-03).
  - **Her dating statements** fall into four frames:
    - staged before deceived audiences;
    - unstaged, with the frame discussed;
    - pretence extended without the deceived audience;
    - performance before third parties.
  - **Motives** are disclosed only through her own statements and narrators' attributions.
  - **Non-exclusive signalling.** Tanaka Yuuji reports her signal invitation to him (`V08 [s037:p0241]`), and she
    clasps Tamaki's hand (`V08 [s027:p0060]`).
  - **Mask fatigue.** 「お姉ちゃんとお兄ちゃんの前で、いい子の私でいるのは──少しだけ疲れます」
    (`V08_5 [s024:p0246]`).
  - **Status.** Her stance toward Nukumizu is known only through speech and conduct.
- **Nukumizu and Nukumizu Kaju** (RC-ADJ-B06-02, B06-03, B06-04, B06-05, B06-06).
  - **Her account of herself.** To her brother she frames her feelings only as joy at his new friendships and unease
    at no longer looking after him (`V05 [s003:p0951]`–`[s003:p0964]`). Otherwise, in the loci examined, she
    describes them only to Asami, and she never sincerely applies 恋 or 恋人 to them. To Asami she says 「言えるわけないじゃん！　佳樹、妹だよ?!」 (`V05 [s003:p0720]`).
  - **The `V05` cheek kiss.** Recalling his claim that she would step aside, she says 「……ちょっとだけ違うかもです」
    (`V05 [s003:p1168]`), kisses his cheek (`V05 [s003:p1172]`) and offers a chocolate pretext (`V05 [s003:p1178]`).
    The text does not state what the kiss expresses, and this synthesis does not rank readings of it.
  - **Status.** A romantic-type component is a plausible hypothesis supported by implication, beside a credible
    familial-exclusive rival.
  - **Rivalry.** Her rivalry is selective, not confined to one archetype:
    - mainly against Riko: 「──あの人は佳樹とかぶってる気がするの」 (`V07 [s042:p0031]`);
    - against an unknown woman, who turns out to be Koharu;
    - against the unidentified source of the `V09` mark.

    She endorses other candidates.
  - **The `V09` mark.** She knows a mark exists, not its owner (`V09 [s039:p0049]`–`[s039:p0059]`).
  - **His side.** Nukumizu's feelings for her are presented only in familial and protective terms. The nearest
    exception is a comic deflection, a marriage-age joke (`BW_V06 [s002:p0015]`). The claim is bounded by search.
- **The `V09` trio** (RC-ADJ-B05-02, B05-03, B04-01, B17-03).
  - **The hut night** (Sakurai-focal; explicit). Hibari is found in the hut at night in the rain after her father
    disowned her brother. She refuses to go home and asks Hiroto to stay.
    - She puts her arms around him from behind (`V09 [s035:p0202]`). Her plea to him to stay (`V09 [s035:p0204]`)
      is cited by locator only.
    - Her hands tremble, and the narration attributes the trembling to fear, not to cold or sadness
      (`V09 [s035:p0205]`–`[s035:p0206]`).
    - He lays his hand over hers (`V09 [s035:p0208]`).
    - The scene breaks off (`V09 [s035:p0209]`), and the text does not narrate what follows.
  - **Later framings.**
    - Hibari's free indirect self-reproach during the fathers' quarrel: everything is breaking because of her; she
      had sought him out of 心細さ; and this collapse is retribution for betraying his trust and Koharu
      (`V09 [s037:p0103]`–`[s037:p0105]`).
    - Koharu's certainty, limited in the narration to なにかがあった (`V09 [s035:p0364]`), and her public false alibi
      (`V09 [s037:p0114]`–`[s037:p0128]`).
    - The fathers' quarrel fuses an accusation about the children's night with the grandfather's property
      (`V09 [s037:p0069]`–`[s037:p0133]`). These are characterisations, neither endorsed nor refuted by the
      narration.
  - **Koharu's cut-off words.** Koharu's sixth-grade 「ヒロくんとひばりのことだけど──」 is cut off. Its content is not
    narrated, and it cannot have concerned the rainy night, which she infers only later (RC-ADJ-B04-01).
  - **Resolutions.**
    - Koharu ends her relationship with Sakurai: 「別れよう！」 (`V09 [s035:p0382]`).
    - Hibari and Sakurai declare themselves on the veranda (§1.2).
    - What happens after the veranda scene, which breaks at `V09 [s039:p0033]`, is left unstated.
- **Established couples.** In `V02`, and only there, Ayano–Asagumo is presented as at risk. After `V02` the
  pair-focused passages present comic friction only (RC-ADJ-B12-06, amended). Ayano's secret cram-school camp
  (`V09 [s025:p0060]`) has the stated aims of catching up with her and surprising her. The "trouble" is the
  narrator's foreboding (`V09 [s025:p0064]`), not doubt voiced by either partner.
- **Bonds without Nukumizu.**
  - Kaju and Asami (`V05`, `V06 [s027]`, `V07 [s042]`);
  - Koto and Shikiya (`V04 [s028]`);
  - Yakishio and Komari (`V06 [s024]`, Yakishio-focal);
  - Himemiya's tact toward Yanami (RC-ADJ-B13-11);
  - Koikawa's newspaper-club comrades and the bird-watching coda (RC-ADJ-B13-06).

  These show that the cast has lives the narrator does not see.

## 4. Character architecture and qualification

The reconciliation re-decided qualification over a normalised roster of 72 subjects. Version 1 had 56 profiles. The
decisions are recorded in the reconciliation record and adopted by D-05:

| Outcome | Count |
| :--- | ---: |
| Qualified for a full monograph | 17 |
| Qualified at narrow scope | 4 |
| Deferred | 14 |
| Not assessed (not recorded as outcomes) | 37 |

**Rules applied.**
- **R1, eligibility from the whole corpus** (RC-ADJ-B13-01, base and amended):
  - initiation §5.5.1 sets no interior-access condition;
  - eligibility rests on convergent conduct, variation across interlocutors, costly choices and stabilising
    constraints;
  - absence of focal narration limits interior claims to labelled inference; it does not by itself defer;
  - class counts, unit counts and line counts locate evidence but are not criteria.
- **R2, a concentrated sequence can qualify** when it contains several episodes, a choice under cost and a stabilising
  constraint (RC-ADJ-B13-02).
- **Qualification is not modelling** (RC-ADJ-B13-03). Literary qualification is separate from modelling readiness,
  and neither confers a grade.

**Ledger vocabulary (D-05).**
- The 21 monograph subjects (the 20 existing monographs, revised in place, and Hakamada Sousuke's new one) are
  `COMPLETE_AT_BOUNDARY` since their acceptance on 2026-12-06. Under D-05 they were held at
  `REASSESS_AFTER_REVISION` until their monographs passed separate self-containment and fidelity acceptance.
- Deferred subjects are `DEFERRED_EVIDENCE`.

**Monograph subjects** (paths relative to `series/makeine/`):

| # | Subject (subject ID) | Qualification and declared scope | Monograph |
| :-: | :--- | :--- | :--- |
| 1 | Nukumizu Kazuhiko (`MK-SUBJ-NUKUMIZU-KAZUHIKO`) | Full monograph, `V01`–`BW_V09`; narration offered as self-report kept apart from shown conduct (RC-ADJ-B15-01) | [link](../characters/nukumizu-kazuhiko/MAKEINE_NUKUMIZU_KAZUHIKO_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 2 | Yanami Anna (`MK-SUBJ-YANAMI-ANNA`) | Full monograph, `V01`–`BW_V09` | [link](../characters/yanami-anna/MAKEINE_YANAMI_ANNA_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 3 | Yakishio Lemon (`MK-SUBJ-YAKISHIO-LEMON`) | Full monograph; thin `V07` and `V09` presence and the withheld post-`V06` interior about Nukumizu stated | [link](../characters/yakishio-lemon/MAKEINE_YAKISHIO_LEMON_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 4 | Komari Chika (`MK-SUBJ-KOMARI-CHIKA`) | Full monograph; romantic attachment to Nukumizu presented as plausible inference with a co-equal rival | [link](../characters/komari-chika/MAKEINE_KOMARI_CHIKA_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 5 | Nukumizu Kaju (`MK-SUBJ-NUKUMIZU-KAJU`) | Full monograph, `V01`–`BW_V09` | [link](../characters/nukumizu-kaju/MAKEINE_NUKUMIZU_KAJU_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 6 | Shikiya Yumeko (`MK-SUBJ-SHIKIYA-YUMEKO`) | Full monograph; interior after `V01` is labelled inference | [link](../characters/shikiya-yumeko/MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 7 | Basori Tiara (`MK-SUBJ-BASORI-TIARA`) | Full monograph, `V03`–`BW_V09` | [link](../characters/basori-tiara/MAKEINE_BASORI_TIARA_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 8 | Shiratama Riko (`MK-SUBJ-SHIRATAMA-RIKO`) | Full monograph over her whole presence (`V07`–`BW_V09`); no focal narration; interior labelled inference; the "all calculated" gloss is narrator belief | [link](../characters/shiratama-riko/MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 9 | Houkobaru Hibari (`MK-SUBJ-HOUKOBARU-HIBARI`) | Full monograph; `V09` discloses her earlier history; D-04 applies to the hut night | [link](../characters/houkobaru-hibari/MAKEINE_HOUKOBARU_HIBARI_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 10 | Sakurai Hiroto (`MK-SUBJ-SAKURAI-HIROTO`) | Full monograph, `V04`–`BW_V09`; depth concentrated in `V08`–`V09` | [link](../characters/sakurai-hiroto/MAKEINE_SAKURAI_HIROTO_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 11 | Tsukinoki Koto (`MK-SUBJ-TSUKINOKI-KOTO`) | Full monograph; no focal section after the move to Nagoya; absent from `BW_V08` and `BW_V09` | [link](../characters/tsukinoki-koto/MAKEINE_TSUKINOKI_KOTO_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 12 | Asagumo Chihaya (`MK-SUBJ-ASAGUMO-CHIHAYA`) | Full monograph; home and family unknown | [link](../characters/asagumo-chihaya/MAKEINE_ASAGUMO_CHIHAYA_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 13 | Mizushima Koharu (`MK-SUBJ-KOHARU`) | Full monograph, `V09`-centred (R2); school life and family unknown; D-04 applies | [link](../characters/mizushima-koharu/MAKEINE_MIZUSHIMA_KOHARU_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 14 | Gondou Asami (`MK-SUBJ-GONDOU-ASAMI`) | Full monograph, `V02`–`BW_V08_5`; dialect is a spoken-register marker, absent from her focal thought | [link](../characters/gondou-asami/MAKEINE_GONDOU_ASAMI_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 15 | Amanatsu Konami (`MK-SUBJ-AMANATSU-KONAMI`) | Full monograph; comic framing lowers the weight of trait claims from gag scenes; age 26 against 28 an unresolved slip | [link](../characters/amanatsu-konami/MAKEINE_AMANATSU_KONAMI_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 16 | Konuki Sayo (`MK-SUBJ-KONUKI-SAYO`) | Full monograph; interior beyond `V01` labelled inference; her innuendo toward students described non-graphically (D-04) | [link](../characters/konuki-sayo/MAKEINE_KONUKI_SAYO_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 17 | Himemiya Karen (`MK-SUBJ-HIMEMIYA-KAREN`) | Full monograph, proportionate; her "honours student, bilingual" reputation is Koikawa's focal hyperbole | [link](../characters/himemiya-karen/MAKEINE_HIMEMIYA_KAREN_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 18 | Tamaki Shintarou (`MK-SUBJ-TAMAKI-SHINTAROU`) | Narrow scope: the club, Tsukinoki and Komari system (`V01`–`V06`) plus alumni appearances; interior limited to the `V08_5 [s034]` fragment; family unknown | [link](../characters/tamaki-shintarou/MAKEINE_TAMAKI_SHINTAROU_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 19 | Ayano Mitsuki (`MK-SUBJ-AYANO-MITSUKI`) | Narrow scope: his conduct in the Yakishio, Asagumo and Nukumizu relationships; sparse, momentary interior only in `V02 [s035]` (`V02 [s035:p0221]`–`[s035:p0227]`); elsewhere interior is labelled inference (RC-ADJ-B13-10, amended) | [link](../characters/ayano-mitsuki/MAKEINE_AYANO_MITSUKI_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 20 | Koikawa Tsukushi (`MK-SUBJ-NEWSPAPER-CLUB-GIRL`) | Narrow scope: fund-raiser and interviewer in `V08_5 [s041]`, `BW_V08_5`, `V09 [s025]` and `BW_V09`; identity with the unnamed `V08` camera girl strongly implied; motive explicit (`V08_5 [s041:p0010]`) | [link](../characters/koikawa-tsukushi/MAKEINE_KOIKAWA_TSUKUSHI_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| 21 | Hakamada Sousuke (`MK-SUBJ-HAKAMADA-SOUSUKE`) | Narrow scope, new monograph: the `V01` rejection arc and peer role, later cameos, and the year-1 analepsis `V08_5 [s029]`–`[s032]`; interior confined to `V08_5 [s029]` and `[s031]` (`V08_5 [s029:p0005]`); abstains on romantic interiority with Himemiya and on regret about Yanami (RC-ADJ-B13-04) | [link](../characters/hakamada-sousuke/MAKEINE_HAKAMADA_SOUSUKE_NOVEL_V09_CHARACTER_MONOGRAPH.md) |

Version 1 counted Ayano among its 20 completed subjects and deferred Hakamada on a claimed absence of focalization.
That absence is false (`V08_5 [s029:p0005]`; RC-ADJ-B13-01, B13-04).

**Deferred subjects** (`DEFERRED_EVIDENCE`): Tanaka Yuuji, Shiratama (Tanaka) Minori, Kurata Ritsuko, Niina Sanae,
Tachibana Satoshi, Komari Susumu, Komari Hina, Yakishio Yuuko, Yakishio Nagi, Houkobaru Natsumi, Houkobaru Hibari's
father, Sakurai Hiroto's father, Basori Takashi and Hakamada Mikoto. For the two fathers the ground is evidential
(one shown scene plus reports), not narrative role (RC-ADJ-B13-02).

## 5. Character reconstruction and validation

All reconstruction models and validation records carry `do_not_use_as_literary_evidence: true`. They are firewalled
from literary evidence.

**What the predecessor validation established** (RC-ADJ-B20-08).
- The ten predecessor validation records contain no out-of-sample test.
  - The retrospective test fits passages that were used to build the model.
  - The remaining six tests check whether model sections cover synthetic scenarios and reject validator-authored
    decoys.
  - No generated behaviour, withheld passage or pre-fixed output scoring exists. "Held-out" refers only to future
    `V10`+ text.
- One initially partial outcome (Sakurai, interlocutor substitution) became supported after the model was edited.
- The 70 supported outcomes therefore establish internal coverage and consistency only. At most this is a
  retrospective consistency audit, not empirical validation.
- The records' exposure disclosures and the absence of promoted rules stand.

**Defects found in the predecessor models**, beyond that ceiling:

| Model | Defect | Basis |
| :--- | :--- | :--- |
| Yanami | An interlocutor test ratified a false premise: ぬるま湯くん is said only by Niina Sanae (five times), never by Yanami. This is a concrete instance of the circularity Crew B CB-002 describes | RC-ADJ-B02-10 |
| Yanami | The decision axis anchored on ……変わるのは怖い。 is unsupported | RC-ADJ-B01-10 |
| Yanami | The あたし decoy anchor overstates | RC-ADJ-B18-03 |
| Yanami | The "probe then immediate walkback" rule is contradicted | RC-ADJ-B01-01, B01-02 |
| Sakurai | The deterrence rule's anchor is a misreading: his 「…じゃあ今度は僕の番じゃないかなって」 (`V09 [s029:p0256]`) is a turn to deceive Koharu into a talk. The rule survives re-anchored | RC-ADJ-B04-02 |
| Hibari | The 介錯 anchor is misattributed | RC-ADJ-B04-04 |
| Hibari | "Fear of abandonment" is contradicted as the cause of her trembling | RC-ADJ-B05-02; `V09 [s035:p0206]` (narrated cause) |
| Riko | A single-window 和彦さん rule is falsified | RC-ADJ-B11-09 |
| Riko | The love-talk scene's aim at Kaju is explicit | RC-ADJ-B11-10 |
| Kaju | Register exclusivity and pronoun rules are overstated | RC-ADJ-B06-08, B06-09, B06-10 |
| Kaju | The neck mark's owner is unknown to her | RC-ADJ-B06-06 |
| Yakishio | 私 loci are three plus one 私たち | RC-ADJ-B18-01 |
| Yakishio | そーゆー is a tendency | RC-ADJ-B18-02 |
| Tiara | Register, given-name reversal and the `BW_V09` photograph framing are corrected | RC-ADJ-B03-07, B22-02, B22-03, B03-09 |
| Shikiya | Ellipsis-free thought is not shown | RC-ADJ-B10-02 |
| Shikiya | 和彦 is said once, in role | RC-ADJ-B22-04 |
| Shikiya | The neck mark's link to her is his surmise | RC-ADJ-B10-07 |
| Komari | The Tokyo motive is unstated, and 抜け駆け is Nukumizu's conjecture | RC-ADJ-B08-07, B08-08 |
| Kazuhiko | The deferral is co-produced, and the closing murmur is not a decision | RC-ADJ-B03-01, B03-03 |

**Successors.**
- Successor models are written at `reconstruction/MAKEINE_<SUBJECT>_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md`. Each is
  checked by fresh validators in a new `…_VALIDATION_RECORD_V2.md`, and every test is labelled retrospective.
- Their coverage is described in prose, without labels:
  - Yakishio is modelled at her `V08_5` state;
  - Shikiya and Riko are modelled for conduct and voice only, abstaining on inner states.
- No rule is promoted.
- No model exists for Tsukinoki Koto, and none is created here. The reconciliation record notes the coverage gap
  (D-05).
- The predecessor models and validation records are preserved as history.

**Source-fidelity gains from version 1 that survive re-checking.**
- The `V09` gacha draw is made on Nukumizu's account with Yanami drawing (`V09 [s021:p1001]`–`[s021:p1003]`).
- On the council whiteboard it is Hibari who drew オジペン: 「可愛いだろう？　ペンギン人間の新形態、オジペンだ」
  (`V08 [s036:p0050]`).
- 白玉さんは天星愛さんとも上手くやっているようだ is Nukumizu's narration summarising what Sakurai told him
  (`V08_5 [s033:p0039]`; version 1 cited `V08_5 [s034:p0039]`, a different line).

## 6. Predictions, unresolved items and witness register

### 6.1 Predictions

The claim ledger ([MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md](../ledgers/MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md)) holds
44 bounded forecasts (`MK-PRED-0001`–`0044`). Their statuses after reconciliation:

| Status | Count | Notes |
| :--- | ---: | :--- |
| Confirmed | 28 | Two (`0008`, `0019`) are core hits with a missed component |
| Partly confirmed | 6 | `0012`, `0014`, `0027`, `0032`, `0033`, `0034` |
| Falsified within the window | 1 | `0022` |
| Open | 9 | Table below |

Changes from version 1:
- **`0014`** becomes partly confirmed. Its middle-school branch is met; its captain-friction branch is not, since the
  pressure on Yakishio comes from the coach (RC-ADJ-B09-06).
- **`0022`** is falsified inside its own `V06`–`V07` window: one of three sub-hooks has no follow-up. The `V08` payoffs
  lie outside the window (RC-ADJ-B20-02).
- **`0008`** misses its handkerchief component and overstates "Tamaki reconciled" (RC-ADJ-B20-01).
- **`0019`** misses its advisor component, and Tamaki's university is an inference (RC-ADJ-B20-01).
- **`0004` and `0007`** were groundable at their boundaries. Their hits are neither evidence of leakage nor blind
  calibration data (RC-ADJ-B20-07).

Open forecasts. Wordings are restored to the ledger's frozen forms.

| ID | Origin | Ledger question (restored) | Status through `BW_V09` |
| :--- | :---: | :--- | :--- |
| `MK-PRED-0001` | `V01` | Later depictions of Yanami's family will confirm modest or irregular income or cost-conscious parenting rather than affluence. Falsifier: a wealthy household, with shortfalls only in allowance | Partly borne out (irregular paternal income by her report). Neither affluence nor chronic poverty is established. Version 1's "structural debt" hypothesis has no basis (RC-ADJ-B02-12) |
| `MK-PRED-0006` | `V01` | Friction tests whether `……そっちかー` was bruised pride or a nascent romantic seed | Friction explicit; romantic meaning unestablished (RC-ADJ-B22-07) |
| `MK-PRED-0021` | `V05` | The 文理 division and class assignment | Amanatsu places the division at the start of year 2, with the reshuffle (`V05 [s003:p1342]`; `V06 [s029:p0010]`). No later text says year-2 classes are track-divided or assigns 2-C/2-E/2-F to a track. Version 1's "origin `V04`" and "year 3" are contradicted (RC-ADJ-B20-04) |
| `MK-PRED-0036` | `V08` | Within 1–2 main volumes, an explicit response to Tiara **or** identification of the 人影 | No hit; no answer by the end of `V09`; the murmur is not a decision (RC-ADJ-B03-03, B20-06) |
| `MK-PRED-0037` | `V08` | Within 1–2 main volumes, Riko, acting in a council capacity, reveals or carries out the purpose behind Yanami's 「まあいっか。生徒会には白玉ちゃんを送りこんだし」 (`V08 [s040:p0274]`), which she then deflects (`V08 [s040:p0276]`–`[s040:p0277]`) | No passage shows Riko acting for Yanami. That Yanami instigated Riko's joining is plausible but unestablished (RC-ADJ-B11-08) |
| `MK-PRED-0039` | `V08` | Yakishio's nationals result and the hug promise (`V08 [s040:p0130]`) | Not reported; the corpus ends before the Interhigh (RC-ADJ-B20-05) |
| `MK-PRED-0040` | `V08` | Within 1–2 main volumes, an explicit confrontation, exposé or 同好会制度の改革 action by Tiara's or Sakurai's council or by Literature Club members | No qualifying event. The `V08_5` sting is by Asagumo with Kaju, not by the named agents. The 鳥を見る会 is on indefinite suspension, not dissolved (RC-ADJ-B12-02) |
| `MK-PRED-0041` | `V08_5` | Komari's Tokyo plan, Yakishio's ekiden offers or Nukumizu's leaving home resurfaces as explicit conflict | Not advanced: Nukumizu does not learn of Komari's plan, and no plan becomes conflict (RC-ADJ-B08-07, B08-08) |
| `MK-PRED-0044` | `V08_5` | The Nagoya 恋人の聖地 act disclosed **or** an on-page post-finals fireworks scene tied to the `V08_5 [s047]`–`[s049]` exchange | Not met through `V09` (RC-ADJ-B09-10) |

### 6.2 Unresolved at the boundary

- **The answers that are explicitly open** (RC-ADJ-B20-06, base):
  - Nukumizu's answer to Tiara (`V09 [s015:p0209]`, `V09 [s021:p0623]`);
  - the identity of the 人影;
  - his own question about the labels 友達 and 恋人.
- **The 人影.** Structural cues:
  - for Yanami: she is present at the recollection, and the narration 八奈見の表情は、俺からは見えない is doubled
    (`V08 [s040:p0278]`; `V08_5 [s045:p0405]`);
  - for Shikiya: the bridge cue (`V08 [s037:p0470]`–`[s037:p0478]`).

  None is evidential (RC-ADJ-B03-04).
- **Open, but not framed as decisions:**
  - Yanami's claim and its meaning;
  - Yakishio's Nagoya act and the pending hug;
  - the owner of the neck mark;
  - Riko's arrangement;
  - Kaju's attachment.
- **Resolved:**
  - the Sakurai–Koharu relationship;
  - Nukumizu's role in the Houkobaru affair;
  - the council election.

  No romance directed at Nukumizu is resolved.
- **The hut night and the veranda night.** Both are left unstated after their scene breaks
  (`V09 [s035:p0208]`–`[s035:p0209]`; `V09 [s039:p0033]`). No reading of either is ranked (D-04).
- **Bounded gaps:**
  - Minori's reasoning in carrying Riko's bouquet;
  - the recipient of Shikiya's flowers;
  - Sakurai's unnamed acquaintance;
  - Hibari's brother's whereabouts;
  - the root of Komari's `V08_5` writer's block.

  These are carried in the claim ledger.

### 6.3 Witness register

- **Riko's class** (RC-ADJ-B11-01).
  - Given as 1-E six times: twice in her speech, and four times in Nukumizu's `V08` narration, all in one section.
  - Given as 1-F nine times: in paratext, by Yanami and Komari, in the `V07` Intermission and in Nukumizu's `V07` and
    `V09` narration.
  - No passage explains the difference, so it is best classed as an author-side continuity inconsistency. 1-F is a
    reasonable working default; neither class is settled.
- **Continuity inconsistencies, best supported readings:**
  - the Riko–Kaju contact exchange (`V08` against `V08_5`; RC-ADJ-B11-07);
  - Riko's council days before the election (RC-ADJ-B11-08).
- **The slip register.** Version 1's register of 44 author-side slips is maintained in the claim ledger and the
  reading errata. Adjudicated corrections:
  - #14, #23, #26 and #43 are not errors; #25 is doubtful (RC-ADJ-B19-05, amended).
  - まだも is an authorial narrative habit, so #11 and #23 fail (RC-ADJ-B18-08).
  - The verbless name tag at `BW_V08 [s002:p0123]` is a series convention (RC-ADJ-B19-06).
  - The banknote item (#10) is conditional on an unstated year (RC-ADJ-B19-09).
  - The under-logging extrapolation is not established; it is reported as an interval of about 13–376 per 1.25M
    characters (RC-ADJ-B19-05).
  - The rest of the register was not re-verified at authorship (RC-XW-CLAIM-063; no adjudication record covers it).
- **Komari's class.** `V01` names none. 1-A is first stated in `BW_V02 [s002:p0007]` and in the main volumes at
  `V03 [s014:p0783]` (RC-ADJ-B19-02).
- **The club room.** It is in the 西校舎 in the main volumes (`V01 [s014:p0331]`; `V03 [s012:p0002]`). One `SSS` line
  says 旧校舎の奥 (`SSS [s037:p0008]`). This is a local inconsistency, and a move between years is unsupported
  (RC-ADJ-B19-03).
- **Amanatsu's age.** She is 26 at `V03 [s040:p0008]` and 28 in narratorial tags at `V07 [s028:p0023]` and
  `V08 [s021:p0015]`. The change is impossible within one school year, and its cause is unestablished
  (RC-ADJ-B19-04, amended).
- **Eye colours: prose against plates** (RC-ADJ-B19-08).

  | Character | Prose | Plates |
  | :--- | :--- | :--- |
  | Yakishio | Brown in eight lines, e.g. `V02 [s035:p0390]`, `V08_5 [s034:p0497]`. No `V01` line; version 1's `V01` anchor is corrupt | Violet in every legible colour plate |
  | Hibari | Faintly blue once (`V03 [s016:p0034]`) | Red in every legible plate |
  | Shikiya | 白い瞳 throughout, explicitly from white coloured contacts (`V01 [s016:p0063]`; `V04 [s014:p0244]`); natural eyes 色素の薄い (`V06 [s033:p0200]`) | Pale yellow or amber. Two of these plates illustrate scenes whose narration says 白い瞳 (`V06 [s033:p0093]`; `V07 [s025:p0733]`) |

  Both channels are preserved.
- **Witness and method questions the admitted text cannot settle.** These carry forward:
  - the eye-colour plates;
  - the origin of edits between the BOOKWALKER and `SSS` witnesses;
  - 旧校舎 against 西校舎;
  - the art-book plates (RC-XW-LIT-051);
  - four unnumbered `V04` anomalies (RC-XW-SRC-009).

## 7. Architecture and role-gap audit, corrected

| Component | Version 1 verdict | Reconciled assessment |
| :--- | :--- | :--- |
| Five cumulative ledgers | Retained, sufficient | Retained. Reconciliation corrections are applied by targeted edits that preserve prior formulations with transition codes |
| Reading topology | Retained; "0 cross-horizon leakage" | Retained. "Audited leak-free" overclaims given the readings' own exposure disclosures; groundable forecasts are not leakage evidence either way (RC-ADJ-B20-07) |
| Locator and quote gate | Added; "0 out-of-bounds locators" | It prevented out-of-bounds locators but not quote-fidelity or attribution defects. Version 1 of this synthesis alone misplaced the gacha line by one paragraph, the slip #16 line by one section and Yakishio's eye-colour anchor (§5, §6.3) |
| Witness-slip quarantine | Added; 44 slips | Retained, with the adjudicated corrections in §6.3 |
| Three domain syntheses | Combined on evidence | Retained; each has an attributable `_V2` successor |
| Character qualification | "20 / 20 complete; 0 pending; 36 deferred" | Re-decided over 72 roster subjects: 21 monograph subjects (17 full, 4 narrow), 14 deferred, 37 not assessed. The 21 monograph subjects are `COMPLETE_AT_BOUNDARY` since their acceptance on 2026-12-06 (held at `REASSESS_AFTER_REVISION` under D-05 until then) |
| Reconstruction and validation | "10 / 10 complete" | Internal coverage only (RC-ADJ-B20-08); successor models and fresh retrospective validation; no Koto model |
| Anime-native phase | Deferred | Unchanged: deferred, with the Official Anime Guide uninspected |
| Exclusions and evaluator surfaces | Untouched | Unchanged |
| Reconciliation layer | — | Added: `audits/MAKEINE_PR777_RECONCILIATION/` (record, crosswalk, adjudications, qualification decisions, reading errata, execution manifest) |

**Role-gap conclusion.** Version 1's "zero unresolved responsibilities" is withdrawn. At authorship the following
remained open; their current status is recorded in `CURRENT_STATE_AND_CORPUS_MAP.md`:
- acceptance of the 21 monographs, with separate self-containment and fidelity reviewers;
- review of the four `_V2` syntheses;
- fresh validation of the `_V2` models;
- the targeted ledger edits;
- the reading errata artifact;
- the Koto modelling gap, recorded only;
- the Phase VI audit.

Since authorship, all of these are closed except the Koto modelling gap, which is recorded only; the reconciliation
record §8 reports the acceptance, validation, sweep and final audit.

## 8. Provenance

- **Framework:**
  - [MAKEINE_ANALYTICAL_METHOD.md](../framework/MAKEINE_ANALYTICAL_METHOD.md)
  - [MAKEINE_SYNTHESIS_ARCHITECTURE.md](../framework/MAKEINE_SYNTHESIS_ARCHITECTURE.md)
  - [MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md](../framework/MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md)
  - [initiation §5.5.1](../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard)
  - [MAKEINE_SOURCE_REGISTER.md](../source-inventory/MAKEINE_SOURCE_REGISTER.md)
- **Checkpoints:**
  - [MAKEINE_NOVEL_V01_CHECKPOINT.md](../checkpoints/MAKEINE_NOVEL_V01_CHECKPOINT.md)
  - [MAKEINE_NOVEL_SSS_CHECKPOINT.md](../checkpoints/MAKEINE_NOVEL_SSS_CHECKPOINT.md)
  - [MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md](../checkpoints/MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md)
- **Ledgers:**
  - [MAKEINE_EVIDENCE_LOCATOR_INDEX.md](../ledgers/MAKEINE_EVIDENCE_LOCATOR_INDEX.md)
  - [MAKEINE_CHARACTER_STATE_LEDGER.md](../ledgers/MAKEINE_CHARACTER_STATE_LEDGER.md)
  - [MAKEINE_RELATIONSHIP_LEDGER.md](../ledgers/MAKEINE_RELATIONSHIP_LEDGER.md)
  - [MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md](../ledgers/MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md)
  - [MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md](../ledgers/MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md)
- **Readings.** The sixteen immutable deep readings under `../readings/novel/`. Corrections to them live in the
  reading errata artifact (`MAKEINE_NOVEL_READING_ERRATA.md`) in the reconciliation directory, not in the readings.
- **Domain syntheses, version 2:**
  - [Narration, Language and Multimodal](MAKEINE_NOVEL_NARRATION_LANGUAGE_AND_MULTIMODAL_SYNTHESIS_V2.md)
  - [Directed Relationships and Romantic Psychology](MAKEINE_NOVEL_DIRECTED_RELATIONSHIPS_AND_ROMANTIC_PSYCHOLOGY_SYNTHESIS_V2.md)
  - [Ordinary Life, Regional Ecology and Comedy](MAKEINE_NOVEL_ORDINARY_LIFE_REGIONAL_ECOLOGY_AND_COMEDY_SYNTHESIS_V2.md)
- **Reconciliation record:** [`audits/MAKEINE_PR777_RECONCILIATION/`](../audits/MAKEINE_PR777_RECONCILIATION/).
- **Crew A package (noncanonical, frozen):**
  [`audits/MAKEINE_PR777_CREW_A_INDEPENDENT_READING/`](../audits/MAKEINE_PR777_CREW_A_INDEPENDENT_READING/).
- **Monographs and models:** indexed in §4 and §5.

## Reconciliation changes from version 1

Transitions:

| Code | Meaning |
| :--- | :--- |
| REVISE | Corrected or requalified |
| REJECT | Removed as contradicted by the text |
| DOWNGRADE | Evidentiary status or confidence lowered |
| WITHDRAW | Removed as unsupported, unverifiable at authorship, or outside D-04 |
| RESTORE | Prediction wording reverted to the ledger's frozen form |
| ADD | New finding or section |

Version 1.0 is preserved in Git history.

| # | Section | Version 1 (brief) | Transition | Version 2 (brief) | Basis |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | §0 | Exposure note inside invariants | ADD | Authorship, inputs, searches, exposures and limitations section | — |
| 2 | §1.1 | BW-first facts read inside `SSS` | REVISE | Disclosure dated at each bonus's co-publication | RC-ADJ-B19-01; `V02 [s016:p0072]` |
| 3 | §1.2.1 | Sakurai's line counted as an explicit spoken confession | REVISE | Unbracketed; spoken and heard only strongly implied | RC-ADJ-B05-01; `V09 [s039:p0030]`–`[s039:p0032]` |
| 4 | §1.2.1 | H2 includes jealousy and possessiveness | REVISE | Possessiveness kept on a separate axis | RC-ADJ-B06-02, B06-03, B22-07 |
| 5 | §1.2.2 | Yanami's "May 2020 threshold fear" | REVISE | First-year May, pre-`V01`, about piercing and Sousuke; no link to Nukumizu | RC-ADJ-B01-10; `V08_5 [s031:p0155]`–`[s031:p0156]` |
| 6 | §1.2.3, §2, §3.3 | Exact 2020–2021 calendar; Olympic shift | REJECT | No year fixed; diegetic reason for late fireworks | RC-ADJ-B19-09, B19-10; `V09 [s033:p0023]` |
| 7 | §1.2.6 | Intention phrasings ("systematically inverts", "deliberate callbacks") | REVISE | Interpretation marked; no intention stated as observation | RC-XW-LIT-040; `V06 [s039:p0008]` |
| 8 | §1.2.7 | — | ADD | D-04 / D-04a content boundary | D-04, D-04a |
| 9 | §2 | Thesis stated as fact | REVISE | Interpretive thesis with serial and genre rival | RC-ADJ-B16-06, B03-05; Crew B CB-039 |
| 10 | §2.1 | モブ = 0 shows defensive taxonomy shed to 0 in `V06` | REVISE | Absence lexical; `V06` zero an artefact; 陰キャ etc. persist; 負けヒロイン never self-applied | RC-ADJ-B16-03, B16-04; `V05 [s001:p0045]` |
| 11 | §2.1 | "Non-possessive witness" as engine | REVISE | Autonomy theme, with restraint and intervention in tension | RC-ADJ-B16-05 |
| 12 | §2.1 | `V03` line "uttered" | REVISE | Written message, withheld then disclosed | RC-ADJ-B17-02; `V03 [s036:p0709]`, `[s036:p0787]` |
| 13 | §2.1 | `SSS` closing thesis | REVISE | Afterword paratext | RC-ADJ-B16-03; `SSS [s094:p0006]`–`[s094:p0011]` |
| 14 | §2.1 | Shikiya's "identity/emulation rupture" | REVISE | Confrontation and reconciliation; the only direct contacts within `V02`–`V04`; `V06` intermission contact added | RC-ADJ-B20-01 |
| 15 | §2.2 | Tiara "blows that shelter open"; Kazuhiko's stalling | REVISE | Deferral co-produced; Tiara proposes the interim arrangement | RC-ADJ-B03-01; `V08 [s039:p0039]`–`[s039:p0060]` |
| 16 | §2.2 | Recognition reached in `V09` | REVISE | Recognition from `V08_5`; restated in `V09` | RC-ADJ-B03-02; `V08_5 [s033:p0083]`–`[s033:p0084]`, `[s045:p0415]` |
| 17 | §2.2 | Four heroines "boomerang Koikawa's smear" | REJECT | Label from `V04`; newspaper publicised it; Shikiya's token as heard | RC-ADJ-B22-06, B15-08, B16-06, B10-05; `V04 [s024:p0049]`, `V08 [s031:p0125]` |
| 18 | §2.2 | Tiara "wins" by breaking her habit | REVISE | Election cause unstated; クセ is Tiara's other-report | RC-ADJ-B10-06 |
| 19 | §2.2 | Hibari "accepts an honest ending (介錯)" | REJECT | 介錯 is Nukumizu's narration of his own role; Hibari's word is 憎まれ役 | RC-ADJ-B04-04, B15-02; `V09 [s031:p0047]`, `[s031:p0070]` |
| 20 | §2.2 | Trio as mirror "witnessed" by Kazuhiko, incl. `s042` | REVISE | Channels listed; `s042` unavailable to him; self-application strongly implied | RC-ADJ-B05-03, B05-04 (amended) |
| 21 | §2.2 | Murmur "whispered" as the closing beat; lipstick as Shikiya's | REVISE | Unconscious murmur, not the closing beat, referent open; neck-mark owner unestablished | RC-ADJ-B03-03, B10-07, B06-06; `V09 [s040:p0122]`–`[s040:p0127]` |
| 22 | §2.3 | Hibari departs "Toyohashi"; Sakurai "stays" | REVISE | Sakurai: university then return; transfer to a station-front flat, outcome unstated | RC-ADJ-B04-03, B04-05; `V09 [s037:p0236]`, `[s037:p0096]` |
| 23 | §2.3 | Komari's Tokyo plan as austerity | REVISE | Financial reason concerns means; motive for Tokyo unstated | RC-ADJ-B08-07 (amended); `V08_5 [s034:p0173]`–`[s034:p0182]` |
| 24 | §2.3 | Tamaki "graduated to Nagoya" | REVISE | Nagoya national university is an inference | RC-ADJ-B20-01; `V06 [s013:p0077]` |
| 25 | §2.3 | `V09 [s029:p0008]` cited for Lemon and Komari as fact | REVISE | Nukumizu's unspoken reflection; Yanami an explicit gap | RC-ADJ-B08-08, B01-12 (amended) |
| 26 | §3.1 | "Unique retrospective prolepsis"; 17 `V09` segments | REVISE | Two explicit later-stance loci; 14 segments (counts depend on segmentation) | RC-ADJ-B15-03, B15-06; `V02 [s014:p0024]` |
| 27 | §3.1 | — | ADD | Reliability profile; cover–focal relation partial; interior inventories | RC-ADJ-B15-01, B15-04, B21-01–B21-06 |
| 28 | §3.2 | そういうとこ: 10 speakers | REVISE | 53 tokens, 11 speakers; spread partly present in `V01` | RC-ADJ-B18-06 |
| 29 | §3.2 | Gikun = 0 `V06`–`BW_V09` with pop-culture rubies | REVISE | Two divergent glosses; zero only by exclusion; allusion unestablished | RC-ADJ-B18-10 |
| 30 | §3.2 | Komari 1 / 22 fluent line | REVISE | 17 stutter-free lines; ratio not reproduced | RC-ADJ-B08-05 |
| 31 | §3.2 | Shikiya's "zero-ellipsis analytical thought" | REJECT | Not shown; narrator idiom is not her idiolect | RC-ADJ-B10-02 |
| 32 | §3.2 | Kaju's Asami-exclusive plain speech; three channels | REVISE | Tendencies; 私 twice; institutional use takes no pronoun | RC-ADJ-B06-08, B06-09, B06-10 |
| 33 | §3.2 | Hibari's colloquial speech only with Hiroto | REVISE | Two axes: parents and Sakurai | RC-ADJ-B04-06; `V09 [s018:p0055]`–`[s018:p0061]` |
| 34 | §3.2 | — | ADD | Tiara register and given-name reversal; Riko 和彦さん; Shikiya's single 和彦; pronoun counts | RC-ADJ-B03-07, B22-02, B22-03, B11-09, B22-04, B18-01, B18-03 |
| 35 | §3.2 (v1 §5.2) | "Nagi's お母さん" contrast | REJECT | Nagi says ママ | RC-XW-LIT-038 (verified at authorship); `V08_5 [s023:p0030]` |
| 36 | §3.3 | Yanami household: "City Hall", `印鑑` debt hypothesis, ¥500 insistence | REVISE | 市役所; no debt established; Nukumizu asked for the money | RC-ADJ-B02-12; `V05 [s003:p1625]`, `V08 [s037:p0095]`–`[s037:p0098]` |
| 37 | §3.3 | "Humor never trivializes pain"; bonus farce demarcated | REVISE | No located instance; `BW_ARTWORKS` ends undeflated | RC-ADJ-B16-01, B16-02 |
| 38 | §3.3 | Unverified ordinary-life and comedy items (toy bed, -70 kcal, several Toyohashi venues, 花園 shop) | WITHDRAW | Not restated; not re-verified at authorship | Authorship verification |
| 39 | §3.4 | Anna's "immediate H1 walkbacks"; "trembling hands" at `V08 [s026:p0054]` | REJECT | Sequence restored; the cited lines are Himemiya's question and Yanami's phone moving in her hand, so "trembling hands" is not stated; at most it is an inference from the phone shaking in her hand (`V08 [s026:p0055]`) | RC-ADJ-B01-01, B01-02, B01-08; `V08 [s026:p0054]`–`[s026:p0055]` |
| 40 | §3.4 | Damp palm at `V09 [s021:p0745]` | REVISE | `V09 [s021:p0764]` | RC-ADJ-B01-06 |
| 41 | §3.4 | Tiara's poised courtship cracks Kazuhiko's stalling | REVISE | Feeding count; jealousy hypothesised by him, unconfirmed; `BW_V09` photograph stated without characterising motive | RC-ADJ-B03-06, B03-09 |
| 42 | §3.4 | Lemon "deliberate self-restraint", "concealed act" as hooks | REVISE | Aims undisclosed; catalyst and veiled-claim readings both plausible | RC-ADJ-B09-07, B09-10, B07-04 |
| 43 | §3.4 | Komari "sustained H2 pursuit" | DOWNGRADE | Unacknowledged attachment strongly implied; romantic nature unestablished | RC-ADJ-B07-02, B07-03, B07-06, B07-07 (amended) |
| 44 | §3.4 | Riko "falsifies settled H2 exclusivity"; Kaju "Dual H2+H1", Riko-only rivalry | DOWNGRADE | Four frames; Kaju's rivalry selective; kiss stated without ranking | RC-ADJ-B11-05, B06-02, B06-04 |
| 45 | §3.4 | Trio "dignified closure"; elliptical vigil | REVISE | Hut night stated as narrated, rest unstated; fathers' quarrel in neutral wording | RC-ADJ-B05-02, B17-03, B04-01; D-04 |
| 46 | §3.4 | Couples "autonomous friction"; Ayano 14-hour camp | REVISE | `V02` risk; later comic friction; camp aims stated | RC-ADJ-B12-06 (amended); `V09 [s025:p0060]` |
| 47 | §4 | 56 profiles; 20 complete; 36 deferred | REVISE | 72 roster; 17 full + 4 narrow; 14 deferred; 37 not assessed; ledger statuses per D-05 | D-05; RC-ADJ-B13-01–B13-12 |
| 48 | §4 | Ayano with "sparse solo interiority" | DOWNGRADE | Narrow scope; sparse interior only in `V02 [s035]` | RC-ADJ-B13-10 (amended) |
| 49 | §4 | Hakamada deferred | REVISE | Qualified at narrow scope; new monograph | RC-ADJ-B13-04; `V08_5 [s029:p0005]` |
| 50 | §5 | 70 / 70 supported; ten bounded pass verdicts | REVISE | Internal coverage only; no out-of-sample test; one outcome changed after model edit | RC-ADJ-B20-08 |
| 51 | §5 | — | ADD | Model defect table; successors and coverage in prose; Koto gap | RC-ADJ-B02-10, B01-10, B04-02, B04-04, B05-02, B11-09, B11-10, B18-01–B18-03; D-05 |
| 52 | §5.2 | Gacha quote at `V09 [s021:p1002]`; slip #16 at `V08_5 [s034:p0039]`; address laws | REVISE | `V09 [s021:p1003]`; `V08_5 [s033:p0039]`; unverified address laws withdrawn | Authorship verification |
| 53 | §6.1 | 30 confirmed / 5 partial / 9 open | REVISE | 28 / 6 / 1 falsified / 9 open | RC-ADJ-B09-06, B20-02, B20-01, B20-07 |
| 54 | §6.1 | `0036` AND; `0044` without disjunct | RESTORE | Ledger OR-wordings; no hit | RC-ADJ-B03-03, B20-06, B09-10 |
| 55 | §6.1 | `0001` debt hypothesis; `0006` declaration test; `0021` origin `V04`, year 3 | RESTORE | Frozen falsifier; frozen friction test; origin `V05`, year-2 division | RC-ADJ-B02-12, B22-07 (amended), B20-04 |
| 56 | §6.1 | `0037`, `0040` without windows; `0040` partly advanced; 鳥を見る会 dissolved | RESTORE | Windows restored; `0040` no qualifying event; suspended, not dissolved | RC-ADJ-B11-08, B12-02 |
| 57 | §6.1 | `0041` strengthened | REVISE | Not advanced | RC-ADJ-B08-07, B08-08 |
| 58 | §6.2 | Lipstick H1/H2 framing; two `BW_V08_5` Koikawa items | REVISE / WITHDRAW | Neck-mark owner unestablished; Koikawa items left to the claim ledger | RC-ADJ-B06-06, B10-07; D-04a |
| 59 | §6.3 | Riko class `V07` 6/1, `V08` 5/5, `V09` 3/3 | REVISE | 1-E ×6, 1-F ×9; inconsistency, neither settled | RC-ADJ-B11-01 |
| 60 | §6.3 | Slip register unqualified | REVISE | #11, #14, #23, #26, #43 not errors; #25 doubtful; #10 conditional; extrapolation an interval | RC-ADJ-B19-05 (amended), B18-08, B19-06, B19-09 |
| 61 | §6.3 | Eye colours: Lemon `V01` anchor; Shikiya gold plates `V09` only | REVISE | No `V01` line; contacts explain 白い瞳; plates listed | RC-ADJ-B19-08 |
| 62 | §6.3 | — | ADD | Komari 1-A dating; 西校舎 against 旧校舎; Amanatsu 26/28; method items | RC-ADJ-B19-02, B19-03, B19-04 (amended); RC-XW-LIT-051, RC-XW-SRC-009 |
| 63 | §7 | Locator gate "eliminated" defects; "zero unresolved responsibilities" | REVISE | Gate limited to bounds; open items listed; reconciliation layer added | RC-ADJ-B20-07, B20-08; D-02, D-05 |
| 64 | §3.1 (v1) | Three-regime post-afterword bibliographic law | WITHDRAW | Not restated here; table-of-contents pattern corrected | RC-ADJ-B15-06 (amended) |
| 65 | §2.1 | Yakishio's "unspoken" loss to Ayano | REVISE | She tells Ayano 「好きだよ、光希」 in a third-person segment Nukumizu does not witness | `V02 [s035:p0382]`–`[s035:p0385]`; SR-01 defect 1 |

Counts by transition: REVISE 44; DOWNGRADE 3; REJECT 6; ADD 6; RESTORE 3; WITHDRAW 2; one combined REVISE /
WITHDRAW row (#58). Total 65 rows.

### Revision entries

**SR-01 review corrections applied 2026-12-06.** The semantic acceptance review SR-01 returned 1 HIGH, 6 MED and 9 LOW
defects. All sixteen were applied as written, except where the coordinator directed other wording (defect 4, which
follows RC-ADJ-B22-02 (post-freeze correction PFC-01)). No reviewer dissent is recorded.

| SR-01 defect | Severity | Section | Correction applied | Basis |
| :-: | :-: | :--- | :--- | :--- |
| 1 | HIGH | §2.1 | Yakishio's love for Ayano is confessed to him, unwitnessed by Nukumizu (change row 65) | `V02 [s035:p0382]`–`[s035:p0385]` |
| 2 | MED | §1.2.1 | Declarations list marked non-exhaustive; Yanami, Komari, Yakishio and Koharu added (a version 2 list, so no change row) | `V01 [s034:p0429]`; `V01 [s030:p0561]`; `V02 [s035:p0382]`; `V09 [s035:p0379]` |
| 3 | MED | §2.2 | Blackout locator corrected | `V08 [s033:p0108]`–`[s033:p0119]` |
| 4 | MED | §3.2 | Tiara's objection: 16 of 17 instances to him after his own use; the `V06` instance answers Hibari; the Shikiya rebuke is the only other objection | RC-ADJ-B22-02 (post-freeze correction PFC-01); `V06 [s033:p0086]`–`[s033:p0089]`; `V08 [s035:p0005]` |
| 5 | MED | §3.4 | Kaju's account bounded: her separation and caretaking terms to her brother added | `V05 [s003:p0951]`–`[s003:p0964]`; RC-ADJ-B06-02, B06-03 |
| 6 | MED | §3.4 | ──もう少しだけ。 is his unvoiced wish, before she vanishes | `V09 [s035:p0060]`–`[s035:p0061]`; RC-ADJ-B10-07 |
| 7 | MED | §3.4 | Hibari's retribution refers to the present collapse during the fathers' quarrel | `V09 [s037:p0102]`–`[s037:p0105]`; RC-ADJ-B05-02 |
| 8 | LOW | §3.4 | Narration no longer quoted in 「」 | `V09 [s039:p0052]` |
| 9 | LOW | §3.2 | Addressee of 「もう一本、いくぞ」 disambiguated | `V09 [s040:p0109]` |
| 10 | LOW | §3.1 | Ellipsis-free premise stated as contradicted | `V01 [s033:p0011]`; RC-ADJ-B10-02 |
| 11 | LOW | Row 39 | "Trembling hands" not stated, at most an inference | `V08 [s026:p0055]` |
| 12 | LOW | §6.1 | `MK-PRED-0044` second disjunct given in its frozen form | Ledger `MK-PRED-0044`; RC-ADJ-B09-10 |
| 13 | LOW | §2.2 | The doubled chapter title explained in the 26 / 24 count | `V08 [s009:p0008]`, `[s037:p0001]` |
| 14 | LOW | Codes; rows 43, 44, 48 | DOWNGRADE code added; three rows reclassified | — |
| 15 | LOW | §1.2.2, §2.1, §3.3 | Full names before short forms; Nukumizu's motive in `SSS` completed | `SSS [s081:p0145]`–`[s081:p0148]` |
| 16 | LOW | §0, §6.3 | Crew A and Crew B defined; workflow notes removed | — |

**Content-boundary sweep (D-07/D-08) applied 2026-12-06: 13 edits.**

**Phase VI audit corrections (VI-A5) applied 2026-12-06: 12 applied, 2 adapted, 0 dissents.** Coordinator follow-up (FX-A1 dissent, source-checked): the `そういうとこ` census is 53 passages and 54 voicings with Komari 3; `V04 [s025:p0187]` is one of two lines said in turn (`V04 [s025:p0189]`), not a unison; RC-ADJ-B18-06 corrected by a later post-freeze correction. Re-audit corrections (VI-R3 N4, N8) applied by the coordinator.
