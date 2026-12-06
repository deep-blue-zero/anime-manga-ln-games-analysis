---
title: "Makeine — Frozen novel reading and record errata (MAKEINE-NOVEL-RECONCILIATION-01)"
artifact_id: MAKEINE_NOVEL_READING_ERRATA
artifact_type: reading_errata
series: makeine
source_stream: NOVEL
source_boundary: "MK-NOVEL-RUN-01 COMPLETE (V01-BW_V09)"
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-NOVEL-RECONCILIATION-01
canonical_home: series/makeine/audits/MAKEINE_PR777_RECONCILIATION/MAKEINE_NOVEL_READING_ERRATA.md
created: 2026-12-06
last_updated: 2026-12-06
recommended_reasoning_class: PREMIUM_QUALITY_FIRST
---

# Makeine — Frozen novel reading and record errata (MAKEINE-NOVEL-RECONCILIATION-01)

## 1. What this artifact is

This artifact lists errata to the frozen records of `MK-NOVEL-RUN-01` (V01–BW_V09). They cover the sixteen deep readings, the V01, SSS and boundary checkpoints, the boundary completion audit, the run preparation receipt and the bootstrap manifest. The reconciliation `MAKEINE-NOVEL-RECONCILIATION-01` produced them.

An erratum is either of two things:
- a statement that was wrong when it was recorded, judged against the text admitted at that point or against the record's own stated terms;
- a status, qualification or validation statement that the reconciliation's decisions now govern.

The frozen files are not edited. They remain byte-identical, and they remain authoritative as historical records of what each stage read, claimed and certified. This artifact sits beside them and records the corrections.

### Summary of counts by frozen file and class

The classes are defined in §4. Files with no erratum are listed so that the coverage is visible.

| Frozen file | ERROR_AT_RECORDING | AUTHORITY_SUPERSEDED | Errata | SUPERSEDED_BY_LATER_EVIDENCE (not errata) |
| :--- | ---: | ---: | ---: | ---: |
| `audits/MAKEINE_BOOTSTRAP_MANIFEST.md` | 0 | 0 | 0 | 0 |
| `audits/MAKEINE_NOVEL_RUN_PREPARATION_RECEIPT.md` | 0 | 0 | 0 | 0 |
| `readings/novel/MAKEINE_V01_DEEP_READING.md` | 4 | 0 | 4 | 2 |
| `checkpoints/MAKEINE_NOVEL_V01_CHECKPOINT.md` | 0 | 0 | 0 | 0 |
| `readings/novel/MAKEINE_V02_DEEP_READING.md` | 1 | 0 | 1 | 0 |
| `readings/novel/MAKEINE_V03_DEEP_READING.md` | 5 | 0 | 5 | 0 |
| `readings/novel/MAKEINE_V04_DEEP_READING.md` | 3 | 0 | 3 | 1 |
| `readings/novel/MAKEINE_V05_DEEP_READING.md` | 6 | 0 | 6 | 0 |
| `readings/novel/MAKEINE_V06_DEEP_READING.md` | 5 | 0 | 5 | 1 |
| `readings/novel/MAKEINE_SSS_DEEP_READING.md` | 4 | 0 | 4 | 0 |
| `checkpoints/MAKEINE_NOVEL_SSS_CHECKPOINT.md` | 1 | 1 | 2 | 0 |
| `readings/novel/MAKEINE_V07_DEEP_READING.md` | 1 | 0 | 1 | 0 |
| `readings/novel/MAKEINE_BW_V07_DEEP_READING.md` | 0 | 0 | 0 | 0 |
| `readings/novel/MAKEINE_V08_DEEP_READING.md` | 7 | 0 | 7 | 0 |
| `readings/novel/MAKEINE_BW_V08_DEEP_READING.md` | 2 | 0 | 2 | 0 |
| `readings/novel/MAKEINE_V08_5_DEEP_READING.md` | 3 | 0 | 3 | 0 |
| `readings/novel/MAKEINE_BW_V08_5_DEEP_READING.md` | 2 | 0 | 2 | 0 |
| `readings/novel/MAKEINE_BW_ARTWORKS_DEEP_READING.md` | 2 | 0 | 2 | 0 |
| `readings/novel/MAKEINE_V09_DEEP_READING.md` | 9 | 0 | 9 | 0 |
| `readings/novel/MAKEINE_BW_V09_DEEP_READING.md` | 2 | 0 | 2 | 0 |
| `checkpoints/MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` | 8 | 3 | 11 | 0 |
| `audits/MAKEINE_NOVEL_BOUNDARY_COMPLETION_AUDIT.md` | 3 | 3 | 6 | 0 |
| **Total** | **68** | **7** | **75** | **4** |

## 2. How to read the frozen records with these errata

1. Read each frozen reading or record as the state of knowledge at its own unit.
2. Before relying on a statement, look up its file in §5 below. Entries follow the order of the frozen files and give the section and a locating phrase.
3. Where an entry exists, its **Correction** is the current reading of that statement. The rest of the frozen passage stands unless the entry says otherwise.
4. Where no entry exists, the statement stands as recorded, subject to the general notes in §3. Statements in §6 were properly open or correct at their horizon; later volumes resolved or qualified them. They are not errata, and the later knowledge is not backdated.
5. Source locators use repository convention, for example `V09 [s037:p0101]`. Locators were converted mechanically from the reconciliation's own locator form, never by arithmetic. BOOK☆WALKER bonus keys are written `BW_…`.
6. Basis citations name reconciliation records by ID only:
   - `RC-ADJ-…`: a frozen adjudication. "(amended, REV-n)" means the adjudicated formulation as amended at freeze review n; the amendment prevails where they differ.
   - `RC-XW-…`: a crosswalk row. "(verified at authorship)" marks a row no adjudication owns, re-verified against the Japanese source while this artifact was written.
   - `QT-n`: a quote-defect record.
   - `Crew A CA-…`: an independent reading record.
   - `Crew B CB-NNN`: an independent review finding.
   - reconciliation qualification decisions (`MAKEINE_PR777_QUALIFICATION_DECISIONS.tsv`, D-05): the reconciliation's character-qualification decisions.

## 3. General notes (apply across files; not counted as errata)

- **Computed calendar dates.** The readings and records give Gregorian years and dates such as 2020/2021, "Thursday 2020", "Sat May 29" and "Thu June 24". These are computed calendar fits, not text-stated dates. No narrative passage states the year; the text entails only a Reiwa-era present. The text's own weekday pattern does not fix a unique year. Read every such date as an inference within the story's internal calendar. Basis: RC-ADJ-B19-09; RC-ADJ-B11-07; RC-ADJ-B11-08; RC-ADJ-B19-11.
- **Slip register.** The run numbered its author-side prose slips #1–#44. Entries below mark the individual numbers that are not errors or are doubtful. The boundary-checkpoint entries give the effect on the total.
- **Content boundary.** Under content boundaries D-04 and D-04a, corrections that touch intimate matters involving minors state only what the text states, in non-graphic terms. Where a frozen characterisation is not carried forward on that ground, the entry says so and does not restate it.

## 4. Classes

- **ERROR_AT_RECORDING.** The statement was wrong when recorded, against the text admitted at that point or the record's own terms. Each entry names its subtype:
  - misattribution;
  - misquotation or fabricated quotation;
  - wrong locator;
  - wrong count;
  - fact misstated;
  - unswept absence claim;
  - status overstated (an inference recorded as text-stated fact, or a grade beyond the record's own terms).
- **AUTHORITY_SUPERSEDED.** A status, qualification or validation statement in a checkpoint or audit that reconciliation decisions now govern. It remains a correct record of what was certified at the time.
- **SUPERSEDED_BY_LATER_EVIDENCE** (not errata; §6). A statement that was correct, or properly left open, at its horizon, which later volumes resolve or qualify.
- **No erratum.** Openly labelled interpretations, preserved rival readings, omissions and statements the source confirms are not listed.


## 5. Errata by frozen file

### `audits/MAKEINE_BOOTSTRAP_MANIFEST.md`

No erratum.

### `audits/MAKEINE_NOVEL_RUN_PREPARATION_RECEIPT.md`

No erratum.

### `readings/novel/MAKEINE_V01_DEEP_READING.md`

#### MK-ERR-001 · White-sauce can: expiry interval stated as fact
- **Location:** `MAKEINE_V01_DEEP_READING.md` §3.1 item 5 — "Intermission 1" (l. 77); also §4.2 Intermission 1 bullet (l. 133) and the MK-PRED-0001 support column in §7 (l. 199)
- **Frozen statement:** Yanami uses a dusty "1–2-year-expired" gift can of white sauce.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** In the Yanami-focal third-person Intermission, Yanami Anna notices the 賞味期限 stamp, stops working out the year, and rationalises that a year or two past the date is negligible (「誤差みたいなもの」). That the can is past its date is strongly implied; no interval is stated. "1–2-year-expired" turns her rationalisation into a recorded date.
- **Basis:** RC-ADJ-B02-02; Crew A CA-DX-001
- **Source:** V01 [s019:p0013–p0016]

#### MK-ERR-002 · Intermission 3: "ellipsis-free interiority" and Hibari rapport
- **Location:** `MAKEINE_V01_DEEP_READING.md` §3.3 item 4 — "razor-sharp, ellipsis-free interiority" (l. 104); also §4.2 Intermission 3 bullet (l. 135), §5 Shikiya bullet (l. 163) and §8.1 specialist summary (l. 215)
- **Frozen statement:** Intermission 3 gives Shikiya's own crisp, zero-ellipsis interior cognition, contrasting with her speech; it shows Kaju's "direct rapport" with Houkobaru Hibari.
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** Intermission 3 is third-person narration that carries Shikiya Yumeko's perception as focal observer of Nukumizu Kaju while naming her from outside (「生徒会書記。志喜屋夢子。」; 「志喜屋はさり気に…」). Narrator idiom is not her idiolect, and the one line that may render her realisation in free indirect style opens with an ellipsis (「……男子の皿も…」). Her spoken lines keep their ellipses. The passage shows quick, acute perception through what she does; it does not show an ellipsis-free or fluent inner voice. Hibari only beckons (手招き); Nukumizu Kaju accepts Shikiya's invitation to that table, and no exchange between Kaju and Hibari is narrated.
- **Basis:** RC-ADJ-B10-02 (amended, REV-2); RC-XW-LANG-020; Crew A CA-DX-038
- **Source:** V01 [s033:p0005]; V01 [s033:p0010]; V01 [s033:p0011]; V01 [s033:p0012]; V01 [s033:p0014]; V01 [s033:p0017]; V01 [s033:p0026]; V01 [s033:p0027]

#### MK-ERR-003 · Stairwell rumour: acoustics asserted, rupture trigger misstated
- **Location:** `MAKEINE_V01_DEEP_READING.md` §3.4 item 3 heading "Acoustic Rumor Causality" and bullet (ll. 111–112); §6.3 "prove acoustically porous … trigger Ch. 4's rupture" (l. 189)
- **Frozen statement:** The shielded stairs "prove acoustically porous", leaking the pair's jokes into the rumours that reach Sousuke and "trigger Ch. 4's rupture".
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** The narration calls the stairwell screened from view and without passers-by (「人通りもないプライベート空間」), and a narrated unspoken rule (不文律) of staggered departures kept the lunches hidden. Hakamada Sousuke reports, as hearsay, a rumour placed 旧校舎の方で that carries Nukumizu Kazuhiko's 結婚してくれ and 二人きり (said by both). That someone overheard is implied; who, and the chain of transmission, are not shown, so "acoustically porous" is an inference. Nukumizu's break-off is triggered by a different report: the class girls' gossip that Yanami Anna 乗り換えた, which has no stairwell content (as the reading's own §1 and §3.4 record). Sousuke's phrase-bearing rumour reaches Nukumizu only afterwards, so it did not trigger the rupture. That the two reports are one rumour is plausible but unstated.
- **Basis:** RC-ADJ-B02-05; RC-XW-ORD-003; RC-XW-LIT-005; Crew A CA-DX-047, CA-DX-116
- **Source:** V01 [s014:p0197]; V01 [s034:p0028]; V01 [s034:p0042]; V01 [s034:p0311]; V01 [s034:p0329]

#### MK-ERR-004 · Komari described as Nukumizu's classmate
- **Location:** `MAKEINE_V01_DEEP_READING.md` §1 synopsis — "shy, stuttering classmate" (l. 38)
- **Frozen statement:** Komari Chika is introduced as a "classmate" of Nukumizu.
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** V01 names no homeroom for Komari Chika. It implies, once with moderate clarity, that she is not in Nukumizu Kazuhiko's class: he tells Tamaki that of the four female members he shares a class with two (「でも二人とは同じクラスだから」). Two weaker cues point the same way (his 「え？　誰？　どこの？」 on first meeting her; Yanami introducing herself to Komari as being in Nukumizu's class).
- **Basis:** RC-ADJ-B19-02; RC-XW-SRC-036; Crew B CB-019
- **Source:** V01 [s028:p0017]; V01 [s014:p0310]; V01 [s018:p0148–p0150]

### `checkpoints/MAKEINE_NOVEL_V01_CHECKPOINT.md`

No erratum.

### `readings/novel/MAKEINE_V02_DEEP_READING.md`

