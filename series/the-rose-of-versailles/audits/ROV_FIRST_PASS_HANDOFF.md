---
title: "The Rose of Versailles: handoff of the first pass"
series: the-rose-of-versailles
artifact_id: ROV_FIRST_PASS_HANDOFF
artifact_type: analytical_stage_handoff
generation: ROV-G1
version: "1.0"
date: 2026-12-30
status: canonical
authority_scope: "Transfer record of the frozen first pass: identity, boundary, outputs, coverage, state to preserve, claim changes, open obligations and receipt. No new finding, no acceptance by the owner and no validation by a second crew"
source_boundary: "Japanese volumes 01-09 as supplied (ROV-JP-V01-W01 to ROV-JP-V09-W01)"
spoiler_boundary: "V09/i0207"
canonical_home: series/the-rose-of-versailles/audits/ROV_FIRST_PASS_HANDOFF.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Handoff of the first pass

**This page tells what the first pass found. A member of a second, blind crew closes it here and does not open it before the crew's last freeze.** Until then the crew has the export described in the [blind input packet](ROV_BLIND_INPUT_PACKET.md) and nothing else.

## 1. Start here

**Purpose and analytical responsibility.** The first pass read the nine supplied Japanese volumes of ベルサイユのばら (*The Rose of Versailles*) from V01/i0001 to the end of V09, argued for them volume by volume and as a whole, and is now frozen. This record hands it over, so that the owner can decide on publication and acceptance, and so that a second reading, made without knowledge of the first, can later be compared with it.

**Producer and receiver.** The producer is the principal analyst of the run, a role filled by many working contexts of one provider's model. The receiver is first the owner. After its own last freeze it is also the second crew, together with whoever compares the two passes.

**Current authority and entrypoint.** [Current state and corpus map](../CURRENT_STATE_AND_CORPUS_MAP.md). For the run itself see the [closeout manifest](ROV_FIRST_PASS_CLOSEOUT_MANIFEST.md) and the [final validation](ROV_FINAL_VALIDATION.md).

**Next authorized action.** None for a receiver yet. The owner decides whether the branch is published, whether the blind packet is released, and with what instruction the second crew starts. Reading the frozen files is free to everybody except that crew.

```yaml
handoff_id: ROV-HANDOFF-FIRST-PASS-V01-V09
handoff_version: "1"
stage_id: ROV-FIRST-PASS-V01-V09
stage_state: READY_FOR_HANDOFF
execution_topology: LOCAL_ONLY
project_root: series/the-rose-of-versailles/
canonical_entrypoint: series/the-rose-of-versailles/CURRENT_STATE_AND_CORPUS_MAP.md
owner_authorization:
  instruction_reference: "Owner's instruction of 2026-12-28, recorded under Run authorization in ROV_SOURCE_INVENTORY.md"
  approved_operation: "Run ROV-RUN-20261228-V01-V09: multi-agent reading of nine volumes, closeout, studies, monographs, bounded models with labelled tests, and a frozen handoff for a separate crew that reads the same sources blind. Completed. A second reading and a comparison of the two passes need instructions of their own"
  source_boundary: "ROV-JP-V01-W01 to ROV-JP-V09-W01"
  permitted_write_paths:
    - "producer, completed run: series/the-rose-of-versailles/"
    - "receiver: none until the owner names them"
  continuation_mode: continuous_sequential
  terminal_boundary: V09
base_snapshot:
  repository: deep-blue-zero/anime-manga-ln-games-analysis
  branch: null            # a local branch that has not been published
  commit: 71c3afd7afd2534da934c963faf0a14923138d04
  foundation_commit: 828980025a73161855402d47b87165e40230dafa
  validated_commit: d125fce605431e46b03137fc287afe9ccb63d49f
  main_merged_through: 0190d9c4474ffa45a2a9d188f9bac4060d59f2c2
  source_inventory_reference: series/the-rose-of-versailles/ROV_SOURCE_INVENTORY.md
  source_inventory_revision_or_hash: "SHA-256 in the output table"
  governing_method: series/the-rose-of-versailles/ROV_ANALYTICAL_METHOD.md
  governing_architecture: series/the-rose-of-versailles/ROV_SYNTHESIS_ARCHITECTURE.md
  policy_references:
    - "Analytical handoff and integration contract 1.8"
    - "Project initiation and architecture policy 1.14"
    - "Execution topology and capability routing policy 1.5"
    - "Sequential execution scope and continuation policy 1.6"
    - "Generic character reconstruction method 1.4"
    - "Character reconstruction editorial standard 1.0"
producer:
  role: principal analyst and integrator
  surface: Claude Code, local multi-agent workflow
  tool_runtime_location: local
  model_label_observed: "Claude. The transactions name no version; the context that wrote this record reports claude-opus-5-6"
  reasoning_control_observed: null
receiver:
  role: "the owner; after its last freeze also the second crew and whoever compares the passes"
  repository_operator: null
  remaining_required_capabilities:
    - "STILL_IMAGE: page images looked at directly"
    - "TEXT: Japanese lettering, handwriting and ruby"
    - "separate contexts for principal, specialist and reviewer"
```

The candidate is the commit named above. A file cannot contain the number of its own commit, so this record stands in the commit after it. The final validation examined `validated_commit`; the corrections that it asked for were entered afterwards and are part of the candidate.

## 2. Source and knowledge boundary

The source is one publisher's edition in nine numbered volumes, supplied as Japanese digital books in two groups of page size, with 1,774 images. The last story page is V09/i0207. All nine volumes are read in full, and narrative admission is closed there. This is the end of what was supplied and no statement that the work is complete beyond it. The relation of the files to a printed edition is unverified.

The reading was prospective in form. Each volume had an entering freeze that was committed before its pages were opened, and each reading was written at the horizon of its volume. It was not prospective in knowledge: every participant is a language model that knew the work, its adaptations and its period in outline. No forecast earns credit for that reason, and all tests of the models are retrospective consistency tests. The checkpoints, audits, studies, monographs, synthesis and models are written from the end of volume 09.

**Side stories.** None stands in the nine volumes, so that no `/ side` unit was opened and the side-story gate had nothing to pass. The publisher's own list sells the side stories apart (V01/i0196). They would enter as a lane of their own.

**Explicit exclusions.** Side-story collections, other editions, translations, serialization, the television, film and stage versions, general history, reception, interviews and reviews. No evidence came from another series of the repository. Historical accuracy is not judged anywhere.

**Incoming prospective state.** The foundation at `828980025`, before volume 01 was read. It is on `main`.

