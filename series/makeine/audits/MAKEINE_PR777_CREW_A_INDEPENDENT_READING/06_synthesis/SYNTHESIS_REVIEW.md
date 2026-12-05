# Crew A — Independent critical review of synthesis deliverables C, D, E

Crew-A identifiers carry no canonical repository authority. Review IDs: CA-SR-NNN (verdicts), CA-SR-A-NN (anchors),
CA-SR-X-NN (cross-document contradictions), CA-SR-O-NN (omissions).

## 0. Reviewer identity, exposure and coverage

- **Model:** Claude Opus 5.5 (`claude-opus-5-5`), Claude Code subagent, fresh context, reasoning class DEEP_SYNTHESIS.
  Same model family as every Crew-A participant (unit principals, specialists, reviewers, the three synthesis authors);
  this review is therefore *context-independent*, not *model-independent*. Shared blind spots are possible.
- **Exposure (honest).** I have general training-data familiarity with 負けヒロインが多すぎる！: the premise, the principal
  cast's names and rough roles, the broad shape of the 2024 anime's first season and of early volumes, and some
  fandom-level knowledge of character pairings and romantic expectations. I do not have reliable recall of V06–V09
  plot detail. I did not use any of it as evidence; where I noticed that a synthesis claim "felt right" from outside
  knowledge, I re-checked it against the reading copies or the unit records rather than accepting it. No web, no git,
  nothing under `<LOCAL_ANALYSIS_ROOT>\`, no Crew-B material, no PR #777.
- **Barrier compliance.** Opened only: `PARTICIPANT_BRIEF.md`, `tools/SYNTHESIS_PROMPTS.md`, the three deliverables,
  `05_cumulative/*.md`, `A_SOURCE_AND_EXECUTION_MANIFEST.md`, `04_units/<DIR>/UNIT_RECORD.md` (and REVIEW.md where a
  disposition needed checking), and exact-path reading copies `02_reading/<KEY>/part*.txt` for anchor checks. No root
  listings of `02_reading/`, `01_extraction/` or `04_units/` (unit directory contents were listed only by exact
  sub-directory name).
- **Coverage (stated honestly).** The three deliverables total ~438 KB; the unit records ~860 KB. I did not read all of
  either end to end. Method: (a) full read of E §0–§1 and C §0, §9–§11 and D §0–§2, §5–§6; (b) targeted reading of
  sections bearing on the known traps and on sampled claims; (c) grep of all three documents for each trap term;
  (d) a deterministic script that extracted locator+anchor pairs from C/D/E and tested whether each anchor string occurs
  at (or within ±2 paragraphs of) the cited paragraph in the reading copy — used to choose and supplement the manual
  sample, not as a substitute for it; (e) manual speaker/referent/wording checks of the anchors in §2. Unit-record
  dispositions were checked by reading the relevant REVIEW-disposition / §12 rows of the UNIT_RECORDs, not every row.
  Sections not read closely are named where relevant.

- **Self-check of this review.** I quote Japanese only as ≤25-character anchors that I re-opened at the stated locator.
  Every failure (✗) in §3.1 was confirmed by printing the paragraph and its neighbours, not by script alone.

## 1. Headline verdict

All three documents are disciplined and largely faithful to the accepted unit records. Every known trap is handled
correctly in all three on its headline claim:
- the V08 bed incident stays Kj's, and the V08.5 farce is kept separate;
- 「このままじゃいけないよな……」 is spoken and not final;
- Rico's class stays UNRES;
- Y's 「私の」 is disclaimed, not withdrawn;
- Kj's 「恋をする」 is about 小春;
- no rejected "first focal" claim reappears;
- the 人影 stays unidentified;
- the rainy night stays unranked.

The problems are second-order, but some of them matter:
1. **Two rejections.**
   - E misattributes the V08 coda's chosen obtuseness to Ay; it is Sa's (CA-SR-039).
   - D revives a pre-review, truncated V04 Ti anchor as the "earlier state" of a romantic change (CA-SR-020).
2. **A scope error shared by D and E.** "No Yk or Km interior about N **anywhere in the corpus**" is a V08.5-scoped
   U10 finding (R-011) stretched over the whole corpus. It contradicts U06's accepted reading of V06:s023:p0561.
   C scopes the same claim correctly.
3. **Several smaller distortions.** These are scope, status and selection errors, mostly in D's character entries:
   - Rico's 1-E narration locus is dropped;
   - Hb's V07 「かなわぬ恋」 is given INF strong;
   - "takes the exam";
   - "every romantic signal is paired with a disclaimer";
   - the 人影 motif is given as Sk-only.
4. **E §1.5.** Of the nine "fixes", two are genuine unit-record locator errors, one is a range tightening, four are
   clarifications, one is a confirmation, and one is spurious (§4).

Automated anchor pass (supplementary; see §3.2): every quoted anchor whose locator stands in the same clause was found
at that locator. The breakdown is C 230/230, D 214/214 (6 within ±2 paragraphs), and E 276/278, where the 2 misses
are plate captions, not prose. The text of the anchors is therefore reliable. The residual risk lies in **speaker,
referent, channel and scope**, which a string match cannot test. That is where all the substantive failures below sit.

## 2. Verdict table (fidelity, status and discipline)

Sample: 54 consequential claims (C 19, D 19, E 16). "Unit" = the accepted UNIT_RECORD disposition checked.
MUST/SHOULD refer to §9.

### 2.0 C — Longitudinal synthesis

| ID | Doc / § | Claim (short) | Verdict | Reason | Required fix |
|---|---|---|---|---|---|
| CA-SR-001 | C CA-SYN-023 | Ti's 「温水さん、好きです」 (V08:s036:p0515) is "the first on-page declaration of romantic love addressed to N **in the corpus**" | REVISE | U09 §6 says "in the Crew-A record" at the U09 horizon, with the qualifier "only precedent: Yk's 「友達として好き」". C widens this to the whole corpus without re-checking later-published but earlier-set material (SSS; V08.5 W11), and drops the rival case of Kj's comic 「お兄様と結婚式挙げたいです」 (V07:s024:p0404) | SHOULD: restore "in the Crew-A record (U09)" or re-check SSS/V08.5; name Kj's comic line as the excluded rival |
| CA-SR-002 | C CA-SYN-023 | "N audits himself **for the first time**" (V08:s039:p0106), in a block headed (OBS) | REVISE | U09 §4 has it as "Retrospective audit (INF, moderate) … new in kind". "First time" is a novelty claim, which U11-07 says must be checked against earlier records, and it is not OBS | SHOULD: mark INF moderate; "new in kind (U09)" |
| CA-SR-003 | C §4.1, CA-SYN-090.1, I4 | p0124 is spoken, 「無意識に」, neither interior nor final; referent INF moderate (Ti / general / Y) | CONFIRMED | Matches U12 §3 item 2, §9.3, R-007. Source: p0125 「無意識に呟いた」; s041:p0048–0049 follow | — |
| CA-SR-004 | C §4.5 | Kj's 「お兄様に恋をするんです！」 is a prediction about 小春 | CONFIRMED | U12 §9.6. V09:s028:p0071 sets up 小春's scheme | — |
| CA-SR-005 | C §6 (l.744) | Yk's empty-bed naps do not revise V08's waking bed incident, attributed to Kj | CONFIRMED | U10 §9.1; V08:s039:p0092–0093 | — |
| CA-SR-006 | C §8 item 1 | Rico's class: "Headings, other speakers **and narration** say 1-F" | REVISE | U12 §8.2 lists a third 1-E locus in **N's narration**, V08:s036:p0205 (corroborated at p0207). So narration is split, not 1-F. C's own appendix (l.1265) has p0205. Status UNRES is preserved correctly | SHOULD: "headings, others' speech and V07/V09 narration say 1-F; V08 narration (s036:p0205) says 1-E" |
| CA-SR-007 | C CA-SYN-090.5 | 人影: candidates Y, Sk, Km, Yk, none; never addressed | CONFIRMED | U09 §9.1 (unranked; the principal's "Y strongest" was withdrawn); ANALYTIC Q99 | — |
| CA-SR-008 | C §2.2, §11 | Rainy night cut at 「ゆっくりと手を重ねた」; P and S rankings both rejected; unranked | CONFIRMED | U12 §9.2, row 8 | — |
| CA-SR-009 | C CA-SYN-091 | Foreclosures (Sa–小春 couple; Hb staying; public Sa–Hb couple; N answering Ti before the epilogue / Ti withdrawing; secret N–Y; spelling) | CONFIRMED | Matches U12 §11.3 item for item. "Ti's withdrawal foreclosed" is U12's own position. "Within the corpus" would be safer wording | (optional) add "within the corpus" |
| CA-SR-010 | C CA-SYN-012 | One Yk-focal passage bears on N (V06:s023), with 「自分にすら分からない不確かな感情」 (p0561); **after that** no Yk interior about N | CONFIRMED | Matches U06 l.307 and D01, and U10 R-011 (V08.5) and U12 §4.5 (V09). This is the correct scoping that D and E lose (CA-SR-021, -040) | — |
| CA-SR-011 | C I4 rival (b) | Chosen obtuseness, contrasted with **Sa's** deliberate tact in V08 (U09 DX-17) | CONFIRMED | V08:s041 is Sa-focal (U09 §1, l.32); p0048–0052 | — |
| CA-SR-012 | C I2 rival (a) | Serial-publication logic, citing the V09 afterword's V10 announcement | CONFIRMED | Used only as an authorial-cause rival and labelled paratext. CA-SYN-092 states that corpus end is not story end. Not used as story evidence | — |
| CA-SR-013 | C CA-SYN-070 | 八奈見さん / 温水君 "hold in speech from first contact to corpus end"; invariance "the most stable datum" | REVISE (minor) | U07 records Y's mock vocative 「部長さん、早く選びなよ」 (V07:s024:p0055), paired with Km's 部長 (U07 D6; E DX-028). It is a teasing title, not a renegotiation, but it is a located non-温水君 Y→N vocative | SHOULD: add the exception |
| CA-SR-014 | C CA-SYN-011 | "Every first person is N's" | REVISE (wording) | True of narrators (U08 D-01; U10 pred 03). Embedded first-person documents by others exist, e.g. Y's message read by N (V07:s020:p0094–0100; E DX-084) and Kj's fiction (E DX-121) | SHOULD: "every first-person **narrator**" |
| CA-SR-015 | C I2 chain | 「待ちますよ」 (V07); 「まずは友達から」 (V08) | REVISE | No locator or speaker for 「待ちますよ」; the second has none in I2. This breaks the "reproducible locator chain" requirement for a headline interpretation | SHOULD: add locators and speakers |
| CA-SR-016 | C I3 chain | 「はい、これお食べ」 V08:s030:p0139 (Y→N) and V09:s020:p0181 (N→Y) | CONFIRMED | Speakers verified. It also correctly avoids claiming N's お食べ before U09 (Q143, not checked) | — |
| CA-SR-017 | C CA-SYN-090.3 | "Yk → N. No interior exists anywhere after V06" | CONFIRMED (wording) | Correct for interior **about N**. Yk interior about Ay exists in V08.5 (s012:p0047–0049) | SHOULD: "no Yk interior about N" |
| CA-SR-018 | C appendix l.1263 | Ti's coffee dislike "s028:p0220" | REVISE | Inherited unit error: the anchor is at V08:s028:p0218 (E §1.5 correct). The appendix is declared non-governing | SHOULD |
| CA-SR-019 | C CA-SYN-092 | Corpus end ≠ story end; no retrospective predictions; ledger totals "not independent" | CONFIRMED | ANALYTIC §5.3; U12 §11.4 | — |

### 2.1 D — Character evidence assessment

| ID | Doc / § | Claim (short) | Verdict | Reason | Required fix |
|---|---|---|---|---|---|
| CA-SR-020 | D Ti-12 (development table) | "Change: toward N, from adversary to suitor", with located earlier state 「あなたくらいの方が、私にはちょうどいい」 (V04:s013:p0552), "hedged → V08 declaration" | **REJECT** | This resurrects the **pre-review truncated anchor** that U04 review R-V23 REVISED (ADOPTED: hedged 「…ちょうどいいのかなって」, **self-glossed at once** as asking N to advise her again, p0555; U04 §4.3). The U04 principal had already marked it "ambiguous: academic level vs person". Context: Ti has just asked whether N's posted grades are real (p0550), and N narrates that he feels dissed (p0553). Using it as the located baseline of a romantic trajectory is romantic over-reading of a referent the unit fixed as academic or consultative. C (l.602) handles it correctly | MUST: quote the full hedged anchor with the p0555 self-gloss. Do not use it as a romantic earlier state. Locate the Ti→N change on attested steps (V04 blushes s033:p0331–0352, U04; V08 declaration) and mark the onset of Rom UNRES (U09 §6) |
| CA-SR-021 | D X-01 (l.1377); appendix l.1565 | "No Yk or Km interior about N exists anywhere" | REVISE | U10 R-011 is scoped "anywhere in V08.5 or BW". U06 (l.307; D01) records Yk-focal interior in V06:s023 (p0561 「自分にすら分からない不確かな感情」) as "conced[ing] an unnameable feeling" that "tempers a clean denial". D's own §3.4 (l.580) scopes it correctly ("From V08.5 on"), so D is internally inconsistent | MUST: "From V08.5 on, no Yk interior about N; V06:s023 gives Yk-focal interior whose object is unnamed (U06 D01). No Km interior about N anywhere (checked V03 s028, V08.5 W14)" |
| CA-SR-022 | D Rico-02 (l.906–908) | "headings, other speakers **and the narration** say 1-F" | REVISE | Same omission as CA-SR-006: N's narration says 1-E at V08:s036:p0205 (U12 §8.2) | SHOULD |
| CA-SR-023 | D N-08 (l.254) | N→Ti: "The last spoken line, 「このままじゃいけないよな……」" | REVISE | It is N's last spoken line in V09's **main** narrative only. s041 (Sa-focal coda) closes the volume (U12 §3), and BW-V09's placement is UNRES. Unqualified, "the last spoken line" invites the "closing beat" reading that U12 rejected | SHOULD: "N's last spoken line in V09's main text; not the volume's last line" |
| CA-SR-024 | D Hb-10 | V07 「かなわぬ恋」 (V07:s024:p0423) and V08.5 「かつての想い」 "lean Sa: INF strong, not closed" | REVISE | U12's INF strong (row 26; Q104) attaches to the V08 「すんだ話」 and V08.5 「想い」 via V09:s036:p0251. U07 (l.284) records V07's 「かなわぬ恋」 with **object unnamed**, and no unit extends the Sa lean to it | SHOULD: label the V07 link as D's own INF (moderate) |
| CA-SR-025 | D Hb-15 | "Do not infer sexual content **in either direction**" | REVISE | The wording reproduces the specialist position that U12 §9.2 says "under-reads the scene's own wording" (shirt given, underwear seen, embrace, 「未知への怖れ」, p0187–0205). The disposition is "neither reading ranked", not "infer nothing" | SHOULD: "Neither (a) sexual contact nor (b) non-sexual comfort is ranked. The wording is suggestive; the act is withheld; the only accounts are interested ORs" |
| CA-SR-026 | D Kj-02 | Kj "takes the ツワブキ exam" | REVISE | The text gives an **intention**: 「佳樹はツワブキ高校を受験します」 (V07:s026:p0003), 来年の春 (p0006). No 受験 occurs in the corpus (U12 PRED-11 and U10-31 MISS, search verified). The present tense reads as an event and edges toward a forecast | SHOULD: "intends to sit the ツワブキ exam (stated V07)" |
| CA-SR-027 | D Kj-08, X-02 | 「恋をする」 is about Kh | CONFIRMED | U12 §9.6 | — |
| CA-SR-028 | D Y-08 | 「私の」 disclaimed, not withdrawn | CONFIRMED | U12 R-012; V09:s028:p0676, p0692, p0726 | — |
| CA-SR-029 | D Y-08 | "**Every** candidate romantic signal is paired with an explicit disclaimer" | REVISE | This is an attractive generalisation with located counterexamples in U12 §6 and §9.1: displeasure when N releases her hand (V09:s020:p0760); 「よくないよ?!」 concedes non-indifference (p0692); the famires complaint is aimed at N (p0715–0717). 「……私がいるじゃん」 (V04:s033:p0102) has no adjacent disclaimer | SHOULD: "most … are"; list the exceptions |
| CA-SR-030 | D Y-08 (Y→H) | "By V06: 「むしろ今が一番いい感じだし」 (V06:s028:p0097)" | REVISE | The line is Y's appraisal of the **H–Hm couple's stability**, answering N's 「関係は安定してるんじゃないか？」 (p0096). Y→H closure is an INF from it. The stronger located state is p0065–0069, which D uses in Y-12 | SHOULD: name the referent and mark INF |
| CA-SR-031 | D Yk (l.629) | "Her interior: 「なんでぬっくんなのか」 (V06:s023:p0578)" | REVISE | This is **speech** to Km (「あたしにも──分かんない。なんでぬっくんなのか。でもあたし」), so it is SR, not FI. The adjacent FI is p0561 and p0580 | SHOULD: relabel SR |
| CA-SR-032 | D roster row 7 | Rico: "No FI anywhere (U10 §3.3)" | REVISE (citation) | U10 §3.3 says "Rico, Sk and Sa receive no FI at all" **in V08.5**. A corpus-wide claim needs its own check. V07 s023 and BW-V07 mark Rico externally (「切りかえる」, 「無邪気を装い」). I found no Rico FI in the V07 passages I read but did not sweep | SHOULD: cite U07 for V07 and scope the claim |
| CA-SR-033 | D §6 D-08 | N's 「意外とショック」: "'jealousy' rejected as import" | REVISE | U08 (l.231) rejects the *label* but keeps three rivals open: rivalry among the unpartnered; protective or possessive feeling; unacknowledged attraction. D's position cell drops them; C (§11) and E (DX-086) keep them | SHOULD |
| CA-SR-034 | D Kj-15 | Bed incident is N's account, corroborated; comic frame | CONFIRMED | U10 §9.1 | — |
| CA-SR-035 | D §1.2, whole | No capability grades, percentages or reconstruction models | CONFIRMED | None found by search or reading. The "Value: very high / high" lines are qualitative answers to the spec's "potential reconstruction value", not a grade scale. Keep them unscaled | — |
| CA-SR-036 | D Y-07, X-04 | "Y→N: 温水君 always"; "部長さん is Rico's invariant form (Sk's … one of several)" | REVISE (minor) | Y's mock 「部長さん、早く選びなよ」 (V07:s024:p0055; U07 D6) | SHOULD |
| CA-SR-037 | D Y-07 | 「太ってません。」 (SSS:s063:p0079) as an example of the 「〜ませんが」 retort | REVISE (minor) | It is a plain polite negation, not the 〜ませんが form. Apt examples: V09:s028:p0663 「付きあってませんが！」; V09:s012:p0090 | SHOULD |
| CA-SR-038 | D §2 roster dispositions | QP 11 / DE 11 / NQ 13 | CONFIRMED (with notes) | Kh as DE is defensible: one arc, and D flags it as near the boundary. Omissions in the NQ catch-all: V09 newcomers (沼田律子, 隼人, 夏美, the grandfather, タカコ), and 恋川's BW-V09 appearance (row 25 lists U09/U10 only; she interviews Ti at BW-V09:s001:p0033–0035) | SHOULD: complete rows 25 and 35 |

### 2.2 E — Diagnostic register

| ID | Doc / § | Claim (short) | Verdict | Reason | Required fix |
|---|---|---|---|---|---|
| CA-SR-039 | E DX-009 | "In V08's coda, **Ay** chooses not to pry: obtuseness as a decision"; "The pairing with **Ay** shows …" | **REJECT** | V08:s041 「鈍感なんて言わせない」 is **Sa-focal** (U09 §1, l.32: "third person, Sa-focal"). Ay is the oblivious party: he does not see why 千早 replaced his second button and reads it as a wish for the button (p0047). Sa swallows his inference (p0048 「思わず口を開きかけた桜井は…言葉を呑みこむ」). Sa's narration then calls Ay 「綾野の彼女」 (p0050) and concludes 「時に鈍感になるのも──必要なのだ」 (p0052). U09-17 says only "a minor character"; C I4 correctly names Sa. The Verif "Y" certified the anchor, not the attribution | MUST: replace Ay with Sa throughout DX-009. Add that Ay is the genuinely oblivious foil, which strengthens the "chosen vs unchosen" contrast |
| CA-SR-040 | E DX-113 (title and Shows); DX-068, DX-075 Diagnostic | "there is no Yk or Km interior about N **anywhere in the corpus**"; "Yk's FI is given about Ay, never about N" | REVISE | Same scope error as CA-SR-021. The entry's own Loc includes V06:s023:p0559–0636, where U06 records Yk interior bearing on N (p0561; D01). Src cites "CA-CL-U10-R-011 (held to corpus end)", which means held from U10 onward, not retroactively | MUST: "No Km interior about N anywhere; no Yk interior about N from V08.5 on. In V06 the Yk-focal insert registers an unnamed 「不確かな感情」 (U06 D01)" |
| CA-SR-041 | E DX-069 | p0561 "concerns her own egoism toward the club and the race, not explicitly N"; "the SR denial is the strongest Yk→N statement in the corpus, and it is negative" | REVISE | This narrows the referent against U06's accepted reading (D01: "Her interior concedes an unnameable feeling"; l.307: "tempers a 'clean' denial"). It also omits Yk's spoken 「なんでぬっくんなのか」 (p0578), which qualifies the denial in the same scene. Under §1 of the brief, a credible preserved reading is dropped | SHOULD (tied to CA-SR-040): give both readings and cite p0578 |
| CA-SR-042 | E DX-065 | "Sk is also the referent of the book's other 人影 (s030:p0007)" | REVISE | U09 R-002: 人影 occurs **three** times: Y in the bookshop (V08:s016:p0132, 「見慣れた人影」), Sk (s030:p0007), and the unnamed one (s039:p0281). Citing only the Sk occurrence tilts an item E itself marks "unranked". Candidates and status are otherwise correct | SHOULD: cite all three 人影 loci |
| CA-SR-043 | E DX-067 | 「私の」 disclaimed, never withdrawn; three rivals; caption = deniability | CONFIRMED | U12 §9.1, R-012 | — |
| CA-SR-044 | E DX-074 | Kj's 恋をする is about 小春; the V07 coda is the closer evidence | CONFIRMED | U12 §9.6; U07 D7 | — |
| CA-SR-045 | E DX-078 | p0124: spoken, referent INF moderate, three rivals; not "last interior" or "closing beat" | CONFIRMED | U12 §9.3 | — |
| CA-SR-046 | E DX-079 | Rainy night unranked; both drafts erred | CONFIRMED | U12 §9.2 | — |
| CA-SR-047 | E DX-109 | Farce misidentification does not revise V08's waking encounter | CONFIRMED | U10 §9.1 | — |
| CA-SR-048 | E DX-129 | Rico class: correct Loc, including V08 narration 1-E | CONFIRMED (title) | The title's "1-F in headings, narration…" contradicts its own Loc | SHOULD: "narration split" |
| CA-SR-049 | E DX-075 Verif; §1.5 row 1 | "Y-corr (s001:p0822, not s002)" | REVISE | The U05 register row reads 「一つだけ赤みの強いハート形」 s001:p0165; 「１個だけ！」 p0822, so p0822 is already in s001. No s002 citation exists anywhere in U05 (searched). The "correction" is spurious and inflates the Y-corr count | SHOULD: Verif → Y; drop §1.5 row 1 |
| CA-SR-050 | E §10 map, DX-042 | U12-16 ("3P naming is not governed by focal habit"; CL-002 withdrawn) → DX-042 | REVISE | DX-042 covers narration leaks only. The rejection of the focal-naming rule, a known draft error, is not represented in E | SHOULD: add a line to DX-042 or DX-025, or map U12-16 to §11 with a reason |
| CA-SR-051 | E DX-004, DX-033, DX-036, DX-103 | Unsaid diet line; 泥棒猫 = the sister; grandmother's wink = OR; Ti's 「分かってきました」 is about Tk | CONFIRMED | All four re-read with speaker and referent: V08_5:s015:p0035–0036 (言いかけて無言で); V07:s020:p0003–0004; V02:s030:p0418–0422; V06:s020:p0645–0653 | — |
| CA-SR-052 | E §0 | "Reasoning class: SUBSTANTIVE_ANALYSIS" | REVISE (trivial) | The manifest and the assignment say DEEP_SYNTHESIS | SHOULD |
| CA-SR-053 | E DX-080 | Hb's 想い leans Sa, INF strong, not closed; departure = deferral with return clause | CONFIRMED | U12 row 26, R-006; V09:s038:p0021–0023 | — |
| CA-SR-054 | E DX-086 | N's 意外とショック: NP self-attribution, three rivals | CONFIRMED | U08 l.231 | — |

**Verdict counts.** CONFIRMED 26 · REVISE 26 · REJECT 2 · UNRESOLVED 0, of 54.
- By document: C 12 / 7 / 0; D 5 / 13 / 1; E 9 / 6 / 1.
- I could not settle one item, the corpus-wide "first declaration" in CA-SR-001. It is graded REVISE on scope, because the claim exceeds what the unit record asserted, whatever the answer.

## 3. Anchor verification

### 3.1 Manual checks (speaker, referent, wording)

Each row was printed from `02_reading/<KEY>/part*.txt` with neighbouring paragraphs. The columns are:
- **Wd**: verbatim wording at the locator.
- **Spk**: speaker or channel as the citing document states it.
- **Ref**: referent as stated.

| # | Locator | Anchor | Cited in | Wd | Spk | Ref | Note |
|---|---|---|---|---|---|---|---|
| A01 | V09:s039:p0124 | 「このままじゃいけないよな……」 | C, D, E | ✓ | ✓ N, spoken (p0125 無意識に呟いた) | open ✓ | Not final: s041:p0048–0049 follow |
| A02 | V09:s028:p0074 | 「お兄様に恋をするんです！」 | C, D, E | ✓ | ✓ Kj | ✓ 小春 (p0071 sets the subject) | — |
| A03 | V09:s028:p0726 | 「うちらそういうんじゃないからね？」 | D, E | ✓ | ✓ Y to 小春 | ✓ | — |
| A04 | V09:s012:p0090 | 「「違いますが」」 | C, E | ✓ | ✓ Y + N jointly | ✓ answer to 「彼女さん？」 (p0089) | — |
| A05 | V08:s039:p0281 | 「目の前をチラついた人影」 | C, D, E | ✓ | ✓ N narration, next day | ✓ unnamed | — |
| A06 | V08:s016:p0132; s030:p0007 | 「見慣れた人影」; 「人影のようだ」 | (none) / E (Sk only) | ✓ | — | — | E omits the first (CA-SR-042) |
| A07 | V08:s041:p0052 | 「時に鈍感になるのも──必要なのだ」 | E DX-009 | ✓ | **✗ E says Ay; it is Sa-focal** (p0048–0050) | ✗ | CA-SR-039 |
| A08 | V04:s013:p0552 | 「あなたくらいの方が、私にはちょうどいい」 | D Ti-12 | **✗ truncated; source ends 「…のかなって」** | ✓ Ti | **✗ academic level (p0550); self-gloss p0555** | CA-SR-020 |
| A09 | V06:s023:p0561 | 「自分にすら分からない不確かな感情」 | C, E | ✓ | ✓ Yk-focal FI | contested (E narrows) | CA-SR-041 |
| A10 | V06:s023:p0578 | 「なんでぬっくんなのか」 | D | ✓ | **✗ D says interior; it is speech to Km** | ✓ | CA-SR-031 |
| A11 | V06:s023:p0617 | 「友達として好きだけど」 | C, D, E | ✓ | ✓ Yk to Km | ✓ | — |
| A12 | V07:s012:p0209 | 「私、１─Ｅの白玉リコです」 | C, D, E | ✓ | ✓ Rico SR | — | — |
| A13 | V08:s036:p0120 / p0205 | 「１‐Ｅの応援合戦」 / 「１‐Ｅの応援」 | C (appendix), E | ✓ | ✓ Rico; N narration | — | p0205 is missing from the main text of C and D |
| A14 | V09:s016:p0076, p0079, p0096 | 「Ｆ組の教室」 etc. | C, D, E | ✓ | ✓ N narration | — | — |
| A15 | V08:s039:p0092–0093 | 「部屋を間違えるとか」 | C, D, E | ✓ | ✓ N narration | ✓ Kj | — |
| A16 | V08_5:s044:p0330 | 「たまに使ってるからさ」 | C, D, E | ✓ | ✓ Yk | ✓ empty-bed habit | — |
| A17 | BW-V08_5:s001:p0343 | 「睡眠周期は把握済み」 | C, E | ✓ | ✓ Kj | ✓ | — |
| A18 | V05:s001:p0822 | 「１個だけ！」 | E | ✓ (s001) | ✓ Km | ✓ | E's "not s002" fix is spurious (§4) |
| A19 | V05:s001:p0725–0726 | 「卒業生を送る会」 | E | ✓ split across a witness line break | ✓ Kj | ✓ | Degraded witness; E's fix is correct |
| A20 | V05:s002:p0719 | 「佳樹、妹だよ?!」 | D, E | ✓ | ✓ Kj to Gon | ✓ | — |
| A21 | V05:s002:p0945–0946 | 「このまま誤解していてもらおうと」 | C, D | ✓ line-split | ✓ Kj | ✓ | — |
| A22 | V05:s000:p0891 | 「…………さあ？」 | C | ✓ | ✓ Y (p0896) | ✓ 縁切り question p0889 | Detached ruby lines p0892–0895 |
| A23 | V05:s000:p1163–1164 | 「自分の一番がすぐに変わるわけ」 | D | ✓ line-split | ✓ Y | ✓ | — |
| A24 | SSS:s031:p0022 | 「私一人っ子だから」 | D | ✓ | ✓ Y | ✓ | — |
| A25 | SSS:s063:p0079 | 「太ってません。」 | D | ✓ | ✓ Y | — | Not a 〜ませんが example (CA-SR-037) |
| A26 | SSS:s072:p0022, p0030–0032 | 「縛れればいいのにね」 / 「冗談なのに」 | C, D | ✓ | ✓ Kj to Gon | ✓ N | Joke frame preserved |
| A27 | SSS:s013:p0004 | 「ようやくお友達が」 | D | ✓ | ✓ Kj | ✓ | — |
| A28 | SSS:s088:p0140 | 「あ、開けろ、部長」 | C, E | ✓ | ✓ Km (p0139 is Yk's 「ぬっくん部長」) | ✓ N | — |
| A29 | SSS:s030:p0027 | 「ただのぬっくんだよ」 | E | ✓ | ✓ Yk | ✓ | — |
| A30 | BW-V07:s001:p0104 | 「無邪気を装い」 | C, E | ✓ | ✓ non-N narration about Rico | ✓ | — |
| A31 | BW-V07:s001:p0130–0134 | 「──ＫＯ ＭＡ ＲＩ」 | E | ✓ | ✓ Km | ✓ | "Secretly" is slightly strong: Y sees it (p0132–0133) |
| A32 | BW-V09:s001:p0034 | 「……八奈見さんの、次」 | C, D | ✓ | ✓ Ti to 恋川 | ✓ | — |
| A33 | BW-V09:s001:p0056 | 「はみだしませんがっ?!」 | D | ✓ | ✓ Ti | — | — |
| A34 | BW-ARTWORKS:s001:p0100–0102 | 「嫌だったよね」 / 「二人の時だけでお願いします」 | C, D, E | ✓ | ✓ N; Ti | ✓ | — |
| A35 | V08_5:s015:p0035 | 「──それはダイエット中だったんです」 | D, E | ✓ | ✓ Y, unsaid (p0036) | ✓ | — |
| A36 | V08_5:s038:p0008–0009 | 「この女を野放しに」; 「１５歳」 | D | ✓ | ✓ Kj FI | ✓ Rico | — |
| A37 | V08_5:s033:p0177 | 「ここだけの、話」 | C | ✓ | ✓ Km to Tm | ✓ | Km-focal FI 「かつて好きだった」 p0181 |
| A38 | V08_5:s032:p0083 | 「先送りを望んだのは天愛星さんだ」 | C, D, E | ✓ | ✓ N narration (NP) | ✓ | — |
| A39 | V08_5:s035:p0133 | 「────浮気だよ」 | C, E | ✓ | ✓ Yk into the phone, looking at N | ✓ | — |
| A40 | V08:s030:p0139; V09:s020:p0181 | 「はい、これお食べ」 | C, D | ✓ | ✓ Y→N; N→Y | ✓ | — |
| A41 | V06:s018:p0089; V08:s025:p0038 | 「…振ったほうだよね」 / 「…振った側だよね」 | C, D, E | ✓ | ✓ Y | ✓ | Near-verbatim (E is correct) |
| A42 | V08:s028:p0218 | 「コーヒーそんなに得意じゃないよね」 | C appendix (p0220) | ✓ at **p0218** | ✓ N to Ti | ✓ | Unit and C appendix locator wrong |
| A43 | V09:s036:p0015 | 「八奈見用の角砂糖」 | C, D, E | ✓ at **p0015** (p0014 = N's offer) | ✓ narration | ✓ | ANALYTIC §1.1 says p0014 |
| A44 | V07:s020:p0003 | 「泥棒猫」 | E | ✓ | ✓ Y | ✓ the sister | — |
| A45 | V06:s020:p0652 | 「温水さんの言うことが分かってきました」 | E | ✓ | ✓ Ti | ✓ about Tk | — |
| A46 | V07:s024:p0423 | 「かなわぬ恋に身を焦がしたことくらいある」 | D | ✓ | ✓ Hb | object unnamed | D over-weights (CA-SR-024) |
| A47 | V09:s038:p0021–0023 | 「その時まで、預かってくれないか」 | C, D, E | ✓ | ✓ Hb to Sa | ✓ | — |
| A48 | V09:s024:p0158 | 「焼塩の気持ちが定まるまでは」 | C, D | ✓ | ✓ As-focal FI | ✓ | — |
| A49 | V06:s028:p0097 | 「むしろ今が一番いい感じだし」 | D | ✓ | ✓ Y | **✗ D files it as Y→H; it appraises the H–Hm couple** | CA-SR-030 |
| A50 | V07:s026:p0003–0006 | 「佳樹はツワブキ高校を受験します」 | C, D | ✓ | ✓ Kj | — | An intention; D's "takes" overstates |
| A51 | V07:s024:p0055 | 「部長さん、早く選びなよ」 | (none; U07) | ✓ | Y (p0057) | N | Counterexample to "温水君 always" |
| A52 | V04:s036:p0109–0114 | 「俺は八奈見に噓をついた」 | C, E | ✓ | ✓ N | ✓ | E's range fix is correct |
| A53 | V01:s035:p0022 | 「そんなん私が決めることだし！」 | C, D | ✓ | ✓ Y | ✓ | — |
| A54 | V08:s038:p0012, p0015 | 「ひと言『はい』と答えるだけで」; 「友達だと思ってたから」 | C, E | ✓ | ✓ N narration; N speech | ✓ | "Intends yes" = NP (U09) |

**Result.** 54 anchor checks covering all twelve units, the V05 degraded witness (A18–A23), SSS (A24–A29), V08.5 (A16, A35–A39) and four BW bonuses (A17, A30–A34).
- Wording: 52 verbatim at the cited locator. A08 is truncated in a way that changes its meaning. A42 and A43 sit at locators that differ from a unit record, an issue in the inherited record, not in E.
- Speaker, channel and referent: 4 failures, all consequential (A07, A08, A10, A49).

### 3.2 Automated pass (supplementary)

A script extracted every 「anchor」 adjacent to a full `KEY:sNNN:pNNNN` locator. It stripped ruby and whitespace, split the
anchor at ellipses and dashes, and searched the cited paragraph range, then ±2 paragraphs.
- **C:** 230 found. The 2 flagged cases are parser artefacts: the second locator belonged to a different clause, and both anchors were verified by hand at the correct locator.
- **D:** 214 found (208 in range, 6 within ±2).
- **E:** 276 of 278 Anchor-line anchors found in the cited Loc ranges. The 2 misses are plate captions (「八奈見杏菜の錯乱」, 「↑ごま塩くん」), which are not in the prose by design.

The automated pass tests wording only. It caught none of the four speaker/referent failures above.

## 4. E §1.5: the nine "fixes to unit records"

| # | E §1.5 row | Checked against | Assessment | Record in final manifest? |
|---|---|---|---|---|
| 1 | U05-03: 「１個だけ！」 at s001:p0822, "not s002" | U05 register row 3 reads "s001:p0165; … p0822". No `s002:p0822` exists in any U05 file (searched). V05:s002:p0822 is the stray syllable 「がある。」 | **Spurious.** No unit error existed | No. Strike the row from E and set DX-075 Verif to Y |
| 2 | U05-17: p1550 reads 「卒業生を送り出す準備」; 「卒業生を送る会」 at s001:p0725–0726 | Source confirmed (line-split at 送/る会) | **Clarification.** The unit's paraphrase was substantively right | Optional (witness-artefact note) |
| 3 | U04-05: muffler lie at s036:p0109–0114, not p0111–0117 | p0109 question, p0111 lie, p0114 「──俺は八奈見に噓をついた」 | **Range tightening.** The unit range contained the lie but missed the question | Optional |
| 4 | U07-D13: 「無邪気を装い」 at BW-V07:s001:p0104; V07:s023:p0035 has 「無邪気な表情」 | Both confirmed. The U07 body (l.171) already distinguishes them; the register row is compressed | **Clarification** | No |
| 5 | U09-15: V06 「…振ったほう」 vs V08 「…振った側」, near-verbatim | Confirmed. U09's register says "verbatim or near-verbatim"; its body says "repeats" | **Clarification**, correct | No (already hedged in the unit) |
| 6 | CA-EV-U09-005: coffee line at **V08:s028:p0218**, not p0220 | p0218 N's line; p0219 Ti's reply; p0220 N's explanation | **Genuine locator error.** It also occurs in the U09 body (§4, l.74) and in C's appendix (l.1263) | **Yes** |
| 7 | U12-14: 「八奈見用の角砂糖」 at **V09:s036:p0015**; p0014 = N's offer | Confirmed | **Genuine locator error** in U12 §12 row 14 and U12 §6 (N→Y "Provisioning habit (s036:p0014)"); repeated in **ANALYTIC_STATE §1.1** (「八奈見用」 (s036:p0014)). U12 §5 has the correct range p0014–0015 | **Yes** (UNIT_RECORD §12/§6 and ANALYTIC_STATE §1.1) |
| 8 | U02#9: explanation at s030:p0643–0647 does not repeat 磨 | The unit row does not claim that it does | **Clarification** (pre-empts a misreading) | No |
| 9 | U06 R-V12 (D04): 『焼塩』 nameplate near N's house; 「家、近いんだろ」 addressed to N | Confirmed (p0739; p0748–0751) | **Confirmation**, not a fix | No |

**For the final manifest, also record these unit-level issues found by the synthesis authors or by this review:**
- D §0.6 item 2: U10 (l.409) normalises Km's stammer 「それはやめとく」. The source has 「そ、それは、やめとく」 (V08_5:s018:p0132). Confirmed.
- D §0.6 item 4: U10 CL-006 「一歩踏み出す」 is FI 「一歩踏み出さないと」 (V08_5:s030:p0155). Confirmed.
- D §0.6 item 3: the V05 grove line is split across two turns (V05:s002:p0733, p0735). This is a quotation-joining issue in the unit records.
- D §0.6 item 1 ("s031:p0000" for 「泣く、から……」) is **not** clearly a unit error. U01 l.338 uses s031:p0000 for N's compliance, not for the anchor. Record as "ambiguous locator usage", if at all.
- Scope note: U10 §3.3/R-011 ("no Yk or Km interior about N anywhere"; "Rico, Sk and Sa receive no FI at all") is V08.5-scoped. It has been propagated corpus-wide in D and E, and ANALYTIC §1.3 ("held to corpus end") is ambiguous enough to invite this. Recommend an explicit "from V08.5 on" in ANALYTIC_STATE.

## 5. Evidence discipline

**5.1 Narrator labels taken as fact.**
- Generally well policed. All three treat 「小鞠の恋は終わった」 / 「一番変わったのは…こいつ」 as NP with the object unnamed, N's 「友達」 public formula as speech, the deferral attribution (V08_5:s032:p0083) as NP self-exculpation, and 「女の敵」 as a social label.
- Residual cases:
  - C CA-SYN-023's "for the first time" (CA-SR-002).
  - E DX-009 calls N's narrated 「なにか俺、まずいことでも言ったか」 (V09:s028:p0689) a "professed incomprehension". It is narrated thought, not speech; label it NP.

**5.2 Romantic over- and under-reading.**
- Over-reading: D Ti-12 (CA-SR-020); D Hb-10's extension to V07 (CA-SR-024); E DX-065's Sk-only motif (CA-SR-042).
- Under-reading: D Hb-15's "do not infer sexual content" (CA-SR-025); E DX-069's narrowing of Yk's V06 interior (CA-SR-041).
- Where the text declares, all three respect it: Ti's declaration, Sa→Hb and Hb→Sa, 小春's 偽物.

**5.3 Trait / state / change.**
- D's development tables mostly cite located earlier states and tag REVEALED_NOT_NEW and antecedent material correctly (W11 and SSS as yr-1 dispositions; X-05).
- Weak points:
  - Ti's "adversary → suitor" rests on a mis-referenced baseline (CA-SR-020).
  - Kj's "change toward accepting N's independence" cites 「尊重します」 "(V06)" with no locator.
- C I4 ("development is in self-audit") cites a located before (U04 S-020, V08:s020:p0068) and after (V08:s039:p0106).

**5.4 Ordinary life.**
- Not under-weighted. C §6 argues its evidential status (CA-SYN-069), D has an ordinary-life dimension per character and a cross-character caution (X-07), and E §4 has 20 entries.
- Minor gaps: E has no entry for V09's money and favour economy (Y borrows, s020:p0935; 小春 pays for the inn, s020:p0947; Hb's 迷惑料, s030:p0063; Sa's 大根の煮物, s016:p0238). U12 §5 lists all four. D carries most of them; E touches the s020:p0935 loan only as a deflation beat (DX-114); C does not cite them.

**5.5 Paratext and anime leakage (U11 quarantine).**
- No Special Talk content appears in C, D or E. E §11 records it as quarantined and unopened.
- Anime material appears only as classification facts: the BWA cover is a 「ＴＶアニメ第８話　放送記念イラスト」; an "anime-originated design" sits in a V8 plate "per illustrator comment".
- E DX-134 reports the second fact as OR from a creator comment. That is fine as a quarantine entry, but it is the one place where a creator comment's *content* is relayed. Keep it in the quarantine entry only.
- C's use of the V10 announcement is confined to an authorial-cause rival (CA-SR-012).
- Plates are never used for motive. The 7W2 caption is "deniability, not either reading" in E and U12.

**5.6 Latent-knowledge contamination.**
- I found no assertion that goes beyond V09 or beyond the corpus. The nearest is D Kj-02's "takes the ツワブキ exam" (CA-SR-026), a tense error rather than imported knowledge.
- All three exposure statements are honest and similar. C additionally records the harness's injection of the `<LOCAL_ANALYSIS_ROOT>` AGENTS.md (AV-tooling routing text). The same text was injected into this reviewer's context; it carries no Makeine content and was not acted on.

## 6. D-specific checks

**6.1 Dispositions.**
- The QP / DE / NQ split is reasoned against stated criteria (§1.1–1.2). D explicitly preserves five contestable dispositions (Sk, Rico, Sa, Tk; Gon and Kh near the boundary).
- I would not overturn any disposition.
- Two notes:
  - **Sk (QP, fragile).** D's own description ("interior is borrowed"; no FI after V01 s032) meets the DE definition ("no interior access") at least as well as the QP one. The QP case rests on conduct-versus-SR divergence and on voice. DE is an equally defensible recommendation, and the record should say so.
  - **Kh (DE).** V09 alone supplies located earlier states (小6 declaration; 中1 agreement; 中3 suspicion; present breakup; U12 §8.3), voice change (ヒロくん → 弘人), agency and SR. "No baseline outside the crisis" understates this, because the crisis *is* the baseline-to-change span. DE remains defensible on one-arc grounds only.

**6.2 Missed characters.**
- No character with differentiated evidence is missing from the roster.
- The NQ catch-all (row 35) omits V09 newcomers (沼田律子, 隼人, 夏美, the grandfather, タカコ叔母さん) and H's mother, who observes Y's lost routine (E DX-046).
- Row 25 (恋川) omits BW-V09.
- Completeness, not substance.

**6.3 Grades, percentages, models.**
- None. D §1.2 states the prohibition, and nothing in the body violates it.
- The per-character "Value: very high / high" is the qualitative answer the spec asks for. Do not convert it into a scale.

**6.4 Cautions (§5).**
- Sound in design: narrator mediation, focal engineering, third-party ORs, voice-confusion and frame weight.
- Two cautions are themselves inaccurate:
  - X-01's corpus-wide interior absence (CA-SR-021);
  - X-04's "部長さん is Rico's invariant form" omits Y's mock 部長さん (V07:s024:p0055; CA-SR-036).
- X-02 should add Kh→N (routed to Sa, U12 S-021) to its list of UNRES or non-romantic N-directed approaches.

## 7. E-specific checks

**7.1 Categories and tags.**
- Sound. The ATTRIB secondary tag is especially useful.
- Mild duplication, all cross-referenced, so acceptable:
  - DX-004 / DX-045 (custodianship);
  - DX-022 / DX-066 (友達 formula; Ti address);
  - DX-089 / DX-119 (muffler and 抜け駆け);
  - DX-113 / DX-115 (focal knowledge);
  - DX-132 / DX-134 (paratext).
- DX-129's title contradicts its own Loc (CA-SR-048).

**7.2 Verification column.**
- Honest about what it certifies. §1.6 says "Y certifies the entry's anchors and locators."
- That is the limit. DX-009 is marked Y and is misattributed. DX-075's Y-corr rests on a spurious correction. DX-065 and DX-113 are Y on loci while their prose overstates.
- Of the 14 E entries I re-read closely: 10 are sound; 4 need revision (009, 065, 069, 113); 1 Verif code is wrong (075).
- Recommendation: add a column or note separating **anchor verified** from **attribution / referent verified**.

**7.3 Ranking.**
- Defensible as EVAL.
- One query: ranking DX-065 (人影) first in §5 as "the single most consequential withheld datum" privileges a withheld item over the pending confession (DX-066). The deferral governs every N→Ti claim, so a reviewer could reasonably invert the two. Mark the rank as contestable.

**7.4 Cross-references.**
- §10 maps every unit-register row. My spot checks were valid: U07 D3→033, D7→074, D19→075; U12-06→067, U12-15→009; U09-17→009; U08-D-07→086.
- One invalid mapping: U12-16→042 (CA-SR-050).
- U09-16→065 "人影 only" is valid, but 065 then omits two of the three 人影 loci (CA-SR-042).

**7.5 Fixes.** See §4.

## 8. Cross-document contradictions

| ID | Topic | C | D | E | Correct per unit records / source |
|---|---|---|---|---|---|
| CA-SR-X-01 | Who chooses obtuseness in the V08 coda | Sa (I4 rival b) ✓ | — | Ay (DX-009) ✗ | Sa (V08:s041, Sa-focal; p0048–0052) |
| CA-SR-X-02 | Yk interior about N | None **after V06**; V06:s023:p0561 registered (CA-SYN-012) ✓ | "From V08.5 on" (§3.4) ✓ **but** "anywhere" (X-01, appendix) ✗ | "anywhere in the corpus"; "never about N" (DX-113, 068, 075) ✗ | U06 D01 + l.307; U10 R-011 (V08.5-scoped); U12 §4.5 |
| CA-SR-X-03 | Yk's V06 interior: referent and weight | Interior "nevertheless registers" a feeling against the denial | Cites p0578 as interior (it is speech) | p0561 "not explicitly N"; denial = "strongest … negative" | U06: interior concedes an unnameable feeling that tempers the denial |
| CA-SR-X-04 | Rico class loci | Main §8: narration = 1-F ✗; appendix lists V08 p0205 1-E ✓ | narration = 1-F ✗ | Loc includes narration 1-E ✓ (title loose) | U12 §8.2: 1-E ×3 including N narration V08:s036:p0205 |
| CA-SR-X-05 | Ti's V04 「ちょうどいい」 | Full hedged anchor, "self-glossed" ✓ | Truncated anchor as suitor baseline ✗ | — | U04 R-V23 |
| CA-SR-X-06 | N's 「意外とショック」 | Three rivals kept ✓ | "jealousy rejected as import" only | Three rivals ✓ | U08 l.231 |
| CA-SR-X-07 | Status of p0124 | "Neither interior nor final" ✓ | "The last spoken line" (N-08) — ambiguous | "Neither last interior nor closing beat" ✓ | U12 §3 item 2, R-007 |
| CA-SR-X-08 | Hb's earlier love statements | V08.5 「想い」 listed; U10 HYP carried in §11, Sa lean in §5.4 | V07 「かなわぬ恋」 + V08.5 「想い」 → Sa, INF strong | V08 / V08.5 → Sa, INF strong | U12 row 26 (V08 / V08.5 only); U07: object unnamed |
| CA-SR-X-09 | Rainy night | Unranked ✓ | Unranked ✓, but "do not infer sexual content" | Unranked; "No sexual inference … under-reads" ✓ | U12 §9.2. D's caution wording conflicts with E's diagnostic |
| CA-SR-X-10 | Y→N address invariance | "Hold in speech … to corpus end" | "温水君 always" | DX-028 records Y's mock 部長さん (V07) ✓ | U07 D6; V07:s024:p0055 |

Consistent across all three, and verified:
- the eight trap headlines;
- the foreclosure list;
- the 人影 candidates and unranked status;
- the 1-E / 1-F UNRES status;
- the ledger totals;
- the 振った側 standing account;
- the paratext rule.

No count conflicts were found. The ledger total (267/37/57/6/4/2) is identical in C and ANALYTIC, and D's roster tally (11/11/13) matches its table.

## 9. Omissions: material unit-record findings absent from all three documents

| ID | Finding (unit record) | Why its absence weakens an analytical corpus |
|---|---|---|
| CA-SR-O-01 | Y's 「──楽にしてあげなよ」 (V09:s020:p0532); object open: 小春, Sa or both (U12 S-007; ANALYTIC Q136, OPEN-AT-CORPUS-END) | It is Y's only located ethical counsel inside the V09 trio plot, and an open item on the final list. It bears directly on C's I2 (consent and acknowledged loss) and on Y's "counsel" dimension in D. None of C, D or E mentions it |
| CA-SR-O-02 | The **three-fold** 人影 motif (U09 R-002: V08:s016:p0132 Y; s030:p0007 Sk; s039:p0281 unnamed) | C omits the motif. E cites one of the two other occurrences, and D none. Without all three, any adjudication of the unnamed 人影 is biased toward whichever candidate is cited |
| CA-SR-O-03 | The U12 "question = confirmation" device for Sa and 小春 (S-014; CA-DX-U12-13; V09:s020:p0795–0796; s034:p0348–0349) | E excludes it as "device-level, not re-verified"; C and D do not carry it. It is the main formal evidence that Sa and 小春 are *paired* as detectors, which supports "Sa is not passive" (D Sa) |
| CA-SR-O-04 | The withdrawn U12 rule "3P naming tracks the focal agent" (R #17; CL-002), with the metanarrative beat 「ひば姉ではなく放虎原ひばりが」 (s036:p0248) | None of the three carries it. C's "CL-002" mentions are U01's different rule about main chapters, and E's map sends U12-16 to DX-042, which lacks it. A later reader could re-derive the rejected rule |
| CA-SR-O-05 | U12's "Kicks: only one follows praise of Ti" (R #16) and "Ti made one feeding gesture, not two" (R #23) as **counter-generalisations** | D (Y-14) and C's non-governing appendix carry them. E's §6 (counter-generalisation) has no entry for either, though both were U12 draft errors of exactly the kind §6 exists to block. Partial omission (E only) |
| CA-SR-O-06 | The scope limitation of U10 R-011 itself, as a method note | All three rely on R-011, and two over-extend it. A one-line note in E §1.7 ("absence claims inherit the scope of the unit that ran them") would have prevented CA-SR-021 and CA-SR-040 |

Not counted as omissions, because at least one document carries them:
- Y's abandonment dream (D);
- N's hotel refusal (C, D);
- 小春's 「罰」 (D);
- the Ti–Y rivalry without N (C, D);
- the explicit lies to Kj (C);
- N's adolescent appraisal (C, D).

## 10. Required fixes, by document (prioritised)

### C — Longitudinal synthesis

**MUST**
- None. C has no rejected claim and no trap failure.

**SHOULD**
1. CA-SR-006: correct §8 item 1. N's narration says 1-E at V08:s036:p0205. Keep UNRES.
2. CA-SR-001: restore the scope of the "first declaration … in the corpus" (U09: "in the Crew-A record"); name Kj's comic V07:s024:p0404 as the excluded rival.
3. CA-SR-002: "first time" self-audit → INF moderate, "new in kind" (U09).
4. CA-SR-015: add locators and speakers for 「待ちますよ」 and 「まずは友達から」 in I2.
5. CA-SR-013: note Y's mock 「部長さん」 (V07:s024:p0055) against "invariant" address.
6. CA-SR-014: "every first-person narrator" (embedded first-person texts exist).
7. CA-SR-017: "no Yk interior **about N** after V06".
8. CA-SR-018: appendix coffee locator p0220 → p0218.
9. Omissions: add O-01 (「楽にしてあげなよ」, Q136) to §10 and, optionally, to I2; add O-02 (the three 人影 loci) to §2.2.
10. CA-SR-009 (optional): add "within the corpus" to the foreclosure of Ti's withdrawal.

### D — Character evidence assessment

**MUST**
1. CA-SR-020: remove the truncated 「あなたくらいの方が、私にはちょうどいい」 as the earlier state of "adversary → suitor". Quote the hedged form with its p0555 self-gloss (U04 R-V23), and rebuild the Ti development row on attested steps.
2. CA-SR-021: replace "No Yk or Km interior about N exists anywhere" (X-01; appendix l.1565) with the scoped statement: no Km interior about N anywhere; no Yk interior about N from V08.5 on; V06:s023:p0561 as recorded by U06 (D01). This also removes D's internal inconsistency with §3.4.

**SHOULD**
1. CA-SR-025: rephrase Hb-15 to the U12 §9.2 disposition (unranked; suggestive wording; act withheld).
2. CA-SR-024: mark the V07 「かなわぬ恋」 → Sa link as D's own INF (moderate); U07 records the object as unnamed.
3. CA-SR-022: Rico class narration split (V08:s036:p0205).
4. CA-SR-023: "N's last spoken line in V09's main text; not the volume's last line".
5. CA-SR-026: Kj "intends to sit" the exam (V07:s026:p0003); none occurs in the corpus.
6. CA-SR-029: "most", not "every", romantic signal is disclaimed; list V09:s020:p0760, s028:p0692, p0715–0717 and V04:s033:p0102.
7. CA-SR-030: Y-08's V06:s028:p0097 appraises the H–Hm couple; mark Y→H as INF.
8. CA-SR-031: 「なんでぬっくんなのか」 is speech (SR), not interior.
9. CA-SR-033: restore U08's three open rivals for 「意外とショック」 in §6 D-08.
10. CA-SR-032: scope the Rico "No FI" citation (U10 §3.3 is V08.5-only).
11. CA-SR-036 and CA-SR-037: Y's mock 部長さん; a correct 〜ませんが example.
12. CA-SR-038: complete NQ rows 25 and 35 (恋川 in BW-V09; V09 newcomers; H's mother).
13. §6.1: record Sk's DE as an equally defensible disposition.

### E — Diagnostic register

**MUST**
1. CA-SR-039: DX-009. The V08 coda's chosen obtuseness is **Sa's** (Sa-focal V08:s041; p0048–0052), not Ay's. Rewrite Shows and Diagnostic; Ay is the oblivious foil.
2. CA-SR-040: DX-113 title and Shows, and the dependent sentences in DX-068 and DX-075. Scope the absence: no Km interior about N anywhere; no Yk interior about N from V08.5 on. Acknowledge the V06:s023:p0561 Yk-focal interior as recorded by U06 D01.

**SHOULD**
1. CA-SR-041: DX-069. Present U06's reading (interior concedes an unnameable feeling that tempers the denial) as a live rival, and cite Yk's spoken 「なんでぬっくんなのか」 (p0578). Soften "strongest Yk→N statement … negative".
2. CA-SR-042: DX-065. Cite all three 人影 loci (Y s016:p0132; Sk s030:p0007; unnamed s039:p0281).
3. CA-SR-049 and §4 row 1: strike the spurious U05-03 "fix"; set DX-075 Verif to Y; adjust §1.6 tallies (Y-corr 3 → 2 or reclassify).
4. CA-SR-050 and O-04: represent U12-16 (rejection of the focal-naming rule; s036:p0248), or move it to §11 with a reason.
5. CA-SR-048: DX-129 title "narration split".
6. §7.2: separate "anchor verified" from "attribution / referent verified" in the Verif field. Re-mark DX-009 and DX-113 after the fixes.
7. O-05: add a §6 counter-generalisation entry for the kicks (only one follows praise of Ti) and the single spoon gesture (U12 R #16, #23).
8. O-03: reconsider the exclusion of "question = confirmation" (U12-13). It supports "Sa is not passive".
9. CA-SR-052: §0 reasoning class → DEEP_SYNTHESIS.
10. §7.3: mark the DX-065-over-DX-066 ranking as contestable.

### Final manifest (record)

1. Unit-record locator errors: CA-EV-U09-005 / U09 §4 l.74 (p0220 → p0218); U12 §12 row 14 and §6 N→Y (s036:p0014 → p0015); **ANALYTIC_STATE §1.1** (same).
2. Quotation normalisations in U10 (Km's stammer, s018:p0132; Y's 「一歩踏み出さないと」, s030:p0155) and the joined V05 grove line (s002:p0733/p0735).
3. A scope note on U10 R-011 and §3.3 (V08.5-only), with ANALYTIC §1.3's "held to corpus end" clarified as "from U10 onward".
4. E §1.5 row 1 (U05-03) is **not** a unit error and must not be recorded as one.

## 11. Reviewer's limitations

- I did not read C §§2–8, D §§3.3–3.4 and 3.7–4, or E §§2–4 and §§6–8 end to end. Claims there were sampled by search and by the automated pass.
- The "first declaration" question (CA-SR-001) and the Rico "no FI anywhere" question (CA-SR-032) would need sweeps of SSS, V08.5 and V07 that I did not perform. I graded both on scope, not on outcome.
- The verdicts rest on the accepted UNIT_RECORDs plus the source text. Where a UNIT_RECORD itself erred, I flagged it in §4 rather than using it against a synthesis document.
- Same-model caveat: see §0.

*End of review. Crew-A identifiers carry no canonical repository authority.*