#### MK-ERR-005 · Lemon's academic complex: invented quotation
- **Location:** `MAKEINE_V02_DEEP_READING.md` §6.1 "Material & Domestic Ecology" — "middle-school academic inferiority complex" (l. 155)
- **Frozen statement:** Gives Yakishio Lemon's complex in quote form as `あたしだけ勉強ダメでさ`.
- **Class:** ERROR_AT_RECORDING — fabricated or unattested quote
- **Correction:** The quoted wording is not in the admitted text (corpus search for 勉強ダメ: no hits). Ayano Mitsuki reports her motive (「自分一人が勉強できないからコンプレックス」), and Yakishio Lemon confirms it in her own words, citing a family of high achievers (「あたし一人バカじゃカッコつかない」).
- **Basis:** QT-680; RC-XW-FIDG-005 (verified at authorship); Crew B CB-007
- **Source:** V02 [s035:p0191]; V02 [s035:p0192]

### `readings/novel/MAKEINE_V03_DEEP_READING.md`

#### MK-ERR-006 · Komari's homeroom: two locators do not state 1-A
- **Location:** `MAKEINE_V03_DEEP_READING.md` §2 table row "Disclosure, Prior Exposure & V01 Erratum" — "directly establishes Class 1-A" (l. 62)
- **Frozen statement:** V03 directly establishes Komari's Class 1-A at three cited locators.
- **Class:** ERROR_AT_RECORDING — wrong locator
- **Correction:** Only the first locator states the class (「１‐Ａの教室」). The second is Komari Chika saying only that she is in a different class from Nukumizu Kazuhiko (「クラス違うから」); the third is Tsukinoki Koto's informant described as a classmate of Komari, with no class named. The recorded erratum to the V01 ledger row (1-C to 1-A) is otherwise sound at this state.
- **Basis:** RC-ADJ-B19-02; RC-XW-SRC-036; Crew B CB-019
- **Source:** V03 [s014:p0783]; V03 [s014:p0845]; V03 [s017:p0012]

#### MK-ERR-007 · Intermission 1: unnamed figures recorded as identified
- **Location:** `MAKEINE_V03_DEEP_READING.md` §3.1 item 3 — "through Anna's snack-funded reports" (l. 75); §4.1 focalization table row `s017` — "anonymized 眼鏡さん" (l. 115)
- **Frozen statement:** The Intermission is focalised on an "anonymized" Koto, whose informant is Yanami (marked as observation).
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** Intermission 1 names neither figure. The third-year identified by an accessory is Tsukinoki Koto by strong inference (matching description and epithets from V01, including the same accessory; her later 'あの子' project), not by statement. The first-year informant is unnamed: the cues (a hair cue, ブラックサンダー) do not single out Yanami Anna, and the report on Komari is relayed as hearsay (「…とのことです」). Both identifications are inferences, the second unestablished.
- **Basis:** RC-ADJ-B17-06 (amended, REV-3); RC-XW-LIT-007; Crew A CA-DX-118
- **Source:** V03 [s017:p0006–p0008]; V03 [s017:p0020]

#### MK-ERR-008 · Komari's sleep account recorded as an "excuse"
- **Location:** `MAKEINE_V03_DEEP_READING.md` §4.3 item 1 — "Komari's famires excuse" (l. 137)
- **Frozen statement:** Komari's 寝不足 explanation at the family restaurant is an "excuse" that the manuscript line foreshadows.
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** Komari Chika's spoken account (「ちょっと寝不足で、フラついた」) is corroborated within V03: the school nurse diagnoses 「過労と寝不足」 after her collapse. The account is true, not a pretext; an emotional component in the stagger is the narrator's analogy and compatible with it. The echo of her manuscript's 寝不足でふらついただけだ is a real intertext whose intent is unestablished.
- **Basis:** RC-ADJ-B08-02; RC-XW-CHAR-014; Crew A CA-DX-013
- **Source:** V03 [s020:p0286]; V03 [s022:p0180]; V03 [s014:p0917]

#### MK-ERR-009 · 「友達です」 recorded as volunteered
- **Location:** `MAKEINE_V03_DEEP_READING.md` §3.2 "Domestic context & unprompted friendship claim" — "voluntarily declaring" (l. 82); §6.2 Kazuhiko → Komari — "voluntarily claiming" (l. 179)
- **Frozen statement:** Nukumizu "voluntarily" declares Komari a friend before Susumu.
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** The label is elicited in spoken dialogue. Komari's brother Susumu asks whether Nukumizu Kazuhiko is her boyfriend, then whether he is her friend; Nukumizu first hedges (「同じ部活なだけで──」), then, under the child's gaze, concedes (「……あ、はい。友達です」) while Komari sleeps in the next room. He then volunteers the label himself to her sister Hina (「お姉さんの友達の温水です」).
- **Basis:** RC-ADJ-B22-05; RC-XW-CHAR-016; Crew A CA-DX-015
- **Source:** V03 [s022:p0293–p0298]; V03 [s022:p0311]

#### MK-ERR-010 · Hibari's waiver recorded as ratification
- **Location:** `MAKEINE_V03_DEEP_READING.md` §3.4 — "ratified pragmatically by Hibari" (l. 101)
- **Frozen statement:** Houkobaru Hibari ratifies Nukumizu's self-declared presidency.
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** Houkobaru Hibari waives Basori Tiara's procedural objection (「手続きの有無は些事にすぎない。進めたまえ」); she lets the meeting proceed without ratifying anything. The club's own acceptance of Nukumizu as president comes later, from Komari, Yanami and Yakishio (「頼むぞ──部長」).
- **Basis:** RC-ADJ-B17-06 (amended, REV-3); RC-XW-LIT-007; Crew A CA-DX-118
- **Source:** V03 [s036:p0584]; V03 [s036:p0796–p0807]

### `readings/novel/MAKEINE_V04_DEEP_READING.md`

#### MK-ERR-011 · "Empty cup" listed as a witness anomaly
- **Location:** `MAKEINE_V04_DEEP_READING.md` §5 "Source-Witness Micro-Anomalies" — "カップもすでに空だ" (l. 167); §8.2 review table row `REV-V04-06` (l. 258)
- **Frozen statement:** An empty cup five lines before Shikiya drinks tea is recorded as a source-witness micro-anomaly.
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** There is no inconsistency. The empty cup is Nukumizu Kazuhiko's: he has just drained the rest of his cold tea (「冷めた紅茶の残りを一気にあおる」). Shikiya Yumeko drinks from her own order (「ピーチジンジャーティー」). The item should be withdrawn from the anomaly list. The other listed anomalies are not affected by this erratum; the doubled 速度をを is confirmed.
- **Basis:** RC-XW-SRC-009 (amended, REV-3); Crew B CB-032; Crew A CA-DX-136
- **Source:** V04 [s030:p0060]; V04 [s030:p0063]; V04 [s030:p0068]; V04 [s028:p0309]

#### MK-ERR-012 · Shikiya's gym follow-up recorded as a playful tease
- **Location:** `MAKEINE_V04_DEEP_READING.md` §3.4 — "immediately tempered by Shikiya lifting Tiara's chin to tease" (l. 100); §6.2 Shikiya → Kazuhiko — "playful chin-lift … that blocks overly tragic readings" (l. 191)
- **Frozen statement:** Shikiya's 間違えた is "immediately" followed by a teasing rebound that rules out sadder readings.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** The events are explicit: Shikiya Yumeko asks whether Nukumizu wants to date her, he denies it, she says 「……そっか……間違えた……」 and falls silent. Basori Tiara then pulls her away and rebukes Nukumizu before Shikiya turns to Tiara (「次は……天愛星ちゃんの番……」), lifts her chin and offers 「私が代わりに……言ってあげようか……？」. The motive is not narrated. Teasing is one reading among several the text allows: she misjudged his intent (best anchored); she misattributed whose feelings were in play; a staged prompt for Tiara; masked disappointment; comic misunderstanding. The follow-up does not rule any of these out.
- **Basis:** RC-ADJ-B10-04; RC-XW-ROM-027; Crew A CA-DX-082
- **Source:** V04 [s034:p0123–p0125]; V04 [s034:p0128]; V04 [s034:p0136]; V04 [s034:p0141–p0144]; V04 [s034:p0147]; V04 [s034:p0150–p0151]

#### MK-ERR-013 · Part-time-job ban recorded as an institutional rule
- **Location:** `MAKEINE_V04_DEEP_READING.md` §6.1 "Institutional Rules & Higashi-Mikawa Geography Driving Plot" — "part-time job ban" (l. 182)
- **Frozen statement:** Lists a school ban on part-time jobs among the institutional rules that drive the plot.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** The only statement of the rule is Nukumizu Kazuhiko's deflecting reply to Himemiya Karen (「うちの学校、バイトは禁止されてるし」), made after he misreads her question as a request to cover a shift; she laughs it off as a joke. It is one character's uncorroborated statement, not an established school rule, and nothing in V04 corroborates it.
- **Basis:** RC-ADJ-B04-07; RC-XW-ORD-047; RC-XW-ORD-042 (verified at authorship)
- **Source:** V04 [s020:p0020–p0022]

### `readings/novel/MAKEINE_V05_DEEP_READING.md`

#### MK-ERR-014 · Komari's red heart: "oblivious" presupposes a reading
- **Location:** `MAKEINE_V05_DEEP_READING.md` §4.3 blind spot (7) — "eating Komari's lone red heart cassis chocolate obliviously" (l. 122); also §1 synopsis "which he eats obliviously" (l. 42)
- **Frozen statement:** Nukumizu eats Komari's single red heart "obliviously", listed as a verified blind spot.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** What is narrated directly is a single red cassis heart in a private hand-over, Komari Chika watching and blushing, and her later 「１個だけ」 excuse. Komari states no intent. Nukumizu Kazuhiko construes the moment as forgiveness for his recent neglect of the club (「不義理が許されたような気がした」). A 本命 meaning is implied (moderate support), with the rivals of a leftover piece and a reconciliation gesture still open. Listing his reaction as a blind spot presupposes the 本命 reading.
- **Basis:** RC-ADJ-B17-05; RC-ADJ-B01-02; RC-XW-LIT-049; RC-XW-LIT-027; Crew B CB-027
- **Source:** V05 [s002:p0162–p0180]; V05 [s002:p0215]; V05 [s002:p0823]

#### MK-ERR-015 · Truffle "taste cue" to the homemade sphere
- **Location:** `MAKEINE_V05_DEEP_READING.md` §4.3 blind spot (6) — "near-verbatim taste cue" (l. 122); §6.2 Anna → Kazuhiko — "whose taste mirrors her homemade sphere" (l. 178)
- **Frozen statement:** Nukumizu misses a near-verbatim taste cue linking Yanami's truffle to her homemade chocolate sphere.
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** Yanami Anna presents the truffle as chocolate bought for herself (self-report, explicit), and no passage says or signals that it came from the sphere. The text tells against derivation: she put all the materials into the one sphere (「全部の材料をこの１個につぎこんで」); the sphere is softball-sized, the truffle the size of a hundred-yen coin and dusted with cocoa. The "taste echo" is Nukumizu Kazuhiko's stock flat-taste formula, which he applies to several chocolates. There is no missed cue to record.
- **Basis:** RC-ADJ-B02-07; RC-XW-ORD-022; Crew A CA-DX-063
- **Source:** V05 [s002:p0841–p0862]; V05 [s002:p0846]; V05 [s003:p0384–p0412]

#### MK-ERR-016 · 縁切り prayer filled in as romantic evidence
- **Location:** `MAKEINE_V05_DEEP_READING.md` §6.2 Anna → Kazuhiko — "Reinforced by 縁切り prayer" (l. 178); §7.1 MK-PRED-0006 row (l. 194)
- **Frozen statement:** Yanami's 縁切り prayer is counted as evidence strengthening the romantic (H2) branch.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** Both the tie Yanami Anna might want to cut and the wish she prays for are withheld. Twice Nukumizu asks and offers her the option not to answer, and twice she replies 「…………さあ？」. The episode supplies no object for the prayer and cannot count as evidence for either branch; the record should read "withheld; Yanami twice declines to answer".
- **Basis:** RC-ADJ-B17-04; RC-XW-LIT-032
- **Source:** V05 [s001:p0876–p0884]; V05 [s001:p0890–p0892]; V05 [s001:p0994–p0996]

#### MK-ERR-017 · 解釈違い attributed to Asami
- **Location:** `MAKEINE_V05_DEEP_READING.md` §4.1 "Shift 2 (Mon Feb 15 Greenhouse Coda)" — "Asami explains her 解釈違い devotion" (l. 104)
- **Frozen statement:** Gondou Asami explains her devotion in terms of 解釈違い.
- **Class:** ERROR_AT_RECORDING — misattribution
- **Correction:** 解釈違い is Nukumizu Kaju's word, offered as a gloss on Gondou Asami's stance (「えーと……解釈違い、ってこと？」). Asami smiles at the unexpected word and accepts it (「それかもしれんね」). The reading's own §5.2 attributes the line correctly to Kaju.
- **Basis:** RC-ADJ-B06-02 (amended, REV-1); RC-XW-FIDG-010; Crew B CB-010
- **Source:** V05 [s003:p1240]; V05 [s003:p1241–p1242]