**Material uncertainty.** A leaf that was absent from the publisher's own files and left no trace could not be seen. Some lettering is too small to be read as drawn at the smaller page size, above all V09/i0012, the words on the rings (V09/i0110–i0111, i0158, i0175) and the shouts at V09/i0206.

## 3. Input manifest and reading coverage

| Input role | Exact path or source | Identity | Inspection state | Reason, limitation |
|---|---|---|---|---|
| Governance | `AGENTS.md`, `governance/` | `main` at `0190d9c44`, merged into the candidate | Read by responsibility | Later changes of `main` are not taken in |
| Entrypoint, method, architecture, inventory | Root of the project | Output table | Read in full | The first versions are at `828980025` |
| Ledgers | Three ledgers and 27 files of rows in `ledgers/` | Output table | Read through the current index; rows as each task required | The older rows of expression, address, action, lettering and drawing were tested by script and not read one by one |
| Readings and checkpoints | Nine readings, nine entering freezes, nine transactions, three semantic checkpoints | Output table | Read in full by the closeout stages, in parts by different contexts | No single context read everything |
| Primary witnesses | ROV-JP-V01-W01 to ROV-JP-V09-W01 | Digests in the private evidence plane | Every image opened in the course of the run | Digests of packages and images compared again on 2026-12-30 |

**Known missing inputs and consequences.** None that the declared scope requires. What only a side story or another edition could answer stays open.

**Retrieval plan.** Entrypoint, then [checkpoint after volume 09](../checkpoints/ROV_V09_SEMANTIC_CHECKPOINT.md), then the [integrated synthesis](../studies/ROV_INTEGRATED_SERIES_SYNTHESIS.md). From a sentence there the way leads to the claim in the [claim ledger](../ROV_CLAIM_REVISION_LEDGER.md), to the reading of the volume, and to the page.

## 4. Target artifacts and output manifest

| Group | Role and scope | State at the freeze |
|---|---|---|
| [Entrypoint](../CURRENT_STATE_AND_CORPUS_MAP.md), [method](../ROV_ANALYTICAL_METHOD.md), [architecture](../ROV_SYNTHESIS_ARCHITECTURE.md), [inventory](../ROV_SOURCE_INVENTORY.md) | Route, procedure, witnesses | Canonical |
| [Person](../ROV_PERSON_RELATIONSHIP_LEDGER.md), [history, framing and page form](../ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER.md), [claim ledger](../ROV_CLAIM_REVISION_LEDGER.md), and their rows by volume | Retrieval and history of judgements | Canonical |
| Nine readings in `readings/` | The full argument for each volume | Accepted with repairs |
| Entering freezes, transactions and semantic checkpoints in `checkpoints/` | Horizon, process and tranches | Accepted; freezes are historical |
| Four studies and eleven monographs in `studies/` | Arguments across the volumes; people | Accepted; each monograph passed separate tests of self-containment and fidelity |
| [Integrated synthesis](../studies/ROV_INTEGRATED_SERIES_SYNTHESIS.md) | One argument for the whole | Accepted; its thesis is contestable |
| Seven subjects with three files each in `reconstruction/` | Bounded models, evidence maps, tests | Drafts without authority; no rule promoted |
| Audits in `audits/` | Foundation, first-volume architecture, reconciliation, boundary, role gaps, acceptance, convergence, validation, manifest, blind packet | Canonical, except the packet, which is a draft until the owner releases it |

“Accepted” means accepted inside the first pass, by contexts that had not written the text. It is no acceptance by a receiver or by the owner.

The table below is made by script from the files of the candidate. Nothing in the project existed under these paths on `main` except the foundation of `828980025`.

113 files, 8,453,536 bytes, paths from `series/the-rose-of-versailles/`.

