---
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# U13 · Decision on the final reader checks

The three original records at `ed195d72c951845afbfa2cc36ef3d815137add21` preceded the [principal's dispositions](../../drafts/LOGH_MACRP_01_U13_DISPOSITION_RECORD.md). The same RA and RB contexts, with their prior exposure, each checked the candidate changes once under the [verification packet](../../packets/u13/U13_VERIFY.md). Neither saw the other report, the dispositions, U14 designs or any new result. Packet separation is procedural. It does not prove absence of recall or filesystem capability. See the receipts in the reports.

| Material | SHA-256 |
|---|---|
| Verification packet | `4625b8c442db15d051da26e7edad18eed04977212aa73ac023e860d304e436d2` |
| Shared candidate changes | `5b945b22226b7b68d533e9d3438e1350ebc0b27d6706c0a963875959b46aebd1` |
| [RA check](../../reviews/U13_RA_CHECK.md) | `d56651fadc52765a981e70dfc64fa1a4ccaf5e94d48e34ac9e67e6567c636bb2` |
| [RB check](../../reviews/U13_RB_CHECK.md) | `0e2ba3fc27ef79a0e0eb6dc28fe2447ce4551358330ee363fb90ec86c6e884dc` |

Candidate models, the first disposition and the unaltered checks were committed together at `083dc5cd9fc16b69445d85ec047379ccd3d39fa2` before this decision. The shared delta can be recovered with Python `difflib.unified_diff` over the original and candidate UTF-8 lines with endings, two lines of context, paths `incoming/<filename>` and `models/<filename>`, in Annerose, Yang, Attenborough, Mittermeyer, Poplin order. Both returned the same substantive limit on AT. The principal rechecked the complete exchange directly, including its end, before settling it.

| IDs | Recorded result in each report | Final source disposition |
|---|---|---|
| RA-V01, RB-V01 | PASS | Retain Annerose's §8 possibility and §9 limit. G01-C02 §Ⅱ L169–171 leaves motive conjectural. M02-C08 §Ⅱ L207–217 supports the corrected recipient. |
| RA-V02, RB-V02 | PASS | Keep conditional appraisal and instruction. The final lesson in M05-C06 §Ⅱ L163 is Julian's inference. Yang's parental tone with Julian cannot be generalized to an unnamed listener. |
| RA-V03, RB-V03 | PASS_WITH_BOUND | Required citation correction. Both changes to the A-17 references below are applied to Attenborough alone. No change to the attribution of the political argument, the career gap or the source-limited farewell. |
| RA-V04, RB-V04 | PASS | MH-3, MH-5 and MH-7 stand with their stated limits. Adopt RA's optional precision at M10-C10 §Ⅴ L477–479. The surprise approaches joy. The narrator does not state unqualified delight. |
| RA-V05, RB-V05 | PASS | Retain separate bereavements and teaching without a job prediction. M09-C01 §Ⅱ L169–175, M09-C05 §Ⅰ L25–43 and M10-C10 §Ⅰ L75–79 qualify different claims. |

## A-17 · Additive correction to the occurrence summary

Read the frozen occurrence register L54, R-031 and R-096 with this qualification. In M08-C06 §Ⅴ L355–379, Attenborough argues to Julian for Frederica. Alex Cazellnu endorses the choice. At L435–457, Mrs Cazellnu advises **Julian** to consult Frederica about **his own command**. Frederica encourages him to accept it on his own terms. At L459–467 Alex visits Frederica himself and asks her to serve as political representative. She accepts conditionally and asks for cooperation. At L469–475 she explains her reasons privately to Julian. At L477–483 Julian agrees to command and Frederica discloses her grief. F-S02 O066 keeps the interlocutors separate. The later explanation gives no warrant to attribute Frederica's decision to Mrs Cazellnu or to equate Alex's formal request with persuading her.

The only changes to the verified five after the readers reported are two references in Attenborough §§9 and 11 and the shade of feeling in Mittermeyer §8. They preserve the candidates' minor versions. Both qualifying passages were inspected independently by RA and RB and checked again by the principal. The exact final wording is the principal's responsibility. Neither correction touches a projected row or voice block. No additional reviewer pass or replacement question.

## Consequences at the boundary of the assignment

- **Cazellnu, supplement only.** The incoming §7 row to Frederica says “via Julian”. As a description of the request it gives the wrong route. Read his argument to Julian and his direct request separately. That distinction is material in a directed relationship. The draft and its projection must remain unchanged under this assignment. Record this as a source qualification under §12.2(b) before opening U14. While that claim stands, E and G alone cannot clear it even with no new regression. Do not amend the earlier decision retroactively.
- **Frederica, outside the 24.** The §7 row to the Cazellnus and its projection attribute advice about acceptance to the wrong encounter. Carry a correction lead only. No review, edit, test or new acceptance decision for her. The same limit applies to derivative uses of the frozen A-17 gloss.
- **The five reviewed subjects.** The original issues have source dispositions and there is no remaining material disagreement for those revisions. Retain their other recorded qualifications and abstentions. They still need the required fresh comparisons. No endorsement of unsampled claims follows.

All five changes remain drafts. The freeze in `tests/u14/FREEZE.json` records the final 24 texts. Earlier findings and judgments remain intact.
