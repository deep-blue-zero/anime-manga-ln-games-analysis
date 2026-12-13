---
title: "LOGH MACRP-01 baseline inventory BL3 — Documents 05 and 07"
artifact_id: "LOGH-MACRP-01-BL3"
artifact_type: macrp_baseline_inventory_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "principal-support context BL3 (baseline inventory; packet-only, independent context)"
working_plane_sha256: "829a21631388a25a536a78805f9c1e4642c5f343f12a0e44c4232980cbfe0751"
sanitization: "Committed unaltered except that Japanese runs longer than 25 characters were truncated (protocol Section 6.6), local absolute paths were replaced with neutral descriptions, and this front matter was prepended."
---

# BL3 — Baseline inventory: Documents 05 and 07 (Imperial ensemble; Fezzan, Earth Cult, third forces)

Run: LOGH-MACRP-01, principal-support context BL3.
Documents inventoried (each read in full, in parts):
- `05_IMPERIAL_ENSEMBLE_AND_THE_LOHENGRAMM_ORDER.md` (814 lines) — cited below as **05**
- `07_FEZZAN_EARTH_CULT_AND_THIRD_FORCES.md` (615 lines) — cited below as **07**

Section anchors are the documents' own headings. Workstream ratings use NONE / THIN / MODERATE / SUBSTANTIAL for what the baseline actually contains, not for what the source could support. "Spot-check" means I looked at the working-plane text (`logh_text/`) only to test a locator or to see whether a character is present in the source. All source claims below were checked there or in the `*-CAST.txt` cast lists.

---

## 0. Document-level findings (apply to every character entry below)

