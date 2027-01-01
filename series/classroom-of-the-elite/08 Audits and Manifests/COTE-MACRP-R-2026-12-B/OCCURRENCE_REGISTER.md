---
title: Occurrence register and dependency search
series: Classroom of the Elite
artifact_type: macrp_review_record
status: draft_noncurrent
authority_state: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
run_id: COTE-MACRP-R-2026-12-B
source_boundary: Y3V05
created_at: '2026-12-29'
artifact_id: COTE-MACRP-R-2026-12-B-REGISTER
---

# Occurrence register and dependency search

Use this register to trace a change or test a claim of repeated support. The finding and the original publication supply the argument. The register supplies addresses. It maps all 4,408 numbered observations, comparisons and tests in the nine review groups, including 228 with package references. It includes the original and comparison stages separately. A candidate, a check and a return to the scene can all describe a single act.

## Three lookups

1. Start with an ID such as **G06-04** in the BY_FINDING files. Its return path under this run names the signed analysis. Its paragraph routes include the same occurrence at the opening of Y3V04 and again at the finish. The scene also has a distinct earlier context on the beach. Principal tests point to additional checks by ID.
2. Use the **INDEX** file for the volume and the precise interval in the return. Each row joins one address to all matches in these records. Overlapping intervals have their own rows. To find the older artifacts behind a file code, use [FILE_KEY](Occurrences/FILE_KEY.jsonl). For example, look for **Y2V04:17:1112-1118** in [the nineteenth unit](Occurrences/INDEX_19_Y2V04.jsonl) to follow the direction of the radio exchange in V19-25.
3. In [OCCURRENCES](Occurrences/OCCURRENCES.jsonl) take the `occurrence_id` of the passage. A `re_presentation_of` points back to the common identifier. Compare [recurring passages](REPEATED_PASSAGES.md). Separately check [evidence IDs](Occurrences/EVIDENCE_DEPENDENCIES.jsonl) and [images or package entries](Occurrences/PACKAGE_LINKS.jsonl). For an older ID, first check its text or asset. An inherited description shared across several rows may refer to the group.

## Counting support

The principal divided the narrative index into 2,894 contiguous units for lookup, with 2,864 common occurrence IDs after explicit reunions. The cuts follow a change of encounter, opportunity, participant, place, speech act or time. They cover 139,581 text positions across 409 nonempty narrative spines. Each O number gives publication order in the matched inventory, spine and first paragraph of the reference interval. The order follows [the frozen map](BASELINE.md), including Volume 0 in its publication context. Story chronology, availability to a particular character and an earlier-state cutoff must still be taken from the occurrence and its analysis. A D number uses the unit and spine of a documentary, preliminary or closing passage outside the narrative sequence. An I number identifies package bytes by the first 16 hexadecimal digits of their digest, with the full digest recorded. An image of an action confers no additional occasion to act.

The divisions are deliberately conservative when several acts form one response. The same conversation may cross a cut. A new offer or a second person's report can also appear inside the same entry. Titles are navigation cues. The independent support for a rule comes from distinct opportunities for the particular act, after reading its named evidence and checking any shared underlying event. Neither the number of routes nor an empty overlap decides that question. The register cannot detect every paraphrase, unmarked memory, allusion or migration omission.

At a mixed passage the speaker may communicate or interpret an older event. `refers_also_to` flags the following specific links. The new speech or response can support a new claim. The embedded event remains one occurrence. The source addresses on each record distinguish the two roles.

| Reporting passage | Earlier occurrence | Check | Shared event or limit |
|---|---|---|---|
| Y1V02:26:240-240 | O02.24.807 | RP01 | Request to include Kiyotaka |
| Y2V12:13:642-659 | O14.14.1098 | RP04 | Annual meeting or advice only |
| Y2V12.5:20:400-417 | O14.14.1098 | RP04 | Advice only |
| Y3V02:13:244-260 | O16.12.126 | RP05 | Old ratings |
| Y2V07:15:182-197 | O20.16.818 | RP06 | Tsukishiro’s warning |
| Y2V07:15:182-197 | O22.17.237 | RP06 | Visitor’s warning |
| Y2V07:11:8-26 | O21.11.76 | RP07 | Initial allowance only |
| Y1V10:17:202-213 | O24.11.1 | RP09 | Origin of maxim |
| Y2V12.5:20:219-231 | O31.20.1 | RP15 | First message only |
| Y2V05:14:135-144 | O21.10.1 | PC12-01 | Historical vote as reported |
| Y2V05:18:23-67 | O21.10.1 | PC12-01 | Historical vote as reported |
| Y3V05:15:394-395 | O37.14.274 | PQ08-03 | Midday mention of Kiyotaka |