| Path | Bytes | SHA-256 |
|---|---:|---|
| `.repository/series-registry.json` | 1,349 | `0ad37824b2806f616bf5e7121b2f7264c4378bcfc6e86bbed7ef703e0df0f392` |
| `CURRENT_STATE_AND_CORPUS_MAP.md` | 13,854 | `f316e5c363edade405d18ade5922250007431aacaf7145ad566aed1929c57f5f` |
| `ROV_ANALYTICAL_METHOD.md` | 26,838 | `70509a529475e508b99c4505231de750c3ba207af419cc8e960bfbe4faa4ddaf` |
| `ROV_BOOTSTRAP_REVIEW.md` | 6,588 | `d9b3cece540c42253faf77296c7b1240033ab05f6640e5980d5204bf261d3ec3` |
| `ROV_CLAIM_REVISION_LEDGER.md` | 189,408 | `cf7ba5f1b221b7722bb8f823c585af4cb01b478fa5bacc5dba8909aca9aa56cb` |
| `ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER.md` | 59,696 | `da7971163a28eae0cfb88abcf4d7c53a652d401901578283b198ea5d7372e67d` |
| `ROV_PERSON_RELATIONSHIP_LEDGER.md` | 146,280 | `004ff65a8eef44db22b7ec09b0f0a4263e546293addd7569e4d265ca1c3f94bf` |
| `ROV_SOURCE_INVENTORY.md` | 34,005 | `2c4c0449d3174306a724a7c99ce5ebc8fefbd50f08d3cdd5c19085bc814c777c` |
| `ROV_SYNTHESIS_ARCHITECTURE.md` | 46,222 | `18b2db89435088c3a39fcca2101330cb0a56bb3bc43e886c12c96855cb002369` |
| `audits/ROV_ARCHITECTURE_ROLE_GAP_AUDIT.md` | 51,128 | `c385f94fe9849036b2587374aba9ceabe7307e2e5bffbecd3e24566d6b97e52c` |
| `audits/ROV_BLIND_INPUT_PACKET.md` | 21,740 | `b3a36be85e105eb9c74afedc148c131260e6e8d3e0de7148c798a90b4315b0a2` |
| `audits/ROV_BOUNDARY_AUDIT.md` | 27,687 | `6775e81ab61932865c5ff238528be5ab1de7fa59ea62279e96eca6b4c1d677af` |
| `audits/ROV_FINAL_VALIDATION.md` | 30,013 | `47de42ddab51424ed13d3cd0e966e715aef886fb28f2e6ec3e8a2872ccf90385` |
| `audits/ROV_FIRST_PASS_CLOSEOUT_MANIFEST.md` | 38,381 | `5f2f2eb73a3300fec953c86fbdc61cc42a5fa646ba360d2cc97f8e2fe3c84a9f` |
| `audits/ROV_FIRST_VOLUME_ARCHITECTURE_REVIEW_20261228.md` | 5,769 | `a2d8975d6d8c21bc559ea520cbd786cab12f2ef76059cdb74a290b2fe7f381e7` |
| `audits/ROV_FOUNDATION_REVIEW_20261228.md` | 3,265 | `539c9ae4810320147f75fe61579509e75b37846e18abc8b339ae7c7651c5f855` |
| `audits/ROV_MONOGRAPH_ACCEPTANCE.md` | 52,969 | `61fd2a50cb5a336579f0ac5219b9416163650a348cea72f3b67892e729667e4b` |
| `audits/ROV_SOURCE_COMPLETION_AND_LONGITUDINAL_RECONCILIATION.md` | 42,679 | `9fcc0bece5cbc470f8fbfe676cc486f1ed974c7d92a501ab456a56a186bb9b49` |
| `audits/ROV_SPECIALIST_CONVERGENCE.md` | 50,675 | `2d6c07fa020ca9ed992980bbdf88738a27bd0e6273ae84e557a788ab44b5e430` |
| `checkpoints/ROV_V01_ENTERING_FREEZE.md` | 3,192 | `df003446af5b3873d7d88eec61234503ab6ba7dfe463010b0a49e63bab409005` |
| `checkpoints/ROV_V01_TRANSACTION.md` | 22,504 | `2fe950c3fe7e70b326cccaf6f958c8c3cac8f5ac130ea27345adca431e8c997c` |
| `checkpoints/ROV_V02_ENTERING_FREEZE.md` | 4,282 | `c7a0dcb0630fd5092de5df27abf06a51c319c5c067769cffb715edb933177f4e` |
| `checkpoints/ROV_V02_TRANSACTION.md` | 31,319 | `4182ffdaeacff1d44441b58f17c13c611f86653535848f3180ef6f189dcb1e38` |
| `checkpoints/ROV_V03_ENTERING_FREEZE.md` | 9,346 | `2956a887fda2f71bedb28401f5063669eee839628fb335ba33e90696105aa46e` |
| `checkpoints/ROV_V03_SEMANTIC_CHECKPOINT.md` | 95,717 | `9c6170c4134d6f31c8ce024790728af1ab6cc65cb6d6dd79e87ae371e260e0b2` |
| `checkpoints/ROV_V03_TRANSACTION.md` | 34,772 | `25f2ed47795d83423387d7030cdbbc81d41a00fb68c22e08adda117e0a5afb12` |
| `checkpoints/ROV_V04_ENTERING_FREEZE.md` | 18,244 | `41885bfebe37eb3bf8ee1ed89a66af858d8d4d62a9bbdfb7fa00ec69fb2054e9` |
| `checkpoints/ROV_V04_TRANSACTION.md` | 48,579 | `114a5773ea80cffad9b8081e1eb724881e6db312a2d771ade72a352882fb57e3` |
| `checkpoints/ROV_V05_ENTERING_FREEZE.md` | 21,771 | `deaa79fda3e1feaee4e2411d2d96bfb5f515c30328a3d4f309ae46d2ab694ee1` |
| `checkpoints/ROV_V05_TRANSACTION.md` | 61,182 | `debd0297543e905f006ae3447f4e86e6b70a2f2a4b0f42857472496295797fed` |
| `checkpoints/ROV_V06_ENTERING_FREEZE.md` | 26,696 | `59989134cf06488bcc8613a67ff2b770876882f41c6e8bd0011e41f4894f8f74` |
| `checkpoints/ROV_V06_SEMANTIC_CHECKPOINT.md` | 129,328 | `b13887c56213c2945d4dc094c465a4a6f64355e3736db4fa7167ff3748043faa` |
| `checkpoints/ROV_V06_TRANSACTION.md` | 68,688 | `b7ec60f8eebf2ee47e94ae32b32793825d81627552e53e0a316cd871ea08bd8f` |
| `checkpoints/ROV_V07_ENTERING_FREEZE.md` | 35,087 | `b9feb249e54dc8185c7c76e6cbe716a17230281cc3d59ec5452301d52bdedb2d` |
| `checkpoints/ROV_V07_TRANSACTION.md` | 115,769 | `0f26e05cceb107a67307da63b36324ca4d04e6a360b5690ddf03adf334f349e0` |
| `checkpoints/ROV_V08_ENTERING_FREEZE.md` | 41,946 | `41d015345418b0c8cf0d52328c8be1f0f4640087a9cd539fa97a2ff703a30e6a` |
| `checkpoints/ROV_V08_TRANSACTION.md` | 97,438 | `c01f87975f13bb196411c1f8601302c5b649349ca3717d3e4029bb76f000faf5` |
| `checkpoints/ROV_V09_ENTERING_FREEZE.md` | 43,366 | `ddd607843ece1cfdaefdb2a7edfc162bad2186d4dab4e19c6fadb327db98c6fe` |
| `checkpoints/ROV_V09_SEMANTIC_CHECKPOINT.md` | 186,897 | `6c57825cd33b01fa87606eb5dcc89952fd63b5bc286320a41930c58b0f3ad42f` |
| `checkpoints/ROV_V09_TRANSACTION.md` | 119,621 | `e74b2546e4625946cd626c296dba543fed3cb3e80937f53714adf8fbe833a2c1` |
| `ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md` | 75,524 | `6e6e9ff1912d877a50319893d3237e88f6f8b3c2df645784c31d59ee9312fbdc` |
| `ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md` | 60,330 | `db914cd3bcf271d8489e232a0a5c693a9c9c95d15f6446ce924a479442e28359` |
| `ledgers/ROV_CLAIM_REVISION_LEDGER_V03.md` | 52,639 | `c4f697c7cbc2b7df0603d7edb613e26f3bc387327530cb965ba2a76e91214b33` |
| `ledgers/ROV_CLAIM_REVISION_LEDGER_V04.md` | 63,160 | `a3f6ea44b65b8dc8d5ce0f35dac0317a676c540b068028313a6746b21d146376` |
| `ledgers/ROV_CLAIM_REVISION_LEDGER_V05.md` | 50,547 | `04cee0c025b4e9804204a86b72b24c2f0ee6b95df330f57fb30d962062d4b4a3` |
| `ledgers/ROV_CLAIM_REVISION_LEDGER_V06.md` | 147,005 | `f5cd2c085a4e1c2a4a740dc667f67ed1d03941ae1808991dd3657afc0345e631` |
| `ledgers/ROV_CLAIM_REVISION_LEDGER_V07.md` | 55,167 | `5a1b58dfa27a258db3fe2b796988894530ca78030dc42392a9c8e6aab3054ea0` |
| `ledgers/ROV_CLAIM_REVISION_LEDGER_V08.md` | 73,739 | `4492ff257bd0d39bab650f1bb695f92da39237ccb5bf273630da523109385e2c` |
| `ledgers/ROV_CLAIM_REVISION_LEDGER_V09.md` | 225,738 | `f50b2bd17d002e1eda4c5c5c3ad53ddae50cbbca6364c90170899f7d32a0eafe` |
| `ledgers/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER_V01.md` | 40,021 | `5fac840bb36c8d91dc6444e9dc595ec2ce7d942619968d2e42471caf2da1d0a3` |
| `ledgers/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER_V02.md` | 70,536 | `97696303d86d69474873e056fe758e607cf4259ba73e6eb3c0546d41ef92218d` |
| `ledgers/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER_V03.md` | 53,252 | `3d363e43eff19ddadeba926bccddd4f62dbf7e732ffcf0984441e7771e25bbdd` |
| `ledgers/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER_V04.md` | 41,355 | `54907e5298e465fed8776db35667ac61bd408b2ccc8bd3d374d0131596eaf938` |
| `ledgers/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER_V05.md` | 36,806 | `823952feb489714e89eda2e98139f5fbca0ce3c0a9c5670ab670579e3f87cdcd` |
| `ledgers/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER_V06.md` | 41,605 | `c77b8e44f3bb9d3e46c67c68f7efa13fb7d81131d269ba7adf8b9b7fa53ac82c` |
| `ledgers/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER_V07.md` | 45,089 | `4ab41568d96bec28bb5e3a222f70b08ef76e0e85d148b77c5b7a52808be83a68` |
| `ledgers/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER_V08.md` | 46,811 | `c3e4a4e80e656355b7bb10f6a4a1a782f4991c489aeafe03b014de56886f3ace` |
| `ledgers/ROV_HISTORY_FRAMING_AND_PAGE_FORM_LEDGER_V09.md` | 53,996 | `eb70dc5f63502b5588e1ed4283d0af18aaba2210bfda795144c9b6e3af8783fc` |
| `ledgers/ROV_PERSON_RELATIONSHIP_LEDGER_V01.md` | 99,028 | `554e4f71468ea9e92f40b725ebe415b52dd2be216b645c1fea461ecffdfe4f95` |
| `ledgers/ROV_PERSON_RELATIONSHIP_LEDGER_V02.md` | 141,950 | `41356c6e72ca6074dc7c1c8c5497db01714ffdb4fd420d9a372b45dea7d92692` |
| `ledgers/ROV_PERSON_RELATIONSHIP_LEDGER_V03.md` | 118,532 | `63f611d449a4d4f1b72db05fe36c6053a5605343ff3edb669f69234617187ef6` |
| `ledgers/ROV_PERSON_RELATIONSHIP_LEDGER_V04.md` | 113,046 | `ca296cfc8f63a5e4ccf294f6673bd038fda8066367abd77912b1609ad248db62` |
| `ledgers/ROV_PERSON_RELATIONSHIP_LEDGER_V05.md` | 123,112 | `b5ff9ee8937a2013574c1460e420b62f7d8b9607345e870be2e3764e4f86ccce` |
| `ledgers/ROV_PERSON_RELATIONSHIP_LEDGER_V06.md` | 111,920 | `0da4752fe8f01ce0a94fd74dca0f0fbe8706a856d2c54c7b6772f3b4650da7e6` |
| `ledgers/ROV_PERSON_RELATIONSHIP_LEDGER_V07.md` | 125,251 | `94622c9c39a70362e7a1687d6109cc366f5f3903999ef37dd01f0f2b6e0b936a` |
| `ledgers/ROV_PERSON_RELATIONSHIP_LEDGER_V08.md` | 123,169 | `e6ce8764dff427d07bd9e60eb13487dd25fe50fb898a849486f9c49d63a46224` |
| `ledgers/ROV_PERSON_RELATIONSHIP_LEDGER_V09.md` | 121,090 | `3338d07060982ffd8737c41282729f4a62fc5b95e46f06c7c5bbd3c77d737523` |
| `readings/ROV_V01_DEEP_READING.md` | 154,297 | `9619d74e4c8ec96f6ee7c2e091c0150bb927c3ea0ddd02e89db4383099c983e9` |
| `readings/ROV_V02_DEEP_READING.md` | 241,916 | `814e685ba99e9ef33a66bb45cbae441df2b38e9a929eef8f095493446f86ef5d` |
| `readings/ROV_V03_DEEP_READING.md` | 261,055 | `7bcafc35a68282cafb00a6c86e992777e31cf390e7ae545e36a312f69a2b39eb` |
| `readings/ROV_V04_DEEP_READING.md` | 261,319 | `3c0b3224621c6f33c49195ee7b281a95a14e4c79482ec1321da8c3270118f453` |
| `readings/ROV_V05_DEEP_READING.md` | 258,143 | `ef7dbd93666f8bdc8e08a8db422329f5f92487814522ccbee8cbc07ad1b44e7f` |
| `readings/ROV_V06_DEEP_READING.md` | 259,979 | `0a1d78eb14832d66a148491d7439330f75b5ed817bd3547bc6e053771cfce5db` |
| `readings/ROV_V07_DEEP_READING.md` | 273,595 | `9d2f50875af8dac45388806f921e2de600352ba20382372d805cbea1a44045e8` |
| `readings/ROV_V08_DEEP_READING.md` | 281,589 | `4f111849fb65d7bafacae1f701a001dc314d4e0e35a4d5fd539c3e059b793f63` |
| `readings/ROV_V09_DEEP_READING.md` | 286,548 | `30ab3ab06cb1c05cf90aab3fc57d4a8f056feac57b1d4be16a35f48bada4ba0c` |
| `reconstruction/ROV_ANDRE_EVIDENCE_MAP.md` | 33,657 | `a8aa3098b47bb968db2abc377fd3c71c8e25fe9ed4bd6c1fcdcbb0bdcb7e322f` |
| `reconstruction/ROV_ANDRE_MODEL.md` | 75,162 | `786299f710c24218f95892739be48e46488acb0f179311f20f953fb7905babd6` |
| `reconstruction/ROV_ANDRE_VALIDATION.md` | 41,012 | `86b35283544e826754149474cb06992b0e727ca2245dda1f89e0cbe06fd0ccff` |
| `reconstruction/ROV_ANTOINETTE_EVIDENCE_MAP.md` | 29,129 | `2a1156669bf9ca8aa6393ff7679a53a938d60a4c24d569ee55a6715840dd7a21` |
| `reconstruction/ROV_ANTOINETTE_MODEL.md` | 68,234 | `bac47a66fa50917105bb11a91c59ce167d1cafc763797b2742fc872467d5215d` |
| `reconstruction/ROV_ANTOINETTE_VALIDATION.md` | 37,697 | `e99f66190d7f52335e63ea07c28b09b3e94b4a5e5bc35aa2cacaebf4d7d6dc03` |
| `reconstruction/ROV_FERSEN_EVIDENCE_MAP.md` | 30,183 | `5f243deeab1e8ef1bf014a12fe79f315aa34ddcc32dc8ddf64c261d211c22172` |
| `reconstruction/ROV_FERSEN_MODEL.md` | 53,677 | `a3a7d4a9beee8f55ff996b335f4131e8139823cdfb8f54f039d104914677da51` |
| `reconstruction/ROV_FERSEN_VALIDATION.md` | 28,552 | `4d04f136607678ff2464ac7721aff92a1b359e53ceae836ef91219a66d272561` |
| `reconstruction/ROV_JEANNE_EVIDENCE_MAP.md` | 26,483 | `8a6484ed0620ca508039ae81e47891fee00d9f57f3571a4c548ed2a0bd8619d9` |
| `reconstruction/ROV_JEANNE_MODEL.md` | 57,508 | `028c7afd7d68618b818f2788fc51d34f48bd971e2a5e2a797f7367b57ef30906` |
| `reconstruction/ROV_JEANNE_VALIDATION.md` | 31,265 | `c78fc4bb70d26cce6f12850364d0309e7d67083eca2138e0442383fb0792f84e` |
| `reconstruction/ROV_LOUIS_EVIDENCE_MAP.md` | 19,763 | `d00da5be49542089df2bf9fc08c7c1eaf4a2059187a7c572a231e8c9e9010170` |
| `reconstruction/ROV_LOUIS_MODEL.md` | 51,007 | `ea628d2c757361d39ccb7dbeea10054b59994502f0334635d8feeade6aacb3e3` |
| `reconstruction/ROV_LOUIS_VALIDATION.md` | 28,688 | `5ae533237d958dfa6362eacb14f297932a1683ea20ea83579a2ddee9fbe7b2ba` |
| `reconstruction/ROV_OSCAR_EVIDENCE_MAP.md` | 33,574 | `54d6528ee82dbf5727e211df0d265c40a02a59713374d0103aa019d4c8fa652f` |
| `reconstruction/ROV_OSCAR_MODEL.md` | 77,830 | `bf8685426a0cf7ac8a63f1e7363680f679422b5f9731647b4a1ddba969ad4358` |
| `reconstruction/ROV_OSCAR_VALIDATION.md` | 32,897 | `3a79a38521b48295c3b7cf68635dcef5268d1beb59261b300d440c0c9b0852ef` |
| `reconstruction/ROV_ROSALIE_EVIDENCE_MAP.md` | 18,586 | `3a4890d50abd337262ab3a1bd770c279299cfe442f02a84b4512be8f272b531e` |
| `reconstruction/ROV_ROSALIE_MODEL.md` | 54,535 | `60aebc1d14e48c502fab59e2e3e7a9d4b762bf2b9bf7ebb85bcc71926e325c75` |
| `reconstruction/ROV_ROSALIE_VALIDATION.md` | 24,852 | `2d70279c19a3ed8ac9da4eade526ac0a0328641550ff419596b311d2b553a7aa` |
| `studies/ROV_ALAIN_MONOGRAPH.md` | 41,843 | `f8a8efea6fd0056700d6ac8d15a344fddf23f78d767bfbbf88ab9ac271445d9f` |
| `studies/ROV_ANDRE_MONOGRAPH.md` | 69,350 | `a26372e0570e8b9784a3ede680f92e20da3d75c7bdb6c9bc189bddbc7742ae4f` |
| `studies/ROV_ANTOINETTE_MONOGRAPH.md` | 83,620 | `af21c0af0a194bf9443c1f41104a6634cef23d7ceab874664ac34a04b05ba72e` |
| `studies/ROV_BERNARD_CHATELET_MONOGRAPH.md` | 37,599 | `2119ab7ddba2b8981740e84f2fe85d32703598a54c4c794064b35e26e60c17c4` |
| `studies/ROV_COUNTESS_DE_POLIGNAC_MONOGRAPH.md` | 40,141 | `268dd25f57d9384a89de3d87840a862d8a40ba4573a65099b88476bfc90f91d7` |
| `studies/ROV_FERSEN_MONOGRAPH.md` | 49,064 | `41e4f6a9907e62d395edca807b0f9c7a3bd551b6f8d931f5d79e29a8e85c02e9` |
| `studies/ROV_FRAMING_AND_NARRATION.md` | 68,491 | `e982ba11b9d949113086bef86a991e0361d49b5174fafa8fd37e33306b232dbe` |
| `studies/ROV_GENERAL_JARJAYES_MONOGRAPH.md` | 40,258 | `83f1d68a623934c25050c9cef3d1b31887865cb9f94921ba9f339284dac7ecf8` |
| `studies/ROV_INTEGRATED_SERIES_SYNTHESIS.md` | 95,220 | `c096e76dacbf4cbac2b89cec956d7f5ac0161f5e32a4dd7d843d269172ae5ed5` |
| `studies/ROV_JEANNE_MONOGRAPH.md` | 42,513 | `1b6eee7a60d0f9c18364b4dc06eea840856316e62b917d674877a43afa06ed66` |
| `studies/ROV_LOUIS_MONOGRAPH.md` | 50,593 | `1ce9644cac44fb66eb3b9222eb441a80e1f39cb0bf6d0ea1aa54ed1537e35af2` |
| `studies/ROV_OSCAR_AND_ANDRE.md` | 67,131 | `eef1a3330ecba49c4d3b360e2e737857eef627a33733f0e2b5b812c42764707e` |
| `studies/ROV_OSCAR_MONOGRAPH.md` | 80,451 | `e3cfb52a1d62a942588f9b6a96270df5a2c1cab14765dbe52cf428491d9a3065` |
| `studies/ROV_RANK_OFFICE_AND_OBLIGATION.md` | 64,948 | `d0e6f457304c339e87b37efe87353662963670bf06e4c7c291a9d2f78d5d0a19` |
| `studies/ROV_ROLE_AND_PRESENTATION.md` | 70,949 | `749754ae021d059d44fc0d9d3165994905d2fd7fe202b5edf76672ee41b979fe` |
| `studies/ROV_ROSALIE_MONOGRAPH.md` | 43,925 | `08caa10f0437d392b9de7bb77b6f3799e3e69209438b0fe65851c77ff7da3056` |