| Property | 05 | 07 |
|---|---|---|
| Organizing principle | Institutional *function* ("seven institutional functions", 05 §II), with each character as the carrier of one virtue or function | Systems first (Fezzan, the Cult), then figures as "compact theses" (07 §§III–VI) |
| Dominant form | Trait/virtue adjectives plus a functional thesis per figure; a few dispositional "because" claims; **no conditional trigger→appraisal→priority→behavior→exception mechanisms for any character** | Same, plus slightly more scene-level behavior for Boltik, Kesselring and Dominique |
| Distinct source locators | About 30 explicit locator strings, many at volume level (`M09`, `G01`, `G03`, `M10`). Chapter-level locators come to about 20. 12 of the 23 analyzed figures have **zero** locators | About 25 locator strings, but only about 12 distinct chapters. Most character claims rest on `M04-C02`, `M04-C03`, `M10-C10` |
| Japanese quotation | **None.** The only Japanese is the chapter title `叛逆は英雄の特権` (05 §VII.4) and a name gloss `ケスラー` (05 §X.2) | **None.** The only Japanese is a name gloss `ニコラス・ボルテック` (07 §V.1) |
| Epistemic labeling | The scope note promises to separate narration, historiography and inference (05 "Scope and evidentiary note"). In practice it is labeled only in the Lang section ("The narrator describes…") and once for Oberstein ("Later narration explicitly cautions…"). Elsewhere, interior states are asserted directly (examples in each entry) | Better. "The narrator treats him almost as an actor" (Boltik), "The narrator explicitly notes that hatred strengthens…" (Kesselring), "The narrator suggests that illness may have degraded his judgment" (Rubinsky). There is one clear slip: a narrator gloss turned into the Cult leaders' "explicit" view (see §F) |
| Workstreams never addressed for any character | 5 Ordinary life (beyond naming Evangeline, the household, and Oberstein's dog/butler), 6 Linguistic behavior, 7 Humor/play, 3 Interiority as a distinct evidence class | 5, 7, and 3 (apart from one paraphrased free-indirect line for Kesselring). Workstream 6 appears only as "register/theater" analysis at system level (07 §X) |
| Deferred homes | Kircheis, Hilda and Mittermeyer/Reuenthal relationships → Doc 04. Reinhard → Doc 02. Operations → Doc 09. Ethics → Doc 10. Merkatz partly → Doc 06 | Konev and Schönkopf → Doc 06. Falk is not homed here. Regime and economics → Doc 08 |

### 0.1 Locator verification (spot-checks against `logh_text/`)

These checks used chapter titles from `_manifest.json` and grep counts. "Mismatch" means the cited chapter does not contain the material in the working-plane text set. Some mismatches look like the cited chapter number is one higher than the text-set chapter, but that pattern does not hold everywhere (`M02-C09`, `M09-C05` and `M10-C10` for Reinhard's last words are correct). Each one needs to be treated individually.

| Doc §anchor | Claim | Cited | Where the material actually is | Status |
|---|---|---|---|---|
| 05 §VIII.1 "Justice before Reinhard" (also in the scope note) | Mittermeyer's justice incident and imprisonment | `G01-C06` | `G01-C04` (title 軍規をただす; "部下射殺の罪を問われて", C04:111; the regulation cited at C04:147; Braunschweig imprisons him, C04:175) and `G01-C05`. `G01-C06` is 女優退場 (Benemünde's end) | **Mismatch** |
| 05 §VI.1 "Bodily formation and the old Empire" | Oberstein's artificial eyes; the Inferior Genes Exclusion Act | `M01-C04`, `M01-C07` | `M01-C03`:313–321 (to Kircheis) and `M01-C06`:165 (to Reinhard). `M01-C04` contains 0 mentions of オーベルシュタイン | **Mismatch** |
| 05 §IV.4 "Westerland: loyalty becomes dissent" | Kircheis's Westerland objection is "the decisive test" | `M02-C07` | The Westerland events are in `M02-C06`:551–665. Kircheis confronts Reinhard in `M02-C08`:49–60. `M02-C07` contains 0 mentions of キルヒアイス | **Mismatch** |
| 05 §IV.5 | Kircheis's death | `M02-C09` | `M02-C09` (Ansbach's hand cannon, C09:59–83) | OK |
| 05 §VII.3 | Uruvasi | `M09-C05` | `M09-C05` ウルヴァシー事件 | OK |
| 05 §XI.4 "Heydrich Lang" | Three surveillance classes; reward donation; Kessler–wife scene; execution | `M08-C09`; `M09-C10`; `M10-C07` | `M08-C08`:59–73 (classes, bombing, donation); `M09-C09`:147–167 (interrogation, wife, Kessler's reflection); `M10-C06`:269–271 (execution). The text set has **no** `M09-C10` | **Mismatch ×3** |
| 05 §VIII.3 "Domestic life as political grounding" | Mittermeyer doubts he is fit for political office | `M10-C02` | `M10-C01`:65 (the question put to Evangeline when the 国務尚書 post comes up) | **Mismatch** |
| 05 §V.3 | Reinhard leaves room for constitutional government | `M10-C10` | `M10-C10`:363 (to Hilda). The discussion with Julian is at `M10-C09`:401–409 and `M10-C10`:47 | OK, but incomplete |
| 07 §II.1, §II.5, §V.1, §X.1 | Reinhard–Boltik audience (face rearranged, theatrical exchange, threat of joint Empire–Alliance action against Fezzan, flute behind the curtain) | `M04-C02` | The audience is `M04-C01`:359–495. The flute line, spoken by Reinhard, is `M04-C01`:183. `M04-C02`:19 is Rubinsky and Boltik's debrief | **Mismatch** (scene) |
| 07 §IV.1 | Kesselring: father as "human refuse", himself as his product | `M04-C03` | `M04-C03`:289. This is free indirect thought ("父親は人間のくずであり、自分はその排泄物…") | OK |
| 07 §IV.2 | Kesselring wants Degsby as a subordinate, not an ally | `M04-C03` | `M04-C03`:309–317 ("ちがう。手下にするんだ") | OK |
| 07 §VI.1 | Dominique's professions | `M04-C03` | `M04-C03`:293 | OK |
| 07 §V.3 | Boltik "sells only formal independence"; Bittenfeld makes the accusation | `M04-C06–09` | `M04-C06`:119–125 | OK |
| 07 §V.4 | Oberstein judges Boltik a capable aide; "clever mouse" | no locator | `M04-C06`:205 ("黒狐の威を借るりこうな鼠") | OK but uncited |
| 07 §VII.4 | Cult operatives feed Falk's fantasy | `M08-C04` | `M08-C04` contains 0 mentions of フォーク and 0 of 地球教. Falk is in `M08-C02` and `M08-C05` | **Mismatch** |
| 07 §III.7, §VI.5, §VIII.4 | Fire Festival; Dominique's material; compact of "separate egoisms" | `M10-C10` | `M10-C09`:325–369 (brain-wave stop, explosions, 地下協商, "三者それぞれのエゴイズム", the name 〝ルビンスキーの火祭り〟). `M10-C10` gives only aftermath and references (C10:13, C10:85) | **Mismatch** (event) |
| 07 §VII.2 "Sacred centrality" | "its leaders explicitly view democratic coexistence… as abhorrent" | `M09` | `M09-C03`:487 is a **narrator** gloss ("宗教専制の立場からすれば、たしかに民主共和政…") following de Villiers' speech (C03:483–485) | Locator vague; **epistemic slip** |

Net: of the roughly 18 load-bearing character locators tested, **9 are mismatched** against the working-plane text set. → INADEQUATE_VERIFICATION, corpus-wide for 05 and 07.

---

## A. Document 05 — character entries

### A.1 Coverage matrix (05)

Workstreams: 1 Psych · 2 Cog · 3 Interior · 4 Behav · 5 Ordinary · 6 Ling · 7 Humor · 8 Relat · 9 Ethics · 10 Compet · 11 Longit · 12 Advers. N = NONE, T = THIN, M = MODERATE, S = SUBSTANTIAL.

| Character (05 anchor) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | Locators in 05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kircheis (§IV) | M | T | T | T | N | N | N | M | M | M | T | M | 8 strings, 5 gaiden/volume-level; 1 mislocated |
| Hilda (§V) | T | M | N | N | N | N | N | T | T | M | T | M | 4 (2 volume-level) |
| Oberstein (§VI) | M | M | T | T | T | N | N | T | M | M | T | M | 3 (2 mislocated; `M10` volume-level) |
| Reuenthal (§VII) | M | T | T | T | N | N | N | M | M | M | T | M | 2–3 (`M09`, `M09-C05`, title of `M09-C06`) |
| Mittermeyer (§VIII) | M | T | T | T | T | N | N | M | M | T | T | T | 2 (both mislocated) |
| Müller (§IX) | T | N | N | N | N | N | N | T | N | T | T | T | 2 (`M03` volume, `M05-C07–09`) |
| Mecklinger (§X.1) | T | N | N | N | N | N | N | N | T | T | N | N | 0 |
| Kessler (§X.2; §XI.4) | T | T | T | T | N | T | N | T | T | T | N | T | 0 own (shares Lang's mislocated `M09-C10`) |
| Bittenfeld (§X.3) | T | T | N | N | N | N | N | T | N | T | N | T | 0 |
| Wahlen (§X.4) | N | N | N | N | N | N | N | N | N | T | N | N | 0 |
| Lutz (§X.5) | N | N | N | N | N | N | N | N | T | T | N | N | 0 |
| Eisenach (§X.6) | N | N | N | T | N | T | T | N | N | T | N | T | 0 |
| Fahrenheit (§X.7) | N | N | N | N | N | N | N | T | T | T | T | N | 0 |
| Kempff (§X.7) | T | T | N | N | N | N | N | T | N | T | N | T | 1 (`M03-C02–08`) |
| Franz von Mariendorf (§XI.1) | T | N | N | N | N | N | N | T | T | T | N | T | 0 |
| Lichtenlade (§XI.2) | N | T | N | N | N | N | N | T | T | T | N | N | 0 |
| Heydrich Lang (§XI.4) | M | T | N | T | T | N | N | M | M | M | T | M | 3 (all mislocated) |
| Braunschweig (§XII.1) | T | T | N | N | N | N | N | N | T | N | N | N | 0 |
| Littenheim (§XII.2) | N | N | N | N | N | N | N | N | T | T | N | N | 0 |
| Benemünde (§XII.3) | T | N | N | N | N | N | N | T | T | N | N | T | 1 (`G01`, volume-level) |
| Klopstock (§XII.4) | T | N | N | N | N | N | N | N | T | N | N | N | 0 |
| Grimmelshausen (§III; §XII.5) | N | T | N | T | N | N | N | N | T | T | N | T | 1 (`G03`, volume-level) |
| Merkatz (§III; §XII.6) | T | N | N | N | N | N | N | N | T | T | T | N | 0 |
| Passing mentions only: Annerose, Evangeline, Felix, Trunicht, Alexander Siegfried, Dominique, Rubinsky, Boltik | — | | | | | | | | | | | | — |

### A.2 Per-character notes (05)

**Siegfried Kircheis** — 05 §IV.1–5 "Siegfried Kircheis: loyalty that preserves the other person's humanity"; §XIII; §XIV.1 matrix. (His primary home is Doc 02/04. Here he is the "conscience/moral interruption" function.)
- Form: virtue list and repeated choices ("to protect without converting protection into ownership"), plus a functional thesis ("loyalty… preserves the right to say no"). No conditional mechanism, e.g. *when* he objects versus defers.
- Epistemics: there is an explicit counterfactual caution in §IV.2 ("Those claims remain counterfactual"). The gaiden-derived claims (G05-DISHONOR's "moral work") are given no chapter or scene detail.
- Deficiencies: INADEQUATE_VERIFICATION (`M02-C07` should be `M02-C06`/`C08`). INSUFFICIENTLY_SPECIFIC_MECHANISM (no account of how he raises dissent or what he defers on). PRESENT_NOT_EXTRACTED for workstreams 5–7 (none attempted). Ansbach, his killer, goes unnamed in §IV.5 (see §E).

**Hildegard (Hilda) von Mariendorf** — 05 §V.1–4; §XI.1 (as daughter); §XIII; §XIV.1; §XVII.
- Form: a cognitive-style claim ("She sees sequence:" plus a 5-item list) and one case (Vermilion, `M05-C07–09`). No behaviors, speech or interior evidence.
- Epistemics: good caution in §V.4 against reconstructing a "Hilda constitutionalism".
- Deficiencies: PRESENT_NOT_EXTRACTED. Her role in the Kümmel affair (Kümmel is "ヒルダの従弟", cast list; the Mariendorfs ask Reinhard to visit, `M06-C01`:57–69) is absent from 05 and 07. INSUFFICIENTLY_SPECIFIC_MECHANISM ("sees sequence" is never shown as a reasoning chain with evidence). EXTRACTED_NOT_INTEGRATED risk with Doc 04, where the relationship is deferred.

**Paul von Oberstein** — 05 §VI.1–5 "Paul von Oberstein: state reason without the need to be loved"; §XI.4 (contrast with Lang); §XIII; §XIV.1; also 07 §V.4 and §X.1 (judgment of Boltik).
- Form: this is 05's closest approach to a cognitive mechanism. It states a governing question ("What arrangement prevents the state from losing the capacity to act?"), four "separates X from Y" pairs, and a list of hazards he perceives. It is still a general disposition. There is no trigger, no exception, and no case where he yields.
- Ordinary life: "The dog, household, and butler are limited but important counterevidence" (§VI.1). None is located or described. The source has an old Dalmatian that eats only soft-boiled chicken (`M03-C02`:395–411; `M04-C02`:239) and a butler named Rabenard (`M10-C10`:317).
- Epistemics: says "Later narration explicitly cautions against assuming that he lacks feeling" without a locator.
- Longitudinal: asserted stasis ("consistent with his entire career", §VI.5), not demonstrated.
- Deficiencies: INADEQUATE_VERIFICATION (`M01-C04/C07` should be `M01-C03/C06`). PRESENT_NOT_EXTRACTED (dog, butler, death scene, his treatment of Lang as 腹心, `M08-C08`:69). INSUFFICIENTLY_SPECIFIC_MECHANISM. Relationship conditioning toward Hilda, Lang, Boltik, Mittermeyer and Bittenfeld is not differentiated (peers are treated as a bloc).

**Oskar von Reuenthal** — 05 §VII.1–5 "Oskar von Reuenthal: sovereign capacity without a stable place in peace"; §VIII.1 and §VIII.5; §XIII; §XIV.1; 07 §VIII.1 and §XI.3 (Reuenthal crisis causal row).
- Form: psychological thesis (wound, then self-narrative, then fatalism) plus a structural paradox. There is a partial conditional in §VII.3: "When circumstances make access to Reinhard uncertain and suspicions accumulate… lacks… norm of institutional submission". This is the nearest thing to a mechanism in 05, but it has no appraisal steps or exceptions.
- Epistemics: interior claims are asserted, not evidenced. Examples: "organizes identity around the belief that intimacy… [is] unstable or fraudulent"; Reinhard is "one of the few people whose superiority he can accept without self-contempt". Neither carries a locator. There is a good caution ("Psychological explanation must remain limited").
- Doubtful: §VII.1 "`M09` makes explicit what earlier volumes imply" about his mother's rejection. The mother's story is already explicit at `M03-C02`:309 and recalled at `M03-C09`:403, and heterochromia is foregrounded at `G01-C04`:111 and `M05-C02`:183.
- Deficiencies: PRESENT_NOT_EXTRACTED (earlier volumes; women, including Elfriede, who is unnamed in 05; G01 friendship origin). INSUFFICIENTLY_SPECIFIC_MECHANISM. INADEQUATE_VERIFICATION for the "M09 makes explicit" claim.

**Wolfgang Mittermeyer** — 05 §VIII.1–6 "Wolfgang Mittermeyer: martial virtue capable of returning home"; §XIII; §XIV.1; §XV; §XVII.
- Form: virtues (justice, proportion, domestic grounding) plus functional thesis. "His capacity for dissent is therefore relational rather than constitutional" is asserted, with no example of a dissent episode.
- Ordinary life: Evangeline and the household appear as a *structure* ("a practiced structure of trust"). There is no habit, food, drink, routine or speech detail.
- Doubtful: (i) `G01-C06` is a mislocation, and "executes or punishes a subordinate" is a hedge where the source is specific (he shoots the offender under the military-code clause, `G01-C04`:111–147). (ii) "Their friendship begins not only in shared brilliance but in a concrete experience of law distorted by class" (§VIII.1). The source dates the start of the friendship to an *earlier* Iserlohn incident (`G01-C04`:37, "彼らがたがいを友とみなすにいたったゆえんは…"). The justice incident tests the friendship; it does not start it.
- Deficiencies: INADEQUATE_VERIFICATION (both locators). PRESENT_NOT_EXTRACTED (domestic routines, speech, temper, e.g. the "気質は打算を駆逐" moment at `G01-C04`:175, which is a usable trigger→behavior datum). INSUFFICIENTLY_SPECIFIC_MECHANISM.

**Neidhardt Müller** — 05 §IX (one short section); §XIII; §XIV.1; §XV; §XVII.
- Form: one capacity, "recovery", supported by two events (Geiersburg `M03`, Vermilion `M05-C07–09`). "Rather than becoming discredited or embittered, he learns" names no lesson or behavioral change.
- Deficiencies: INSUFFICIENTLY_SPECIFIC_MECHANISM (what "metabolizing defeat" consists of behaviorally). PRESENT_NOT_EXTRACTED (59 source chapters mention him). Workstreams 2–7 and 9 are NONE.

**Ernest Mecklinger** — 05 §X.1 "command with historical and artistic consciousness"; §XIV.1; §XVII.
- Form: an epithet expanded into a function ("artist, observer, and potential historian"). The claim "In the Reuenthal crisis and its aftermath, Mecklinger's reflective function becomes especially valuable" has no locator.
- Source present but not extracted: diary entries (`M09-C08`:9); 〝文人提督〟 notebook verses (`M04-C06`:51); a watercolor carried to Kümmel at Hilda's request (`M03-C04`:113); 51 chapters in all.
- Deficiencies: PRESENT_NOT_EXTRACTED. MISSING_OPERATIONAL_ARTIFACT (no evidence table). Differentiated by reputation only (see §C).

**Ulrich Kessler** — 05 §X.2 "coercion disciplined by professional legality"; §XI.4 (Lang contrast, wife scene); §XIII; §XIV.1.
- Form: trait adjectives ("observant, methodical, and capable…") and a normative thesis. The distinguishing ethic rests on "the novels generally distinguish him from arbitrary police terror". That is reputation and summary, not cited behavior. The only concrete behavior is the paraphrased reply to Lang's wife (via §XI.4). 05 omits that Kessler still grants her a visit, and omits his reflection on the gap between public and private faces (`M09-C09`:165–167). That reflection is represented interiority that 05 does not use as Kessler evidence.
- Also not extracted: his insistence, against amnesty, on Lang's prosecution (`M10-C01`:303–309). This is direct evidence for "legality" and is missing.
- Deficiencies: PRESENT_NOT_EXTRACTED. INSUFFICIENTLY_SPECIFIC_MECHANISM ("Both are capable investigators", but no comparison of method). The "role around Hilda" (§X.2) is asserted without the M10 scene or a locator.

**Fritz Josef Bittenfeld** — 05 §X.3 "force, candor, and the need for coordination"; §XIII; §XIV.1; §XVII; 07 §V.3 (accuses Boltik).
- Form: epithet-level traits ("direct, combustible, brave, often tactically hazardous"). One good adversarial qualifier: "candor is not always insight". No scene is cited in 05. 07 §V.3 holds the one concrete speech act (his "selling the homeland" jab, `M04-C06`:119), but 05 does not integrate it.
- Deficiencies: EXTRACTED_NOT_INTEGRATED (07's Boltik scene). PRESENT_NOT_EXTRACTED (69 source chapters; humor and leisure material, e.g. the ballet outing at `M09-C04`:59, is untouched). Workstreams 6 and 7 are NONE despite his "blunt" reputation.

**August Samuel Wahlen** — 05 §X.4 "endurance and professional reliability".
- Form: role label ("the deep bench") plus one assignment (the Earth operation). No locator. Behavior, psychology and speech are all NONE.
- Source: wounded in the left arm by a Cult assassin on Earth (`M06-C06`:181–191); married (`M07-C01`:471); 52 chapters.
- Deficiencies: PRESENT_NOT_EXTRACTED. MISSING_OPERATIONAL_ARTIFACT. He is indistinguishable from Lutz except by assignment (§C).

**Cornelius Lutz** — 05 §X.5 "loyalty, assignment, and the cost of exposed responsibility".
- Form: a two-sentence structural emblem ("the cost paid by the middle of a personalist system"). The circumstances of his death are alluded to but never stated. He dies at Uruvasi (`M09-C05`, 39 mentions). He was also injured in the bombing that killed Silverberg (`M08-C08`:67).
- Deficiencies: PRESENT_NOT_EXTRACTED. INSUFFICIENTLY_SPECIFIC_MECHANISM. Differentiated by role only.

**Eisenach** — 05 §X.6 "disciplined opacity".
- Form: reputation ("famous reserve and minimal speech"), called "partly comic". There is no Japanese or locator. The source frames his silence as hearsay: 〝御意〟と〝否〟以外の台詞を口にしない、という評判 (`M07-C01`:455). 05 does not mark it as reputation.
- Not extracted: wife and newborn (`M07-C01`:469); likes whisky and keeps it at the front, but abstains after leaving Fezzan (`M07-C03`:373). These are workstream-5 data.
- Deficiencies: PRESENT_NOT_EXTRACTED (ordinary life, behavior). The epistemic status of the reputation is unmarked.

**Adalbert von Fahrenheit / Karl Gustav Kempff** — 05 §X.7 "incorporation and the limits of honorable command".
- Fahrenheit: a career-arc label ("meritocracy as incorporation rather than purification") and a death "in the corridor campaign" (no locator; the source concentration is `M08-C03`, 34 mentions). The claim that Yang's camp recognizes the dead enemy is unlocated.
- Kempff: 05's one quasi-mechanism for a junior admiral. Its form is "pressure to answer Yang and the symbolic burden… narrow his judgment" (`M03-C02–08`). It names a trigger and a distortion but has no appraisal evidence or quotation.
- Deficiencies: PRESENT_NOT_EXTRACTED. INSUFFICIENTLY_SPECIFIC_MECHANISM. Kempff's family and personal motives are not touched.

**Franz von Mariendorf (Mariendorf père)** — 05 §I list; §II.2; §XI.1 "class adaptation without mere opportunism".
- Form: class-function label ("connective"). No locator.
- Source has represented interiority: he did not think himself fit to be chief minister (`M06-C01`:111). He resigns as 国務尚書 (`M10-C01`:65). Both are unused.
- Deficiencies: PRESENT_NOT_EXTRACTED. Kümmel affair link missing (as for Hilda).

**Klaus von Lichtenlade** — 05 §III; §XI.2 "competence inside an obsolete court logic"; §XIV.2.
- Form: historical-role thesis ("intelligence without transformative imagination"). No locator. Removal deferred to Doc 10.
- Deficiencies: PRESENT_NOT_EXTRACTED (27 source chapters). INSUFFICIENTLY_SPECIFIC_MECHANISM.

**Heydrich Lang** — 05 §XI.4 "smallness, efficacy, and the bureaucracy of suspicion". This is 05's best-evidenced character section.
- Form: a narrator-attributed trait cluster (ambition, vindictiveness, social insecurity, moral smallness), recurring behavior (anonymous salary donations since his low-level years; donation of the prize), a sphere-based contrast between public conduct and family life, and an institutional contrast with Kessler and Oberstein. Still no conditional mechanism, e.g. what triggers his vindictiveness.
- Epistemics: correctly labels the narrator's judgment. "Rubinsky recognizes…" is correctly attributed. "later evidence establishes" matches the source (死後にあきらかになった, `M08-C08`:73).
- Accurate details (checked): the three classes and the donation (`M08-C08`:63–73); the Kessler–wife exchange (`M09-C09`:163–167). Unmentioned: the narrator's comparison names Reinhard and Reuenthal as worse family men (`M09-C09`:167; 05 says only "several men the narrative admires more"); his manic laughter at Reuenthal's death and his self-justifying confession (`M09-C09`:153–157); and that he died without begging for his life (`M10-C06`:269).
- Spelling: "Silberberch bombing" (§XI.4). In the source, the bombing killed Minister of Works シルヴァーベルヒ and wounded Oberstein, Lutz and Boltik (`M08-C08`:67). 05 never names Silverberg as a person.
- Deficiencies: INADEQUATE_VERIFICATION (all three locators). EXTRACTED_NOT_INTEGRATED: 07 omits Lang entirely, though his collaboration with Rubinsky is Rubinsky's main post-occupation instrument, and 07's Boltik section does not record Boltik's destruction via Lang.

**Braunschweig / Littenheim** — 05 §XII.1–2; §XIV.2.
- Both are type-portraits of aristocratic failure ("entitlement unable to imagine reciprocal obligation"; "hierarchy turned inward"). Zero locators. No behavior is cited for Littenheim.
- Braunschweig appears in G01's Mittermeyer affair (`G01-C04`:165–175) and the Benemünde climax (`G01-C06`:299). 05 does not integrate these into his entry.
- Deficiencies: PRESENT_NOT_EXTRACTED. They are differentiated by label only (§C).

**Benemünde / Klopstock** — 05 §III; §XII.3–4; §XIV.2.
- Both are structural: "court converts private injury into conspiratorial politics", and "Like Benemünde, he demonstrates…". Benemünde has a volume locator (`G01`). Klopstock has none. 05 does not mention that the Klopstock affair is the setting of Mittermeyer's justice incident (`G01-C03` クロプシュトック事件; `G01-C07`:237).
- Deficiencies: PRESENT_NOT_EXTRACTED. INSUFFICIENTLY_SPECIFIC_MECHANISM.

**Grimmelshausen** — 05 §III; §XII.5 "judgment concealed by a role"; §XIV.2.
- Form: role/appearance contrast (an "apparently senile or frivolous surface"), with only the volume-level locator `G03`. There is no scene. He is heavily present in G03 (all 8 chapters).
- Deficiencies: PRESENT_NOT_EXTRACTED. MISSING_OPERATIONAL_ARTIFACT. Home is shared with Doc 12 (not checked here).

**Merkatz** — 05 §III; §XII.6 "honor after legitimacy has died"; §XIV.2.
- Form: ethical-historical thesis. Zero locators. Not mentioned: his Westerland intervention, seeking to stop the nuclear strike and to free Ansbach (`M02-C06`:589). That is direct evidence for the "honor" thesis.
- Deficiencies: PRESENT_NOT_EXTRACTED. DISTRIBUTED (05 and 06, by 05's own statement).

---

## B. Document 07 — character entries

### B.1 Coverage matrix (07)

| Character (07 anchor) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | Locators in 07 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Adrian Rubinsky (§III.1–7; §VIII; §X.1; §XI) | T | M | N | T | N | N | N | M | T | M | M | M | 3 (`M04-C02` mislocated; `M10-C10` mislocated for the event) |
| Rupert Kesselring (§III.4; §IV.1–4; §XI) | M | M | T | T | N | T | N | M | T | T | T | T | 2 chapters (`M04-C03`, `M04-C03–05`), both OK |
| Nicholas Boltik (§II.1, §II.5; §V.1–4; §X.1; §XI) | T | T | N | M | N | T | N | T | T | M | T | T | 2 (`M04-C02` mislocated; `M04-C06–09` OK) |
| Dominique Saint-Pierré (§III.5; §VI.1–5; §X.2; §XI) | T | T | N | T | T | T | N | M | T | T | T | T | 2 (`M04-C03` OK; `M10-C10` mislocated) |
| Heinrich von Kümmel (§VII.4; §X.3; §XI.3) | T | N | N | N | N | N | N | N | T | N | N | T | 1 (`M06-C01`, OK) |
| Andrew Falk (§VII.4; §X.3; §XI.3) | T | N | N | N | N | N | N | T | N | N | N | N | 1 (`M08-C04`, mismatched) |
| Earth Cult leadership, collective (§VII.1–7; §X.3; §XI) | T | T | N | N | N | T | N | N | T | T | N | M | 4 (`M06`, `M09`, `M08-C05`, `M10-C10`) |
| Degsby (§IV.2; §VI.2) | N | N | N | N | N | N | N | N | N | N | N | N | via `M04-C03` |
| Hermann von Lüneburg (§IX.2) | T | N | N | N | N | N | N | N | T | N | T | N | 1 (`G03`, volume-level) |
| Boris Konev (§II.3; §IX.3; §XI.2) | T | N | N | N | N | N | N | T | N | T | N | T | 0 |
| Alfred von Landsberg (§IX.5) | T | N | N | N | N | N | N | N | N | N | N | N | 0 |
| Leopold Schumacher (§IX.5) | T | T | N | N | N | N | N | N | T | N | N | N | 0 |
| Passing mentions only: Trunicht, Yang (victim), Julian, Schönkopf, Reinhard, Oberstein, Bittenfeld, the unnamed smuggler captain (§IX.4) | — | | | | | | | | | | | | — |

### B.2 Per-character notes (07)

**Adrian Rubinsky** — 07 §III "Adrian Rubinsky: the black fox inside a board he cannot remake" (subsections 1–7), plus §II.6, §VIII, §X.1, §XI.1–3, §XIII.
- Form: cognitive-style thesis ("Rubinsky rearranges actors; Reinhard redraws the map"), preferences ("rarely wants to appear as the author of an event"), and a decline arc (office, then underground, then illness, then the Fire Festival). It is the most developed longitudinal treatment in either document. No conditional mechanism links particular threats to particular manipulations.
- Epistemics: it is good that illness degrading his judgment is attributed to the narrator. "resents external control" (§III.3) has no locator.
- Relationship: Kesselring and Dominique are covered. Lang, his principal Imperial instrument per 05 §XI.4, is **absent**. Trunicht and the Cult are named but undifferentiated.
- Deficiencies: INADEQUATE_VERIFICATION (§0.1). EXTRACTED_NOT_INTEGRATED (Lang). PRESENT_NOT_EXTRACTED (Rubinsky–Degsby scenes, `M03-C03`:329–337, where his deference is described as "洗練された演技"; his barbs at Dominique, `M05-C03`:283). Workstreams 5–7 are NONE.

**Rupert Kesselring** — 07 §III.4 "Kesselring: son, rival, and reproduced method"; §IV "Rupert Kesselring: inherited manipulation and the refusal to remain unofficial" (1–4); §XI.1–2.
- Form: motive analysis (filial hatred, need to prove autonomy), one quoted attitude via paraphrase ("explicitly wants a subordinate, not a partner"), and the narrator's note that hatred strengthens the strategic calculation. This is close to a priority-competition statement (strategic logic versus private compulsion), but there is no locator for the narrator note. The calculation is in `M04-C09`:149.
- Epistemics: §IV.1 generalizes from one free-indirect line (`M04-C03`:289) to "evidence that all stated relationships conceal domination". That is an inference presented as his interpretation.
- Deficiencies: PRESENT_NOT_EXTRACTED. His M03 manipulation of the Fezzani commissioner ("ケッセルリンクの笛にあわせて踊る安物のマリオネット", `M03-C03`:507) is not used, although M03 has his densest presence (`M03-C03`, 16 mentions). INADEQUATE_VERIFICATION (the §IV.3–4 narrator claims are unlocated).

**Nicholas Boltik** — 07 §II.1, §II.5; §V "Nicholas Boltik: the intermediary trapped between performance and sovereignty" (1–4); §X.1; §XI.
- Form: the best behavioral microanalysis in either document, covering facial and postural performance and how he handles the script. It is grounded in a real scene, but mislocated (`M04-C01`, not `M04-C02`). The judgment "competent as a subordinate and doubtful as a ruler" is attributed to Oberstein (correct; `M04-C06`:205).
- Longitudinal gap: 07 ends him as a "disposable subordinate" and never mentions his injury in the bombing (`M08-C08`:67) or his ruin via Lang and Rubinsky (05 §XI.4).
- Deficiencies: INADEQUATE_VERIFICATION. EXTRACTED_NOT_INTEGRATED (05's Lang material). PRESENT_NOT_EXTRACTED (23 source chapters).

**Dominique Saint-Pierré** — 07 §I scope; §III.5 "Dominique: intimacy, respect, and use"; §VI "Dominique Saint-Pierré: gendered access, observation, and survival" (1–5); §X.2 "Dominique's performed voice"; §XI.
- Form: a social-intelligence thesis ("reads mood, vanity, rivalry, desire…", asserted) and an archival role. There is a little linguistic material ("musical, rhythmically controlled", narration-based). Relationship conditioning toward Kesselring versus Rubinsky is partly differentiated.
- Epistemics: "She recognizes the son's hostility toward the father and participates without becoming simply his believer" is interior inference without a locator. Her verbatim line to Rubinsky (`M05-C03`:287) is the support and is not cited.
- Deficiencies: INADEQUATE_VERIFICATION (`M10-C10` should be `M10-C09`). PRESENT_NOT_EXTRACTED (`M05-C03`, `M07-C09`, `M08-C08` with 11 mentions, `M10-C03`; 11 chapters in all). Her "accuse him of decline, compare him unfavorably to the son" (§VI.4) is unlocated.

**Heinrich von Kümmel** — 07 §VII.4 "Manipulating private wounds"; §X.3; §XI.3.
- Form: an instance of the Cult's recruitment template ("ill, isolated, resentful"). One locator, `M06-C01`, which is correct. Workstream 9 gets "his choice matters" (§XI.3).
- Not mentioned: he is Hilda's cousin (cast list; `M06-C01`:57). "Court proximity" is all 07 says. 05 does not mention him at all.
- Deficiencies: PRESENT_NOT_EXTRACTED (16 source chapters, including earlier appearances `M03-C04` and `M03-C09`). EXTRACTED_NOT_INTEGRATED (absent from 05's Mariendorf and Hilda material). Home is undefined between 05 and 07.

**Andrew Falk** — 07 §VII.4; §X.3; §XI.3.
- An Alliance figure, treated here only as the second instance of the recruitment template. The single locator is mismatched (§0.1). No home in 05 or 07 (07 says nothing of Doc 06 for him).
- Deficiencies: INADEQUATE_VERIFICATION. DISTRIBUTED/no home (from these documents).

**Earth Cult leadership: Grand Bishop, de Villiers, Degsby** — 07 §VII "Earth and the Earth Cult: origin converted into sacred resentment"; §X.3 "Cultic absolutism"; §XI.2 row "Cult leadership"; §XII.2.
- Form: institution-level theology (a four-step syllogism) and method ("Find the story a damaged person already wants to believe"). **No individual cleric is analyzed.** 総大主教 (Grand Bishop) is never named. ド・ヴィリエ (de Villiers) is never named. Degsby appears twice, as the object of Kesselring's plan.
- 07 acknowledges the gap ("Leaders are often opaque, followers manipulated", §XII.2). The source does individualize de Villiers: arrogance, his rise after Yang's assassination, being "彼なりに歴史の研究家", and his plan to push Reinhard into tyranny (`M09-C03`:479–515). It also shows him handling rumors of the Grand Bishop's death (`M10-C04`:247–259). Degsby is individualized too: pallor, apparent asceticism, his relation to Rubinsky (`M03-C03`:329–337; `M04-C03`:311–319).
- Deficiencies: PRESENT_NOT_EXTRACTED (major). The gap acknowledgment in §XII.2 overstates source opacity for de Villiers, so the gap is source-closable.

**Hermann von Lüneburg** — 07 §IX.2.
- Form: two paragraphs ("exile turned resentment", "broken belonging"), with volume locator `G03` only. The source has him in 7 of 8 G03 chapters with about 260 name mentions.
- Deficiencies: PRESENT_NOT_EXTRACTED (most severe ratio of source presence to analysis in 07). Home possibly Doc 12 (not checked).

**Boris Konev; Landsberg; Schumacher** — 07 §IX.3, §IX.5; §XI.2.
- Konev is deferred to Doc 06.
- Landsberg and Schumacher are differentiated in one sentence each ("romantic loyalty… usable 'bad poet'" versus "sees more clearly but remains caught"). The "bad poet" phrase comes from Reinhard's line at `M04-C01`:183 and is uncited. Schumacher has 12 source chapters and Landsberg 13.
- Deficiencies: PRESENT_NOT_EXTRACTED. INSUFFICIENTLY_SPECIFIC_MECHANISM.

---

## C. Characters sharing an institutional position who are differentiated only by role or reputation

This is the assignment's emphasis. In each group, the test is whether the baseline shows *behavioral* differences (how each responds to comparable situations) or only distinct labels, assignments or epithets.

| Group (shared position) | Members in 05/07 | How the baseline differentiates them | Behavioral mechanism present? |
|---|---|---|---|
| **Senior Imperial admiralty** (05 §X; §XIII "During revolution and conquest"; §XIV.1) | Müller, Mecklinger, Kessler (as admiral/security), Bittenfeld, Wahlen, Lutz, Eisenach, Fahrenheit, Kempff | One emblem each: "resilience" (Müller), "artist/historian" (Mecklinger), "force, candor" (Bittenfeld), "endurance/deep bench" (Wahlen), "cost paid by the middle" (Lutz), "disciplined opacity" (Eisenach), "incorporation" (Fahrenheit), "judgment narrowed by comparison" (Kempff). These are derived from (a) epithet or reputation (Mecklinger 芸術家提督, Eisenach's silence, Bittenfeld's aggression), (b) a single assignment or event (Wahlen's Earth operation, Lutz's death, Kempff's Geiersburg, Fahrenheit's Lippstadt origin), or (c) "post-founder usefulness" | **No.** Wahlen and Lutz cannot be told apart behaviorally; only their assignments differ. Müller versus Kempff ("Müller… can metabolize defeat; Kempff dies inside it", §X.7) is an outcome contrast with no account of the processes. §XIV.1 rates Müller, Mecklinger and Kessler identically ("Moderate") on dissent, with role tags only. Kempff alone gets a partial trigger→distortion statement |
| **The twin pillars** (05 §VII, §VIII; Doc 04 deferred) | Mittermeyer, Reuenthal | Dispositional: justice plus home versus pride plus family wound plus fatalism | **Partial.** Reuenthal gets a partial conditional (uncertain access plus accumulating suspicion leads to no internalized submission norm, then chosen rebellion). Mittermeyer's dissent is labeled "relational rather than constitutional" with no example. Their responses to the same stimuli (Oberstein's policies, Uruvasi, Lang) are never compared |
| **Reinhard's counselors** (05 §II.1–3; §XIV.1) | Kircheis, Hilda, Oberstein | Function: conscience / political translation / state reason | **Partial for Oberstein** (governing question and separations). **Style-level for Hilda** ("sees sequence"). **Value-level for Kircheis.** None states when each would advise, yield or override |
| **Security and coercion officials** (05 §X.2; §XI.4) | Kessler, Lang (Oberstein as comparator) | Orientation: "security as a legal responsibility" versus "office as magnified selfhood"; Oberstein "absorbs hostility to serve a public project" versus Lang "seeks elevation, revenge" | **Motive-level only.** Lang is heavily evidenced by narration. Kessler's side rests on reputation ("novels generally distinguish him…") and one paraphrased reply. "Both are capable investigators" with no comparison of method. Kessler's own textual evidence (`M09-C09`:165–167; `M10-C01`:303–309) is not used |
| **Old-regime high nobility / Lippstadt leaders** (05 §XII.1–2; §XIV.2) | Braunschweig, Littenheim | "Entitlement without reciprocal obligation" versus "hierarchy turned inward" | **No.** Type-portraits with zero locators. Littenheim has no cited act |
| **Court grievance conspirators** (05 §XII.3–4) | Benemünde, Klopstock | Explicitly paralleled ("Like Benemünde, he demonstrates…"). Differentiated mainly by gender framing | **No** |
| **Old-regime civil elite** (05 §XI.1–2) | Lichtenlade, Franz von Mariendorf | Historical role: "intelligence without transformative imagination" versus "class adaptation" | **No.** Zero locators. Mariendorf's represented self-doubt (`M06-C01`:111) is unused |
| **Old-regime honorable officers** (05 §XII.5–6) | Grimmelshausen, Merkatz | "Judgment concealed by a role" versus "honor after legitimacy has died" | **No.** Volume-level locator for Grimmelshausen; none for Merkatz |
| **Rubinsky's subordinates** (07 §IV–V; §XI) | Boltik (commissioner), Kesselring (aide) | Better: performance and intermediation versus filial hatred and inherited manipulation, with some scene behavior (face rearrangement; "手下にするんだ") | **Partial.** Still framed as "compact theses" (e.g. "professional face of Fezzani ambiguity" versus "child produced by secret power") |
| **Earth Cult clergy** (07 §VII; §XI.2) | Grand Bishop, de Villiers, Degsby (collapsed into "Cult leadership" / "its leaders") | **Not differentiated at all.** Two of the three are unnamed | **No** |
| **Cult instruments** (07 §VII.4; §XI.3) | Kümmel, Falk | Instances of one template: illness and isolation versus wounded entitlement | **No.** The template is the mechanism, not the persons |
| **Exiles in the child-emperor plot** (07 §IX.5) | Landsberg, Schumacher | One sentence each | **No** |
| **Rosen Ritter defectors** (07 §IX.1–2) | Lüneburg, Schönkopf (deferred) | "Exile turned resentment" versus anti-authoritarianism (deferred to 06) | **No** |

**Pattern:** 05 builds its whole architecture on a functional allocation (05 §II "seven institutional functions"; 05 §I "differentiated excellences"). That gives every major figure a distinct *label*. Below the top tier (Oberstein, Reuenthal, Lang), the labels are not backed by behavioral evidence that would let a reader predict different responses from two holders of the same post. The differentiation is real at the level of thesis and absent at the level of mechanism.

---

## D. Characters whose analysis is distributed without one home (as visible from 05/07)

| Character | Locations | Problem |
|---|---|---|
| Kircheis | 05 §IV; Doc 02/04 (by 05's own deferral) | 05 holds a full section yet defers the relationship. Which document is authoritative for his psychology is unclear |
| Hilda | 05 §V; Doc 04 (deferred) | Same. Her Kümmel connection is in neither 05 nor 07 |
| Mittermeyer / Reuenthal | 05 §§VII–VIII; Doc 04 (relationship); Doc 09 (operations); 07 §VIII.1, §XI.3 (crisis causation) | Split across at least four documents. 07's causal row and 05's psychology are not cross-referenced at claim level |
| Merkatz | 05 §XII.6; Doc 06 (stated) | Explicitly split |
| Lang | 05 §XI.4 only | His Rubinsky collaboration is not reflected in 07 §III.6 or §V |
| Boltik | 07 §V; 05 §XI.4 (his destruction via Lang) | 07 ends his arc early. 05 holds the end |
| Rubinsky | 07 §III; 05 §XI.4 (Rubinsky's view of Lang) | Lang is missing from his home |
| Kümmel | 07 §VII.4 only | No Imperial/Mariendorf-side treatment in 05 |
| Falk | 07 §VII.4; presumably Doc 06 (not stated) | No home declared |
| Grimmelshausen, Lüneburg, Benemünde, Klopstock | 05 §XII / 07 §IX; Doc 12 (gaiden, stated as "local works") | Gaiden-heavy figures with volume-level locators only in 05/07 |
| Trunicht | 05 §VII.5; 07 §III.6, §VIII.4 | Only passing mentions here; home elsewhere |

---

## E. Substantively present in the source but barely or never analyzed in 05/07

Chapter counts are the number of `logh_text` files containing the katakana name. Roles come from the `*-CAST.txt` files.

| Character | Source presence | In 05 | In 07 | Note |
|---|---|---|---|---|
| Helmut Lennenkamp (レンネンカンプ) — High Commissioner to the Alliance; suicide after the failed plot against Yang (cast, vol. 6) | 37 chapters | **absent** | **absent** | A key case of delegated Imperial authority on Heinessen, directly relevant to 05's "operational sovereignty" thesis |
| Karl Robert Steinmetz (シュタインメッツ) — dies in the corridor battle (cast, vol. 8) | 32 chapters | **absent** | **absent** | Senior admiral, never named |
| Arthur von Streit (シュトライト) — Reinhard's chief adjutant; earlier with Braunschweig (`G01-C04`:175) | 36 chapters | **absent** | **absent** | Crosses from the old regime to the new |
| Bernhard von Schneider (シュナイダー) — Merkatz's adjutant (cast) | 37 chapters | **absent** | **absent** | Exile and border-crosser; fits 07 §IX's theme |
| Ansbach (アンスバッハ) — Braunschweig's loyal retainer; kills Kircheis (`M02-C09`:59–83) | 11 chapters | **absent** (Kircheis's death is mentioned without its agent) | absent | Major unexamined old-order figure |
| Kissling (キスリング) — commander of the Imperial guard | 21 chapters | absent | absent | Escorts Boltik (`M04-C06`:113) |
| Ferner (フェルナー) | 14 chapters | absent | absent | |
| De Villiers (ド・ヴィリエ) — acting secretary-general, archbishop | 12 chapters | absent | **absent by name** | See B.2 |
| Grand Bishop (総大主教) | 14 chapters | absent | **absent by name** | |
| Degsby (デグスビイ) | 9 chapters | absent | 2 passing mentions | |
| Bergengrün (ロイエンタールの麾下), Bayerlein (ミッターマイヤー麾下), Grillparzer and Knappstein (Knappstein described as Lennenkamp's loyal subordinate) | 18 / 20 / 13 / 8 chapters | absent | absent | All four are concentrated in `M09-C05–C09` (Grillparzer has 16 mentions in `M09-C08`), so they bear directly on 05's Reuenthal-crisis analysis, which names none of them |
| Silverberg (シルヴァーベルヒ) and other civil ministers (e.g. Meinhof `M10-C01`:169; Interior Minister Osmayer `M08-C08`:69) | Silverberg 9 chapters | Only the garbled "Silberberch bombing" | absent | Undercuts 05 §XI.3's claim that civil administrators get little individual detail. Some named detail exists |
| Flegel (フレーゲル) | 11 chapters | absent | absent | G01 antagonist in the Mittermeyer affair (`G01-C05`:9) |
| Elfriede von Kohlrausch (エルフリーデ) | 9 chapters, all of which also mention Reuenthal | absent | absent | Daughter of the niece of the Lichtenlade whom Reuenthal executed ("リヒテンラーデ公爵の姪の娘"). Relevant to 05 §VII.1 ("women… become arenas") and to the Lichtenlade aftermath, but unnamed in both |
| Kümmel | 16 chapters | absent | 1 locator | See B.2 |
| Lüneburg | 8 chapters, about 260 mentions | absent | 2 paragraphs | See B.2 |
| Wahlen, Lutz, Eisenach, Mecklinger, Müller, Bittenfeld | 26–69 chapters each | 1–2 paragraphs each, 0–2 locators | — | Heavy source presence against emblem-level analysis |

---

## F. Doubtful, overgeneralized or internally inconsistent claims

1. **05 §VIII.1**: Mittermeyer and Reuenthal's friendship "begins… in a concrete experience of law distorted by class". The source places its origin in an earlier Iserlohn incident (`G01-C04`:37). The claim also cites `G01-C06` (wrong chapter) and hedges "executes or punishes" where the source is specific.
2. **05 §VII.1**: "`M09` makes explicit what earlier volumes imply" (Reuenthal's mother). The mother's story is explicit in `M03-C02`:309 and recalled in `M03-C09`:403.
3. **07 §VII.2**: "its leaders explicitly view democratic coexistence… as abhorrent" (`M09`). In `M09-C03`:487 this is the narrator's gloss from the standpoint of religious autocracy. A narrator judgment is presented as the leaders' explicit view.
4. **07 §XII.2**: "Leaders are often opaque…" overstates source opacity, given de Villiers' individualized portrait (`M09-C03`:479–515; `M10-C04`:247–259). This is an acknowledged gap that the source *can* close.
5. **05 §X.6**: Eisenach's silence is treated as a trait. The source frames it as a reputation (評判, `M07-C01`:455). It is unmarked hearsay.
6. **05 §XI.3** versus **05 §I** and §XI.4: §XI.3 says the novels give "less individual detail about civilian administrators", yet §XI.4 relies on one (Lang), and the source names others with characterizing detail (Silverberg, Meinhof, Osmayer). This is not a contradiction, but it is an overgeneralization.
7. **05 §XI.4** versus **07 §V and §III.6**: 05 makes Lang's collaboration with Rubinsky the vector for "Boltik's destruction" and suspicion around Reuenthal. 07's Rubinsky and Boltik sections omit Lang and Boltik's end entirely. Cross-document non-integration.
8. **05 §XIV.1** "Capacity for dissent" column: Müller, Mecklinger and Kessler are all "Moderate", and Mittermeyer "Moderate to high". The ratings are unsupported by any cited dissent episode for Müller, Mecklinger or Kessler.
9. **05 §IX**: Müller "learns" from Geiersburg. No lesson or behavioral change is cited. It is asserted development.
10. **05 §VI.5**: Oberstein's M10 conduct is "consistent with his entire career". It is a stasis claim with a volume-level locator only.
11. **07 §III.4** versus **§IV.4**: §III.4 states flatly "Rubinsky kills the son…". §IV.4 says the circumstances are "initially left for investigation". Minor tension in presentation. The source supports Rubinsky's countertrap and Dominique's knowledge (`M04-C09`:169–197; `M05-C03`:287).
12. The locator mismatches listed in §0.1 (05: 7 strings across 4 sections; 07: 3 scene clusters plus Falk).

---

## G. Deficiencies by principal cause (consolidated)

- **INADEQUATE_VERIFICATION**: About half the tested character locators in 05/07 are mismatched (§0.1). There are no Japanese quotations, so no claim can be checked against wording from inside the documents. Volume-level locators (`M09`, `G01`, `G03`, `M10`) carry psychological claims.
- **PRESENT_NOT_EXTRACTED**: Ordinary-life material exists in the source and is unused: Oberstein's dog and butler; Eisenach's family and whisky; Wahlen's wound and marriage; Mecklinger's diary, verses and watercolor; Bittenfeld's ballet outing. So do Kessler's represented reflections, Mariendorf père's self-assessment, de Villiers and Degsby, Lüneburg (G03), Kesselring in M03, Dominique's later volumes, and Merkatz at Westerland. Major figures are wholly absent: Lennenkamp, Steinmetz, Streit, Schneider, Ansbach, Kissling, Ferner, Reuenthal's subordinates.
- **EXTRACTED_NOT_INTEGRATED**: Lang (05) is missing from Rubinsky and Boltik (07). Bittenfeld's Boltik scene (07) is missing from Bittenfeld (05). Kümmel (07) is missing from Hilda and Mariendorf (05).
- **INSUFFICIENTLY_SPECIFIC_MECHANISM**: Every character. No conditional mechanism exists anywhere. Partial exceptions are Oberstein (governing question), Reuenthal (access/suspicion), Kempff (pressure narrowing judgment) and Kesselring (hatred reinforcing calculation).
- **MISSING_OPERATIONAL_ARTIFACT**: No per-character evidence tables, speech or register profiles, relationship matrices with directed differences, or longitudinal state tables. The matrices that do exist (05 §XIV; 07 §XI) are functional and thematic.
- **EVIDENCE_GAP_SOURCE_CANNOT_CLOSE**: Correctly flagged where it exists: Kircheis's counterfactual governance (05 §IV.2), Hilda's post-Reinhard program (05 §V.4), ordinary Fezzani society (07 §XII.1). Not applicable to the clergy gap (07 §XII.2), which the source can close.
- **MISSING_SOURCE**: Nothing found. Both documents stay within M01–M10/G01–G05, and 07 explicitly excludes the G05 interview as paratext.

---

## H. Disclosure

- I recognized the work from prior knowledge. Prior knowledge guided which katakana names to search for and where to look. Every source fact stated above was checked in `logh_text/` (chapter text or `*-CAST.txt`), and no inventory judgment depends on knowledge beyond the packet.
- Auto-loaded instructions visible to me: the workspace-level `AGENTS.md` (outside this repository) (routing for audiovisual-tooling work; not relevant to this task). No CLAUDE.md content.
- Files opened: `macrp_work/BL_COMMON.md`. Baseline `05_…md` and `07_…md` (read in full, in parts). The baseline directory listing. In `logh_text/`: corpus-wide grep counts across all chapter files; `_manifest.json` (chapter labels); `*-CAST.txt` (roles); and grep/sed excerpts from G01-C03–C07, G03 (counts), M01-C03/C05/C06/C10, M02-C06/C08/C09, M03-C02/C03/C04/C09, M04-C01/C02/C03/C06/C09, M05-C02/C03, M06-C01/C06, M07-C01/C03, M08-C02–C05/C08, M09-C03/C04/C05/C08/C09, M10-C01/C04/C06/C09/C10. Nothing else was opened, and nothing was written except this file.