#### MK-ERR-018 · Kaju toward her brother: H2 "substantiated", H1-only "falsified"
- **Location:** `MAKEINE_V05_DEEP_READING.md` §6.2 Kaju → Kazuhiko — "Falsifies 'pure matchmaking/gag' (H1-only)" (l. 172); §8.1 specialist summary "Kaju (H1-only falsified)" (l. 227)
- **Frozen statement:** The grove argument and later scenes strongly substantiate H2 and falsify the H1-only reading.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** To Gondou Asami, Kaju says she cannot tell her brother because she is his sister, and that he loves her as a sister; Asami frames it as possessive love like her own crush, and Kaju does not reject the analogy but calls it unspeakable. To her brother she frames her feelings as joy at his friendships and fear of losing her caretaking place. No statement specifies the kind of love. A romantic-type component is the better-supported reading of the grove argument, but a familial-exclusive, possessive attachment remains credible, so neither branch is falsified. Later she says 「……ちょっとだけ違うかもです」, kisses his cheek and offers a chocolate pretext; the text does not state what the kiss expresses, and it is not ranked here (D-04).
- **Basis:** RC-ADJ-B06-02 (amended, REV-1); Crew A CA-DX-073
- **Source:** V05 [s003:p0713–p0731]; V05 [s003:p0740]; V05 [s003:p0951–p0964]; V05 [s003:p1168]; V05 [s003:p1172]; V05 [s003:p1178]

#### MK-ERR-019 · そういうとこ: Kaju counted as the fifth speaker
- **Location:** `MAKEINE_V05_DEEP_READING.md` §5.1 item (4) — "Contagion reaches 5th Speaker" (l. 142); §8.1 specialist summary "5th-speaker" (l. 224)
- **Frozen statement:** Kaju's 「……お兄様、そういうとこです」 makes her the fifth speaker of the phrase.
- **Class:** ERROR_AT_RECORDING — wrong count
- **Correction:** By first use in the admitted text up to V05, Kaju is the seventh distinct speaker. Four speakers use the phrase in V01 (Yanami Anna; Yakishio Lemon; Tsukinoki Koto, to Tamaki; Nukumizu Kazuhiko in narration about Yakishio) and two more in V04 (Basori Tiara; Komari Chika). Komari's own V05 token (「そ、そういうとこだぞ！」) is also omitted from the V05 tally. Search: corpus sweep of そういうとこ/そーゆーとこ/こういうとこ variants over V01–V05.
- **Basis:** RC-ADJ-B18-06; RC-XW-LIT-017; Crew B CB-022; Crew A CA-DX-128
- **Source:** V01 [s018:p0363]; V01 [s030:p0129]; V01 [s030:p0814]; V01 [s036:p0150]; V04 [s024:p0055]; V04 [s027:p0021]; V05 [s001:p0127]; V05 [s002:p1550]

### `readings/novel/MAKEINE_V06_DEEP_READING.md`

#### MK-ERR-020 · Koto's exam count logged as an author-side slip
- **Location:** `MAKEINE_V06_DEEP_READING.md` §2 table row "Disclosure, Prior Exposure & Baseline Continuity Audit" — "cross-volume Koto exam-count drift" (l. 61)
- **Frozen statement:** V05's five exams against V06's five failures with one left is recorded as a verified author-side witness slip.
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** The two narrations are compatible. V05 says Tsukinoki Koto has sat five university exams and already failed one (「５つの大学を受けて、早くも１つは落ちている」); V06, weeks later, says she has failed five with one left (「すでに５つの大学に落ちていて、残るは１つ」). Read together they imply at least six applications, which a further exam between the two story dates accommodates. No contradiction is established, so this is not a witness slip.
- **Basis:** RC-XW-SRC-016 (verified at authorship); Crew B CB-032
- **Source:** V05 [s001:p2882]; V06 [s012:p0053]

#### MK-ERR-021 · Nukumizu's "self-disqualification formula" in quote form
- **Location:** `MAKEINE_V06_DEEP_READING.md` §1 synopsis, Chapter 4 — "Kazuhiko's モテるわけがない shield" (l. 44)
- **Frozen statement:** Quotes 「モテるわけがない」 as Nukumizu's shield.
- **Class:** ERROR_AT_RECORDING — paraphrase in quote form
- **Correction:** The string does not occur in the admitted text (corpus search for モテるわけ: no hits). The nearest wording is Nukumizu Kazuhiko's narration that thinking a girl as popular as Yakishio might like him is pure delusion (「焼塩ほどモテる女子が俺を好きかもとか、妄想にもほどがある」). The self-disqualifying attitude is attested; the quoted formula is not.
- **Basis:** QT-646; RC-XW-FIDG-021 (verified at authorship)
- **Source:** V06 [s013:p0182]

#### MK-ERR-022 · ぶち壊し listed as Yanami's own jealousy
- **Location:** `MAKEINE_V06_DEEP_READING.md` §5.1 "Yanami Anna & Komari Chika" — "possessive jealousy (抜け駆け, ぶち壊し…)" (l. 144); see also the §1 Intermission 1 summary, which quotes the line beside Yanami's name without its addressee (l. 38)
- **Frozen statement:** ぶち壊し is listed as evidence of Yanami's peak possessive jealousy.
- **Class:** ERROR_AT_RECORDING — misattribution
- **Correction:** In the Kaju-focal Intermission, Yanami Anna says 「デートをぶち壊しに来たんだよね！」 to Nukumizu Kaju, ascribing the wrecking motive to Kaju. Kaju's narrated interior denies it (「……違います」; she had never thought of it). Yanami's own stated aim is surveillance (「ちゃんと監視しないと」), with an explicit limit (「ぶち壊すまではやりすぎ」). Her 「妹ちゃんと同じだよ」 implicitly includes herself, but her next lines bound it. The word cannot stand as evidence of a Yanami-led sabotage or of her jealousy.
- **Basis:** RC-ADJ-B02-08; RC-XW-GEN-013; Crew A CA-DX-102
- **Source:** V06 [s018:p0038]; V06 [s018:p0041]; V06 [s018:p0042]; V06 [s018:p0045]; V06 [s018:p0047]; V06 [s018:p0049]

#### MK-ERR-023 · Yanami's sale of race intel stated as fact
- **Location:** `MAKEINE_V06_DEEP_READING.md` §1 synopsis, Chapter 3 — "Anna sells race intel to Kurata for two whole Gofukumachi yokan bars" (l. 42)
- **Frozen statement:** Yanami sells the race information to Kurata for two yokan.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** Kurata refuses to name her source (「情報の出所は教えられないな。なにしろ羊羹２本分だからね」). Nukumizu Kazuhiko infers the informant from the yokan he saw Yanami Anna eating (「内通者が判明した」). No line has Yanami admitting it. The sale is the narrator's inference, a strong one, not a narrated event.
- **Basis:** RC-XW-CHAR-022 (verified at authorship); Crew A CA-DX-021
- **Source:** V06 [s024:p0214]; V06 [s024:p0215]

#### MK-ERR-024 · Komari → Nukumizu headed "H2 Active Romantic Attachment"
- **Location:** `MAKEINE_V06_DEEP_READING.md` §5.2 — "Komari → Kazuhiko (H2 Active Romantic Attachment — Spoken Denial OPEN)" (l. 156)
- **Frozen statement:** Komari's conduct "sustains active H2", headed as an active romantic attachment.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** By the V06 state no narration renders a feeling of Komari Chika's toward Nukumizu Kazuhiko: her focal windows so far (V03, V05) have other objects. In V06 she denies the feeling under Yakishio Lemon's direct questions, then denies it by comparison with her former feeling for Tamaki, in a Yakishio-focal section; just before, she concedes, sadly, what she takes to be Yakishio's love for him. The cited lines (worry, 浮気者) are conduct and speech. A romantic attachment is a plausible inference from conduct, with the non-romantic reading (H1) co-equal; it is not an established "active" attachment.
- **Basis:** RC-ADJ-B07-05; RC-ADJ-B21-01; RC-XW-CHAR-003; Crew A CA-DX-003
- **Source:** V06 [s024:p0614–p0615]; V06 [s024:p0625–p0637]; V03 [s029:p0005–p0011]; V05 [s001:p2721]; V05 [s001:p2756]

### `readings/novel/MAKEINE_SSS_DEEP_READING.md`

#### MK-ERR-025 · Komari's pen name credited to the SSS
- **Location:** `MAKEINE_SSS_DEEP_READING.md` §1.1 coverage map row 42 — "disclosing Komari's BL pen name" (l. 87); §4.1 item 3 — "Discloses her BL pen name 久遠ウサギ" (l. 146)
- **Frozen statement:** The BW-V06 story in the SSS discloses Komari's pen name 久遠ウサギ.
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** The pen name is disclosed in V02, already admitted when the SSS was read: Nukumizu Kazuhiko finds the author name 『久遠ウサギ』 high in a web-novel ranking and recognises it as Komari Chika's (「これ、小鞠のペンネームか？」). The SSS story reuses a known name on a prank booklet; it does not disclose it.
- **Basis:** RC-ADJ-B19-01; RC-XW-SRC-051
- **Source:** V02 [s016:p0072–p0073]

#### MK-ERR-026 · Momozono coda dated to Thursday 4 February
- **Location:** `MAKEINE_SSS_DEEP_READING.md` §1.1 coverage map row 36 — "V05 Ch. 2 Thu Feb 4 Momozono infiltration" (l. 81)
- **Frozen statement:** The coda of story #36 is pinned to V05 Chapter 2 on Thursday 4 February.
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** The coda (Nukumizu in his old uniform walking through Momozono with Asagumo Chihaya, heading for the garden club) corresponds to the V05 infiltration in 「昔の制服を着て母校に侵入」, which falls in V05 Chapter 2. That chapter opens on the Monday after the exam week (「週が明け、月曜日」), and the reading's own V05 calendar puts it on 8–9 February. Thursday 4 February is an exam day in Chapter 1.
- **Basis:** RC-XW-SRC-013 (verified at authorship); Crew B CB-018
- **Source:** SSS [s081:p0137–p0153]; V05 [s001:p1451]; V05 [s001:p2389]

#### MK-ERR-027 · 綾野と光希 slip glossed as "Ayano & Yakishio"
- **Location:** `MAKEINE_SSS_DEEP_READING.md` §4.3 slip 1 — "instead of Ayano & Yakishio" (l. 164)
- **Frozen statement:** The phrase splits Ayano Mitsuki into two people "instead of Ayano & Yakishio".
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** The line closes Nukumizu Kazuhiko's planning session with Asagumo Chihaya about Ayano Mitsuki, and Yakishio Lemon does not appear in the story (search of the story for 焼塩: no hits). The simplest reading of 綾野と光希 is a stray と between surname and given name. The "intended Ayano & Yakishio" gloss is unsupported; the slip itself stands.
- **Basis:** RC-XW-SRC-018 (verified at authorship)
- **Source:** SSS [s032:p0003]

#### MK-ERR-028 · Kelp harmonisation cites the wrong V06 locator
- **Location:** `MAKEINE_SSS_DEEP_READING.md` §4.3 item 3 "Soft-continuity / calendar elasticity" — "Anna's kelp in V06 [s038:p0030]" (l. 166)
- **Frozen statement:** V06 [s038:p0030] is cited as Yanami eating kelp.
- **Class:** ERROR_AT_RECORDING — wrong locator
- **Correction:** V06 [s038:p0030] is Yanami Anna on protein powder (「粉のままでもわりといけるね」). The kelp passage is earlier: Yanami gnawing a strip of kelp during a diet (「手に小さな短冊状の昆布を持ち」). The harmonisation with the SSS line survives with the corrected locator.
- **Basis:** RC-XW-SRC-013 (verified at authorship); Crew B CB-018
- **Source:** V06 [s038:p0030]; V06 [s037:p0075–p0081]

### `checkpoints/MAKEINE_NOVEL_SSS_CHECKPOINT.md`

#### MK-ERR-029 · Koto's exam count kept among four "genuine" inconsistencies
- **Location:** `MAKEINE_NOVEL_SSS_CHECKPOINT.md` §4 bullet "Errata & Source-Inconsistency Hygiene" — "Koto exam count `5` vs. `6`" among "Genuine author-side prose witness inconsistencies … total **`4`**" (l. 69)
- **Frozen statement:** The Koto exam count is one of four genuine author-side inconsistencies at the end of year one.
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** The V05 and V06 narrations are compatible, and no contradiction is established (see the V06 erratum above). The year-one total falls to three. The Gondou Asami homeroom discrepancy and the 綾野と光希 split stand. The photo-label item (学校見学会 against ツワブキ祭, both in dialogue) is a plausible slip; a speaker's misnaming cannot be excluded.
- **Basis:** RC-XW-SRC-016 (verified at authorship); RC-XW-SRC-015 (verified at authorship); RC-XW-SRC-017 (verified at authorship); Crew B CB-032
- **Source:** V05 [s001:p2882]; V06 [s012:p0053]; V06 [s021:p0634]; V06 [s021:p0667]

#### MK-ERR-030 · Advisory year-one monograph-readiness groupings
- **Location:** `MAKEINE_NOVEL_SSS_CHECKPOINT.md` §5.3 "Advisory Character Monograph-Readiness Landscape (End of Year One — ZERO Premature Locks)" (ll. 90–96)
- **Frozen statement:** Characters are grouped by advisory readiness for monographs at the end of year one, pending the boundary decision.
- **Class:** AUTHORITY_SUPERSEDED
- **Correction:** The section was explicitly advisory and deferred formal decisions to the boundary. It is a historical record of that state. Current qualification and scope for character monographs are governed by the reconciliation's qualification decisions, not by these groupings or by the boundary checkpoint's later gate (see the boundary checkpoint entries below).
- **Basis:** reconciliation qualification decisions (`MAKEINE_PR777_QUALIFICATION_DECISIONS.tsv`, D-05); RC-ADJ-B13-01 (amended, REV-2); RC-ADJ-B14-01
- **Source:** — (status statement; no source locator)

### `readings/novel/MAKEINE_V07_DEEP_READING.md`