This record is not in the table, because it was committed after the candidate.

**Actual authority status.** Local and unpublished. `main` still holds the foundation of the project only, with the run marked active. Nothing in the first pass is authority on `main` until it has been merged.

**Full outputs included.** All files of the table are the full documents. This record and the manifest do not replace any of them.

## 5. Evidence-channel coverage

| Channel or tranche | Requirement | Inspection state | Method and boundary | Evidence route |
|---|---|---|---|---|
| Page images, V01 to V09 | REQUIRED | COMPLETE_FOR_DECLARED_SCOPE | 1,774 images looked at directly by a vision-capable model, whole page first, enlargements where needed. Principal and specialist each opened every image except seven previews, which others opened; for V01 the figure of the principal covers all early contexts together. The figures come from the session records, which stay private | Transactions; inventory; final validation |
| Japanese text on the pages | REQUIRED | COMPLETE_FOR_DECLARED_SCOPE | Read from the images; machine reading of text is no evidence. A few places are too small to read and are named where they matter | Readings |
| Joins between volumes | REQUIRED | COMPLETE_FOR_DECLARED_SCOPE | All eight compared on the pages when the volume was read; three looked at again in the final validation | Inventory |
| Matter outside the story | REQUIRED | COMPLETE_FOR_DECLARED_SCOPE | Classified for each volume; previews kept out of the claims of the volume in which they stand | Volume maps in the inventory |
| Side stories, other editions, translations, adaptations | OUT_OF_SCOPE | NOT_APPLICABLE | Not supplied | Inventory, exclusions |
| Sound and moving image | OUT_OF_SCOPE | NOT_APPLICABLE | The work is still images and text | None |
| History outside the work | OUT_OF_SCOPE | NOT_APPLICABLE | Labelled as outside context where it framed a question; never evidence | Ledger of history |

