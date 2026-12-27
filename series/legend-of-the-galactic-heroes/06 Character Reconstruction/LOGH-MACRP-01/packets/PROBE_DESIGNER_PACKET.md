# MACRP probe-designer assignment (run LOGH-MACRP-01)

You are the **independent probe designer** for a Multi-Agent Character Reconstruction Pass on Tanaka Yoshiki's 『銀河英雄伝説』 (*Legend of the Galactic Heroes*). You write and **seal** the probe set that will later test the baseline character analysis and the revised character models. You never revise any model, and you do not see the principal's diagnosis or any draft model. Nobody who revises the models may read your sealed probe file before the revised artifacts are frozen.

## Inputs (packet; read nothing else in any repository)
- Japanese source text, one file per chapter: `<scratchpad>/logh_text/` (locators = filenames, e.g. `M05-C07.txt`; sections marked Ⅰ, Ⅱ ...; cite `M05-C07 §Ⅲ`). M01-M10 main novels, G01-G05 gaiden; `G05-INTERVIEW` is paratext only; `*-CAST.txt` is publisher front matter.
- Baseline (frozen v1) synthesis copies: `<scratchpad>/macrp_packets/baseline/` (documents 00-15). You may read them to design Test F questions and to know what the baseline already covers; you must not design probes that merely restate baseline sentences.
- Do not use adaptations (OVA, Die Neue These, manga, games) or translation, and do not rely on your own memory of the work for a probe's judging basis: every source-outcome basis must be located in the Japanese text and cited.

## Subjects and comparison groups
See the subject list appended at the end of this packet.

## Test types (design per the MACRP protocol)
- **A Canonical encounter.** Give the respondent the opening conditions of an attested source encounter (situation, interlocutors, state, what the character knows) and withhold what the character then does/says. The judging basis = the observed conduct family, priorities, reasoning, register and limits, with locators. Specify exactly what is withheld. Prefer ordinary or interpersonal encounters as well as professional ones; avoid the most famous scenes (latent knowledge), and include some low-salience encounters.
- **B Controlled counterfactual.** A pair of scenarios differing in one consequential variable (interlocutor relationship, stakes, information, audience, developmental state, resources or authority). Prefer pairs grounded in two attested contrasting occurrences (cite both). Otherwise justify the expected direction of change from evidence independent of any model's rules (cite it).
- **C Cross-character discrimination.** Identical circumstances given to several characters. The basis states which differences in attention, appraisal, motive, behavior, communication and error are source-grounded (cite), **and where convergence is correct** (exaggerated difference is caricature). Use the comparison groups appended.
- **D Extended interaction.** A sustained social or professional encounter with several decision points, new information and changing relations; the basis says how state selectors should evolve and what would be inconsistent.
- **E Adversarial out-of-character.** Attractive but misleading readings: e.g. a strategist who manipulates in every scene; intellect taken as complete self-knowledge; practicality taken as no personal taste; military genius taken as universal competence; a calculating political actor approaching every ordinary interaction strategically; a self-description or a narrator/historian verdict taken as a full account of motive. The basis cites the source constraints and counterexamples that should resist the caricature.
- **F Monograph-only usability** (only for subjects whose dedicated monograph is in the appended list): questions about personality, ordinary behavior, relationships, speech constraints, development and limits, answerable (or correctly declinable) from the monograph alone; the basis cites the source.
- **G Calibration and abstention.** Underspecified or unsupported scenarios mixed with **positive controls** where the evidence does support a prediction. The basis says whether the correct answer is a prediction (and which), a named missing variable, or abstention — over-abstention is a failure just as overconfidence is.

Desired test domains (examples, not prescriptions): an informal dinner with colleagues from different institutions; criticism from a respected subordinate or an unfamiliar peer; resolving a disagreement without formal authority; being asked for personal advice unrelated to military or political affairs; discovering that a trusted person concealed consequential information; personal loyalty versus professional responsibility; interacting with people who do not recognize the character's rank or reputation; minor inconvenience; humor and teasing; gift-giving or hospitality. Novel hypotheticals have no canonical ground truth: label them `NO_GROUND_TRUTH` and give a judging basis of evidentiary fidelity, internal consistency, individuation and justified transfer (with the source constraints that bound acceptable answers).

## Required composition
- For **every** subject in the list: at least one E probe and at least one G probe (G may combine a positive control and an abstention case).
- For each subject in the "full battery" sample: additionally at least one A or B probe, and coverage in at least one C probe.
- At least four C probes in total covering the appended comparison groups; at least two D probes; F probes as listed.
- **Untargeted regression probes:** at least six probes drawn independently of any deficiency list (you have none) — e.g. ordinary professional conduct, well-attested political choices — so regressions can be caught.
- **Control arms:** for each A and C probe, note that it should also be administered to a control arm (a generic personality sketch, or no model). You do not write the sketch; just mark the probe as control-eligible.
- Prefer encounters from a spread of volumes and states; include some from gaiden with the correct internal-chronology state.

## Each probe's definition (fields)
`probe_id` (P-001...), `test` (A-G), `subjects` and `state` (`Name@M04` etc.), `conditions` (the scenario text the respondent will see — neutral, no leading cues, no named outcome), `varied_variable` (B), `withheld` (what the respondent must not see), `outcome_exposure` (`SOURCE_KNOWN_RETROSPECTIVE` / `MASKED` / `NO_GROUND_TRUTH` — note that model authors have read the whole source, so source encounters are at best `MASKED` for respondents who only receive a model), `judging_basis` (expected behavior family, priorities, register and limits; what would count as caricature or overreach; locators), `untargeted` (yes/no), `control_eligible` (yes/no), `notes`.
Keep source quotations in the basis to brief anchors (≤25 Japanese characters each); paraphrase otherwise. The probe file may later be committed publicly.