#### MK-ERR-031 · Ayano "moved from 1-F"
- **Location:** `MAKEINE_V07_DEEP_READING.md` §4.1 "Year-Two Class Placements" — class 2-C bullet, "**Ayano Mitsuki** (moved from `1-F`)" (l. 118)
- **Frozen statement:** Ayano Mitsuki was in class 1-F in year one.
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** The text places Ayano in Ｄ組 in year one five times, in V01 through V04, in narration and in speech, including his self-introduction. No V07 passage puts him in Ｆ組; the V07 Ｆ組 mentions concern Shiratama Riko and Basori Tiara. In year one, the text puts Asagumo Chihaya, not Ayano, in Ｆ組.
- **Basis:** RC-XW-FIDG-001 (verified at authorship); Crew B CB-003
- **Source:** V01 [s018:p0080]; V01 [s024:p0256]; V02 [s037:p0143]; V03 [s020:p0099]; V04 [s014:p0407]

### `readings/novel/MAKEINE_BW_V07_DEEP_READING.md`

No erratum.

### `readings/novel/MAKEINE_V08_DEEP_READING.md`

#### MK-ERR-032 · Sakurai's coda: button device and Hibari's "warnings" stated as fact
- **Location:** `MAKEINE_V08_DEEP_READING.md` §1.1 spine map, row `s042` — "recalls Hibari's warnings about Chihaya" (l. 53); §4.2 returning-cast bullet "Nagoya Seniors … Chihaya & Ayano" — "triggers blank pings via a replaced 2nd button" (l. 175)
- **Frozen statement:** Asagumo Chihaya triggers the blank messages through the replaced second button whenever Ayano Mitsuki nears a confession; Sakurai Hiroto recalls Houkobaru Hibari's warnings about her.
- **Class:** ERROR_AT_RECORDING — status overstated (reader inference recorded as narrated fact)
- **Correction:** The coda narrates no device. Ayano's phone screen lights twice during the talk, and he explains the blank messages as Chihaya's accidental replies. Sakurai changes topic twice on instinct without knowing why (「野生の勘」; 「理由は分からないが」). When Ayano reads the new button as Chihaya's wish, Sakurai starts to speak and holds back. The narration says only that he has heard about Chihaya from Hibari and has thoughts he will not pursue; what he heard and what he thinks are unstated. A listening device is an inference open to the reader. The reading's own §5 tag `HYPOTHESIS` (l. 193) is the correct level.
- **Basis:** RC-ADJ-B15-01 (amended, REV-3); RC-XW-CHAR-010; Crew B CB-038
- **Source:** V08 [s042:p0025]; V08 [s042:p0028–p0030]; V08 [s042:p0032]; V08 [s042:p0035–p0036]; V08 [s042:p0048–p0053]

#### MK-ERR-033 · Banknote "anachronism" and a store brand recorded as established
- **Location:** `MAKEINE_V08_DEEP_READING.md` §2.3 row "Author-Side Slip #10 (Banknote Anachronism)" (l. 105); §6 bullet "Real Higashi-Mikawa / Aichi Material Ecology (`OBSERVATION`)" — "Toyohashi `MEGAドン・キホーテ`" (l. 201)
- **Frozen statement:** The banknote line is an established anachronism within "a strictly locked 2021 calendar"; the outing store is observed as a named real chain.
- **Class:** ERROR_AT_RECORDING — status overstated; extra-textual identification recorded as observation
- **Correction:** The text names 渋沢栄一 and 北里 notes without denominations or issue dates. It implies only that a 渋沢 is worth more than a 北里. Treating the line as an anachronism needs facts about the real banknote series from outside the text, and a story year that no narrative passage states; the weekday pattern alone does not fix a unique year. Record it as a conditional observation, not an established slip. The store is only a 大型ディスカウントストア about ten minutes by bus from Toyohashi Station, with a Santa-hat penguin sign; the brand name is supplied from outside the text.
- **Basis:** RC-ADJ-B19-09; RC-XW-FIDG-024; RC-XW-SRC-021
- **Source:** V08 [s025:p0004–p0005]; V08 [s023:p0149–p0150]

#### MK-ERR-034 · まだも logged as a garbled-diction slip
- **Location:** `MAKEINE_V08_DEEP_READING.md` §2.3 row "Author-Side Slip #11 (Voicing / Garbled Diction)" — "`まだも` for `なおも`" (l. 106)
- **Frozen statement:** まだもたずねようとした is a one-off slip for なおも.
- **Class:** ERROR_AT_RECORDING — unswept absence claim
- **Correction:** Adverbial まだも recurs across the admitted corpus: 11 tokens, all in narration or embedded fiction, never in dialogue. Six fall in volumes admitted before V08 (V01, V04, V05 ×2, V06 ×2). It is a recurring authorial narrative usage, not a slip. Full-text search for まだも over all keys gives 13 hits; two are まだ + もらって (V08 [s021:p0122]; V08 [s025:p0053]) and are excluded. The row's other item (なんだが) is not affected.
- **Basis:** RC-ADJ-B18-08; RC-XW-LANG-028
- **Source:** V01 [s024:p0297]; V04 [s017:p0020]; V05 [s001:p3203]; V05 [s002:p0266]; V06 [s019:p0009]; V06 [s021:p0367]; V08 [s036:p0044]; BW_V08_5 [s002:p0110]; V09 [s021:p0819]; V09 [s023:p0040]; V09 [s037:p0138]

#### MK-ERR-035 · Amanatsu's 26 attributed to V01
- **Location:** `MAKEINE_V08_DEEP_READING.md` §2.3 row "V07 Slip #6 Persisted (Amanatsu Age)" — "`V01` `26`" (l. 111)
- **Frozen statement:** The age 26 comes from V01.
- **Class:** ERROR_AT_RECORDING — wrong locator
- **Correction:** The 26 is in V03's closing short story, as a third-person comic narratorial tag (「花も恥じらう２６歳」), not in V01. The 28 is a narratorial tag at V07 [s028:p0023] and V08 [s021:p0015], and is implied in Amanatsu Konami's own speech at V08 [s021:p0008]. The contradiction (26 to 28 within one school year) stands; its cause is unestablished.
- **Basis:** RC-ADJ-B19-04 (amended, REV-3); RC-XW-SRC-008; RC-XW-SRC-040 (verified at authorship); Crew B CB-033
- **Source:** V03 [s040:p0008]; V07 [s028:p0023]; V08 [s021:p0008]; V08 [s021:p0015]

#### MK-ERR-036 · Confession deferral caused by the 人影
- **Location:** `MAKEINE_V08_DEEP_READING.md` §4.2 bullet "Nukumizu Kazuhiko" — "freezes … because an unnamed `人影`" (l. 168); §5 row "`Kazuhiko → Tiara`" — "freezes on `"はい"` because of an unnamed `人影`" (l. 184)
- **Frozen statement:** Nukumizu freezes on はい because a 人影 flickers before his eyes, and Tiara then pivots.
- **Class:** ERROR_AT_RECORDING — fact misstated (a causal link not in the event narration; the spoken reply is omitted)
- **Correction:** The deferral is co-produced. Nukumizu first gives a spoken non-answer: the friend reply 「友達だと思ってたから」, hedges, then silence. As he tries to force an answer, Basori Tiara interrupts (「ちょっと待ってください！」). She is the first to propose an interim arrangement (「まずは友達から始めませんか？」; 「いつか私を好きになってもらえたら」). He accepts, and only then promises to think it over; she accepts a pending reply and asks for it soon. The 人影 is absent from the event narration. In the next-day recollection Nukumizu links it to the moment he tried to say はい, as what bewilders him most. That is his retrospective link, not a cause stated at the event.
- **Basis:** RC-ADJ-B03-01 (amended, REV-1); RC-ADJ-B03-04 (amended, REV-1); RC-XW-ROM-001; RC-XW-LIT-033; Crew A CA-DX-066; Crew B CB-025
- **Source:** V08 [s039:p0016]; V08 [s039:p0025–p0031]; V08 [s039:p0039]; V08 [s039:p0047]; V08 [s039:p0056–p0060]; V08 [s040:p0280–p0282]

#### MK-ERR-037 · Shikiya's 女の敵 recorded as her utterance, "provoked" by his step back
- **Location:** `MAKEINE_V08_DEEP_READING.md` §4.2 bullet "Shikiya Yumeko" — "whispers `女の敵`" (l. 173); §5 row "`Shikiya → Kazuhiko` / `Kazuhiko → Shikiya`" — "deliberately averts his eyes … directly provoking her `パーンチ`/`女の敵`" (l. 191)
- **Frozen statement:** Shikiya Yumeko says 女の敵, directly provoked by Nukumizu's deliberate step back.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** The narration reports a murmur that was faint and nearly drowned out by traffic, and it vouches only for what Nukumizu heard (「確かにこう聞こえた」). Her exact words are unestablished. He steps back while glancing slightly away, as the crossing light turns green (the stated practical reason). The narration states no causal link between the step back and her パーンチ or her murmur; a reproach tied to the step back is plausible, not stated.
- **Basis:** RC-ADJ-B10-05; RC-XW-LIT-035; Crew B CB-020
- **Source:** V08 [s031:p0112–p0113]; V08 [s031:p0118]; V08 [s031:p0122–p0125]

#### MK-ERR-038 · 女の敵 treated as a new V08 tabloid smear voiced four times
- **Location:** `MAKEINE_V08_DEEP_READING.md` §7 item 2 "Weaponizing `女の敵` …" — "the tabloid smear `女の敵` … from **four independent female voices**" (l. 208)
- **Frozen statement:** The epithet starts as the V08 newspaper's smear and then reaches Nukumizu through four female voices.
- **Class:** ERROR_AT_RECORDING — unswept absence claim; wrong count
- **Correction:** The epithet was applied to Nukumizu from V04 onward, in volumes already admitted: by Tiara, about him in his absence; by Yanami Anna with him present; and by Komari Chika, addressed to him (twice). The V08 school newspaper did not coin it. It moves an existing teasing epithet into a public written channel aimed at an unnamed male student, which is first misread as meaning Sakurai. The four-voice list omits Yanami's earlier V08 use, and the Shikiya token carries the hearing caveat in the previous erratum. Full-text search for 女の敵 over all keys, 26 hits.
- **Basis:** RC-ADJ-B22-06; RC-XW-LIT-035; RC-XW-LANG-027; RC-XW-GEN-030; Crew B CB-020
- **Source:** V04 [s024:p0049]; V06 [s024:p0684]; V07 [s019:p0213]; V07 [s021:p0176]; V08 [s025:p0163]; V08 [s025:p0174]; V08 [s026:p0042]; V08 [s031:p0125]

### `readings/novel/MAKEINE_BW_V08_DEEP_READING.md`

#### MK-ERR-039 · House-style speech tag logged as a dropped-verb slip (#14)
- **Location:** `MAKEINE_BW_V08_DEEP_READING.md` §3 item 2 — "Author-Side Slip #14 … Dropped-Verb `〜ながら` Syntax Fragment" (l. 82), with the count "`12 → 15`" (l. 80) and review entry `REV-BW-V08-01` (l. 94)
- **Frozen statement:** 「唇をかみながら天愛星さん。」 lacks a required main verb and is an author-side slip.
- **Class:** ERROR_AT_RECORDING — unswept absence claim
- **Correction:** A verbless "participial clause + name + 。" tag after a line of dialogue is an established narratorial convention of the series. It occurs at least 21 times in the main volumes V01–V08, all admitted before this bonus was read (e.g. 「グミをかみながら八奈見。」). This line is an ordinary instance, not a slip. The bonus's numbered author-side slips fall by one.
- **Basis:** RC-ADJ-B19-06; RC-ADJ-B19-05 (amended, REV-3); RC-XW-SRC-023
- **Source:** BW_V08 [s002:p0123]; V01 [s018:p0060]; V04 [s012:p0241]; V08 [s023:p0165]

#### MK-ERR-040 · ナ変 "second form" half of slip #15 recorded as a verified slip
- **Location:** `MAKEINE_BW_V08_DEEP_READING.md` §3 item 2, "Author-Side Slip #15", sub-item 1 — "This is a genuine author-side slip rather than intentional in-character ignorance" (l. 84)
- **Frozen statement:** Starting ナ変 at ぬ and calling ぬる its second form is a verified author-side slip.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** In the scene, ぬ is the first character written on the little finger. Counting from it, Basori Tiara's 「二つ目」 = ぬる is consistent, and the narration lists the finger's words as 「ぬ　ぬる　ぬれ　ね」. The text does not say that the little-finger list is meant as the full paradigm, so this half of #15 is doubtful, not verified. Sub-item 2 stands: while the ラ変 row is being written on the next finger, the narration assigns 『れ』の連続 to ナ行変格活用, a genuine mismatch.
- **Basis:** RC-ADJ-B19-05 (amended, REV-3); RC-XW-SRC-024 (verified at authorship); RC-XW-LIT-051 (amended, REV-3)
- **Source:** BW_V08 [s002:p0126]; BW_V08 [s002:p0129–p0130]; BW_V08 [s002:p0132]; BW_V08 [s002:p0142–p0143]; BW_V08 [s002:p0149]

### `readings/novel/MAKEINE_V08_5_DEEP_READING.md`