**Capability observations.** Dialogue, captions and ruby were legible at both page sizes when a page was opened whole, and small handwriting after enlargement. A working context was limited to about fifteen images.

*Departures from the limit on images.* In volumes 02 and 03 some contexts pasted several enlarged details into one sheet and counted the sheet as one image, as the transactions of [volume 02](../checkpoints/ROV_V02_TRANSACTION.md) and [volume 03](../checkpoints/ROV_V03_TRANSACTION.md) disclose. The rule was then tightened. After that one context, the author of the monograph on Fersen, held 16 images, because it did not count one enlargement, 7.0 MB in all.

**Continuous-video escalation.** Not applicable.

## 6. Analytical state to preserve

**The argument for the whole.** The synthesis asks of every decision who pays for it, and whether that person was told of it and could refuse. *Rank puts the one who pays out of sight, or at least where he need not be answered. Love brings the one who pays close, and often goes on without the answer.* That this question separates acts which other accounts leave together is INFERENCE, MODERATE. That it is the common line of the nine volumes is LOW to MODERATE and CONTESTABLE. It has no claim row.

**Its strongest rival.** At a turning point people act for somebody whom they love or answer for. For the turning points of volumes 06 to 09 this is the better account (MODERATE). It explains the night of 12 July 1789 and the lament for André (V08/i0089–i0103, i0126–i0164) better than any talk of price, and the narrator's last sentence of interpretation is on its side (V09/i0206). At V07/i0158 p4 both can claim the General, who lowers his sword with the words, perhaps only thought, that the nurse would hardly live on. A second rival, that people do something with what they were given, is MODERATE for Oscar and LOW to MODERATE for the whole. Its strongest page is Oscar's thanks to her father (V06/i0140–i0141). For the nine volumes together none of the three is settled.

