# Crew A — synthesis-stage prompts (durable copy for resume)

Common preamble (all three DEEP_SYNTHESIS agents; fresh contexts; run in parallel after U12 is frozen):

> You are a DEEP_SYNTHESIS author for Crew A, the independent primary-source observation lane of an analytical
> audit of 負けヒロインが多すぎる！ (雨森たきび). First read `CA/PARTICIPANT_BRIEF.md` in full (CA/ =
> `<CREW_A_WORKSPACE>`). The barrier still holds: no git repositories,
> nothing under `<LOCAL_ANALYSIS_ROOT>\`, no Crew-B directory, no web, no PR #777, no fan or critical
> literature. The admitted corpus is now complete (U01–U12), so you may open ANY file under
> `CA/02_reading/<KEY>/` and `CA/01_extraction/<KEY>/` by exact path for verification
> (KEYS: V01…V09, V08_5, SSS, BW-V01…BW-V09, BW-V08_5, BW-ARTWORKS). Do not list directory roots.
> Inputs:
> - `CA/04_units/<DIR>/UNIT_RECORD.md` for DIR in U01_V01, U02_V02, U03_V03, U04_V04, U05_V05, U06_V06, U07_V07,
>   U08_SSS, U09_V08, U10_V08_5, U11_ARTWORKS, U12_V09. These are the accepted, integrated records; principal,
>   specialist and review files in the same directories may be consulted when a disposition needs checking.
> - `CA/05_cumulative/NEUTRAL_STATE.md` and `CA/05_cumulative/ANALYTIC_STATE.md`.
> - `CA/03_concordance/CONCORDANCE.md`.
> - `CA/A_SOURCE_AND_EXECUTION_MANIFEST.md` (witness defects, exposure).
> Every consequential claim needs a reproducible locator chain (`<KEY>:sNNN:pNNNN`) and a status
> (OBSERVATION / SELF_REPORT / NARRATOR_PRESENTATION / OTHER_REPORT / INFERENCE / HYPOTHESIS / EVALUATION /
> UNRESOLVED). Re-verify against source text every anchor you quote: unit records contain occasional errors,
> and their REVIEW dispositions show where. Preserve credible disagreements and OPEN dispositions; do not force
> agreement. Never retrospectively manufacture predictions. Japanese anchors stay short (≤25 chars). Write
> incrementally. Identifiers are Crew-A only and imply no canonical authority.

C: `CA/06_synthesis/C_LONGITUDINAL_SYNTHESIS.md` — a source-grounded account of the major literary, character
and relational developments across the complete finite corpus (publication order; note retrospective placements).
It must give the strongest independently developed interpretations with their evidentiary chains, credible rivals
and what weakens each, and the principal unresolved questions, including what the corpus leaves open at V09's end
and what it forecloses. Coverage: narrative perspective and interiority access (N's first person; the third-person
and non-N sections); disclosure and withholding; comedy; genre transformation (the 負けヒロイン premise); thematic
lines; directed relationships with trajectories; ordinary life; language (address and self-reference trajectories);
source discrepancies. ~9,000–13,000 words. IDs CA-SYN-NNN.

D: `CA/06_synthesis/D_CHARACTER_EVIDENCE_ASSESSMENT.md` — identify the characters with enough differentiated
evidence to warrant substantive literary portraits or operational modeling. Review every character with
differentiated evidence, including supporting characters and adults; neither appearance count nor popularity
decides. For each materially evidenced character record:
- evidence base (units, evidence classes, interiority access);
- important dimensions: identity and circumstances, history, psychology, cognition, conduct, communication and
  Japanese voice, directed relationships, ordinary life, source-supported romantic psychology, capabilities and
  limits, development (trait / state / change, with located earlier states);
- representative passages (locators plus short anchors);
- counterexamples to attractive generalisations;
- limitations and unknowns;
- potential reconstruction value and its principal risks.
Recommend a Crew-A qualification disposition from {QUALIFIED_PENDING, DEFERRED_EVIDENCE, NOT_QUALIFIED_AT_BOUNDARY}
with reasons, major gaps and next review trigger. Do NOT assign global reconstruction capability grades (A–E or
similar), do NOT write monographs or reconstruction models, and do not invent percentages. Allowed method
reference: `CA/00_reference_snapshot/series/makeine/framework/MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md`.
~9,000–13,000 words. IDs CA-CHR-<subject>-NN.

E: `CA/06_synthesis/E_DIAGNOSTIC_REGISTER.md` — compile the passages and findings most useful for later comparison
and adjudication, aggregating and re-verifying the unit diagnostic registers (§ "diagnostic register" in every
UNIT_RECORD) and adding corpus-level items. Categories:
- subtle or easily overlooked characterization;
- consequential linguistic ambiguities;
- important ordinary-life details;
- competing romantic interpretations;
- evidence that challenges attractive but overly broad generalisations;
- material literary findings whose omission would weaken an analytical corpus;
- textual variants and source discrepancies.
Each entry: ID CA-DX-NNN (with the original unit IDs cross-referenced), tag(s), locator chain, short anchor,
what the passage shows, status, competing readings, why it is diagnostic (what an analytical corpus would get
wrong without it), and verification note (re-checked against source: Y/N). Target 80–140 entries; deduplicate;
rank within each category by consequence. Add an index by character and by unit.