#### MK-ERR-041 · Karen's arrival read into the close of story #11
- **Location:** `MAKEINE_V08_5_DEEP_READING.md` §1.1 story map, row 11 — "May 2020 (immediately before Karen's arrival!)" (l. 70); §4.1 bullet "Yanami Anna" — "the tragic Monday morning when Karen's floral/musical aura enters" (l. 179)
- **Frozen statement:** Story #11 ends on the morning Himemiya Karen arrives, immediately before her transfer.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** The story is set in May of the first year of high school (「５月のやわらかい空気」; 「４月から同じツワブキ高校」). It closes on a Monday morning as Yanami cycles to school, notices an unexplained sweet flower scent and seems to hear distant music, and expects a change between herself and Hakamada Sousuke. Himemiya Karen is neither named nor shown. The link to Karen, and the placement immediately before her transfer, are plausible inferences, not stated.
- **Basis:** RC-ADJ-B15-05; RC-XW-LIT-013; Crew A CA-DX-124
- **Source:** V08_5 [s029:p0006]; V08_5 [s029:p0032]; V08_5 [s031:p0189]; V08_5 [s031:p0199–p0207]

#### MK-ERR-042 · 男女交際 searches recorded as Nukumizu's own narrated conduct
- **Location:** `MAKEINE_V08_5_DEEP_READING.md` §4.1 bullet "Nukumizu Kazuhiko" — "privately researching `男女交際` online" (l. 178); §5.1 row "Kazuhiko → Tiara" — "googles `男女交際`" and "active dating research" (l. 216)
- **Frozen statement:** Nukumizu privately researches dating online, as evidence of his growing receptivity toward Tiara.
- **Class:** ERROR_AT_RECORDING — channel misstated (another character's report recorded as narrated conduct)
- **Correction:** The searches are reported by Nukumizu Kaju to the Literature Club girls at the sleepover, as grounds for her 「恋の予感」. No narration shows Nukumizu searching, and no target is named. Record it as Kaju's other-report, not as his conduct or as evidence about Tiara specifically. The reading's other anchors for the pending reply (「キープ」; 「いつまでもこのままではいられない」) stand.
- **Basis:** RC-ADJ-B03-02; RC-XW-LIT-020; RC-XW-ROM-001
- **Source:** V08_5 [s045:p0343]; V08_5 [s045:p0347]

#### MK-ERR-043 · ぬるま湯くん attributed to Yanami
- **Location:** `MAKEINE_V08_5_DEEP_READING.md` §5.1 row "Anna → Kazuhiko" — "constant `ぬるま湯くん` talk" (l. 218); §7.1 prediction row — "exposing Anna's off-screen `ぬるま湯くん` framing" (l. 257)
- **Frozen statement:** Yanami talks about Nukumizu as ぬるま湯くん, off-screen and constantly.
- **Class:** ERROR_AT_RECORDING — misattribution
- **Correction:** ぬるま湯くん is Niina Sanae's spoken label, used five times, all in V08.5. Yanami Anna calls him only 温水君 in these scenes. What the text supports is that Yanami talks to Niina about Nukumizu repeatedly (Niina has heard "that story" many times), not that she frames him with this nickname. Full-text search for ぬるま over all keys gives 8 hits: Niina 5; a BL title in embedded fiction twice; one figurative ぬるま湯 in V09 narration.
- **Basis:** RC-ADJ-B02-10; RC-XW-CHAR-004; Crew A CA-DX-004
- **Source:** V08_5 [s014:p0012–p0013]; V08_5 [s014:p0015]; V08_5 [s014:p0026]; V08_5 [s016:p0002]; V08_5 [s016:p0029]; V08_5 [s016:p0038]

### `readings/novel/MAKEINE_BW_V08_5_DEEP_READING.md`

#### MK-ERR-044 · まだも logged as a typo (#23)
- **Location:** `MAKEINE_BW_V08_5_DEEP_READING.md` §0 item 4 (l. 48); §3.2 row "#23 Recurring `まだも` Typo" — "ungrammatical `まだも`" (l. 110)
- **Frozen statement:** まだも here is an ungrammatical typo that repeats the V08 slip.
- **Class:** ERROR_AT_RECORDING — unswept absence claim
- **Correction:** Adverbial まだも is a recurring authorial narrative usage, not a typo. Seven tokens were already in volumes admitted before this bonus (V01, V04, V05 ×2, V06 ×2, V08), and three more follow in V09; none is in dialogue. The V08 comparison point is itself not a slip (see the V08 erratum above). The bonus's numbered slips fall by one.
- **Basis:** RC-ADJ-B18-08; RC-ADJ-B19-05 (amended, REV-3); RC-XW-LANG-028
- **Source:** BW_V08_5 [s002:p0110]; V08 [s036:p0044]

#### MK-ERR-045 · Segment 11's focalizer misidentified; slip #25 recorded as verified
- **Location:** `MAKEINE_BW_V08_5_DEEP_READING.md` §0 lead — "Koikawa Tsukushi–focalized third-person ensemble relay" (l. 43); §2.1 row 11 — "`ゴンちゃん`/Asami focalization slip" (l. 82); §3.2 row "#25 Narrator Focalization & Naming-Register Leaks" (l. 112)
- **Frozen statement:** The whole relay is focalized through Koikawa, so ゴンちゃん in Segment 11's narration is a focalization leak; 草介が華恋 is a given-name bleed. Both are counted as author-side slips.
- **Class:** ERROR_AT_RECORDING — fact misstated (focalizer); status overstated
- **Correction:** The relay is mainly Koikawa-focal, but the prologue is partly Basori Tiara's and Segment 11 is Gondou Asami's. Segment 11 opens on her entering the room and carries her own knowledge of Kaju (「それをよく知っているゴンちゃんは」). Calling her ゴンちゃん there is the segment's own naming convention, not a leak in Koikawa-focal narration. The Segment 14 line 「草介が華恋の手を握る」, set against 袴田/姫宮 elsewhere in the narration, is at most a minor voice inconsistency and doubtful as an error. Neither half of #25 counts as a clear slip.
- **Basis:** RC-ADJ-B19-05 (amended, REV-3); RC-ADJ-B15-08 (amended, REV-3); RC-XW-SRC-044; RC-XW-LIT-031; Crew B CB-006
- **Source:** BW_V08_5 [s002:p0349]; BW_V08_5 [s002:p0351]; BW_V08_5 [s002:p0354]; BW_V08_5 [s002:p0359]; BW_V08_5 [s002:p0361]; BW_V08_5 [s002:p0367–p0368]; BW_V08_5 [s002:p0457]; BW_V08_5 [s002:p0460]; BW_V08_5 [s002:p0468]

### `readings/novel/MAKEINE_BW_ARTWORKS_DEEP_READING.md`

#### MK-ERR-046 · Slip #26 (honorific drift and voice reversal) logged as an error
- **Location:** `MAKEINE_BW_ARTWORKS_DEEP_READING.md` §0 item 3 (l. 45); §2 "Author-Side Prose Witness Slip (#26 …)" (ll. 74–75); review entry `REV-BW-ARTWORKS-02` (l. 98)
- **Frozen statement:** 「志喜屋先輩に補給しながら」 reverses active and passive voice, and 志喜屋先輩 in the narration is honorific drift against 志喜屋さん.
- **Class:** ERROR_AT_RECORDING — unswept absence claim
- **Correction:** Not an error. Nukumizu's narration uses 志喜屋先輩 outside quotation in at least 16 main-volume paragraphs, alongside 志喜屋さん; examples in V03, V04 and V08 were admitted before this bonus. The form is not drift. In the clause, に can mark Shikiya Yumeko as the recipient of what Basori Tiara "supplies", so no voice reversal is established. BW-ARTWORKS has no clear author-side error under the reconciliation's common procedure.
- **Basis:** RC-ADJ-B19-05 (amended, REV-3); RC-XW-SRC-044
- **Source:** BW_ARTWORKS [s002:p0022]; BW_ARTWORKS [s002:p0025]; V03 [s012:p0017]; V04 [s014:p0211]; V08 [s031:p0075]

#### MK-ERR-047 · Tiara's broken-off line read as an "exception", and the closing request ranked
- **Location:** `MAKEINE_BW_ARTWORKS_DEEP_READING.md` §2 structure item 2 — "flushedly makes an exception for Kazuhiko" (l. 64); §3 bullet "`Basori Tiara → Kazuhiko`" — "singles out Kazuhiko as an exception to her strict self-operated viewfinder rule" and [wording withheld under D-04a] (l. 84)
- **Frozen statement:** Tiara makes Nukumizu an exception to a rule that only she may operate the camera; the reading's characterisation of her closing whispered request is not carried forward (D-04a).
- **Class:** ERROR_AT_RECORDING — fact misstated (an unfinished utterance completed; the cited rule misread)
- **Correction:** Tiara breaks off after 「温水さんなら──」 and switches (って) to asking him not to photograph the current scene. What she would have said is undetermined; it most plausibly answers his question whether he may take the photo. The earlier line says a timer cannot catch the moment, which calls for a human photographer; it sets no Tiara-only rule. Her closing request follows her objection to being looked at in public and his apology, and is whispered only to him; it moves the issue from the act to the setting. The text does not discriminate permission, teasing or face-saving, and no reading of the request's motive is ranked. The reading's characterisation of the gaze and of the request's motive is not carried forward (content boundary D-04a, not an evidentiary finding). The title-as-paraphrase observation (l. 55) stands (title paratext at BW_ARTWORKS [s002:p0001]).
- **Basis:** RC-ADJ-B03-08 (amended, REV-1; coordinator MODIFY under D-04a); RC-XW-LANG-022; RC-XW-ROM-021
- **Source:** BW_ARTWORKS [s002:p0001]; BW_ARTWORKS [s002:p0021]; BW_ARTWORKS [s002:p0027–p0030]; BW_ARTWORKS [s002:p0100–p0103]

### `readings/novel/MAKEINE_V09_DEEP_READING.md`

#### MK-ERR-048 · まだも counted as five late-corpus tokens
- **Location:** `MAKEINE_V09_DEEP_READING.md` §1 item 2 — "bringing the `V08`–`V09` total to `5` across `3` units" (l. 43); §3.1 sub-bullet "Longitudinal `まだも` Reclassification" — "Amamori Takibi's recurring late-corpus authorial idiolect" (l. 95)
- **Frozen statement:** まだも occurs five times across V08, BW_V08_5 and V09 and is a late-corpus authorial habit.
- **Class:** ERROR_AT_RECORDING — wrong count; unswept absence claim
- **Correction:** There are 11 adverbial tokens, never in dialogue, from V01 onward: V01 1, V04 1, V05 2, V06 2, V08 1, BW_V08_5 1, V09 3. The usage is neither late-corpus nor a slip anywhere; the reading's reclassification as an authorial narrative habit stands. The V08 #11 and BW_V08_5 #23 slip labels fall (see the errata above). Full-text search for まだも over all keys, 13 hits, two of them まだ + もらって.
- **Basis:** RC-ADJ-B18-08; RC-XW-LANG-028
- **Source:** V01 [s024:p0297]; V04 [s017:p0020]; V05 [s001:p3203]; V05 [s002:p0266]; V06 [s019:p0009]; V06 [s021:p0367]; V08 [s036:p0044]; BW_V08_5 [s002:p0110]; V09 [s021:p0819]; V09 [s023:p0040]; V09 [s037:p0138]

#### MK-ERR-049 · "Zero bespoke/parodic gikun across V06–V09"
- **Location:** `MAKEINE_V09_DEEP_READING.md` §1 item 2 — "bespoke/parodic *gikun* = **`0`** (**`10` consecutive units `V06`–`V09`**)" (l. 43); §3.1 bullet "`<ruby>` & Bespoke *Gikun*" (l. 92)
- **Frozen statement:** No bespoke or parodic ruby gloss occurs in the ten units from V06 to V09.
- **Class:** ERROR_AT_RECORDING — unswept absence claim
- **Correction:** V08.5, admitted before V09 and inside that span, has two ruby glosses that diverge semantically from the base's standard reading, both in mock-epic narration: 鎮魂歌〘レクイエム〙 and 小宇宙〘コスモ〙. "Zero" holds only if these two are excluded by definition. The ten-unit run also counts BOOK☆WALKER witnesses that carry no ruby and so cannot show absence.
- **Basis:** RC-ADJ-B18-10; RC-ADJ-B18-09; RC-XW-GEN-032; RC-XW-LANG-033
- **Source:** V08_5 [s016:p0009]; V08_5 [s016:p0082]

#### MK-ERR-050 · Constructed full names printed as text forms
- **Location:** `MAKEINE_V09_DEEP_READING.md` §1 item 3 — "her older brother **`放虎原隼人`**" (l. 44); §5.1 — "given name **`放虎原夏美`** newly revealed" (l. 154) and "`MK-SUBJ-HOUKOBARU-HAYATO` (`放虎原 隼人`)" (l. 158)
- **Frozen statement:** The text names Hibari's brother 放虎原隼人 and her mother 放虎原夏美.
- **Class:** ERROR_AT_RECORDING — misquotation (constructed form presented as verbatim)
- **Correction:** The brother appears only as 隼人兄ちゃん, four times, all in speech. The mother is called 夏美 twice, by her husband. Neither full form occurs in the text. The surname is a reasonable inference; the backticked forms are the reading's constructions. Full-text search for 隼人 (4 hits), 夏美 (2 hits), 放虎原隼人 and 放虎原夏美 (0 hits each).
- **Basis:** RC-XW-FIDG-023 (verified at authorship); RC-XW-LANG-035 (verified at authorship); Crew B CB-037
- **Source:** V09 [s024:p0010]; V09 [s024:p0035]; V09 [s035:p0160]; V09 [s037:p0189]; V09 [s037:p0123]; V09 [s037:p0136]

#### MK-ERR-051 · Koharu's cut-off words stated as a jealous report that triggered the fathers' quarrel
- **Location:** `MAKEINE_V09_DEEP_READING.md` §1 item 3 — "Jealous ES6 Koharu mentioned their secret meetings to Hiroto's father (`[s030:p0023]`), triggering an ugly adult inheritance brawl" (l. 44); §5.1 item 6 "`MK-SUBJ-SAKURAI-FATHER`" — "defensive over `婿` status" and "erupted over Koharu's tip" (l. 160)
- **Frozen statement:** A jealous Koharu told Sakurai's father about the secret meetings, and this set off the fathers' quarrel; Sakurai's father is defensive about his 婿 status.
- **Class:** ERROR_AT_RECORDING — status overstated (content, cause and motive asserted as observation); fact misstated (婿)
- **Correction:** Mizushima Koharu, a sixth-grader resentful at being left out of the meetings, addresses Sakurai's father and begins 「ヒロくんとひばりのことだけど──」. The utterance is cut off; its content, his reply and the rest of the exchange are not narrated. The narration declines to call it malice and says she did not know what her words would cause. She cannot have reported the night itself, which she infers only later. That she spoke of the meetings, that her words contributed to the quarrel, and that she acted from jealousy are plausible inferences; none is stated. The only stated cause of Sakurai's father's anger is the late night. The fathers' quarrel fuses an accusation about the children's night with the grandfather's property; it includes Sakurai's father's statement that Hiroto will move to a room in the grandfather's station-front apartment. On 婿: Hibari's father intends a 婿 for Hibari and taunts Sakurai's father as 「婿のあんた」, and Sakurai's father denies it (「俺は婿じゃない！」). He is the grandfather's son-in-law in the broad sense (義父さん); nothing supports 婿養子 status.
- **Basis:** RC-ADJ-B04-01; RC-ADJ-B17-03 (amended, REV-3); RC-ADJ-B04-05; RC-XW-CHAR-008; RC-XW-LIT-047; RC-XW-ROM-035
- **Source:** V09 [s030:p0007–p0009]; V09 [s030:p0020]; V09 [s030:p0023–p0026]; V09 [s035:p0342]; V09 [s035:p0345–p0348]; V09 [s037:p0072]; V09 [s037:p0085]; V09 [s037:p0088]; V09 [s037:p0090]; V09 [s037:p0094]; V09 [s037:p0096]; V09 [s037:p0098]; V09 [s037:p0100–p0101]; V09 [s035:p0126]

#### MK-ERR-052 · Sakurai's plan recorded as "remaining in Toyohashi"
- **Location:** `MAKEINE_V09_DEEP_READING.md` §1 item 3 — "reveals his lifelong secret dream to remain in Toyohashi" (l. 44); §5.2 row "`Hiroto → Hibari`" — "secretly devoting his adulthood to remaining in Toyohashi" (l. 167)
- **Frozen statement:** Sakurai Hiroto plans to stay in Toyohashi so that Hibari can leave.
- **Class:** ERROR_AT_RECORDING — fact misstated
- **Correction:** Speaking to Houkobaru Hibari alone (「話すのはひばりが初めてだよ」), Sakurai says that after graduating from university he will return to Toyohashi and live there (「大学を卒業したら豊橋に戻って」). He takes on "us" and "this town" so that she can leave everything behind. The order is university, then return, then life in Toyohashi; "remain" erases the university departure. Only the institution and field are unstated.
- **Basis:** RC-ADJ-B04-03; RC-XW-RECON-002
- **Source:** V09 [s037:p0228]; V09 [s037:p0230]; V09 [s037:p0236]; V09 [s037:p0240]; V09 [s037:p0244]; V09 [s037:p0247]

#### MK-ERR-053 · Yanami's earlier denial counted as an "instant" walkback of her outburst
- **Location:** `MAKEINE_V09_DEEP_READING.md` §5.3 Yanami dyad — "kept balanced against `H1` disavowals (`付きあってませんが！` `[s029:p0664]`, …)" (l. 172); §7 row `MK-PRED-0006` — "balanced by instant `H1` disavowals (`[s029:p0664, p0677, p0727]`)" (l. 198)
- **Frozen statement:** 「付きあってませんが！」 is one of the instant disavowals that walk back 「温水君は私のなんですけどっ?!」.
- **Class:** ERROR_AT_RECORDING — fact misstated (sequence)
- **Correction:** 「付きあってませんが！」 is Yanami's answer to Koharu's direct question, and it comes before the outburst; it denies dating and is not a walkback. The outburst follows Koharu's use of that denial, her tugging Nukumizu by the hand, and Yanami shaking Koharu's hand off. The first disclaimer of the outburst is 「そういう意味じゃなくて」. The reading's §1 wording "walked back into H1 denial" (l. 45) is correct in sequence.
- **Basis:** RC-ADJ-B01-01; RC-XW-ROM-004
- **Source:** V09 [s029:p0663–p0664]; V09 [s029:p0666]; V09 [s029:p0669]; V09 [s029:p0672–p0673]; V09 [s029:p0677]

#### MK-ERR-054 · Chihaya's なるように line and a 馬剃さん locator
- **Location:** `MAKEINE_V09_DEEP_READING.md` §3.1 sub-bullet "Key Naming-Register Shifts & Verbal Spines" — "`なるようにしかならない`/`なるようになった` triad (… `[s025:p0162]` Chihaya …)" and "spoken `馬剃さん` (… `[s035:p0315]`)" (l. 99)
- **Frozen statement:** Asagumo Chihaya says the plain form なるようにしかならない at [s025:p0162]; [s035:p0315] carries Nukumizu's spoken 馬剃さん.
- **Class:** ERROR_AT_RECORDING — misquotation; wrong locator
- **Correction:** Chihaya's line is the spoken polite form 「……ま、なるようにしかなりませんね」 at [s025:p0161]; [s025:p0162] is narration about her. The plain form occurs in narration only (Yanami-focal in V09; Nukumizu's in V07). The spoken 馬剃さん is at [s035:p0314]; [s035:p0315] is narration (天愛星さん). Full-text search for both forms over all keys.
- **Basis:** RC-XW-FIDG-011 (verified at authorship); RC-XW-FIDG-015 (verified at authorship); Crew B CB-011; Crew B CB-028
- **Source:** V09 [s025:p0161–p0162]; V09 [s035:p0314–p0315]