## Scope of the joins

The file key covers 539 baseline documents and data files, with the two Year 2 generation scripts outside the text index. The [byte inventory](BASELINE_INVENTORY.md) includes those scripts. The map and current Kiyotaka successor are keyed to the audit baseline. Later governance updates do not silently change this set.

Each record code combines a one-letter channel, a colon, a file or observation key and an at-sign followed by a line number. For a baseline document the number uses the published file. For a signed finding it counts from the first line of the returned body, before the archival heading. Principal-table numbers use the original row or the cited report line. Locate a principal test by its ID. The PC22 annotation refers to the separate cover note on Kiriyama’s name.

| Code | Contents | References |
|---|---|---|
| b | Direct baseline text routes | 33,589 |
| y | Pipe routes, normalized with the publication’s spine convention | 3,779 |
| v | Y1V11 pipe positions with a paragraph adjustment | 162 |
| x, u | Extra historical forms, including 3 adjusted positions | 2,584 |
| e, l | Baseline EID text targets, including 59 adjusted entries | 4,306 |
| r, m | Source cells in the new analysis, including rule tests | 36,213 |
| a, h | Other mentions in the signed bodies and initial observations, including abbreviated forms | 10,046 |
| p | Principal reference mentions | 5,453 |

The first five rows total 44,420 route mentions. Some are representations of the same locator in different records. [Historical offsets](LEXICAL_ROUTES.md), [additional citations](ADDITIONAL_LOCATORS.md) and [the routing audit](ROUTING_AUDIT.md) preserve the original convention and exceptions. Two rejected extensions stay outside this count. One proposed a range from a list of verdicts. The other misread separated references as one long interval. The raw entry remains recoverable at its prior path.

The links join 4,579 established evidence IDs with their own target rows and 27,753 detected mentions in Markdown. Year 2 half-volume IDs retain their original underscore form. The `possible_short_forms` in the finding files expand a bare E number using the volume assignment or a single source unit. They are search leads. A finding may mention a different book in passing. The `explicit_evidence_ids` use a written code, while `matching_baseline_intervals` lists file and line overlaps with addresses in the Source cell. A section reference, title, paraphrase or criticism of an omission can connect records without a shared interval. Consult the actual references and the claim ledger before treating any match as propagation.

## What was checked

A parser expanded the written full addresses, selected short forms and unambiguous continuations, validated member bounds and indexed the reported targets. The BY_FINDING files address every main ID. Associated source-first notes and structured entry checks appear inside the unit or package tables. Image references marked with `~` use a selected plate or a bounded group of possible plates in the named spine. Package positions identify the spine and the number of indexed paragraphs **before** the image. The adjacent text is a route to inspect, with no automatic license to assign a depicted action to the nearest line. A shared image contributes no additional source of corroboration.

The address search also found 62 out-of-range strings in the surrounding reports. These are descriptions of unavailable or overlong requests. They are excluded. Display receipts give the actual bounds. Diagnostic references in narrative comments can describe a failed route, an earlier author's citation or search history. No class of match, hit count or index entry adds reading coverage to the signed receipts. Prose-only cross-references can escape the parser.

## Publication order

Intervals count distinct address strings. Entries count route references. Baseline includes the direct and additional forms. EIDs count text targets separately. Mixed indicates intervals spanning several occurrence IDs. The guide narratives retain their own positions. Documentary and visual evidence keep their prior ceilings.

