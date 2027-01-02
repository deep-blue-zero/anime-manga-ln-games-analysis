---
title: "AoButa · Source identity and release lineage"
artifact_id: AOBUTA_AO27_BASE
artifact_type: audit_baseline_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# AoButa · Source identity and release lineage

Configuration snapshot for [run AO27](RUN.md) at main commit `b865496c145ba2cf513299324df78ea26c6e7736`. All paths below are relative to the repository or to the named release. The tables identify inputs. They convey no new admission or authority.

## Source boundary

The verified registry points to the [V2 corpus map](../V2%20Analysis/05%20Continuous%20Synthesis/00_README_AND_CORPUS_MAP.md). Its method and architecture resolve to both files in **00 Frameworks**. The [manifest](../V2%20Analysis/06%20Archive/CORPUS_MANIFEST.md) and [source inventory](../V2%20Analysis/06%20Archive/SOURCE_INVENTORY.md) govern the Japanese novels. The broader registry medium field and availability of later material do not extend that boundary. The owner-designated local extras folder yielded only a later work outside it. No content from that work entered this run.

Authenticated access to the owner's Drive copies supplied these 17 originals and the final analytical ZIP. Every source matched the inventory by SHA-256, byte length, spine and image counts. ZIP CRC and package checks passed. No edition substitution. B01 and B02 abbreviate BONUS01 (*Animal Land*) and BONUS02 (*Spring Days*). Rows follow the project's analytical order. Column P counts supplied electronic editions in publication order. The bridge follows V09's principal family action in story time. V09's forward look must be located separately. The electronic dates for B01 and B02 are 2023-08-12 and 2024-02-03, between V13 and V14. First theatrical distribution remains outside what these copies establish. Later publication cannot supply earlier reader knowledge.

| Unit | P | SHA-256 | Bytes | Spine | Images | Blocks |
|---|---|---|---|---|---|---|
| V01 | 1 | `7ef10b8f721705d22071e5b7c133ba006fd3f27451d0febdd10af10deb182ee4` | 7573883 | 29 | 24 | 4338 |
| V02 | 2 | `6346177c0a60af44c5c23532462e91c31a64af680db38f62a03ff9757fab0ff1` | 5434540 | 28 | 22 | 4285 |
| V03 | 3 | `0dd911d3d9ef624ac8078e88ebf2a089ba80e01055e3a5a9c1a950791ac76a30` | 8904872 | 26 | 23 | 4389 |
| V04 | 4 | `6459e87910e63cbc2aa924be1b2fe8ac486910f469e604c07b04d2295a0519de` | 5225108 | 25 | 21 | 4207 |
| V05 | 5 | `95e23520fd3208ffd6c90f76ba1c3722d280bdb30ca897946ff8d2077b9b19dc` | 9079112 | 28 | 25 | 4910 |
| V06 | 6 | `a17b78443fe7f2f2bc735b966ad78e298f5424947439e0a5cf5df52e04ae6a25` | 15778013 | 26 | 24 | 4435 |
| V07 | 7 | `ff5f0cdd80181af77aaab87edbc9d084b69dd0582ce965dcf498b88e2a8b6f74` | 9261974 | 26 | 21 | 4038 |
| V08 | 8 | `0f8c081f9257d1b52d6d058d4af9f239f3549d3d8df017920c02ec684bb133ba` | 16123750 | 23 | 21 | 3642 |
| V09 | 9 | `a0e8a6ece407e079502535b728ab69e626e078b42d693a1ca442bfa84df19399` | 13517634 | 27 | 19 | 3217 |
| B01 | 14 | `cce86021f5198588b20178f7e626c50863151b4a70ee9b703840036260950dd1` | 3740994 | 10 | 5 | 525 |
| B02 | 15 | `8293297de7dd517c9b9476dc7eadbcef74fc1aca5df69b6746325682dc2bde9b` | 3605757 | 10 | 5 | 548 |
| V10 | 10 | `f67a38bb7da186813080b91851d1faecf4c3e8ddc1adf394210b410b124a8307` | 10833516 | 26 | 21 | 3380 |
| V11 | 11 | `1db91ad824b45458ab5dc3a5501df586d7d8899c343a14eeae650a6544755c2c` | 7518189 | 26 | 21 | 4020 |
| V12 | 12 | `51aa12acbb3c14257a9ef3151789fd5086fe031208193ab197efff4344cd724e` | 14064363 | 28 | 24 | 4188 |
| V13 | 13 | `b15dfc05fc921920940c6cca3509fd4bc14a9e9dd4faeba415f42553824daf8d` | 13519252 | 26 | 20 | 3981 |
| V14 | 16 | `8881a0f32e15ab613f74d15ff7c6c44ad7e8e5ed8d4d7773ac17407e65796d33` | 6060169 | 22 | 13 | 2892 |
| V15 | 17 | `cfc28f0fb277cb7f8cfa80d424ca5833cd6e357544ae624c6ea4556912045ccb` | 10383860 | 26 | 15 | 2876 |