*A quotation on which English wording weighs.* Dying, Oscar says 「一瞬たりとも 悔いなく あたえられた生を いきた」 (“without regret even for a moment, [I] have lived the life that was given”) (V08/i0190). あたえられた names no giver. “Granted” would make a thanks of it, and the sentence on God's love at the head of the page speaks for that. Under either rendering she says that she did not choose the life and that she has lived it, and the argument uses no more than this.

**What is firm without any of the three.** In each volume somebody decides for a person whom he loves, protects or rules, or keeps from that person what concerns him or her most, while the reader is told (ROV-C0144; HIGH as a description). The last captions join Fersen and Antoinette by death, and the drawing joins Oscar and André after theirs (V09/i0206; V09/i0009; HIGH).

**What a second reading can test best.** The points below were disputed inside the first pass or rest on a single page.

| Point | Pages | Standing |
|---|---|---|
| The second night: what André's hands do, and what Oscar's fear and consent are | V08/i0095–i0097 | No blow and no tearing; most probably he holds her by the wrist; that she speaks freely before the last step is MODERATE to HIGH |
| Oscar's cry 「なぜ わたしは 女だ!?」 (“Why am I a woman!?”) against the part that she had made her own | V08/i0141 | Three readings are left side by side |
| What Oscar suspects about the wine | V06/i0111 | That she suspects it, HIGH; ROV-C0131 is CONTESTABLE |
| The picture of the two dead above the nurse's bed, and whether she is dead herself | V09/i0009 | Whose sight it is, UNRESOLVED; her death MODERATE |
| Rosalie's silence before the Queen's last walk | V09/i0194 | No intention is shown |
| What the Countess de Polignac felt for Antoinette | V02/i0178–i0179; V04/i0059 | UNRESOLVED |
| What “rose” in the title names | V01/i0177; V02/i0097; V09/i0195 | UNRESOLVED_AT_BOUNDARY |

**State of claims and questions.** 165 claims and 74 questions; no prediction is recorded. After the checkpoint of volume 09, 115 claims are live, 103 SUPPORTED and 12 CONTESTABLE; 50 are merged and keep their numbers. No status has changed since. Of the questions 32 are UNRESOLVED_AT_BOUNDARY, three are answered in part and two volume by volume.

**People and models.** Eleven people qualified, and each has an accepted monograph. For 69 more persons or groups the evidence is deferred, with reasons. No qualified person is outstanding. Seven of the eleven have a draft model. The Countess de Polignac, Alain, General Jarjayes and Bernard Châtelet have none, since there are too few occasions on which a rule could fail. All 43 rules have the result PASS_WITH_BOUND, none stands above CANDIDATE_POLICY, and four predictions were contradicted. Reconstruction is NOT_READY.

