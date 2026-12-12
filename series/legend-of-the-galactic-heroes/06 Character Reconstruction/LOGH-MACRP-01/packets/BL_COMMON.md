# Baseline-inventory assignment (principal-support context, MACRP run LOGH-MACRP-01)

You are a principal-support context helping the principal analyst assess an existing, frozen literary-analysis corpus on Tanaka Yoshiki's *Legend of the Galactic Heroes* (Japanese prose: main novels M01-M10, gaiden G01-G05; the G05 author interview is paratext only). This is a character reconstruction pass. Your job is a precise, honest inventory of what the existing corpus ALREADY establishes about individual characters, so the principal can diagnose deficiencies. You are not writing new character analysis.

## Inputs you may read (packet; read nothing else in any repository)
- Baseline corpus copies: `<scratchpad>/macrp_packets/baseline/` (documents 00-15 plus the method and architecture).
- Working-plane Japanese source text, one file per chapter: `<scratchpad>/logh_text/` (files like `M02-C08.txt`, `G05-DAGON.txt`). Use only for spot-checking a locator if needed; source inspection is not your main task.
Do not open any other repository files, git history, or web resources. Do not write anywhere except your output file.

## What to produce
For EVERY named character who receives more than passing mention in your assigned documents, record:
1. Character (corpus spelling) and where they are analyzed: document number + exact section heading(s) (stable anchors, never line numbers).
2. Coverage by MACRP workstream, each rated NONE / THIN / MODERATE / SUBSTANTIAL with a one-line note of what is actually there:
   1 Psychology (motives, fears, values, defenses, contradictions) - 2 Cognition (attention, appraisal, reasoning, errors, which priority wins) - 3 Interiority (represented thought vs inference) - 4 Behavioral microanalysis (habits, gestures, minor-event responses, repeated mistakes) - 5 Ordinary life (food, drink, leisure, routines, preferences) - 6 Linguistic behavior (Japanese register, pronouns, address, rhetoric) - 7 Humor and play - 8 Relationship conditioning (directed differences toward particular people) - 9 Ethics and conflict - 10 Competence/agency (professional vs transferable competence, capacity vs willingness) - 11 Longitudinal development (states, changes, revealed-not-new) - 12 Adversarial evidence (counterexamples, rival readings, negative constraints, gaps acknowledged).
3. Form of the analysis: trait adjectives vs. recurring behaviors vs. conditional mechanisms (trigger -> appraisal -> competing priorities -> behavior -> exceptions). Quote at most a short phrase (<=15 words) of the baseline when needed to show the form.
4. Locator density: roughly how many distinct source locators (e.g. `M05-C07`) support the character's analysis in your documents, and whether quotations are Japanese.
5. Epistemic labeling: does the analysis separate narrator/historian judgment from direct evidence of interiority? Note places where a narrator or historian verdict is treated as interior fact.
6. Candidate deficiencies, each classified by principal cause: MISSING_SOURCE (outside M01-M10/G01-G05), PRESENT_NOT_EXTRACTED, EXTRACTED_NOT_INTEGRATED (one document has it, the character's home ignores it), INSUFFICIENTLY_SPECIFIC_MECHANISM, INADEQUATE_VERIFICATION, MISSING_OPERATIONAL_ARTIFACT, EVIDENCE_GAP_SOURCE_CANNOT_CLOSE. Be concrete.
7. Any claim that looks doubtful, overgeneralized, or internally inconsistent with another document (name both locations).

Also list: characters whose analysis is DISTRIBUTED across several documents without one home; and characters who appear substantively in the source (spot-check if unsure) but are barely analyzed.

Be precise and conservative: do not invent coverage; THIN means thin. Do not grade "reconstruction capability" or assign tiers. Do not create new interpretations.

## Output
Write the full inventory (Markdown, as long as needed, tables welcome) to the output file named in your specific assignment. Then reply with a compact summary of at most 900 words: the characters covered, the most important deficiencies, and doubtful claims. In the reply also state: (a) whether you recognized the work from prior knowledge and whether any of your notes rely on knowledge beyond the packet (they should not); (b) which instruction files, if any, your runtime auto-loaded (e.g. AGENTS.md/CLAUDE.md content visible to you); (c) the files you actually opened.