#### MK-ERR-055 · Identities in the `s006` plate's reflective panel stated as fact
- **Location:** `MAKEINE_V09_DEEP_READING.md` §4 plate inventory, row "`s006` (`八奈見杏菜の錯乱`, Color Spread)" — "right insets show shocked **Koharu** … and sweating **Kazuhiko**" (l. 132)
- **Frozen statement:** Insets on the right of the spread show Koharu and Nukumizu.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** The right side of the spread is a reflective panel, not an inset. The figures in it are probably Koharu and possibly Nukumizu (scene: the West Station exchange), but the plate does not identify them. Plates are paratext and do not override the prose.
- **Basis:** RC-ADJ-B19-07; RC-XW-SRC-004
- **Source:** V09 `s006` plate (colour spread); V09 [s029:p0648–p0675]

#### MK-ERR-056 · The labels passage and the closing murmur read as V09's break with deferral
- **Location:** `MAKEINE_V09_DEEP_READING.md` §6 item 2 "The Cost of Undefined Labels" — "forces Kazuhiko out of comfortable `先送り` … toward ethical accountability regarding Tiara (`[s040:p0123]`–`p0125`)" (l. 189)
- **Frozen statement:** Watching the triad end drives Nukumizu out of deferral toward accountability to Tiara, which is the passage's outcome.
- **Class:** ERROR_AT_RECORDING — status overstated (an inferred cause and referent stated as fact); unswept (the recognition was already recorded in V08.5)
- **Correction:** Yakishio's shampoo prompts the labels passage, in which Nukumizu asks how much meaning friend or lover labels carry; the narration calls this an unanswerable question and draws no conclusion. The closing 「このままじゃいけないよな……」 is a spoken, unaddressed murmur. Its referent is not fixed: the pending answer to Basori Tiara is most suggested, beside a general refusal of stasis and his unsettled relations with several girls. It restates a recognition already made in V08.5, which the V08.5 reading records. It is not a new decision and no action follows.
- **Basis:** RC-ADJ-B06-07; RC-ADJ-B03-03; RC-ADJ-B03-02; RC-XW-LIT-042; RC-XW-LIT-020
- **Source:** V09 [s039:p0066–p0067]; V09 [s039:p0071]; V09 [s039:p0073]; V09 [s040:p0122–p0126]; V08_5 [s033:p0083–p0084]; V08_5 [s045:p0415]

### `readings/novel/MAKEINE_BW_V09_DEEP_READING.md`

#### MK-ERR-057 · "Zero bespoke/parodic gikun across 11 units"
- **Location:** `MAKEINE_BW_V09_DEEP_READING.md` §0 "Key Analytical Milestones" item 1 — "bespoke/parodic *gikun* = **`0`** across **`11` consecutive units (`V06`–`BW_V09`…)**" (l. 50)
- **Frozen statement:** No bespoke or parodic ruby gloss occurs in the eleven units from V06 to BW_V09.
- **Class:** ERROR_AT_RECORDING — unswept absence claim
- **Correction:** As in the V09 erratum above, V08.5 has two semantically divergent glosses in mock-epic narration (鎮魂歌〘レクイエム〙; 小宇宙〘コスモ〙). The BOOK☆WALKER witnesses counted in the run carry no ruby, so they cannot show absence. Zero holds only by excluding the two V08.5 glosses by definition, and the unit count should leave out ruby-less witnesses.
- **Basis:** RC-ADJ-B18-10; RC-ADJ-B18-09; RC-XW-LANG-033; Crew B CB-023
- **Source:** V08_5 [s016:p0009]; V08_5 [s016:p0082]

#### MK-ERR-058 · Slips #43 (Ｌ版) and #44 counted as verified author-side slips
- **Location:** `MAKEINE_BW_V09_DEEP_READING.md` §0 item 3 (l. 52); §2.2 rows "#43" and "#44" (ll. 96–97); §5 review item 3 (l. 147)
- **Frozen statement:** Ｌ版 is a homophone kanji slip, and the #44 line (BW_V09 [s002:p0207]) drops a head noun; both are verified author-side slips.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** Both forms sit inside characters' speech. Ｌ版 is in Koikawa's spoken money-counting aside and is a common variant, at most a minor point and weak as an author slip. The #44 line is Tiara's flustered retort; agitated speech is not counted as an error under the reconciliation's common procedure. Neither is a clear author-side slip, so the bonus's verified count falls by two. #40 and #42 are not affected.
- **Basis:** RC-ADJ-B19-05 (amended, REV-3); RC-XW-SRC-034 (verified at authorship); RC-XW-SRC-044; Crew B CB-032
- **Source:** BW_V09 [s002:p0122]; BW_V09 [s002:p0207]

### `checkpoints/MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md`

#### MK-ERR-059 · Ledger consistency and the errata count certified at freeze
- **Location:** `MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` §4 lead — "All five cumulative ledgers are verified mutually consistent" (l. 82); §4 baseline 4 — "`1` post-freeze ledger erratum … `0` new errata across `V04`–`BW_V09`" (l. 91)
- **Frozen statement:** The five ledgers are mutually consistent with no open evidence obligations, and the run has one post-freeze erratum and none after V03.
- **Class:** AUTHORITY_SUPERSEDED
- **Correction:** These lines are the run's own certification at freeze, and they remain a record of that state. The reconciliation found counter-instances in the same section (the まだも undercount, the Lemon eye-colour anchor and out-of-window forecast scoring; see the entries below) and further errors in the frozen readings (see the entries above). The current errata state for the frozen readings and records is this artifact. The reconciliation did not re-audit the count of ID references.
- **Basis:** RC-XW-CLAIM-065 (verified at authorship); Crew B CB-003; Crew B CB-043; Crew B CB-053
- **Source:** — (status statement; no source locator)

#### MK-ERR-060 · "Zero author-coined gikun across 11 units", with two "pop-culture" rubies set apart
- **Location:** `MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` §4 Narrative & Language Ledger, baseline 2 — "Bespoke author-coined *gikun* = `0` across `11` consecutive units (`V06`–`BW_V09`)" with "`V08_5 s016`'s `2` pop-culture parodic rubies cleanly demarcated" (l. 89)
- **Frozen statement:** No author-coined ruby gloss occurs across the eleven units from V06 to BW_V09; the two V08.5 glosses are pop-culture parodies and are set apart.
- **Class:** ERROR_AT_RECORDING — status overstated; unswept absence claim
- **Correction:** Between V06 and BW_V09, exactly two ruby glosses diverge semantically from the base's standard reading, 鎮魂歌〘レクイエム〙 and 小宇宙〘コスモ〙. Both are in V08.5 narration, in the narrator's mock-epic diction, outside quoted parody or song lyrics. "Zero" therefore holds only by excluding these two by definition. A pop-culture allusion behind them is not established from the admitted text. The BOOK☆WALKER witnesses counted in the eleven-unit run carry no ruby and cannot show absence.
- **Basis:** RC-ADJ-B18-10; RC-ADJ-B18-09; RC-XW-LANG-033; Crew B CB-023
- **Source:** V08_5 [s016:p0009]; V08_5 [s016:p0082]

