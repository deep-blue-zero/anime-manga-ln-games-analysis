# Crew A — Deliverable E: Diagnostic evidence register (corpus end: U01–U12)

Crew-A identifiers (CA-*) carry **no canonical repository authority**. This register compiles, deduplicates and
re-verifies the twelve unit diagnostic registers (§ "diagnostic register" of every accepted `UNIT_RECORD.md`) and
adds corpus-level items. It is a comparison and adjudication instrument, not an interpretation: each entry states
what a passage shows, its evidential status, the live rival readings, and what an analytical corpus would get wrong
without it.

## 0. Author identity, exposure, coverage and limitations

**Author.** DEEP_SYNTHESIS author for deliverable E, Crew A. Model: Claude Opus 5.5 (`claude-opus-5-5`), running as
a fresh-context subagent in Claude Code. Reasoning class: DEEP_SYNTHESIS (the draft wrongly said SUBSTANTIVE_ANALYSIS; corrected per review CA-SR-052). Written 2026-12-05; revised the same day against `CA/06_synthesis/SYNTHESIS_REVIEW.md` (§12 records the dispositions; §13 is the revision log).

**Exposure statement.** The model has general training-data familiarity with Makeine: the premise, the principal
cast's names and roles, and broad events of the early volumes and the 2024 anime season. None of it is used as
evidence here. Nothing in this register rests on knowledge beyond the admitted corpus (V01–V09, V08.5, SSS, BW-V01–V09,
BW-V08_5, BW-ARTWORKS; REF-ARTWORKS as paratext only). I recognised no post-V09 event and record none. I opened nothing
under `<LOCAL_ANALYSIS_ROOT>\`, no git repository, no Crew-B path, no web resource and no PR material. The
coordinator's routing note (an `AGENTS.md` in the parent working directory about audiovisual tooling) concerns AV work
and was not acted on.

**Procedural notes (honest record).**
- A `wc` size check used the shell glob `04_units/*/UNIT_RECORD.md`. The glob expands the `04_units` root. The twelve
  directory names it produced are exactly those named in the assignment, so no new information was obtained, but it is
  formally a root expansion and is recorded here.
- I listed the contents of three *key* directories (`02_reading/V01`, `BW-V01`, `V05`) to learn the part-file layout.
  No root of `02_reading/` or `01_extraction/` was listed.
- Verification used two small deterministic scripts (scratchpad only, not in `CA/`). They read
  `CA/02_reading/<KEY>/part*.txt` for one named KEY at a time, strip ruby (`base〘reading〙` → base) and whitespace,
  and test whether the anchor (split at ellipses and dashes) occurs in the cited paragraph(s). Every hit outside the
  cited range was then displayed and read by me before the locator was corrected.
- One illustration was viewed directly: V08 `OEBPS__Images__i-0215_01.jpg` (CA-DX-133).

**Inputs read.**
- In full: `SYNTHESIS_PROMPTS.md`, `PARTICIPANT_BRIEF.md`, `A_SOURCE_AND_EXECUTION_MANIFEST.md`, `CONCORDANCE.md`,
  `ANALYTIC_STATE.md`; the diagnostic-register section of all twelve UNIT_RECORDs; the full disposition sections of U01
  (§10) and U02 (§10).
- Targeted: U07 §10 (source discrepancies); U08 §9 (variant study); U09 §§8–9; U10 §9; U12 §§8–9; every REJECT row in
  the disposition sections of U03–U12 (scanned by pattern).
- **Not read:** `NEUTRAL_STATE.md`; the character, ordinary-life and linguistic sections of most UNIT_RECORDs; the
  principal, specialist and review files. Where an entry depends on a disposition I did not read in full, the
  verification note says so.

**Coverage of the source text.** I did not re-read the corpus. I re-opened the reading copy at every locator cited
below (about 230 anchors), typically with a window of a few paragraphs, and read wider context where a reading depends
on it. Claims about *absence* across the corpus (e.g. "no Yk interior about N") are carried from the unit records and
are marked as carried. I did not re-run them.

**Result (revised).** 141 IDs, of which 140 are active entries in seven categories (§§2–8). CA-DX-137 was merged into CA-DX-136 and CA-DX-141 was added. The entries consolidate about 220 unit-register rows plus synthesis-level items. Verification: 132 of 140 active entries (94.3%) re-checked against source text (Y, Y-corr or I); 6 are partial (P) and 2 were not re-checked (N). Since revision, the Verif field also records whether **attribution** (speaker, referent, channel, focal agent) was separately re-checked (§1.3). Exact tallies are in §1.6. Locator corrections and their review status are in §1.5.

## 1. Register conventions

### 1.1 Entry fields

Each entry is a block:

- **ID / title.** `CA-DX-NNN` (synthesis numbering, 001–141; 137 retired at revision and merged into 136; 141 added at revision) and a short title.
- **Src.** Unit cross-references (scheme in §1.4). `SYN` = item added at synthesis level.
- **Tags.** The category tag of its section first, then secondary tags.
- **Loc.** Locator chain `<KEY>:sNNN:pNNNN`, in reading order of the argument (→ = "then", + = "and").
- **Anchor.** Short Japanese anchor(s), ruby removed, ≤25 characters each.
- **Shows.** What the passage shows, with speaker, addressee and channel named.
- **Status.** One of OBSERVATION (OBS) / SELF_REPORT (SR) / NARRATOR_PRESENTATION (NP) / OTHER_REPORT (OR) /
  INFERENCE (INF) / HYPOTHESIS (HYP) / EVALUATION (EVAL) / UNRESOLVED (UNRES). Free indirect interior thought in a
  third-person section is NP with "(FI, X-focal)". OPEN-AT-CORPUS-END is written **OPEN@end**.
- **Rivals.** Credible competing readings, unranked unless a rank is stated with its basis.
- **Diagnostic.** What an analytical corpus would get wrong without the entry: the likely failure.
- **Verif.** Re-check result (see §1.3).

### 1.2 Tags

| Tag | Section | Meaning |
|---|---|---|
| SUBTLE-CHAR | §2 | Characterisation that is subtle, mis-attributable or easily overlooked |
| LING-AMBIG | §3 | Wording, address, register or attribution whose reading changes a claim |
| ORDINARY | §4 | Ordinary-life detail (food, money, family, school routine, objects) that carries evidential weight |
| ROMANCE | §5 | A passage on which romantic and non-romantic (or rival romantic) readings compete |
| COUNTER-GEN | §6 | Evidence against an attractive but over-broad generalisation |
| LITERARY | §7 | Structure, narration, disclosure and withholding, motif, frame |
| VARIANT | §8 | Textual variants, continuity discrepancies, witness defects, illustration and paratext discrepancies |
| CORPUS | any | Corpus-level aggregate across ≥2 units |
| ATTRIB | any | Speaker, referent or locator attribution trap (a unit draft got it wrong) |

**Ranking.** Within each section, entries are ranked by consequence: how much downstream analysis (character model,
relationship weight, resolution claim) changes if the entry is missed or misread. Rank is an EVALUATION, and
**document order is the rank**. Since revision, IDs are therefore not strictly monotonic: in §5 CA-DX-066 precedes CA-DX-065 (contestable; review §7.3), and in §6 CA-DX-141 follows CA-DX-102.

### 1.3 Verification codes

**Anchor and locator** (the first code in each Verif line):
- **Y.** The anchor was found at the stated locator and the surrounding paragraphs were read.
- **Y-corr.** The anchor was found, but at a corrected locator. The correction is given.
- **P.** Partial: one anchor or locator was verified and the other rests on the unit record.
- **I.** Illustration viewed directly.
- **N.** Not re-checked against source here; carried from the accepted UNIT_RECORD. Used for corpus-wide absence
  claims and for paratext that is accessible only from images I did not view.

**Attribution** (added at revision; review §7.2):
- **Attr Y.** Speaker, addressee, referent, channel (speech, written, narration, FI) and focal agent were re-read in context and certified. Every entry changed at revision carries Attr Y, and each such certification states what was re-read.
- **No Attr note.** Speaker and referent were read in context when the entry was drafted, but were not separately certified.
- **The limit of the draft's checks.** DX-009 (an Ay/Sa misattribution) and DX-069 (a narrowed referent) passed the draft's anchor check, which shows that an anchor check alone is a weaker guarantee for attribution. The review's independent manual check (CA-SR A-table) confirmed speaker and referent for DX-004, 033, 036, 067, 074, 078, 079, 080, 086, 103, 109 and 129.

### 1.4 Cross-reference scheme to unit IDs

The unit registers use different numbering systems. They are cited as follows:

| Unit | Native ID form | Cited here as |
|---|---|---|
| U01 | row # in §12 | `U01#n` |
| U02 | row # in §12 | `U02#n` |
| U03 | row # in §12 (with source claim ID) | `U03#n` (claim ID added where useful) |
| U04 | CA-DX-U04-nn | `U04-nn` |
| U05 | CA-DX-U05-nn | `U05-nn` |
| U06 | Dnn | `U06-Dnn` |
| U07 | Dn | `U07-Dn` |
| U08 | D-nn | `U08-D-nn` |
| U09 | CA-DX-U09-nn | `U09-nn` |
| U10 | CA-DX-U10-nn | `U10-nn` |
| U11 | CA-DX-U11-nn | `U11-nn` |
| U12 | CA-DX-U12-nn | `U12-nn` |

Claim and evidence IDs (CA-CL-, CA-EV-) and disposition row IDs (RV-, R-, S-) are cited where an entry depends on
them. Every unit-register row is mapped to a synthesis entry, or to an exclusion in §11. §10 gives the full map.

### 1.5 Corrections to unit records: status after review

Each row was re-checked at revision against the reading copy and the unit register text. The review's assessment is in `SYNTHESIS_REVIEW.md` §4.

| # | Unit item | Draft "correction" | Status after review and re-check |
|---|---|---|---|
| 1 | CA-EV-U09-005 (also U09 §4) | 「コーヒーそんなに得意じゃないよね」 is at **V08:s028:p0218**, not p0220 | **CONFIRMED: a genuine unit-record locator error.** p0218 is N's line, p0219 Ti's reply, p0220 N's explanation |
| 2 | U12-14 (also U12 §6 N→Y; repeated in ANALYTIC_STATE §1.1) | 「八奈見用の角砂糖」 is at **V09:s036:p0015**; p0014 is N's offer | **CONFIRMED: a genuine unit-record locator error.** Frozen files were not edited; recorded here for the final manifest |
| 3 | U05-03 | "「１個だけ！」 is at s001:p0822, not s002" | **WITHDRAWN: spurious.** The U05 row reads "s001:p0165; 「１個だけ！」 p0822", so p0822 inherits s001. I misparsed the row. DX-075 Verif reset to Y |
| 4 | U04-05 | Muffler lie at V04:s036:p0109–0114 (question p0109, lie p0111, admission p0114), not p0111–0117 | **Range tightening.** The unit range contained the lie but missed the question. Not a unit error |
| 5 | U05-17 | 「卒業生を送る会」 is at s001:p0725–0726 (split at a witness line break); s000:p1550 reads 送り出す準備 | **Clarification.** The unit's paraphrase was substantively right. Kept as a witness-artefact note; DX-052 stays Y-corr for its own locator |
| 6 | U07-D13 | 「無邪気を装い」 is at BW-V07:s001:p0104; V07:s023:p0035 reads 「無邪気な表情」 | **Clarification.** The U07 body already distinguishes the two; only the register row is compressed |
| 7 | U09-15 | V06 「…振ったほうだよね」 vs V08 「…振った側だよね」 are near-verbatim, not verbatim | **Clarification.** U09 already hedges ("verbatim or near-verbatim") |
| 8 | U02#9 | The explanation at V02:s030:p0643–0647 does not repeat 磨 | **Clarification.** It pre-empts a misreading; the unit row makes no such claim |
| 9 | U06 R-V12 (D04) | The 『焼塩』 nameplate is near N's house; 「家、近いんだろ」 is addressed to N | **Confirmation, not a fix** |

**For the final manifest:** only rows 1 and 2 are unit-record errors. Row 3 must not be recorded as one. Other unit-level issues the review lists (U10 quotation normalisations; the U10 R-011 scope note) are outside E and are left to the coordinator.

### 1.6 Tallies (revised)

| Section | Active entries | Y | Y-corr | I | P | N | Attr Y |
|---|---|---|---|---|---|---|---|
| §2 Subtle characterisation (001–021) | 21 | 21 | 0 | 0 | 0 | 0 | 2 |
| §3 Linguistic ambiguity (022–044) | 23 | 22 | 0 | 0 | 1 | 0 | 0 |
| §4 Ordinary life (045–064) | 20 | 19 | 1 | 0 | 0 | 0 | 0 |
| §5 Competing romantic readings (066, 065, 067–089) | 25 | 24 | 0 | 0 | 1 | 0 | 2 |
| §6 Counter-generalisation (090–112, 141) | 24 | 23 | 0 | 0 | 1 | 0 | 1 |
| §7 Literary findings (113–128) | 16 | 14 | 1 | 0 | 1 | 0 | 1 |
| §8 Variants and discrepancies (129–140; 137 retired) | 11 | 6 | 0 | 1 | 2 | 2 | 0 |
| **Total** | **140** | **129** | **2** | **1** | **6** | **2** | **6** |

- **Anchor and locator verified (Y + Y-corr + I): 132 / 140 = 94.3%.** This is unchanged from the draft. The draft's Y-corr on DX-075 is now Y. The new DX-141 is Y. The merged-away DX-137 was Y.
- **Partially verified (P):** 6. **Not re-checked (N):** 2. Both N items are collation or image-only (CA-DX-130, CA-DX-134).
- **Attribution separately certified (Attr Y):** 6 entries, all changed at revision (008, 009, 065, 069, 113, 141). For the rest, see §1.3.
- "Y" certifies anchors and locators. Sub-claims carried from a unit record (a corpus-wide absence, a second locus, a plate description) are flagged inside the Verif note.

### 1.7 Method rules carried into this register

- **Frame weight (U10).** Bonus, farce and coda set pieces do not revise main-line facts by themselves (CA-DX-109, CA-DX-076).
- **Provenance (U08).** BW and SSS states of one work are one witness (CA-DX-130).
- **Paratext (U11, U12).** Plates, captions, art-book material, creator comments, afterwords and profile sheets are never story evidence (CA-DX-132, CA-DX-134).
- **"First / new" claims (U11-07).** Check earlier UNIT_RECORDs, not the condensed cumulative sheets. Several "first" address claims failed this test (e.g. Hb's 「天愛星君」, attested since U03; Km's vocative 部長, CA-DX-028).
- **Absence claims (U12-18).** An absence counts only where a real opportunity existed. This register marks corpus-wide absences as carried (N) where it did not re-run them.
- **Absence claims inherit the scope of the unit that ran them (added at revision; review O-06).** U10 R-011 ("no Yk or Km interior about N") was run on V08.5. "Held to corpus end" in ANALYTIC_STATE means *from U10 onward*, not retroactively. The draft's CA-DX-113 broke this rule.
- **Attribution.** Every short unattributed line is checked against the next narrator clause (CA-DX-032).

## 2. Subtle or easily overlooked characterisation

**CA-DX-001 · Y's only V01 interior: she cooks from pride in N's verdict**
- Src: U01#2 (CA-CL-U01-026 context). Tags: SUBTLE-CHAR; ROMANCE.
- Loc: V01:s018:p0007 → s018:p0012–0015 → s021:p0147–0150. Anchor: 「あの男の反応はどうにも気に入らない」.
- Shows: In the Intermission (3P, Y-focal), Y's own thought is irritation at N's lukewarm response to her bento. This is the only access V01 gives to Y's interior about N. The improved bento follows.
- Status: §0–11 written. Final: remove this appendix.
- Diagnostic: Without it, Y's bento economy reads as pure debt or comic gluttony, and her investment in N's *judgement* is lost. Her later custodial frame (CA-DX-004) has this root.
- Verif: Y.

**CA-DX-002 · Rico vows to hide her feeling, not to give it up; N's summary misrenders the vow**
- Src: U07-D1; U10-19; CA-CL-U07 (Rico profile). Tags: SUBTLE-CHAR; ROMANCE; ATTRIB.
- Loc: V07:s034:p0052 → s038:p0033. Anchor: 「隠し通してみせます」; N: 「恋心を隠したまま、よい子の義妹でいることを決めた」.
- Shows: Rico's spoken vow concerns concealment and persistence. N's later narrated paraphrase turns it into a settled decision to be a good sister-in-law, which reads as closure.
- Status: SR (Rico) vs NP (N's summary). Rivals: (a) concealed persistence toward 田中 (the best fit at corpus end per ANALYTIC_STATE); (b) resignation that N's paraphrase captures; (c) performance (non-N narrators mark Rico's switching, CA-DX-016).
- Diagnostic: Reading N's paraphrase as fact closes Rico→田中 at V07 and makes her later attention to N look like a transfer of feeling. Her 「いい子」 fatigue in V08.5 (V08_5:s023:p0245) points at least as much to 田中 and her family.
- Verif: Y.

**CA-DX-003 · Km denies only that her feeling for N is the same as her crush on Tm**
- Src: U06-D02 (with U06-D01). Tags: SUBTLE-CHAR; ROMANCE; LING-AMBIG.
- Loc: V06:s023:p0624–0636. Anchor: 「玉木先輩の時とは、ち、違う！」.
- Shows: Yk asks whether Km likes N. Km first denies outright (p0627). She then contrasts the Tm feeling (ドキドキ, 胸が苦しく) with N, who makes her 「イライラ」 but whom she 「気になって」 (p0630–0632). Yk asks 「それ、好きとは違うの？」 (p0634). Km's second denial is comparative: it denies identity with the Tm feeling, not feeling as such. This is a Yk-focal insert, and N does not hear it.
- Status: SR (Km, spoken to Yk), inside NP (3P). Rivals: (a) irritation and attention without romance; (b) nascent feeling she cannot name; (c) rivalry and dependence. Km gives no positive SR about N, and no FI about N anywhere in the corpus (carried from U03, U10 and U12; scoped per §1.7). Her only SR on the question is these denials.
- Diagnostic: A flat "Km denied liking N" loses the comparative structure. A flat "Km likes N" ignores the denial and the absence of any Km interior about N. This is the strongest single Km→N passage, and it is a denial.
- Verif: Y.

**CA-DX-004 · Y privately recasts her grief as dieting and names N as the one she minds**
- Src: U10-11, U10-10; CA-CL-U10-R-008. Tags: SUBTLE-CHAR; ORDINARY.
- Loc: V08_5:s015:p0033–0041. Anchor: 「──それはダイエット中だったんです」; 「私が面倒見てあげないとじゃん？」.
- Shows: A friend recalls Y's period of not ordering extra servings. Y's correction 「ダイエット中」 is thought, not said (p0036: 言いかけて無言で微笑む). She then credits N aloud with giving her no time to brood, framed as N needing her care.
- Status: NP (FI) + SR (spoken). Rivals: (a) the diet is a face-saving private revision of grief; (b) the diet is literally true and the friend misread it; (c) the custodial frame is deflection of acknowledged help.
- Diagnostic: Y withholds from her own friends as well as from N. The "who minds whom" frame is reciprocal (N frames her likewise; see CA-DX-045). Treating Y's appetite as a fixed comic trait misses that its suspension was meaningful and that Y re-narrates it.
- Verif: Y.

**CA-DX-005 · N's unspoken loneliness ten lines before he denies it**
- Src: U01#5 (CA-CL-U01-025, R-011). Tags: SUBTLE-CHAR; COUNTER-GEN.
- Loc: V01:s023:p0027–0038. Anchor: 「理由の分からない心細さ」 → 「寂しがり屋だと思ってるんだ」.
- Shows: Narration registers an unexplained 心細さ at Kj's announced absence. N then rejects, aloud, the idea that he is lonely.
- Status: NP (narrated feeling) vs SR (spoken denial). Rivals: (a) self-opacity; (b) face-keeping before his sister; (c) a passing state, not a trait.
- Diagnostic: This tests the "contented loner" self-image the narration otherwise cultivates. A corpus that takes N's spoken self-account at face value misses that the narration supplies the counter-evidence itself.
- Verif: Y.

**CA-DX-006 · Kj's self-reported exploitation of N's misunderstanding, layered with a kept promise**
- Src: U05-07. Tags: SUBTLE-CHAR; ROMANCE.
- Loc: V05:s002:p0942–0946 + s001:p1596–1597. Anchor: 「このまま誤解していてもらおう」; 橘: 「秘密にする約束だったのに」.
- Shows: Kj confesses that, seeing N suspect a relationship with 橘, she chose to let him keep misunderstanding. 橘's line shows she was also keeping a promise of secrecy to him.
- Status: SR (Kj) + OR (橘). Rivals: (a) wish to provoke N's jealousy (romantic-type); (b) wish to keep N's attention (familial possessiveness); (c) the secrecy promise was the primary constraint, and the "bad idea" is her self-dramatisation.
- Diagnostic: Kj's conduct is not only surveillance of N (CA-CL-U05-016). She manipulates the information N holds. Her self-report needs to be weighed against the promise she was keeping.
- Verif: Y (witness line breaks at p0945/0946 and p1596/1597).

**CA-DX-007 · Hb's formal persona is acquired, and her register splits by addressee**
- Src: U10-17; ANALYTIC_STATE (Hb, Δ U12). Tags: SUBTLE-CHAR; LING-AMBIG; CORPUS.
- Loc: V08_5:s043:p0023 → V09:s034:p0280. Anchor: 「母さんこそどうしたの」; 「放虎原ひばりであることを求められてきた」.
- Shows: In V08.5 Hb speaks plainly to her mother, against her formal 会長 register elsewhere. In V09, 3P narration frames the persona as a demand placed on her (いつから…求められてきたのだろうか).
- Status: OBS (register) + NP (V09 framing, a question rather than an assertion). Rivals: the persona as (a) family-imposed role; (b) self-chosen office manner; (c) both.
- Diagnostic: Modelling Hb from council scenes alone yields a fixed stiff register. The text shows a code-switch and supplies an origin hypothesis.
- Verif: Y.

**CA-DX-008 · 小春's agency both causes and repairs: a cut report, then a false alibi; she and Sa detect by "question = confirmation"**
- Src: U12-07 (CA-CL-U12-R-004/R-005); U12-13 (CA-CL-U12-S-014; added at revision per review O-03). Tags: SUBTLE-CHAR; LITERARY.
- Loc: V09:s029:p0006 → s029:p0022 → s034:p0344–0347 → s036:p0113–0117; device V09:s020:p0795–0796 + s034:p0348–0349. Anchor: 「ヒロくんとひばりのことだけど──」; 「あの日、私も一緒にいて」; 「質問の形をとった──確認」; 「これは質問、ではなく確認」.
- Shows:
  - 小春, still in elementary school, resents Hb and Sa meeting without her (s029:p0006). She begins a report to Sa's father that is cut off (p0022).
  - She learns of the night with Hb only later (s034:p0344–0347). At the public quarrel she supplies a false alibi (s036:p0115).
  - The narration marks Sa's question to 小春 and, later, 小春's question to Sa with the same device: a question that is really a confirmation. In each case the asker reads the answer from the other's face.
- Status: OBS (cut speech; alibi; the paired narratorial device). Content of the report: INF strong = the secret meetings, by the timing constraint. Its role in the quarrel: INF moderate.
- Diagnostic: Three errors are blocked here: (a) that 小春 reported the night (impossible on the timeline); (b) that the child is a passive object of the adults' quarrel; (c) that Sa is a passive party. The paired device presents Sa and 小春 alike as detectors.
- Verif: Y. Attr Y (rev.): speakers and focal agents re-read at s020:p0793–0797 and s034:p0343–0350.

**CA-DX-009 · Selective obtuseness: N's acuity fails on Y-directed signals; in V08's coda Sa chooses obtuseness while Ay is genuinely oblivious**
- Src: U12-15; U09-17; CA-CL-U09-008 (rev.); review CA-SR-039 (REJECT, adopted after re-check). Tags: SUBTLE-CHAR; LITERARY; CORPUS.
- Loc: V09:s028:p0672–0692 (N, narrated thought: 「なにか俺、まずいことでも言ったか」 p0689) vs V08:s041:p0044–0052. Anchor: 「千早のやつ、第２ボタンが欲しかったんだな」; 「思わず口を開きかけた桜井は」; 「時に鈍感になるのも──必要なのだ」.
- Shows:
  - N reads council politics and others' motives sharply. Faced with Y's possessive outburst and its aftermath, his narration registers total incomprehension.
  - V08:s041 is a Sa-focal 3P coda. Ay is the genuinely oblivious one: he reads 千早's replacement of his second button as a wish for the button (p0047). Sa starts to speak, swallows his inference (p0048), and closes on 「時に鈍感になるのも──必要なのだ」 (p0052). That is obtuseness chosen as tact.
- Status: NP (N's incomprehension is narrated thought, not speech); OBS (the coda's focal agent and conduct); INF (that N's obtuseness is selective). Rivals for N: (a) genuine domain-specific blindness; (b) narratorial self-protection, where N declines to name what he sees; (c) comic convention.
- Diagnostic: A model of N as uniformly dense, or uniformly perceptive, fails. The coda puts chosen obtuseness (Sa) beside unchosen obtuseness (Ay), so the text knows the distinction; N's case lies between them and is unresolved. The draft attributed the chosen obtuseness to Ay. That was an attribution error the anchor check did not catch.
- Verif: Y. Attr Y (rev.): s041:p0044–0052 re-read; Sa-focal (also U09 §1).

**CA-DX-010 · Yk's self-restriction is stated as principle before any of its later applications**
- Src: U06-D10. Tags: SUBTLE-CHAR; COUNTER-GEN.
- Loc: V06:s014:p0276–0278. Anchor: 「だからあたしは──願わない」.
- Shows: At a shrine, Yk explains that if her wish came true, someone else's might vanish, so she does not wish.
- Status: SR. Rivals: (a) a trait (a zero-sum moral outlook); (b) a state after the Ay loss; (c) a mask for a specific unspoken wish.
- Diagnostic: This is the best trait-level evidence for Yk's self-exclusion, and it comes before her 帰宅部 disclosure and before 「ぬっくんには、小鞠ちゃんと八奈ちゃんがいる」 (V08_5:s035:p0118). It gives a principled basis for the catalyst reading of Yk→N (CA-DX-068).
- Verif: Y.

**CA-DX-011 · Y's "never-seen face": advice to take what one wants, then concession**
- Src: U02#4. Tags: SUBTLE-CHAR; ROMANCE.
- Loc: V02:s030:p0511–0516 → s030:p0657–0658. Anchor: 「取っちゃえばいいんだよ」; N: 「別人のような八奈見の表情」.
- Shows: Y tells N that one could simply take the person (Ay, for Yk). N recalls the line and her unfamiliar expression at the climax of Yk's confession.
- Status: OBS (speech) + NP (N's description). Rivals: (a) bitterness from Y's own loss leaking into advice; (b) a test of N; (c) provocation meant to be refused.
- Diagnostic: Y's comic surface carries a capacity for ruthless counsel that the narrator registers as alien. A purely comic or purely nurturing Y misses it.
- Verif: Y.

**CA-DX-012 · Sk's "cannot smile" is self-report; N perceives her as smiling**
- Src: U04-12. Tags: SUBTLE-CHAR; COUNTER-GEN.
- Loc: V04:s027:p0111 → s029:p0015–0016. Anchor: 「私……笑ったり……できなくて」; N: 「結構よく笑ってませんか？」.
- Shows: In a Tk–Sk insert, Sk says she cannot smile. Later N tells her that she smiles quite often, and she answers 「私……笑えてる……？」.
- Status: SR (Sk) vs SR/OBS (N's perception, spoken). Rivals: (a) Sk's self-image lags her behaviour; (b) N reads her blank affect generously; (c) she smiles with N specifically.
- Diagnostic: "Sk is expressionless" is a self-report and a stock design. The text sets a counter-perception against it.
- Verif: Y.

**CA-DX-013 · Km's own accounts vs N's narrated readings (V03 library and "寝不足")**
- Src: U03#12, U03#13 (RV-12, RV-20). Tags: SUBTLE-CHAR; ATTRIB.
- Loc: V03:s019:p0168–0171 vs p0232; s019:p0285 → p0291. Anchor: 「隠れたわけじゃ、ない」; 「寝不足で、フラついた」 → N: 「でもあれは」.
- Shows: N narrates Km's flight from the library as humiliation. Km later denies hiding because the two were together. She blames her stumble on lack of sleep, and N's narration disputes this (でもあれは).
- Status: NP (N's reading) vs SR (Km). Rivals: N's reading may be right (Km face-saving), or N may be projecting.
- Diagnostic: The record must keep Km's self-reports and N's attributions apart. The V03 Km arc is otherwise told wholly in N's interpretive voice.
- Verif: Y.

**CA-DX-014 · Km brings the news of Tm's pass to N first, in tears, grabbing his jacket**
- Src: U06-D16. Tags: SUBTLE-CHAR; ORDINARY.
- Loc: V06:s023:p0303–0306. Anchor: 「上着の裾をギュッとつかんでくる」.
- Shows: Km's first act on hearing the news is to come to N's classroom and grip his jacket hem.
- Status: OBS (conduct, narrated by N). Rivals: (a) N as her primary confidant; (b) proximity or convenience; (c) relief shared with a club co-worker.
- Diagnostic: Behavioural trust evidence that sits outside the romantic frame. It should weigh in Km→N more than her verbal insults.
- Verif: Y.

**CA-DX-015 · N's first 友達 label for Km is drawn out by a child**
- Src: U03#20 (R-003). Tags: SUBTLE-CHAR; LING-AMBIG.
- Loc: V03:s021:p0292–0297. Anchor: 「お兄さんは、ねーちゃんの彼氏なんですか？」 → 「……あ、はい。友達です」.
- Shows: Km's younger sibling asks whether N is her boyfriend, then whether he is her friend. N first retreats to "only the same club" (p0295), looks away from the child's gaze, and then concedes 友達.
- Status: OBS. Rivals: (a) a genuine category reached under a direct question; (b) social convenience before a child.
- Diagnostic: N's 友達 is a category he reaches for under direct questioning (see CA-DX-066). Its first use for Km is reactive, not volunteered.
- Verif: Y.

**CA-DX-016 · Rico's performance is marked by non-N narrators without settling sincerity; Rico initiates the Y-identification**
- Src: U07-D13, U07-D18; U10 §9.5. Tags: SUBTLE-CHAR; LITERARY.
- Loc: BW-V07:s001:p0104; V07:s023:p0011, p0014, p0035; V08_5:s023:p0263. Anchor: 「白玉が無邪気を装い」; 「八奈見先輩と私、似てるのかな」.
- Shows: Third-person narration (not N) labels Rico's manner as 装い or as switching. Rico is the one who proposes that she and Y are alike. In V08.5 she states a strategic principle: 「秘密は握ったままのほうが、主導権を握れます」.
- Status: NP (3P labels) + SR. Rivals: (a) strategic performer; (b) defensive performer (いい子 fatigue); (c) sincere warmth delivered in a performed register.
- Diagnostic: Rico's sincerity cannot be settled from N's view. The non-N narrations are the evidence for performance, but they never call her insincere.
- Verif: Y.

**CA-DX-017 · Yk's exclusion from the club's knowledge is charged to N by N himself**
- Src: U04-11. Tags: SUBTLE-CHAR; COUNTER-GEN.
- Loc: V04:s026:p0200–0206. Anchor: 「──全然、知らなかった」; N: 「蚊帳の外」.
- Shows: Yk learns she was left out of the club crisis. N's narration admits a reserve toward her (遠慮があったのは確かだ) and separates her 『状況』 (track ace, dual member) from her person.
- Status: SR (Yk) + NP (N's self-indictment).
- Diagnostic: "Yk the cheerful outsider" is partly a product of the others' treatment. The narrator owns this.
- Verif: Y.

**CA-DX-018 · N misreads Y's wink as a wish to attend the Christmas party**
- Src: U04-10. Tags: SUBTLE-CHAR; ATTRIB.
- Loc: V04:s033:p0249–0251 → p0263. Anchor: 「片目をパチパチつぶる」 → 「実は…出たかったんだな」.
- Shows: Y signals N with a wink to help her exit (the club-magazine pretext). N fails to read it and concludes she wanted to go.
- Status: OBS (wink) + NP (N's wrong conclusion). INF: the wink requested rescue.
- Diagnostic: N's stated reading of Y is wrong here, and the text shows the cue. It is a clean calibration point for N's reliability on Y (cf. CA-DX-009).
- Verif: Y.

**CA-DX-019 · Kj shifts from "N and Yk are a couple" to an anticipated, unnamed girlfriend**
- Src: U06-D07. Tags: SUBTLE-CHAR; ROMANCE.
- Loc: V06:s026:p0019–0023. Anchor: 「彼女ができたら次は──」.
- Shows: Kj stops asserting a specific couple and speaks of a girlfriend to come, with no name attached.
- Status: SR (Kj). Rivals: (a) Kj's surveillance has updated; (b) a rhetorical move to fish for information.
- Diagnostic: Kj's beliefs about N's romance change within V06. A static "Kj believes N–Yk" misstates her state.
- Verif: Y.

**CA-DX-020 · Km's unseen fieldwork, then a public diversion**
- Src: U07-D11. Tags: SUBTLE-CHAR; COUNTER-GEN.
- Loc: V07:s012:p0064–0068 → s028:p0040–0041. Anchor: 「小鞠さんが内密で情報収集に動いてくれた」; N: 「一番向いてなさそうな役割だ」.
- Shows: As reports that Km gathered information covertly at five weddings. N assumed she was the least suited to such work.
- Status: OR (As) + NP (N's surprise). Rivals: none strong. The extent of Km's role rests on As's account.
- Diagnostic: Km's social limits are context-dependent. A shy-only model misses her covert competence. The report reaches N second-hand, so his picture lags.
- Verif: Y.

**CA-DX-021 · N's informant identification is his own inference from a sweet**
- Src: U06-D17. Tags: SUBTLE-CHAR; ATTRIB.
- Loc: V06:s023:p0212–0214. Anchor: 「情報の出所は教えられないな」; N: 「内通者が判明した」.
- Shows: 倉田 refuses to name a source. N infers Y from the 羊羹 she was eating.
- Status: OR (倉田's refusal) + NP/INF (N). Rivals: Y as informant (N's comic certainty) vs another source.
- Diagnostic: "Y informed on the club" is N's joke-inference, not a stated fact.
- Verif: Y.

## 3. Consequential linguistic ambiguities

**CA-DX-022 · N→Ti address as a contested barometer: objection, then a rule that becomes a privilege**
- Src: U05-16; U09-06; U09-13; U11-04; U11-06; CA-CL-U07-S-002; CA-CL-U09-011; SYN (corpus aggregation). Tags: LING-AMBIG; ROMANCE; CORPUS.
- Loc: V05:s002:p0541, p0575, p0760 → V06:s020:p0659–0660 → V08:s039:p0207, p0217 → BW-ARTWORKS:s001:p0059. Anchor: 「下の名前で呼ばないでください」 → 「温水さんなら構いませんよ」 → 「名字に『さん』付けなのに」.
- Shows: N mixes 馬剃さん and 天愛星さん in speech. Ti objects to the given name (V06). After her confession, Ti grants it as N's exclusive permission (V08). Y needles N for still using the surname. In BWA, N refers to her publicly as 馬剃さん, in a group reference. Per the U12 record, no spoken given name to Ti occurs in V09 or BW-V09 (carried).
- Status: OBS (forms) + INF (marked/unmarked pair: the surname for earnest speech, the given name for teasing; permission converts the marked form into a privilege). Rivals for N's non-use after permission: (a) avoidance of the commitment it would signal; (b) compliance with a rule he takes as still in force in public; (c) habit. (a) and (b) are not separable on the evidence (U11-06).
- Diagnostic: Narration's habitual 天愛星さん must not be read as N's spoken address. Address-change claims about this pair need speech tokens. Per U11-07, "new" claims must be checked against earlier UNIT_RECORDs, not the condensed sheets.
- Verif: Y (all four loci).

**CA-DX-023 · 「俺が……嫌なんだ」: "I hate the rumour" or "I hate being linked with you"**
- Src: U01#9 (S-029). Tags: LING-AMBIG; ROMANCE.
- Loc: V01:s033:p0138. Anchor: 「こんな噂が流れることが。俺が……嫌なんだ」.
- Shows: N's objection to the rumour about him and Y. The ellipsis leaves the object open. Y takes the second, wounding sense.
- Status: OBS (wording); UNRES (intended sense). Rivals: (a) N dislikes the rumour's harm to Y (other-directed, per RV-12); (b) N dislikes the association.
- Diagnostic: The V01 rupture turns on this ambiguity. Paraphrase in either direction erases the mechanism of misunderstanding.
- Verif: Y.

**CA-DX-024 · 「心は半分取られた」 is a context trap: the referent is Sōsuke, inside Km's insinuation**
- Src: U01#10 (RV-13, adopted). Tags: LING-AMBIG; ATTRIB; ROMANCE.
- Loc: V01:s035:p0120–0125. Anchor: 「あいつにお金、取られたんだろ？」 … 「心は半分取られた」.
- Shows: Read without p0120, the line looks like a confession about Y. In context it answers Km's teasing about money and a "delinquent" (cf. s033:p0377).
- Status: OBS. Disposition: removed from N→Y evidence at U01 (RV-13).
- Diagnostic: This is a classic excerpt error, and a quotation-driven corpus will make it.
- Verif: Y.

**CA-DX-025 · Unquoted dash-line declarations in focal 3P narration are narrator presentation, not quoted speech**
- Src: U12-04; U12-05; ANALYTIC_STATE rule (Δ U12). Tags: LING-AMBIG; LITERARY.
- Loc: V09:s038:p0026–0031. Anchor: 「──ずっと好きだった、ひばり。」.
- Shows: In a Sa-focal passage, the declaration appears as a dash-led line without 「」. It follows a narrator clause saying that the words he meant to take to the grave 「二人だけの秘密になった」 (p0030). The address around it also shifts. Sa uses ひばり unprompted earlier (V09:s036:p0227), reverts to ひば姉 (s038:p0014, p0026), and Hb then asks not to be called ひば姉 until morning (s038:p0027) (U12-05).
- Status: NP. That it was spoken: INF strong (from p0030), not OBS.
- Diagnostic: Counting this as a quoted confession inflates the corpus's explicit declarations. The same typographic test applies to other dash-lines in 3P sections.
- Verif: Y.

**CA-DX-026 · 「そういうんじゃない」: Y's denial formula, and the denial asymmetry**
- Src: U10-16; U12-17 (CA-CL-U12-R-013); SYN. Tags: LING-AMBIG; ROMANCE; CORPUS.
- Loc: V08_5:s046:p0043 → V09:s012:p0090 → V09:s028:p0676, p0692, p0726. Anchor: 「そういうんじゃないけどさ」; joint 「違いますが」; 「よくないよ?!　よくないけど、そういうんじゃないからね？」.
- Shows: Y repeatedly denies a *category* ("not that kind of thing") when others imply romance. N's denials are of *events* and proactive. The two once deny jointly in unison (V09:s012:p0090). In V09:s028:p0692, Y's 「よくないよ」 concedes non-indifference inside the denial.
- Status: OBS (tokens); INF moderate (asymmetry). Rivals: (a) face-saving; (b) literal category rejection; (c) group-protective (うちら, p0726).
- Diagnostic: Taking 「そういうんじゃない」 as a closed literal denial overreads it. Taking it as a coy admission overreads it the other way. The concession clause and the plural うちら are the details that matter.
- Verif: Y.

**CA-DX-027 · Y's 草介 → あなた at the climax: function OPEN**
- Src: U01#14 (D-4, S-004; OPEN). Tags: LING-AMBIG; ROMANCE.
- Loc: V01:s035:p0000–0004. Anchor: 「まだまだあなたのこと好きだから！」.
- Shows: In the climactic speech to Sōsuke, Y moves from his name to あなた.
- Status: OBS; function OPEN. Rivals: (a) formalisation that marks distance or closure; (b) intimacy (spousal あなた); (c) cadence.
- Diagnostic: A single-function gloss loses the ambivalence that the U01 disposition preserved.
- Verif: Y.

**CA-DX-028 · 部長 as title, vocative and reference: a trajectory across seven texts**
- Src: U03#1, U03#2, U03#3 (S-001); U04-19; U05-05; U07-D6; U08-D-13; CA-CL-U03-010; ANALYTIC_STATE (Δ U12); SYN. Tags: LING-AMBIG; CORPUS; SUBTLE-CHAR.
- Loc: V03:s013:p0088 → V03:s035:p0196 → V03:s035:p0806 → V04:s024:p0062 → V05:s000:p2737 → V07:s024:p0055–0057 → V07:s038:p0017 → V09:s016:p0089–0091. Anchor: 「部長なんて俺の柄じゃない」; 「頼むぞ──部長」; 「こんな時だけ部長扱い」.
- Shows:
  - N half-wishes, then disclaims, the role (V03).
  - Tm's 「ずっと部長って呼んでて」 ties the title to grief.
  - Km's first vocative 部長 to N comes at V03:s035:p0806.
  - N's narration keeps 玉木部長 for Tm after the handover (V04).
  - Km uses 部長 referentially to a third party (V05).
  - In V07, Y and Km use it as teasing, and N calls it opportunistic.
  - Rico's 部長さん (V07).
  - Rico's 和彦さん is announced as role-bound (V09).
- Status: OBS (tokens); INF (functions).
- Diagnostic: Three different errors are common: dating Km's first 部長 to V07 or BW-V06 (U08-D-13); reading the V07 tokens as a register shift; reading narration's residual 部長 for Tm as N's speech.
- Verif: Y (all loci).

**CA-DX-029 · Km's written channel is fluent; her spoken channel stammers**
- Src: U03#4 (CA-CL-U03-004); CA-EV-U09-010; U04-08; SYN. Tags: LING-AMBIG; SUBTLE-CHAR; CORPUS.
- Loc: V03:s035:p0689 → V08:s024:p0139; V04:s024:p0194. Anchor: 『私には文芸部しかないの！』; 「いますぐ２年教室の廊下にこい」; 「わ、わたしも」.
- Shows: Km's LINE messages (『』 or written) are unstuttered and forceful, while her speech keeps stutter and ellipsis. In anger she uses わたし (V04, a three-token base for that self-form).
- Status: OBS.
- Diagnostic: Quoting Km's written lines as speech misrepresents her voice. Generalising "Km cannot speak forcefully" ignores the written channel, and it ignores her fluency in safe contexts (U01 §5.3).
- Verif: Y.

**CA-DX-030 · Register break 私 → 俺 marks sincerity in N's public speech**
- Src: U09-08 (CA-EV-U09-016). Tags: LING-AMBIG; LITERARY.
- Loc: V08:s032:p0066 → p0098–0099. Anchor: 「俺は、俺だけは彼女を推す」.
- Shows: N's election speech begins in the public 私 and shifts to 俺 at the point of personal commitment. p0098 is narration and p0099 is the spoken 俺.
- Status: OBS (forms); INF (sincerity marking).
- Diagnostic: N's self-reference is situational (自分 to seniors, お兄ちゃん to Kj aloud, 私 in public speech). A fixed 俺 model misses the expressive switch.
- Verif: Y.

**CA-DX-031 · Face-work by formal address: Ti's あなた in appeals and 道重さん for "おばちゃん"**
- Src: U09-14. Tags: LING-AMBIG; SUBTLE-CHAR.
- Loc: V08:s028:p0254; V08:s016:p0265–0266. Anchor: 「私があなたに頼みたいんです」; 「いつもはおばちゃんって呼んでるのに」.
- Shows: Ti uses あなた to N in an earnest request. Before N, she addresses a familiar shopkeeper formally as 道重さん, and the shopkeeper remarks that she usually says おばちゃん.
- Status: OBS (+ OR by the shopkeeper).
- Diagnostic: Ti's formality is a performance tuned to audience and stakes, not a fixed trait. The shopkeeper's line is the only direct witness to her unguarded register.
- Verif: Y.

**CA-DX-032 · Attribution traps in short unattributed lines**
- Src: U01#4; U02#14 (RV-03); U02#15 (RV-08); U05-12; SYN. Tags: LING-AMBIG; ATTRIB; CORPUS.
- Loc: V01:s023:p0035; V02:s034:p0358–0359; V02:s022:p0007; V05:s002:p0659. Anchor: 「週末は家を空けるんですけど」; 「……浮気かもな」 + 「俺の軽口に」; 「ヌクちゃん、なんかあったの？」; 「やめてくれん？」.
- Shows:
  - Kj, not N, announces her weekend absence (V01).
  - The 浮気 joke is N's, attributable only through the next narrator clause 俺の軽口 (V02).
  - ヌクちゃん is 権藤's name for Kj, not Kj's name for N (V02).
  - 権藤's dialect forms (「やめてくれん？」, 「じゃんねっ」 at p0166) surface under stress (V05). The record notes that she never applies 好き to herself.
- Status: OBS (attribution re-checked).
- Diagnostic: The unit principals mis-attributed each of these lines (U01, U02). Quotation-based datasets will reproduce the errors unless the next narrator clause is read.
- Verif: Y.

**CA-DX-033 · 「泥棒猫」 refers to the sister, said by Y in sympathy with Rico**
- Src: U07-D3 (RV-11 REJECT of the principal claim). Tags: LING-AMBIG; ATTRIB; COUNTER-GEN.
- Loc: V07:s020:p0003–0004. Anchor: 「泥棒猫」.
- Shows: Y, weeping for Rico, calls the sister who married the man Rico loved a "thief cat". N inverts the referent in his reply.
- Status: OBS. The principal's "Y suspects Rico" is withdrawn.
- Diagnostic: The phrase reads naturally as Y–Rico rivalry. In context it is solidarity.
- Verif: Y.

**CA-DX-034 · 浮気 as the club's loyalty word, not a romantic charge**
- Src: U02#7; U06-D05 (R-V15); CA-EV-U09-029; SYN (see CA-DX-068 for Yk's V08.5 token). Tags: LING-AMBIG; CORPUS; ROMANCE.
- Loc: V02:s019:p0258 → V06:s023:p0482–0497 → V08:s022:p0001–0002. Anchor: 「浮気だよ？」; 「あの人たち」; 「う、浮気者」.
- Shows: Y calls a solo outing with H "cheating" (V02). Km's two 浮気 accusations target first the coaching group (「あの人たち」), then N's accepting a bet that risked 退部, and Yk then hijacks the word romantically (V06). Km's 「浮気者」 recurs for N's council work (V08, attribution INF).
- Status: OBS (tokens); INF (loyalty sense).
- Diagnostic: Counting 浮気 tokens as romantic jealousy inflates Km→N and Y→N. The default sense in the club is defection.
- Verif: Y.

**CA-DX-035 · N's standing 君 to 朝雲: his only second-person pronoun for her**
- Src: U02#12 (RV-04 REJECT of "once"). Tags: LING-AMBIG.
- Loc: V02:s027:p0317 (+ s021:p0000, p0154; s027:p0315, p0345). Anchor: 「君は彼女なんだから」.
- Shows: N addresses As with 君 five times in V02, which is unusual for him with a peer girl.
- Status: OBS. Rivals: (a) admonitory register (it appears in scolding frames); (b) social distance.
- Diagnostic: Pronoun counts for N need this exception. The principal's "once" was wrong.
- Verif: Y (p0317; others carried from RV-04).

**CA-DX-036 · Yk's grandmother's 「君も急いだ方がいいかもね」 is her conflation, not Yk→N evidence**
- Src: U02#10. Tags: LING-AMBIG; ROMANCE; ATTRIB.
- Loc: V02:s030:p0418–0422. Anchor: 「君も急いだ方がいいかもね」.
- Shows: Yk's grandmother praises Yk to N, winks and tells him to hurry. N does not understand.
- Status: OR (grandmother's assumption).
- Diagnostic: An adult's matchmaking wink is not evidence of Yk's feeling. It does show how others read the pair (cf. CA-DX-068).
- Verif: Y.

**CA-DX-037 · 温×虎: who is pictured is unstated, and N's ♂ is his own assumption**
- Src: U06-D06. Tags: LING-AMBIG; SUBTLE-CHAR.
- Loc: V06:s020:p0667–0678; V06:s028:p0193. Anchor: 「会長との並びは温水さんが左」.
- Shows: A BL-style pairing label 温×虎 circulates. Ti's photographic staging places N on the left of the president (Hb, 放虎原). N assumes the 虎 is male.
- Status: OBS (label, staging); INF (best reading N×Hb). The ♂ is N's assumption.
- Diagnostic: N's assumption is easily absorbed into the record as fact. The pairing is a fan-object inside the fiction, not a relationship.
- Verif: P (s028:p0193 verified; s020:p0667–0678 carried).

**CA-DX-038 · Sk's 「君の手……あったかい……」: literal referent, and the narrator hedges**
- Src: U08-D-05. Tags: LING-AMBIG; ROMANCE.
- Loc: SSS:s077:p0045. Anchor: 「君の手……あったかい……」.
- Shows: Sk remarks on the warmth of N's hand during a handshake. The literal referent is the hand that N's grip warmed, and N's narration hedges.
- Status: OBS. Rivals: (a) literal remark; (b) affective warmth toward N.
- Diagnostic: Excerpted, it reads as confession-adjacent. Sk's affect is never given in FI (ANALYTIC_STATE).
- Verif: Y.

**CA-DX-039 · 「（約１名除く）」: Kj's bride-candidate exemption has no settled referent**
- Src: U10-13 (U10 §9.6; C22). Tags: LING-AMBIG; ROMANCE.
- Loc: V08_5:s044:p0303. Anchor: 「（約１名除く）」.
- Shows: In Kj-focal narration, the women present are all 「お嫁さん候補」, with one exception left unnamed.
- Status: OPEN@end. Candidates: Rico (−3 points; hostile FI); Kj herself; Y (「プラマイ０」).
- Diagnostic: Any single referent claimed here is an overreach.
- Verif: Y.

**CA-DX-040 · BWA: title permission vs closing request; 「温水さんなら──」 truncated**
- Src: U11-02; U11-05. Tags: LING-AMBIG; ROMANCE.
- Loc: BW-ARTWORKS:s001:p0000 → s001:p0028 → s001:p0102. Anchor: 「二人きりなら構いませんよ？」; 「その、温水さんなら──」; 「二人の時だけでお願いします」.
- Shows: The title grants permission (構いません). Ti's last line requests (お願いします). Mid-story, 「温水さんなら──」 breaks off into a panic aside.
- Status: OBS; p0028 UNRES (the head of the V08 permission formula, CA-DX-022, vs mere panic truncation).
- Diagnostic: Quoting the title as Ti's line misstates her speech act. The truncation is a tempting place to read in a completed formula.
- Verif: Y.

**CA-DX-041 · Rico's terms for 田中 are references, never vocatives: お兄ちゃん → 先生 → お義兄さん**
- Src: U07-D2. Tags: LING-AMBIG; SUBTLE-CHAR.
- Loc: V07:s018:p0099–0102 → s039:p0146. Anchor: 「あの人のこと先生って呼んでるんです」; 「お姉ちゃんもお義兄さんも」.
- Shows: Rico explains that she switched from childhood terms to 先生 when her sister began calling him by his given name. At the epilogue, she refers to him as お義兄さん. None of the three is a vocative on page.
- Status: SR + OBS.
- Diagnostic: The address shift is Rico's own account of distancing. It is evidence of the feeling's history, and should not be read as a closed sequence.
- Verif: Y.

**CA-DX-042 · Narration leaks must be split by category**
- Src: U12-11; U12-16 (rejected rule CA-CL-U12-002; review CA-SR-050, O-04); ANALYTIC_STATE rule (Δ U12). Tags: LING-AMBIG; LITERARY.
- Loc: V09:s020:p0969; V09:s022:p0099; V09:s028:p0690. Anchor: 「八奈見さんの家には放虎原先輩から」; 「俺を見る八奈見さんの顔が」.
- Shows: N's narration, which normally says 八奈見, three times says 八奈見さん. This is a referential leak of his spoken form into narration.
- Also: V09's 3P sections name characters in ways that do not follow the focal agent's habit. The U12 draft rule "3P naming tracks the focal agent" (CA-CL-U12-002) was rejected at review. The one explicit metanarrative naming beat is 「ひば姉ではなく放虎原ひばりが、震える唇を開く」 (V09:s036:p0248), where narration marks the choice of name.
- Status: OBS. Categories to keep apart: referential leak, internal vocative, person shift.
- Diagnostic: Treating these leaks as an address change, or as Y-focal narration, misreads them. N's *spoken* 八奈見さん holds to corpus end (CA-CL-U01-016). Do not re-derive the rejected focal-naming rule from 3P name choices.
- Verif: Y (s036:p0248 re-read at revision).

**CA-DX-043 · 「先に言うことないかな」 → 「正解だ」: Y flags the topic, but the wanted answer stays open**
- Src: U05-09. Tags: LING-AMBIG; ROMANCE.
- Loc: V05:s002:p0490–0498 (with p0403). Anchor: 「先に言うことないかな、温水君」 → 「正解だ」.
- Shows: Y withholds the phone until N says the right thing. N's guess is not having accepted her chocolate, and her eyebrow confirms it (N's reading). Earlier N had passed over her offered chocolate (p0403–0404).
- Status: OBS + NP (N's 「正解だ」 is his reading of her reaction).
- Diagnostic: Whether Y wanted an apology for the snub, thanks, or acknowledgement is not stated. N's 正解 is his inference.
- Verif: Y.

**CA-DX-044 · Sudden です-forms as self-distancing irony**
- Src: U01#15 (S-006/S-019). Tags: LING-AMBIG.
- Loc: V01:s011:p0099. Anchor: 「見せる相手もいないですけど」.
- Shows: N drops into polite form to deliver a self-deprecating line to a peer.
- Status: OBS; INF (ironic function).
- Diagnostic: This is lost in plain English renderings. The same device recurs in Y's ironic teineigo (ANALYTIC_STATE, Y).
- Verif: Y.

## 4. Important ordinary-life details

**CA-DX-045 · Reciprocal custodians: two-way feeding and provisioning between Y and N**
- Src: U10-10; CA-CL-U10-R-008; CA-CL-U01-024–026; U12-14 (part); SYN. Tags: ORDINARY; ROMANCE; CORPUS.
- Loc: V05:s002:p0403 → V08_5:s015:p0041 → V09:s020:p0181 → V09:s036:p0014–0015. Anchor: Y: 「ほらほら、お食べ」; Y: 「私が面倒見てあげないと」; N: 「はい、これお食べ」; 「八奈見用の角砂糖」.
- Shows: Y offers N food with お食べ (V05) and frames N as needing her care (V08.5). By V09, N uses お食べ to Y and carries sugar cubes designated for her.
- Status: OBS (acts and tokens); INF (reciprocity). Rivals: (a) friendship care formalised as a running joke; (b) unacknowledged attachment; (c) habit and convenience (N's 「楽なので」, CA-DX-090).
- Diagnostic: The food channel is the most continuous Y–N medium in the corpus. Reading it only as Y extracting food from N misses the reversal. Reading it as romance overreads acts that each carry a comic frame. Whether N used お食べ before V08 was not checked (open question 143).
- Verif: Y.

**CA-DX-046 · Y's lost morning routine with H, noticed by H's mother**
- Src: U01#6 (R-010). Tags: ORDINARY; SUBTLE-CHAR.
- Loc: V01:s023:p0194. Anchor: 「最近、朝に迎えに来ないね」.
- Shows: Y reports that 草介's mother asked why she no longer comes to wake him in the mornings, and whether they had quarrelled (p0192–0196). The two families are close. Y laughs it off: he has a girlfriend, so her waking him would be odd. The loss of a daily routine is noticed by H's family before anything has been explained to them.
- Status: SR (Y) reporting OR (H's mother) + INF (the routine's role in the two families' life).
- Diagnostic: Y's loss is a loss of routine and family script, not only of a romantic object (U01 S-052). Corpora that keep only the confession scene lose this.
- Verif: Y.

**CA-DX-047 · The bento lunches ran on a mutual concealment protocol**
- Src: U01#7 (R-006). Tags: ORDINARY; ROMANCE.
- Loc: V01:s033:p0027. Anchor: 「何となくの不文律だ」.
- Shows: N describes an unspoken rule that the lunches stay hidden.
- Status: NP. INF: the rule frames the rumour leak and Y's later bid for public acknowledgement as a friend.
- Diagnostic: Without it, the rumour crisis reads as random gossip rather than the breach of a tacit agreement.
- Verif: Y.

**CA-DX-048 · Km's principled frugality and household constraint**
- Src: U01#17; U08-D-09; U10-15; U10-06; SYN. Tags: ORDINARY; SUBTLE-CHAR; CORPUS.
- Loc: V01:s035:p0109–0118 → SSS:s034:p0018–0020 → SSS:s019:p0012 → V08_5:s033:p0175–0177. Anchor: 「特濃……１０円、高いやつ」; 「安いか、否か──そ、それだけだ」; 「私立は無理」; 「まだハッキリとしてない」.
- Shows:
  - Km repays N in 1- and 10-yen coins and notes the 10-yen difference (V01).
  - She lunches on butter rolls and explains her choice by price alone (SSS).
  - She treats a ¥3000 図書カード as a resource.
  - In V08.5 she rules out private universities. Her Tokyo plan is an intention under research, not a plan.
- Status: OBS + SR.
- Diagnostic: Km's money is evidence about her household and her scruples, not just a gag. It also bounds any claim about her post-school plans (OPEN@end; N does not know of the plan).
- Verif: Y.

**CA-DX-049 · Y did not know N's given name**
- Src: U02#6. Tags: ORDINARY; LING-AMBIG.
- Loc: V02:s021:p0079. Anchor: 「私、知らなかったのに」.
- Shows: As calls N by his given name, to distinguish him from his sister (V02:s021:p0077). Y remarks that As knew it and she did not, and N's narration registers the surprise.
- Status: SR.
- Diagnostic: The friendship's information asymmetry is concrete here: N knows a great deal about Y, and Y did not know his given name. Address analyses must start from this.
- Verif: Y.

**CA-DX-050 · N's book economy: a thrice-weekly bookshop round, lunch money and one book per trip**
- Src: U08-D-08. Tags: ORDINARY; SUBTLE-CHAR.
- Loc: SSS:s019:p0003. Anchor: 「週三の巡回が高校入学以来の習慣だ」.
- Shows: N's reading life is a routine with a budget: lunch money diverted, one book per visit, and a fixed fast-food combo.
- Status: NP (N's self-description).
- Diagnostic: "N likes reading" is too generic. The text gives routine, budget and the site (精文館). Y's 「読まない本をなんで買うのよ」 (V03:s035:p0473) is the outside view of the same habit.
- Verif: Y.

**CA-DX-051 · Y's real diet in V07 (bananas, "air udon") and N's ramen promise**
- Src: U07-D10. Tags: ORDINARY; ROMANCE.
- Loc: V07:s026:p0266–0309. Anchor: 「ラーメンでも食べいかないか。おごるよ」; Y: 「私を太らせてどうするつもり？」.
- Shows: During the stakeout, Y eats bananas and mimes eating udon. She reflects on her H loss (「後悔なんてしてないから」). N collects her banana skins and offers ramen, framed as a return to 「いつもの八奈見さん」.
- Status: OBS + SR.
- Diagnostic: This is a quiet scene where Y's diet signals state, and N's care is enacted through food. It is evidence for CA-DX-045 that precedes V08.5.
- Verif: Y.

**CA-DX-052 · Kj's institutional life: student-council labour for the 卒業生を送る会**
- Src: U05-17. Tags: ORDINARY; COUNTER-GEN.
- Loc: V05:s000:p1550 → V05:s001:p0725–0726. Anchor: 「卒業生を送り出す準備で生徒会の仕事」; 「卒業生を送る会、成功させたい」.
- Shows: Kj comes home late from council work. She tells 権藤 that being vice-president is harder than she expected.
- Status: SR.
- Diagnostic: Kj has an institutional life and peers beyond N. A model built on her brother-focused speech alone is distorted.
- Verif: Y-corr (the 送る会 phrase is at s001:p0725–0726, across a witness line break; s000:p1550 reads 送り出す準備).

**CA-DX-053 · The password is N's birthday, on Kj's own phone**
- Src: U03#6 (RV-13). Tags: ORDINARY; ATTRIB; SUBTLE-CHAR.
- Loc: V03:s013:p0203. Anchor: 「パスワードはお兄様の誕生日」.
- Shows: Kj speaks of her own phone's password.
- Status: SR.
- Diagnostic: The principal and the neutral state first read this as N's phone. The correct reading is evidence about Kj's orientation, not N's security habits.
- Verif: Y.

**CA-DX-054 · N's date clothes: bought for N at Kj's urging, which N wrongly attributes to his father**
- Src: U06-D11. Tags: ORDINARY; SUBTLE-CHAR; LITERARY.
- Loc: V06:s012:p0188–0190 vs V06:s017:p0009. Anchor: 「買ったはいいがタンスの肥やし」; 「父親に勧めて買わせた『お兄様に似合う服』」.
- Shows: N assumes the jacket was his father's unused purchase. A Kj-focal passage reveals she had her father buy it for N, against this day.
- Status: NP (N's error) vs NP (Kj-focal, 3P).
- Diagnostic: This is a clean case of non-N narration correcting N on a domestic fact. It also documents Kj's anticipatory surveillance (search-history reading, s017:p0008).
- Verif: Y.

**CA-DX-055 · Yk lives near N, and her shampoo is kept at N's house**
- Src: U06-D04 (R-V12 REJECT of "near Km"); U12-14 (part); SYN. Tags: ORDINARY; ROMANCE.
- Loc: V06:s023:p0739, p0747–0751 → V09:s038:p0065–0066 → V09:s039:p0025–0030. Anchor: 「家、近いんだろ」; 「置きシャンプーはノイズすぎる」; 「──一緒の匂いだね」.
- Shows:
  - The 『焼塩』 nameplate is on N's walking route near home (V06).
  - By V09 Yk's shampoo stands in N's bathroom. N thinks of returning it, because 「付きあってもいない」.
  - Yk detects that N uses it and whispers 「一緒の匂いだね」. N feels a shiver 「恐怖とは別の」.
- Status: OBS + NP.
- Diagnostic: Proximity and habitual presence are the material basis of the Yk–N intimacy. N's own category judgement (「節度を保った友人関係」) sits beside a bodily response he does not name.
- Verif: Y.

**CA-DX-056 · An adult care network behind the "club rescue" of Yk**
- Src: U02#19. Tags: ORDINARY; COUNTER-GEN.
- Loc: V02:s030:p0105. Anchor: 「焼塩ちゃんのお母さんに会って」.
- Shows: Tk explains that the girls' track captain asked for her help, a link from her student-council days, and that the two of them went together to meet Yk's mother. That is how the club learned where Yk was.
- Status: OR (Tk).
- Diagnostic: The N-centred "club rescue" frame omits the senior and adult network (Tk's council ties, the track captain, Yk's mother and grandmother) that the text places behind it.
- Verif: Y.

**CA-DX-057 · N declines 朝雲's GPS device**
- Src: U02#16 (RV-06 REJECT). Tags: ORDINARY; ATTRIB.
- Loc: V02:s027:p0352–0354. Anchor: 「……いや、遠慮しとく」.
- Shows: N refuses the tracker and makes As promise not to use it.
- Status: OBS.
- Diagnostic: The principal and the neutral state recorded the device as surrendered to N. The error propagated, which shows how state errors in small objects travel.
- Verif: Y.

**CA-DX-058 · The 菓子折り is N's own apology gift for Km**
- Src: U03#7 (RV-11). Tags: ORDINARY; ATTRIB.
- Loc: V03:s035:p0473–0476. Anchor: 「一応、菓子折りも持ってきたし」.
- Shows: N brings a formal apology gift to make peace with Km. Y mocks it (「社会人じゃないんだから」).
- Status: OBS.
- Diagnostic: Provenance matters: this is not a gift from Y. N's repair style is formal, adult and procedural.
- Verif: Y.

**CA-DX-059 · Km's domestic load: fetching a sibling from nursery school beside her collapse**
- Src: U03#18 (S-011). Tags: ORDINARY; SUBTLE-CHAR.
- Loc: V03:s021:p0204. Anchor: 「い、妹、保育園に迎えに」.
- Shows: Km carries childcare duties during the V03 crisis.
- Status: SR.
- Diagnostic: Km's withdrawal is partly circumstantial (family load), not only emotional.
- Verif: Y.

**CA-DX-060 · Ti's cram-school consultation and family-cost reasoning**
- Src: U04-16. Tags: ORDINARY; SUBTLE-CHAR.
- Loc: V04:s019:p0302–0313 (+ p0391–0395). Anchor: 「塾」 (context).
- Shows: Ti weighs cram school against family expense.
- Status: SR.
- Diagnostic: Ti's academic struggle (cf. 「赤点を回避するのでやっと」, V08:s032:p0222) has a material and family dimension. Her council-elite image hides it.
- Verif: Y (p0303; the wider span read).

**CA-DX-061 · Food ownership: Km bites N's crepe, and N finishes it**
- Src: U04-17. Tags: ORDINARY; ROMANCE.
- Loc: V04:s013:p0584 → V04:s015:p0002, p0031. Anchor: 「クレープ」 (context).
- Shows: Km asks whether she may, then bites N's crepe without waiting. N realises afterwards (「俺のを食う感じだったのか」) and is scolded for remarking on it. He finds her small tooth-mark on the edge (s015:p0031).
- Status: OBS. Rivals: sibling-like ease vs indirect-kiss coding. The text notes the tooth-mark but does not code it.
- Diagnostic: Shared food between Km and N is ordinary intimacy that the text leaves uncommented. It needs recording without the romantic gloss that the Y–N あーん scenes invite.
- Verif: Y.

**CA-DX-062 · Birthdays: Y's (11/29, the meat day) and the misdirected rally card**
- Src: U04-18; U08-D-06; SYN. Tags: ORDINARY; ROMANCE.
- Loc: BW-V04:s001:p0182–0188 (= SSS:s063:p0180–0182) → SSS:s070:p0038–0046. Anchor: 「偶然見つけてさ」; 「温水君、私の誕生日知ってたんだ」; 「俺の誕生日、今じゃないんだけど」.
- Shows: N gives Y a birthday present, minimised as found by chance, and Y did not expect him to know the date. In the rally piece, the others celebrate N's birthday on the wrong day: the meat-day date belongs to Y. Y offers to take the card.
- Status: OBS.
- Diagnostic: "N's birthday is 29 Nov" is a common propagated error (U08-D-06). N's minimising of his gift is part of his care pattern (CA-DX-090).
- Verif: Y.

**CA-DX-063 · Chocolate provenance: Y's 自分用のチョコ, and N passing over her offered piece**
- Src: U05-08; U05-04 (part). Tags: ORDINARY; ROMANCE; ATTRIB.
- Loc: V05:s002:p0390–0394 → p0403–0404. Anchor: 「自分用のチョコを買う日でもあるの」; 「１個あげる。ほらほら、お食べ」.
- Shows: Y buys Valentine chocolate for herself and offers N one, and he skips past it. The heart-sphere chocolates belong to Hm (s001:p1015–1018, carried).
- Status: OBS.
- Diagnostic: This is an over-reading trap. Chocolate in V05 is not a reliable romantic token without provenance.
- Verif: Y.

**CA-DX-064 · Monthly 活動報告 and the camera: institutional routine as scene engine, and narrator belief vs device**
- Src: U11-10; U11-09. Tags: ORDINARY; COUNTER-GEN.
- Loc: BW-ARTWORKS:s001:p0095 → s001:p0088. Anchor: 「今月の活動報告を出しに来たんだけど」; 「今度はオートフォーカスで」.
- Shows: The club's monthly report brings N to the council room. The camera's autofocus corrects what N believed about manual shooting.
- Status: OBS.
- Diagnostic: Club bureaucracy is a recurrent, low-key engine of N–council contact. The camera detail shows that a narrator belief is not a fact.
- Verif: Y.

## 5. Competing romantic interpretations

**CA-DX-066 · The confession deferral is co-produced; 友達 becomes N's public formula**
- Src: U09-01; U10-05; U10 §9.8; CA-CL-U09-009/010; ANALYTIC_STATE (Ti→N, N→Ti); SYN. Tags: ROMANCE; LING-AMBIG; CORPUS.
- Loc: V08:s036:p0515 → V08:s038:p0012–0016 → s038:p0036–0041 → V08_5:s032:p0082–0084 → V08_5:s044:p0412. Anchor: 「温水さん、好きです」 → 「友達だと思ってたから」 → 「──まずは友達から始めませんか？」 → 「先送りを望んだのは天愛星さんだ」 → 「──馬剃さんは友達だよ」.
- Shows: Ti confesses. N, intending はい, says he thought of her as a friend and is surprised at himself (……あれ？). Ti converts his word into 「友達から」, which keeps the question open. In V08.5 N narrates that Ti wanted the deferral, though he does not think it can stay so. He answers two questioners publicly that she is a friend. 友達 is not repeated aloud in V09 (carried).
- Status: OBS (speech) + NP (N's attribution of the deferral). The attribution is UNRES: Ti's view is never given.
- Diagnostic: Two errors are blocked: "N rejected Ti", and "Ti chose to wait". The deferral is jointly made, and N's public 友達 coexists with a private sense that an answer is due. Confession pending, OPEN@end.
- Verif: Y.

**CA-DX-065 · The 人影: a datum withheld in two layers and never resolved**
- Src: U09-02; U09-18; U09-16 (part; three-fold motif per U09 R-002); CA-CL-U09-004 (rev.); ANALYTIC_STATE Q99; review CA-SR-042, O-02. Tags: ROMANCE; LITERARY; CORPUS.
- Loc: V08:s038:p0012–0015 (no figure in the climax) → V08:s039:p0281–0282. Motif: V08:s016:p0132 (Y), s030:p0007 (Sk), s039:p0281 (unnamed). Rival cues: V08:s036:p0469–0475, s030:p0048. Anchor: 「目の前をチラついた人影」; 「見慣れた人影」; 「まだなにも分からない」; Ti: 「ここにいる私より、先輩のこと」.
- Shows:
  - In the confession scene N meant to say はい (p0012) and said 「友達だと思ってたから」 instead.
  - Next day, he recalls that a figure flickered before him at that moment. No figure appears in the scene itself.
  - The only in-scene rival cue is Sk: N muses on her, and Ti protests.
  - 人影 occurs three times in V08. The first is Y, met in the bookshop just before N meets Ti (s016:p0132–0135). The second is Sk (s030:p0007). The third is the unnamed figure.
- Status: NP (referent withheld); UNRES, **unranked**. Candidates: Y (the first 人影; the scene of recollection, her face hidden at the window), Sk (the second 人影; the in-scene cue), Km, Yk, or none (a figurative image of the unchosen alternative). The principal's earlier "Y strongest" was withdrawn at U09. OPEN@end (not addressed in V08.5, BWA, V09 or BW-V09 per U10–U12).
- Diagnostic: A corpus that names the 人影 is inventing. Citing only one earlier 人影 occurrence tilts an unranked item, and the draft did exactly that by citing Sk alone. Ranking note: placed second in §5 at revision, below CA-DX-066, because the pending deferral governs every N→Ti claim; the order is contestable (EVAL).
- Verif: Y. Attr Y (rev.): s016:p0126–0136 re-read (N narrating; Y identified p0135).

**CA-DX-067 · Y's 「温水君は私のなんですけどっ?!」: disclaimed, never withdrawn**
- Src: U12-06; CA-CL-U12-R-012; U12-10 (7W2 caption); U12 §9.1. Tags: ROMANCE; LING-AMBIG.
- Loc: V09:s028:p0652 → p0672 → p0676 → p0692 → p0726. Anchor: 「温水君をどうするつもり?!」 → 「温水君は私のなんですけどっ?!」 → 「違うの。そういう意味じゃなくて」.
- Shows: When 小春 pulls N toward her own scheme, Y wrenches her hand free and claims N as hers. She at once disclaims the sense, concedes 「よくないよ」, and later reasserts 「うちらそういうんじゃない」. The colour plate's caption labels the moment 「錯乱」 (paratext).
- Status: OBS; intended meaning UNRES (OPEN@end, Q146). Rivals: (a) unguarded romantic possessiveness; (b) caretaker or club possessiveness triggered by N being used as an instrument; (c) competitive pride. Against (a): the disclaimers, and Y minds everyone. Against (b): 「よくないよ」 concedes non-indifference.
- Diagnostic: Both "immediately retracted" and "explicit admission" were draft errors (U12). The caption supports deniability, not either reading.
- Verif: Y (prose); the caption is carried from U12.

**CA-DX-068 · Yk toward N: teasing, catalyst or rival? 「浮気だよ」, 「誘おっかな」 and the outside readings**
- Src: U10-03; U10-04; U08-D-17; U02#11; U10 §9.2; CA-CL-U10-S-018; SYN. Tags: ROMANCE; CORPUS.
- Loc: V02:s030:p0246 → SSS:s030:p0027–0028 → V08_5:s035:p0118, p0130–0134 → V08_5:s046:p0041, p0054 → V08_5:s048:p0009. Anchor: 「でもぬっくんだし、大丈夫でしょ？」; 「ただのぬっくんだよ」; 「────浮気だよ」; 「ぬっくん、誘おっかな」; 「あとになって慌てても知らないよ」.
- Shows:
  - Yk treats N as safe (V02).
  - Track girls read the pair as a couple, and Yk answers 「ただのぬっくん」 (SSS).
  - In V08.5, Yk says 「浮気だよ」 into the phone to Y while staring at N.
  - She floats inviting N, while urging Y to invite him (p0041).
  - She warns Y 「あとになって慌てても知らないよ」.
  - She excludes herself: 「ぬっくんには、小鞠ちゃんと八奈ちゃんがいる」.
- Status: OBS; motive UNRES. Rivals: (a) teasing play; (b) a veiled claim (the rival reading); (c) a catalyst pressuring Y. **Lean (c), OPEN** (U10). It was Y, not Yk, who raised the night outing (V08_5:s046:p0019; U10 C08 REJECT).
- Diagnostic: From V08.5 on, Yk's interior about N is never given (CA-DX-113). The V06 insert is the only Yk interior bearing on N, and it is unnamed (CA-DX-069). So every reading of the V08.5 tokens rests on conduct. Third-party readings (track girls, grandmother CA-DX-036) are not evidence of her feeling.
- Verif: Y.

**CA-DX-069 · Yk's V06 insert: an interior that concedes an unnamed feeling, then a spoken denial heard only by Km**
- Src: U06-D01 (U06 l.307 reading restored at revision); review CA-SR-041. Tags: ROMANCE; LITERARY.
- Loc: V06:s023:p0559–0561 → p0576–0580 → p0617 → p0622. Anchor: 「自分にすら分からない不確かな感情で」; 「なんでぬっくんなのか」; 「友達として好きだけど、恋愛感情とかそういうのはないよ」.
- Shows:
  - In Yk-focal narration, Yk knows she is about to break the thing Km most values (the club), 「ただのエゴで。自分にすら分からない不確かな感情で」 (p0561).
  - Km asks why it has to be N (p0576). Yk answers aloud that she does not know 「なんでぬっくんなのか。でもあたし」 (p0578).
  - Later in the scene she denies romance to Km, explaining that N's lack of pushiness lets her relax and lean on him (p0617, p0622). N is absent.
- Status: NP (FI, Yk-focal, p0561) + SR (spoken, p0578, p0617). Readings of the p0561 feeling: (a) U06's accepted reading: the interior concedes an unnameable feeling that bears on N and tempers the later clean denial, and p0578 ties the unexplained choice to N; (b) the feeling is her drive to settle the club/race matter, with N as its occasion rather than its object. Both are live; (a) is the unit record's reading. The draft gave only (b).
- Diagnostic: N never hears any of this. Analyses that credit N with knowing Yk's position overreach. The spoken denial is the most explicit Yk→N *statement*, and it is negative. It sits beside an interior and a spoken 「なんでぬっくんなのか」 that do not fit a clean denial, so treating the denial as settling Yk→N is the error this entry blocks.
- Verif: Y. Attr Y (rev.): p0559–0582 re-read; p0578 is speech (「」), p0561 and p0580 are FI.

**CA-DX-070 · Y's standing account: she pre-empted N, she "rejected" him**
- Src: U09-15 (S-062 REJECT); U01#12; CA-CL-U09 §9.4; SYN. Tags: ROMANCE; SUBTLE-CHAR; CORPUS.
- Loc: V01:s037:p0021–0025 → V01:s035:p0139 → V06:s018:p0089 → V08:s025:p0038. Anchor: 「告ってもないのに振られてない？」; 「だって温水君だし」; 「むしろ私が温水君を振ったほうだよね」; 「むしろ私が振った側だよね」.
- Shows: At V01's end, N says he seems to have been rejected without confessing, and Y agrees. Before Yk, Y dismisses the romantic reading with 「だって温水君だし」. Y repeats the "I was the one who did the rejecting" account to different listeners in V06 and V08, near-verbatim.
- Status: SR (a standing account, not an improvised joke). Whether it is accurate depends on how V01:s037 is read.
- Diagnostic: Y's self-positioning toward N is stable across seven volumes. It frames every later Y→N signal as occurring inside her own declared non-romance. The V06 form 振ったほう differs from V08 振った側 (§1.5).
- Verif: Y.

**CA-DX-071 · N's R-adjacent self-comparisons with Y across the corpus**
- Src: U01#11 (R-008); U02#5; ANALYTIC_STATE (N→Y, Δ U12); SYN. Tags: ROMANCE; SUBTLE-CHAR; CORPUS.
- Loc: V01:s033:p0417 → V02:s030:p0519 → V09:s028:p0474–0475. Anchor: 「八奈見と正面から向かい合えたんだろうか」; 「八奈見と自分の差を感じる」; 「なぜが俺は胸が詰まって、言葉が出なくなる」.
- Shows: N measures himself against Y (V01, V02) and, in V09, is moved without an object he can name as he looks at her (「なぜが」, source spelling).
- Status: NP. Rivals: (a) admiration and moral comparison; (b) unacknowledged attachment; (c) situational affect. N→Y: UNRES, OPEN@end.
- Diagnostic: These are the strongest N-interior passages on Y. Each is a comparison or an affect without an object, not a statement of feeling. Neither "N loves Y" nor "N is indifferent" survives them.
- Verif: Y.

**CA-DX-072 · 「なんなくはないけど」 and Y's 「……そんなこと？」: four live readings**
- Src: U01#13 (RV-10; S-027). Tags: ROMANCE; LING-AMBIG.
- Loc: V01:s029:p0849–0862. Anchor: 「なんなくはないけど。断るんだろ？」; 「……そんなこと？」.
- Shows: N half-admits that something is at stake and presses Y on whether she will refuse a rival's approach. When he dismisses the topic as minor, Y repeats 「そんなこと？」 with displeasure.
- Status: OBS; motive UNRES. Rivals (U01): pique at being trivialised; jealousy-adjacent; friend's concern; comic beat.
- Diagnostic: This is an early, equivocal N→Y and Y→N exchange. Taking one reading destroys the record's preserved underdetermination.
- Verif: Y.

**CA-DX-073 · Kj→N in V05: 「佳樹、妹だよ?!」 and the belief that N loves a man**
- Src: U05-01; U05-02; U05-13; CA-CL-U05-016. Tags: ROMANCE; LITERARY; SUBTLE-CHAR.
- Loc: V05:s002:p0717–0735 → V05:s002:p1137. Anchor: 「言えるわけないじゃん！　佳樹、妹だよ?!」; 「──男の人なんだもん！」; 「本命の妹チョコです！」.
- Shows: In a 3P scene N does not hear, 権藤 accuses Kj of loving N and not saying so. Kj answers that she cannot say it because she is his sister, that siblings part, and that N loves a man. Later she gives N a 「本命の妹チョコ」, an invented category.
- Status: SR (Kj, in a scene N does not hear). Romantic-type vs familial construal: UNRES (OPEN@end). The frame (権藤's 「私と同じじゃん」) equates it with a crush. Kj's own words frame it as a sibling's love facing separation.
- Diagnostic: Two errors: crediting N with knowledge of this scene, and settling Kj→N either way. The 本命 + 妹 coinage shows the category problem in miniature.
- Verif: Y.

**CA-DX-074 · Kj's 「お兄様に恋をするんです！」 is a prediction about 小春, not a self-declaration**
- Src: U12 §9.6 (P DX-04, confirmed); U07-D7. Tags: ROMANCE; ATTRIB.
- Loc: V09:s028:p0071–0075; cf. V07:s039:p0191–0193, V07:s041:p0039–0041. Anchor: 「お兄様に恋をするんです！」; 「お兄様の妹は佳樹だけですが」.
- Shows: In V09 Kj predicts that 小春 will fall for N. In V07 she guards the "sister slot" against Rico. In the V07 coda she argues partner-eligibility to 権藤 (「あの人でいいなら佳樹でも──」, cut off).
- Status: OBS (prediction) + SR (V07).
- Diagnostic: The V09 line is the corpus's most quotable misattribution trap for Kj→N. The V07 coda line, cut mid-sentence, is the closer evidence, and it is truncated.
- Verif: Y.

**CA-DX-075 · Km's single red heart, and her KOMARI password guess**
- Src: U05-03 (CA-CL-U05-014, OPEN@end); U07-D19. Tags: ROMANCE; SUBTLE-CHAR.
- Loc: V05:s001:p0165 → V05:s001:p0819–0824 → BW-V07:s001:p0129–0135. Anchor: 「一つだけ赤みの強いハート形」; 「１個だけ！」; 「──ＫＯ ＭＡ ＲＩ」.
- Shows: Among the chocolates, one heart is redder. When N asks about the red heart, Km freezes, says there was only one, blushes, and blames a lack of material. In BW-V07, while Y and Rico argue over whose name N's password is, Km slips in and types her own name. Y notices and asks about it (p0132–0133), and Km turns away to her phone (p0134–0135).
- Status: OBS (conduct); maker and intent of the heart: unstated; UNRES. The password: she follows Y's own proposal (p0103). Her hiding is unexplained.
- Diagnostic: These are the two strongest behavioural Km→N cues. Both are opaque by design, and no Km interior corroborates them (CA-DX-113).
- Verif: Y. (The draft's "Y-corr" was withdrawn: the U05 row already placed p0822 in s001; see §1.5.)

**CA-DX-076 · BWA's close: Ti scopes the setting, not the act, and corrects N's apology**
- Src: U11-03; U11-08; U11-14; CA-CL-U11-012. Tags: ROMANCE; LITERARY.
- Loc: BW-ARTWORKS:s001:p0099–0102. Anchor: 「人前で胸元を見られると、ちょっと」; 「あ、ごめん。嫌だったよね」; 「二人の時だけでお願いします」.
- Shows: Ti objects to N's gaze *in public*. N apologises, presuming she disliked it. She whispers that such things are for when they are alone. The story ends on this line, undeflated.
- Status: OBS. Rivals: (a) romantic permission; (b) teasing revenge; (c) face-saving. Motive OPEN@end (Q127). This framing did not recur in V09 (U11-17 MISS).
- Diagnostic: This is the corpus's clearest undeflated romantic close inside a gag piece. It qualifies the "peaks are always deflated" generalisation (CA-DX-114). The frame-weight rule applies: a bonus story does not revise main-line facts by itself.
- Verif: Y.

**CA-DX-077 · Rico's kiss offer: Rico does not frame it as a test; N relabels it as a joke**
- Src: U07-D8. Tags: ROMANCE; LITERARY.
- Loc: V07:s036:p0063–0065 → V07:s038:p0008–0020. Anchor: 「キス──しましょうか」; 「あれはただの後輩ジョーク」; 「──意気地なし、ですね」.
- Shows: Rico, serious-faced, offers a kiss. When N does not take it, she says 「なーんだ、しないのか」. N tells himself it was a joke, and she calls him 意気地なし. The colour plate (00017) gives her a coy smile against the prose's 真面目な顔 (U07 §10.4).
- Status: OBS (offer) + NP (N's relabelling). Rivals: (a) test of N; (b) sincere impulse; (c) teasing performance.
- Diagnostic: N's "joke" label is a self-protective NP, not Rico's framing. The plate tilts the scene toward teasing and must not decide it.
- Verif: Y.

**CA-DX-078 · 「このままじゃいけないよな……」: spoken half-consciously, referent cued but not named**
- Src: U12-02; CA-CL-U12-R-007; ANALYTIC_STATE Q145. Tags: ROMANCE; LITERARY.
- Loc: V09:s039:p0121–0126. Anchor: 「このままじゃいけないよな……」; 「青く染まった舌を俺に見せる天愛星さん」.
- Shows: After reflecting on the trio's futures, N pictures Ti, murmurs the line 無意識に beside Km, and a sparkler drops. The narration closes 「夏はまだ始まったばかりだ」.
- Status: OBS (spoken); referent INF moderate. Rivals: (a) the pending answer to Ti (cued at p0123); (b) a general sense that nothing can stay as it is (p0121–0122); (c) Y, who is on page.
- Diagnostic: Neither "N's last interior line" nor "the closing beat" holds (both rejected at U12). The image undercuts the resolve, and the corpus ends with the answer to Ti pending.
- Verif: Y.

**CA-DX-079 · The rainy night (Sa and Hb): suggestive wording, then the cut. Unranked**
- Src: U12-03; U12 §9.2 (P and S rankings both REJECTED). Tags: ROMANCE; LITERARY.
- Loc: V09:s034:p0187–0207 → s034:p0341 → s036:p0075, p0093, p0103 → s038:p0015–0016. Anchor: 「……独りだと、寒い」; 「娘を傷物にされたんだ」; 「──今夜は帰ってこない」.
- Shows: On the night, Sa gives Hb his shirt, she embraces him and says she is cold alone, and her trembling is 「未知への怖れ」. He lays his hand on hers, and the scene cuts. Afterwards come Sa's 「遅くまで一緒にいた」 and Hb's FI that she used his feeling. The fathers' charges (傷物, 手を出す) are interested and opposed. The present night (V09:s038) is treated the same way.
- Status: UNRES (unranked). Rivals: (a) sexual contact; (b) non-sexual comfort and staying out late.
- Diagnostic: Ranking (a) over-reads the fathers' interested ORs. "No sexual inference from 傷物" under-reads the scene's own wording. Both drafts erred.
- Verif: Y.

**CA-DX-080 · Hb's 「かつての想い」 and her departure: referent leans to Sa; departure carries a return clause**
- Src: U10-07; U12-12; CA-CL-U10-023 (rev.); CA-CL-U12-R-006. Tags: ROMANCE; SUBTLE-CHAR.
- Loc: V08:s035:p0029 → V08_5:s043:p0036 → V09:s036:p0251 → V09:s016:p0342 → V09:s038:p0010, p0019–0023. Anchor: 「とうの昔にすんだ話だ」; 「ごめんね、ひばり」; 「弘人のことが好きって言えなかった」; 「いつかは笑って戻ってこれる日が」.
- Shows:
  - Hb calls the matter long settled (V08).
  - In V08.5 her mother's apology sits beside Sa's.
  - In V09 Hb says she could not tell Sa she loved him.
  - Her 「戻ってこない」 is revised by Hb herself into a possible return.
  - Narration says the pair have not chosen to be a public couple.
- Status: SR + NP. Referent of the 想い: INF strong (Sa), not closed. Departure: SR, deferral rather than break.
- Diagnostic: "Hb left for good" and "Hb's past feeling was a family matter" are both overstatements at corpus end.
- Verif: Y.

**CA-DX-081 · Sa and 小春: a pretence never agreed, later conceded as 偽物**
- Src: U12 §9.4; U12-01; CA-CL-U12-R-003. Tags: ROMANCE; LITERARY.
- Loc: V09:s036:p0113–0117 → V09:s041:p0013–0014 → s041:p0026 → s041:p0047–0048. Anchor: 「恋人を装っているだけだ」; 「フリをするという同意すらなく」; 「偽物でも、私にはそれでいいの」.
- Shows: 小春 declares a relationship publicly with a false alibi. A period of pretence follows, with no agreement even to pretend (Sa-focal). In a spring-of-中1 coda placed after the afterword, 小春 concedes 偽物 and Sa wants it to become real. Her last line, 「これでいいんだよね、ひば姉」, goes unheard.
- Status: NP (Sa-focal) + SR (小春). The Sa↔小春 couple ends within the corpus (V09:s034:p0381 「別れよう！」).
- Diagnostic: "A child's lie by her own account" and "an agreed pretence" were both rejected. Sa's love for 小春 is sincere and compromised at once.
- Verif: Y.

**CA-DX-082 · Sk's 「間違えた」 and 「次は……天愛星ちゃんの番」**
- Src: U04-03. Tags: ROMANCE; SUBTLE-CHAR.
- Loc: V04:s033:p0124–0146. Anchor: 「君は私と……付き合いたいの……？」 → 「……そっか……間違えた……」 → 「次は……天愛星ちゃんの番……」.
- Shows: After N catches Sk, she asks publicly whether he wants to date her. On his denial she says she was mistaken, then hands the turn to Ti.
- Status: OBS; 「間違えた」 OPEN. Rivals: (a) she misread N's intent; (b) she was testing him; (c) she was staging a set-up for Ti, cued by p0146.
- Diagnostic: The Ti turn makes Sk's agency as a matchmaker live as early as V04. Reading the scene as Sk's own romantic bid alone misses it.
- Verif: Y.

**CA-DX-083 · Tk's 「彼氏いるから──って、なんの話よ」: a self-cancelled boundary**
- Src: U04-02. Tags: ROMANCE; LING-AMBIG.
- Loc: V04:s027:p0168–0170 (with p0104, p0184). Anchor: 「だって私、彼氏いるから──って、なんの話よ」.
- Shows: In joking BL-role banter with Sk, Tk invokes her boyfriend, then catches herself.
- Status: OBS. Rivals: (a) a comic boundary within restraint; (b) a staged refusal of Sk.
- Diagnostic: Reading Sk→Tk as a rebuffed romance from this line over-reads banter.
- Verif: Y.

**CA-DX-084 · Y's dating denial is a document N reads, and it cites a non-existent club rule**
- Src: U07-D9. Tags: ROMANCE; LING-AMBIG; LITERARY.
- Loc: V07:s020:p0094–0100. Anchor: 「文芸部は恋愛禁止だし、そういうのないから」.
- Shows: In a Y-voiced first-person text that N reads, Y tells Rico that she and N are not dating, citing a rule the club does not have, and adds a dismissive simile (クラゲ).
- Status: SR (Y, within a written frame read by N). The rule is false (no such rule anywhere in the corpus; carried).
- Diagnostic: The frame (a document N reads) and the fabricated rule are both needed to weigh this denial. It is performed and mediated.
- Verif: Y.

**CA-DX-085 · V03 festival: N's 「余計な誤解」, Km's 「邪魔じゃないか？」, Y's 「学園祭マジック」 and Y's relief**
- Src: U03#8, #9, #10, #11 (RV-08, RV-09, CA-CL-U03-022, RV-31). Tags: ROMANCE; COUNTER-GEN.
- Loc: V03:s029:p0363–0364; V03:s013:p0369; V03:s027:p0013 (+ p0038); BW-V03:s001:p0094–0096. Anchor: 「余計な誤解は避けたい」; 「私、邪魔じゃないか？」; 「学園祭マジックにはまだ早い」; 「ホッと息をついた」.
- Shows:
  - N avoids looking like a date with Km, whom he files as 妹枠.
  - Km checks whether she is a third wheel.
  - Y defers what she takes to be N's confession, a misreading, and the narration disclaims access to her thoughts (p0038).
  - In BW-V03, Y relaxes when Yk calls N merely ぬっくん.
- Status: OBS + NP. Rivals for Y's relief: jealousy-adjacent vs relief at avoided awkwardness.
- Diagnostic: The festival is dense with *misread* romance. Each line is a forestalling or a misunderstanding, not a signal. Colour plate 00004's caption inverts N's line (U03).
- Verif: Y.

**CA-DX-086 · N's 「意外とショック」 at Km's rumoured boyfriend, self-attributed to being beaten to it**
- Src: U08-D-07. Tags: ROMANCE; SUBTLE-CHAR.
- Loc: SSS:s088:p0098–0099. Anchor: 「意外とショックを受けている自分に驚く」; 「先を越されたせいに違いない」.
- Shows: N is surprised by his own shock and assigns it to rivalry.
- Status: NP (self-attribution, hedged by 違いない). Rivals: (a) competitive pique; (b) protective or sibling-like; (c) unacknowledged attachment.
- Diagnostic: "N is jealous of Km's boyfriend" converts a hedged self-account into a fact.
- Verif: Y.

**CA-DX-087 · Kj "saw a hug" that N's narration does not contain**
- Src: U06-D09. Tags: ROMANCE; ATTRIB.
- Loc: V06:s020:p0549–0551 vs V06:s014:p0348–0373. Anchor: 「手をにぎり抱擁する二人の姿を」.
- Shows: Kj describes a hand-holding embrace at the shore. N's account of the event has only the rescue and the finger-interlacing, and he concedes the misunderstanding is understandable.
- Status: OR (Kj) vs NP (N). UNRES.
- Diagnostic: This is one of several places where N's narration and a sister's report diverge (cf. CA-DX-054). Neither is privileged by default.
- Verif: P (s020 verified; s014 range carried).

**CA-DX-088 · Who left N and Yk alone in the infirmary**
- Src: U06-D14. Tags: ROMANCE; ATTRIB.
- Loc: V06:s034:p0038–0040 → V06:s036:p0087. Anchor: 「あたしたちを二人きりにしてくれたんじゃない？」; 「檸檬ちゃんに頼まれて二人にしたけどさ」.
- Shows: Yk implies that the others left on their own. Y later reveals that Yk asked her to leave them alone.
- Status: SR (Yk, misleading) + OR (Y).
- Diagnostic: Yk staged the private talk (cf. CA-CL-U10-S-018: Yk staged the Nagoya outing). The pattern bears on the catalyst-vs-rival question (CA-DX-068).
- Verif: Y.

**CA-DX-089 · 「抜け駆けは禁止」: written channel vs speech, and an unstated referent**
- Src: U04-06. Tags: ROMANCE; LING-AMBIG.
- Loc: V04:s011:p0418 → V04:s036:p0120–0123. Anchor: 『口説くのが目的じゃないからね。抜け駆けは禁止だよ』; 「温水君、抜け駆けは禁止だからね？」.
- Shows: First, Y's LINE warns N not to pursue Ti during the operation. Later, while squeezing his muffler (the one he lied about, CA-DX-119), Y repeats the phrase aloud.
- Status: OBS. The referent of the spoken repetition is unstated: Ti, the club, or Y herself.
- Diagnostic: The spoken token reads as possessive. Its written precedent frames it as operational.
- Verif: Y.

## 6. Evidence against attractive but over-broad generalisations

**CA-DX-090 · N's care is narrated as habit, convenience and minimisation: against "N is quietly devoted to Y"**
- Src: U08-D-14; U04-18 (part); U10-14; SYN. Tags: COUNTER-GEN; ROMANCE; CORPUS.
- Loc: SSS:s082:p0046–0048 → BW-V04:s001:p0188 → V08_5:s048:p0103–0106. Anchor: 「八奈見が嬉しそうならそれでいい。楽なので。」; 「偶然見つけてさ」; 「俺は家の土産に買ったから」.
- Shows: N goes along with Y's memory because it is easier. He presents a birthday present as a chance find. He gives Y もなか he bought "for home", having remembered that she could not afford them in Nagoya (p0103), and Y draws her own inference (「……ほう」). The SSS also shows N competitive (s021) and reneging on a promise (s034) (carried).
- Status: NP + OBS. Rivals: (a) genuine low-investment habit; (b) the minimising frame as N's self-protection around care; (c) comic deflation convention.
- Diagnostic: Every caring act toward Y carries N's own deflating frame. "Devoted" and "indifferent" both ignore half the evidence. The もなか detail (he remembered her lack of money) is the counter-counterexample.
- Verif: Y.

**CA-DX-091 · Yanami had noticed N before E1: against the "invisible narrator" self-image**
- Src: U01#1 (S-044). Tags: COUNTER-GEN; SUBTLE-CHAR.
- Loc: V01:s017:p0054. Anchor: 「いつも一人で下駄箱直行してるから目立つし」.
- Shows: Y tells N that his solitary habits make him conspicuous.
- Status: OR (Y).
- Diagnostic: N's premise of invisibility is falsified at the start. Later "N is overlooked" claims need this anchor.
- Verif: Y.

**CA-DX-092 · 「通り雨に翼を休める鳥」: a measurable error in N's social model**
- Src: U01#18. Tags: COUNTER-GEN; LITERARY.
- Loc: V01:s031:p0006–0007. Anchor: 「通り雨に翼を休める鳥みたいなもの」.
- Shows: N predicts that the girls' presence in the club is temporary shelter, and the ending falsifies it.
- Status: NP (prediction by N).
- Diagnostic: N's forecasts about others are an unreliable narrator's forecasts, and the text marks them as such.
- Verif: Y.

**CA-DX-093 · N's careless breach of Ay's confidence: against "discreet N"**
- Src: U02#8 (RV-22). Tags: COUNTER-GEN; SUBTLE-CHAR.
- Loc: V02:s030:p0624–0629. Anchor: 「しまった。そこまでは知らなかったのか」.
- Shows: N mentions to Yk that Ay and As have kissed, assuming she knew, and it shakes her.
- Status: OBS; inadvertent (RV-22 adopted).
- Diagnostic: N's discretion is not reliable under emotional pressure. The breach falls at Yk's most vulnerable moment.
- Verif: Y.

**CA-DX-094 · Yk manages her own "flight", and the warm-up scold is over-eagerness**
- Src: U02#18; U02#20 (RV-24). Tags: COUNTER-GEN; SUBTLE-CHAR.
- Loc: V02:s032:p0068–0070; V02:s036:p0167. Anchor: 「誰か見張ってくれてないと」; 「勝手に走り出そうとして」.
- Shows: Yk asks others to watch her because she knows her tendency to bolt. Later she is scolded for starting to run before the warm-up, which is eagerness rather than escape.
- Status: SR + OBS.
- Diagnostic: "Yk runs from feelings" as a trait ignores her self-management. The p0167 line is a gloss trap.
- Verif: Y.

**CA-DX-095 · "N confessed to Km": the line went to a group chat, glossed as "I won't quit"**
- Src: U03#5 (S-007); CA-EV-U03-029; U09 §9.5. Tags: COUNTER-GEN; ROMANCE.
- Loc: V03:s035:p0748–0751 → p0786 → p0788. Anchor: 「ずっと文芸部のグループトークで話してるよ」; 『俺、ずっと一緒にいるから』; 「辞めないから」.
- Shows: N's 『ずっと一緒にいるから』 was typed. Yk reveals that the exchange was visible in the club's group chat. N's gloss confines it to staying in the club.
- Status: OBS. Readings: (A) club commitment (favoured by the gloss); (B) personal commitment (not excluded).
- Diagnostic: "N confessed" is an overclaim. Its publicity is part of the scene's comedy and ethics.
- Verif: Y.

**CA-DX-096 · N's self-blame against his conduct: he offered help repeatedly**
- Src: U03#15 (R-004); U03#14. Tags: COUNTER-GEN; SUBTLE-CHAR.
- Loc: V03:s021:p0119 → V03:s035:p0570. Anchor: 「何度も手伝うって言ったんですけど」; 「間違うのは俺だ」.
- Shows: N reports that Km refused his repeated offers. He later assumes 結果責任 in narrated thought, not speech.
- Status: OBS + NP.
- Diagnostic: N's self-indictment is not evidence of neglect. His conduct contradicts it.
- Verif: Y.

**CA-DX-097 · "Yk accepted a date": the 1500 m race wager**
- Src: U03#19 (S-012). Tags: COUNTER-GEN; ROMANCE; ATTRIB.
- Loc: V03:s029:p0482–0484. Anchor: 「んじゃ、１５００ｍで勝負ね」.
- Shows: The "date" is a race challenge with conditions set for fairness.
- Status: OBS.
- Diagnostic: A misreport in a draft became a romance datum. The text has a contest.
- Verif: Y.

**CA-DX-098 · Kj's Eve sighting: whom she saw is never named, and her two accounts are unreconciled**
- Src: U04-04; U05-20. Tags: COUNTER-GEN; ROMANCE; VARIANT.
- Loc: V04:s033:p0030 → V05:s002:p0032. Anchor: 「夏の合宿で見覚えがあります」; 「市の生徒会合宿」.
- Shows: Kj identifies the person she saw on Christmas Eve as someone recognised "from the summer camp" (V04), and later as from the city council camp (V05).
- Status: SR; UNRES. The comic Tm reading is sustained but not settled.
- Diagnostic: Supplying a name (e.g. N's companion) imports a fact. The two "camp" phrases may refer to different events.
- Verif: Y.

**CA-DX-099 · Y's Christmas Eve: her accounts are compatible, not a cover story; the latte comes from ××君**
- Src: U04-14; U04-15. Tags: COUNTER-GEN; ATTRIB.
- Loc: V04:s024:p0139–0141; V04:s026:p0261–0267. Anchor: 「普通に家族と過ごす予定だけど」; 「××君が私の前にカップを置きました」.
- Shows: Y's stated Eve plans are consistent with what follows. In Y's embedded serial, ○○君 is with Ｊ子 and ××君 brings the latte.
- Status: SR + OBS (serial text).
- Diagnostic: "Y lied about Eve" and "○○君 = N brings the latte" are both attribution errors.
- Verif: Y.

**CA-DX-100 · 「すごく楽しみにしてた」 → 縁切り: a romantic reading deflated in the next line**
- Src: U05-18. Tags: COUNTER-GEN; LITERARY.
- Loc: V05:s000:p0875–0883. Anchor: 「すごく楽しみにしてた」 → 「『縁切り』のパワースポット」.
- Shows: N wonders whether Y was looking forward to the outing with him, and she explains that the destination is a break-up shrine.
- Status: OBS.
- Diagnostic: This is a standard deflation beat. Taking the first line alone as Y→N evidence is a quotation error.
- Verif: Y.

**CA-DX-101 · N chose his high school with Kj's preference in mind**
- Src: U05-14. Tags: COUNTER-GEN; SUBTLE-CHAR.
- Loc: BW-V05:s001:p0144–0148. Anchor: 「無理してツワブキを目指したのだ」.
- Shows: N aimed for Tsuwabuki so that Kj, who admired it, would not give it up to follow him elsewhere. He then doubts himself (うぬぼれ).
- Status: NP (N's self-account) with self-doubt.
- Diagnostic: N→Kj care is anticipatory and costly, which counters "Kj's attachment is one-sided". It comes from a bonus witness (frame weight L).
- Verif: Y.

**CA-DX-102 · Y at 蒲郡: by her own words, monitoring, not sabotage**
- Src: U06-D12. Tags: COUNTER-GEN; ROMANCE.
- Loc: V06:s017:p0044–0046. Anchor: 「監視」; 「ぶち壊すまではやりすぎ」.
- Shows: Y presents her presence as surveillance and sets a limit on interference.
- Status: SR.
- Diagnostic: "Y sabotaged N's date" over-reads. Her self-limit is explicit (motive rivals: curiosity, protectiveness, jealousy).
- Verif: Y.

**CA-DX-141 · Y's kicks and the spoon: against "Y attacks N whenever Ti is praised" and "Ti fed N twice"**
- Src: U12 §4 (R #16, R #23; P claims withdrawn at U12); review O-05; added at revision. Tags: COUNTER-GEN; ROMANCE.
- Loc: V09:s032:p0025–0027, p0041–0043, p0049–0051, p0088–0090; V09:s034:p0076–0080. Anchor: 「八奈見のローキックが入る」; 「なんでまた蹴られたの？」; 「はい、一緒に悪いことしましょう」 → 「バクリ」.
- Shows:
  - Y kicks N four times in one festival sequence.
  - Only p0043 follows N's praise of Ti. p0027 follows the reveal of the outing (Ti hits him too). p0051 follows N's praise of Y's *own* eating. p0090 has no praise at all.
  - Ti offers N a spoonful once (s034:p0076–0077), and Y intercepts it (p0080).
- Status: OBS. Y's motive for the kicks is unstated, so any reading is INF.
- Diagnostic: Two U12 draft errors of exactly this kind ("kicks whenever Ti is praised"; "two feeding gestures") were withdrawn at review. A jealousy pattern built on the kicks needs the full distribution, and it does not survive it. The interception is a single, located act.
- Verif: Y. Attr Y: all five loci re-read at revision.

**CA-DX-103 · Ti's 「温水さんの言うことが分かってきました」 concerns Tk, not N**
- Src: U06-D08. Tags: COUNTER-GEN; ATTRIB; ROMANCE.
- Loc: V06:s020:p0643–0653. Anchor: 「最近ようやく温水さんの言うことが分かってきました」.
- Shows: The line answers N's defence of Tk's good side, after Ti reviews Tk's council work.
- Status: OBS.
- Diagnostic: Excerpted, it reads as Ti warming to N. In context it is a reassessment of Tk.
- Verif: Y.

**CA-DX-104 · The 仮廃部 cause is N's hearsay; his own exit was very public**
- Src: U07-D4 (RV-03); U07-D16; U07 §10.3. Tags: COUNTER-GEN; LITERARY.
- Loc: V07:s039:p0007–0009 vs V07:s036:p0017–0024; V07:s032:p0097–0104. Anchor: 「多少の騒ぎになったらしい」; 「この騒ぎ、さすがに無風とはいかない」.
- Shows: N attributes the club's provisional closure to Km's forgotten mishap (らしい). The text earlier shows his own public exit carrying a bride past the car park, with teachers (甘夏, 小抜) present as wedding guests.
- Status: NP (cause = N's attribution); OBS (the public scene).
- Diagnostic: Treating the cause as fact blames Km. The text supports at least equal weight on N's exit.
- Verif: Y (s032 guest list carried).

**CA-DX-105 · N's 物足りなさ about Yk and Km tracks role loss, not romance**
- Src: U07-D12. Tags: COUNTER-GEN; ROMANCE.
- Loc: V07:s012:p0027–0028; V07:s024:p0440. Anchor: 「なんとなく物足りなさを感じる」.
- Shows: N feels a lack after the class reshuffle separates him from Yk, and again as Km's role shifts.
- Status: NP.
- Diagnostic: The same word recurs for both girls in role-change contexts. Reading it as longing for one of them is selective.
- Verif: Y.

**CA-DX-106 · Km's 死ね is not always embarrassment**
- Src: U08-D-04; CA-EV-U09-006, -023; SYN. Tags: COUNTER-GEN; LING-AMBIG; CORPUS.
- Loc: SSS:s037:p0038–0040; SSS:s042:p0045; SSS:s054:p0101; SSS:s088:p0103; V08:s036:p0144–0150; V08:s039:p0022. Anchor: 「し、死ね……！　十回くらい、死ね」; 「しっ、死ね！　いま、ここで！」.
- Shows: Km's 死ね appears as a rebuke of N's crude joke that her siblings are her children (SSS s037), as flustered deflection elsewhere, and twice in V08.
- Status: OBS (tokens: 5 in 4 SSS works, plus V08). Functions vary: rebuke, embarrassment, mock outrage.
- Diagnostic: A single-function gloss ("tsundere embarrassment") flattens Km's voice. s037 is a moral rebuke.
- Verif: Y.

**CA-DX-107 · Y and Hm: an unwitnessed scene shows reciprocal care, against N's 「設定」 scepticism**
- Src: U08-D-18. Tags: COUNTER-GEN; SUBTLE-CHAR.
- Loc: SSS:s043:p0000 → SSS:s091:p0059. Anchor: 「二人は親友設定です」; 「親友という設定だが、俺はまだ信じていない」.
- Shows: The s043 story's heading jokes that the two are "set up" as best friends. Its content (N absent) shows mutual care. N separately says he does not believe the friendship.
- Status: OBS (3P) vs NP (N's scepticism).
- Diagnostic: Accepting N's view erases a Y relationship that exists outside his sight.
- Verif: Y.

**CA-DX-108 · Y does use あたし**
- Src: U08-D-12; CA-CL-U02-S-002. Tags: COUNTER-GEN; LING-AMBIG.
- Loc: V02:s019:p0228 (+ two SSS tokens, carried). Anchor: 「ひょっとして温水君、あたしってチョロそう」.
- Shows: In casual, self-mocking speech Y uses あたし (otherwise 私).
- Status: OBS. Since V03, recent あたし tokens in the corpus are all Yk's (ANALYTIC_STATE).
- Diagnostic: "Y never uses あたし" is false. "あたし marks Yk" holds only as a tendency.
- Verif: P (the V02 token verified; the SSS tokens carried from U08).

**CA-DX-109 · A farce misidentification does not revise V08's waking bed encounter**
- Src: U10-02; U10 §9.1 (principal §8.1 withdrawn); ANALYTIC_STATE rule (frame weight). Tags: COUNTER-GEN; LITERARY.
- Loc: V08:s039:p0092–0093 → V08_5:s044:p0263–0266; V08_5:s010:p0003; BW-V08_5:s001:p0343. Anchor: 「寝ぼけた佳樹が俺のベッドに入ろうとして」; 「寝ぼけて布団にもぐりこんでくる佳樹」.
- Shows: In V08, N was awake when Kj tried to get into his bed, and she gave a wrong-room excuse. The V08.5 farce, in which N mistakes a sleeping body, is a separate incident. Kj's habit is corroborated by V08.5:s010 and by her comic self-incrimination in BW.
- Status: NP (N's account) + OBS (corroboration).
- Diagnostic: Bonus or farce set pieces do not revise main-line facts. Merging the two incidents corrupts the Kj→N record.
- Verif: Y.

**CA-DX-110 · 恋川: the BW framing alone would mislead; restoration motive and loyalty co-present**
- Src: U10-18. Tags: COUNTER-GEN.
- Loc: V08_5:s040:p0008–0009. Anchor: 「達成したら必要な機材をそろえて、再出発を図るのだ」.
- Shows: In the main collection, 恋川's money-making has a self-restoration aim alongside loyalty to As.
- Status: NP (3P, 恋川-focal).
- Diagnostic: Single-source characterisation from a bonus story misleads. The collection gives the second motive.
- Verif: Y.

**CA-DX-111 · Adults misdiagnose N; a child names him plainly**
- Src: U09-04 (revised). Tags: COUNTER-GEN; SUBTLE-CHAR.
- Loc: V08:s020:p0114–0118 → V08:s024:p0081. Anchor: 「ついに好きな相手ができたんだな」 → 「いや違う」; 「とーへんぼく！」.
- Shows: Ay confidently diagnoses a crush and is wrong. Km's small brother 進 calls N an oaf.
- Status: OBS.
- Diagnostic: Outsiders' diagnoses of N are not evidence. The text stages their failure, and gives the plain verdict to a child.
- Verif: Y.

**CA-DX-112 · The beef rule: a comic family-money signal that must not be over-read**
- Src: U01#16; RV-17 (household strain = weak inference). Tags: COUNTER-GEN; ORDINARY.
- Loc: V01:s029:p0350–0358. Anchor: 「義務教育中は家庭じゃ牛肉を食べちゃいけない」.
- Shows: Y reports a family rule that she half-attributes to her father. N's "company policy" quip turns the scene sadder (「お父さん、いま何やってたかな……」).
- Status: SR + OBS; household strain: weak INF (RV-17), not fact.
- Diagnostic: Building a poverty or estrangement model of Y's family on this gag over-reads it. Ignoring it loses a real but unclear signal.
- Verif: Y.

## 7. Material literary findings

**CA-DX-113 · Interiority is allocated by focal design: no Km interior about N anywhere; no Yk interior about N from V08.5 on**
- Src: U10-12; U02#1; U09-07; CA-CL-U01-003/004; CA-CL-U10-R-011 (a V08.5-scoped finding, carried forward from U10 onward); U06-D01; review CA-SR-040, O-06. Tags: LITERARY; ROMANCE; CORPUS.
- Loc: V01:s018:p0007 (Y-focal) → V02:s034:p0094–0273 (Yk-focal 3P inside a main chapter) → V06:s023:p0559–0580 → V08_5:s012:p0046–0049 → V08_5:s033:p0179–0181 → V09:s041 (Sa-focal coda). Anchor: 「自分にすら分からない不確かな感情で」 (Yk FI, V06); 「あたしのことを──好きだった。」 (Yk FI about Ay, V08.5); 「かつて好きだった──その人に。」 (Km FI about Tm, V08.5).
- Shows:
  - N's first person dominates. Third-person sections rotate focalisers: Y, Yk, Kj, Tk/Sk, the council, 2-C, 小春, Hb/Sa.
  - V02 breaks the convention by placing an unlabelled Yk-focal section inside a main chapter, so the decisive scene excludes the narrator.
  - **Yk:** the one Yk-focal interior that bears on N is V06:s023, and it is unnamed and contested (CA-DX-069). From V08.5 on, Yk's FI concerns Ay, never N.
  - **Km:** Km-focal FI exists, but its object is Tm (V08.5). No Km interior about N is recorded anywhere (U03, U10, U12; carried).
- Status: OBS (structural). Both absence claims are carried from the unit records (U06, U10–U12) and were not re-swept here.
- Diagnostic: The romantic ambiguity around Yk and Km is produced largely by design. From V08.5 on, any claim about Yk's interior feeling for N is INF from conduct or OR. For Km this holds throughout. Before V08.5, the V06 insert must be weighed and not erased. The draft stated "anywhere in the corpus" for both. That stretched a V08.5-scoped finding and contradicted U06.
- Verif: Y (loci). Attr Y (rev.): V06:s023 and V08_5:s033 focal agents re-read. Absence: N (carried; scope as stated).

**CA-DX-114 · Romantic peaks are usually deflated, with located exceptions**
- Src: CA-CL-U06-007 (qualified); U11-14; U12-02; U05-18; SYN. Tags: LITERARY; ROMANCE; CORPUS.
- Loc: V05:s000:p0875–0883 → V09:s020:p0931–0935 → V09:s039:p0124–0126 vs BW-ARTWORKS:s001:p0102. Anchor: 「『縁切り』のパワースポット」; 「ジュース買うから、お金貸して」; 「線香花火の玉がポトリと落ちた」; 「二人の時だけでお願いします」.
- Shows: High-charge moments are cut by bathos (a break-up shrine; a loan for juice) or by an image (the dropped sparkler). BWA ends undeflated.
- Status: OBS (pattern) + EVAL (that it is a governing device).
- Diagnostic: "The series always deflates" is over-broad. "Sincere moments are rare" ignores how the deflation frames rather than cancels them. The exceptions sit in bonus frames, which bears on frame weight.
- Verif: Y.

**CA-DX-115 · N knows only what he witnesses: knowledge attribution across focal boundaries**
- Src: U04-01; U05-01; U06-D01; U12 (s039:p0078); CA-CL-U01-004; SYN. Tags: LITERARY; ATTRIB; CORPUS.
- Loc: V04:s027:p0000–0198 → V04:s029:p0039 → V05:s002:p0735 → V06:s023:p0617 → V09:s039:p0078. Anchor: 「俺に知るすべはないが」; 「一組の男女が別れ」.
- Shows:
  - The Tk–Sk kiss and Sk's motive are 3P material that N states he cannot know (V04).
  - Kj's 「男の人なんだもん」 (V05) and Yk's denial to Km (V06) are scenes N does not hear.
  - Of the V09 trio's drama, N knows only that "a couple broke up".
- Status: OBS (narration's own disclaimers) + INF (attribution rule).
- Diagnostic: This is the most common analytical error: crediting the narrator with the reader's knowledge. Every N-centred claim needs a check against the focal boundary.
- Verif: Y.

**CA-DX-116 · V01 builds irony against its narrator: the bento verdict and the rumour assembled from N's own lines**
- Src: U01#3; U01#8 (RV-04). Tags: LITERARY; SUBTLE-CHAR.
- Loc: V01:s018:p0012–0015 → s021:p0147–0150; V01:s017:p0019 + s033:p0328. Anchor: 「誤差みたいなもの」 → 「旨っ！」; 「結婚してくれ！　だな」 → 「結婚してくれとか二人きりがどうとか」.
- Shows: Y's Intermission (s018) reveals her effort before N dismisses the difference and then exclaims. The rumour that wrecks the lunches is built from phrases N himself spoke aloud. The narrator never notices.
- Status: OBS + NP.
- Diagnostic: V01 establishes that the narrator's account can be wrong in ways the text makes visible. That licenses reading N against himself later.
- Verif: Y.

**CA-DX-117 · V02's withholding: the わがまま is never shown; Yk's primping is explained 40k characters later**
- Src: U02#2 (RV-10); U02#9. Tags: LITERARY; ROMANCE.
- Loc: V02:s034:p0388–0392 + image `00018` → V02:s019:p0030 → s030:p0643–0647. Anchor: 「最初で最後のわがまま」; 「昨日、きれいに磨いたばかり」 → 「可愛く見られたいって、思っちゃったの」.
- Shows: Yk's "first and last selfishness" with Ay is named but its content withheld. The plate fits the walk home, and any identification is HYP. Her polished appearance is shown early and explained in her confession.
- Status: NP (withholding); HYP (the image).
- Diagnostic: Filling the わがまま from the illustration, or treating the primping as unmotivated, both break the disclosure design.
- Verif: Y (prose); image not re-viewed.

**CA-DX-118 · V03 disclosure: a withheld identity and a registration N never learns**
- Src: U03#16 (CA-CL-U03-003); U03#17 (CA-CL-U03-020); U03#2 (CA-CL-U03-015). Tags: LITERARY.
- Loc: V03:s016:p0007; V03:s037:p0023; V03:s035:p0577–0583. Anchor: 「眼鏡をかけた３年生」; 「形だけの部員として登録」; 「文芸部部長の温水和彦です」.
- Shows:
  - A "third-year with glasses" is left unidentified (HYP).
  - A third-person coda reveals a nominal registration unknown to N.
  - N falsely introduces himself as club president, and procedure waives the point.
- Status: NP + OBS.
- Diagnostic: State tracking must separate what readers learn from what characters learn. The false 部長 claim is a performative act, not yet a fact.
- Verif: Y.

**CA-DX-119 · The muffler: plant, payoff and N's small lie**
- Src: U04-05. Tags: LITERARY; ROMANCE; SUBTLE-CHAR.
- Loc: V04:s011:p0414 → V04:s033:p0330 → V04:s036:p0107–0117. Anchor: 「手編みのマフラー」; 「前から冷える日にはたまにしてたよ」; 「──俺は八奈見に噓をついた」.
- Shows: A muffler appears in N's fantasy of Ti as sister, then as a real gift. When Y asks, N lies about when he got it, and then reflects that he simply wanted to.
- Status: OBS + NP (self-reported lie).
- Diagnostic: This is the corpus's clearest small, motive-free lie by N to Y. 「ただ少しだけ、そうしたかっただけだ」 resists both romantic and strategic glosses. Y's squeeze of the muffler (CA-DX-089) follows.
- Verif: Y-corr (locator, §1.5).

**CA-DX-120 · V05's mystery construction: a fair-play clue and a misdirection inversion**
- Src: U05-11; U05-06. Tags: LITERARY.
- Loc: V05:s000:p0171–0172 → V05:s002:p0205–0208, p0220. Anchor: 「ゴンちゃんは────うん、あの子は関係ないよね」; 「無理言って、先生に会いに」; 「ずっと好きでした！」.
- Shows: Kj's overheard phone call plants 権藤 early. The school visit the plot treats as incidental was sought deliberately by a visitor in order to meet a teacher.
- Status: OBS.
- Diagnostic: V05 works as a fair-play puzzle. Plot summaries that report only the solution lose how the text distributes clues.
- Verif: Y.

**CA-DX-121 · 「ずっと一緒だよ。兄さん。」 → 「ずーっと一緒ですよ──お兄様」: the embedded fiction's ending echoed**
- Src: U05-15. Tags: LITERARY; ROMANCE.
- Loc: V05:s001:p1355 → V05:s002:p1537. Anchor: 「ずっと一緒だよ。兄さん。」; 「ずーっと一緒ですよ」.
- Shows: The closing line of a fiction in the volume is echoed by Kj's closing line to N.
- Status: OBS (echo); INF (thematic link to her 「ずっと一緒にはいられない」, CA-DX-073).
- Diagnostic: The echo frames Kj→N through a fictional sibling romance. It is a structural cue, not a declaration.
- Verif: Y.

**CA-DX-122 · Embedded texts: whose writing is shown, and N's is withheld**
- Src: U06-D15; U07-D20; U09-09; U01#20; SYN. Tags: LITERARY; CORPUS.
- Loc: V06:s020:p0371; V07:s039:p0054–0130; V08:s024:p0173 + s039:p0054–0060; V01:s029:p0252–0263. Anchor: 「一番に原稿を完成させた俺」; 『夕暮れ長屋の始末人』; 「人気の美少女、２年生のＡ子」; 「貧乏くさい味だな」.
- Shows:
  - V06 shows the club members' texts (Km 『或る面白い女』, Y 『君に決めた』, Yk 『トコトコトコ』), but N's manuscript is withheld.
  - Rico's 時代小説 echoes names and has a dead-sister analogue.
  - Y's serial supplies the Ａ子 / ××君 aliases that the in-world newspaper echoes.
  - Km's V01 story rhymes with N's omurice verdict.
- Status: OBS (texts); HYP (mappings to characters).
- Diagnostic: Embedded texts are a major oblique channel of characterisation. Mapping them one-to-one to real persons is HYP (U06 S-031). N's withheld writing is a consistent gap.
- Verif: Y.

**CA-DX-123 · Key outcomes are narrated obliquely: the race result and the bouquet**
- Src: U06-D03; U07-D5. Tags: LITERARY.
- Loc: V06:s034:p0042–0053; V07:s034:p0075–0078 → s039:p0158. Anchor: 「帰宅部、入りそこねたよ」; 「前の組の忘れ物かな」.
- Shows: Yk's race result is given only through her 「帰宅部、入りそこねたよ」 and N's 「勝った後だからこそ」; the decision moment, time and video verdict are not narrated. The bouquet reaches みのり through staff lost property, and whether she knows its origin stays OPEN.
- Status: OBS.
- Diagnostic: "The race is not shown" and "Rico gave みのり the bouquet" are both wrong. The text shows the outcome through its consequences.
- Verif: Y (s039:p0158 carried).

**CA-DX-124 · Collection structure: no non-N first-person narrator in SSS; section band ≠ story time; one V08.5 story predates V01**
- Src: U08-D-01; U08-D-19; U10-01. Tags: LITERARY; VARIANT.
- Loc: SSS (44 works: 30 N first-person / 11 3P / 3 mixed); SSS:s050, s039, s089; V08_5:s028:p0022. Anchor: 「私まだ高１なんですが」.
- Shows: Heroines never narrate in first person; 3P is the alternative voice. SSS bands do not date stories. V08.5 includes a 1st-year May story.
- Status: OBS (counts carried from U08; V08.5 anchor verified).
- Diagnostic: Dating by placement, or assuming a heroine-narrated story, are both errors. The yr1 piece tests the assumption that V08.5 is all 2nd year.
- Verif: P (V08.5 verified; SSS counts carried).

**CA-DX-125 · Frames and codas: a bonus prolepsis and a post-afterword coda outside the contents**
- Src: U09-12; U12-01; ANALYTIC_STATE (Δ U12). Tags: LITERARY; VARIANT.
- Loc: BW-V08:s001:p0149; V09:s041:p0001–0049. Anchor: 「この１か月後」; 「これでいいんだよね、ひば姉」.
- Shows: The BW-V08 bonus ends with N's retrospective prolepsis: 「──この１か月後、俺は天愛星さんに告白されることになる。」. It places itself a month before the main volume's climax, and N muses that the signs may have been there already. V09's last story is a Sa-focal coda set in spring of 中1, outside the contents. It reframes the Sa–小春 couple and ends on an unheard aside.
- Status: OBS.
- Diagnostic: Reading order is not story order. The corpus's last line is a child's unheard aside, not N's.
- Verif: Y.

**CA-DX-126 · Comic supernaturalism transfers the election climax to Sk**
- Src: U09-11. Tags: LITERARY.
- Loc: V08:s032:p0104–0116. Anchor: 「私も……朝まで語りたい……」; 「志喜屋夢子……選手……交代……」.
- Shows: A cold draught, a blackout, and N finds himself in the wings while Sk takes the podium.
- Status: OBS (narrated); the blackout's mechanism is not explained.
- Diagnostic: The device removes N from his climax, and whether speech or costume won stays UNRES (U09 §9.8). Crediting N with the election outcome overreaches.
- Verif: Y.

**CA-DX-127 · Self-indicting narration beside comic self-acquittal**
- Src: U09-10; U02#3. Tags: LITERARY; SUBTLE-CHAR.
- Loc: V02:s027:p0204–0206; V08:s020:p0068 vs V08:s022:p0117–0118. Anchor: 「甘えた妄想だ」; 「同情と自己弁護にも似た」; 「情にほだされて流されたりはしないのだ──」.
- Shows: N indicts his own hope as indulgent fantasy (V02) and his motive as self-defence (V08). Days later he declares himself immune to being swayed, just before being swayed.
- Status: NP.
- Diagnostic: N's narration supplies both its own prosecution and its comic defence. Quoting either alone misrepresents him.
- Verif: Y.

**CA-DX-128 · The choral diagnosis 「そういうとこ」**
- Src: U09-05; CA-CL-U04-006; ANALYTIC_STATE (Δ U12). Tags: LITERARY; SUBTLE-CHAR; CORPUS.
- Loc: V09:s028:p0698–0699 (and V04, V08 tokens carried). Anchor: 「「そういうとこだよ温水君！」」.
- Shows: Several speakers (at least five across the corpus) tell N 「そういうとこ」. In V09 Y and 小春 say it in unison.
- Status: OBS.
- Diagnostic: The refrain is the cast's collective verdict on N's obtuseness or tactlessness (cf. CA-DX-009). It should be read as a running device, not a single judgement.
- Verif: Y (V09 token); others carried.

## 8. Textual variants and source discrepancies

**CA-DX-129 · Rico's class: 1-E in both of her own statements and in V08 narration; 1-F in headings, others' speech and V07/V09 narration**
- Src: U07-D14 (CA-CL-U07-R-001); U12-08 (CA-CL-U12-R-001); U12 §8.2; ANALYTIC_STATE Q133. Tags: VARIANT; CORPUS.
- Loc: V07:s012:p0209; V08:s036:p0120 (1-E, Rico); V08:s036:p0205 (1-E, narration) vs V07:s014:p0009, p0012; s015:p0002; s039:p0000, p0210; V09:s016:p0076, p0079, p0096 (1-F). Anchor: 「私、１─Ｅの白玉リコです」; 「１‐Ｅの応援合戦」; 「１─Ｆに話を聞きに行った」; 「Ｆ組の教室」.
- Shows: The discrepancy persists across three volumes. Y went to 1-F after hearing a 1-E self-introduction, without remark. A lie would have no motive or consequence.
- Status: UNRES (continuity variant), open since U07. Probable authorial or editorial slip. Carried as 1-F.
- Diagnostic: Do not harmonise. Character data that silently picks one class, or treats the 1-E statements as characterisation (a lie), are both errors.
- Verif: Y (V07 s012, s014; V08 s036:p0120; V09 s016:p0076). Other loci carried from U12 §8.2 (integration-verified).

**CA-DX-130 · BW → SSS: house-style revision; one witness, not two**
- Src: U08-D-10; U08-D-11; U08 §9 (S-024–S-030); CONCORDANCE §1; ANALYTIC_STATE (provenance rule). Tags: VARIANT; CORPUS.
- Loc: BW-V01:s001 vs SSS:s025 (Km turns, e.g. p0093, p0099, p0113); BW-V03:s001:p0059–0112 = SSS:s049. Anchor: (variant classes; no single anchor).
- Shows:
  - 81 of 874 paragraphs changed across six pairs.
  - The changes are mostly orthographic (47) and punctuation (13). There are 5 continuity fixes (シャツ→ブラウス ×3, フレア→プリーツ, 図書館→図書室). There are 6 characterisation-relevant changes, all in s025, mostly Km ellipsis reduction (14 → 7).
  - No scene, sentence or speaker is added or removed. SSS s049 is BW-V03 text split into its own spine item, not new material.
- Status: OBS (collation, U08; re-counted by the reviewer).
- Diagnostic: Three errors to avoid: "SSS re-voices Km", "SSS rewrites the stories", and counting BW and SSS as two corroborating witnesses. The s025 ellipsis edit is local and partial, and no characterisation claim may rest on it.
- Verif: N (collation carried from U08; reviewer-reproduced).

**CA-DX-131 · Rico–Kj contact exchange: a V08 claim, then a V08.5 "first" exchange**
- Src: U10-08; U10 §9.9; ANALYTIC_STATE Q114. Tags: VARIANT; SUBTLE-CHAR.
- Loc: V08:s016:p0185–0190 → V08:s036:p0230–0233 → V08_5:s038:p0006–0012. Anchor: 「最近私、佳樹ちゃんと連絡先交換したんですよね」; 「記念すべき和解」.
- Shows: Rico tells N (28 May) that she has exchanged contacts with Kj, and declines to explain. A V08.5 story stages what reads as a first exchange, on or after 13 June.
- Status: OPEN@end. Ranking: (i) authorial continuity slip ≈ (ii) Rico's bluff > re-exchange.
- Diagnostic: If (ii) holds, it is characterisation (Rico bluffing N). If (i) holds, it is not. The corpus cannot decide.
- Verif: Y.

**CA-DX-132 · Plates that contradict or augment the prose**
- Src: U06-D18; U05-19; U07-D8 / U07 §10.4; U12-10; U02 §10 (RV-10/12/13); SYN. Tags: VARIANT; LITERARY; CORPUS.
- Loc: V06:s030:p0137–0151 + plate `00015`; V05:s000:p3382 + plate 5; V07:s036:p0063 + plate `00017`; V09 colour plates 7W2, 7W3 vs s028:p0672, s034:p0012–0060. Anchor: 「ジャージの裾を指先でつまんで」; 「真面目な顔」; caption 「八奈見杏菜の錯乱」.
- Shows:
  - V06 `00015` draws N in shirt and slacks while the prose has him in a jersey.
  - V05's plate caption adds an address (「お兄様、…」) that the prose line lacks.
  - V07 `00017` gives Rico a coy smile against 真面目な顔.
  - V09 7W3 is a non-diegetic pin-up pairing, and 7W2's caption frames Y's outburst as 錯乱.
- Status: OBS (as filed by the units; images not re-viewed here except CA-DX-133).
- Diagnostic: Plates trail and quote dialogue (CA-CL-U01-001), but they are not scene evidence. Pin-up pairings and captions frame deniability or tone. Scene claims must come from the prose.
- Verif: P (prose loci verified; plates carried).

**CA-DX-133 · An illustration labels a referent the narrator feigns not to know (ごま塩くん)**
- Src: U09-03 (CA-EV-U09-032). Tags: VARIANT; LITERARY.
- Loc: V08:s030:p0283–0284 + V08:s031 image `i-0215`. Anchor: 「ごま塩君、誰かは知らんがヒドい言われようだな」; plate label 「↑ごま塩くん」.
- Shows: In Y's campaign speech for 桜井 (the food metaphors: 桜井 is 白米, his friends are 唐揚げ or ごま塩), she contrasts him with a 「ごま塩君」 who wounds people with a carving knife. N's narration claims not to know who that is, while asking why Y is looking at him (p0284). The plate (viewed) shows a girl shouting with raised fist before posters reading 「桜井弘人」 and 「大盛りご飯」. Inset is a sweating, N-like male figure labelled 「↑ごま塩くん」. INF: the girl is Y, from the scene; the plate has no name label.
- Status: OBS (image) + NP (N's feigned ignorance).
- Diagnostic: The plate resolves a joke the narration withholds. This is a case where illustration supplies information, and by the paratext rule it still cannot settle diegetic knowledge.
- Verif: I + Y.

**CA-DX-134 · Paratext is never story evidence: art book, profile fields and covers**
- Src: U11-01; U11-11; U11-12; U11-13; U08-D-15; U08-D-20; ANALYTIC_STATE (paratext rule, Δ U12). Tags: VARIANT; CORPUS.
- Loc: REF-ARTWORKS s096 (caption 「ＴＶアニメ第８話　放送記念イラスト」), s027, s037, s059 (「アニメからの逆輸入」); SSS image profile fields (birthdays; Kj "147kg" slip); V09 afterword. Anchor: (captions, as filed).
- Shows:
  - The BW-ARTWORKS cover is an anime-episode commemorative illustration.
  - The art book shows unpublished plate states (湯気なし, KEEP OUTなし) and an anime-originated design inside a V8 plate (per illustrator comment).
  - The book is incomplete: there is no captioned V08.5 art.
  - SSS has 0 scene illustrations and 41 chibis.
  - Character birthdays (Km 29 Mar, Yk 1 Aug, Kj 6 Jun) come from profile images, not prose.
- Status: OBS (as filed) + OR (creator comments).
- Diagnostic: Citing these as story text imports paratext and anime material into the novel record. The Kj "147kg" is a profile-sheet slip, not a fact.
- Verif: N (image-only material; not re-viewed here).

**CA-DX-135 · Ruby normalises small kana: the name てぃあら**
- Src: U12-09 (CA-CL-U12-R-002). Tags: VARIANT; LING-AMBIG.
- Loc: BW-V09:s001:p0107; V09:s028:p0560 (餃子〘ギヨウザ〙), s028:p0650 (形〘ぎよう〙); cast page 7W6. Anchor: 「２年Ｆ組ばそりてぃあら」.
- Shows: Ruby in this witness writes small kana at full size (ギヨウザ for ギョウザ). Ruby on Ti's name therefore cannot decide てぃ vs てい. Non-ruby witnesses (a diegetic zekken, the cast page) give てぃあら.
- Status: INF strong.
- Diagnostic: Name romanisations built from ruby will be wrong. The same mechanism affects 佳樹 (ruby じゆ vs cast page かじゅ).
- Verif: Y (BW-V09:p0107; both s028 ruby forms in the raw reading copy).

**CA-DX-136 · Minor continuity: 甘夏's age (28 located; 26 unlocated) and the doubled "8 days" in V04**
- Src: U07-D15; U07 §10.2; U04-09 (merged here at revision from former CA-DX-137). Tags: VARIANT.
- Loc: V07:s027:p0022; V07:s012:p0315; V04:s011:p0426 vs V04:s015:p0461. Anchor: 「甘夏古奈美、２８歳」; 『温水和彦　生誕祭まであと８日』; 「終業式まであと８日」.
- Shows:
  - A 3P narrator tag gives 甘夏's age as 28. The entering state's 26 had no locator in any record.
  - In V04, eight days is stated twice: on Kj's countdown banner to N's birthday (s011) and as the days left to the closing ceremony (s015). U04 records these as a chronology inconsistency against the volume's internal dating. That derivation was not repeated here.
- Status: OBS (all lines). 28 is located. 26 is unlocated and was not re-verified against V01–V06. The V04 inconsistency is INF (U04).
- Diagnostic: Unlocated state values propagate, which makes this a model case for requiring locators on cumulative facts. Chronology at the grain of days is unreliable and must not be used as evidence about characters.
- Verif: Y.

**CA-DX-137 · (retired at revision: merged into CA-DX-136)**
- The ID is kept so that existing cross-references do not break. Content: see CA-DX-136.

**CA-DX-138 · V08.5 witness and plate variants: 天星愛 typo and others**
- Src: U10-09. Tags: VARIANT.
- Loc: V08_5:s032:p0038 (+ plates i-0047, i-0219, i-0073; 体育大会 wording, as filed). Anchor: 「天星愛さん」.
- Shows: The text misprints Ti's name as 天星愛. U10 also lists plate and terminology variants.
- Status: OBS.
- Diagnostic: Typos are not address data. Search-based address counts will miss this token or mis-sort it.
- Verif: P (typo verified; plate items carried).

**CA-DX-139 · Witness-level limits: V05's degraded witness, and BW-V06's 「昨夜」**
- Src: A_SOURCE manifest §5; U06-D13; U05 (all). Tags: VARIANT; LING-AMBIG.
- Loc: V05 (whole witness; e.g. s002:p0945–0946, s001:p0725–0726); BW-V06:s001:p0046–0047. Anchor: 「昨夜、豊橋を去ったばかりの月之木先輩から連絡があった」.
- Shows: V05 lines break at print positions and its ruby is detached, so V05 locators are line-level and anchors may span lines (as at two loci in this register). In BW-V06, 昨夜 most naturally modifies 連絡があった, which removes an apparent contradiction with V06 on Tk's departure date.
- Status: OBS (witness); INF (scope of 昨夜).
- Diagnostic: Two errors to avoid: paragraph-structure arguments from V05, and a "BW contradicts V06" claim built on a mis-scoped adverb.
- Verif: Y (BW-V06 line; V05 line breaks observed directly at the cited loci).

**CA-DX-140 · Internal replays and minor continuity: the priced あーん, and the password**
- Src: U08-D-03; U07 §10.4. Tags: VARIANT; LITERARY.
- Loc: SSS:s058:p0031 ↔ V01:s029:p0505–0521; V07:s018:p0274 vs BW-V07:s001:p0085–0086. Anchor: 「食べたいなら言えばいいのに。はい、あーん」; 「推し声優の誕生日」 vs 「前回も声優の名前だったでしょ」.
- Shows: An SSS story replays V01's priced あーん (N's 700-yen slip) nearly verbatim. N's PC password is a voice actor's *birthday* per Kj (V07), but a voice actor's *name* per Y "last time" (BW-V07). The two may refer to different occasions.
- Status: OBS; the password discrepancy is minor, UNRES.
- Diagnostic: The SSS replay is not a new routine and not an echo of Kj's s048 あーん. Treat the password as a continuity seam, not as characterisation.
- Verif: Y.

## 9. Index by character

Entries are listed where the character is a principal subject, not merely present. Abbreviations follow ANALYTIC_STATE.

| Character | Entries |
|---|---|
| N 温水和彦 (narrator) | 005, 009, 013, 015, 017, 018, 021, 022, 023, 028, 030, 035, 042, 044, 045, 050, 054, 057, 058, 064, 065, 066, 071, 072, 077, 078, 086, 090, 091, 092, 093, 095, 096, 101, 104, 105, 111, 115, 116, 119, 126, 127, 128, 141 |
| Y 八奈見杏菜 | 001, 004, 009, 011, 018, 021, 023, 024, 026, 027, 033, 034, 042, 043, 045, 046, 047, 049, 051, 062, 063, 067, 070, 071, 072, 084, 085, 089, 090, 091, 099, 100, 102, 107, 108, 112, 114, 116, 119, 128, 133, 141 |
| Yk 焼塩檸檬 | 010, 017, 034, 036, 055, 056, 068, 069, 088, 093, 094, 097, 113, 117, 123 |
| Km 小鞠知花 | 003, 013, 014, 015, 020, 028, 029, 034, 048, 059, 061, 075, 085, 086, 095, 096, 104, 105, 106, 113, 122 |
| Kj 温水佳樹 | 006, 019, 032, 052, 053, 054, 073, 074, 087, 098, 101, 109, 120, 121, 131, 135, 136 |
| Ti 馬剃天愛星 | 022, 031, 040, 060, 065, 066, 076, 078, 082, 089, 103, 135, 138, 141 |
| Rc 白玉リコ | 002, 016, 041, 074, 077, 084, 129, 131, 140 |
| Sk 志喜屋夢子 | 012, 038, 065, 082, 083, 126 |
| Hb 放虎原ひばり | 007, 025, 037, 079, 080, 081 |
| Sa 桜井弘人 | 008, 009, 025, 079, 080, 081, 125, 133 |
| Kh 水島小春 | 008, 067, 074, 081, 125, 128 |
| Tk 月之木古都 / Tm 玉木慎太郎 | 003, 014, 028, 083, 103, 118, 139 |
| H 袴田草介 | 024, 027, 046 |
| Ay 綾野光希 / As 朝雲千早 | 009 (Ay as the oblivious foil), 020, 035, 049, 057, 093, 111, 113 |
| Gon 権藤アサミ | 032, 052, 073, 120 |
| Hm 姫宮華恋 | 063, 107 |
| Am 甘夏古奈美 / Ko 小抜小夜 | 104, 136 |
| Kw 恋川ツクシ | 110 |
| 田中 / みのり (Rico's family) | 002, 041, 123 |
| Adults (parents, grandmother, the fathers, shopkeeper) | 031, 036, 046, 056, 079, 112 |
| Children (Km's siblings, 進) | 015, 059, 106, 111 |
| Witness / paratext (no character) | 124, 130, 132, 134, 136, 138, 139 (137 retired) |

## 10. Index by unit (every unit-register row → synthesis entry or exclusion)

`§11` = considered and excluded (reason in §11). Where a row is split across entries, all are listed.

| Unit | Row → entry |
|---|---|
| U01 | #1→091 · #2→001 · #3→116 · #4→032 · #5→005 · #6→046 · #7→047 · #8→116 · #9→023 · #10→024 · #11→071 · #12→070 · #13→072 · #14→027 · #15→044 · #16→112 · #17→048 · #18→092 · #19→§11 · #20→122 |
| U02 | #1→113 · #2→117 · #3→127 · #4→011 · #5→071 · #6→049 · #7→034 · #8→093 · #9→117 · #10→036 · #11→068 · #12→035 · #13→§11 · #14→032 · #15→032 · #16→057 · #17→§11 · #18→094 · #19→056 · #20→094 |
| U03 | #1→028 · #2→118, 028 · #3→028 · #4→029 · #5→095 · #6→053 · #7→058 · #8→085 · #9→085 · #10→085 · #11→085 · #12→013 · #13→013 · #14→096 · #15→096 · #16→118 · #17→118 · #18→059 · #19→097 · #20→015 |
| U04 | 01→115 · 02→083 · 03→082 · 04→098 · 05→119 · 06→089 · 07→§11 · 08→029 · 09→136 (formerly 137) · 10→018 · 11→017 · 12→012 · 13→§11 · 14→099 · 15→099 · 16→060 · 17→061 · 18→062, 090 · 19→028 · 20→§11 |
| U05 | 01→073, 115 · 02→073 · 03→075 · 04→063 · 05→028 · 06→120 · 07→006 · 08→063 · 09→043 · 10→§11 · 11→120 · 12→032 · 13→073 · 14→101 · 15→121 · 16→022 · 17→052 · 18→100 · 19→132 · 20→098 |
| U06 | D01→069 · D02→003 · D03→123 · D04→055 · D05→034 · D06→037 · D07→019 · D08→103 · D09→087 · D10→010 · D11→054 · D12→102 · D13→139 · D14→088 · D15→122 · D16→014 · D17→021 · D18→132 |
| U07 | D1→002 · D2→041 · D3→033 · D4→104 · D5→123 · D6→028 · D7→074 · D8→077, 132 · D9→084 · D10→051 · D11→020 · D12→105 · D13→016 · D14→129 · D15→136 · D16→104 · D17→§11 · D18→016 · D19→075 · D20→122 |
| U08 | D-01→124 · D-02→§11 · D-03→140 · D-04→106 · D-05→038 · D-06→062 · D-07→086 · D-08→050 · D-09→048 · D-10→130 · D-11→130 · D-12→108 · D-13→028 · D-14→090 · D-15→134 · D-16→§11 · D-17→068 · D-18→107 · D-19→124 · D-20→134 |
| U09 | 01→066 · 02→065 · 03→133 · 04→111 · 05→128 · 06→022 · 07→113 · 08→030 · 09→122 · 10→127 · 11→126 · 12→125 · 13→022 · 14→031 · 15→070 · 16→065 (人影 only; §11 for the rest) · 17→009 · 18→065 |
| U10 | 01→124 · 02→109 · 03→068 · 04→068 · 05→066 · 06→048 · 07→080 · 08→131 · 09→138 · 10→045, 004 · 11→004 · 12→113 · 13→039 · 14→090 · 15→048 · 16→026 · 17→007 · 18→110 · 19→002 |
| U11 | 01→134 · 02→040 · 03→076 · 04→022 · 05→040 · 06→022 · 07→§1.7 · 08→076 · 09→064 · 10→064 · 11→134 · 12→134 · 13→134 · 14→076, 114 |
| U12 | 01→125, 081 · 02→078 · 03→079 · 04→025 · 05→025 · 06→067 · 07→008 · 08→129 · 09→135 · 10→132 · 11→042 · 12→080 · 13→008 (added at revision) · 14→045, 055 · 15→009 · 16→042 (rejected focal-naming rule added at revision) · 17→026 · 18→§1.7 |

**Review-prompted additions (revision):** 141 (U12 §4, R #16 / R #23; not a U12 register row). The U12-13 material was folded into 008.

**Synthesis-level additions (SYN, no single unit row):** 022 (aggregation), 026, 028, 029, 032, 034, 045, 048, 055, 062, 066, 068, 070, 071, 090, 106, 113, 114, 115, 122, 132. Each aggregates rows from two or more units, or draws on ANALYTIC_STATE claims (CA-CL-*), and re-anchors them in source text.

## 11. Items considered and excluded, with reasons

| Item | Reason for exclusion |
|---|---|
| U01#19 Tk's 「守ってあげたくなる女の子が好きなのかな」 (V01:s029:p0738–0741) | Verified (Y). Excluded on consequence: it bears on Tk–Tm only, and the 140-entry cap was reached. Retained in U01 §12 |
| U02#13 絵日記 「車に乗った５人の男女」 (V02:s036:p0206) | Verified (Y). The draft error (Yk "excluded") was corrected at U02 and has no later consequence |
| U02#17 split tsukkomi 「まあそんなとこだよ」 (V02:s025:p0133–0135) | Verified (Y). Device-level; covered in kind by CA-DX-116 and CA-DX-127 |
| U04-07 「月之木さんの後輩として、あなたに」 (V04:s033:p0301) | Verified (Y). The attachment-of-として point is narrow and does not change a relationship claim |
| U04-13 Km's BL literacy 「解釈違い」 (V04:s013:p0127) | Verified (Y). Hobby detail of low downstream consequence |
| U04-20 Pen: error remedy vs paired-pen (V04:s036:p0103) | Verified (Y). The paired-pen reading was rejected as a tie-breaker at U04 (S-016). Residual value is low |
| U05-10 「モヤモヤ」 at Km in the bath (V05:s000:p3333–3334) | Verified (Y). Comic state with a clear object once read in full. Low consequence |
| U07-D17 Ti in 田中's homeroom (V07:s012:p0295–0317) | Not re-verified. Plot-mechanical (dossier access) |
| U08-D-02 s031 unison 「「はい、秘密の話です」」 (N + Kj, excluding Y) | Verified (SSS:s031:p0044). Excluded on consequence. The attribution is correct in U08 |
| U08-D-16 The phantom Kj (SSS riddle sheets) | No single locator in the unit register, and not re-verified. UNRES at U08, with reading (A) favoured |
| U09-16 secondary motifs (とっておき ×3; 少しずつ ×2) | Not re-verified. The 人影 motif is kept in CA-DX-065 |
| U11-07 and U12-18 (method diagnostics) | Not passages. Moved to §1.7 as rules |
| N's refusal at the hotel (V09:s028:p0631–0645; CA-CL-U01-022) | Considered as a corpus item for the consent principle. Not re-verified, so not entered |
| Y's abandonment dream and night-light (ANALYTIC_STATE, Δ U12) | No locator in the inputs read. Not entered |
| Y's 「──楽にしてあげなよ」 (V09:s020:p0532; Q136; review O-01) | Considered at revision. The review addresses this omission to C and D, not E, and E is at its 140-entry cap. Not re-verified here; it remains an open item for those documents |
| V09 money and favour economy (Y's loan s020:p0935; 小春 pays for the inn s020:p0947; Hb's 迷惑料 s030:p0063; Sa's 大根の煮物 s016:p0238; review §5.4) | Noted as a minor gap, and the review requested no fix. Only the s020:p0935 loan is carried, as a deflation beat in CA-DX-114. Not re-verified |
| Prediction-ledger lessons (ANALYTIC_STATE §5) | Not passages. Out of scope for E |
| REF-ARTWORKS "Special Talk" content (EXP-R11) | Quarantined creator paratext, never evidence. Not opened |
| Anything from latent knowledge of the anime, later volumes or fandom | Not admissible. None used |

## 12. Review disposition

Review: `CA/06_synthesis/SYNTHESIS_REVIEW.md` (read in full). For E it returned 9 CONFIRMED / 6 REVISE / 1 REJECT. Every changed item was re-checked against the reading copy before I adopted it; the "Re-check" column gives the loci. ADOPTED-MODIFIED means the point was accepted but implemented differently from the review's wording.

| Review ID | Review verdict / request | Disposition | Re-check and action (or reason for rejection) |
|---|---|---|---|
| CA-SR-039 | REJECT: DX-009 credits Ay with the chosen obtuseness; the V08 coda is Sa-focal (MUST) | ADOPTED | V08:s041:p0044–0052 re-read: Ay misreads the button (p0047); 桜井 swallows his words (p0048); the closing maxim follows (p0052). DX-009 rewritten with Ay as the oblivious foil. p0689 relabelled NP (narrated thought), per review §5.1 |
| CA-SR-040 | REVISE: DX-113 "no Yk or Km interior about N anywhere" overreaches; DX-068, DX-075 depend on it (MUST) | ADOPTED | V06:s023:p0559–0582 and V08_5:s033:p0179–0181 re-read. DX-113 re-scoped: no Km interior about N anywhere (carried), and no Yk interior about N from V08.5 on, with V06 acknowledged. DX-068 sentence re-scoped. DX-075's reference still holds for Km. §1.7 rule added (O-06) |
| CA-SR-041 | REVISE: DX-069 narrows the p0561 referent and omits p0578 | ADOPTED-MODIFIED | Re-read confirms that p0578 is speech and that p0561 is FI in a passage about breaking the club. U06's reading is restored as reading (a), and my narrower reading kept as a live (b), since the passage supports both. "Strongest Yk→N statement" became "most explicit Yk→N statement", because the spoken denial remains the only explicit one |
| CA-SR-042 | REVISE: DX-065 cites only the Sk 人影; cite all three (also O-02) | ADOPTED | V08:s016:p0132–0135 re-read: N narrates, and the figure is Y (p0135). All three loci are now cited, and candidates are kept unranked |
| CA-SR-043 | CONFIRMED (DX-067) | ADOPTED | No change |
| CA-SR-044 | CONFIRMED (DX-074) | ADOPTED | No change |
| CA-SR-045 | CONFIRMED (DX-078) | ADOPTED | No change |
| CA-SR-046 | CONFIRMED (DX-079) | ADOPTED | No change |
| CA-SR-047 | CONFIRMED (DX-109) | ADOPTED | No change |
| CA-SR-048 | CONFIRMED with title fix (DX-129 "narration split") | ADOPTED | Title now separates V08 narration (1-E) from V07/V09 narration (1-F) |
| CA-SR-049 | REVISE: the U05-03 "fix" is spurious; DX-075 Verif should be Y | ADOPTED | U05 register row re-read: 「１個だけ！」 p0822 follows an s001 locator. My error in parsing. §1.5 row 3 withdrawn; tallies corrected |
| CA-SR-050 | REVISE: U12-16 (rejected focal-naming rule) is not represented (also O-04) | ADOPTED | V09:s036:p0248 re-read. Added to DX-042, with the §10 mapping annotated |
| CA-SR-051 | CONFIRMED (DX-004, 033, 036, 103) | ADOPTED | No change |
| CA-SR-052 | REVISE: §0 reasoning class should be DEEP_SYNTHESIS | ADOPTED | Corrected |
| CA-SR-053 | CONFIRMED (DX-080) | ADOPTED | No change |
| CA-SR-054 | CONFIRMED (DX-086) | ADOPTED | No change |
| §4 rows 1–9 | Assessment of the nine "fixes": 2 genuine, 1 tightening, 4 clarifications, 1 confirmation, 1 spurious | ADOPTED | §1.5 rebuilt with a status column. Rows 1 and 2 are flagged for the final manifest; the frozen files were not edited |
| §5.1 | DX-009: "professed incomprehension" is narrated thought, so label it NP | ADOPTED | Done in DX-009 |
| §5.4 | Minor gap: V09 money and favour economy | ADOPTED-MODIFIED | Recorded in §11 as considered; no entry, since the review requested no fix and the cap was reached |
| §5.5 | Keep the creator-comment content (DX-134) confined to the quarantine entry | ADOPTED | Already confined; no change |
| §7.1 | Mild duplication, cross-referenced, acceptable | ADOPTED | No change |
| §7.2 | Separate "anchor verified" from "attribution / referent verified" | ADOPTED-MODIFIED | An Attr code was added (§1.3) and certified for every changed entry. It was not applied retroactively to all 140 entries, since only attribution actually re-checked at revision is certified. §1.3 states the residual limit |
| §7.3 | DX-065 ranked above DX-066 is contestable | ADOPTED | DX-066 moved above DX-065, and the rank is marked contestable |
| §7.4 | U12-16→042 mapping invalid | ADOPTED | Fixed via CA-SR-050 |
| O-01 | 「楽にしてあげなよ」 absent from C, D and E | REJECTED (for E) | The review addresses this to C and D (§10), not to E, and E is at its cap. Recorded in §11 as considered |
| O-02 | Three-fold 人影 motif | ADOPTED | See CA-SR-042 |
| O-03 | Reconsider excluding "question = confirmation" (U12-13) | ADOPTED-MODIFIED | V09:s020:p0795–0796 and s034:p0348–0349 re-read. Folded into DX-008 rather than given a new entry, to stay within the cap |
| O-04 | Rejected U12 focal-naming rule | ADOPTED | See CA-SR-050 |
| O-05 | Counter-generalisations: kicks; a single spoon gesture | ADOPTED | V09:s032:p0025–0027, p0041–0043, p0049–0051, p0088–0090 and s034:p0076–0080 re-read. New CA-DX-141; DX-137 merged into DX-136 to keep 140 active entries |
| O-06 | Absence claims inherit unit scope | ADOPTED | §1.7 |
| X-01 / X-02 / X-03 | Cross-document contradictions involving E | ADOPTED | Resolved by CA-SR-039, -040 and -041 |
| Final manifest item 4 | E §1.5 row on U05-03 must not be recorded as a unit error | ADOPTED | §1.5 row 3 is marked WITHDRAWN |

## 13. Revision log

| Date | Change |
|---|---|
| 2026-12-05 (draft) | First issue: 140 entries (001–140); 132 of 140 anchors verified |
| 2026-12-05 (revision) | Against SYNTHESIS_REVIEW.md: DX-009 rewritten (Sa, not Ay; NP label). DX-113 re-scoped; DX-068 sentence re-scoped. DX-069 rewritten with both readings and p0578. DX-065 given all three 人影 loci, and moved below DX-066 (contestable). DX-075 Verif Y-corr→Y, with "secretly" corrected (Y notices, p0132–0133). DX-129 title. DX-042 gains the rejected U12 focal-naming rule (s036:p0248). DX-008 absorbs U12-13 "question = confirmation". New DX-141 (kicks and spoon). DX-137 merged into DX-136 (ID retired). §0 reasoning class corrected and result restated. §1.2 ranking note added. §1.3 Attr code added. §1.5 rebuilt with review status (2 confirmed errors, 1 withdrawn). DX-003 scope wording aligned with DX-113. §1.6 tallies recomputed. §1.7 absence-scope rule added. §§9–11 indexes updated. §12–13 added. No file under `04_units/` or `05_cumulative/` was edited |

---

*End of deliverable E. Working notes used during drafting were removed at completion. Crew-A identifiers carry no canonical repository authority.*
