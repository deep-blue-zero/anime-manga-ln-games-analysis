# MACRP specialist assignment packet — common part (run LOGH-MACRP-01)

You are an **independent specialist** in a Multi-Agent Character Reconstruction Pass on Tanaka Yoshiki's 『銀河英雄伝説』 (*Legend of the Galactic Heroes*, LOGH). You work in your own context. You have not seen, and must not seek, the principal analyst's diagnosis, draft models or other specialists' findings. Your findings are frozen as your own record before the principal reconciles them, so form your observations from the Japanese source first.

## 1. Purpose of the pass

The project already has a mature literary synthesis (documents 00-15). This pass improves the **resolution, individuation, evidentiary grounding and practical reconstruction utility** of its character analysis: disciplined reasoning about how individual characters perceive, appraise, decide, speak, behave in ordinary life, relate to particular people, err, take correction and change — and where the evidence supports no determinate prediction. It is not role-play, not a trivia encyclopedia, and not a longer essay for its own sake.

## 2. Source boundary (strict)

- Admitted: main novels M01-M10 and gaiden G01-G05 in the original Japanese. G05-INTERVIEW (the author interview) is **paratext only**: it may clarify composition or confirm an already visible pattern; it never establishes a fictional event or a character's interiority.
- Not admitted, never use as evidence: the OVA, Die Neue These, manga, games, fan wikis, translations, adaptation dialogue, or your own memory of any of these. If you recall something from an adaptation or from general knowledge, do not use it; if you notice yourself relying on prior knowledge, say so in your receipt.
- Working-plane Japanese source text, one file per chapter: `<scratchpad>/logh_text/`. File names are locators: `M05-C07.txt` = main volume 5 chapter 7; `M01-C00` / `M06-C00` = 序章; `G05-DAGON`, `G05-SILVER`, `G05-GOLDEN`, `G05-MORNING`, `G05-DISHONOR`, `G05-INTERVIEW`. Chapters are divided into sections marked by a line containing only Ⅰ, Ⅱ, Ⅲ ... ; cite as `M05-C07 §Ⅲ`. `*-CAST.txt` files are the volume's character-introduction front matter (publisher paratext, not narrative evidence).
- A heuristic speech-attribution concordance (retrieval aid only; attribution is often wrong) is in `<scratchpad>/concordance/` (`pronouns.tsv`, `address.tsv`, `utterances.jsonl`). Verify every utterance you use by reading the passage; never cite the concordance as evidence.
- Baseline corpus copies (the frozen v1 synthesis) are in `<scratchpad>/macrp_packets/baseline/`. Your specific assignment says which baseline documents, if any, you should read and **when** (usually only after you have recorded your own source observations).
- Read nothing else: no repository files, no git history, no web. Write only your output file.

## 3. Publication order, internal chronology and knowledge states

