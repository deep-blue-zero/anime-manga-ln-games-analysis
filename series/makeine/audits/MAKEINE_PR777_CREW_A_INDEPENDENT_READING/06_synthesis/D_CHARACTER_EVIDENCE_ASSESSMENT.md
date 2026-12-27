# Crew A — Deliverable D: Character evidence and qualification assessment

Identifiers are Crew-A only and imply no canonical authority. This document assesses evidence. It assigns no capability grades and contains no reconstruction models.

## 0. Author identity, exposure, coverage and limitations

**0.1 Author.** Crew-A DEEP_SYNTHESIS author for deliverable D. This is a fresh subagent context, run in parallel with the C and E authors. I read no C or E output.

**0.2 Exposure statement.**
- **Latent knowledge.** Like the coordinating model (A_SOURCE_AND_EXECUTION_MANIFEST §6), I have general training-data familiarity with 負けヒロインが多すぎる！: its premise, principal cast and the existence of an anime adaptation.
  - None of it is used as evidence here.
  - Every claim below rests on a Crew-A locator.
  - Where a portrait might feel "familiar", I checked it against the unit records and the source text, not against recollection.
  - Performed voice (anime casting, delivery) is outside the corpus and is not inferred from prose (spec, performed-voice layer).
- **Inherited exposure.** The manifest's exposure entries (EXP-01, EXP-P01, EXP-C02, EXP-R11) concern filenames, image QA and art-book classification. None bears on character content used here.
- **Barrier.** I opened nothing under `<LOCAL_ANALYSIS_ROOT>\`, no Crew-B material, no git, no web and no fan or critical literature.

**0.3 Inputs actually read.**
- PARTICIPANT_BRIEF; SYNTHESIS_PROMPTS (D specification); MAKEINE_CHARACTER_RECONSTRUCTION_SPEC (method reference); NEUTRAL_STATE (cast index); A_SOURCE_AND_EXECUTION_MANIFEST.
- All twelve UNIT_RECORDs, in order, as follows:
  - U01 in full;
  - U02–U12 in their narrative, literary, character, ordinary-life, relationship, linguistic and competing-interpretation sections, plus disposition tables where a disposition bore on character.
- ANALYTIC_STATE §§2–4 and CONCORDANCE in full.
- Principal, specialist and review files in the unit directories were **not** opened. Where a unit record carries a REVIEW correction, I used the corrected text.

**0.4 Anchor verification.**
- Every Japanese anchor quoted with a locator in §§2–6 was checked mechanically against `CA/02_reading/<KEY>/part*.txt`. The script strips ruby, normalises with NFKC, removes whitespace, and searches the cited paragraph with a ±3-paragraph window; elided anchors are checked piecewise. Results are in §0.6.
- **V05** is the degraded witness. Its locators are line-level within s000–s002 and its ruby is detached (manifest), so a V05 match confirms the string, not paragraph identity.

**0.5 Coverage limits.**
- **Depth is uneven by design.** Unit records are the main input. I re-read primary text only to verify anchors, not to search for new evidence. A character's apparent thinness may partly reflect what the unit teams recorded.
- **REF-ARTWORKS** is treated as paratext only, following U11.
- **Excluded media:** anime, manga and the Official Anime Guide.

**0.6 Verification results.**
- **Machine check.** 236 anchors quoted with an adjacent locator (including those in this section and in §7) were matched against the reading copies: 236 matched after the corrections below. The check was re-run after revision 1. Another 38 anchors quoted with a unit reference only were searched across their key: 37 were found and 1 was misplaced (item 6).
- **Remaining quotations** are not anchors in the evidential sense: idioms, single lexemes, or forms like 「〜ませんが」 and 「私の」. They are covered by the anchors they refer to elsewhere.
- **Anchor corrections**, made against the unit records or my working notes:
  1. 「泣く、から……ど、どこか行って」 is at V01:s029:p0914. My working notes had it at s031:p0000. U01 itself cites s031:p0000 for N's silent compliance, not for the anchor, so this was my conflation, **not** a unit-record error (corrected after review §4).
  2. U10 quotes Km as 「それはやめとく」. The source has 「そ、それは、やめとく」 (V08_5:s018:p0132). The stammer was normalised in the record; this bears on the Km voice model (§5 X-04).
  3. Kj's V05 grove line is split across two turns, 「お兄様が好きな人は──」 and 「──男の人なんだもん！」 (V05:s002:p0733, p0735). Records quote them joined.
  4. U10 CL-006 gives Y's 「一歩踏み出す」. The source is FI: 「一歩踏み出さないと」 (V08_5:s030:p0155).
  5. In V03:s035:p0346 the reading copy renders 𠮟 as an image. The anchor was trimmed to 「それはいかんよ」.
  6. Km's 「甲斐性なし」 is attested in V06 (s023:p0071; s036:p0104) and V08.5 (s044:p0334), always stammered. It is not attested in V08; my notes misplaced it.
  7. Sk's 「実家太い」 is cited from the U04 record without a verified locator and is not quoted as an anchor.
- **Length.** Anchors over 25 characters were trimmed to their head or core.

## 1. Method and qualification criteria

**1.1 What counts as differentiated evidence.** Evidence about a character is *differentiated* when it constrains how that character, and not a generic figure in the same slot, would appraise, decide, speak or relate. In the spec's terms (dispositions, current state, appraisal, conditional policy, directed relationships, ordinary life, Japanese speech, counter-structure), the qualifying classes are:
1. **Conduct under a genuine opportunity**, especially conduct that diverges from self-description. Negative evidence counts only where a real opportunity existed.
2. **Self-report or interior access** that is not merely a function of plot exposition. This includes third-person focal passages. Those passages are still N-inflected (U07 R-003; U08 S-006).
3. **Voice data:** self-reference, address, register shifts and idiolect, attested over enough turns and addressees to separate a stable pattern from a one-off.
4. **Counter-structure:** located counterexamples that block an attractive generalisation.
5. **Located earlier states**, which allow trait, state and change to be told apart.

Neither appearance count nor popularity decides. A character on many pages who serves only as an obstacle or a joke can fail; a character in one volume with strong interior and voice evidence can pass.

**1.2 Dispositions.**
- **QUALIFIED_PENDING (QP).** Evidence across several units, in at least three of the five classes, with voice data and some located development or counter-structure. The evidence is sufficient for a substantive literary portrait or an operational model **once** Crew B and adjudication review it. "Pending" is literal: this is a Crew-A recommendation, not a grant.
- **DEFERRED_EVIDENCE (DE).** Real differentiated evidence, but one dimension the D specification requires is missing or confined to a single unit or function. Typical gaps: no interior access, no stable voice sample, or no baseline outside one arc. The disposition could change with new held text or with a targeted re-read.
- **NOT_QUALIFIED_AT_BOUNDARY (NQ).** The evidence is functional, sparse or confined to one scene at the corpus boundary (V01–V09 with V08.5, SSS, BW bonuses and BW-ARTWORKS). It is recorded so the review is complete.

**No capability grades are assigned.** No A–E or similar scale is used, and no percentages are given. Words such as "strong" or "thin" describe evidence, not modelling capability.

**1.3 Status codes.**

| Code | Status |
|---|---|
| OBS | OBSERVATION |
| SR | SELF_REPORT |
| NP | NARRATOR_PRESENTATION |
| OR | OTHER_REPORT |
| INF | INFERENCE |
| HYP | HYPOTHESIS |
| EVAL | EVALUATION |
| UNRES | UNRESOLVED |

Third-person focal narration is marked NP (focal X) unless it renders the character's thought, in which case it is marked FI and treated as NP of the interior.

**Change tags** follow the spec: DISPOSITION, KNOWLEDGE, RELATIONSHIP, CONTEXT, ROLE, RESOURCE, REVEALED_NOT_NEW, UNRESOLVED.

**Locator form.** Locators are `KEY:sNNN:pNNNN`. BW bonus texts are `BW-Vnn:s001:pNNNN`, and BW-ARTWORKS is `BW-ARTWORKS:s001:pNNNN`. V05 locators are line-level.

**1.4 Abbreviations.**

| Code | Character |
|---|---|
| N | 温水和彦 |
| Y | 八奈見杏菜 |
| Yk | 焼塩檸檬 |
| Km | 小鞠知花 |
| Kj | 温水佳樹 |
| Ti | 馬剃天愛星 |
| Rico | 白玉リコ |
| Sk | 志喜屋夢子 |
| Tk | 月之木古都 |
| Tm | 玉木慎太郎 |
| Hb | 放虎原ひばり |
| Sa | 桜井弘人 |
| Kh | 水島小春 |
| H | 袴田草介 |
| Hm | 姫宮華恋 |
| Ay | 綾野 |
| As | 朝雲 |
| Am | 甘夏 |
| Ko | 小抜 |
| Gon | 権藤アサミ |

## 2. Roster review table

"Spread" lists the units with on-page differentiated evidence. Interiority codes:
- **N1:** N's narration only.
- **3P-focal:** third-person focal passages.
- **FI:** rendered thought.

Voice codes:
- **rich:** multiple addressees and registers;
- **moderate:** stable pattern, few registers;
- **thin:** a handful of turns.

| # | Character | Evidence volume / spread | Interiority access | Voice data | Disposition | One-line reason |
|---|---|---|---|---|---|---|
| 1 | N | Every unit (U01–U12) | Full N1; plus how others read his "private channel" | Rich (spoken/narrated split; 俺/自分/お兄ちゃん; register by addressee) | **QP** | The best-evidenced figure. Interior and conduct diverge in located, testable ways |
| 2 | Y | U01–U10, U12; named U11 | FI in V01 s018, SSS 3P pieces, V08.5 W2/W20; otherwise N1 | Rich (私; rare あたし; ironic teineigo; 「〜ませんが」) | **QP** | Dense conduct across all phases. Self-account and conduct diverge repeatedly |
| 3 | Km | U01–U10, U12 | Km-focal V03 s028; V08.5 W14 block; otherwise N1 | Rich, across three channels (stammered speech / fluent writing / imperatives) | **QP** | Channel-dependent voice and located development, but no interior about N anywhere |
| 4 | Yk | U01–U10, U12 | Yk-focal V02 s033–034, V06 s023, V08.5 W1 coda, W7 | Rich (あたし; mock-heroine register; ぬっくん) | **QP** | Strong for U02–U06. Focal withholding on N after V06 is engineered (U10 R-011) |
| 5 | Kj | U01–U10, U12 | Kj-focal V02 s022, V06 s017, V08.5 W10/W15/W19 block; Gon-focal views | Rich (佳樹; お兄様; keigo to N, plain to Gon) | **QP** | Covert agency and stated motive both attested. Kj→N stays UNRES by design |
| 6 | Ti | U03–U12 | Ti-focal V04 s030, SSS #19/#25/#39, V08.5 W4 | Rich (rigid です/ます; plain at home; あら at leverage) | **QP** | The only self-declared romantic subject toward N, with a rule→play→privilege pattern |
| 7 | Rico | U07, U09, U10, U12 | No FI in V08.5 (U10 §3.3). None recorded for V07 (U07: V07 s023 and BW-V07 mark her externally); no corpus-wide sweep. Long SR in V07 | Rich within V07 (部長さん; collapse register わたし/～だもん; 和彦さん role) | **QP** (narrow) | One deep arc plus three units of continuation. Concealed persistence is located |
| 8 | Sk | U01, U03–U12 | Sk-focal V01 s032; Tk-focal V04 s027 carries her SR; no FI after | Moderate–rich (ellipsis style in 3P too; address shifts by function) | **QP** (fragile) | SR of affective opacity is contradicted by conduct. Interior is thin |
| 9 | Tk | U01–U06, U08–U10 | Tk-focal V03 s037, V04 s027, V06 s020/s021 | Moderate (お姉さん persona; Mikawa-flavoured) | **QP** (narrow) | Repeated self-indictment against conduct, across three focal passages |
| 10 | Hb | U03–U12 | Hb-focal V08 s035, V08.5 W18; V09 Hb SR + FI | Rich (archaic-formal; 我々; plain to mother; collapse in V09) | **QP** | Persona shown as demanded, with a located register collapse |
| 11 | Sa | U04–U07, U09, U10, U12 | Sa-focal V08 s019/s041, V09 trio sections, s041 coda | Moderate (僕; ひば姉⇄ひばり) | **QP** (narrow) | V09 arc on top of V04–V08 baseline. Activity counters "passive" |
| 12 | Kh (小春) | U10 (named), U12 | Child focal passages in V09 (s029; s034) | Moderate (ヒロくん→弘人; 「小春でいいよ」) | **DE** | Deep but confined to one arc. No baseline outside the crisis |
| 13 | Tm | U01–U06, U08, U10 | Fragment in V08.5 W14 block | Moderate (plain senior) | **DE** | Consistent conduct, almost no interior. Defined relationally |
| 14 | Gon | U02–U08, U10 | Gon-focal V03 s034, V05 insert, V06 s026, V08.5 W5 | Rich dialect sample (Mikawa; 私) | **DE** | Focal passages mostly serve to observe Kj. Her own dispositions are thin |
| 15 | As | U02, U03, U05–U07, U10, U12 | As-focal V08.5 W6; FI V09 s024 | Moderate (uniform です/ます; 温水さん) | **DE** | Distinct ethic (protective coercion), but thin per unit |
| 16 | Ay | U01–U06, U09, U10 | None; Yk-focal guesses only | Thin–moderate | **DE** | Defined through Yk. "Domain-specific obliviousness" is HYP |
| 17 | H | U01–U06, U10 (yr1) | H-focal W11 (yr1, antecedent) | Moderate (〜ぜ; 杏菜) | **DE** | V01 conduct strong; later presence functional |
| 18 | Hm | U01–U03, U05, U08–U10, U12 | Hm-focal V08 s025, V08.5 W9/W12, SSS s043 | Thin–moderate | **DE** | Focal access exists but is short. Her V01 voice is confined |
| 19 | Am | U01–U10 (minor) | Am-focal V03 s039, V08.5 W3 | Moderate (teacher persona; 「２８歳」 gag) | **DE** | Recurrent adult with interior, but evidence is mostly gag-framed |
| 20 | Ko (小抜) | U01, U03, U07, U10 | Ko-focal V01 s026 | Thin | **DE** | Voyeur/teacher switch is interesting but sparse |
| 21 | 田中 | U07, U09, U10 | None | Thin | **DE** | Pivotal to the Rico model. Awareness is UNRES |
| 22 | みのり | U07, U10, U12 | Adults' dinner V07 s027 (external) | Thin | **DE** | Knowledge state (bouquet; 部長さん probe) is OPEN |
| 23 | 夕子 (Yk's mother) | U06, U08, U10 | 夕子-focal SSS s083 | Thin | **NQ** | One focal scene; functional in Yk's arc |
| 24 | ナギ | U06, U08, U10 | ナギ-focal V08.5 W7 | Thin | **NQ** | One work |
| 25 | 恋川ツクシ | U09 (unnamed), U10, U12 (BW-V09: interviews Ti, BW-V09:s001:p0033–0035) | 恋川-focal V08.5 W17, BW-V08_5 | Thin–moderate (mercenary asides) | **NQ** | Mostly one collection plus one BW cameo |
| 26 | 倉田律子 | U06, U10 | None | Thin | **NQ** | Functional (track captain; café) |
| 27 | 新菜 | U07, U10 | Interior V08.5 W2 | Thin | **NQ** | Lens on Y; one work |
| 28 | 美琴 (H's sister) | U08, U10 | None | Thin | **NQ** | Background |
| 29 | 進 / 陽奈 (Km's siblings) | U03, U09, U10 | None | Thin | **NQ** | Evidence bears on Km, not on them |
| 30 | 貴司 (Ti's brother) | U04, U09 | None | Thin | **NQ** | Background |
| 31 | 橘聡 | U05, U07, U10 | None | Thin (one confession) | **NQ** | Object of others' arcs |
| 32 | Hb's / Sa's fathers; Hb's mother | U10, U12 | Hb's mother external | Thin | **NQ** | Interested ORs in an inheritance quarrel |
| 33 | N's parents | U05, U10 | None | None direct | **NQ** | Reported norms only (「できるだけ遠くに行け」, OR via N) |
| 34 | Y's parents | U01, U08, U10 | None | None direct | **NQ** | Reported. The father's venture is voiced by neighbours |
| 35 | 寺井; 西川; 道重; 韮澤; 篠栗; 利根; ごっちん/ネギちゃん; Gm (Yk's grandmother); H's mother (observes Y's lost routine, V01); V09 newcomers 沼田律子 (V09:s024:p0168), 隼人, 夏美, the grandfather, タカコ叔母さん (unidentified) | Scattered | None | Thin | **NQ** | Single-function figures |

**Roster size: 35 rows**, covering 54 individuals once grouped rows are expanded (48 before revision 1).
- QP: 11.
- DE: 11.
- NQ: 13 rows.

## 3. Full entries — QUALIFIED_PENDING

Each entry follows the D-spec dimensions. Representative passages, counterexamples, limitations, value and risks, gaps and the review trigger close each entry.

### 3.1 N — 温水和彦

**CA-CHR-N-01 Evidence base.**
- **Units:** all, U01–U12.
- **Evidence classes:** all five.
- **Interiority:** first-person narration throughout. In the third-person sections he is seen from outside: by Km (V03 s028), Gon (V03 s034), Tk (V06 s020), Sa (V08 s041) and As (V09 s024).
- **Structural caveat:** his narration is both the main evidence channel and a subject of assessment. U04 S-020 found him a *reliable reporter of others' distress* and an *unreliable interpreter of signals aimed at himself*. That finding governs everything below.

**CA-CHR-N-02 Identity and circumstances (OBS/SR).**
- Year 1 to the start of year-2 summer at 県立ツワブキ高校.
- Becomes 文芸部 部長 in V03: 「文芸部部長の温水和彦です」 (V03:s035:p0577).
- Rank mid-table to low.
- Elder brother to Kj.
- Parents both work. They want him to leave home after graduation, which he reports (OR via N): 「できるだけ遠くに行け」 (V08_5:s033:p0101). He is tentatively inclined to: 「進学して家を出ようかなって」 (V08_5:s035:p0031).

**CA-CHR-N-03 History.**
- His self-account of solitude is SR: 「いまでもボッチが悪いだなんて思っていない」 (V01:s037:p0050).
- A constructed memory of becoming お兄ちゃん is SR of a constructed memory (V05, U05 record).
- A childhood memory of self-opacity appears in V08 s022 (U09).
- Nothing before high school is independently corroborated.

**CA-CHR-N-04 Psychology.**
- **Self-image against conduct.** He presents himself as a background figure. In conduct he repeatedly takes the initiative under risk:
  - he confronts H (V01 s033);
  - he takes over the club under 結果責任: 「──悪いが小鞠、間違うのは俺だ」 (V03:s035:p0570);
  - he prepares spare clothes in V07: 「予想というより覚悟していた」 (V07:s032:p0074);
  - he pushes Sa in V09: 「ちゃんとしてこいよ」 (V09:s036:p0055).

  This divergence is the most robust trait finding (INF, multi-unit).
- **Loneliness.** Denied, then admitted.
  - V01: 「理由の分からない心細さ」 (V01:s023:p0027).
  - V05: 「寂しさを感じてないと言ったら噓になる」 (V05:s002:p1051–1053), about Kj's independence.
- **Self-audit.** Recurrent.
  - 「ただのエゴ」 (V03, U03 record).
  - 「これは卑怯な言葉だ」 (V06:s016:p0023).
  - 「わりと俺、ろくでもないことしてないか……？」 (V08:s039:p0106).
- **先送り as philosophy.** 「俺は今の自分を信じない」 (V07:s038:p0112). Maturity against avoidance is OPEN (U07 H7).

**CA-CHR-N-05 Cognition.**
- **Rule-based social modelling.** Examples: his V01 rules; the incentive design he labels 「悪だ」 (V03:s015:p0072–0076).
- **Selective acuity (OBS, multi-unit).**
  - He infers Kh's knowledge before she states it (V09:s028:p0639–0641).
  - He notes Ti's coffee dislike (V08, U09).
  - He reads Kj's staging (V05).
- **Selective obtuseness toward Y-directed signals.** INF adopted at U12 (V09:s028:p0680–0689) and continuous with U04 S-020.
- **A model error he later corrects.** 「通り雨に翼を休める鳥」 (V01:s031:p0006), falsified by the story.

**CA-CHR-N-06 Conduct.**
- **Protective interventionism, escalating into surveillance of Kj (V05).**
- **No coercion where it was available.**
  - He declines blackmail (V04:s013:p0339–0343).
  - He asks Ti to fix conditions: 「達成条件とか、期限とか決めてくれないかな」 (V04:s015:p0452).
- **Lies are habitual and mostly protective or face-saving.** He admits them himself.
  - Sk's false invitation: 「最低だな俺」 (V04:s027:p0321).
  - The muffler lie to Y (V04:s036:p0111).
  - The explicit lie to Kj: 「桜井君だよ」 (V09:s024:p0034), backed by 口裏合わせ.
  - Km detects the pattern: 「死んでる目が、キ、キラキラする」 (V05:s001:p1509–1510; OR).

**CA-CHR-N-07 Communication and Japanese voice.**
- **Split tsukkomi.** Compliant speech against retorting narration (V01:s015:p0006–0007). Others read the private channel (V01:s017:p0401–0424, Y; V01:s029:p0902–0905, Km).
- **Self-reference.**
  - 俺 by default.
  - 自分 to seniors and adults.
  - お兄ちゃん in parental imperatives to Kj.
  - Speech-stage 私→俺 shift: 「俺は、俺だけは彼女を推す」 (V08:s032:p0098–0099).
- **Register.**
  - Formal register as defence: 「思わず敬語になる俺」 (V06:s012:p0203).
  - Plain お前 at his most intimate address to Yk (V06:s020:p1057–1059).
  - The hedge っていうか at moments of sincerity (V02:s030:p0494).
- **Address.**
  - 八奈見さん is invariant in speech to Y. In narration it is 八奈見; referential 八奈見さん ×3 in V09 (U12 §7.1).
  - N→Ti: spoken 馬剃さん is unmarked; 天愛星さん is marked and teasing (V08). It is absent in speech from V08.5 onward (OBS). Ti remarks on it: 「最近下の名前で呼んでくれませんね」 (V08_5:s010:p0032).
  - Km→N moves 温水君 → 温水 → お前.

**CA-CHR-N-08 Directed relationships** (all romantic readings UNRES at corpus end).
- **N→Y.** Density of attention against the reciprocal-custodian frame. Examples:
  - 「八奈見係」 (V08_5:s039:p0101);
  - 角砂糖 「八奈見用」 (V09:s036:p0014–0015);
  - affect with no named object: 「胸が詰まって」 (V09:s028:p0475).

  Disavowals sit alongside these. U01 removed two romantic anchors as misreferenced, at V01 s035:p0125 and s033:p0072 (see §6).
- **N→Ti.**
  - A private positive appraisal: 「人間的な好意と親しみ」 (V09:s016:p0019).
  - The public 友達 formula ×2 (V08_5:s032:p0028; s044:p0412).
  - Deferral attributed to Ti, which is NP self-exculpation (V08_5:s032:p0083).
  - N's last spoken line in V09's main text, 「このままじゃいけないよな……」 (V09:s039:p0124). It is not the volume's last line: the Sa-focal coda s041 follows, and BW-V09's placement is UNRES. The referent is INF moderate.
- **N→Yk.**
  - 「俺は陸上部のお前を個人的に応援してるから」 (V06:s020:p1057).
  - 「たしかになにかの感情がある」 (V08_5:s035:p0113).
- **N→Km.** Quasi-sibling care, and a 「妹枠」 forestalling move (V03:s029:p0363–0381).
- **N→Kj.** Parental and protective, with withholding.
- **N→Sk.** An unspoken 「──もう少しだけ。」 (V09:s034:p0059).

**CA-CHR-N-09 Ordinary life.**
- Bookshop rounds 「週三」; lunch money diverted to books; stamps; 漢検 (SSS, U08).
- Cooking and sewing (V06).
- Habitual provisioning: 常備菓子 (V08_5:s010:p0322).
- Club administration, e.g. the monthly report (BW-ARTWORKS:s001:p0095).

**CA-CHR-N-10 Source-supported romantic psychology.**
- He pre-empts romance readings: 「これを恋愛フラグと思うほど初心ではない」 (V06:s012:p0185).
- His romance self-model: 「付き合うイメージが全く出来ない」 (V02:s023:p0201).
- On Ti's confession, intent and utterance split. His narrated intent was yes (V08:s038:p0012); his spoken reply was the 友達 frame (V08:s038:p0015).
- His last private theory: 「男女の間の肩書きに、どれだけの意味」 (V09:s038:p0070–0071).

Status: no object of romantic feeling is self-declared anywhere (OBS).

**CA-CHR-N-11 Capabilities and limits.**
- **Capabilities:** planning and research; mediation; writing (a first finished manuscript, V06); cooking.
- **Limits:** a slow runner; no karaoke; physical strength limited; he does not know Y's future: 「八奈見と進路の話はしたことがない」 (V09:s028:p0010).

**CA-CHR-N-12 Development.**

| Kind | Content | Located states | Tag |
|---|---|---|---|
| Trait | Protective initiative; self-deprecating narration; withholding | — | — |
| State | Loneliness; 先送り | — | — |
| Change | Taking on and owning the 部長 role | V03:s013:p0088 inward half-claim → s035:p0577 public claim → 「温水部長」 (Tk, V06) | ROLE |
| Change | From mediator to pusher | V01 s029 relief 「俺の責任じゃない。うん、助かった」 (V01:s029:p0789) → V09:s036:p0055 | DISPOSITION, moderate INF |
| Not developed | N→Ti | No answer at corpus end | UNRESOLVED |

Growth is best described as consolidation with relapses (U05 record).

**CA-CHR-N-13 Representative passages.** V01:s037:p0050; V03:s035:p0570; V05:s002:p1051; V06:s020:p1057; V08:s038:p0015; V09:s024:p0034; V09:s039:p0124.

**CA-CHR-N-14 Counterexamples to attractive generalisations.**
- **"Invisible or passive."** Countered by the initiative list in N-04.
- **"Gentle nice guy."**
  - One-upmanship and a resale scheme, rebuked 「さ、最低、だな」 (SSS:s034:p0017).
  - Leering in narration, a separate layer from protective conduct (U01).
  - An intrusive tracing proposal in BW-V08_5, which Km rejects.
- **"Respects others' self-determination."** His apology to Ti presumes her feeling: 「あ、ごめん。嫌だったよね」 (BW-ARTWORKS:s001:p0100). She re-scopes it (U11 R-001).
- **"Oblivious to everyone."** He is acute about non-self-directed signals.

**CA-CHR-N-15 Limitations and unknowns.**
- Everything about N is self-mediated. The only external views are short focal glimpses.
- Ko's view of N is not a focal glimpse: 「彼の存在が…意外と大きい」 (V03, U03) is Ko speaking to Am, inside an Am-focal passage.
- His feelings toward Y and Ti are UNRES. The referent of p0124 is UNRES.

**CA-CHR-N-16 Reconstruction value and risks.**
- **Value:** very high. The divergence between narrated and spoken channels is the core of his voice.
- **Risks:**
  - flattening the split tsukkomi into a single channel;
  - treating narration as fact about others' motives;
  - importing a romantic resolution;
  - over-reading leering as character or under-reading it as noise.

**CA-CHR-N-17 Gaps.** Pre-high-school history; post-corpus decisions about Ti and Y; the family's internal dynamics beyond Kj.

**CA-CHR-N-18 Next review trigger.**
- Any held text past V09.
- A Crew-B portrait that resolves N→Y or N→Ti.
- Adjudication of the s039:p0124 referent.

### 3.2 Y — 八奈見杏菜

**CA-CHR-Y-01 Evidence base.**
- **Units:** U01–U10 and U12. In U11 she is named in N's round only.
- **Evidence classes:** all five.
- **Interiority.** The non-N access is scattered and short:
  - V01 s018 Intermission: 「あの男の反応はどうにも気に入らない」 (V01:s018:p0007);
  - SSS 3P pieces;
  - V08.5 W2, where she privately recasts her grief as dieting (V08_5:s015:p0035);
  - V08.5 W20 (V08_5:s048:p0031).
- Most evidence is conduct and speech filtered through N.

**CA-CHR-Y-02 Identity and circumstances (OBS/SR).**
- Classmate of N; only child: 「私一人っ子だから」 (SSS:s031:p0022).
- Childhood friend of H. Her mother scripted Y–H as a pair (V01, U01).
- Money is tight, with three located instances:
  - pocket money (SR, V01);
  - she cannot afford the もなか (V08_5:s048:p0103);
  - she borrows money (V09:s020:p0935).

  Her father's ventures worry neighbours (V08_5:s030:p0005–0007, OR). Do not carry "household strain" beyond these instances (U01 caution).

**CA-CHR-Y-03 History.**
- **Yr-1 baseline (W11, antecedent).** She wakes H, eats at the 袴田 table and resolves privately that 「一歩踏み出さないと」 nothing will change (V08_5:s030:p0155; FI).
- **The V01 rejection** is co-produced (U01).
- **Retrospective self-account:** 「私は納得してるし、後悔なんてしてないから」 (V07:s026:p0302).

**CA-CHR-Y-04 Psychology.**
- **Grief as embodied.** 「身体が分かってなかったんだろーね」 (V01:s017:p0414).
- **Resolution claims against relapses.** These are temporary states, not a trait change (U02).
  - Claim: 「一学期の私じゃない」 (V02:s013:p0174).
  - Relapse: 「世界なんて滅べばいい」 (V02:s019:p0146).
- **Face management** drives several moves. The staged reverse rejection: 「私に告りなさい…私が温水君を振る」 (V04:s036:p0059–0062).
- **A standing account of having "rejected" N.** 「むしろ私が温水君を振ったほうだよね」 (V06:s018:p0089), repeated in V08 (U09).
- **Vulnerability, rarely shown.** The abandonment dream and the small light (V09:s022:p0046–0066). The dream's content is withheld (p0096–0101).

**CA-CHR-Y-05 Cognition.**
- Sharp social appraisal: 「つまりは忖度、だね」 (V01:s021:p0121–0128).
- A theory of attachment: 「自分の一番がすぐに変わるわけじゃない」 (V05:s000:p1163–1164).
- A plausible reading of Km's exhibit as 「小鞠ちゃんのラブレター」 (V03:s025:p0087).
- She over-reads the もなか (V08_5:s048:p0119), the reverse of N's bias.

**CA-CHR-Y-06 Conduct.**
- **Moral agency and loyalty.** 「私、檸檬ちゃんの友達だから彼女の味方だよ？」 (V02:s021:p0166).
- **Counsel.** 「それはいかんよ」 (V03:s035:p0346), against seeking relief through scolding.
  - In V09 she tells N 「──楽にしてあげなよ」 (V09:s020:p0532). This is her only located ethical counsel inside the trio plot. Its object is open: 小春, Sa, or both (U12 S-007; Q136, OPEN-AT-CORPUS-END).
- **The consent principle.** 「そんなん私が決めることだし！」 (V01:s035:p0022).
- **Organiser and broker** (V03, V04).
- **Positional mobility.** In V06 she moves from monitor to coach to Yk's side.
- **Feeding is reciprocal and general.** She feeds N, Sa, Ti and Km (V09, U12). N's 「はい、これお食べ」 (V09:s020:p0181) mirrors her maternal お食べ (V08).

**CA-CHR-Y-07 Communication and Japanese voice.**
- **Self-reference.** 私 by default.
- **あたし is rare.**
  - V02:s019:p0228 (emotional);
  - SSS ×2, casual or indignant (SSS:s027:p0074; s066:p0024). These weaken an "emotional slip only" reading.
  - Zero in V03, V05, V07 and V08.5.
- **Third-person self-reference:** 「八奈見ちゃん、ここにいますが」 (V08_5:s044:p0095).
- **Ironic teineigo.** The 「〜ませんが」 polite-negation retort, e.g. 「付きあってませんが！」 (V09:s028:p0663) and the joint 「「違いますが」」 with N (V09:s012:p0090). Plain polite negation such as 「太ってません。」 (SSS:s063:p0079) is a related but distinct form. It is shared with Ti (BW-V09:s001:p0056), so it is not exclusive (U12).
- **Mock-elder forms.** 「ゴメンしなさい」 (U01); 「経験者の私に任せなさい」 (V03:s035:p0366).
- **Address.**
  - Y→N: 温水君 in speech, never ぬっくん. Exception: a teasing title, 「部長さん、早く選びなよ」 (V07:s024:p0055), paired with Km's 「部長」 (p0056). It is a mock title, not a renegotiation of address (U07 D6). She did not know N's given name (V02:s021:p0079).
  - Y→Kj: 妹ちゃん→佳樹ちゃん.
  - Y→Kh: 小春ちゃん on invitation (V09:s012:p0131–0133).
- **Dialect.** 「いかん」 is OPEN (U03).

**CA-CHR-Y-08 Directed relationships.**
- **Y→N.** Most candidate romantic signals are paired with an explicit disclaimer. Not all are. Located signals without an adjacent disclaimer:
  - 「……私がいるじゃん」 (V04:s033:p0102);
  - displeasure when N lets go of her hand, 「……バーカ」 (V09:s020:p0760);
  - 「よくないよ?!」 (V09:s028:p0692), which concedes non-indifference even inside a disclaimer;
  - the famires complaint aimed at N, 「心に栄養をあげないと」 (V09:s028:p0717).

  The disclaimed pairs:
  - 「だって温水君だし」 (V01:s035:p0139), alongside 「振られ仲間」;
  - the pen 「間違えた！」 (V04:s036:p0094–0103; OPEN);
  - 「……私がいるじゃん」 (V04:s033:p0102);
  - 「私そういうんじゃないからね？」 (V06:s025:p0065);
  - the possessive outburst 「温水君は私のなんですけどっ?!」 (V09:s028:p0672), **disclaimed, not withdrawn**: 「うちらそういうんじゃないからね？」 (V09:s028:p0726).

  UNRES at corpus end (§6).
- **Reciprocal custodianship.** 「私が面倒見てあげないと」 (V08_5:s015:p0041) ↔ N's 「八奈見係」 (R-008). This is the most economical non-romantic reading.
- **Y→H.** Still loves him in V01: 「全然ふっきれてなんてない！」 (V01:s033:p0428). By V06 her appraisal of the **H–Hm couple**, answering N's question about their stability (p0096), is 「むしろ今が一番いい感じだし」 (V06:s028:p0097). Y→H closure is an INF from it; the stronger located state is p0065–0069 (Y-12).
- **Y→Hm.** Epithets in private, warmth in public, then 親友 (V03). The unwitnessed reciprocal face-work in SSS s043 counters N's scepticism.
- **Y→Ti.** Rivalry that exists without N: Ti's 「……八奈見さんの、次」 (BW-V09:s001:p0034). Y intercepts Ti's spoon (V09:s034:p0080).
- **Y→Rico.** Identification: 「一年前の私を見てるみたい」 (V07:s026:p0292).

**CA-CHR-Y-09 Ordinary life.**
- **Food is central** and local and cheap (スガキヤ, コンドーパン; SSS).
- **Cooking improves** (V01 bentos).
- **Diet claims against eating** recur across V03–V08.5.
- **Family objects.** Her father's jam packets, jelly gifts and marmalade. The marmalade reaches N's breakfast (V09:s028:p0075).
- **Peer group.** ごっちん and ネギちゃん.

**CA-CHR-Y-10 Source-supported romantic psychology.**
- **Toward H (SR):**
  - 「好きな人に可愛くないとこ見せたくないし」 (SSS:s015:p0038);
  - 「草介に告っても振られることが分かってて…」 (V07:s026:p0300).
- **Toward N:** no self-report at all. Third parties read it romantically (新菜 and Yk, OR, V08.5).

**CA-CHR-Y-11 Capabilities and limits.**
- **Capabilities:** social reading; counsel; cooking (improving); organisation.
- **Limits:** grades middling (rank 135, V04); money.

**CA-CHR-Y-12 Development.**

| Kind | Content | Located states | Tag |
|---|---|---|---|
| Trait | Food economy; face-work; loyalty | Stable V01–V09 | — |
| State | Grief over H | V01 → V06:s028:p0065–0069 (「……ま、そんなに悪くなかったよ」) | DISPOSITION / RELATIONSHIP, moderate |
| State | Toward N | 「温水君くらいだし」 (V01:s023:p0220) → custodianship (V08.5) → possessive outburst (V09) | UNRESOLVED |

**CA-CHR-Y-13 Representative passages.** V01:s017:p0414; V01:s035:p0022; V03:s035:p0346; V06:s018:p0089; V08_5:s015:p0035; V09:s028:p0672 / p0726.

**CA-CHR-Y-14 Counterexamples.**
- **"Airhead glutton."** Sharp appraisal; she ordered only cream soda when venting (V02:s019:p0169); she sacrificed her diet for Rico (V07).
- **"Pining for H forever."** V06 s028.
- **"Jealous of every girl near N."** Her sharpness over food and status matches her sharpness over N–Yk and N–Ti (U05). In V09 she kicks N four times, and only one follows praise of Ti (U12 R #16).

**CA-CHR-Y-15 Limitations.**
- Interior access is short and mostly comic-framed.
- Her intended meaning of 「私の」 is never stated (OPEN-AT-CORPUS-END #146).

**CA-CHR-Y-16 Reconstruction value and risks.**
- **Value:** very high for voice and social conduct.
- **Risks:**
  - turning the disclaimers into coyness, or the outbursts into declarations;
  - over-using あたし;
  - flattening the ironic teineigo into plain politeness.

**CA-CHR-Y-17 Gaps.** Her career plans (N does not know them); her family's internal dynamics; the dream's content.

**CA-CHR-Y-18 Next review trigger.**
- Held text past V09.
- Any adjudication of 「私の」.

### 3.3 Km — 小鞠知花

**CA-CHR-Km-01 Evidence base.**
- **Units:** U01–U10 and U12.
- **Evidence classes:** all five.
- **Interiority:**
  - V03 s028, Km-focal at dawn;
  - V08.5 W14 block: 「かつて好きだった」 Tm (V08_5:s033:p0181).
- No Km interior about N exists anywhere. Checked at V03 s028 (Km-focal, about Tk and the festival), V06 s023 (her predicate is suppressed and she is not entered) and V08.5 W14 (Km-focal, about Tm). This is D's own corpus check, not an extension of U10 R-011, which is V08.5-scoped.

**CA-CHR-Km-02 Identity and circumstances.**
- 1-A in V02 (BW-V02:s001:p0006). Later 副部長 (V04).
- **Household (OBS/SR):** eldest of three, with 進 and 陽奈; a shared 6-tatami room; she fetches her sister from nursery; parents often unreachable.
- **Money.** She has no money and buys butter rolls because they are 「安くて、楽」 (V03).
  - Principled frugality: 「安いか、否か──そ、それだけだ」 (SSS:s034:p0020).
  - 3-pack 玉子豆腐 (V08_5:s024:p0031).
  - 「私立は無理」 (V08_5:s033:p0175).

**CA-CHR-Km-03 History.**
- Confessed to Tm and was turned down: 「私のこと、ちゃんと見てくれて」 (V01:s029:p0560–0568).
- **Closure** came in one conversation: 「部長のこと、好きになってよかった」 (V03:s033:p0102).
- **Fear of losing the club (written SR):** 『私には文芸部しかないの！』 (V03:s035:p0689).

**CA-CHR-Km-04 Psychology.**
- **Dependence and trust, moving into self-directed care.** In V06: 「お前のことは──私に心配、させろ」 (V06:s020:p0414).
- **Reading of N.** 「信用してないけど、信じてる」 (V08:s024:p0037), grounded in 「一緒にいてくれるって言った、から」 (p0039). The club reading of that promise is favoured (U09).
- **Boundary-setting.** 「泣く、から……ど、どこか行って」 (V01:s029:p0914).
- **Fear of being abandoned.** 「どうせいなくなるくせに……」 (V03:s035:p0699).

**CA-CHR-Km-05 Cognition.**
- **Writing capability.** About 50k characters by dawn (V03:s023:p0144); 日間総合8位 (V02).
- **Self-diagnosis of her lie-detection** (V05, quoted in N-06).
- **Literary judgement.** The Sōseki debate (V03).

**CA-CHR-Km-06 Conduct.**
- **Initiative, against the "dependent" stereotype.**
  - She follows Tk alone (V04).
  - She corners Yk: 「わ、私に、手伝わせろ」 (V06:s023:p0586).
  - She defends Rico steadily (V07:s020:p0034–0038).
  - She mediates covertly for Yk through Ay (V08_5:s012:p0029).
- **Care for siblings.**
  - She eats nothing while feeding 陽奈 (V08).
  - She makes omurice (V08_5:s033:p0302).
- **Calibrated 死ね.** It is truncated before 陽奈 (V08). Counts: ×5 in V09; ×2 + 1 in V08.5.

**CA-CHR-Km-07 Communication and Japanese voice.**
- **Three channels (OBS, multi-unit):**
  - stammered speech;
  - fluent writing: 『いつ部がなくなるか分かんなくて』 (V03:s035:p0684); phone text unstuttered (V08_5:s024:p0015–0035);
  - blunt imperatives: 「ちゃんと部活、こい！」 (V01).
- **Unstuttered speech exists.**
  - 「イヤじゃ、ない」 to Hm (V08_5:s024:p0046), with commas but no stammer.
  - 「もう一本、いくぞ」 (V09:s039:p0108).
  - These cannot be generalised (U12 S-029).
- **Self-reference.** 私, with hiragana わたし under strain (V03; V04:s024:p0194). Whether this is a voice or an orthographic signal is UNRES.
- **Address.**
  - Km→N: 温水 / お前. 部長 as a vocative is situational and group-directed (U07; SSS s088).
  - Km→Ti: 馬剃 → 馬剃さん (V08_5:s018:p0104).
  - Km→Tm: 玉木先輩, with です/ます.
- **Gender-marked endings** appear in writing and at spoken peaks (V03).

**CA-CHR-Km-08 Directed relationships.**
- **Km→N.** Trust, care and policing of his gaze.
  - 「ぬ、温水の甲斐性なし」 (V06:s023:p0071), with the stammer kept, and 「浮気者」 (V08:s022:p0002).
  - On N, to Tm, she offers only 「女にだらしない」 (V08_5:s033:p0160) and 「副部長、だし」 (p0164).
  - A romantic reading is not established. The NP 「──前回の合宿で、小鞠の恋は終わった」 (V09:s039:p0102) does **not** name an object in V09.
  - She withholds her Tokyo intention from N (V08_5:s033:p0177, to Tm only).
- **Km→Ti.** Civility without intimacy: 「そ、それは、やめとく」 (V08_5:s018:p0132). Ti's FI reads her as a rival (D2, OPEN).
- **Km→Y.** First direct address only in V03 (V03:s035:p0044). In V09 she has a new place between Y and Hm.

**CA-CHR-Km-09 Ordinary life.**
- Library duty; ¥5,000 図書カード (V07).
- Loaches; cat baby-talk; make-up primer (SSS).
- New pyjamas and hair care (V08_5:s044:p0068).

**CA-CHR-Km-10 Romantic psychology.**
- **Toward Tm:** source-supported, through her confession, closure and FI.
- **Toward N:** nothing beyond third-party readings: Ti's FI, Tm's OR, and N's narration in V09.

**CA-CHR-Km-11 Capabilities and limits.**
- **Capabilities:** writing; logistics as 副部長, e.g. 「部室での対応が大切」 (V05).
- **Limits:** physical endurance (she collapses from 過労と寝不足, V03:s021:p0179; she faints in V08); public speaking (she freezes at the 部長会, V03).

**CA-CHR-Km-12 Development.**

| Kind | Content | Located states | Tag |
|---|---|---|---|
| Change | From critic to peer | 「好きなモノ、書くのが一番」 (V02:s017:p0008) | DISPOSITION |
| Change | From dependence to protector-initiator | V03 → V06 | DISPOSITION, INF |
| Trait | Frugality; channel split | — | — |

N presents her growth as 「一番変わったのは…こいつ」 (V09:s039:p0103; NP).

**CA-CHR-Km-13 Representative passages.** V01:s029:p0560; V03:s035:p0689; V06:s020:p0414; V08:s024:p0037; V08_5:s033:p0177; V09:s039:p0102.

**CA-CHR-Km-14 Counterexamples.**
- **"Mute and timid."** Her fluent writing, imperatives and initiative.
- **"Hostile to N."** Her care.
- **"Stutter in every line."** V08_5:s024:p0046.
- **"Still in love with Tm."** V03 closure.

**CA-CHR-Km-15 Limitations.**
- No interior about N.
- Her family is seen only from outside.
- The Tokyo plan is SR to one person only.

**CA-CHR-Km-16 Value and risks.**
- **Value:** high.
- **Risks:**
  - caricaturing the stammer;
  - over-using 死ね, which is calibrated to audience;
  - writing a Km→N romance the text never states.

**CA-CHR-Km-17 Gaps.** The object of 「小鞠の恋」 in V09; her parents; her Tokyo decision.

**CA-CHR-Km-18 Next review trigger.**
- Any text that discloses her Tokyo plan to N.
- Adjudication of the V09 s039:p0102 object.

### 3.4 Yk — 焼塩檸檬

**CA-CHR-Yk-01 Evidence base.**
- **Units:** U01–U10 and U12.
- **Interiority:**
  - V02 s033–s034, Yk-focal (unlabelled in s034);
  - V06 s023, Yk-focal at dawn;
  - V08.5 W1 coda, about Ay only;
  - V08.5 W7, after ナギ.
- **Focal withholding.** From V08.5 on, no Yk interior about N is given anywhere (U10 R-011; U12). The high ambiguity of Yk→N is engineered by focal design, not produced by balanced evidence.

**CA-CHR-Yk-02 Identity and circumstances.**
- 陸上部 sprinter, then middle distance: 県大会 100m 3位 (V04); 東海 1500m win (V08).
- Weak at study, with 補習 and 留年 threats (V04–V05).
- **Family:**
  - mother 夕子, 専業主婦, who wrote the STEP memo;
  - sister ナギ;
  - a grandmother who is an ex-professor (per Y);
  - a family of scholars and lawyers (V02).
- She lives near N (V06).

**CA-CHR-Yk-03 History.**
- Has known Ay since 小2; Ay coached her 推薦 (V02 s034).
- 「中学んときやらかしてさ」 (V03:s013:p0677).

**CA-CHR-Yk-04 Psychology.**
- **Self-restricting disposition (SR, four sources).** The clearest: 「だからあたしは──願わない」 (V06:s014:p0278).
- **Flight habit (SR).** 「テンパるとすぐ逃げ出しちゃってさ」 (V02:s030:p0590).
- **Self-management, as a counter-pattern.** She acts as lookout and returns early (V02).
- **Being singled out.** 「特別扱いされるのは──ちょっと居心地悪い」 (V04:s026:p0215–0219).
- **Wanting to stay young.** 「もうちょっとだけ──子供でいたいな」 (V08_5:s035:p0049).

**CA-CHR-Yk-05 Cognition.**
- She reads N's gaze (V01:s033:p0215).
- A coping principle: 「泣く泣かないって自分の話だし」 (V01:s029:p0088).
- On races: 「どこかで負けるために走るんだよ」 (V06:s020:p1081).

**CA-CHR-Yk-06 Conduct.**
- **Generosity.** Sushi for Km.
- **Body-unselfconscious, not teasing** (SSS s030, s036). She takes literal uptake of gossip.
- **Habitual at N's house.** Showers there, and naps in his empty bed (V08_5:s044:p0330).
- **Engineering, strong INF.** Probably engineered the Nagoya night outing with the pretext 「歯ブラシ忘れちゃってさ」 (V08_5:s033:p0409).

**CA-CHR-Yk-07 Communication and Japanese voice.**
- **Self-reference.**
  - あたし by default. All 18 あたし tokens in V08.5 and BW are hers.
  - 私 in a commanding act (V02:s027:p0154) and ×2 in V06.
- **Address.**
  - Coined ぬっくん in delirium (V01:s019:p0110).
  - Coined 八奈ちゃん (V01:s021:p0193).
  - 馬ちゃん for Ti.
  - Yk→As: チハちゃん.
- **Register.** A mock-heroine register that collapses into sincerity (V01:s029:p0625). 「そーゆーとこだなー」 (V02:s032:p0080).

**CA-CHR-Yk-08 Directed relationships.**
- **Yk→Ay.** Her interior: 「これは気付いた瞬間に終わった恋だ」 (V02:s034:p0234). Later in the past tense: 「あたしのことを──好きだった」 (V08_5:s012:p0049).
- **Yk→N.**
  - V06 SR: 「恋愛感情とかそういうのはないよ」 (V06:s023:p0617), and 「ガツガツこないから…安心して」 (p0622).
  - Her interior (FI): 「自分にすら分からない不確かな感情」 (V06:s023:p0561), object unnamed (U06 D01).
  - Her **speech** to Km (SR): 「あたしにも──分かんない。なんでぬっくんなのか」 (V06:s023:p0578). It qualifies the denial in the same scene.
  - Later oblique items:
    - 「────浮気だよ」 (V08_5:s035:p0133);
    - the hidden card;
    - 「ぬっくん、誘おっかな」 (V08_5:s046:p0054), then 「行かないけどね」;
    - 「──一緒の匂いだね」 (V09:s039:p0029).
  - Readings: teasing, veiled claim, or catalyst on Y. Status: **OPEN, lean catalyst** (U10 §9.2).
  - As's FI about her (V09:s024:p0157–0159) is As's inference.
- **Yk→Y.** Self-exclusion: 「ぬっくんには、小鞠ちゃんと八奈ちゃんがいる」 (V08_5:s035:p0118).

**CA-CHR-Yk-09 Ordinary life.**
- Runs everywhere, e.g. 10 km to 豊川.
- Sibling care runs both ways with ナギ (V08.5 W7).
- Leaves shampoo at N's.
- Gets the family food style クリームチーズ.

**CA-CHR-Yk-10 Romantic psychology.**
- Strongly source-supported for Ay (FI).
- For N: her V06 SR denial (p0617), qualified in the same scene by her spoken 「なんでぬっくんなのか」 and by the FI 「不確かな感情」 (p0561). From V08.5 on, focal access is withheld.

**CA-CHR-Yk-11 Capabilities and limits.**
- **Capability:** athletic excellence.
- **Limits:** academic weakness; avoidance under stress (SR).

**CA-CHR-Yk-12 Development.**

| Kind | Content | Located states | Tag |
|---|---|---|---|
| Change | Closure of the romance with Ay | 「少しだけ休んだら」 (V02:s034:p0273) → hair-line 「そんな未来もあったかな」 (V06:s036:p0009) → past tense (V08.5) | RELATIONSHIP |
| Change | Commitment to running | 「全力でわがままになるよ」 (V06:s036) | DISPOSITION / ROLE |

**CA-CHR-Yk-13 Representative passages.** V02:s034:p0234; V06:s014:p0278; V06:s020:p1081; V06:s023:p0617; V08_5:s035:p0118; V09:s039:p0029.

**CA-CHR-Yk-14 Counterexamples.**
- **"Carefree jock."** Her self-restriction, flight and self-management.
- **"Flirt toward N."** Literal uptake (SSS s030); 「ただのぬっくんだよ」 (SSS:s030:p0027).

**CA-CHR-Yk-15 Limitations.**
- Engineered focal withholding after V06.
- Interior access after V06 is about Ay or about herself. The only Yk interior bearing on N is V06:s023:p0561, and its object is unnamed.

**CA-CHR-Yk-16 Value and risks.**
- **Value:** high for U01–U06.
- **Risks:**
  - resolving Yk→N in either direction;
  - reading her physical ease as seduction.

**CA-CHR-Yk-17 Gaps.**
- What her mother's 「ひょっとして、君のことなのかな」 refers to (V06:s023:p0791; UNRES).
- The lipstick (V09).
- Her post-high-school path: approaches from 駅伝-strong schools (V08_5:s035:p0036).

**CA-CHR-Yk-18 Next review trigger.**
- A Yk-focal passage about N in later text.
- Adjudication of U10 §9.2.

### 3.5 Kj — 温水佳樹

**CA-CHR-Kj-01 Evidence base.**
- **Units:** U01–U10 and U12. She is absent from U11.
- **Interiority:**
  - Kj-focal V02 s022 and V06 s017;
  - V08.5 W10 and W15;
  - the W19 block.
- **External focal views** come through Gon (V03 s034; V05 grove insert; V08.5 W5).
- V05 is her volume, held on a degraded witness.

**CA-CHR-Kj-02 Identity and circumstances.**
- 中2 in V01–V06, in 桃園中's council: 庶務, then 副会長 (V05:s000:p1570).
- 中3 in V07–V09. She **intends** to sit the ツワブキ exam: 「佳樹はツワブキ高校を受験します」 (V07:s026:p0003), 「来年の春は」 (p0006). No 受験 occurs within the corpus.
- Age 15 by 13 Jun yr2 (V08_5:s038:p0009).
- Outsider standing:
  - Ti: 「初対面の集団で自然とリーダー役」 (V05, OR);
  - Gon reports a fan club.

**CA-CHR-Kj-03 History.** Rejected eight boys (OR, Gon, V04). Declined a confession (As's report, V06).

**CA-CHR-Kj-04 Psychology.**
- **Anxiety about separation (SR):**
  - 「高校に入ってから学校の話をあまりしてくれない」 (V05:s001:p1141);
  - 「ツワブキに入れても一緒にいられるのは１年だけ」 (V05:s002:p0703–0705).
- **Stated wish:** 「笑っているお兄様の隣にいるのが、佳樹の願い」 (V03:s035:p0438).
- **Joy at N's friendships**, against the "possessive only" reading:
  - 「ようやくお友達が」 (SSS:s013:p0004);
  - 「本当に嬉しかった」 (V05:s002:p0957–0958).

**CA-CHR-Kj-05 Cognition.**
- Strategic counsel that never imposes: 「彼女にどうあって欲しいと願っているのですか？」 (V03:s035:p0443).
- Grades the girls around N: Y as progress-managed; Km as 「猛烈な追い込み」; Ti as 「解釈違い」 (V03 s034).
- Kitchen principle: 「高い材料をそろえて見栄を張っても」 (V08_5:s044:p0108).

**CA-CHR-Kj-06 Conduct.**
- **Covert operations, recurrent:**
  - she replies to Y's LINE as N (V03);
  - she edits the calendar and uploads photos (V05);
  - she infiltrates 1-F and scouts the venue in disguise (V07);
  - she colludes with As against 恋川 (V08.5 W17).
- **Deception, confessed:** 「お兄様に、このまま誤解していてもらおうと」 (V05:s002:p0945–0946).
- **Domestic labour.** She carries a large share of meals (INF). She drains and refills the bath before N's turn (V08_5:s044:p0250–0253).

**CA-CHR-Kj-07 Communication and Japanese voice.**
- **Self-reference.** 佳樹 always. 私 once, in BW-V03. 私 / 兄さん in her fiction.
- **Register:**
  - お兄様, with desu-masu to N even at emotional peaks;
  - plain speech with Gon and 橘;
  - じゃん in quarrels: 「言えるわけないじゃん！　佳樹、妹だよ?!」 (V05:s002:p0719);
  - plain speech at distress peaks (V02 s022).
- **Lexicon.** ですわ; 「えっちぃ」. The focal narration adopts her lexicon: 勢力図, 採点ノート.
- **Asymmetric register with Rico.** Kj keeps keigo; Rico speaks plain.

**CA-CHR-Kj-08 Directed relationships.**
- **Kj→N: UNRES by design.**
  - Scene-level argument tilts toward a romantic-type attachment.
  - Her self-description stays within sibling and separation terms. She never applies 恋 or 異性 to N herself.
  - The V05 grove: 「お兄様が好きな人は──」 … 「──男の人なんだもん！」 (V05:s002:p0733–0735; split across two turns).
  - Jokes: 「お兄様と結婚式挙げたいです」 (V07:s024:p0404); binding talk framed as a joke (SSS:s072:p0022–0032).
  - The V09 line 「お兄様に恋をするんです！」 is a **prediction about Kh** (V09:s028:p0071–0075). It is a misattribution trap.
- **Kj→the girls: curation and gatekeeping.**
  - She endorses Yk, Km and Y as partners.
  - She opposes Rico specifically (V07 s041). Her FI: 「この女を野放しに」 (V08_5:s038:p0008).
- **Kj↔Gon.** Quarrel and repair (V05).

**CA-CHR-Kj-09 Ordinary life.**
- Ginger-honey drink (V09:s014:p0167–0185).
- Lap-sitting; the お兄様バッテリー.
- A password-locked shared calendar.
- Bath ban since entering middle school (V08_5:s044:p0217).

**CA-CHR-Kj-10 Romantic psychology.** No self-applied romantic statement exists. Do not supply one.

**CA-CHR-Kj-11 Capabilities and limits.**
- **Capabilities:** academically strong (per Gon); leadership; logistics; deception.
- **Limits:** 「走るのは少し苦手」 (V05, Gon-focal).

**CA-CHR-Kj-12 Development.**
- **Change toward accepting N's independence.** 「佳樹はお兄様の意思を尊重します」 (V06:s026:p0023, Gon-focal), immediately followed by 「次は──」, so the acceptance is partial. With the reframe that ツワブキ is her own wish (V07:s026:p0003–0013), this is tagged DISPOSITION, moderate.
- **Change shown through Gon's FI.** 「バレンタインデーのころのままじゃない」 (V08_5:s027:p0078).
- **Trait:** surveillance; this is not resolved.

**CA-CHR-Kj-13 Representative passages.** V03:s035:p0438; V05:s002:p0719; V05:s002:p0945; V07:s026:p0003; V08_5:s038:p0008; V09:s028:p0071.

**CA-CHR-Kj-14 Counterexamples.**
- **"Clingy obstacle."** She celebrates N's friendships, never imposes counsel, and promotes his dating (V04).
- **"Kj declares love in V09."** That line is about Kh.

**CA-CHR-Kj-15 Limitations.**
- V05 is degraded.
- The night bed incident is N's account, now corroborated (U10 §9.1). Its comic frame weighs against extracting motive from it.

**CA-CHR-Kj-16 Value and risks.**
- **Value:** high.
- **Risks:**
  - the brocon caricature;
  - resolving Kj→N;
  - confusing her keigo to N with keigo to everyone.

**CA-CHR-Kj-17 Gaps.** Her exam result; any Kj interior about N that is not filtered through comedy.

**CA-CHR-Kj-18 Next review trigger.** Text placing Kj at ツワブキ.

### 3.6 Ti — 馬剃天愛星

**CA-CHR-Ti-01 Evidence base.**
- **Units:** U03–U12.
- **Interiority:**
  - Ti-focal V04 s030 at home;
  - SSS #19, #25 and #39;
  - V08.5 W4.
- **No Ti interior at the decisive N-directed moments** of V08, BW-ARTWORKS or V09. Her romantic agency is known through self-report and conduct.

**CA-CHR-Ti-02 Identity and circumstances.**
- 2-F; 田中's homeroom (V07).
- 生徒会 member, then 会長 after the V08 election.
- 16, 163cm (BW-V08_5).
- From a 「普通のサラリーマン家庭」 (V04:s019:p0391–0395), above a closed badge shop; brother 貴司.
- Her given name is spelled てぃあら in the non-ruby witnesses (U12 §7.2).

**CA-CHR-Ti-03 History.**
- Low grades and private struggle: 期末 202/228; she keeps every test.
- 「間違っているのは、問題集ではなく私でした」 (V04:s019:p0437–0440).
- Per Sa, she defended an ostracised former bully (V08; OR).

**CA-CHR-Ti-04 Psychology.**
- **Fairness and rule ethic**, citing 第3章第4条第3項 (V03).
- **Self-correction under evidence** (V04).
- **Romantic agency:**
  - 「温水さん、好きです」 (V08:s036:p0515);
  - 「もちろん恋愛的な意味です」 (V08:s038:p0004);
  - jealousy SR: 「……少し妬いちゃいました」 (V09:s016:p0056).

**CA-CHR-Ti-05 Cognition.**
- Theories of N: the 「結婚サギ師」 theory (V04:s023:p0031).
- She infers that Sk backed N (V04).
- Idealist doctrine: 「問題は気持ちです」 (BW-ARTWORKS:s001:p0039).

**CA-CHR-Ti-06 Conduct.**
- **Pursuit in the election:**
  - 「あなたが欲しいんですっ！」 (V08:s011:p0068);
  - 「私だけを推してくれませんか」 (V08:s028:p0286);
  - an admitted 色仕掛け (V08:s028:p0244).
- **Grades disclosed on stage:** 「赤点を回避するのでやっと」 (V08:s032:p0222).
- **Repair:** her apology to Km for the 部長会 (V08_5:s018:p0095–0102).
- **Escalation in V09:** the yukata; one spoon gesture; the throat-sweet pretext.

**CA-CHR-Ti-07 Communication and Japanese voice.**
- **Register.** Rigid です/ます to all. Plain only at home or in shock (V04 s030).
- **Openers.** あら at moments of leverage (V08; V09:s014:p0091).
- **Typographic emotion.** Stutter, dashes and 「?!」, e.g. 「しゃ、写真をっ、ぬっ、温水さんに──っ！」 (BW-ARTWORKS:s001:p0025).
- **Mock-polite negation.** 「はみだしませんがっ?!」 (BW-V09:s001:p0056).
- **Ti→N address:** あなた → 部長さん → 温水さん (V03–V04); あなた again for leverage (V08).
- **Self-reference:** 私.
- **The given-name rule.** It runs rule → play → privilege:
  - 「人前で」 (V08:s034:p0004, addressed to Sk);
  - 「温水さんなら構いませんよ」 (V08:s039:p0207);
  - in V08.5 she teases N for not using it (V08_5:s010:p0032).

**CA-CHR-Ti-08 Directed relationships.**
- **Ti→N.** Declared (V08); escalating private SR (V09:s016:p0066, 「温水さんと会いたかったんです」).
  - Her closing request in BW-ARTWORKS, 「二人の時だけでお願いします」 (BW-ARTWORKS:s001:p0102), re-scopes from act to audience. Motive UNRES. Ranking: privilege ≥ teasing > boundary.
- **Ti→Y.** Status rivalry without N (BW-V09:s001:p0034).
- **Ti→Km.** An apology. Her FI 「同じ人を見つめている」 (V08_5:s018:p0129) is her inference.
- **Ti→Hb.** Admiration: 「あふれるオーラ」 (BW-ARTWORKS:s001:p0020).
- **Ti→Sk.** Boundary-setting mixed with tolerance.

**CA-CHR-Ti-09 Ordinary life.**
- A ガラケー.
- Coffee adopted: 「温水さんが好きなら」 (V08:s028:p0295).
- Hidden BL; nosebleeds.
- A cram-school consultation weighed against family cost.
- Council errands, e.g. flyers (V08.5 W4).

**CA-CHR-Ti-10 Romantic psychology.** The only character with a self-declared romantic interest in N:
- confession plus 「まずは友達から始めませんか？」 (V08:s038:p0038);
- 「早いうちに、私を好きになったほうがいいですよ？」 (V08:s038:p0059);
- jealousy cues (V08:s036:p0475; V09).

**CA-CHR-Ti-11 Capabilities and limits.**
- **Capabilities:** organisation; public speaking; moral courage.
- **Limits:** academic difficulty.

**CA-CHR-Ti-12 Development.**

| Kind | Content | Located states | Tag |
|---|---|---|---|
| Change | Toward N: from adversary to self-declared suitor. Onset of romantic interest UNRES (U09 §6) | Earlier V04 states: a scrupulous denial of wanting to be approached without calculation (U04); a blush at N's spontaneous praise of the muffler, 「耳まで顔を真っ赤に」 (V04:s033:p0332), immediately reframed 「あくまでお礼ですので！」 (V04:s033:p0333) → V08 declaration (V08:s036:p0515). Excluded as an earlier romantic state: 「あなたくらいの方が、私にはちょうどいいのかなって」 (V04:s013:p0552), which answers her question about N's grades (p0550) and is glossed at once as a request for consultation, 「また相談に乗ってくださいということです」 (V04:s013:p0555) (U04 R-V23) | RELATIONSHIP (endpoint OBS; onset UNRES) |
| Change | From council member to 会長 | V08 election | ROLE |
| Open | Whether the post-V08 "teasing" persona is performance or change | — | UNRES; OPEN U09 |

**CA-CHR-Ti-13 Representative passages.** V04:s019:p0437; V08:s036:p0515; V08:s039:p0207; BW-ARTWORKS:s001:p0102; V09:s016:p0056.

**CA-CHR-Ti-14 Counterexamples.**
- **"チョロい."** This is N's narration (V05; NP). She infers strategy and keeps score publicly.
- **"Rigid rule-follower."** Her self-correction, and the play with her own rule.

**CA-CHR-Ti-15 Limitations.**
- No interior at the decisive moments.
- Her reaction to the seniors' use of her given name is not shown (OPEN #130).

**CA-CHR-Ti-16 Value and risks.**
- **Value:** high.
- **Risks:**
  - turning the given-name pattern into a fixed coquetry;
  - ignoring her academic vulnerability;
  - letting the title of BW-ARTWORKS (paratext) speak for her.

**CA-CHR-Ti-17 Gaps.** N's answer; her family beyond the shop and her brother.

**CA-CHR-Ti-18 Next review trigger.** Any text containing N's answer.

### 3.7 Rico — 白玉リコ (QP, narrow scope)

**CA-CHR-Rico-01 Evidence base.**
- **Units:** U07 (her volume), U09, U10 (W8, W15, W19, BW-V08_5) and U12.
- **Interiority: none recorded.** U10 §3.3 finds no Rico FI in V08.5. For V07, U07 records only external marking: V07 s023, 「表情をいつもの笑顔に切りかえる」, and the BW-V07 non-N narration's 「無邪気を装い」. No corpus-wide sweep was run, so the claim is scoped to what the unit records checked. Her inner life is known through extended self-report: tearful in V07, and strategic to chosen audiences later.
- **Why qualify.** The qualification rests on SR density, voice range and one located trajectory. It is narrower than the others: suitable for a portrait of her V07–V09 conduct and voice, and weaker for any operational model of her inner states.

**CA-CHR-Rico-02 Identity and circumstances.**
- First year. Her class is a continuity variant:
  - her own statements say 1-E (V07:s012:p0209; V08:s036:p0120);
  - headings, other speakers, and N's narration in V07 and V09 say 1-F;
  - N's narration in V08 says 1-E: 「１‐Ｅの応援がよく見える位置」 (V08:s036:p0205), corroborated at p0207. So the narration is split, not uniform;
  - UNRES. Do not harmonise.
- Sister みのり is ten years older: 「自分にはママが二人いるって思いこんでいた」 (V07:s018:p0051). Parents dead.
- Grandfather → 時代小説.
- Savings: 「１００万円はあります」 (V07).
- 書記 on the council from V08.

**CA-CHR-Rico-03 History.**
- Isolation and suspension; Ko calls her 「すっごくシスコン」 (V07, OR).
- Concealed love for 田中 since early childhood: 「物心ついてから１０年以上、隠してきた」 (V07:s034:p0052).

**CA-CHR-Rico-04 Psychology.**
- **Habitual performance layered over sincere attachments** (U07 best description).
- **Pre-empting her reputation:** 「あざとい女だって言われちゃいますね」 (V07:s022:p0003).
- **Fatigue with the good-child role:** 「いい子の私でいるのは──少しだけ疲れます」 (V08_5:s023:p0245).

**CA-CHR-Rico-05 Cognition.**
- **Strategic theory of secrets:** 「秘密は握ったままのほうが、主導権を握れます」 (V08_5:s023:p0263).
- **Five-plan contingency design** (V07).

**CA-CHR-Rico-06 Conduct.**
- Risk-tolerant planning: a lock tool, 松竹梅 envelopes, a forged photographer card.
- She bears costs herself (+2kg; a wig).
- In V07 she offers a kiss and N declines (V07:s038:p0007). Her turn of phrase there: 「意気地なし、ですね」 (V07:s038:p0020).

**CA-CHR-Rico-07 Communication and Japanese voice.**
- **Address to N.** 部長さん is invariant. 和彦さん occurs only inside the fake-boyfriend role, and the switch is announced (V09:s016:p0089–0091).
- **Address to 田中** moves お兄ちゃん → 田中先生 → お義兄さん. There is no vocative.
- **Collapse register.** わたし, ～だもん, and 「大嫌い……嫌い……キライ」 (V07:s018:p0148–0162).
- **Register with Kj.** Plain to Kj; Kj keeps keigo.

**CA-CHR-Rico-08 Directed relationships.**
- **Rico→田中.** Concealed persistence within an accepted kin role. Best fit H1 (U07): 「……待ちますよ、私」 (V07:s034:p0050).
- **Rico→N.** Performance and control. The "opportunistic interest" reading is OPEN.
  - 「お兄ちゃんになってくれたら」 (V07:s039:p0174).
  - 「お嫁さんになりたいな」, said to Kj (V08.5 W19).
  - Two items point at least as plausibly to 田中 or her family: the 「いい子」 fatigue and 「おじいちゃんっ子」 (U10 §9.5).
- **Rico↔Kj.** Sister-slot rivalry under courtesy. The contact-exchange contradiction is OPEN (U10 §9.9).
- **Rico→Y.** 「八奈見先輩と私、似てるのかな」 (V07:s023:p0014).

**CA-CHR-Rico-09 Ordinary life.**
- Imported flour and エシレ butter (V08.5 W15), against Kj's thrift.
- Sunday visits to 田中's home (W8).

**CA-CHR-Rico-10 Romantic psychology.** Strongly source-supported toward 田中, through her tearful SR in V07. Toward N it is undetermined.

**CA-CHR-Rico-11 Capabilities and limits.** Planning, funding and acting. Her limit is self-exposure under strain.

**CA-CHR-Rico-12 Development.**
- The sequence 「……無理なのも分かってますし」 (V07:s020:p0209) → 「ひとつ叶えれば、もうひとつ叶えたくなって」 (V07:s034:p0016) → 「二人の幸せを壊す気はないんです」 (V07:s034:p0041) → acceptance with concealment.
- Tag: DISPOSITION / RELATIONSHIP, within V07.
- Later units show continuity, not change.

**CA-CHR-Rico-13 Representative passages.** V07:s018:p0110; V07:s034:p0052; V08_5:s023:p0245; V08_5:s023:p0263; V09:s016:p0089.

**CA-CHR-Rico-14 Counterexamples.**
- **"Purely calculating."** N's 「この女はすべて計算づくなのだ」 (V07:s039:p0140) is face-saving NP, contradicted by her tearful SR.
- **"Rico pursues N."** The evidence points equally toward 田中 and her family.

**CA-CHR-Rico-15 Limitations.**
- No FI.
- One volume of depth.
- The class variant.

**CA-CHR-Rico-16 Value and risks.**
- **Value:** good for voice and conduct.
- **Risk:** converting performance into feeling, or feeling into performance.

**CA-CHR-Rico-17 Gaps.**
- Her interior after V07.
- 田中's and みのり's knowledge (U07 H3, H9).

**CA-CHR-Rico-18 Next review trigger.** Any Rico-focal passage; adjudication of her class.

### 3.8 Sk — 志喜屋夢子 (QP, fragile)

**CA-CHR-Sk-01 Evidence base.**
- **Units:** U01 and U03–U12.
- **Interiority:**
  - V01 s032, Sk-focal, observing Kj;
  - V04 s027, which is Tk-focal but carries Sk's longest SR;
  - V08 s035, an Hb/Sk passage.
- **No Sk FI** in V08.5 or V09 (U10 §3.3).
- **Why "fragile":** the qualification rests on one volume of SR (V04), conduct across many units and a highly stable voice. A Crew-B challenge on interior thinness would be reasonable.

**CA-CHR-Sk-02 Identity and circumstances.**
- Third year; a council senior who has retired by BW-ARTWORKS (BW-ARTWORKS:s001:p0010).
- Family wealth is described as 実家太い (V04, U04 record; no locator verified). The family runs a 園芸店 (V08_5:s025:p0038).

**CA-CHR-Sk-03 History.** A rupture with Tk over council matters (OR, Ti; V04). Tk's V06 focal passage frames the rupture as 「男女関係」 (V06:s020:p0848).

**CA-CHR-Sk-04 Psychology.**
- **SR of affective opacity:** 「楽しいとか…良く分かんなくて」 (V04:s027:p0113, via Tk-focal).
- **N contradicts it:** 「先輩って、結構よく笑ってませんか？」 (V04:s029:p0015).
- **Imitation as method, HYP:** 「古都さんに……なりたかったの」 (V04:s027:p0095).
- **Independence practice:** 「少しずつ」 (V08).

**CA-CHR-Sk-05 Cognition.** Observant, e.g. of Kj (V01 s032). Accurate social steering, e.g. worrying about Ti's friendships (V04:s013:p0141).

**CA-CHR-Sk-06 Conduct.**
- Tutors Km; rescues self-introductions (V03).
- Takes over the podium in V08, revealing that Sa recommended Ti.
- A rescue embrace (V08).

**CA-CHR-Sk-07 Communication and Japanese voice.**
- **Ellipsis in every line.** This holds in third-person scenes too, so it is not a narratorial filter (U04): 「おうち……帰る……」 (V04).
- **Address shifts by function:** 少年 / 温水君 / 部長さん (V04).
- **To Ti:** 天愛星ちゃん.

**CA-CHR-Sk-08 Directed relationships.**
- **Sk→Tk.** Desire and identification both. Kiss (V04:s027:p0158).
- **Sk→Ti.** Protective affection, 補給 (BW-ARTWORKS:s001:p0021).
- **Sk→N.** 「君の手……あったかい……」 (SSS:s077:p0045). 「私……誘われて……ない……」 (V09:s034:p0042). UNRES.

**CA-CHR-Sk-09 Ordinary life.** Night buses and bicycle practice (V08); roses in the 中庭 (SSS); flower shopping with N (V08.5).

**CA-CHR-Sk-10 Romantic psychology.** Source-supported only as Tk-directed SR mediated by Tk's focal narration.

**CA-CHR-Sk-11 Capabilities and limits.** Tutoring and steering. Her limit is self-reported dependence: 「まだ子供」 (V08).

**CA-CHR-Sk-12 Development.**
- Toward independence: 「少しずつ」 (V08), then buses and cycling.
- Tag: DISPOSITION, low–moderate. The earlier state is V04's dependence comedy.

**CA-CHR-Sk-13 Representative passages.** V04:s027:p0095; V04:s027:p0113; V04:s029:p0015; V09:s034:p0042.

**CA-CHR-Sk-14 Counterexamples.** **"Emotionless doll."** Her laughter (N), her desire and her protective care.

**CA-CHR-Sk-15 Limitations.**
- Interior known only through other focalisers.
- The 「間違えた」 of V04 s033:p0135 has four readings (OPEN).

**CA-CHR-Sk-16 Value and risks.**
- **Value:** moderate.
- **Risk:** turning the ellipsis into the whole character.

**CA-CHR-Sk-17 Gaps.** Her post-graduation plans; any FI.

**CA-CHR-Sk-18 Next review trigger.** Any Sk-focal passage. Crew-B disagreement on qualification.

### 3.9 Tk — 月之木古都 (QP, narrow scope)

**CA-CHR-Tk-01 Evidence base.**
- **Units:** U01–U06, U08–U10.
- **Interiority:** three Tk-focal passages, which is unusual for a supporting character.
  - V03 s037, FID: she enrolled N in April.
  - V04 s027: the Eve with Sk.
  - V06 s020 and s021: the 寺井 favour and her remorse.
- After graduation (V06) the evidence thins to cameos: the Nagoya flat in V08.5 W14, and BW-V08's 応援演説.
- The qualification covers her club-senior years.

**CA-CHR-Tk-02 Identity and circumstances.**
- Third year; then 名愛学院 経営学科 after five failures (V06).
- Ex-council 副会長.
- 「酒蔵の一人娘」 (OR, Tm; V04). The 娘婿 dilemma is shown in V08.5 W14.

**CA-CHR-Tk-03 History.** Left the council after a 仲違い with Sk (OR, Ti). Her own focal account: 「男女関係」 (V06:s020:p0848).

**CA-CHR-Tk-04 Psychology.**
- **Repeated self-indictment (SR):**
  - 「余裕ぶったクソ女」 (V03:s029:p0633);
  - 「正解を決めつけて」 (V03:s037:p0014).
- **Restraint decisions:** 「これ以上はいけない」 (V04:s027:p0104).
- **Vulnerability:** 「守ってあげたくなる女の子が好きなのかな」 (V01:s029:p0738–0741).

**CA-CHR-Tk-05 Cognition.**
- Engineers situations; mentors.
- 「解決を急ぐのは君の悪い癖」 (V02:s030:p0222).

**CA-CHR-Tk-06 Conduct.** Covert care:
- asks Y to look after Km;
- drives the truck: 「見つかったら停学よ」 (V03);
- does the 寺井 favour (V06).

**CA-CHR-Tk-07 Communication and Japanese voice.**
- お姉さん persona; 「あなたの先輩」.
- Mikawa-flavoured forms: 「抱かんでいいし」 (V04).
- Address: 温水君, later 「温水部長」 (V06).

**CA-CHR-Tk-08 Directed relationships.**
- **Tk↔Tm.** A couple through challenge (V01:s029:p0824–0825).
- **Tk→Sk.** Remorse and boundary. To Sk: 「……いけず」 (V06 s021).
- **Tk→N.** Mentor: 「温水君を選ぶとは、いい趣味してるじゃない」 (V06:s020:p0842).

**CA-CHR-Tk-09 Ordinary life.** Low rank (222); 補習 and 留年 risk; five university exams.

**CA-CHR-Tk-10 Romantic psychology.** Source-supported (Tm), with Sk complicating it through her focal V04 and V06 passages.

**CA-CHR-Tk-11 Capabilities and limits.** Strong social engineering. Academically weak.

**CA-CHR-Tk-12 Development.**
- From the V03 self-indictments to her V06 resolve: 「決めるのも、責任とるのも自分なんだから」 (V06:s020:p0855).
- Tag: DISPOSITION, low.

**CA-CHR-Tk-13 Representative passages.** V01:s029:p0738; V03:s029:p0633; V04:s027:p0104; V06:s020:p0855.

**CA-CHR-Tk-14 Counterexamples.** **"Composed elder."** Her self-indictments and her failures.

**CA-CHR-Tk-15 Limitations.** Post-V06 evidence is thin. Her SR is not fact: self-blame is not culpability.

**CA-CHR-Tk-16 Value and risks.**
- **Value:** moderate.
- **Risk:** freezing her as a comic fujoshi.

**CA-CHR-Tk-17 Gaps.** Her university life; the 酒蔵 succession.

**CA-CHR-Tk-18 Next review trigger.** Any further Tk-focal text.

### 3.10 Hb — 放虎原ひばり

**CA-CHR-Hb-01 Evidence base.**
- **Units:** U03–U12.
- **Interiority:**
  - V08 s035, Hb/Sk: 「とうの昔にすんだ話だ」 (V08:s035:p0029);
  - V08.5 W18, a whole Hb-focal work;
  - V09: her SR, her FI 「心細さに弘人を求め、その気持ちを利用した」 (V09:s036:p0103), and Sa-focal views.

**CA-CHR-Hb-02 Identity and circumstances.**
- 生徒会長, then retired.
- Sa's cousin.
- A farm family with dense obligations: a 法事, 夏祭り planning, an uncle who reports her movements (V08.5 W18).
- A 婿 plan for her is reported in the inheritance quarrel (V09:s036:p0084; OR).
- Leaving Toyohashi after graduation (V09:s016:p0342).

**CA-CHR-Hb-03 History (V09 3P).**
- Childhood meetings in a hut with Sa.
- The rainy night (V09 s034). UNRES and unranked.
- The fathers' quarrel.

**CA-CHR-Hb-04 Psychology.**
- **The persona is shown as demanded of her:** 「放虎原ひばりであることを求められてきた」 (V09:s034:p0280; Sa-focal).
- **Self-blame.** Her FI as above.
- **Withdrawal:** 「小春が来て、私が家にいるのはよろしくないな」 (V08_5:s041:p0017).

**CA-CHR-Hb-05 Cognition.**
- Misreads N: 「君は──恋をしているのだろう？」 (V04:s026:p0094).
- Misreads the Sk–Ti pairing (SSS).
- **Counterpoint:** she has foreknowledge in V09, which N notices.

**CA-CHR-Hb-06 Conduct.**
- **Patronage:** 「手続きの有無は些事にすぎない」 (V03:s035:p0583).
- **Arranges the fireworks** (V09).
- **Pays a 迷惑料** (V09:s030:p0063).

**CA-CHR-Hb-07 Communication and Japanese voice.**
- **Archaic-formal register:**
  - 我々;
  - 「うむ、それがいい」 (BW-ARTWORKS:s001:p0032);
  - archaic self-talk alone: 「過去を懐かしむ歳でもなかろうに」 (V08_5:s043:p0013).
- **Plain to her mother:** 「母さんこそどうしたの」 (V08_5:s043:p0023).
- **Collapse in V09:** 「明日の朝まで──私をひば姉と呼ばないで」 (V09:s038:p0027).
- **Address:** Hb→Ti 天愛星君 (continued); Hb→Sk 志喜屋.

**CA-CHR-Hb-08 Directed relationships.**
- **Hb↔Sa.** Explicit both ways:
  - her SR 「弘人のことが好きって言えなかった」 (V09:s036:p0251);
  - deferred: 「その時まで、預かってくれないか」 (V09:s038:p0023).
- **Hb→Kh.** Admiration and failed resignation (V09:s038:p0001–0004). The romantic reading is weak but not excluded.
- **Hb→N.** Mentor-collegial; she secretly paced N's run (V06).

**CA-CHR-Hb-09 Ordinary life.**
- Okra and cucumbers.
- Cooking lessons while disputing 「女の子だから」 (V08_5:s043:p0030–0031).
- A pan fire while teaching Kj (V09:s016:p0265–0279).

**CA-CHR-Hb-10 Romantic psychology.**
- Strongly source-supported toward Sa in V09.
- The V08 「とうの昔にすんだ話」 and the V08.5 「かつての想い」 lean Sa: INF strong, not closed (U12 row 26; Q104).
- Her V07 「かなわぬ恋」 (V07:s024:p0423) has an unnamed object (U07). Linking it to Sa is **D's own INF, moderate**; no unit record makes that link.

**CA-CHR-Hb-11 Capabilities and limits.** Leadership and 陸上 background. Clumsy with tea; gets lost.

**CA-CHR-Hb-12 Development.**
- 「その先も戻ってこない」 (V09:s016:p0342) is revised to 「いつかは笑って戻ってこれる日が」 (V09:s038:p0021).
- Tag: DISPOSITION / RELATIONSHIP, located within V09.

**CA-CHR-Hb-13 Representative passages.** V08_5:s041:p0017; V08_5:s043:p0013; V09:s034:p0280; V09:s036:p0251; V09:s038:p0021.

**CA-CHR-Hb-14 Counterexamples.** **"Imperious and invulnerable."** Her V08.5 and V09 interior.

**CA-CHR-Hb-15 Limitations.** The rainy night (V09 s034) is UNRES, and the present night is cut at ◇.
- Neither (a) sexual contact nor (b) non-sexual comfort and staying out late is ranked (U12 §9.2).
- The scene's wording is suggestive: the shirt given, the underwear seen, the embrace, and 「未知への怖れ」 (V09:s034:p0205).
- The act is withheld at 「ゆっくりと手を重ねた」 (V09:s034:p0207).
- The only accounts of it are the fathers' interested and opposed ORs.

**CA-CHR-Hb-16 Value and risks.**
- **Value:** high for the register model.
- **Risk:** taking the persona as the whole person.

**CA-CHR-Hb-17 Gaps.** Her post-graduation life; the referent of 「アネモネ」.

**CA-CHR-Hb-18 Next review trigger.** Text after her departure.

### 3.11 Sa — 桜井弘人 (QP, narrow scope)

**CA-CHR-Sa-01 Evidence base.**
- **Units:** U04–U07, U09, U10 and U12.
- **Interiority:**
  - V08 s019 and s041, Sa-focal;
  - V09 trio sections;
  - the V09 s041 coda FI.
- Before V08 the evidence is thin and external.

**CA-CHR-Sa-02 Identity and circumstances.**
- First year in V04; treasurer, then 副会長.
- Hb's cousin.
- Girlfriend Kh since elementary school (V08_5:s032:p0054–0065), until the breakup in V09.

**CA-CHR-Sa-03 History.** The origin with Kh (corrected, U12 §9.4):
- a public declaration with a false alibi;
- an unagreed pretence;
- a private agreement in spring of 中1.

**CA-CHR-Sa-04 Psychology.**
- 「自分でも、こんなにあきらめが悪いなんて」 (V08:s022:p0065).
- 「付きあうって、いいことばかりじゃない」 (V08_5:s032:p0075).
- 「始まりがウソだって、本当になればそれでいい」 (V09:s041:p0047).

**CA-CHR-Sa-05 Cognition.**
- Detects the ruse by timing (V09:s020:p0795–0801), using the "question = confirmation" device he shares with the child Kh (V09:s034:p0348–0349; U12 S-014). This is formal evidence that they are paired as detectors.
- Gathers researched leverage on 韮澤 (V09:s028:p0199–0240).

**CA-CHR-Sa-06 Conduct.**
- Engineers the お好み焼き ambush.
- Chooses tact (V08 s041).
- Brings food for N: 大根の煮物 (V09:s016:p0238).

**CA-CHR-Sa-07 Communication and Japanese voice.**
- 僕.
- ひば姉 ⇄ ひばり, with Sa initiating the shift: 「話すのはひばりが初めてだよ」 (V09:s036:p0227).
- 「人前が苦手」 (V04).
- To Sk and Ti: 夢子さん and 馬剃ちゃん in V05, unexplained.

**CA-CHR-Sa-08 Directed relationships.**
- **Sa→Hb.** Declared in NP: 「──ずっと好きだった、ひばり。」 (V09:s038:p0031). That it was spoken is INF strong.
- **Sa→Kh.** Sincere and compromised. Ended: 「……追わないよ」 (V09:s036:p0025).
- **Sa→N.** Cordial; N's label of him is NP.

**CA-CHR-Sa-09 Ordinary life.**
- Makes Hb's bento daily (V07:s024:p0011).
- Nightly calls.
- Dreams of returning to Toyohashi (V09:s036:p0229–0235).

**CA-CHR-Sa-10 Romantic psychology.** Source-supported in V09, both ways.

**CA-CHR-Sa-11 Capabilities and limits.** Strategy and research. Shy in public.

**CA-CHR-Sa-12 Development.** The V09 arc ends unresolved for Hb: 「……これでいいんだよね、ひば姉」 (V09:s041:p0048), unheard.

**CA-CHR-Sa-13 Representative passages.** V08:s022:p0065; V09:s020:p0795; V09:s036:p0227; V09:s038:p0031; V09:s041:p0047.

**CA-CHR-Sa-14 Counterexamples.** **"Passive bystander."** His detection, leverage and ambush.

**CA-CHR-Sa-15 Limitations.** Depth is concentrated in V09. His V04–V07 evidence is functional.

**CA-CHR-Sa-16 Value and risks.**
- **Value:** moderate–high for V09.
- **Risk:** reading the V09 arc back into V04–V07.

**CA-CHR-Sa-17 Gaps.** Life after Hb leaves.

**CA-CHR-Sa-18 Next review trigger.** Any post-V09 text.

## 4. Compact entries — DEFERRED_EVIDENCE

Each entry gives:
- **exists:** what the evidence is;
- **missing:** what it lacks;
- **would change:** what would move the disposition.

**CA-CHR-Kh-01 — 水島小春 (Kh).**
- **Exists.** A full arc in V09:
  - the 既成事実 request (V09:s012:p0152);
  - running away to N's house;
  - domestic labour: she notices the missing sock and brings her family's dish, 「うちでは定番」 (V09:s028:p0272);
  - self-punishment in her own word, 「罰」 (V09:s028:p0769);
  - the breakup: 「別れよう！」 (V09:s034:p0381), with ヒロくん→弘人 marking seriousness;
  - child focal passages showing early agency: the 小6 report to Sa's father, and a false alibi (V09:s036:p0113–0117; false, INF strong);
  - she concedes 偽物 (V09:s041:p0026).
- **Missing.** Any appearance outside the Sa–Hb crisis arc. In V08.5 she is named only (V08_5:s032:p0054; s041:p0015).
  - V09 does supply located earlier states inside the arc: 小6, 中1 spring, 中3 and the present (U12 §8.3).
  - What is missing is evidence of how she behaves when the trio plot is not driving her, so trait and arc-state cannot be separated (revised after review §6.1).
- **Would change.** One more appearance outside the Sa crisis.
- **Caution.** Do not read Kh→N as romantic. U12 S-021 reads it as conduct toward Sa routed through N.

**CA-CHR-Tm-01 — 玉木慎太郎.**
- **Exists.** Brave and steady conduct (V01 burn); a web novelist; 理転 A判定; a 醸造 plan 「将来あいつの支えに」 (V04:s027:p0250–0256); 「なかったことにしちゃいけない」 (V04:s026:p0351). 「可愛い後輩」 fixes Tm→Km as non-romantic from his side.
- **Missing.** Interior (only a fragment in V08.5 W14). He is defined relationally, through Tk and Km.
- **Would change.** A Tm-focal passage.

**CA-CHR-Gon-01 — 権藤アサミ.**
- **Exists.**
  - A rich Mikawa-dialect sample: 「はよ行こまい」 (SSS).
  - Four focal passages.
  - Her own position on 橘: 「付き合いたいかと言ったら、違う」 (V05); an unconfessed feeling kept back by choice (V08_5:s025:p0007–0010).
  - Repair with Kj.
- **Missing.** Her focal passages mostly serve to observe Kj, and her own dispositions get one or two lines each. Dialect appears in speech only, never in her FI (U10 §7.2). A model built on dialect alone would be costume.
- **Would change.** A Gon-centred work.

**CA-CHR-As-01 — 朝雲.**
- **Exists.**
  - Trust and GPS tracking.
  - Fear: 「下手なことを言って嫌われたくない」 (V02:s027:p0314).
  - 「私こう見えて悪い子なんです」 (V02:s036:p0067).
  - Protective coercion of 恋川 (V08.5 W17).
  - An As-focal work (W6).
  - FI about Yk (V09:s024:p0157).
  - Uniform です/ます in speech and plain 温水 in her interior (U12).
- **Missing.** Depth in any single unit; interior beyond V08.5 and V09.
- **Would change.** A sustained As-focal arc.
- **Caution.** Neither antagonist nor victim (U02).

**CA-CHR-Ay-01 — 綾野.**
- **Exists.**
  - Fond, oblivious conduct.
  - A past love conceded by silence (V02:s034:p0217).
  - 「ふつつか者ですが」 (V02:s034:p0325), friendship with N.
  - Prepared materials for Yk: 「こんなこともあろうかと」 (V08_5:s012:p0042, relayed by Km).
- **Missing.** Interior. "Domain-specific obliviousness" is HYP. He is not a truth-teller (U09).
- **Would change.** Ay-focal text.

**CA-CHR-H-01 — 袴田草介.**
- **Exists.**
  - Strong V01 conduct: kind and 無神経; 「そうだとは思ってた」 (V01:s033:p0358).
  - Yr-1 FI: 「都合よく言い分ける自分」 (V08_5:s030:p0177).
  - Advice: 「自分の気持ちは、早めにはっきりさせた方がいいぜ」 (V04:s033:p0218).
- **Missing.** After V01 his presence is functional.
- **Would change.** Further H-focal material.

**CA-CHR-Hm-01 — 姫宮華恋.**
- **Exists.**
  - Focal passages, in which Y's composure is observed (V08 s025).
  - Effortful sociability in her FI (V08_5:s024:p0033).
  - 「じゃあ私とまとめて友達になろうよ」 (V03:s017:p0080).
  - Transferred 「去年の５月」 (BW-V08_5, OR).
- **Missing.** Her V01 direct speech is confined to one section (U01). The focal passages are short and partly comic (W12).
- **Would change.** A longer Hm-focal work.

**CA-CHR-Am-01 — 甘夏 (teacher).**
- **Exists.**
  - Am-focal V03 s039 and V08.5 W3.
  - She frees N (V01).
  - To 橘: 「君の気持ちは嬉しいが私は教師だ」 (V05).
  - Age conflict: 26 unlocated vs 「２８歳」 (V07). Treat as a gag variable.
- **Missing.** Evidence free of gag framing.
- **Would change.** A serious-register Am passage.

**CA-CHR-Ko-01 — 小抜.**
- **Exists.**
  - A Ko-focal interior with a voyeur/sincere-teacher switch (V01 s026).
  - 「ちがう意味で支えが必要な子」, about N (V03).
  - 「私、男友達はいないの」 (V07).
  - Stabbed at her 成人式 (V08_5:s016:p0079).
- **Missing.** Volume.
- **Would change.** More focal text.

**CA-CHR-Tanaka-01 — 田中.**
- **Exists.** 「君みたいな子がリコちゃんの彼氏でよかった」, said 「言い聞かせるように」 (V07:s024:p0538–0539); an oblivious, warm welcome (V08.5 W8).
- **Missing.** Whether he knows of Rico's feelings is UNRES (U07 H9).
- **Would change.** Any 田中 SR or focal text. This is the single biggest lever on the Rico model.

**CA-CHR-Minori-01 — みのり (Rico's sister).**
- **Exists.**
  - 「私、しあわせ者です」 (V07:s027:p0008).
  - The bouquet photo.
  - The switch to 部長さん, which Rico reads as a probe (V08_5:s023:p0201).
- **Missing.** Her knowledge state (U07 H3, OPEN).
- **Would change.** A みのり-focal passage.

## 5. Cross-character cautions

**CA-CHR-X-01 Narrator mediation (the governing caution).**
- **N's narration is not neutral.** Almost everything is filtered through N's first person. He is a reliable reporter of others' distress and an unreliable interpreter of signals aimed at himself (U04 S-020). His obtuseness concentrates on Y (U12 S-024).
- **The third-person sections inherit his register.** Their narrators borrow his tsukkomi (U07 R-003; U08 S-006). Focal narration is NP of the interior, not neutral data.
- **Focal access is engineered.**
  - No Km interior about N anywhere: checked V03 s028, V06 s023 (Km is not entered) and V08.5 W14 (Km-focal, about Tm).
  - No Yk interior about N from V08.5 on (U10 R-011, which is V08.5-scoped; U12 §4.5). In V06 the Yk-focal insert gives interior whose object is unnamed: 「自分にすら分からない不確かな感情」 (V06:s023:p0561). U06 (D01) reads it as conceding a feeling that tempers her denial; it is the only Yk interior bearing on N.
  - Rico, Sk and Sa receive no FI in V08.5.
  - Ti has no interior at the decisive moments.

  The ambiguity of several N-directed relationships is therefore designed, not under-observed (U10 R-011). A portrait must not resolve what the focal design withholds.
- **Method note.** Absence claims inherit the scope of the unit that ran them. U10 R-011 and §3.3 are V08.5-scoped; extending them across the corpus needs a separate check (review CA-SR-O-06).

**CA-CHR-X-02 Romantic readings are UNRES in every N-directed relationship except Ti's declaration.**
- Ti→N is self-declared (V08:s036:p0515).
- Y→N, Yk→N, Km→N, Kj→N, Sk→N and Rico→N are all UNRES. So are N→Y and N→Ti.
- Kh→N is best read as non-romantic: conduct toward Sa routed through N (U12 S-021), including her self-described 「罰」 (V09:s028:p0769).
- Third-party ORs are not evidence of the subject's feeling. Examples: 新菜, Yk on Y; Ti's FI on Km; ナギ on Yk; As on Yk.
- Common misattribution traps:
  - Kj's V09 「恋をする」 (it is about Kh);
  - Y's 「私の」 (disclaimed, not withdrawn);
  - the removed V01 anchors (U01).

**CA-CHR-X-03 Stereotypes the evidence resists.** Each has located counterexamples in §3:
- Y as airhead glutton;
- Km as mute or hostile;
- Yk as carefree jock or flirt;
- Kj as clingy obstacle;
- Ti as チョロい;
- Sk as emotionless doll;
- Rico as purely calculating;
- Tk as composed elder;
- Sa as passive;
- Hb as invulnerable;
- N as invisible or passive.

The labels mostly originate in N's narration or in in-world gossip, e.g. 「女の敵」, which is a social label, not a fact (U10 S-006).

**CA-CHR-X-04 Voice-confusion risks.**
- **あたし is Yk's default.** It is rare and context-variable in Y (V02, SSS) and absent in V08.5 for Y.
- **「〜ませんが」 indignant negation** is Y's frequent idiom, but Ti uses it too (BW-V09:s001:p0056).
- **Km's channels.** Her stammer belongs to speech, not to writing. Some unit records normalise her stammer when quoting; the source has 「そ、それは、やめとく」 (V08_5:s018:p0132).
- **Keigo differs in kind.**
  - Kj keeps desu-masu to N and Rico, and speaks plain to Gon.
  - Ti's keigo is universal and institutional.
  - As's is uniform.
  - Y's is ironic.
- **Fixed address forms.**
  - 部長さん is Rico's invariant form for N. Sk's 部長さん is one of several; Y's single mock 「部長さん」 (V07:s024:p0055) is a teasing title.
  - 和彦さん is role-framed (Rico) or functional (As, once).
  - Only Yk uses ぬっくん.
  - Y never uses N's given name.
- **N's own forms.** 八奈見さん in speech against 八奈見 in narration. 馬剃さん is unmarked; 天愛星さん is marked.
- **Mikawa dialect** is Gon's (and lightly Tk's), not a general local colour for the cast.
- **The shared refrain 「そういうとこ」** occurs with Yk (V02), Km (V05) and in the Y–Kh chorus (V09:s028:p0699). It is a cast-wide device, not one character's tag.

**CA-CHR-X-05 Frame weight.**
- Bonus pieces (SSS, BW and BW-ARTWORKS) carry low weight for farce and high weight for embedded facts (U11 §3.5).
- Low-weight material does not revise main-line facts on its own (the U10 rule).
- W11 and SSS are yr-1 antecedent. They show dispositions, not development (U10 §3.7).

**CA-CHR-X-06 Self-report is not fact.** Self-indictments are SR, not culpability: Tk; N's 「最低だな俺」; Hb's FI. Self-descriptions of opacity or independence are contradicted by conduct: Sk; N's 「ボッチ」.

**CA-CHR-X-07 Ordinary life is first-class.** Money constraints (Km, Y, Ti) and household labour (Km, Kj, Hb, Kh) differentiate characters more reliably than romance does. They should not be stripped out as texture.

## 6. Open disagreements carried into character assessment

The following stay OPEN. They are not adjudicated here.

| ID | Item | Affects | Positions |
|---|---|---|---|
| CA-CHR-D-01 | U01 D-4: Y's switch from 草介 to あなた (V01:s035:p0004 vicinity) | Y→H closure | Direct address to H vs generalised address |
| CA-CHR-D-02 | U01: N→Y anchors removed (s035:p0125 refers to H; s033:p0072 is distress) | N→Y | Removal adopted. Readers relying on those anchors over-read |
| CA-CHR-D-03 | U03 D9: act vs talk in N's development; 「責任とれ」 as a covert claim | N, Km | Club reading vs covert claim (HYP) |
| CA-CHR-D-04 | U04: whom Kj saw on Eve; Y's engraved pen (「間違えた！」); Sk's 「間違えた」 | Kj, Y, Sk | Sk vs Tm; error vs disclosure; four readings |
| CA-CHR-D-05 | U05: Kj's feeling for N; Km's red heart | Kj, Km | Romantic-type tilt vs sibling; concealed gift / leftover / reconciliation |
| CA-CHR-D-06 | U06: Km's suppressed predicate; Yk's motive; the embrace Kj reports | Km, Yk, Kj | — |
| CA-CHR-D-07 | U07 H1–H9: みのり's knowledge, 田中's awareness, Kj's opposition, Y's reaction | Rico, Kj, Y | H1 best fit for Rico; the others OPEN |
| CA-CHR-D-08 | U08: Phantom Kj; N's 「意外とショック」 at Km's fake boyfriend (SSS:s088:p0099) | Kj, N | (A) favoured. The *label* "jealousy" is rejected as an import. N's own NP attribution is 「先を越されたせい」. U08 keeps three rivals open: rivalry among the unpartnered; protective or possessive feeling; unacknowledged attraction |
| CA-CHR-D-09 | U09: 人影 (V08 s039:p0281, unnamed). The motif occurs three times in V08 (U09 R-002): Y at s016:p0132 「見慣れた人影」; Sk at s030:p0007; the unnamed figure at s039:p0281. Cite all three to avoid biasing the candidates; Ti PERF vs CHG; Km's promise; Yk's 「ふーん」 | N, Ti, Km, Yk | Unranked; open; club reading favoured; three readings |
| CA-CHR-D-10 | U10: Yk catalyst vs rival; 「（約１名除く）」; Rico–Kj contacts; Km's silence to Ti (D2) | Yk, Kj, Rico, Km | Lean catalyst; open; (i)≈(ii); open |
| CA-CHR-D-11 | U11: p0102 motive; 「その、温水さんなら──」 | Ti | Privilege ≥ teasing > boundary; UNRES |
| CA-CHR-D-12 | U12: Y's 「私の」; the rainy night; the referent of p0124; Rico's class | Y, Hb, Sa, N, Rico | All UNRES; the night is unranked |

**Note on this document's own dispositions.** Several QP recommendations are contestable, and the disagreement should be preserved:
- **Sk:** fragile, because her interior is borrowed. **DE is an equally defensible recommendation** (review §6.1): her description (no FI after V01 s032; SR carried by Tk's focal narration) meets the DE criterion "no interior access" at least as well as the QP one. The QP case rests on the divergence between conduct and SR, and on voice. Both are recorded; D keeps QP (fragile) but does not rank it above DE.
- **Rico and Sa:** depth concentrated in one or two volumes.
- **Tk:** post-V06 thinness.

Conversely, Gon (four focal passages) and Kh (one deep arc) are close to the QP boundary. For Kh, the review notes that V09 itself supplies located earlier states: the 小6 declaration, the 中1 agreement, the 中3 suspicion and the present breakup (U12 §8.3), plus a voice change (ヒロくん→弘人). Her DE therefore rests on one-arc grounds only (§4 amended). A reviewer weighing focal access or arc depth more heavily could reasonably move them up. Crew-B disagreement on these five should be recorded, not harmonised.

## 7. Review disposition (revision 1, against `06_synthesis/SYNTHESIS_REVIEW.md`)

Every adopted item was re-checked against `02_reading/<KEY>/part*.txt` by printing the cited paragraphs and their neighbours. The reviewer's reading was not taken on trust.

| Review ID | Verdict | Disposition | Change made / source check |
|---|---|---|---|
| CA-SR-020 | REJECT (MUST) | ADOPTED | **Source check.** V04:s013:p0550 (grades question), p0552 (full line ends 「…のかなって」), p0553 (N feels dissed) and p0555 (self-gloss 「また相談に乗って…」) were all confirmed. **Changes.** Ti-12 rebuilt. The endpoint is the V08 declaration. The attested V04 step is the blush at V04:s033:p0332, reframed 「あくまでお礼」 at p0333. The onset of romantic interest is marked UNRES. The p0552 line is quoted in full and explicitly excluded as a romantic earlier state |
| CA-SR-021 | REVISE (MUST) | ADOPTED-MODIFIED | **Changes.** X-01 rescoped. Km-01 and Yk-10/15 were brought into line, and a scope note was added to appendix W-U10. **Modification.** I ran D's own Km check (V03 s028 printed in full; V06 s023 and V08.5 W14 from the records), so "no Km interior about N anywhere" rests on that check, not on R-011. V06:s023:p0561 was verified |
| CA-SR-022 | REVISE | ADOPTED | V08:s036:p0205 and p0207 confirmed. Rico-02 now says the narration is split |
| CA-SR-023 | REVISE | ADOPTED | N-08 now reads "last spoken line in V09's main text; not the volume's last line" |
| CA-SR-024 | REVISE | ADOPTED | V07:s024:p0423 confirmed; the object is unnamed. The V07 link to Sa is now marked as D's own INF (moderate) |
| CA-SR-025 | REVISE | ADOPTED | V09:s034:p0198–0207 confirmed. Hb-15 now uses the U12 §9.2 wording: unranked, suggestive wording, act withheld |
| CA-SR-026 | REVISE | ADOPTED | V07:s026:p0003 and p0006 confirmed. Kj "intends to sit"; no exam occurs within the corpus |
| CA-SR-027 | CONFIRMED | — | No change |
| CA-SR-028 | CONFIRMED | — | No change |
| CA-SR-029 | REVISE | ADOPTED-MODIFIED | V04:s033:p0102, V09:s020:p0760 (「……バーカ」), s028:p0692 and p0717 confirmed. Y-08 now says "most". **Modification.** p0692 is listed as a concession *inside* a disclaimer, not as an undisclaimed signal |
| CA-SR-030 | REVISE | ADOPTED | V06:s028:p0096–0097 confirmed. The referent is the H–Hm couple, and Y→H closure is marked INF |
| CA-SR-031 | REVISE | ADOPTED | V06:s023:p0578 is speech to Km (p0576 is Km's question). Relabelled SR, and the FI at p0561 was added |
| CA-SR-032 | REVISE | ADOPTED-MODIFIED | Roster row 7 and Rico-01 rescoped to "no FI in V08.5; none recorded for V07". I did not run a corpus sweep either, and say so |
| CA-SR-033 | REVISE | ADOPTED | SSS:s088:p0099 confirmed. §6 D-08 restores U08's three rivals |
| CA-SR-034 | CONFIRMED | — | No change |
| CA-SR-035 | CONFIRMED | — | No change. See the confirmation below |
| CA-SR-036 | REVISE | ADOPTED | V07:s024:p0055–0057 confirmed (Y and Km). Y-07 and X-04 amended |
| CA-SR-037 | REVISE | ADOPTED-MODIFIED | V09:s028:p0663 and s012:p0090 confirmed and used as examples. 「太ってません。」 is kept, explicitly labelled as a related plain polite negation |
| CA-SR-038 | CONFIRMED (notes) | ADOPTED | Rows 25 and 35 completed: 恋川 in BW-V09 (s001:p0033–0035, confirmed); V09 newcomers; H's mother |
| Review §6.1 (Sk) | Note | ADOPTED-MODIFIED | §6 now records DE as an equally defensible disposition for Sk. The QP (fragile) recommendation is retained, without ranking it above DE |
| Review §6.1 (Kh) | Note | ADOPTED | §4 Kh entry and §6 note corrected. V09 supplies located earlier states; DE rests on one-arc grounds only |
| Review §6.4 (X-02 Kh→N) | Note | ADOPTED | X-02 now lists Kh→N as conduct toward Sa routed through N (U12 S-021) |
| Review §4 (D §0.6 item 1) | Note | ADOPTED | U01 cites s031:p0000 for N's compliance, so the item was my conflation, not a unit error. §0.6 corrected |
| Review §5.3 (Kj 「尊重します」) | Note | ADOPTED | Located at V06:s026:p0023 (Gon-focal), followed by 「次は──」, so the acceptance is qualified as partial |
| CA-SR-O-01 | Omission | ADOPTED | Y-06 now has 「──楽にしてあげなよ」 (V09:s020:p0532, confirmed), object OPEN (Q136) |
| CA-SR-O-02 | Omission | ADOPTED | §6 D-09 now cites all three 人影 loci. V08:s016:p0132 and s030:p0007 confirmed |
| CA-SR-O-03 | Omission | ADOPTED | Sa-05 now notes the "question = confirmation" pairing. V09:s020:p0795–0796 and s034:p0348–0349 confirmed |
| CA-SR-O-06 | Omission | ADOPTED | Method note added to X-01 |

**Rejected: none.** No review row addressed to D was rejected after source re-check.

**Disposition changes: none.**
- QP 11 / DE 11 / NQ 13 rows are unchanged.
- Sk remains QP (fragile), with DE now recorded as equally defensible.
- Kh remains DE, with a corrected rationale.
- Roster rows 25 and 35 gained members. Row 35 now covers 15 individuals, so the roster expands to 54 individuals; the row count is unchanged.

**Confirmation: no grades, percentages or models.**
- I searched the revised document for grade scales (A–E and similar), percentage signs and model or capability-level language. None is present.
- "Value: high / moderate" lines remain the qualitative answer the D spec requests and are not a scale.

## 8. Revision log

| Rev | Date | Change |
|---|---|---|
| 0 | 2026-12-05 | Initial deliverable (sections 0–6; appendix W). |
| 1 | 2026-12-05 | Revised against SYNTHESIS_REVIEW. Two MUST fixes: CA-SR-020 (Ti-12 rebuilt; the truncated V04 anchor is no longer used as a romantic baseline) and CA-SR-021 (Yk/Km interior absence scoped, with D's own Km check). Eleven SHOULD fixes, five notes and four omissions were adopted, three of them modified. Anchors were re-verified mechanically after revision (§0.6 updated). No disposition changed. |

---

## APPENDIX W — Working notes (retained as an unverified appendix)

These are the author's running per-unit notes, made while reading the UNIT_RECORDs. They are not part of the assessment.
- Locators are in unit-local short form: the KEY is implied by the unit heading.
- Anchors here were **not** machine-verified.
- Several anchors here were corrected in the body (§0.6); where body and appendix differ, the body governs.


Status: started. Read PARTICIPANT_BRIEF, SYNTHESIS_PROMPTS (D spec), RECONSTRUCTION_SPEC, NEUTRAL_STATE, MANIFEST.
Next: read UNIT_RECORDs U01→U12 in order; notes per unit appended here.

### W-U01 (V01 + BW-V01) — read in full
Abbrevs per records: N, Y, Yk, Km, Kj, Tk(月之木), Tm(玉木), H(袴田), Hm(姫宮), Ay, As, Am(甘夏), Kb(小抜), Sk(志喜屋), Hb, Ti, Sa, Rico, 小春.
Interiority: main prose N 1P only; 3P Intermissions s018 Y-focal (her only interior: 「あの男の反応はどうにも気に入らない」 s018:p0007), s026 Kb-focal (adult interior p0042), s032 Sk-focal (observes Kj). BW first-person N.
- N: split tsukkomi (spoken compliant / narrated retort, CL-019 s015:p0006–0007); girls read his private channel (Y s017:p0401–0424; Km s029:p0902–0905, CL-020). Self-image background/solitary (s025:p0051) vs conduct: pays (s011:p0073), rescues, researches camp (s025:p0039–41), mediates (s029:p0681–0790; mixed with liability relief 「俺の責任じゃない。うん、助かった」 p0789–90), confronts H (s033:p0399–0411). Loneliness denied: 「理由の分からない心細さ」 s023:p0027 vs 「寂しがり屋だと思ってるんだ」 p0038. Rule-based social model (s035:p0020; s037:p0031). Write-off motive other-directed + self-abasement (s033:p0059–60, p0096–97 「一方的に堕とすだけだ」), ambiguous 「俺が……嫌なんだ」 p0138. Model error: 「通り雨に翼を休める鳥」 s031:p0006 falsified. Gaze (narration leers) vs conduct (protective) separate layers; 「見てない」 beach lie self-confessed s027:p0054–55. Rank 37/228; slow runner; no karaoke. End: 「いまでもボッチが悪いだなんて思っていない」 s037:p0050; 「八奈見と並んでこうしていられる時間が好きだ」 s037:p0052. N→Y R/NR UNRESOLVED: removed anchors 「心は半分取られた」 (s035:p0125 refers to H) and 「胸が締め付けられる」 s033:p0072 (distress, not jealousy); kept s033:p0417 「八奈見と正面から向かい合えたんだろうか」. Address: 八奈見さん invariant in speech, こいつ/お前 in narration. 俺; 自分 to seniors; お兄ちゃん aloud once s033:p0193.
- Y: appraisal sharp (s013:p0113; 「つまりは忖度、だね」 s021:p0121–28); grief embodied 「身体が分かってなかったんだろーね」 s017:p0414; still loves H 「全然ふっきれてなんてない！」 s033:p0428, 「いつか勝手に他の人を好きになるから！」 s035:p0004 (草介→あなた, OPEN D-4); consent principle 「そんなん私が決めることだし！」 s035:p0022, 「コンセンサスを取ってください！」 p0014. Compartmentalised venting about Hm (epithets only to N; public 華恋ちゃん) HYP. 演じれて = N's appraisal (weak). Pocket money short (SR); household strain weak INF—do not carry. Cooking: improving bentos; s018 pride. Y→N: confidant 「こんな話できるのって温水君くらいだし」 s023:p0220; 「断るけど」 s029:p0844; 「だって温水君だし」 s035:p0139; 「そっちかー」 s037:p0014 (UNRES); 「振られ仲間」 s037:p0058. Register: polite slips as self-distancing irony (s011:p0099), mock-elder 「ゴメンしなさい」, rough 「謝んな！」, ぜ. Self 私; →N 温水君 (あなた first contact only), never ぬっくん. Family: mother scripts Y–H (s017:p0028–30); lost morning routine (s023:p0194). Y→H co-produced rejection (s011:p0024–37).
- Yk: SR coping principle 「泣く泣かないって自分の話だし」 s029:p0088; night run s026 (durability UNRES). Joined club as exit pretext (s025:p0020); BW changing room. 「甘えたい時もあるんだよ」 s029:p0131 (3 rivals). ぬっくん coined delirium s019:p0110. Mock-heroine register collapsing into sincerity s029:p0625. Weak study; city 100m; あたし; reads N's gaze s033:p0215; 「先輩からの忠告だよ」. NR favoured.
- Km: 3 channels (stutter speech / fluent text / blunt imperatives 「ちゃんと部活、こい！」); fluency context-dependent; わたし/私 UNRES. Confessed to Tm (only direct confession) s029:p0560–68 「私のこと、ちゃんと見てくれて」; 「月之木先輩に、勝った」 p0911; boundary 「泣く、から……ど、どこか行って」 s031:p0000; repair 「先輩いないと、寂しい」 s031:p0061; 「貸し、だぞ」 s035:p0188; price-watching milk 「特濃……１０円、高いやつ」 s035:p0109–18, coins repayment. Address N: 温水君→温水 (s017:p0238)→お前. Fujoshi projection. Counter "mute and timid".
- Kj (中2, 桃園中 庶務): 佳樹/お兄様/ですわ/「えっちぃ」; curry service competence with perception management s032:p0011; 「再来年、一緒に通えたらなって」 s032:p0021; concern vs gatekeeping (s023:p0037, p0055; s033:p0194).
- Tk: care-work, tactless, rank 222; vulnerability 「守ってあげたくなる女の子が好きなのかな」 s029:p0738–41; 「可愛げのない性格」 p0807; control 「悪い虫」 p0815. Tm: web novelist, brave (burn), 「後輩として可愛い」; Christmas line illocution by uptake (s029:p0767–70); couple via challenge s029:p0824–25.
- H: kind/無神経; knew Y's feelings 「そうだとは思ってた」 s033:p0358; guilt-driven care; accepts rebuke. Hm direct speech confined s013. Ay fond/oblivious. Am: forgets N; frees N; 「先輩からの老婆心」. Kb: voyeur + sincere teacher switch s026:p0043–45, interior p0042. Sk: ellipsis, observant s032.
Counter-generalisations listed §9.16 (N invisible; Y airhead glutton; Km mute; Yk jock; Tk composed; Am incompetent; Kj clingy; Tm lucky).
### W-U02 (V02 + BW-V02) — read §2–§7, §9–§10
Interiority: 3P Intermissions s022 Kj-focal, s033 Yk-focal; unlabelled Yk-focal 3P section in 4敗目 s034:p0094–0273 (Yk interior: 「これは気付いた瞬間に終わった恋だ」 p0234; suppressed 「たとえ、あなたの傍にいられなくても」 p0232); does NOT enter Ay (paraphrase, p0269 guesses). Yk's わがまま withheld from all (s034:p0388–92); img00018 = HYP only.
- N: initiative persists, increasingly self-generated (s021:p0174; s027:p0207, p0323–51 「もう少しだけ責任を取らなくちゃいけない」 p0331; walks out before Y names shrine s030:p0521–29; 「考えるより先に動くと決めた」 s034:p0345) then minimises 「俺たちは最後まで外野の立場だ」 s036:p0169. Motive self-audit: narrated hope 「ハッピーエンドがあるなんて…期待が…あった」/「甘えた妄想だ」 s027:p0204–06; projects hope onto Yk p0232. Misreading → speech act (「結構大人だよな」 s027:p0061–63, falsified p0161). Discretion selective/careless (kiss blurt s030:p0624–29 inadvertent). Self-ref 俺/自分 (strangers/adults)/お兄ちゃん. Romance self-model: 「付き合うイメージが全く出来ない」 s023:p0201; 「スマホ画面から出てこないくらいが丁度いい」 s036:p0106. Ethic sources: Tk 「解決を急ぐのは君の悪い癖」 s030:p0222; Y's norm p0348. Hedge っていうか at sincerity 「他の人を悪く言って欲しくないっていうか」 s030:p0494 + 「我ながら少しキモイ」. N→Y R-adjacent strongest so far: 「八奈見と自分の差を感じる…焦燥に似た感覚」 s030:p0519–20, 「目が離せなくなる」 p0513; stops Y's critique (polices speaker, 「理屈の通らない衝動」 p0486) UNRES. Closing 「……八奈見さん、彼氏作ったら？」 s036:p0282. N→Yk: protective witness 「俺だけは彼女の涙を忘れないでいよう」 s032:p0001–02; 「───綺麗だな」 s030:p0554 (R weak; cedes escort). Cover lie to Ay (protect As; s025:p0109–11,p0134) via split tsukkomi.
- Y: SR resolution (「一学期の私じゃない」 s013:p0174; 「当分彼氏とかいいかな」 s019:p0222) vs observed relapses (「世界なんて滅べばいい」 s019:p0146; 「浮気だよ？」 p0258; Hm-shadow monologue s030:p0466–80) — temporary states. Moral agency: 「私、檸檬ちゃんの友達だから彼女の味方だよ？」 s021:p0166; 「守ってあげられるのも、𠮟ってあげられるのも。私たちだけでしょ？」 s023:p0044; 「取っちゃえばいいんだよ」 s030:p0514 + concession p0516 (loyalty vs projection). Stopped by N; complies then last tirade. Appetite + counterexamples (only cream soda when venting s019:p0169). Weight topic new. Didn't know N's given name s021:p0079. あたし emotional slip s019:p0228; 八奈見ちゃん persona self-ref. Planetarium: wants romantic occasion, not N (R-007). Y→N NR (fake-bf request is for Ay s036:p0272). Y→Hm epithets→華恋 (「草介も華恋も私の親友」 s013:p0164).
- Yk: SR flight habit 「テンパるとすぐ逃げ出しちゃってさ」 s030:p0590 + counter-pattern self-management (見張り役 s032:p0068–70; returns early, arranges talks). Slip 「あたしの惚れた男なんだから」 s027:p0161. Supporter role then broken. History (3P): known Ay since 小2; Ay coached 推薦 (s034:p0159–76); family of scholars/lawyers; Gm ex-professor. Primping explained s030:p0643–47 「可愛く見られたいって、思っちゃったの」; 「あたし……悪い子だ」 p0662. Closure of romance; affect open (「少しだけ休んだら」 s034:p0273). Generosity (sushi to Km). Self あたし; 私 in commanding act s027:p0154. As→チハちゃん. 「そーゆーとこだなー」 to N s032:p0080. Boundary: 「あんま距離とられるとそれはそれで傷付くよ」 s030:p0586. 絵日記 includes herself (5人) s036:p0206.
- Km: class 1-A (BW:s001:p0006); siblings チビスケ; peer encouragement 「好きなモノ、書くのが一番」 s017:p0008 (critic→peer); 日間総合8位 久遠ウサギ s015:p0071; fluent bossy text; 「し、死ね」 token; polices N's gaze; Km→Y no direct address in V02 (OPEN D-12). Low-stakes reciprocal relationships.
- Kj: interview executed (s011:p0082–83); 14, 2年3組 (s022:p0001); keigo persists with Gon, plain at distress peaks (s022:p0030–39); possessiveness (「横恋慕？」 s021:p0071; 「駆け落ちでもしますか？」 s036:p0026); bonus s038 room search + imouto LNs (menace/tease/hurt live); care 切り火. Gon→Kj ヌクちゃん (not Kj→N; P error).
- As: trust + GPS; 「口だけで」 s027:p0306; fear 「下手なことを言って嫌われたくない」 p0314; keeps device; 「あなたのことが知りたいんです」 s033:p0035; 「私こう見えて悪い子なんです」 s036:p0067; uniform です/ます; pseudo-technical; 和彦さん functional once; aims 司書. Neither antagonist nor victim.
- Ay: domain-specific obliviousness (HYP); knows label s025:p0129; concedes past love by silence s034:p0217; 「どこまでが天然なんだ」 p0373. Friendship with N 「ふつつか者ですが」 s034:p0325.
- Tk: engineer of situations; mentor; ex-council; お姉さん. Sk: dependence comedy; 古都さん repair s015:p0020; 「……野暮を……した」 s036:p0129. Gm (Yk's grandmother): ex-professor (per Y), lives alone, 「家族だからこそ聞けないこと」 s030:p0397. Gon: Mikawa dialect (participants' ID). Adult care network (Yk's mother, track captain).
OPEN: RV-27 Tk story rhyme; D-12 Km→Y address; D-11 exposure priors differ.
### W-U03 (V03 + BW-V03) — read §2–§10
Interiority: 3P pieces s016 (unnamed watchers; HYP Tk + Km), s028 Km-focal (dawn), s034 Gon-focal (Kj's photos/ranking: Km 「猛烈な追い込み」 p0024, Ti 「解釈違い」 p0028), s037 Tk-focal FID (enrolled N in April p0023–24), s039 Am-focal + Ko view of N (「彼の存在が…意外と大きい」 p0031–33). BW part 2 surname narration; Y's narrated relief 「八奈見は、焼塩の態度にホッと息をついた」 BW:p0096 (extradiegetic).
- Km (V03 her volume): capability—exhibit text 50k chars by dawn s023:p0144; rewrote application; Sōseki debate; ツバキ/サザンカ. Motive SR 「一人で、しないと」 s019:p0265; LINE 『いつ部がなくなるか分かんなくて…一人になるって毎日怖くて』 s035:p0684, 『みんなは他にも居場所がある人だから』 p0687, 『私には文芸部しかないの！』 p0689 (fluent written, feminine endings; also spoken peaks 「やりたくなかったよ！」 p0194). Collapse 過労と寝不足 s021:p0179; freeze 部長会. Library: 「わ、私がそこにいなくなったのが……寂しい」 s019:p0236 (corrects N's narrated humiliation reading). Closure in one conversation s033:p0092→p0102 「部長のこと、好きになってよかった」. Renames Tm 玉木先輩 with reason s035:p0196; confers 「頼むぞ──部長」 on N p0806. Children OK 「子供なら、わりと大丈夫」 s029:p0125. Domestic load: 6-tatami shared room, 進/陽奈, fetches sister from nursery, picture books; parents unreachable; no money (butter rolls 「安くて、楽」); cycles. Hiragana わたし at strain (s023:p0014; s035:p0191). 「どうせいなくなるくせに……これ以上、優しくしないで」 s035:p0699. Km→N dependence/trust strong; R not established. First direct Km→Y address s035:p0044.
- N: inward half-claim to 部長 s013:p0088 「部長なんて俺の柄じゃない。ないが…」, startled at Km named; substitution habit (s021:p0119; s023:p0019–24 「俺にも少しはいい格好させてくれ」 p0040; s035:p0018/25/29/175); takeover 「文芸部部長の温水和彦です」 s035:p0577 (結果責任 「──悪いが小鞠、間違うのは俺だ」 p0570); 「ただのエゴ」 self-diagnosis p0447–50 after Kj's lesson; 4-state change s019:p0259 → s029:p0617 → s033:p0124 → s035:p0721/p0786 『俺、ずっと一緒にいるから』 (glossed 「辞めないから」 p0788). Self-blame not passivity. Lies (to Tk for Kj s023:p0387–91; tatami). 「同年代以外なら結構話せるな」 s029:p0248; 「俺は一人でも大丈夫で、むしろそれが好き」 s035:p0702 (in retraction of 「同じ側」). Incentive design 「悪だ」 s015:p0072–76. Literal reader (「トリートの方で」). Y names speech/narration gap: 「彫刻刀みたいに人の心をえぐる毒舌はどこいったのよ」 s019:p0333. N→Km: 「妹枠」 forestalling date s029:p0363–81; 「……あ、はい。友達です」 to 進 s021:p0297; 「俺はなぜだか一瞬息がとまった」 s033:p0103 (UNRES). N→Y: 「なんとなくモヤモヤ」 s019:p0357 (西川); 「なぜか苛立ち」 s029:p0506; 「なぜだか泣きそうになった」 s035:p0229; otter disavowal 「ラッコに恋はしないだろ」 s013:p0385 — UNRESOLVED. 「仮初めの繫がりを、繰り返しつかんでは手放して」 s035:p0773.
- Y: organiser/social reader (food theme; LINE group 「一人で全部抱えちゃうから」 s023:p0267; zoo); counsel 「𠮟られて楽になろうなんてさ、それはいかんよ」 s035:p0346, 「会話じゃないんだよ」 p0359, 「経験者の私に任せなさい」 p0366. Theory: exhibit = 「小鞠ちゃんのラブレター」 s025:p0087. Diet claims vs eating; first food gift bread 「１個あげるし、一緒に食べようよ」 s025:p0070 (N astonished p0072); financier = N's 菓子折り (not Y gift). 「学園祭マジックにはまだ早いって！ 明日！」 s027:p0013 deferral; 「私に好きな人できたら、ちゃんと紹介してあげるから。温水君も抜け駆けはなしだよ？」 s027:p0000. Hm 親友 confirmed s035:p0264. Tm: would drift with bf (s013:p0098–99). No あたし in V03. 「いかん」 dialect OPEN. Y→N affect signals up vs U02; UNRES.
- Yk: club warmth, 「周りの力を借りるのも、『やれること』の一つだよ」 s023:p0160; 「ぬっくんはあたしをもっと頼りなさい！」 p0172; 1500m wager with タカ坊 (refusal or play UNRES); 「中学んときやらかしてさ」 s013:p0677; grief over Ay only in N narration.
- Tk: covert care (asked Y to look after Km; drove truck 「見つかったら停学よ」; s016 watcher HYP); self-indictments 「余裕ぶったクソ女」 s029:p0633, 「踏み台に」 s031:p0010, 「正解を決めつけて」 s037:p0014 (SR ≠ fact); wanted N as 副部長 s029:p0613; age 18; 補習/留年 risk. Tm: guilt over Km's collapse; 「温水がいてくれるなら安心だ」 s037:p0017; no tears (RV-18).
- Kj: monitoring (read/replied to Y's LINE as N s013:p0192–97 「進捗を管理しないと」); own phone pw = N's birthday (RV-13); covert festival photos s034; target-differentiated stance (Y progress-manager; Km 追い込み; Ti 解釈違い); baked 4 sweets; tatami via council; fan club per Tk; counsel 「お兄様は、彼女にどうあって欲しいと願っているのですか？」 s035:p0443, 「決して自分の考えを押し付けたりはしませんでした」 p0428; 「笑っているお兄様の隣にいるのが、佳樹の願い」 p0438; 「月が綺麗ですね」 p0459 (lexical fact). Gon: 「ブラコン…いや、それ以上に見えなくもないが」 s034:p0011–12. 私 once in BW.
- Hb: 「自立自存」; patronage 「志喜屋の手前」 s015:p0034; 仮廃部; 「手続きの有無は些事にすぎない」 s035:p0583; motive UNRES. Ti: rule-keeper; imposed にゃ; 「あなた……大丈夫ですか？」 s035:p0598; Ti→N あなた. Sk: tutors Km, rescues self-intro; 「チョロ可愛い」 re Ti. Hm: 「じゃあ私とまとめて友達になろうよ」 s017:p0080; accurate 「二人に接点があるのはお見通しだよ」 s035:p0259; ××君=N per Hm OPEN. Ko: 「ちがう意味で支えが必要な子」 re N. Am: 26, table-tennis adviser, cat. As: memory layout; probes N re Yk. Ay: 「いつでも手を貸す」 made good. 西川 (minor).
OPEN: D9 act vs talk; 責任とれ covert claim HYP; Y dialect; ××君; Hb motive.
### W-U04 (V04 + BW-V04) — read §2–§10
Sk volume. Non-N sections s016 (Gon/Kj ideal list), s023 (Ti+Yk banter: Ti 「結婚サギ師」 theory of N s023:p0031; Yk 「天然…駆け引きとは無縁」 p0039), s027 Tk-focal (Sk–Tk Eve: Sk 「古都さんに……なりたかったの」 p0095; 「古都さんが好きな人……好きになれば、分かるかなって」 p0100; kiss p0158; Tk 「これ以上はいけない」 p0104; 「そっとしておこう」 p0184; 「私って、楽しくなくても笑えるんだよね」 p0123), s030 Ti-focal home (plain form; 「これもあの男のせいだ」 p0040; brother 貴司; name unusual 「自分と違って普通な名前」 p0023), s039.
- N: 部長 as standing self-description (「文芸部の部長として、この問題に取り組みます」 s011:p0410; OG garden-path s021:p0110–15); acceptance driven by institutional risk too (退部届, 鳥を見る会). No coercion: declines blackmail (s013:p0339–43; braking cue Ti biting lip), 弱み route; fairness move 「達成条件とか、期限とか決めてくれないかな」 s015:p0452. But lies: Y karaoke 「八奈見さんが来るかなって」 s019:p0253; Hb 「恋の悩み」; Sk false invitation 「誘ったこと自体が噓…最低だな俺」 s027:p0321; muffler lie to Y 「前から冷える日にはたまにしてたよ」 s036:p0111. Misreads female motive aimed at himself (Y dessert s019:p0282; Y party s033:p0263); accurate on others' distress (「涙を流さずに泣く人」 s021:p0203) → reliable reporter/unreliable self-directed interpreter (S-020). Real absence: gate s010:p0052. Withholds from Yk: 「──全然、知らなかった」 s026:p0201, 遠慮. Hand comparison 「恋愛感情も下心もなかったと、そう思う」 s024:p0201; 「考えるほどなぜかぼやける自分の気持ち」 p0204; 「今の気持ちに名前を付けるとしたら」 s029:p0074. Sk 「付き合いたいの？」 → N 「恐れ多い」 s033:p0131. Muffler daydream plant s011:p0414. 47th rank. Self 自分 to Hb; お兄ちゃん parental imperatives.
- Sk: SR affective opacity 「私……笑ったり……できなくて」, 「楽しいとか…嬉しいとか…悲しいとか…良く分かんなくて」 s027:p0111–13; contradicted by N 「先輩って、結構よく笑ってませんか？」 s029:p0015; rehearsed smile technique. Imitation/substitution method HYP (styling Ti as Tk; Tm as route). Steering + care (worry about Ti's friendships s013:p0141). 「実家太い」. Ellipsis in 3P too (not narratorial filter); 「おうち……帰る……」 under stress. Address shifts by function: 少年/温水君/部長さん. 「間違えた」 s033:p0135 four readings; then 「次は……天愛星ちゃんの番」 p0146. Sk→Tk desire vs identification both; no loss affect (「お魚食べたい」).
- Ti: shifting stated motives (institutional, corrective, protective 「すごく寂しそうな顔をするんです」 s019:p0372); academic anxiety 期末 202/228, keeps every test, 塾 consult weighing family cost 「普通のサラリーマン家庭」 s019:p0391–95; 「間違っているのは、問題集ではなく私でした」 p0437–40. Address to Tk sequence 月之木古都→月之木さん→先輩 (s039). Toward N: 「あなたくらいの方が、私にはちょうどいいのかなって」 s013:p0552 hedged/self-glossed; denial 「打算抜きで声をかけて欲しかったとか、そういうのではない」 s019:p0412; objects 6× to 下の名前; N keeps 天愛星さん. Muffler: wages/「単なるお礼」 (s033:p0333–36; s035:p0006), アピタ stock, first blush at N's spontaneous 「すごくいいじゃん」 p0331–32. Register rigid です/ます, rule citation (第3章第4条第3項); 「勘違いしないでください」; plain only at home/shock. ガラケー. Inferred Sk backing N (counter チョロい). Ti→N あなた→部長さん→温水さん.
- Tk: ex-council 副会長 left after 仲違い with Sk (per Ti); 酒蔵の一人娘 (per Tm); restraint decisions; 『今度こそ反省したわ』; 「抱かんでいいし」 Mikawa-flavoured. Tm: 理転 A判定; 「なかったことにしちゃいけない」 s026:p0351; 醸造 plan 「将来あいつの支えに」 s027:p0250–56.
- Y: diet claims vs eating enduring; broker (pockets Ti's 成績票); face management drives party moves (staged reverse rejection 「私に告りなさい…私が温水君を振る」 s036:p0059–62); 「……私がいるじゃん」 s033:p0102; pen engraved 「Ａｎｎａ　Ｙａｎａｍｉ」 「間違えた！」 s036:p0094–0103 (error slightly favoured); 「温水君、抜け駆けは禁止だからね？」 s036:p0122–23 (solidarity vs proprietary OPEN); karaoke = 草介 memory 「あの頃はまだ……」 s019:p0235–37; 「──床」 mock tribunal; 「……ほう」 displeasure; persona お姉さん. Rank 135. Cycles.
- Km: 副部長; BL literacy 「温水が攻めなのは、か、解釈違い！」 s013:p0127; crepe 「付き合ってもないのに、一緒にクレープ食べないだろ」 s013:p0578 → bite → 「間違……っ！」; metal 栞 (river, 紅葉, 手鞠) 「それ温水、だけ」 s026:p0009–10, 「…………だ、黙れ」 (HYP self-signature); told Tk where Sk was; follows Tk alone (counter dependence); 5-channel contact; 「さ、誘ってから心配しろ」 s024:p0295; わたし in anger s024:p0194; first named direct address to Y s019:p0103; no 部長 vocative in V04; 「五回くらい、死ね！」.
- Yk: 赤点/補習/留年 threat; club ban; mother moved her to train; 県大会 100m 3位; 「特別扱いされるのは──ちょっと居心地悪い」 s026:p0215–19; 「２年生になったら、色々と決めなきゃ」 p0229; licenses N's care 「一人だと心細いの」 s021:p0141; hurt at exclusion; →Ti 馬ちゃん.
- Kj: rejected 8 boys (per Gon); ideal list = N (futon implied); monitoring/informs Y; follows N on Eve (whom she saw OPEN Sk vs Tm); 「今回ばかりは見守らせていただきます！」; 「お兄様には佳樹がいますよ」 s024:p0261; promotes N's dating; birthday productions; 腕枕 night.
- Hb: clumsy with tea; misreads N 「君は──恋をしているのだろう？」 s026:p0094; gets lost. Sa (new): 1st-yr treasurer, Hb's cousin, 僕, ひば姉, 「人前が苦手」; N label 「八奈見よりよっぽど女らしい」. Ko: 「もう少し正面から向き合ってあげれば良かった」. H: 「自分の気持ちは、早めにはっきりさせた方がいいぜ」 s033:p0218.
OPEN: whom Kj saw; pen; 間違えた; chapter-title 私 voice; Tm 部長 residue in narration; Ti's early 温水さん.
### W-U05 (V05 + BW-V05) — read §2–§7, §10. V05 = degraded witness (line-level locators s000–s002)
Kj volume. Non-N sections: council Intermission s000:p1304–1447; Y+Km Intermission s000:p2702–2799 (Y 「……なにそれ。私、知らないんだけど」 re N's Yk outing p2746–47; Km 「こ、ここんとこ部長、役立たずだし」 p2737); Gon+Kj Intermission s001:p0704–0763; Gon-focal grove insert s002:p0611–0735 (Kj profile 「成績優秀…走るのは少し苦手」 + fan club p0624–26; Gon 「自分の物にしたいんだら?!」 p0713–14, 「ヌクちゃんだってお兄様のこと大好きじゃん！」 p0717; Kj 「言えるわけないじゃん！　佳樹、妹だよ?!」 p0719, 「お兄様が好きな人は──男の人なんだもん！」 p0733–35); Monday greenhouse s002:p1184–1305 (Kj thought 「兄の将来。自分の将来」 p1281–85); Hm/Y bonus SS s002:p1601–1710 (Y 「最近どうも自分を女子扱いしないヤツが一人いる」 p1704–06).
- Kj: council 副会長 「先月から」 s000:p1570; outsider standing (Ti: 「初対面の集団で自然とリーダー役」 s002:p0563; Hb 「実に優秀」; Ti 「兄妹愛に心打たれました」 p0569). Agency/deception: calendar edit, photo uploads (knew she was followed), one outright lie 「お友達と勉強会をしてました」 s000:p1295; confessed exploitation 「お兄様に、このまま誤解していてもらおうと」 s002:p0945–46; motive 「もう少しだけ──お兄様に佳樹のことを見て欲しかった」 p0998; agenda for Gon (startle p1039–44). Anxieties: 「高校に入ってから学校の話をあまりしてくれない」 s001:p1141; 「ツワブキに入れても一緒にいられるのは１年だけ」 s002:p0703–05; 「本当に嬉しかった」 N made friends p0957–58 (counter to possessive-only). Fiction 『出来の悪い邦画みたい』 implied pregnancy (INF strong) 「──ずっと一緒だよ。兄さん。」 s001:p1355; 本命の妹チョコ s002:p1128–37; cheek kiss + 「お母さんには内緒ですね」 p1171–79; close 「これからもずーっと一緒ですよ──お兄様」 p1537. Feelings toward N UNRESOLVED: tilt slightly to (A) romantic-type at scene-argument level; self-description stays within (B) sibling/separation. Never self-applies 恋/異性 to N. Register: 佳樹 always; desu-masu to N even at high emotion; plain with Gon/橘; じゃん in quarrel; fiction 私/兄さん. Household: carries larger share of meals (INF); shared calendar/storage password-locked by her; physical routines (お兄様バッテリー, lap-sitting); poster of N in room; BW-V05 library card names lined up. Kj↔Gon quarrel and repair (友チョコ). Kj expected Am to refuse 橘.
- N: protective interventionism toward Kj, escalating surveillance (calendar, 豊川, 桃園中, bugs); 「お兄ちゃんそういうのは認めないんだけど！」 s000:p2286; constructed memory of becoming お兄ちゃん p2448–82 (SR of constructed memory); BW-V05 chose Tsuwabuki so Kj wouldn't follow (doubted 「うぬぼれ」). Acceptance: 「きっと幸運なことだと、そう思う」 s002:p0326–27; loneliness 「寂しさを感じてないと言ったら噓になる」 p1051–53; 「周りが勝手に決めつけちゃいけないよ」 p1076–77 (not applied to himself); 「積み重ね」 speech; 「正しいからって正解とは限らない」 p1084; 「お兄ちゃんは降参する他ないのだ」 p1182. 部長 conduct (自己紹介シート, 部誌作成体験, materials from 桜井); withholding (Ti tutoring from Y; Kj trouble from club 「他人に言うような話じゃない」). Km detects his lies: 「お前は噓をつくとき、いつも死んでる目が、キ、キラキラする」 s001:p1509–10. モヤモヤ at Km in bath s000:p3333–34; 「可愛──」 p3391. 「相当可愛いしモテる」 re Y s000:p1053. Others' reports of growth (H 「一学期のころに比べたら全然違う」; Y 「温水君、成長したね」). Sk 「知り合い以上、友達未満」. Growth vs reiteration = consolidation with relapses. Chocolate tally as chosen category (義理 given as such).
- Y: buys food for N unasked; shares/eats from packages; おぐらパン; 恵方巻 with 桜でんぶ N dislikes; counsel 「そっとしておこうよ」, 「あんまり反対するとさ…イザって時に相談できなくなっちゃう」 s001:p0673–74; self-theory 「相手の一番は変わっても、自分の一番がすぐに変わるわけじゃない」 s000:p1163–64; 縁切り power spot (object UNRES 「…………さあ？」); truffles self-bought; sphere at Hm's shared; ask 「先に言うことないかな」 s002:p0490, grievance = refused hand-feeding (N inference), 「全然私の欲しかった答えじゃないけど…伝わったよ」 p0514–15; 「私だって、君が巻きこんだ関係者なんだからね」 p0433; sharpness re N–Yk and N–Ti parallels sharpness over food/status (counter jealousy-only). Mother at 市役所. 私, zero あたし. 女子力 self-framing.
- Km: 副部長 logistics 「部室での対応が大切」 (N: 「うちの副部長、頼りになるな」 s001:p1521); club survival 「来年、新入生来なかったら、つ、潰れるぞ」 s001:p0115; offers to question Kj; proposes N's house as venue; near-mute with Kj then defects; red heart (cassis) OPEN A concealed gift / B leftover with Kj / C club-reconciliation; 「そ、そういうとこだぞ！」 re proximity s001:p1549; notices N's mood 「……い、妹さんとなにかあったのか」 s002:p1411; continued Tk's story without permission; 「姉歴、長いから」.
- Yk: 補習, 進級判定 at stake; 社会貢献活動 report helping 桃園中 track; instigates infiltration; memory insert 「あいつ、俺の名前知ってたんだな」 s000:p1868–70 vs BW-V05 「同じクラスの人だっけ」 (OPEN); 「借りはそのうちまとめて返すから」; counsel 「もう少し信用してあげなって」; notices N's mood.
- Gon (権藤アサミ): 桃園中 2-1 園芸部, tall, Mikawa dialect (feature list); never self-applies 好き to 橘; 「付き合いたいかと言ったら、違う」; 「心変わりするような聡は聡じゃないら？」; repair with Kj. 橘聡: 2-4 園芸部; confession to Am 「ずっと憧れてました！　ずっと好きでした！」; Am 「君の気持ちは嬉しいが私は教師だ」 + 「１４歳……あと４年か……」. Am: 桃園中 alumna; defended 橘 as child; flowers 「家の仏壇に」.
- As: memorised records, twin role-play, bugs, care for N, chocolate 「いつもお世話になっていますから」. Sk: 「悪い子……見つけた……」; selfie gift; 「そのゲーム……二人用」 → N proposes 二人で → 「うん……」 s002:p0020–27; 「君に……似てる」 of Kj. Ti: 「最近、私を避けていませんか？」; tutoring 取引; 「来年は生徒会長の選挙に出馬するつもり」 s002:p0578; nosebleeds BL; N narration 「チョロい」 (NP). 桜井: 夢子さん / 馬剃ちゃん (unexplained). Hb: 「馬剃君と志喜屋はそういう仲なのだろう？」. H: rumour report, 「どこかではっきりさせた方がいいぞ」.
- N's parents: both work; mother gave chocolate; painted Kj's nails; mother as household norm-holder (INF). Tk sat 5 universities; Tm borderline national.
### W-U06 (V06 + BW-V06) — read §2–§7, §9
Yk volume. Non-N: s017 Kj-focal (read N's search history; father bought clothes 『お兄様に似合う服』 at Kj's urging p0009; guessed Km as date p0023; Kj 「only wants to see her brother」 p0049); s020:p0805–0866 Tk-focal (寺井 favour; 「温水君を選ぶとは、いい趣味してるじゃない」 p0842; 「彼は誰のものでもないんだし」 p0844; Tk left council over 「男女関係」 p0848; 「…多分」 p0865); s021 Tk-focal (remorse; Sk 「一緒の布団」, 「……いけず」); s023:p0542–0639 Yk-focal dawn (Yk interior 「ただのエゴで。自分にすら分からない不確かな感情で」 p0561, 「なんでぬっくんなのか」 p0578; Km 「わ、私に、手伝わせろ」 p0586, 「友達、だから！」 p0593; Yk 「ぬっくんのことは友達として好きだけど、恋愛感情とかそういうのはないよ」 p0617, 「ガツガツこないから、つい安心して甘えちゃって」 p0622; Km denials p0627, p0635 comparative to Tm; Km interior never accessed); s026 Gon-focal (Kj 「お兄様がそろそろ心を決めたみたいなの」 p0019); s039 external (Kj–As alliance).
- Yk: declared date 「──じゃあ、ぬっくん。あたしとデートしよっか」 s012:p0131 (whispered, checked unobserved; 「デート」 performative s014:p0051); STEP memo from mother; 二人だけの帰宅部 s016:p0010–16; motive SR 「特別扱いされる側もちょっとだけ疲れるの」 s016:p0007, 「あたしがいなくなれば──みんなが上手くいくんだよ」 s020:p1029, 「一人じゃ怖いの」 p1037; self-restricting disposition, 4 sources incl. shrine 「あたしの願いが叶ったら、その分誰かの願いが消えちゃう気がして」/「だからあたしは──願わない」 s014:p0276–78 (disposition over development). 「あたしたちはね、どこかで負けるために走るんだよ」 s020:p1081. Race: N wins narrowly, 「──帰宅部、入りそこねたよ」 s034:p0047; 「本気だったよ」 SR. Outcome: both clubs, 中距離; 「全力でわがままになるよ」, 「部活以外の青春はいらない。欲しくない」, 「全国を獲るんだよ」, 「あたしから目を離すなって」 s036:p0017–29. Ay still: 「あいつより好きになれる人ができるまで──彼氏とかいいかなって」 s034:p0095; hair line 「２年もあれば、あたしの髪も伸びるかな」 p0101 → 「そんな未来もあったかなって、こと」 s036:p0009. Asked Y to leave them alone (R-002). Family: mother (アラサー look) STEP memo/miniskirt; sister ナギ 小6 「頭いい」; lives near N (nameplate s023:p0748–51). Mother 「……ひょっとして、君のことなのかな」 s023:p0791 (UNRES). 私 ×2 + poem 『トコトコトコ』 「怖いけど 君が泣いてるから走るんだ」. Yk→N UNRESOLVED (R nascent vs safe-friend dependence).
- N: answers emotional questions with roles (「俺は焼塩の友人で、文芸部の部長ですから」 s032:p0216–20; 「ただの友人です」); but at stairs first-person stake 「俺は陸上部のお前を個人的に応援してるから」/「ただの俺のワガママだ」 s020:p1057–59 (お前, plain—most intimate address); formal register as defence (「認知のゆがみ」; 「異性間だとそのように誤解されがちですが」); keigo when overwhelmed 「思わず敬語になる俺」 s012:p0203. Pre-empts romance readings 「これを恋愛フラグと思うほど初心ではない」 s012:p0185 → 「ガチデートだ」 p0222; 「１０回や２０回くらいドキッとした」 s020:p0121; 「誰も手が届かないくらい、魅力的で」 p1067. Unanswered self-questions 「──なぜ俺なんだ」 s020:p1040; ends 「焼塩檸檬という女を、俺はまだ全然知らない──」 s036:p0095; 「俺がもう少しだけ手を伸ばしたら」 p0094 HYP. Self-judgement 「これは卑怯な言葉だ」 s016:p0023; 「口だけの部外者が無責任に」. Withholding (date from Kj; Ay meeting 「……内緒だ」; star-sand purchase; own manuscript). Competence: 新歓 plan, first finished manuscript, declines 倉田 coaching, cooks for council, sews; Sa 「僕なら部員のためにここまでできないよ」; Tm 「上手くやってると思うぞ」; Tk 「温水部長」. Race time 15.2 trial; discounts win 「ハンデ付きですから。お情けですよ」 s036:p0124. Grades fell from 2nd term. 「まったく意識しないといえばウソになる」 re Hb. 「権威に弱い」.
- Km: initiative (corners Yk; declares publicly; 「ほっとくと、独りに、なる」 s023:p0743); care for N 「お前のことは──私に心配、させろ」 s020:p0402–14; drinks; runs to N with Tm's pass news crying 「ほ、本当に──よかった」 s023:p0303–31; 裾-grabs; 「浮気は今回だけ、だぞ」 (=退部 bet) s036:p0203–08; 「甲斐性なし」; Km→N UNRESOLVED (気になって; suppressed predicate p0632 vs explicit contrast to Tm). Stammer also in logistics. BW vocative 部長.
- Y: positional mobility (監視 at 蒲郡; 部内恋愛禁止 invented to Kj; coach then drops 「飽きてきたし」; probable 倉田 informant INF; joins Yk's side citing loneliness and N's デレデレ); 「むしろ私が温水君を振ったほうだよね」 s018:p0089; 「泣くときは私の胸、貸したげよっか」 s020:p0710; 一口 bid; 「私そういうんじゃないからね？」 s025:p0065–67; 「……毎日？」; reflection 「最初はちょっとつらかったけどさ。友達みんな優しくて、温水君も──」/「……ま、そんなに悪くなかったよ」 s028:p0065–69; H–Hm 「むしろ今が一番いい感じだし」 p0097 (counter pining). 恋人なんて作らない同盟 (s011:p0022). うちら. Y→Kj 妹ちゃん→佳樹ちゃん.
- Kj: belief N–Yk 「ついにお兄様、焼塩さんと結ばれたんですよね？」 s020:p0547 (embrace embellished, UNRES) → anticipated; 「尊重します」; aunt/mama ladder; BW April Fool 「血が繋がっていない」 s001:p0010; SS: returns bug №3 'by chance', bluffs, accepts As friendship; declined a boy's confession (As report). Kj→As 朝雲先輩.
- Tk: 「好きにしていいのよ。決めるのも、責任とるのも自分なんだから」 s020:p0855; 「ワンチャンあるかもよ？」→「適当に言った」 s030:p0052–63; passed 名愛学院 経営学科 after 5 failures. Tm: passed national; wanted N as 副部長 for Km; 第2ボタン; 「温水、みんなのこと頼んだぞ」.
- Ti: phone/LINE; objects to given name; arranges Hb coaching; 温×虎 = N×Hb fandom 「現実と区別はついてますので！」 s020:p0667; binned phone to hide photo of N. Hb: 「私が好きでやっていることだ」; 「興味がないと言ったらウソになる」 re Yk choosing N; secretly paced N; middle-school 陸上; farm, unlocked house. Sk: 2am with N without contacts 「見られると……はずかしい」; 「誰にでも……優しいんだね」 s032:p0222; 「……だっこ」; 「私の時も……頑張ってくれた……から……」. 倉田 (女子陸 部長): 「あの子の一番のファンは私だからね」. 寺井 (ex-captain). Ay 「ちょっと妬けるけど」.
### W-U07 (V07 + BW-V07) — read §2–§10
Rico volume. Non-N: s015 (Kj 1-F infiltration), s023 (cause of Y/Km collapse; Rico 「表情をいつもの笑顔に切りかえる」 p0011; Rico→Y 「八奈見先輩と私、似てるのかな」 p0014), s027 adults' dinner (みのり 「私、しあわせ者です」 p0008; 「準備は──終わっています」 p0025; Am 「２８歳」 p0022), s041 Kj→Gon SS (「ふさわしくない」, 「かぶってる」, 「あの人でいいなら佳樹でも──」 p0041 cut; Gon 「これ以上はいけない」). BW-V07 3P N-absent. Non-N narrators borrow N's tsukkomi register (R-003) — perspective, not neutral.
- Rico (new): 1-E self-intro s012:p0209 vs 1-F elsewhere (UNRES, probable slip). Ko report: isolated, 「すっごくシスコン」, 「温水君に似てるところがある」, 停学中. Family: sister みのり 10 yrs older (「自分にはママが二人いるって思いこんでいた」 s018:p0051), parents late; grandfather → 時代小説; savings 「１００万円はあります」. Self-presentation pre-empting reputation 「あざとい女だって言われちゃいますね」 s022:p0003; 「私、こんな女なんです」 s034:p0020. Attachment to 田中 SR in tears 「私が先に生まれていたら。田中先生のこと、なんて呼んでいたのかなって」 s018:p0110; 「お兄ちゃんだったのに田中先生になっちゃって」 p0148; 「物心ついてから１０年以上、隠してきた」 s034:p0052; love for sister avowed. Agency: 5 plans, lock tool, 松竹梅 envelopes, used dress, forged photographer card, bears costs (+2kg; wig). Collapse register: plain childlike ～だもん, わたし, 「大嫌い……嫌い……キライ」 s018:p0148–62. Calculation question: N 「この女はすべて計算づくなのだ」 s039:p0140 (face-saving); best desc = habitual performance layered over sincere attachments; capable risk-tolerant planner (U-002). Trajectory: 「……無理なのも分かってますし」 s020:p0209 → 「ひとつ叶えれば、もうひとつ叶えたくなって」 s034:p0016 → 「二人の幸せを壊す気はないんです」 p0041 → bouquet drops → 「……待ちますよ、私」/「隠し通してみせます」 p0050–52 → N summary 「恋心を隠したまま、よい子の義妹でいる」 s038:p0033 (NARR) → 「お姉ちゃんには勝てませんね。この先、手ごわそうです」 s039:p0162. H1 best fit: concealed persistence within accepted kin role. 初めて lexeme. Rico→N: staged 独り占め; 「責任、とってくださいね」; kiss offer s036:p0065 declined 「あ、はい……しないです」 s038:p0007; 「意気地なし、ですね」 s038:p0020 (turns own 「意気地がなくて」 s034:p0020); 「お兄ちゃんになってくれたら」 s039:p0174 → Kj standoff 「お兄様の妹は佳樹だけ」. Rico→N 部長さん always; terms for 田中 (お兄ちゃん→田中先生→お義兄さん; no vocative). Rico self 私 (わたし once mixed). Embedded 『夕暮れ長屋の始末人』 (sister-analogue killed; INF mapping).
- N: 2-C; withholding carried (SD-card threat; 「今じゃないって、気付いてもらえたのかな」 s038:p0106; 「詳細は省くが」); initiative under risk (deduces staging; measures lectern; spare clothes 「予想というより覚悟していた」 s032:p0074; reasons way to Rico's room); self-exculpating 「決して、脅されたから後輩を売るわけではない。決して」 s018:p0281; 物足りなさ ×2 (Yk different class; Km managing without him); V01 memory 「八奈見を拒絶して──傷つけた記憶」 s026:p0522–24; 君 to Rico only at confrontation; 「こんな女を俺は知っていたはずだ…自分より相手の幸せを考える。そんな女たちを」 s034:p0025–28; 「俺は今の自分を信じない」 s038:p0112 (先送り philosophy: maturity vs avoidance H7). 「多少は心揺れる」 re Rico s039:p0152. Cycles; parents learned of training.
- Y: 「八奈見杏菜１６歳」; suspicion of Rico → cries for her s020:p0003 → identification 「一年前の私を見てるみたい」 s026:p0292 → diet sacrifice (−3kg) and drops disguise-voice s034:p0107–08. 草介 retrospective 「草介に告っても振られることが分かってて…踏みこめなかった」/「私は納得してるし、後悔なんてしてないから」 s026:p0300–02; 「草介と違って、ぜんぜん小さいや」 joke. Written denial of dating N inside 面談記録 citing nonexistent rule. Blazer over sleeping N s038:p0027; zip trust 「みんなには知られたくない」 s038:p0046–60; 「手を出したの？」. H6 OPEN. Ramen promise from N. Friend 新菜 (キリノキ 演劇部): 「温水さん？　へえ、君なんだー」 s026:p0429 (Y mentioned N). No あたし. Father's jelly gifts.
- Km: 2-C; club-room complicity with N (joint shrug; knows his hidden sweets); head-pat request; 「ば、馬鹿……」; defends Rico steadily s020:p0034–38 (initiative hers; N's agreement flagged as lie); covert venue logging; public diversion (runaway cat) at climax; 仮廃部 attributed to her = N's hearsay; development graded (INF). Vocative 部長 once s024:p0056 (paired with Y). Library ¥5,000 card; 3年 図書委員 exchange.
- Yk: different class; overwork; 県予選→東海; 「微妙にぎこちない時期があった。理由は分からない」 s028:p0114–15 UNRES; showers at N's.
- Kj: 中3; 「佳樹はツワブキ高校を受験します」 reframed as own wish s026:p0003–13; covert ops (1-F, venue scout, boy disguise); 「おはようから、おやすみまで」; 「お兄様と結婚式挙げたいです」 s024:p0404; Rico-specific opposition (endorses Yk, Km, Y as partners s041:p0025); H5 (b)+(c) OPEN.
- Hb: 「かなわぬ恋に身を焦がしたことくらいある」 s024:p0423; 「一人の乙女だ…ウェディングドレスに憧れもある」 s026:p0336 (object unnamed); 受験 per Rico; Hb→Rico 「さらいたいくらいだ」. Sa makes Hb's bento daily s024:p0011; nightly apology calls. Ti: 2-F = 田中's homeroom; dossier; 「秘密を共有するのも──悪くない」; 「温水さんも水臭いです」. Sk: fiancée role; 「敬語……ダメ……」; chapel kiss question. As runs caper; apologises re Kj. Ko: 「私、男友達はいないの」; attends wedding; 家庭訪問. Am 28 (vs unlocated 26). 田中: 国語, 3rd year, ex-顧問, rumour, 「君みたいな子がリコちゃんの彼氏でよかった」 「言い聞かせるように」 s024:p0538–39 (awareness UNRES). みのり: bouquet in photo (knowledge OPEN H3).
### W-U08 (SSS, 44 works, all year 1) — read §2–§8, §12
44 works: 30 N1, 11 3P (s013 Kj, s015 Y/Yk, s017, s032 Y, s043 Y/Hm, s044 Ti/Sk, s057 Ti, s072 Kj/Gon, s073 Km/Kj, s083 夕子-focal, s084 Ti/Sk/Hb), 3 mixed. On-page works: Y 22; Km 16; Yk 15; Kj 13; Sk 5; Ti 4; Tk 3; Gon 2; Hm 2; H 1; Hb 1; Tm 1; Rico 0. 3P narrator not neutral (series label; focaliser naming). Adds texture, no declaration/pairing; no carried item settled.
- N: self-image friendless (「友達いなかったんで」 s086:p0015) vs provision (daifuku to Km; bread/cooking for Y; Kj & Gon). Counter "gentle": one-upmanship (矢場とん s021:p0031); resale scheme rebuked by Km 「さ、最低、だな」 s034:p0017; crude teasing of Km s037:p0039; pushes Tk to study 「俺たちと一緒に卒業するのもいいかもしれませんよ」 s086:p0031. Privacy tact s060:p0032. Admissions: 「一瞬八奈見に見惚れていた」 s023:p0024; shock at Km's fake bf self-attributed to 「先を越された」 s088:p0099 (OPEN; "jealousy" rejected as import); jabs at Y's prospects 「こいつに彼氏ができる日はまだ遠そうだ」 s063:p0214; 「楽なので」 s082:p0048 (habitual caretaking). Bookshop rounds 精文館 「週三」, lunch money cut for books; 「文庫本より重い物を持たない主義」; stamp collection (father's work abroad); 漢検５級 「小６で」 s066:p0022; likes ピーマン. お兄ちゃん only toward Kj; 「──シスコンではない」.
- Y: food central in ~15/22; local cheap (スガキヤ, コンドーパン); 「温水君の分だし」 charges loss to N. 草介: 「好きな人に可愛くないとこ見せたくないし」 s015:p0038; 「私とは１２年間、なにもなかったのに?!」 s027:p0036; ranking scheme s045:p0028; 「振られたからって、いつまでもそれにとらわれる私じゃないの」 s039:p0023 (contradicted by story design). Family: 「私一人っ子だから」 s031:p0022; mother drives; 父さん's jam packets, pachinko sweets; relatives 豊川, cousin 大宮. Sarcastic です/ます under face-threat 「太ってません」; 「汗でにじんで読めないだけです！ 私こう見えて漢検５級持ってるし！」 s066:p0021. Peer group ごっちん/ネギちゃん; 「清い私は男子といちゃついたりしません」. あたし ×2 casual/indignant (s027:p0074; s066:p0024) weakens "emotional slip" reading. Prize-seeking; ペア食事券 lottery s039:p0063 (pair unstated). s043 unwitnessed Y–Hm reciprocal face-work counters N's 「親友という設定だが、俺はまだ信じていない」 s091:p0059. 「メロメロ」 claim s049:p0026.
- Yk: body-unselfconscious (not teasing): changing, unbuttoning N's shirt s036, window; 「あたしの水着見る？」 = literal uptake of gossip s030:p0038–41; track girls read N–Yk as couple, Yk 「違う違う。ただのぬっくんだよ」 s030:p0027. Family: grandmother's soap; mother 焼塩夕子 専業主婦 (s083 3P 夕子-focal; 「親子の間といえども──触れてはいけないものがある」 p0050); Yk→mother ママ; ナギ 「今度中学に上がる」. Birthday error two layers (s070). Runs everywhere (10km to 豊川); February 「デート」 with 「ただの友達」 partner unnamed s083:p0020–26.
- Km: 死ね 5 tokens (embarrassment mostly; s037 rebuke of crude remark); principled frugality 「安いか、否か──そ、それだけだ」 s034:p0020; unspent 図書カード; make-up primer s060:p0030 (private appearance work); instrumental (push N to buy vol.1); typed fluent 『ジャージとかでいいから、普通の服はないの？』 s073:p0011; dispatches N to Yk's s082:p0003; cat baby-talk; loaches; grandmother 和菓子; 「おじさん」 図書カード. 部長 vocative (s088 = BW-V06) situational group usage.
- Kj: covert presence (V01 camp s013; perfume tracking s054; rally s069–070 Phantom Kj (A) favoured); binding talk under joke frame 「お兄様もこんなふうに縛れればいいのにね」→「冗談だよ」→「冗談なのに」 s072:p0022–32; 「１８歳になってから、お嫁さんに」 s088:p0018; 「暫定彼女」 s091:p0062; stance best = curation/gatekeeping (grades girls s013; 『これからもお兄様のこと、お願いしますね』 s073; binds Y via cooking s085); celebrates N's first female friend 「ようやくお友達が」 s013:p0004 (counter jealousy). Bonsai from Gon. 「お兄様１６歳の記録集」. Plain with Gon.
- Sk: 「君の手……あったかい……」 s077:p0045 (literal referent shake; narrator hedges 「微笑んだ──ような気がした」); teases Ti (bra); planted 中庭 roses per N's 手帳; 桃のシェイク. Ti: hidden BL; asks not to be called given name s079:p0018 → N 馬剃さん aloud; 「やれやれ」; hyper-correct keigo. Hb: misread pairing Sk–Ti 「嗜好は尊重」; masculine-formal 「みなまで言うな」; 布団 for a baseball team. Tk: protective of Km; Nagoya; 「あなたの先輩」; s088 coda Tk alone (噓がホントに). Gon densest Mikawa (「はよ行こまい」; 「任せときん！」); 私. H: elder sister 美琴; wakeboarding. 利根 弓道部 部長 minor.
Money pervasive across characters (S-023).
### W-U09 (V08 + BW-V08) — read §2–§10
Ti volume (election). Non-N: s019 Sa-focal (「彼女のいない生徒会には興味はない」 p0020; 小春 call p0043–47; Hb file p0053), s025 Hm-focal (Y composure; 「むしろ私が振った側だよね」 p0038; 「気にしてなんかないよ……？」 p0067 article-linked), s035 Hb/Sk (Hb 「とうの昔にすんだ話だ」 p0029; Sk 「少しずつ」; Sk cheek-kiss request p0072), s041 Sa-focal analepsis (Ay plans to help N's love life; 「温水に他に好きな相手がいる」 p0018 derived premise; Sa chooses tact). BW-V08 prolepsis 「この１か月後…告白されることになる」 s001:p0149.
- Ti: motive SR 「自分の力で生徒会長に」 s028:p0399; 「対等な友人」 p0269; admitted 色仕掛け p0244; 「あなたが欲しいんですっ！」 s011:p0068; 「私だけを推してくれませんか」 s028:p0286; 「私に足りないものが、あなたの中にある」 p0271; face-work: 「ここにいるのは、生徒会ではなく私です」 s020:p0073; 道重さん vs おばちゃん; あなた for leverage; 「別に怒ってはいませんよ」. Grades disclosed on stage 「赤点を回避するのでやっと」 s032:p0222. Given-name rule → play → privilege; 「人前で」 s034:p0004; 「温水さんなら構いませんよ」 s039:p0207. Confession: お題 「好きな人」; 「温水さん、好きです」 s036:p0515; 「もちろん恋愛的な意味です」 s038:p0004; accepts N's 友達 → 「まずは友達から始めませんか？」 p0038; 「早いうちに、私を好きになったほうがいいですよ？」 p0059. Jealousy cue 「ここにいる私より、先輩のこと考えているんですね」 s036:p0475. Coffee adopted 「温水さんが好きなら」 s028:p0295. Per Sa: defended ostracised former bully. Home: 3F 和室, closed badge shop, brother 貴司 (Ti→貴司 あなた), cat ears. あら at leverage. Anime disclaimer PERF vs CHG OPEN. BW: secret 古文 tutoring, 活用表 on hands; 「勘違いしないでください」.
- N: selective acuity (Ti's coffee dislike, perfumes, Yk race history); misreadings frequent but not uniform (s022:p0144 registers/discounts Km date-reading). Refuses 推薦人 twice; half-agrees 「同情と自己弁護にも似た、よくない感情」 s020:p0068; commits after 「私だけを推して」 on costume condition 「負ける勝負はしたくない」; 「ＮＯと言える男」 (VP post, honoured s036:p0482) after recalling Km. Chosen loyalty 「俺も当事者でなければ桜井君に投票していただろう」 s032:p0094. Speech 私→俺 「俺は、俺だけは彼女を推す」 s032:p0098–99. Reply: intent yes narrated s038:p0012; says 「馬剃さんのこと友達だと思ってたから」 p0015; 「……俺、なに言ってるんだ」; 「胸が痛んだ」; 「初めてだから」 p0021; regret s039:p0005–08. 人影 s039:p0281 (withheld 2 layers; candidates Y/Sk/Km/Yk/none unranked). Retrospective audit 「わりと俺、ろくでもないことしてないか……？」 s039:p0106; Ti's charge 「思わせぶり」 s024:p0168 (Km nods). Self-serving 「弟妹連れということは、俺も強くは𠮟られまい」. Childhood self-opacity memory s022:p0311–15. 妬いてる denied → 疎外感 s039:p0254–56 (SD). 「彼女ができる寸前までいった男」 vanity. Bird lore. Plays seriously with children; お兄ちゃん to 陽奈; 「知花お姉ちゃん」. N→Ti spoken 馬剃さん unmarked, given name marked/teasing.
- Y: backs 桜井 (power, system kitchen, 「恩を着せられる」; Hm rival 「温水君への当てつけ」); 振った側 standing account (V06 precedent; ground V01:s037); tracking N–Ti (stapler 「カチン」; 「なんで二人が一緒に帰るの？」 s039:p0187–88; 「下の名前で呼ぶんだ？　へーえ」 p0217; 「名字に『さん』付けなのに」 first thematisation; 「不純」 p0222; 「女の敵だね」 p0291); お食べ maternal register s030:p0139, p0154; prepays N 500円; ironic teineigo 「こぼしませんが？」, 「つきあっていませんが？」; rice speech 「ごま塩君」 deniable dig; 「送りこんだ」 Rico; 「あのころの私とは違う」 SR CHG. Serial 『君におはよう』 ××君 「私だけ」 p0080 HYP. Y→N Mix.
- Km: 「信用してないけど、信じてる」 s024:p0037 ground 「一緒にいてくれるって言った、から」 p0039 (→ V03 promise, club reading favoured); siblings weekend (進 小4 saves for 3段ベッド; 陽奈 ~4; dolls); clothes chosen day before (per 進); eats nothing feeding 陽奈; 「今日は俺がお父さん」 → 「……ば、馬鹿」; 「お前は──恋をしたことあるか？」 → 「しっ、死ね！　いま、ここで！」 s039:p0019–22; 死ね audience-calibrated (truncated before 陽奈); 「あの女」 re Ti; 「浮気者」; copier 「いつも以上に目が死んでるぞ」; not writing; drafted lift substitute and faints; 「とーへんぼく」 (進). Not all turns stuttered. Father's 急な仕事.
- Yk: 東海 1500m win; 3000m; 2-E; 「ふーん」/「怒ってないけど？」 s014:p0004–10 (jealousy / fairness / Km-proxy); habitual showers at N's 「よくうちでシャワー浴びてく」 s012:p0289; 「全国獲ったらハグしてもらおっかな」 s039:p0129. N stands and shouts her name 「自分でも分からない」 s028:p0066–67; N classes V06 outing as デート s022:p0250.
- Rico: 部長さん always; 「……部長さんにだけ、ですよ？」 duplicated to 田中; 「都合のいい女ですよ？」; ticket slip; 白票; joins council at Ti's request; 1-E (s036).
- Sa: interior re Hb; 「自分でも、こんなにあきらめが悪いなんて」 s022:p0065; recommended Ti; VP; chosen tact. Sk: independence practice (buses, bicycle at night); 「少しずつ」; podium takeover revealing Sa recommended Ti; 「まだ子供」; 「勝たせてあげて」; 「──女の敵」 whisper; rescue embrace. Hb: to Tokyo (per Sa). Kj: covert knowledge 「お兄様のことならなんでも知ってます」; 受験 study; night bed incident (N's reading). Ay: not a truth-teller. Am 「２８歳。魂の叫び」. Tk: ex-VP 応援演説 only.

### W-U10 (V08_5 + BW-V08_5)
- Structure: 20 works; 7 N1, 13 3P; non-N focalisers new: As, ナギ, 恋川, 新菜, H, Tm(frag). W11 = yr1 antecedent (dispositions not development). R-011 focal withholding: no Yk/Km interior about N anywhere; [REVISION NOTE: R-011 is V08.5-scoped; see body §5 X-01 and review CA-SR-021] Rico/Sk/Sa no FI.
- N: parents 「できるだけ遠くに行け」 (s033:p0101 OR via N); 「進学して家を出ようかなって」 s035:p0031 (tentative). 友達 formula re Ti x2 (s032:p0028; s044:p0412) + private 'answer due' (s032:p0082; s044:p0414). Deferral attributed to Ti s010:p0005, s032:p0083 (NP self-exculpation; UNRES). Attentions to Y: 常備菓子 s010:p0322; やきぶた s039:p0072; もなか home souvenir s048:p0105 (Y's over-reading p0119). 「脈打つ心臓」 s039:p0099 comic; 「悪くない…打ち消した」 s033:p0245. BW p0138 intrusive tracing proposal; Km kicks. N→Yk 「たしかになにかの感情がある」 s035:p0113-0114. Spoken 馬剃さん only; Ti 「最近下の名前で呼んでくれませんね」 s010:p0032. Declines council s044:p0418; 文芸部.
- Ti: BW p0072-0080 16, 163cm; W4 apology to Km s018:p0095-0102 (sequel to V03 部長会 V03:s035:p0577-0598); FI 「同じ人を見つめている」 s018:p0129; council errand. 「振られちゃいました」 s010:p0030.
- Y: W11 yr1 baseline (wakes H, eats at 袴田 table; 「一歩踏み出す」 s030:p0154-0155). Sa OR motive 「温水君を分からせてやりたい」 s032:p0022. Asks N re Ti s044:p0393; 「うちらは邪魔しちゃいけない」 p0400. 「私が面倒見てあげないと」 s015:p0041 ↔ N 「八奈見係」 s039:p0101 (reciprocal custodianship R-008). 「それはダイエット中だったんです」 s015:p0035 (FI minimising grief). W20 「私、なにやってんだろ」 s048:p0031; pockets もなか p0123-0125. Denials 「そういうんじゃないけどさ」 s013:p0017; s046:p0043. 0 あたし. 「八奈見ちゃん、ここにいますが」 s044:p0095 polite-negation retort (S-003). Couldn't afford もなか s048:p0103. Father's UK venture (neighbours' voice s030:p0005-0007).
- Km: Tokyo consideration to Tm only 「私立は無理」 s033:p0175; 「ここだけの、話」 p0177; Km-focal 「かつて好きだった」 Tm p0181. Speaks aloud to Hm 「イヤじゃ、ない」 s024:p0046; phone text unstuttered s024:p0015-0035. Covert mediation for Yk via Ay s012:p0029, p0042. Refuses Ti visit 「それはやめとく」 s018:p0132; silence at 「温水さん、ですか？」 p0109 (D2 OPEN). Household: 3パック s024:p0031; cooks for siblings s033:p0302-0303. On N: 「女にだらしない」 to Tm s033:p0160; 「副部長、だし」 p0164. Km→Ti 馬剃さん (Δ). 死ね x2 + BW x1.
- Yk: 駅伝 schools s035:p0036; 「もうちょっとだけ──子供でいたいな」 p0049. 「浮気だよ」 s035:p0131-0133; card p0072-0084; 「ぬっくん、誘おっかな」 s046:p0054 / 「行かないけどね」 s048:p0007 / 「あとになって慌てても知らないよ」 p0009 — lean catalyst (c). Self-exclusion 「ぬっくんには、小鞠ちゃんと八奈ちゃんがいる」 s035:p0118. 歯ブラシ pretext s033:p0409 (strong INF). Bed naps s044:p0330 (empty-bed only). Interior only re Ay 「あたしのことを──好きだった」 s012:p0049. ナギ 12, sibling care both ways s022. All あたし Yk's.
- Rico: 書記; 「付きあっちゃえば相手のことが好きになるタイプ」 s036:p0060; 「好きになる順番が違うだけ」 p0063; BW 「おじいちゃんっ子」 p0418. Ko OR 「傷つきやすい」 s023:p0127. 「いい子の私でいるのは──少しだけ疲れます」 s023:p0245 (→田中/family). 「秘密は握ったままのほうが、主導権を握れます」 s023:p0263. Kitchen: エシレ s036:p0050-0056. Kj FI hostile 「この女を野放しに」 s038:p0008. Contact exchange contradiction V08:s016:p0185 vs s038:p0006-0012 OPEN.
- Kj: 副会長 BW p0324; 検索履歴 s020:p0253 (Gon FI), s044:p0346; 「睡眠周期は把握済み」 BW p0343; W10 Kj-focal 職場体験 at Sk's shop; 「バレンタインデーのころのままじゃない」 s027:p0078 (verify speaker); collusion with As vs 恋川 W17; 「高い材料をそろえて見栄を張っても」 s044:p0108; bath refill s044:p0250-0253; bath ban since middle school p0217; 「（約１名除く）」 s044:p0303/p0358 OPEN.
- Others: Hb W18 3P (withdrawal s041:p0017; 「かつての想いと感情は、ここに置いていく」 s043:p0015; HYP referent; archaic self-talk s043:p0013 vs 「母さんこそどうしたの」 p0023; disputes 「女の子だから」 p0030-0031). Sa: 小春 since elementary s032:p0054-0065; 「付きあうって、いいことばかりじゃない」 p0075. Sk: family 園芸店 s025:p0038; 「私のこと……なにか言ってた……？」 s027:p0048; no FI. As: 2-E; W6 FI; protective coercion. 恋川 (new, 2-A, 新聞部, paid election coverage). Tm 「可愛い後輩」; 娘婿 dilemma. Gon: unconfessed feeling for 橘 by choice s025:p0007-0010. H yr1 FI 「都合よく言い分ける自分」 s030:p0177; 「無理すること、ないと思うぜ」 p0157. Hm: transferred 「去年の５月」 BW p0436; FI effortful sociability s024:p0033. Am/Ko: Ko stabbed at 成人式 s016:p0079; Ko's dashi お粥. 田中 oblivious warm; みのり 部長さん probe s023:p0201.

### W-U11 (BW-ARTWORKS; REF-ARTWORKS paratext only)
- One N1 short; historical present; after 24 Jun, answer pending. Council of three p0005; Hb & Sk 「引退したはずの」 p0010.
- N: 「プライベートな秘密」 気を遣う p0007; 「色々と難しい時期なのだ」 p0058 (refuses Sk's button offer → counterexample to unrestrained gaze); comic lie 「もちろん偶然だ」 p0074 vs narration 「見てました」 p0087; apology 「あ、ごめん。嫌だったよね」 p0100 presumes Ti's feeling (mild counter-instance to consent principle CA-CL-U01-022); smartphone-only camera p0038; plain to Ti, です/ます to seniors. N→Ti spoken nameless; 馬剃さん as reference p0059.
- Ti: maxims 「問題は気持ちです」 p0039, 「──瞬間なんです」 p0018; admiration Hb 「あふれるオーラ」 p0020; fluster stutter p0025; truncation 「その、温水さんなら──」 p0028 UNRES; focus audit / retake p0080; staged privacy (low-mod INF) p0096-0097; closing 「二人の時だけでお願いします」 p0102 — re-scopes from act to audience (corrects N's 嫌 attribution); rule→play→privilege pattern V08:s034:p0004 → V08:s039:p0207 → BWA. Ranking privilege ≥ teasing > boundary; motive UNRES; no Ti interior. Ti→N 温水さん x7.
- Hb: 我々; 「うむ、それがいい」 p0032; 「なかなかいいではないか」 p0066; バサリ gesture; disciplines Sk 「志喜屋、そのくらいにしておけ」 p0030; 天愛星君 continued.
- Sk: ellipsis in every line; 補給 affection to Ti p0021; 「残りは……後で……」 p0031; teasing.

### W-U12 (V09 + BW-V09)
- Structure: 4 敗目, 3 Intermissions, coda s041 (last story line: Sa's unheard 「これでいいんだよね、ひば姉」 s041:p0048). Heaviest 3P load. Last N line spoken 「このままじゃいけないよな……」 s039:p0124 (referent INF moderate: Ti cued p0123; rivals general/Y).
- N: mediator→pusher 「ちゃんとしてこいよ」 s036:p0055; refuses hotel s028:p0631-0645; explicit lie to Kj 「桜井君だよ」 s024:p0034 + 口裏合わせ p0043; selective obtuseness re Y (s028:p0680-0689, p0713-0721) vs acuity on 小春 (p0639-0641), Hb foreknowledge s030:p0058; 「八奈見と進路の話はしたことがない」 s028:p0010; Ti grade 「人間的な好意と親しみ」 s016:p0019; pending answer s014:p0208, s034:p0243; BW 「結構肉付きよかったよな」 p0282 dismissed p0283. N→Y: 「胸が詰まって」 s028:p0475; 「一瞬目を奪われた」 s020:p0527; 角砂糖 「八奈見用」 s036:p0014-0015; proactive denials s020:p0605 etc. 「男女の間の肩書きに、どれだけの意味」 s038:p0070-0071. Sk: N's unspoken 「──もう少しだけ。」 s034:p0059.
- Y: 「温水君は私のなんですけどっ?!」 s028:p0672; disclaimed 「そういう意味じゃなくて」 p0676; 「よくないよ?!」 p0692; 「うちらそういうんじゃないからね？」 p0726 — not withdrawn. Famires 「心に栄養」 p0717; 「なんでここで桜井君の話なの?!」 p0715. Test 「私に会うなって言われたらどうする？」 s028:p0469. Dream/small light s022:p0046-0066 (dream withheld p0096-0101). Kicks s032 x4 (only p0043 after Ti praise). Intercepts Ti spoon 「バクリ」 s034:p0080. Feeds everyone; N→Y 「はい、これお食べ」 s020:p0181. BW 「温水君も男の子だねー」 p0263. 「〜ませんが」 frequent (s012:p0079; s028:p0663, p0720); joint 「「違いますが」」 s012:p0089-0090. 小春ちゃん on invitation s012:p0131-0133. Sa: Y 「いたって好きになるでしょ？」 s028:p0493. Apologises to Sa quickly s028:p0426-0427.
- Ti: 「……少し妬いちゃいました」 s016:p0056; 「温水さんと会いたかったんです」 p0066 (private SR); public score-keeping 「あら、」 s014:p0091-0107; hears invitation s030:p0083-0090; yukata s032:p0037; one spoon gesture s034:p0076-0077; throat-sweet pretext p0236-0241; BW 「……八奈見さんの、次」 p0034; 「はみだしませんがっ?!」 p0056; name てぃあら (non-ruby witnesses). Ti–Y leave together s034:p0011-0013.
- Km: new place among Y and Hm s026:p0044-0046; NP 「──前回の合宿で、小鞠の恋は終わった」 s039:p0102; 「一番変わったのは…こいつ」 p0103; unstuttered 「もう一本、いくぞ」 p0108; 死ね x5+1; Tokyo still unknown to N; N misreads secrecy as 抜け駆け s028:p0007.
- Yk: shampoo/「──一緒の匂いだね」 s039:p0029; インターハイ s039:p0088; no Yk-focal; As FI 「焼塩の気持ちが定まるまでは…ぬるま湯」 s024:p0157-0159 (As's inference). Lipstick s038:p0049-0052 loose end.
- Rico: role 和彦さん s016:p0089-0091; 「私と同じ匂いになっちゃえ」 s039:p0046; rivalry with Kj p0049-0053; class 1-E (own statements V07:s012:p0209; V08:s036:p0120) vs 1-F (others) UNRES.
- Kj: prediction 「お兄様に恋をするんです！」 s028:p0071-0075 is about 小春 (misattribution trap); ginger-honey s014:p0167-0185; lied to by N.
- Sk: 「私……誘われて……ない……」 s034:p0042; clings to Ti BW9:p0204-0208; lipstick source INF.
- Sa: active — detects ruse s020:p0795-0801; 韮澤 leverage s028:p0199-0240; declarations to 小春 s020:p0672, s034:p0290-0298, s036:p0034; NP 「──ずっと好きだった、ひばり。」 s038:p0031; dream to return to Toyohashi s036:p0229-0235; 「話すのはひばりが初めてだよ」 s036:p0227; s041 FI 「本当になればそれでいい」 p0047; 大根の煮物 for N s016:p0238. Address ひば姉⇄ひばり; Hb 「明日の朝まで──私をひば姉と呼ばないで」 s038:p0027.
- Hb: 「その先も戻ってこない」 s016:p0342 revised 「いつかは笑って戻ってこれる日が」 s038:p0021; 「その時まで、預かってくれないか」 p0023; SR 「弘人のことが好きって言えなかった」 s036:p0251; FI 「心細さに弘人を求め、その気持ちを利用した」 s036:p0103; persona demanded s034:p0280 (Sa-focal); pan fire teaching Kj s016:p0265-0279; 迷惑料 s030:p0063; 「小春のことが好き」 s038:p0001. Referent of V08.5 想い = Sa, INF strong.
- 小春: アヤメ 2年 council s012:p0116; 既成事実 request s012:p0152; runs away to N's; laundry/sock s028:p0043-0047; 冷やし中華 「うちでは定番」 p0272; offers herself as 「罰」 s028:p0769; false alibi s036:p0113-0117 (INF strong); 偽物 s041:p0026; 「別れよう！」 s034:p0381; 「……ゴメンね、弘人」 p0385; ヒロくん→弘人 s034:p0299; 3P child focal passages s029, s034:p0341-0349. Rainy night UNRES unranked.