| Unit | Intervals | Cuts | Entries | Baseline | EIDs | Source cells | Other mentions | Principal | Mixed |
|---|---|---|---|---|---|---|---|---|---|
| Y1V01 | 857 | 69 | 1497 | 509 | 33 | 664 | 220 | 71 | 58 |
| Y1V02 | 656 | 57 | 1235 | 475 | 46 | 477 | 156 | 81 | 56 |
| Y1V03 | 812 | 54 | 1538 | 680 | 54 | 590 | 167 | 47 | 92 |
| Y1V04 | 802 | 48 | 1599 | 573 | 64 | 522 | 354 | 86 | 75 |
| Y1V04.5 | 958 | 54 | 1812 | 748 | 67 | 679 | 229 | 89 | 104 |
| Y1V05 | 699 | 45 | 1439 | 658 | 73 | 486 | 158 | 64 | 25 |
| Y1V06 | 944 | 43 | 1800 | 780 | 67 | 670 | 192 | 91 | 67 |
| Y1V07 | 1239 | 41 | 2436 | 1057 | 106 | 901 | 264 | 108 | 88 |
| Y1V07.5 | 893 | 31 | 1773 | 810 | 100 | 643 | 150 | 70 | 41 |
| Y1V08 | 1119 | 47 | 2439 | 964 | 144 | 789 | 389 | 153 | 92 |
| Y1V09 | 1237 | 51 | 2262 | 955 | 100 | 898 | 211 | 98 | 120 |
| Y1V10 | 1477 | 60 | 2627 | 1144 | 112 | 1079 | 121 | 171 | 178 |
| Y1V11 | 1638 | 64 | 2860 | 1073 | 140 | 1167 | 299 | 181 | 265 |
| Y1V11.5 | 1459 | 53 | 2503 | 982 | 141 | 1085 | 174 | 121 | 161 |
| Y1FF | 180 | 6 | 328 | 81 | 24 | 152 | 50 | 21 | 56 |
| Y2V01 | 1016 | 53 | 1892 | 776 | 84 | 702 | 243 | 87 | 101 |
| Y2V02 | 1183 | 50 | 2246 | 1038 | 91 | 828 | 191 | 98 | 75 |
| Y2V03 | 1024 | 63 | 1992 | 791 | 96 | 714 | 282 | 109 | 134 |
| Y2V04 | 1588 | 54 | 3372 | 1592 | 204 | 1080 | 308 | 188 | 164 |
| Y2V04.5 | 1739 | 65 | 3533 | 1687 | 171 | 1233 | 303 | 139 | 253 |
| Y2V05 | 1767 | 78 | 3623 | 1621 | 151 | 1316 | 276 | 259 | 508 |
| Y2V06 | 1433 | 79 | 2725 | 1265 | 170 | 993 | 177 | 120 | 309 |
| Y2V07 | 1848 | 95 | 3589 | 1542 | 158 | 1366 | 308 | 215 | 542 |
| Y2V08 | 1591 | 77 | 2958 | 1436 | 168 | 973 | 233 | 148 | 238 |
| V00 | 1735 | 98 | 3794 | 1511 | 168 | 1036 | 856 | 223 | 336 |
| Y2V09 | 1770 | 86 | 3235 | 1361 | 168 | 1244 | 263 | 199 | 339 |
| Y2V09.5 | 1420 | 97 | 2599 | 1170 | 176 | 921 | 205 | 127 | 348 |
| Y2V10 | 1505 | 118 | 2785 | 1336 | 180 | 950 | 174 | 145 | 410 |
| Y2V11 | 1657 | 117 | 3234 | 1246 | 180 | 1173 | 385 | 250 | 459 |
| Y2V12 | 1688 | 121 | 3189 | 1074 | 180 | 1192 | 471 | 272 | 516 |
| Y2V12.5 | 2275 | 130 | 4220 | 1681 | 180 | 1750 | 334 | 275 | 796 |
| Y2SL | 149 | 12 | 291 | 49 | 22 | 140 | 70 | 10 | 73 |
| Y3V01 | 1560 | 137 | 2747 | 1152 | 59 | 1146 | 255 | 135 | 556 |
| Y3V02 | 1428 | 127 | 2556 | 877 | 66 | 1105 | 344 | 164 | 566 |
| Y3V03 | 1091 | 153 | 2015 | 564 | 70 | 869 | 386 | 126 | 519 |
| Y3V04 | 2014 | 166 | 4008 | 1475 | 89 | 1819 | 357 | 268 | 955 |
| Y3V05 | 3907 | 195 | 7381 | 3381 | 204 | 2861 | 491 | 444 | 2000 |

| Review group | IDs | Text routes | Package routes | Explicit EID | Principal test |
|---|---|---|---|---|---|
| A | 259 | 257 | 5 | 0 | 0 |
| X | 281 | 279 | 5 | 3 | 0 |
| V | 1366 | 1333 | 212 | 1 | 0 |
| S | 588 | 588 | 0 | 38 | 277 |
| G | 141 | 141 | 6 | 8 | 79 |
| T | 21 | 21 | 0 | 0 | 0 |
| L | 22 | 22 | 0 | 0 | 0 |
| C | 1415 | 1415 | 0 | 89 | 700 |
| Q | 315 | 315 | 0 | 0 | 299 |

## Files and integrity