Spine counts include image-only leaves. Image counts are package resources. Blocks count nonempty text including ancillary material. Indexing separates base text and ruby, checks the visible body against the indexed blocks, and preserves the source order. The index alone earns zero inspection credit. A short location such as V01 18.2 means one-based OPF spine item 18, second nonempty text block of that XHTML. Ranges are inclusive. A picture address uses its resource name or spine leaf. This convention supplements the existing XHTML, paragraph and evidence identifiers. It never renumbers them.

## Authority and materialization

Priority runs from the admitted Japanese for narrative and language, via the preserved local readings for historical horizons and the ledgers for longitudinal change, to Documents 01–18 for specialist arguments and the continuous synthesis for the reader. Documents 19–21 control revision history, routes and selected Japanese anchors. A review of a forecast at its original horizon cannot import a later answer. Registry, release manifests and audits govern routing or provenance only. The [Phase 9 lock](../V2%20Analysis/06%20Archive/Phase9_Archival_Lock_Report.md) dated 2026-08-12 closes V2. The final release label 1.2, source inventory 2.0 and delivery package 1.0 identify different layers.

The live entrypoint carries the canonical quartet and a separate **final_immutable_release** label. The remaining 57 Markdown files retain legacy classification. Their functions follow the registered mature route, without a mass authority migration. The lock covers the release as a whole. The run additionally holds every Git object below unchanged, including migration sidecars. A recorded digest by itself would only establish identity.

The owner archive hashes to `85ee79fc707df6081a0a247d330ae270ee0883a21c46befe047da56768fc6ab0`, matching the Git receipt. All 88 member checksums and all 87 corpus-index member hashes checked. Of 89 members, 53 match Git exactly, six map through documented migration transforms, and 30 remain historical only. Two additional Git objects sit outside that ZIP. Every mapped source digest was checked against the migration crosswalk. The live map alone has moved beyond the target digest in that crosswalk. Commit `e9cdbd8f068f903cd7679a6003c9760f80f81e29` separated authority from release state. It did not reopen delivery.

The map and Document 20 contain degraded references. In particular V04, V15, both bonuses, both framework documents, the recognition ledger and Documents 08 and 13 are present. Resolve by the two names and digest below. Do not fabricate or install an archival substitute. The private historical copies support audit and lineage only.

## Git freeze manifest