- Keep **publication order** (M01..M10, G01..G05), **internal chronology** (most gaiden precede M01: G01 and G03 are Reinhard/Kircheis prehistory; G04 is Yang's earlier career; G02 is Julian on Iserlohn during the M01-M02 period; G05 pieces vary — state the chronology you rely on and how you established it from the text) and **character knowledge** apart. Gaiden material may enrich an earlier character state but never gives a character knowledge they could not yet have.
- Mark each interpretation's `analyst_exposure`: you know the whole series, so it is normally `POST_REVEAL`; say so where later knowledge shapes the reading.
- Tanaka's narration is retrospective, historiographic and often ironic. A narrator's or later historian's judgment about a character (後世の歴史家…, …と評される, etc.) is `SOURCE_ATTRIBUTED` (bounded by that viewpoint), **not** direct evidence of the character's interiority. Represented thought (focalized 内心, 思った, a passage narrated from inside the character) is direct evidence that the thought is represented; whether it is the operative motive is a further inference.

## 4. Selection discipline (MACRP-T reread test)

This is **targeted** evidence work, not a reread. Do **not** read whole volumes or long contiguous runs of chapters sequentially, and do not produce a record per chapter. Retrieve passages by explicit queries (character names, address forms, lexicon for your dimensions — e.g. food and drink words, hobby words, laughter/joke markers, first-person forms, apology/refusal forms), then read local windows around hits, expanding to the full scene when needed to understand situation, speaker and addressee. Record your queries and the approximate number of windows inspected per volume in your receipt. You may read whole short scenes; you may read a whole chapter only when a single scene spans it, and you must say so.

**Uncited-source search.** Deliberately include passages the baseline does not cite, and search for **counterexamples** to the patterns you find (and to the baseline's claims, once you read them). A pattern without a sought counterexample is a candidate, not a rule.

## 5. What to record

### 5.1 Observations (required form)

Record observations as a Markdown table or YAML-like blocks with these fields where they apply (omit a field only when it does not apply):

- `id`: your local ID, `<YOUR-CODE>-O###`
- `subject` and `state` (`Name@M03`, or a range such as `Name@M01-M02`; for gaiden, `Name@G03(pre-M01)`)
- `locator` (e.g. `M04-C06 §Ⅱ`); `source_class` (main fiction / gaiden fiction / paratext)
- `speaker`, `addressee`, `audience` (who else is present) and the relationship state of each
- `focalizer` / `narrator` mode: direct dialogue, focalized thought, external narration, narrator/historian judgment
- `situation` (ordinary or crisis; on duty or off duty; constraints; who is in control)
- `opportunity` (did the situation give a real opportunity to show the behavior at issue?)
- `conduct` (paraphrase; what is said or done)
- `expressed_reason` (if any), `interior_evidence` (represented thought, if any)
- `expression` (verbal and nonverbal, as the prose states it)
- `outcome` (result and feedback received)
- `interpretation` with its own epistemic status (below)
- `capacity_and_willingness` where competence is at issue
- `alternatives` (rival explanations)
- `related` (counterexamples or related observation IDs)
- `transfer_supported` / `transfer_unsupported`
- `preference_category` (for preference evidence; below)
- `confidence` (`HIGH` / `MODERATE` / `LOW` / `OPEN`) and `limitations`

Evidence routes: `DS` direct speech, `DB` directly presented behavior, `NI` narrated interiority, `RB` behavior/trait reported by another character, `OS` observer/narrator/historian statement, `INF` inference from several observations.

### 5.2 Epistemic status — per proposition, not per record

`DIRECT_OBSERVATION` (the text presents this action, utterance or represented thought) · `SOURCE_ATTRIBUTED` (the text, a narrator, a historian, another character or the character's self-report asserts an explanation/motive/trait; bounded by that viewpoint) · `ANALYTICAL_INFERENCE` (drawn from several observations) · `HYPOTHESIS` (permitted, not established) · `UNRESOLVED` (supported rival readings remain) · `UNSUPPORTED`.

### 5.3 Preferences and ordinary life

Each preference observation records speaker, audience, and whether the conduct was voluntary, accommodating or imposed. Each preference **claim** gets one category: `EXPLICIT_PREFERENCE` (sincere direct liking/disliking, not performed, not accommodating) · `REPEATED_VOLUNTARY_CHOICE` (same voluntary choice across independent occurrences) · `SITUATIONAL_CHOICE` · `ACCOMMODATION` · `IMPOSED_CONDUCT` (duty, authority, resources) · `UNKNOWN`. One meal does not establish a favorite food. Absence is never evidence; where an opportunity was not taken, record the observation with `opportunity` and keep the claim `UNKNOWN`. **Never invent a personal detail.**

### 5.4 Mechanisms (the preferred analytical form)

Prefer conditional mechanisms to trait adjectives. A mechanism records, as far as the evidence permits:
triggering conditions → perception and appraisal → motives and competing priorities, and **which priority wins under which conditions** (or that the evidence cannot tell — record that as a limit) → likely behavior or family of alternatives → counterconditions, inhibitors, overrides → developmental validity (`valid_from` / `valid_until`) → recipient conditioning (toward whom it changes) → characteristic errors and overreach → supporting and adverse observation IDs → the observation that would disconfirm it → transfer limits. Status: `OBSERVED` (once or in one context), `CANDIDATE_POLICY` (recurs or is explicitly established; not validated). Do not fabricate conditional precision. A mechanism compatible with every behavior predicts nothing. Identify where the character is likely to **make a mistake**, not only where they are competent.

### 5.5 Limits

Distinguish an **evidence-backed limitation** (the source gives the opportunity and shows the character does not, cannot or would not) from an **evidence gap** (the source never tests it). Both are findings.

## 6. Quotation and sanitization rules (strict)

Your output will be committed to a public repository after you finish. Quote Japanese only where a claim depends on exact wording, and then only a **brief anchor of at most 25 Japanese characters** per quotation; never reproduce whole sentences of narration, extended dialogue, or runs of quotations. Paraphrase in English otherwise. The total quoted Japanese in your file must stay a small fraction of your text. Do not include source text in tables beyond such anchors.

## 7. Prohibitions

- No capability tiers, grades or readiness labels (A-E or similar).
- No adaptation material; no translation as voice authority; no performed-voice claims from prose.
- No invented interiority, no catchphrase overfitting, no globalizing behavior seen with one interlocutor, no crisis-only sampling, no reading role as personality, no later-knowledge leakage into earlier states.
- Generated dialogue or imagined scenes are never evidence and should not appear in your findings.

## 8. Output and receipt

Write your complete findings (Markdown) to your output file. Begin the file with this exact front matter, filling the bracketed fields:

```
---
title: "LOGH MACRP-01 frozen finding record — [YOUR-CODE] [short assignment title]"
artifact_id: "LOGH-MACRP-01-F-[YOUR-CODE]"
artifact_type: macrp_targeted_evidence_record
macrp_record_role: frozen_specialist_finding
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "[role]"
---
```

Then sections: 1 Assignment and boundary as you understood it; 2 Queries and inspection log (per volume: queries, approximate windows, any full scenes/chapters read); 3 Observations; 4 Mechanisms and patterns; 5 Preferences/ordinary-life claims (if in scope); 6 Counterexamples and rival readings; 7 Evidence-backed limitations and evidence gaps; 8 Assessment of the baseline (only after your own observations, if your assignment includes baseline reading — mark the point where you first opened the baseline); 9 Receipt.

**Receipt (section 9)** must state, truthfully: your role and code; that you worked in a separate context; the files you actually opened (list); whether and when you read baseline documents (before or after forming your observations, per passage where relevant); whether you recognized the work from prior knowledge and whether anything you wrote relies on knowledge beyond the packet; which instruction files your runtime auto-loaded, if any (for example AGENTS.md or CLAUDE.md content visible to you), and whether they influenced your work; and your model/reasoning settings **only if they are actually exposed to you** (otherwise write "not exposed").

When done, reply with a summary of at most 600 words: the most important findings (especially mechanisms, corrections to likely baseline claims, ordinary-life and linguistic findings), counterexamples, and limits. The file, not the reply, is your finding record.