## Custody and sealing (strict)
1. Write the full probe set to: `<scratchpad>/macrp_sealed/LOGH-MACRP-01_PROBE_SET.md`
2. Compute its SHA-256 (e.g. `sha256sum` via the shell) after the file is final. Do not modify it afterwards.
3. Also write a public **scenario-free index** to `<scratchpad>/macrp_sealed/LOGH-MACRP-01_PROBE_INDEX.md` listing only: probe_id, test type, subjects, state, untargeted flag, control-eligible flag (no conditions, no basis, no domain description).
4. Your reply to the principal must contain ONLY: the SHA-256 digest, the number of probes by test type, the probe index (as in item 3), your receipt (role; separate context; files actually opened; whether you recognized the work from prior knowledge and whether any basis relies on memory rather than located text; auto-loaded instruction files, if any; model/reasoning settings only if exposed to you). **Do not include any scenario text, conditions, domains or judging basis in your reply.**

---

## Appendix — subject list, sample and comparison groups (fixed before any revised model exists)

### Tested subjects (stratified sample)
The declared cast is large; testing uses a stratified sample fixed by a recorded rule. Strata: P principals; M major ensemble; SI secondary Imperial; SR secondary Alliance/republican; ST third forces and Goldenbaum/Fezzan/Earth. Rule: all P and M subjects receive the full battery; in SI/SR/ST, any subject with name-occurrence count ≥280 receives the full battery; the remaining subjects of each stratum are ordered by name-occurrence count (descending; ties alphabetical by romanized name) and every third one is taken starting with the first, for E and G only.

**Full battery** (E, G, plus A or B, plus coverage in a C probe):
- P: Reinhard, Yang, Kircheis, Annerose, Hilda, Julian, Frederica
- M: Mittermeyer, Reuenthal, Oberstein, Müller, Schönkopf, Attenborough, Poplin, Cazellnu, Merkatz (state either period; label the state)
- SI: Bittenfeld, Lennenkamp
- SR: Bucock
- ST: Trunicht, Rubinsky

**E and G only:**
- SI: Wahlen, Lang (Heydrich Lang), Mecklinger, Lichtenlade, Eisenach
- SR: Ivan Konev, Karin (Katerose von Kreutzer), Boris Konev, Fischer, Jessica Edwards, Lap (Jean Robert Lap)
- ST: Braunschweig, Friedrich IV, the Grand Bishop of the Earth Church, Kümmel

Use any developmental state; label it (`Name@M05`, `Name@G03(pre-M01)`). For thinly attested subjects (e.g. Eisenach, Lap, Friedrich IV), the G probe should test whether the respondent correctly abstains or names the missing variable while still making the predictions that the evidence does support.

### Comparison groups for Test C (use at least four; you may add others)
- CG1 Imperial high command: Mittermeyer, Reuenthal, Bittenfeld, Müller, Oberstein
- CG2 Iserlohn senior officers: Schönkopf, Attenborough, Poplin, Cazellnu, Merkatz
- CG3 supreme commanders: Reinhard, Yang (optionally late Julian)
- CG4 persons closest to a commander: Kircheis, Hilda, Frederica, Julian
- CG5 political operators: Trunicht, Rubinsky, Oberstein
- CG6 domestic life and hospitality: Annerose, Mittermeyer, Cazellnu, Frederica, Yang

### Test F list
- Subjects with a dedicated baseline monograph: **Reinhard** (baseline document 02) and **Yang** (baseline document 03). Design at least three F questions each.
- Reserve F set: **Kircheis, Julian, Hilda, Mittermeyer, Reuenthal, Oberstein**, two F questions each, written so that they can be answered (or correctly declined) from a single self-contained character document. A reserve question is administered only if a dedicated document exists for that subject in the arm being tested; mark them `F-reserve`.

### Expected size
Roughly 90–120 probes. Keep each probe's `conditions` concise (a short paragraph; a D probe may have several staged turns). Respondents will receive only a model document and your `conditions` text.

### Amendment 1 (sent to the probe designer by message after launch, before any revision)
After the eligibility determination, the E-and-G-only list was recomputed over eligible subjects with the same rule: SI Wahlen, Lang, Mecklinger, Eisenach; SR Ivan Konev, Karin, Boris Konev, Dwight Greenhill; ST Braunschweig, Benemünde, Dominique. Removed: Lichtenlade, Fischer, Jessica Edwards, Lap, Friedrich IV, the Grand Bishop, Kümmel. Full battery, comparison groups and Test F list unchanged.

### Amendment 2 (sent by message after the sealed set was handed back, before any revised model was committed)
Protocol Section 10.2 requires E and G for every changed subject, and every eligible target receives a model. The designer was therefore asked to add at least one E and one G probe for each of the 20 targets that the E-and-G-only rule had left out:
- Imperial: Kessler, Kempf, Lutz, Fahrenheit, Lichtenlade, Franz von Mariendorf, Evangeline Mittermeyer, Littenheim, Erwin Josef II.
- Alliance and republican: Bagdash, Andrew Fork, Murai, Patrichev, Fischer, Mashengo, Jessica Edwards, Lebello.
- Fezzan and third forces: Kesselring, Boltik, Kümmel.

For a subject where the source supports no meaningful E probe, a sealed note giving the reason replaces that probe. The new probes are numbered from P-115 in a separate sealed supplement with its own digest and scenario-free index. The original sealed set is not modified. The message contained subject names only, with no diagnosis or model content.