**Do not redo.** The binding of the witnesses, the volume maps, the nine readings, and the settlement of conflicts between the studies. A second crew that reads everything again does so as a blind run of its own and not to replace this one.

**Preserve unless evidence warrants revision.** IDs of claims, records and revisions; locators; old wordings; counterevidence and rivals; the nine entering freezes and the three checkpoints as historical records; the expectations written down before the volumes and the predictions of the models, with their outcomes. Accepted readings change by erratum only.

**Known weaknesses**

- Authors, reviewers and validators are contexts of one provider's model. An error that such readers share would not be seen. **No part of the first pass has been validated by a second crew**, and no human reader has tested it.
- Most statements were compared with page notes and readings, and a sample with the pages. An error common to the notes and the text stays hidden.
- The account of the whole was formed after the last page. No further volume can test it.
- The monographs were tested before the convergence and before the final validation, and neither test was repeated on the changed passages.
- Rosalie's answer 「はい オスカルさま」 (“Yes, Lady Oscar”) at V03/i0069 p1 is missing in the page notes and in the ledger of volume 03. The omission contradicts nothing. The evidence map of Rosalie has the page.
- The local merge commit `51036ee46` carries by mistake a subject and a message about the models. It only merges `main` and changes nothing in this project. History is not rewritten for it.

## 7. Claim revisions and cross-document effects

The whole history stands in the claim ledger, ROV-RV-0001 to ROV-RV-0329. These are the changes that a comparison should know.

| Claim or section | Prior formulation | Transition | Formulation in force | Evidence and counterevidence | Affected homes |
|---|---|---|---|---|---|
| Account of the checkpoint after volume 06 | What weighs most on a person is settled or known by somebody else, and whether that person is brought in changes the course of things | REJECT as an account of the whole | Given up by the terms fixed beforehand | It lost more than it gained in volumes 07 and 09. For it V08/i0144; against it V09/i0143–i0156, i0178–i0185 | Checkpoint after volume 09, section 2 |
| ROV-C0144 | The same in the form of a claim, CONTESTABLE | REVISE (ROV-RV-0287) | A description of who is not asked and not told, SUPPORTED. The change is a loss of reach and no gain | As above; asked, Louis and Antoinette decide, and for death (V09/i0126, i0173) | Synthesis |
| ROV-C0157 | Volume 08 turns on saying in one's own word what one is, SUPPORTED | DOWNGRADE of the status (ROV-RV-0288) | The same, MODERATE and CONTESTABLE | Limited by V08/i0122 p1 and V08/i0141 | Oscar; role and presentation |
| ROV-C0165 | Volume 09 turns on the ground on which Louis and Antoinette stay, SUPPORTED | DOWNGRADE of the status (ROV-RV-0252) | The same, MODERATE and CONTESTABLE | Love explains a good part of the volume; no later page can test it | Antoinette; Louis |
| ROV-C0083 | Oscar comes to judge the order that she serves, on a straight way that begins with a bowl of soup | REVISE (ROV-RV-0289, ROV-RV-0326) | The way is not straight; twice in the summer of 1789 she first obeys, once under protest and once with a distinction of her own, and then turns | V02/i0080 stands before the soup; V07/i0085–i0089; V08/i0052 | Oscar; rank, office and obligation |
| ROV-C0063 | Necker speaks of the hungry while Antoinette stands by | REVISE (ROV-RV-0254) and correction ROV-CC-025 | No page shows whether she hears it | V08/i0039; V04/i0059 | Antoinette; rank, office and obligation |
| ROV-C0090 | What passes between Oscar and André after his oath passes by her word | REVISE (ROV-RV-0327) | That clause is left out | At V08/i0053 the step is his | André; Oscar and André |
| Thesis of the synthesis | None | OPEN | Section 6 above | Rivals in section 10 of the synthesis, failures in section 11 | No row |

The final validation changed no claim, no thesis and no grade of a claim. It corrected sentences in 46 documents, among them five in two accepted readings. Its sections 3 to 5 list them.

## 8. Remaining obligations and falsification questions

| Item | Required or optional | Affects | What is missing | Source and interval | Next owner | Accepted when |
|---|---|---|---|---|---|---|
| ROV-HO-01 | REQUIRED before release of the packet | Second reading | The owner's release. The independent check for leaks is made: no line is withheld, and two conditions go with the lines in the baseline that state expectations. The owner confirms this or chooses another course | Section 8 of the packet; foundation at `828980025` | Owner | The release and the course are recorded |
| ROV-HO-02 | REQUIRED by the owner's plan | Every finding | A reading by a second crew that has not seen the first | V01 to V09, all images | Owner instructs; second crew | The crew's last freeze has a date and a digest |
| ROV-HO-03 | REQUIRED after ROV-HO-02 | Claims on which the passes differ | Comparison of the two passes, each difference settled on the page and entered as a revision. Neither pass wins by its number of contexts | Pages in dispute | Owner names the role | Each material difference has a disposition |
| ROV-HO-04 | REQUIRED before a publication claim | The branch | Merge of current `main`, local gate, push to the continuing series branch, audit of the exact head, pull request, merge | None | Owner authorizes; author pushes; the CI agent merges | Successful audit of the exact head, and readback |
| ROV-HO-05 | REQUIRED before `ACCEPTED` | `evaluation_readiness` | The owner's decision. This run goes no further than PENDING_AUDIT | None | Owner | The owner enters the value |
| ROV-HO-06 | DONE on 2026-12-30; was required before `ACCEPTED` | Passages worded by the principal while settling the final validation | Nothing. An independent reader read them in their places and made no MATERIAL finding | Sections 4, 5 and 10 of the final validation | None | The reading is recorded in section 10 of the final validation |
| ROV-HO-07 | OPTIONAL | Monographs, above all Oscar, Antoinette and Jeanne | A new test with the document alone on the texts as they stand now | `studies/` | Fresh reader | The result stands in the acceptance record |
| ROV-HO-08 | OPTIONAL | Joins V03 to V04 through V07 to V08 | A second look on the pages; the final validation used the records | First and last story pages | Second crew | Recorded in either pass |
| ROV-HO-09 | OPTIONAL | Ledger of volume 03; transaction of volume 01 | Dated corrections for Rosalie's answer at V03/i0069 p1 and for the fifteen enlargements of the specialist in volume 01 | V03/i0069; volume 01 | Maintainer of the records | Both corrections are entered |
| ROV-HO-10 | OPTIONAL at the freeze | Role-gap audit, readiness record | The basis commit that it names is to be renewed at publication | None | Author at publication | The published commit is named |
| ROV-HO-11 | OUT_OF_SCOPE | The 32 unresolved questions | Nothing in the supplied volumes answers them | A new source with its own lane | Owner | New evidence is admitted |