Paths are relative to **series/aobuta/V2 Analysis/**. The archive column is the ZIP member name. “Same” means identical bytes. “Outside” marks the sidecars. A second digest identifies the archived form of a transformed object.

| Git path | SHA-256 at baseline | Archive member | Archived SHA-256 or relation |
|---|---|---|---|
| `00 Frameworks/AOBUTA_ANALYTICAL_METHOD_V2.md` | `83be3e1a2b516739f7a0cca3efb02ac89a323e2a5d19663d6532895aef945602` | `reference/REFERENCE_AOBUTA_ANALYTICAL_METHOD_V2.md` | Same |
| `00 Frameworks/AOBUTA_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE_V1.md` | `05712a8fd08693e5480c28c702cd21214a95f85bc5eb975068dccc5b89001114` | `reference/REFERENCE_AOBUTA_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE.md` | Same |
| `01 Phase 0 Audit/AOBUTA_V01-V07_PHASE3_TARGETED_BACKFILL.md` | `28d275679c2636bbbcf35746825c9128e9a9bb167efe960837014f567848b137` | `AOBUTA_V01-V07_PHASE3_TARGETED_BACKFILL.md` | Same |
| `01 Phase 0 Audit/AOBUTA_V01-V07_PHASE4_TARGETED_BACKFILL.md` | `e92537b4d5bb849f87d4647ab0ab00f4ca8e16a0269919ef454245db75b77e5c` | `AOBUTA_V01-V07_PHASE4_TARGETED_BACKFILL.md` | Same |
| `01 Phase 0 Audit/AOBUTA_V01-V07_SYNTHESIS_LOCATOR_BACKFILL.md` | `873c71ebf12789014423ae6edf9e69b803b98dcd5e4e25f8491271ab080ebf0f` | `AOBUTA_V01-V07_SYNTHESIS_LOCATOR_BACKFILL.md` | Same |
| `02 Volume Deep Readings/AOBUTA_V01_DEEP_READING.md` | `09b3bd6b4ac7f048332b556bc64aa232f944ba603a1d3bdd0d12fc1285cbc5d6` | `volumes/AOBUTA_V01_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/AOBUTA_V02_DEEP_READING.md` | `ebc8fc7e09f5f263c8657c598d23a9e218aa8fec6bd13968e2df16a5aa507368` | `volumes/AOBUTA_V02_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/AOBUTA_V03_DEEP_READING.md` | `cf9351302ce893baa10b75d3d59d0bf5a2c6f403f632196a15c6bfb2c931aaf6` | `volumes/AOBUTA_V03_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/AOBUTA_V05_DEEP_READING.md` | `608e7f2b4bc6e2b5de73c4a8d617556e2d9516aef7136d28b3c24253990975a0` | `volumes/AOBUTA_V05_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/AOBUTA_V06_DEEP_READING.md` | `5d167f7323c76fbbdcefc0f35414cdf3dd66d092e3d60c9b157267df697fde1a` | `volumes/AOBUTA_V06_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/AOBUTA_V07_DEEP_READING.md` | `4348713ecadba3e48589384f7c85d2077dd417ef25c0010680bb940cd0c4a978` | `volumes/AOBUTA_V07_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/AOBUTA_V08_DEEP_READING.md` | `6185ef16143c1022ff95167f36c7cfab30b1bfa2cd930111711fbeb8b535f08d` | `volumes/AOBUTA_V08_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/AOBUTA_V09_DEEP_READING.md` | `1fd6f2de834578f9a3e5bbe3d208068060b9839d516fa14d66c94c6ece2b729d` | `volumes/AOBUTA_V09_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/AOBUTA_V10_DEEP_READING.md` | `dc2541953d573631d17ff6d59d526483b7772f6fc765117f14523d525314e19b` | `volumes/AOBUTA_V10_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/AOBUTA_V11_DEEP_READING.md` | `a0be57ee28e6632c2a60904268c91b94bf873efaf1920c373af96e356fbac141` | `volumes/AOBUTA_V11_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/AOBUTA_V12_DEEP_READING.md` | `cfa29780dd89481dbb4fe30d9b849d13f4adc8b400c21acf813ed3ab9809e21d` | `volumes/AOBUTA_V12_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/AOBUTA_V13_DEEP_READING.md` | `e987010ee071e5760e7a815123ac902bc059dd7c271ffedcb899f245abc3e1f4` | `volumes/AOBUTA_V13_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/AOBUTA_V14_DEEP_READING.md` | `66bc2e3db1768fbc5f8650212986982e6a43dd49fe420432736fb13ddb3bc36b` | `volumes/AOBUTA_V14_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/Bonus_01_Deep_Reading.md` | `77c351f62bea5e0155538cb4f070ae493aa69eaf302d25d63ef5528f2df171e8` | `volumes/AOBUTA_BONUS01_ANIMAL_LAND_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/Bonus_02_Deep_Reading.md` | `679cf1e69c61e2499c2ec379662c5ebf95b14380b6e394dfb64be67792e1a36f` | `volumes/AOBUTA_BONUS02_SPRING_DAYS_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/Volume_04_Deep_Reading.md` | `eb95ccc96cfcb266caa3161caa87222422347f33e2e2ff84417aad4b666be113` | `volumes/AOBUTA_V04_DEEP_READING.md` | Same |
| `02 Volume Deep Readings/Volume_15_Deep_Reading.md` | `f05e5a07eb16fcc9ce245baaa8fa5345c35d3e6002f4471094ba7f4e80f6f758` | `volumes/AOBUTA_V15_DEEP_READING.md` | Same |
| `03 Longitudinal Analysis/AOBUTA_ADOLESCENCE_SYNDROME_LEDGER_FINAL.md` | `9fe913eda3efc84ff4e81e7cfa8531638d714bcb72bffc0f13ffbaa59bd9320c` | `ledgers/AOBUTA_ADOLESCENCE_SYNDROME_LEDGER_FINAL.md` | Same |
| `03 Longitudinal Analysis/AOBUTA_CHARACTER_STATE_LEDGER_FINAL.md` | `3393a2f4390498a52f4fd8e9cc02bd8c875b1eedc693ae86238932eacb6bc552` | `ledgers/AOBUTA_CHARACTER_STATE_LEDGER_FINAL.md` | Same |
| `03 Longitudinal Analysis/AOBUTA_INTERVENTION_CARE_AND_BOUNDARY_LEDGER_FINAL.md` | `6719300209974146e37a895eb3a5ce216bf680ea6a5b8c63243036cae23fd0c9` | `ledgers/AOBUTA_INTERVENTION_CARE_AND_BOUNDARY_LEDGER_FINAL.md` | Same |
| `03 Longitudinal Analysis/AOBUTA_LONGITUDINAL_CLAIM_AND_REVISION_LEDGER.md` | `11657130c61d949c4c2aeb4bc83d5372e005b5768d87b787718f14305a8ab4f7` | `ledgers/AOBUTA_LONGITUDINAL_CLAIM_AND_REVISION_LEDGER.md` | Same |
| `03 Longitudinal Analysis/AOBUTA_OBJECT_PLACE_AND_MEMORY_LEDGER_FINAL.md` | `8fec6b87f8ff81f44a3db6e81a25bbb0bb6bd4fd8c1e49aa11bec26bb747a326` | `ledgers/AOBUTA_OBJECT_PLACE_AND_MEMORY_LEDGER_FINAL.md` | Same |
| `03 Longitudinal Analysis/AOBUTA_RELATIONSHIP_LEDGER_FINAL.md` | `5495838717c2711342db6459cf9643ae2b74bbcdd4b89bbf96a8716f2becceb1` | `ledgers/AOBUTA_RELATIONSHIP_LEDGER_FINAL.md` | Same |
| `03 Longitudinal Analysis/AOBUTA_WORLD_STATE_AND_TEMPORAL_LEDGER_FINAL.md` | `69e6cd803939189f3470a5e7d7023bbddac140c61a206cb5c2d9a52db4731e21` | `ledgers/AOBUTA_WORLD_STATE_AND_TEMPORAL_LEDGER_FINAL.md` | Same |
| `03 Longitudinal Analysis/Recognition_Observer_Ledger.md` | `ac7ba117f7e20e99567427027fd77a90d9f8542d160a7321e7291d16b2fa026f` | `ledgers/AOBUTA_RECOGNITION_AND_OBSERVER_LEDGER_FINAL.md` | Same |
| `04 Synthesis Documents/01_SERIES_ARCHITECTURE_PHASES_AND_RETROSPECTIVE_PROGRESSION.md` | `d5ba316774d593c9c69c73cd0a89788e16f8b8a02aa37836468380b9a853be90` | `01_SERIES_ARCHITECTURE_PHASES_AND_RETROSPECTIVE_PROGRESSION.md` | Same |
| `04 Synthesis Documents/02_SAKUTA_RECOGNITION_INTERVENTION_IDENTITY_AND_ADULTHOOD.md` | `3fd09ded4a16d7107282c5e778bd1210b988eb84ba2d3b264abd4fe7b455b795` | `02_SAKUTA_RECOGNITION_INTERVENTION_IDENTITY_AND_ADULTHOOD.md` | Same |
| `04 Synthesis Documents/03_MAI_VISIBILITY_VOCATION_PERSONHOOD_AND_COPROTAGONIST_ROLE.md` | `fcea8bd7b55e3053d6358a1ee145bdede26fa0360183394f437f45fb6bafea6c` | `03_MAI_VISIBILITY_VOCATION_PERSONHOOD_AND_COPROTAGONIST_ROLE.md` | Same |
| `04 Synthesis Documents/04_SAKUTA_MAI_ROMANCE_MUTUALITY_SHARED_REALITY_AND_FUTURE.md` | `d9e7096115a03bbf7e4c82ffff58f9c150bfea323b318afea3f48d44cd836df8` | `04_SAKUTA_MAI_ROMANCE_MUTUALITY_SHARED_REALITY_AND_FUTURE.md` | Same |
| `04 Synthesis Documents/05_KAEDE_HANAKAEDE_FAMILY_MEMORY_IDENTITY_AND_SELF_AUTHORSHIP.md` | `8b05f8d64a83a3eb31b91ed502dc238b04e1584cbf4365c05e674afa92b84555` | `05_KAEDE_HANAKAEDE_FAMILY_MEMORY_IDENTITY_AND_SELF_AUTHORSHIP.md` | Same |
| `04 Synthesis Documents/06_SHOKO_TIME_SURVIVAL_SACRIFICE_DONATION_AND_MORAL_RESIDUE.md` | `0f98ee649e5d0497391a4d0e29112189c7c650fdad75f661178e3e1ca5710a42` | `06_SHOKO_TIME_SURVIVAL_SACRIFICE_DONATION_AND_MORAL_RESIDUE.md` | `fbb75181619418b7b6830240428441a7a61840f33e78fc5652e792c0be709a7c` |
| `04 Synthesis Documents/07_TITLE_HEROINES_ENSEMBLE_FRIENDSHIP_AND_DISTRIBUTED_CARE.md` | `2037f2e33ed66d0064bc04f3c6072223cc5dc4088357c37f6c1d8b8b52b5a14e` | `07_TITLE_HEROINES_ENSEMBLE_FRIENDSHIP_AND_DISTRIBUTED_CARE.md` | Same |
| `04 Synthesis Documents/08_ADOLESCENCE_SYNDROME_TYPOLOGY_LITERAL_RULES_AND_MECHANICAL_MODELS.md` | `7fee18acf972fac361b6aebb67dfb69edb737ce19758bc4570e2c722c231d371` | `08_ADOLESCENCE_SYNDROME_TYPOLOGY_LITERAL_RULES_AND_MECHANICAL_MODELS.md` | Same |
| `04 Synthesis Documents/09_RECOGNITION_GAZE_AIR_CELEBRITY_SOCIAL_MEDIA_AND_PUBLIC_IDENTITY.md` | `948ddd725771ae710d3e489deb5c2123020a152f951668fb93c064f71516b0ae` | `09_RECOGNITION_GAZE_AIR_CELEBRITY_SOCIAL_MEDIA_AND_PUBLIC_IDENTITY.md` | `7a0a99afc51dceafffdf744091d11dc3127200f139c45b985477d0870f431b1f` |
| `04 Synthesis Documents/10_MEMORY_BODY_NAME_ROLE_AND_PERSONHOOD.md` | `0cc5c341bc3d52c70be004b7051491d78e160992b7a2308faa3fe308c48f7f31` | `10_MEMORY_BODY_NAME_ROLE_AND_PERSONHOOD.md` | `677459bff5dc96c946e5108ae9f69d57c186512b6d1a5697318f13daa07d3492` |
| `04 Synthesis Documents/11_TIME_DREAMS_POSSIBLE_WORLDS_OBSERVATION_AND_COUNTERFACTUAL_CAUSALITY.md` | `45e1f643522540c3b49c6ecec2a30bd084afd16c6bf05a80ffca1c680b4c5098` | `11_TIME_DREAMS_POSSIBLE_WORLDS_OBSERVATION_AND_COUNTERFACTUAL_CAUSALITY.md` | Same |
| `04 Synthesis Documents/12_GRIEF_CONTINUING_BONDS_DEATH_IRREVERSIBILITY_AND_REMEMBRANCE.md` | `6c622b84f0c7e560f42383b542695b44abbc0722f8bb123e2837421726c5c9d6` | `12_GRIEF_CONTINUING_BONDS_DEATH_IRREVERSIBILITY_AND_REMEMBRANCE.md` | Same |
| `04 Synthesis Documents/13_ETHICS_AND_CARE.md` | `f8f28424a9e6885c5612e106d32db3283f1d70a4ae59a0cfd47b599fb3e1c5bf` | `13_ETHICS_AUTONOMY_PRIVACY_SELF_SACRIFICE_INTERVENTION_AND_CARE.md` | Same |
| `04 Synthesis Documents/14_ORDINARY_LIFE_FAMILY_SCHOOL_WORK_INSTITUTIONS_AND_ADULTHOOD.md` | `0e7a7c6523bb329d33493509fda70d0554f9319d597a52703d6bacc685305d69` | `14_ORDINARY_LIFE_FAMILY_SCHOOL_WORK_INSTITUTIONS_AND_ADULTHOOD.md` | Same |
| `04 Synthesis Documents/15_JAPANESE_NARRATION_CHARACTER_VOICE_HUMOR_TITLES_AND_DIALOGUE.md` | `82a663404a3f0326e64bcdf669d8a5d4a50391f74768408af704f217b6d57b12` | `15_JAPANESE_NARRATION_CHARACTER_VOICE_HUMOR_TITLES_AND_DIALOGUE.md` | Same |
| `04 Synthesis Documents/16_PLACE_SEASON_OBJECT_MOTIF_AND_VISUAL_PARATEXT.md` | `20c9431a9179841679c9239caa1152d68747244e3d5943a219704ada8701aebf` | `16_PLACE_SEASON_OBJECT_MOTIF_AND_VISUAL_PARATEXT.md` | Same |
| `04 Synthesis Documents/17_BONUS_NOVELS_PUBLICATION_POSITION_STORY_POSITION_AND_RETROSPECTIVE_INTERPOLATION.md` | `9805528adb2bf1eb839b10a1b903a135d94b5d2d0b65317a71803b21d743053a` | `17_BONUS_NOVELS_PUBLICATION_POSITION_STORY_POSITION_AND_RETROSPECTIVE_INTERPOLATION.md` | Same |
| `04 Synthesis Documents/18_COMPARATIVE_MATRICES_COUNTERREADINGS_AND_RESIDUAL_METAPHYSICS.md` | `4db902682a670538b68b3bd5dd95cc05a3c297fa01b887ffca0018729affe853` | `18_COMPARATIVE_MATRICES_COUNTERREADINGS_AND_RESIDUAL_METAPHYSICS.md` | Same |
| `04 Synthesis Documents/19_LONGITUDINAL_CLAIM_REVISION_AND_RETROSPECTIVE_CORRECTION_LEDGER.md` | `ff1c2d36ca6aa37089084417bb10c8ffa2bc3170051c2bac2a2439386bc097af` | `19_LONGITUDINAL_CLAIM_REVISION_AND_RETROSPECTIVE_CORRECTION_LEDGER.md` | Same |
| `04 Synthesis Documents/20_VOLUME_ARTIFACT_AND_EVIDENCE_INDEX.md` | `899cbf8bbfa01dfb7befd2968206b312807e193d2413790af22e30c388c45887` | `20_VOLUME_ARTIFACT_AND_EVIDENCE_INDEX.md` | `e140583b5cfd90cf49434e057c29a07af00cf08401dc4de6f18bc22346caea80` |
| `04 Synthesis Documents/21_JAPANESE_TERMINOLOGY_DIALOGUE_AND_PASSAGE_INDEX.md` | `8d39790d803cd0e161cea7cf13c84c1c222c7ce0561e8497f6179d4d42ca22b7` | `21_JAPANESE_TERMINOLOGY_DIALOGUE_AND_PASSAGE_INDEX.md` | Same |
| `05 Continuous Synthesis/00_README_AND_CORPUS_MAP.md` | `b17a5768c1730d10db0409d5db165e19b1379cd18849b437c310b69d62633023` | `00_README_AND_CORPUS_MAP.md` | `17a667079637f6d6d1d3da3456aecd28ecd800736bb86f8d4b070a693e17d68e` |
| `05 Continuous Synthesis/AOBUTA_FULL_SERIES_SYNTHESIS.md` | `361d6fff42a7744e5b1b801831403cd2ea3a838745ef4a3e12c404372b958f2b` | `AOBUTA_FULL_SERIES_SYNTHESIS.md` | `f1215762e197629fabb6e1cf8f6ab7b7b116cd93143b752dc3f3acb0f7750589` |
| `06 Archive/Archive_Hash.txt` | `8548c408b95898306d2e3b48fe657bc0c121ba4fc7f0651da4230782b25dd66e` | — | Outside |
| `06 Archive/CORPUS_MANIFEST.md` | `fcfecc6195977427d3e0677160c876a20b29a55964db85ab0285fbc8967374f5` | `CORPUS_MANIFEST.md` | Same |
| `06 Archive/Corpus_Index.json` | `2df7f7e9ecd828da067bbbf29c4989dae82439de84b058e2d5650d3bf5b38985` | `support/CORPUS_INDEX.json` | Same |
| `06 Archive/Final_Package_QC.json` | `02cfddc8ab387b8891a37265ea0d10b403a11f4cd78b2c03b4a1be465a25cc01` | `support/FINAL_PACKAGE_QC.json` | Same |
| `06 Archive/GOOGLE_DRIVE_MIRROR_MAP.md` | `8616cead2f668456911f5574c2f4281a606ba38a07e2fde44973b314f40f7ffd` | — | Outside |
| `06 Archive/Phase8_Japanese_Verification_Report.md` | `1df7bb18fd97b29f33e6ec79efa184a43d9c3c2d881584d951be12e7c3411cf4` | `PHASE8_FINAL_JAPANESE_VERIFICATION_REPORT.md` | Same |
| `06 Archive/Phase9_Archival_Lock_Report.md` | `1ddc010de1d95c1cfa8a77f5c9be35e8c54bd9eb6d62c641886bd03dfdcb39c7` | `PHASE9_FINAL_ARCHIVAL_LOCK_REPORT.md` | Same |
| `06 Archive/SOURCE_INVENTORY.md` | `333a23db1fdea4e11e752c81731636ec0dfac8bbd47bc057f78d064e9ed71e7e` | `SOURCE_INVENTORY.md` | Same |

## Historical members without standalone Git counterparts

Recovered and verified privately. Presence in this table establishes availability for audit only. It does not promote a legacy derivative, authorize media, or certify every assertion within it.

| Member | SHA-256 |
|---|---|
| `ARTIFACT_CHECKSUMS.sha256` | `70539362c9f449206d88635e54dc3b6c9b14614a322172815e3ef369393b7e92` |
| `CROSS_DOCUMENT_REFINEMENT_AND_DUPLICATION_AUDIT.md` | `8c5cc78ea82423c027d82682fcc0cca9f18bc7bea3663eaf86cfcce14c2d37d6` |
| `DELIVERY_AUDIT.md` | `f02fc16b7bb48a95a6cc046e7c02f4958a5b69fd115ac9a82de155f5488df890` |
| `PHASE8_CORRECTIONS_AND_NORMALIZATIONS.md` | `6e96ecbe47fd056774879ab70bec1fa4b6a7b4cd9db1b919f7fc1ce89d4ee3e7` |
| `SOURCE_CHECKSUMS.sha256` | `60d97b8482ff47f1ad724faef82e5bf3d8d718f4cd4ca2ecf1cf9a0360e3f6af` |
| `support/CROSS_DOCUMENT_SECTION_OVERLAP_HOTSPOTS.json` | `61cac629ad7ada8b76952b480aced641a472a0a31c2207f36fca3dce707fd982` |
| `support/CROSS_DOCUMENT_SIMILARITY_MATRIX.csv` | `9f96565f7671c98fc6a60acaa233913d3eabe7c8edb8e8424e4e76d314b889bf` |
| `support/FINAL_DUPLICATION_AUDIT.json` | `1b5f204fd238d364ca4d4a49bd5aed934c9cfabd990153550c29b42a6938c34c` |
| `support/FINAL_LINK_AUDIT.json` | `35fbb7941deb514c99fc16ee93909273f44d56cc9e1bc9106460a55ea8866b21` |
| `support/FINAL_SOURCE_REVALIDATION.json` | `30e87872dffd0fd6ca4d09e9f02b38989524e66fe2b06f15fbeb333b9989b740` |
| `support/FINAL_UTF8_FRONTMATTER_AUDIT.json` | `3b02ca530d404fbec37e0f33a35af70e2821bda316a41ff92e2c545d645302da` |
| `support/LOCATOR_MAP.md` | `f27594dced1521a5d084903454c21a9053826ded8200db7289259dcf2ba0b233` |
| `support/LONGITUDINAL_THREAD_REGISTRY.md` | `2bd8ebf327599ee652ff055a35b6b71d2a8d99670af6fd5e85daefe5de853d09` |
| `support/PHASE8_APPLIED_CORRECTIONS.json` | `0cdb7d6014b4b37bc4ca2fffffea88ae04d4bd5c488178e92874d7c33934b1d3` |
| `support/PHASE8_AUTOMATED_JAPANESE_AUDIT.json` | `e9a049c0f7abc818111b1668322e2032d13c6c118e380b7789375610c53a0f5b` |
| `support/PHASE8_BLOCKQUOTE_QUOTATION_AUDIT.json` | `7c51bf3bd28a5c398ade1ebd96fc9901a911a310dd4e6e21edfc9b3cc78841db` |
| `support/PHASE8_BONUS_CHRONOLOGY_QC.json` | `4c2af66fac3207dddc81879292c6f94a9b81a3d4572deac9ee9e5a08a5febfe3` |
| `support/PHASE8_FINAL_VERIFICATION_SUMMARY.json` | `a261af017668f396217d537301821e69544702023242928e96493faf6f12ac36` |
| `support/PHASE8_FORM_OF_ADDRESS_QC.json` | `3305c5410437d940b4b0021059668144c3ad497f23a528361718c43653257953` |
| `support/PHASE8_FORM_OF_ADDRESS_REVIEW.md` | `4c2d2e245ad3828f18d3e9b2f302609c91188d922d668c0b9b51287c80ecffc5` |
| `support/PHASE8_JP_INDEX_CONTEXT_REVIEW.md` | `433b8c10de739da6b9ab86aa8a77d64393fdbff49fccf02bad7638763b533da0` |
| `support/PHASE8_JP_INDEX_VERIFICATION.json` | `4097cf752b016331bb481a0334a3542009cb6ae9b7e93e3174bf32ba01533d30` |
| `support/PHASE8_SOURCE_ANCHOR_QC.json` | `7d81318b952d79291e7da3c83f7b6089b80d0f38b970a8d301af871b3afd5048` |
| `support/PHASE8_SPEAKER_ATTRIBUTION_QC.json` | `5d1d8c8a3a3f6c7bea01859fc5e05afdcf8de8f7eb7d32528f37e518d6a49bf7` |
| `support/PHASE8_SPEAKER_ATTRIBUTION_QC.md` | `4cc2bd1811d1d96aae65fefee41a6faa4ef58b765c3de37bec639eca5384c7ce` |
| `support/PHASE8_TRANSLATION_SENSITIVE_TERMS_QC.json` | `1bca92c65e19d9a65529a555cdec24f928c4da18715b71b9f51e49bee0a8b099` |
| `support/PHASE8_VOICE_ADDRESS_CONTEXTS.txt` | `7c790cdf96ac682bb2744a5f4e2d822d3f35d36c0460e87a868b1b43b5e680fd` |
| `support/PHASE8_WORKING_TRANSLATION_QC.json` | `1399f0ca3a3a031a1cb415b1b5b174aa88e1191ec334c2c5382ad39bec1b3bb7` |
| `support/PHASE8_WORKING_TRANSLATION_QC.md` | `2c407e9ac0a90d2a31f98149ecfa43d2429d0217fb967f2ad893472f6e654bc2` |
| `support/PHASE8_WORLD_STATE_MECHANICS_QC.json` | `efd6b03326d979189afd261d412fb8d025bd8b9d6eb000c82ddcda146bc9789f` |