#### MK-ERR-061 · Lemon's brown-eye prose anchor cited as "V01/V08_5"
- **Location:** `MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` §4 baseline 3 — "vs. `V01`/`V08_5 [s034:p0497]` `深い茶色の瞳`" (l. 90)
- **Frozen statement:** The prose anchors for Yakishio Lemon's brown eyes are in V01 and V08.5.
- **Class:** ERROR_AT_RECORDING — wrong locator
- **Correction:** V01 has no line giving Lemon's eye colour; a V01 search for 茶色 returns only hair colour. Brown is stated in eight prose lines: one each in V02, V04 and V05, four in V06, and the cited V08.5 line. The prose-against-plate contrast stands, as does the Houkobaru Hibari contrast in the same bullet; its cause is not established.
- **Basis:** RC-ADJ-B19-08; RC-XW-SRC-037; Crew B CB-024
- **Source:** V02 [s035:p0390]; V04 [s022:p0143]; V05 [s001:p2555]; V06 [s013:p0250]; V06 [s015:p0078]; V06 [s021:p0984]; V06 [s037:p0022]; V08_5 [s034:p0497]

#### MK-ERR-062 · まだも counted as five hits across V08, BW_V08_5 and V09
- **Location:** `MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` §4 baseline 4 — "Longitudinal `まだも` (`5` hits across `V08`, `BW_V08_5`, `V09`)" (l. 91)
- **Frozen statement:** Adverbial まだも occurs five times, all in the late corpus, and is authorial usage.
- **Class:** ERROR_AT_RECORDING — wrong count; unswept absence claim
- **Correction:** The text has 11 adverbial tokens, none of them in dialogue, from V01 onward: V01 1, V04 1, V05 2, V06 2, V08 1, BW_V08_5 1 and V09 3. The classification as an authorial narrative habit stands, but the habit is not late-corpus. The V08 (#11) and BW_V08_5 (#23) slip entries fall; they do not remain inside the slip count (see the next entry).
- **Basis:** RC-ADJ-B18-08; RC-XW-CLAIM-023; RC-XW-LANG-028; Crew B CB-021
- **Source:** V01 [s024:p0297]; V04 [s017:p0020]; V05 [s001:p3203]; V05 [s002:p0266]; V06 [s019:p0009]; V06 [s021:p0367]; V08 [s036:p0044]; BW_V08_5 [s002:p0110]; V09 [s021:p0819]; V09 [s023:p0040]; V09 [s037:p0138]

#### MK-ERR-063 · "44 verified author-side prose witness slips"
- **Location:** `MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` §4 baseline 4 — "`44` verified author-side prose witness slips (`#1`–`#44`)" (l. 91)
- **Frozen statement:** Forty-four author-side prose slips are verified and preserved.
- **Class:** ERROR_AT_RECORDING — status overstated; wrong count
- **Correction:** Six entries are not errors:
  - #2, Koto's exam count;
  - #11 and #23, まだも;
  - #14;
  - #26;
  - #43.

  Three are doubtful: the first sub-item of #15, #25 and #44. The per-file entries above give the evidence for each.

  The register therefore holds at most 38 entries, three of them with a doubtful component. The reconciliation did not re-verify the other entries one by one, so they keep their recorded status. The run's handling stands: it recorded slips without altering the frozen witnesses, and it recorded the Shiratama Riko homeroom oscillation (#39) correctly.
- **Basis:** RC-ADJ-B19-05 (amended, REV-3); RC-ADJ-B19-06; RC-ADJ-B18-08; RC-XW-SRC-016 (verified at authorship); RC-XW-CLAIM-063 (verified at authorship); Crew B CB-032; Crew B CB-051
- **Source:** — (count statement; locators are in the entries for V06, V08, BW_V08, BW_V08_5, BW_ARTWORKS, BW_V09 and the SSS checkpoint)

#### MK-ERR-064 · MK-PRED-0014 graded confirmed
- **Location:** `MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` §4 Claim & Disclosure Ledger bullet — "`30` `CONFIRMED`" list including "`0013`–`0020`" (l. 93)
- **Frozen statement:** The V03 forecast of an athletic or club conflict for Yakishio Lemon is confirmed.
- **Class:** ERROR_AT_RECORDING — status overstated
- **Correction:** The forecast names two branches. The middle-school branch is met: V06 discloses the episode, and it drives the club crisis. The link to the V03 line is strongly implied. The captain-friction branch is not met. The pressure on Lemon comes from the coach and from her own guilt. The captain, Kurata, is her protector. The run's own ledger noted this captain point when grading, and it graded MK-PRED-0027 partial on a comparable miss. By the forecast's own terms, the grade is partially confirmed, not confirmed.
- **Basis:** RC-ADJ-B09-06; RC-XW-CLAIM-013; Crew B CB-026
- **Source:** V03 [s014:p0670]; V03 [s014:p0679]; V06 [s021:p0322]; V06 [s021:p1014–p1016]; V06 [s029:p0154–p0159]

#### MK-ERR-065 · MK-PRED-0022 graded confirmed on all three sub-hooks
- **Location:** `MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` §4 Claim & Disclosure Ledger bullet — "`0022` [3/3]" among the confirmed forecasts (l. 93)
- **Frozen statement:** The student-council forecast is fully confirmed, with all three sub-hooks paid off.
- **Class:** ERROR_AT_RECORDING — status overstated (scored with evidence outside the forecast's own window)
- **Correction:** The forecast required substantive follow-up on at least two of three sub-hooks across V06–V07:
  - (a) Shikiya Yumeko's two-player board-game invitation;
  - (b) Basori Tiara's stated candidacy;
  - (c) Sakurai Hiroto's council role.

  Within V06, V07 and their bonuses, the record is:
  - (c) has repeated follow-up;
  - (b) gets only Tiara's mention of a council-election meeting;
  - (a) has none.

  On its own falsifier, the forecast is falsified inside its window (1 of 3).

  The V08 candidacy and victory lie outside the window. The text does not identify the V08 board-game café meeting with the V05 plan; fulfilment is plausible but unestablished. In V05, the explicit two-person proposal is Nukumizu's, and Shikiya assents after her own cue.

  With the previous entry, the confirmed count falls from 30 to 28. The closed total of 35 is unchanged.
- **Basis:** RC-ADJ-B20-02; RC-ADJ-B20-03; RC-XW-CLAIM-011; RC-XW-CLAIM-012; Crew B CB-026
- **Source:** V05 [s003:p0021]; V05 [s003:p0027]; V05 [s003:p0579]; V06 [s033:p0041–p0079]; V07 [s025:p0180]; V07 [s025:p0201]; V08 [s013:p0071]; V08 [s015:p0090]; V08 [s015:p0108]; V08 [s035:p0009]

#### MK-ERR-066 · Forecast boundaries "audited leak-free" and the closed tally offered as calibration
- **Location:** `MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` §4 Claim & Disclosure Ledger bullet — "`35` Closed (`79.5%` of frozen set)" and "Every forecast boundary was audited leak-free prior to opening subsequent units" (l. 93)
- **Frozen statement:** Every forecast boundary was audited free of leakage, and the closed tally measures forecasting performance.
- **Class:** ERROR_AT_RECORDING — status overstated (contradicts the run's own exposure disclosure)
- **Correction:** The run froze each forecast before opening the next unit. That ordering stands. However, the run's own V01 disclosure states that the forecasts carry general prior awareness of the series and are not epistemically blind tests. "Audited leak-free" therefore overclaims.

  At least two confirmed forecasts, MK-PRED-0004 and MK-PRED-0007, could be grounded in the units already read. Their hits are neither evidence of leakage nor blind calibration data.

  The 35-of-44 figure is a count of graded forecasts. It is not a calibration measure, and the confirmed forecasts are not independent tests.
- **Basis:** RC-ADJ-B20-07; RC-XW-CLAIM-016; RC-XW-CLAIM-015 (verified at authorship); Crew B CB-026
- **Source:** — (method statement; no source locator)

#### MK-ERR-067 · Open-forecast labels for MK-PRED-0006 and MK-PRED-0040 restate the frozen forecasts
- **Location:** `MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` §4 Claim & Disclosure Ledger bullet, open list — "`MK-PRED-0006` (Anna explicit romantic resolution)" and "`MK-PRED-0040` (formal SC/faculty `同好会制度の改革`)" (l. 94)
- **Frozen statement:** MK-PRED-0006 awaits an explicit romantic resolution between Yanami and Nukumizu. MK-PRED-0040 awaits a formal council or faculty reform of the 同好会 rules.
- **Class:** ERROR_AT_RECORDING — misquotation (frozen forecasts restated with a different test)
- **Correction:** For MK-PRED-0006, the V01-exit forecast asks whether Yanami's friction tests her ……そっちかー as bruised pride alone or as a nascent romantic seed. The friction is between her "just friends" baseline and her possessive or teasing reactions when Nukumizu grows close to other girls. Through V09, possessive and jealous friction is explicit, but its romantic meaning is unestablished, and the question stays open.

  For MK-PRED-0040, the V08-exit forecast has three disjuncts: within one or two main volumes, the paid 新聞部 will face an explicit confrontation, an exposé, or 同好会制度の改革 governance action. The actors are student-council or Literature Club members. The label keeps only the governance disjunct and adds "faculty". Through V09, no council or Literature Club action addresses the club's sales or the 同好会 rules. The V08.5 sting is a confrontation by Asagumo Chihaya, with Nukumizu Kaju present, acting for neither body. On the natural reading, the forecast is unfulfilled through V09. Its horizon runs past V09, so it stays open with no qualifying event.

  The other seven labels are not affected.
- **Basis:** RC-ADJ-B22-07 (amended, REV-3); RC-ADJ-B12-02; RC-XW-CLAIM-002; RC-XW-CLAIM-007; RC-XW-CLAIM-010; Crew B CB-025
- **Source:** V01 [s038:p0015]; V01 [s038:p0042]; V09 [s029:p0673]; V09 [s029:p0677]; V08 [s017:p0222–p0227]; V08 [s029:p0118]; V08_5 [s041:p0077–p0092]

#### MK-ERR-068 · Monograph qualification gate: 20 qualified and 36 deferred
- **Location:** `MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` §5.2 "Evidence-Governed Character Monograph Qualification Gate" — "`20` qualified subjects", the production slate, and the "Deferred Evidence Slate (`36` subjects)" (ll. 103–126)
- **Frozen statement:** Twenty of 56 profiles qualify for monographs, each of which must reach completion at the boundary; the other 36 are recorded as deferred with per-subject gaps and triggers.
- **Class:** AUTHORITY_SUPERSEDED
- **Correction:** The reconciliation decided qualification for a reconciled roster of 72 subjects:
  - **17 qualify for a full monograph:** the checkpoint's slate without Tamaki Shintarou, Ayano Mitsuki and Koikawa Tsukushi.
  - **4 qualify with narrow scope:**
    - Tamaki Shintarou, Ayano Mitsuki and Koikawa Tsukushi, whose monographs are narrowed in place;
    - Hakamada Sousuke, newly qualified, for whom a new narrow-scope monograph is required. The checkpoint's deferral of him rests on a false absence of focal access; V08.5 has his year-one focal sections.
  - **14 are deferred,** each with a named trigger: Tanaka Yuuji, Shiratama (Tanaka) Minori, Kurata Ritsuko, Niina Sanae, Tachibana Satoshi, Komari Susumu, Komari Hina, Yakishio Yuuko, Yakishio Nagi, Houkobaru Natsumi, Houkobaru Hibari's father, Sakurai Hiroto's father, Basori Takashi and Hakamada Mikoto.
  - **37 are not assessed.** These are single-scene, single-mention, report-only or collective figures. They were considered, and no outcome is recorded.

  An ID that covers two people does not meet the per-character record requirement.

  All 20 existing monographs are retained and revised in place. None is complete at the boundary until its revision passes separate self-containment and fidelity acceptance.

  *Status 2026-12-06:* the Hakamada Sousuke monograph has been written, and all 21 monographs were accepted `COMPLETE_AT_BOUNDARY` after separate self-containment and fidelity acceptance.
- **Basis:** reconciliation qualification decisions (`MAKEINE_PR777_QUALIFICATION_DECISIONS.tsv`, D-05); RC-ADJ-B13-01 (amended, REV-2); RC-ADJ-B13-03; RC-ADJ-B13-04; RC-ADJ-B14-01; RC-ADJ-B14-07; RC-ADJ-B14-08
- **Source:** V08_5 [s029:p0005]

#### MK-ERR-069 · Ten reconstruction models "each paired with an independently audited validation record"
- **Location:** `MAKEINE_NOVEL_BOUNDARY_CHECKPOINT.md` §5.3 item 2 "Evidence-Supported Character Reconstruction Models & Independent Validations" (ll. 134–135)
- **Frozen statement:** Ten character reconstruction models are each supported by an independently audited validation.
- **Class:** AUTHORITY_SUPERSEDED
- **Correction:** None of the ten validation records contains an out-of-sample test:
  - T1 is a retrospective fit to passages used to build the model.
  - T2–T7 check whether model sections cover synthetic scenarios and reject decoys written by the validator.
  - No generated behaviour is scored against a withheld passage.
  - "Held-out" refers only to future text.

  The validators declare full V01–BW_V09 prior exposure. The 70 supported outcomes establish internal coverage and consistency only; they are not empirical validation. The records' exposure disclosures stand, and so does the absence of promoted rules.

  Any successor model needs fresh validation by a separate validator. The reconciliation's qualification decisions now govern current modelling scope and its limits.
- **Basis:** RC-ADJ-B20-08; RC-XW-RECON-031; RC-XW-RECON-033 (verified at authorship); reconciliation qualification decisions (`MAKEINE_PR777_QUALIFICATION_DECISIONS.tsv`, D-05); Crew B CB-002
- **Source:** — (validation-status statement; no source locator)

### `audits/MAKEINE_NOVEL_BOUNDARY_COMPLETION_AUDIT.md`

#### MK-ERR-070 · FIND-03 cites the gacha narration at Yanami's line
- **Location:** `MAKEINE_NOVEL_BOUNDARY_COMPLETION_AUDIT.md` §2 table row `FIND-03` — the remediation quotes `すごいぞ八奈見。…` at "`[s021:p1002]`" (l. 49)
- **Frozen statement:** The narrator's line praising Yanami's luck is located at V09 [s021:p1002].
- **Class:** ERROR_AT_RECORDING — wrong locator
- **Correction:** V09 [s021:p1002] is Yanami Anna's spoken exclamation about the drawn character. Nukumizu's line すごいぞ八奈見。… is the next paragraph, V09 [s021:p1003]. It is unquoted narration, not speech. The surrounding range [s021:p0996]–p1005 is correct.
- **Basis:** RC-XW-FIDG-016 (verified at authorship); Crew B CB-028
- **Source:** V09 [s021:p1002]; V09 [s021:p1003]

#### MK-ERR-071 · FIND-06 "10 distinct speakers" of そういうとこ
- **Location:** `MAKEINE_NOVEL_BOUNDARY_COMPLETION_AUDIT.md` §2 table row `FIND-06` — "the verified corpus count of `10` distinct speakers" (l. 52)
- **Frozen statement:** Ten named characters use the そういうとこ family of phrases.
- **Class:** ERROR_AT_RECORDING — wrong count
- **Correction:** The text has 53 idiomatic tokens from 11 speakers; the count of speakers is the same whether or not two echo questions are counted. The audit's list leaves out Tsukinoki Koto, who uses the phrase to Tamaki Shintarou in V01. Four speakers already use the phrase in V01, so its spread begins there.
- **Basis:** RC-ADJ-B18-06; RC-XW-LANG-029; RC-XW-LIT-017; Crew B CB-022
- **Source:** V01 [s030:p0814]

#### MK-ERR-072 · Criterion 3 restates the forecast grades and the 44-slip count
- **Location:** `MAKEINE_NOVEL_BOUNDARY_COMPLETION_AUDIT.md` §3 criterion 3 row — "`30` `CONFIRMED` + `5` … = `35` closed" and "`44` prose witness slips (`#1`–`#44`)" (l. 63)
- **Frozen statement:** Thirty forecasts are confirmed, and forty-four prose witness slips are verified.
- **Class:** ERROR_AT_RECORDING — status overstated; wrong count (restated from the boundary checkpoint)
- **Correction:** As corrected in the boundary-checkpoint entries above:
  - **Forecast grades.** MK-PRED-0014 is partially confirmed. MK-PRED-0022 is falsified within its own window. The closed tally becomes 28 confirmed, 6 partially confirmed and 1 falsified, for 35 closed. The tally is a count of graded forecasts, not a calibration measure.
  - **Slip register.** It holds at most 38 entries; six are not errors and three are doubtful.
- **Basis:** RC-ADJ-B09-06; RC-ADJ-B20-02; RC-ADJ-B19-05 (amended, REV-3); RC-ADJ-B18-08; RC-XW-CLAIM-015 (verified at authorship); RC-XW-CLAIM-063 (verified at authorship); Crew B CB-026; Crew B CB-032
- **Source:** — (count statement; locators are in the boundary-checkpoint entries)

#### MK-ERR-073 · Qualification tallies and the criterion 5 acceptance
- **Location:** `MAKEINE_NOVEL_BOUNDARY_COMPLETION_AUDIT.md` §2 row `FIND-07` — "`56` subjects: `20` / `0` / `36`" (l. 53); §3 criterion 3 row — "`56` `MK-SUBJ-*` (`20` `COMPLETE_AT_BOUNDARY`, `0` `QUALIFIED_PENDING`, `36` `DEFERRED_EVIDENCE`)" (l. 63); §3 criterion 5 row (l. 65)
- **Frozen statement:** Fifty-six subjects were reviewed. Twenty monographs are complete at the boundary, none is pending, and thirty-six subjects are deferred. The criterion passes.
- **Class:** AUTHORITY_SUPERSEDED
- **Correction:** The reconciliation's qualification decisions now govern qualification. They cover a reconciled roster of 72 subjects:
  - 17 qualified for a full monograph;
  - 4 qualified with narrow scope:
    - Tamaki Shintarou, Ayano Mitsuki and Koikawa Tsukushi, narrowed in place;
    - Hakamada Sousuke, newly qualified, with a new monograph still to be written;
  - 14 deferred, each with a named trigger;
  - 37 not assessed.

  All 20 existing monographs are retained. They are revised in place, and none counts as complete at the boundary until its revision passes separate self-containment and fidelity acceptance. The reconciliation found fidelity defects in accepted monographs, among them a fabricated quotation shared by the Amanatsu Konami and Konuki Sayo monographs.

  *Status 2026-12-06:* the Hakamada Sousuke monograph has been written, and all 21 monographs were accepted `COMPLETE_AT_BOUNDARY` after separate self-containment and fidelity acceptance.
- **Basis:** reconciliation qualification decisions (`MAKEINE_PR777_QUALIFICATION_DECISIONS.tsv`, D-05); RC-ADJ-B13-01 (amended, REV-2); RC-ADJ-B13-03; RC-ADJ-B13-04; RC-ADJ-B14-01; RC-ADJ-B14-02 (amended, REV-2); RC-ADJ-B14-07; RC-ADJ-B14-08
- **Source:** V08_5 [s029:p0005]

#### MK-ERR-074 · Reconstruction validators and validation records
- **Location:** `MAKEINE_NOVEL_BOUNDARY_COMPLETION_AUDIT.md` §3 criterion 4 row — "`2` independent read-only reconstruction validators" (l. 64); §3 criterion 7 row "Character Reconstruction Models (`10`) & Independent Validation Records (`10`)" (l. 67)
- **Frozen statement:** Two independent validators audited the ten reconstruction models, and the validation records meet the criterion within a stated retrospective bound.
- **Class:** AUTHORITY_SUPERSEDED
- **Correction:** The audit's stated bound, a retrospective exposure ceiling, stands. The validators were read-only contexts within the same production run, and they declare full V01–BW_V09 prior exposure. The validation records contain no out-of-sample test. T1 is a retrospective fit. T2–T7 are coverage checks against synthetic scenarios and decoys written by the validators. The 70 supported outcomes therefore establish only internal coverage and consistency; they do not validate the models empirically. No rule is promoted. Any successor model needs fresh validation by a separate validator.
- **Basis:** RC-ADJ-B20-08; RC-XW-RECON-031; RC-XW-RECON-033 (verified at authorship); reconciliation qualification decisions (`MAKEINE_PR777_QUALIFICATION_DECISIONS.tsv`, D-05); Crew B CB-002
- **Source:** — (validation-status statement; no source locator)

#### MK-ERR-075 · Disclosure consistency, final verdict and "finalized" downstream state
- **Location:** `MAKEINE_NOVEL_BOUNDARY_COMPLETION_AUDIT.md`:
  - §3 criterion 10 row: "Consistently and transparently discloses … non-blindness" (l. 70);
  - §4 "Final Audit Verdict & Sign-Off Attestation": the criterion tally and "`0` residual blocking findings" (ll. 76–77);
  - §3 criterion 3 row: "`1` erratum (`ERR-V01-01`)" (l. 63);
  - §5 addendum lead: ledgers, monographs and syntheses described as "finalized" (l. 87).
- **Frozen statement:** The run disclosed its non-blindness consistently. Every criterion passed with no residual blocking finding. The run had one erratum. The downstream ledgers, monographs and syntheses were final.
- **Class:** AUTHORITY_SUPERSEDED
- **Correction:** These lines record the audit's sign-off and remain authoritative as that historical state. They are not a statement of the current state. The audited boundary checkpoint calls every forecast boundary "audited leak-free" and treats the closed tally as calibration, which conflicts with the run's own non-blindness disclosure (see the checkpoint entry above), so the disclosure was not consistent across the package. The errata state of the frozen readings and records is now this artifact. The reconciliation's adjudications govern the current state of the ledgers, monographs and syntheses, which are revised in place, and of the reconstruction models, which have successor `_V2` versions (2026-12-06).
- **Basis:** RC-XW-CLAIM-065 (verified at authorship); RC-ADJ-B20-07; RC-XW-CLAIM-016; Crew B CB-003; Crew B CB-026; Crew B CB-043; Crew B CB-053
- **Source:** — (status statement; no source locator)

## 6. Not errata: superseded by later evidence

These statements were correct, or properly open, at their horizon. They are listed so that later knowledge is not read back into them.

- `MAKEINE_V01_DEEP_READING.md` §7 MK-PRED-0001 (Yanami household austerity forecast): a forecast at the V01 horizon. Later volumes leave it partly borne out: the father's irregular income is self-reported in a comic register (salary paid in somen, V02 [s012:p0041–p0053]); the mother works at city hall (V05 [s003:p1625]); hardship cues stay episodic and household modesty is not established; basis RC-ADJ-B02-12.
- `MAKEINE_V01_DEEP_READING.md` §1 Komari's homeroom: unknown at V01. Class 1-A is first stated explicitly in BW_V02 [s002:p0007] and, in the main volumes, at V03 [s014:p0783]; basis RC-ADJ-B19-02.
- `MAKEINE_V04_DEEP_READING.md` §1 and §6.2 Kaju's Christmas Eve sighting (recorded UNRESOLVED at V04): V05 fixes the person by description as the male senior who shared a couple-straw drink at the café and was stood up for dinner, which fits only Tamaki Shintarou; he is never named, and the V04 「夏の合宿」 remark stays compatible with both camps (V05 [s003:p0857–p0871]; V05 [s003:p0869]; V05 [s003:p0876]); basis RC-ADJ-B06-01.
- `MAKEINE_V06_DEEP_READING.md` §6 MK-PRED-0021 (track split and class shuffle, recorded PARTIALLY CONFIRMED / OPEN at V06): Amanatsu places the 文理 division at the start of year 2 with the reshuffle (V06 [s029:p0010]); no later text states that year-2 classes are track-divided or assigns a class to a track, so the track-split element stays unconfirmed; basis RC-ADJ-B20-04.

## 7. Coverage and method

- **Scope.** The 22 frozen files listed in the summary table, in the order the run produced them.
- **Candidates.** Candidates were drawn from four sources:
  - every crosswalk row and frozen adjudication whose recorded positions or downstream lists name one of these files;
  - the quote-defect records for the readings (QT-680 and QT-646);
  - the downstream-impact records for the boundary checkpoint and the completion audit;
  - the reconciliation's qualification decisions.

  Each candidate was checked against the frozen file and then against the Japanese source before classification.
- **Amended records cited:** RC-ADJ-B03-01; RC-ADJ-B03-04; RC-ADJ-B03-08; RC-ADJ-B06-02; RC-ADJ-B10-02; RC-ADJ-B13-01; RC-ADJ-B14-02; RC-ADJ-B15-01; RC-ADJ-B15-08; RC-ADJ-B17-03; RC-ADJ-B17-06; RC-ADJ-B19-04; RC-ADJ-B19-05; RC-ADJ-B22-07; RC-XW-LIT-051; RC-XW-SRC-009. For each, the adjudicated or crosswalk formulation was read with its freeze amendment applied; the amendment prevails where they differ.
- **Unowned crosswalk rows verified at authorship:** RC-XW-CHAR-022; RC-XW-CLAIM-015; RC-XW-CLAIM-063; RC-XW-CLAIM-065; RC-XW-FIDG-001; RC-XW-FIDG-005; RC-XW-FIDG-011; RC-XW-FIDG-015; RC-XW-FIDG-016; RC-XW-FIDG-021; RC-XW-FIDG-023; RC-XW-LANG-035; RC-XW-ORD-042; RC-XW-RECON-033; RC-XW-SRC-013; RC-XW-SRC-015; RC-XW-SRC-016; RC-XW-SRC-017; RC-XW-SRC-018; RC-XW-SRC-024; RC-XW-SRC-034; RC-XW-SRC-040.
- **Searches and plates.** Full-text searches over all source keys support the counts stated in the entries:
  - まだも: 13 raw hits, 11 adverbial;
  - 女の敵: 26 hits;
  - ぬるま: 8 hits;
  - 隼人: 4 hits; 夏美: 2 hits;
  - Ｌ版: 1 hit;
  - 茶色 in V01: hair colour only;
  - Ｄ組 and Ｆ組 for Ayano Mitsuki and Asagumo Chihaya.

  Two plates were inspected:
  - the V08.5 plate caption cited in RC-XW-CLAIM-070 (verified at authorship), whose caption has no stutter;
  - the V09 `s006` frontispiece, which has a reflective panel rather than an inset.
- **Confirmed statements.** Statements the source confirms are not listed. For example, the boundary checkpoint's count of zero モブ across the sixteen units was re-verified (RC-XW-CLAIM-021, verified at authorship).
- **Locator note.** RC-ADJ-B19-06 gives as its key locator the line before the speech tag. The tag itself is at BW_V08 [s002:p0123], which the BW_V08 entry cites.

## 8. Revision record

- **2026-12-06 — Phase VI audit corrections (VI-A6; SWEEP Add.7) applied 2026-12-06: 3 applied, 0 adapted, 0 dissents.** Also 1 wording edit under SWEEP Addendum 7 and the Phase VI residual term scan, and 3 stale-state replacements (`COMPLETE_AT_BOUNDARY` since 2026-12-06).