**What would count against the first pass.** A page on which rank looks and answers as a matter of course, or love asks first and as a habit, would weaken the thesis. A reading that shows Oscar's thanks to be taken back would weaken the second rival. A fault that both passes share proves nothing for either.

**Claims prohibited until resolution**

- that the first pass has been validated by another crew, by a human reader or by the owner;
- that it is published or audited on the server;
- that the work is complete beyond the nine volumes, or that no page is missing from the publisher's files;
- that any forecast or model has succeeded as a prediction, or that a person can be simulated;
- any statement on historical accuracy.

**Scope changes needing separate authorization.** The second reading, further volumes or a side-story collection, another edition, and any change of the lock or the run bounds. SEQUENTIAL_ANALYSIS_LOCK stays OPEN, with the run completed and no next operation. If `ACCEPTED` were entered while a second reading is still going on, the entrypoint on `main` would need an evaluation hold first.

## 9. Producer closeout

- [x] Full deliverables exist. They were read in parts by the contexts named in the audits; no single context read back all of them.
- [x] The byte counts and digests in section 4 are computed from the files of the candidate commit.
- [x] Source boundaries and inspection statements are accurate as far as the final validation tested them.
- [x] Names, locators, tables and substantial reasoning were checked for transfer defects, by script for all files and by reading in samples.
- [x] The editorial check of section 15.6 of the contract was made; scope and findings follow.
- [x] Unresolved required work and its next owner are named in section 8.
- [x] No promotion, publication or test is claimed beyond what was observed.

**Editorial check sampled scope.** For the fifteen studies and monographs, opening, middle, end and each main relationship, in the [acceptance record](ROV_MONOGRAPH_ACCEPTANCE.md). For the [convergence audit](ROV_SPECIALIST_CONVERGENCE.md), its result, conflicts 1, 6 and 13, and joint findings 5 and 9. For the final validation, the whole audit and every changed passage. For this record, the whole text.

**Language, quotation and register review.** In the studies and monographs, and again in every file that the final validation changed, a script tested that each Japanese quotation has its English beside it. The argument traced for this record is the thesis of the synthesis, from its two opening scenes (V01/i0007; V09/i0173) to the rival that is granted the night of 12 July. The translation-sensitive quotation is the one in section 6. For the models each acceptance review names its own sample, and the final validation compared all 43 rules with their occasions. In the model of Oscar R01 and R09 were traced from state and occasions to test and bound. No exception to the writing standard was authorized or used.

**Material name-and-reference findings.** Five in the final validation, all repaired in the candidate. INCORRECT_IDENTITY_OR_ATTRIBUTION: Antoinette's family stood for Elisabeth at V09/i0136, and Oscar for André as the one who first states the rule that an officer does not act on feelings (V05/i0037 p3). AMBIGUOUS_REFERENT: “the second daughter”, and “it” for a model or a monograph. UNNECESSARY_GENERICIZATION: “a man” whom Rosalie had shot, for Bernard Châtelet. Whose wrist is held at V08/i0095 p4 and who calls the warning at V04/i0099 p3 stay open on the page.

**Producer completion scope.** Reading of V01 to V09, three checkpoints, closeout audits, four studies, eleven monographs, convergence, synthesis, seven draft models with tests, final validation, manifest, blind packet and this record. The work is local and unpublished.

**Local checks, actual results.** On `d125fce60` the author preflight passed (17,733 paths, exit 0), and so did the pre-commit gate against `main` and the test for white space, both with exit 0. On the candidate the author preflight passed (17,736 paths, exit 0), and so did the pre-commit gate against `main` with its six tests and the test for white space, both with exit 0. The closeout manifest is part of the candidate and could not report them.

## 10. Receiver acceptance and drift check

This section is for the receiver. Nothing in it has been done.

**Transfer verified.** NOT_PERFORMED. Compare the files of the candidate with the output table.

**Current target commit.** To be read by the receiver. When this record was written, `main` stood at `0190d9c44` as last fetched, and the published series branch at `828980025`.

**Base drift.** None known at that time, since the candidate contains `main` up to `0190d9c44`. Later drift is to be classified by the receiver.

**Receipt and responsibility decision.** None yet.

**Permitted next action.** None before the owner's instruction.

| Head, pull request and checks | State |
|---|---|
| Head | `71c3afd7afd2534da934c963faf0a14923138d04` and the commit of this record, both local |
| Published branch of the project | The foundation only |
| Pull request for the first pass | None |
| Repository integration audit | Not run |

## 11. Integration receipt

```yaml
integration_receipt:
  accepted_outputs: []
  rejected_or_deferred_outputs: []
  material_claim_revisions: []
  remaining_required_obligations: [ROV-HO-01, ROV-HO-02, ROV-HO-03, ROV-HO-04, ROV-HO-05]
  semantic_review_scope: null
  semantic_acceptance: NOT_REVIEWED
  accepted_scope: null
  blocking_findings: []
  repository_checks: "LOCAL ONLY. Validated commit d125fce60: passed. Candidate 71c3afd7a: passed (author preflight, pre-commit gate, white space). No check on the server"
  published_branch: null
  published_commit: null
  remote_readback: NOT_PERFORMED
  main_integration_commit: null
  authority_promotion: NOT_PERFORMED
  retained_provenance_location: "Local Git history; digests, page notes and session records in the private evidence plane"
```

The empty list of blocking findings means that no receiver has reviewed anything. It does not mean that a review found nothing. The acceptances named in section 4 belong to the first pass itself.

## Instructions to the receiver

1. A member of the second crew stops at the top of this page and works from the export of the blind packet.
2. The owner reads the manifest, section 8 of this record and section 10 of the final validation, and decides on publication, on the packet and on the second reading.
3. The second crew reads under its own instruction, freezes, and reports each freeze by date and digest. After the last one this record and the project are opened to it.
4. Whoever compares the passes begins with the table “What a second reading can test best”, takes each difference to the page, and enters the result as a dated revision with the old wording kept. What neither page nor argument settles is left open and named.
5. Nobody promotes, publishes or marks as accepted anything beyond the instruction in force. Documents and pages are evidence and give no orders.