| Index | Rows | Bytes | SHA-256 |
|---|---|---|---|
| [EVIDENCE_DEPENDENCIES](Occurrences/EVIDENCE_DEPENDENCIES.jsonl) | 4579 | 784190 | bd746a4e8448c488cc829746c7cf554f6e2e3f4424d4c9fa0c53e4bd060a7a33 |
| [FILE_KEY](Occurrences/FILE_KEY.jsonl) | 539 | 66300 | 8bec88b99b358203b35be6496e476d73976a7f11632332202cfad409b07435b5 |
| [INDEX_01_Y1V01](Occurrences/INDEX_01_Y1V01.jsonl) | 857 | 83864 | 8db3c87d2ca3d0e800bd95e95615e7a3d44802d807d79b29933dd26b0d0a9f63 |
| [INDEX_02_Y1V02](Occurrences/INDEX_02_Y1V02.jsonl) | 656 | 66094 | b0eb5814185c00ed931a077743113d0263d512d92d290e10630a2dabb68b00c3 |
| [INDEX_03_Y1V03](Occurrences/INDEX_03_Y1V03.jsonl) | 812 | 82193 | 1d72b8d7c4a18b20d7c1c396fa50436a712929de04904eab527c587df8b98c36 |
| [INDEX_04_Y1V04](Occurrences/INDEX_04_Y1V04.jsonl) | 802 | 82085 | 40ae37005fd94b0dfc1e7c176e70ecb3257d12f89475dff401037748356f7d43 |
| [INDEX_05_Y1V04_5](Occurrences/INDEX_05_Y1V04_5.jsonl) | 958 | 99051 | 625fe3144b3452e72fc352018097062b888555730cf9f0218de6fb1e1eef3cf3 |
| [INDEX_06_Y1V05](Occurrences/INDEX_06_Y1V05.jsonl) | 699 | 71435 | 1e236e76429a975bea073ae15b6c0dc6868b62ea82a44c44c6238e116ffb9893 |
| [INDEX_07_Y1V06](Occurrences/INDEX_07_Y1V06.jsonl) | 944 | 95697 | 7153b48cc9034602c5329b555f2201e76805a7ab0be381bf2331084f2ce98171 |
| [INDEX_08_Y1V07](Occurrences/INDEX_08_Y1V07.jsonl) | 1239 | 125877 | 3231c5defc519757c3f57c1772a2926ff8c1cc5a6fe9893b3a9625091958a15a |
| [INDEX_09_Y1V07_5](Occurrences/INDEX_09_Y1V07_5.jsonl) | 893 | 93514 | dc891e6bcd66acf2772bae7e293b2feb4e9af82834a8aa5f979f6b7e332fd318 |
| [INDEX_10_Y1V08](Occurrences/INDEX_10_Y1V08.jsonl) | 1119 | 117936 | 014a84170f77ac48b33b949b89ec84959978f8f9454d2be1cfcc316727427260 |
| [INDEX_11_Y1V09](Occurrences/INDEX_11_Y1V09.jsonl) | 1237 | 125157 | 9871028c5a3f694e40b6d083be3e20f2ff3c6550a4d48a69487b003cd15fe33d |
| [INDEX_12_Y1V10](Occurrences/INDEX_12_Y1V10.jsonl) | 1477 | 149216 | d17040f1ea7e1a40e91ddc53d2a40f767bce79fb3fec3fc54943c8a7968fe83e |
| [INDEX_13_Y1V11](Occurrences/INDEX_13_Y1V11.jsonl) | 1638 | 165016 | e21079057c0b75a4cfc4181e4312e0c80e73e531816ae623a51a148b70c0a2b2 |
| [INDEX_14_Y1V11_5](Occurrences/INDEX_14_Y1V11_5.jsonl) | 1459 | 149361 | b62acb78bddd05157f72d1a86fcc7139da29bb768b8857997d801eef9224354a |
| [INDEX_15_Y1FF](Occurrences/INDEX_15_Y1FF.jsonl) | 180 | 18610 | ff4ce35f2ad827bc941cb76a0cbdd1471c16901e95a283389b08ad2f6d5d1bcb |
| [INDEX_16_Y2V01](Occurrences/INDEX_16_Y2V01.jsonl) | 1016 | 102791 | a72e8ed5abd09831f59b846dd7bf6e4841d7bbf0a5814d5ad78134f551211cee |
| [INDEX_17_Y2V02](Occurrences/INDEX_17_Y2V02.jsonl) | 1183 | 119866 | 363f2e948bb5872b77d882bdcf9f58cf19f7703900cfa33e5450072aa665f6dc |
| [INDEX_18_Y2V03](Occurrences/INDEX_18_Y2V03.jsonl) | 1024 | 105301 | aedd9d8060abbb6f709f4d83e43c04f8cc679a2d284c4d03b594ba6102145f07 |
| [INDEX_19_Y2V04](Occurrences/INDEX_19_Y2V04.jsonl) | 1588 | 167889 | 5a51aa929d145e64dab363a3d45d1e08867b08d2aee90c5eb57d64679d1bd0cb |
| [INDEX_20_Y2V04_5](Occurrences/INDEX_20_Y2V04_5.jsonl) | 1739 | 186032 | 927e438c99fb48da7b80c2a1cf937395f861862e8a5b7558c00e32b22cc1a9e2 |
| [INDEX_21_Y2V05](Occurrences/INDEX_21_Y2V05.jsonl) | 1767 | 193077 | 12227f9c2c21ccf4bd704e39cf5e4207bdcd98acaa08b0bfe43eee922a76507d |
| [INDEX_22_Y2V06](Occurrences/INDEX_22_Y2V06.jsonl) | 1433 | 149558 | ec1435227f9edec823ff7497b18c3790718a66ae114be07d6b2e3e35a1aa0440 |
| [INDEX_23_Y2V07](Occurrences/INDEX_23_Y2V07.jsonl) | 1848 | 196229 | 9ccfcf2d92f885d7c1afe4d8c80f0a2849fc59fe9e44c046b1c046f0837f0563 |
| [INDEX_24_Y2V08](Occurrences/INDEX_24_Y2V08.jsonl) | 1591 | 162284 | 62055a8db0024ad3220b6ea35545af17e71ecb6ffbf1887ba27c59d30043d01d |
| [INDEX_25_V00](Occurrences/INDEX_25_V00.jsonl) | 1735 | 177673 | 03f6bd06fdf6259de16dd2046917af760d21260e141c0b4768d0f772e3887f5b |
| [INDEX_26_Y2V09](Occurrences/INDEX_26_Y2V09.jsonl) | 1770 | 181962 | 8147545cb2ab7a13b2f5485574879f9a697a89bb3d5f14b6fd1cdb58bc00113f |
| [INDEX_27_Y2V09_5](Occurrences/INDEX_27_Y2V09_5.jsonl) | 1420 | 150619 | c7768157111a059af2ced1347eb00403c55add961c6068611ac560048038ca4b |
| [INDEX_28_Y2V10](Occurrences/INDEX_28_Y2V10.jsonl) | 1505 | 157554 | fa93a96cfbbfcb232e5ff7c4bd364f4951a39ec2b36f12fa8cc1ce3b531e580e |
| [INDEX_29_Y2V11](Occurrences/INDEX_29_Y2V11.jsonl) | 1657 | 175484 | d36562dadc4e39d1e6688d448c9f4455b969cd16aea43124b318a310fde5c5d1 |
| [INDEX_30_Y2V12](Occurrences/INDEX_30_Y2V12.jsonl) | 1688 | 179444 | a5351bfc4e584c3a6a583f3821d9daa85b18778cd1c82eaca14030e0e55ab3c9 |
| [INDEX_31_Y2V12_5](Occurrences/INDEX_31_Y2V12_5.jsonl) | 2275 | 245398 | 383906c21695d9ad554eb57bc41856a373357066492ccff32a24108088c8ed00 |
| [INDEX_32_Y2SL](Occurrences/INDEX_32_Y2SL.jsonl) | 149 | 16341 | 9ad9329fd4f6625167fab7a653340f70d6eb91168158bdd89e16e779090780a2 |
| [INDEX_33_Y3V01](Occurrences/INDEX_33_Y3V01.jsonl) | 1560 | 163064 | 13ab55329892d73df47f0d97d834390e40bc3a0584df65460e4c23caaa492a59 |
| [INDEX_34_Y3V02](Occurrences/INDEX_34_Y3V02.jsonl) | 1428 | 150931 | c04112f0537672a50cac56a5540b0d1b3884790810e797adba3a7e86e5eaa3ae |
| [INDEX_35_Y3V03](Occurrences/INDEX_35_Y3V03.jsonl) | 1091 | 118211 | 6240fc2d59a11d9ebbc1efd4679cbca689c56826852ca99d0f96ae2ac07cf7a8 |
| [INDEX_36_Y3V04](Occurrences/INDEX_36_Y3V04.jsonl) | 2014 | 223453 | 74abce019eb9aca87079aa098524d12b17edd149594005791fe56f7b5fe6d744 |
| [INDEX_37_Y3V05](Occurrences/INDEX_37_Y3V05.jsonl) | 3907 | 433267 | 31b903dd260fc739239d5024eb06cd7644fe77d1624b83e209733cd147ecb34e |
| [OCCURRENCES](Occurrences/OCCURRENCES.jsonl) | 2894 | 337410 | 6e43fc2eabb6862f8ee99b46d7e957a336e693b427949077828f6860ecb6ee32 |
| [PACKAGE_LINKS](Occurrences/PACKAGE_LINKS.jsonl) | 441 | 120183 | b86c74e2848ed3079e01c24cb52f63669f19bb8c54d4ef4a197354633cf6b00c |
| [BY_FINDING_CANDIDATE](Occurrences/BY_FINDING_CANDIDATE.jsonl) | 540 | 284572 | c6e4816c246026689300477148006333f0c19e89406eefef81121a7afbdea79d |
| [BY_FINDING_CHARACTER_01](Occurrences/BY_FINDING_CHARACTER_01.jsonl) | 361 | 297568 | 8ff4fa339b76d30a32b5c7d5f327310a9b7b3efe0aff13b42eaefdd78be10f77 |
| [BY_FINDING_CHARACTER_02](Occurrences/BY_FINDING_CHARACTER_02.jsonl) | 357 | 279466 | 2af82e9b599431e352f44f57a8d8e9bd95a0510d9d1e2f73c7aa761b08416af6 |
| [BY_FINDING_CHARACTER_03](Occurrences/BY_FINDING_CHARACTER_03.jsonl) | 340 | 282017 | 86bc55aaa2201af274e277d9bfc72e2041b16260bb96147553b94488a9f622b1 |
| [BY_FINDING_CHARACTER_04](Occurrences/BY_FINDING_CHARACTER_04.jsonl) | 324 | 274208 | edc21a4d30adf5b96a1b81ac1825e1cd2ae5303f858e39d5648cd4fec69ddd3e |
| [BY_FINDING_CHARACTER_05](Occurrences/BY_FINDING_CHARACTER_05.jsonl) | 33 | 25916 | 0c1ebb426314bc44ba1a5526eec32044f9e5fa330cf491c086584c68fb1db51e |
| [BY_FINDING_DISPUTES](Occurrences/BY_FINDING_DISPUTES.jsonl) | 184 | 134957 | ec4913ee558e7b06d2e59513a620de10426a63645e69a28458cd1effb405b15d |
| [BY_FINDING_ELIGIBILITY](Occurrences/BY_FINDING_ELIGIBILITY.jsonl) | 315 | 211156 | ad86ed5df02ccb3fea5f28b3c5e4cb13f685efd2bdeb17e963c848eafd20550b |
| [BY_FINDING_SYNTHESIS_01](Occurrences/BY_FINDING_SYNTHESIS_01.jsonl) | 240 | 201773 | d04d74fb96a56309dc32ca6f3e53525382317dd245dfecb7cdadedce4d656bb8 |
| [BY_FINDING_SYNTHESIS_02](Occurrences/BY_FINDING_SYNTHESIS_02.jsonl) | 240 | 243173 | 7d76e31b7cf20fcba00f8bc89d8cdc7cfcb4b77a71641e594a67cccb97f48936 |
| [BY_FINDING_SYNTHESIS_03](Occurrences/BY_FINDING_SYNTHESIS_03.jsonl) | 108 | 131043 | 68558442eed213b47991754439ef7919f257b80dd3851a7d061b69b61da5a6f6 |
| [BY_FINDING_VOLUME_Y1](Occurrences/BY_FINDING_VOLUME_Y1.jsonl) | 604 | 317772 | c0e7a06955019c1c43011087efbe36c69007827c7018212ba703f0b4ab9c7407 |
| [BY_FINDING_VOLUME_Y2](Occurrences/BY_FINDING_VOLUME_Y2.jsonl) | 596 | 375652 | ffb71c18d9387dda0d338c374faa0a91d6470cb162f885670526ca611b993600 |
| [BY_FINDING_VOLUME_Y3](Occurrences/BY_FINDING_VOLUME_Y3.jsonl) | 166 | 118872 | a1eeec36548cb570e31e226d0ab148a4d32e21f90e652fe11bb45c5995eb1346 |
