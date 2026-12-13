---
title: 'Hosaka Yua (保坂優愛) — character reconstruction model (bounded)'
series: MAEBASHI
artifact_type: character_reconstruction_model
generation: V2
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
mutable_in_place: true
run_id: MAEBASHI-MACRP-R-2026-12-A
---

# Hosaka Yua — bounded reconstruction model

[Character monograph](../04%20Character%20and%20Specialist%20Analysis/MAEBASHI_YUA_TV_E01-E12_CHARACTER_MONOGRAPH.md) · Japanese television continuity, E01–E12. Read a rule together with its exceptions and the period it covers. Predictions beyond those scenes are conditional.

## §9 Header

```yaml
subject: Hosaka Yua (保坂優愛); no discovery ID; project SUBJ-0011
state: Yua@MAEBASHI-TV-E01–E12 (waking evidence E04–E05 only; E10–E11 reports; E12 dream report and song-stage imagery)
continuity: Japanese TV broadcast continuity
source_boundary: Japanese TV WebRip E01–E12; AT-X-labelled SRT as caption witness
temporal_boundary: E04–E12 (E01–E03 contain no Yua evidence)
basis_commit: b1eddff51081e3e24fd0ad840a9f17511b177050 (baseline) plus PR #854 delta e3c00bec6d33552ce006a4051eccdb23839d1054
model_version: '0.2'
inspection_lanes: [TEXT, STILL_IMAGE]
excluded_evidence:
  - next-episode previews (quarantined)
  - audio-content claims except as attributed
  - Yuina's E12 dream (11:05–16:58) and song-stage imagery (E05 19:12–19:25 is retained only for Yua's visible reaction, labelled as song-stage; E12 20:09–20:37 as performed imagery) as waking evidence
  - the apprentices' readings of Yua's posts (E05 c609–616) as Yua's own words (R29)
```

Evidence routes: Yua's speech and visible behaviour in E04–E05 (waking, coda and recollection frames); Mai's and Mai's mother's reports; the apprentices' inferences. No interiority is narrated; motive claims are inference.

## §10 Layers

### Stable disposition

| ID | Disposition | Recurrence | Valid |
|---|---|---|---|
| YSD1 | Uses verdict words (よき family) across ordinary and competitive appraisals; invokes public metrics in competition | E04 c260, c275, c303, c412, c447, c494, c503, c522; E05 c19 at 00:42.19 (４位よき…くない) | E04–E05 |
| YSD2 | Claims standing while downplaying ambition before an audience | E04 c305–314 (under 10,000, "nothing much"; entered by a senior); contrast c367–370 (wants more followers and mentions possible earnings) | E04 |
| YSD3 | Clipped turns: verdicts, challenges, exits | E04 c522–525; E05 c84, c400, c605 | E04–E05 |

### Developmental states

| State | valid_from | valid_until | Content | Change cause |
|---|---|---|---|---|
| YS0 Childhood visitor (recollected) | — | — | Leader and rival at games; daily visitor; source of the 70-point advice (Mai's recollection) | REVEALED_NOT_NEW |
| YS1 Contestant, senior to Mai | E04 10:28 | E04 20:49 | Warm, appraising, offers publicity | — |
| YS2 Outranked | E04 20:49 | E05 15:58 | Exit; intercom demand; account taken; impersonation; exposure and blame | KNOWLEDGE; RESOURCE |
| YS3 Refusing | E05 15:58 | E05 19:28 | Denies the bond; names the weight; self-devaluation (c436); refusal (c605) | RELATIONSHIP |
| YS4 Own name | E05 19:40 | E05 21:45 | Posting under her own account (reported by Azu); 4th 1568; viewer-only よし with the mended charm | CONTEXT; UNRESOLVED (memory) |
| YS5 Reported only | E10 | E12 | DM to Mai (Mai's report); 3rd place (mother's report); dream and song imagery | UNRESOLVED |

### Situational deltas

- **Public humiliation** (open microphone; exposure online): reacts to overheard criticism (E05 00:15), then blame and threats to quit (c377–382).
- **Backstage** with others nearby, she gathers herself (E05 21:34–21:46).

### Values and appraisal

| Value | Evidence | Overridden by |
|---|---|---|
| Followers, ranking, money | E04 c367–370, c492–494 | — in E04–E05; YS4 under her own name is the only sign of a changed means |
| Not owing a lasting debt | E05 c412–413, c432 | — |
| Avoids extra sugar in tea | E04 c286 | Requests a customized sweet drink, omitting vanilla syrup and switching to soy cream (c437–444). |

### Decision rules

**YUA-R1 Rank threat → exit or acquisition.**
- *Rule:* her audience sees the gap between her pitch and the counts, then Mai is revealed as Kumai + perceived humiliation + YS1–YS2 → challenge Mai’s motives and withdraw. Later, in private, she invokes friendship before asking for the account.
- *Evidence:* E04 c504, c514–525; E04 coda c537–541; E05 c372–382 (public exposure brings blame and threatened exit), 09:26–09:41 (#2 5727 under 保坂優愛 while using Kumai) (S5-YUA-008, -009, -010, -014).
- *Counterevidence:* E04 c310–311, a better-followed rival prompts comparison without exit. YS4 shows her preparing backstage (S5-YUA-019).
- *Alternative:* insecurity after the open-microphone remarks rather than opportunism; both fit the acquisition. Cannot tell.
- *Disconfirmer:* calm public acceptance of a lower rank before E05's end.
- *Status:* CANDIDATE_POLICY · *Confidence:* MODERATE (D0–D1, YS1–YS2) · *valid* E04–E05.

**YUA-R2 Gift implying lasting gratitude → denial of the bond and naming the weight.**
- *Rule:* further help that Yua suspects would keep her indebted to Mai + her self-image at stake + YS3 → she denies the depth of the relationship, names the help as heavy, and devalues herself as not worth it.
- *Evidence:* E05 c405–409, c412–413, c432, c436 (speaker by sense), c605 (S5-YUA-016, -017).
- *Counterevidence:* she accepted the account (E05 02:40–03:15) before exposure. She later cites the transfer itself when questioning the debt (c412–413).
- *Alternative:* shame at having taken the account. Compatible; cannot tell which dominates.
- *Disconfirmer:* Yua accepting continuing help from Mai with thanks.
- *Status:* OBSERVED (one context, several moments) · *Confidence:* LOW–MODERATE (D1) · *valid* E05.

**YUA-R3 Curated persona with a private drop.**
- *Rule:* when promoting herself before unfamiliar listeners, present a favourable comparison, qualify it and cite outside nomination. In private ranking checks, the same よき can break off (c19) or turn confident (c253–254).
- *Evidence:* S5-YUA-001, -005, -011, -019.
- *Counterevidence:* E04 c365–370, frank about gaining followers. E05 c377–382, anger before Mai and witnesses. The backstage close-up follows a shared room (21:34).
- *Alternative:* ordinary public/private difference. Low discrimination.
- *Disconfirmer:* repeated unqualified self-promotion in comparable first meetings, without downplaying or outside endorsement.
- *Status:* CANDIDATE_POLICY · *Confidence:* LOW–MODERATE (D1) · *valid* E04–E05.

### Competing priorities

| Conflict | Which wins | Conditions |
|---|---|---|
| Ranking vs friendship with Mai | Ranking | YS1–YS2 (exit, demand). |
| Ranking (accept help) vs debt refusal | The account is accepted before exposure. The prospect of a continuing obligation weighs against further help afterward. Whether shame or debt wins separately is unknown | E05 02:40 vs c412–413. |
| Possible attachment (mended charm) vs distance | Cannot tell | The charm is kept privately; no waking contact follows until the reported DM. |

### Voice model

| Mode | Self | Address to Mai | Markers |
|---|---|---|---|
| Warm/appraising | 私 | マイ | よきよき; かわいくなってる |
| Suspicious | 私 | — | あっち系なお店？; ノットよき |
| Hurt/accusing | 私 | マイ → あんた (c413) | どんな気持ちで; バカにしてた？; 何が狙い？ |
| Exit | — | — | 帰る。課題あるし; ついてこないで！ |
| Refusal | — | — | ごめん / やっぱ重い |
| Childhood (recollected) | 優愛 (third person) | — | ４連勝; 十分すぎ |

Attested: よき in every inflection (よきよき, よきな, ノットよき, よきくない, 全然よきじゃない); -すぎ (微妙すぎ, 便利すぎ). **Would sound wrong if** she called Mai マイちゃん (Yuina's form); used ます to Mai or the apprentices (unattested); gave long self-explanations (her longest turns are accusations). Surface fidelity: MODERATE. Decision fidelity: LOW beyond E04–E05.

### Directed relationship conditioning

- **Yua → Mai:** appraisal (YS1) → exit and leverage (YS2) → denial and refusal (YS3) → tentative DM (YS5, reported). A refusal softened by ごめん (AT-X #350), with no separate repair for blaming Mai.
- **Yua → the apprentices:** suspicion; transactional request for magic.
- **Yua → contest public:** ranking dependence; borrowed identity, then her own.

### Domain sections

Competition is the only well-evidenced domain. Mundane life: coursework, room with ring light, tea without extra sugar and a customized drink (situational). Romance: none. Ethics: no deliberation shown beyond the debt refusal.

### Counter-structure and abstention

- **Abstain** on everything after E05 except reported facts: no waking scene exists.
- **Abstain** on what she remembers of the magic after the reset (the apprentices believed the Kumai memory erased; her E10 DM asks a question compatible with a fresh guess; basis unknown).
- **Abstain** on her university life, family and friendships.
- **Abstain** on any reunion with Mai; the E12 meeting is dream report only and she is not pictured (R29).
- **Do not use** なかったことにした as her own statement (R29).

### Known limits

| Limit | Type |
|---|---|
| No waking Yua scene after E05 | evidence-backed |
| Separate apology for blame | none identified in E04–E05. The refusal contains ごめん. Later repair is unknown |
| Basis of the E10 DM | gap |
| Meaning of the bear charm | gap (inference only) |
| Voice | gap (no audio lane) |

### Confidence and distance

| Rule | Status | Confidence | Distance |
|---|---|---|---|
| YUA-R1 | CANDIDATE_POLICY | MODERATE | D0–D1 |
| YUA-R2 | OBSERVED | LOW–MODERATE | D1 |
| YUA-R3 | CANDIDATE_POLICY | LOW–MODERATE | D1 |

Counts: 3 rules; 2 CANDIDATE_POLICY, 1 OBSERVED.

## Evidence ledger

| Rule | Finding rows | Baseline IDs | Rulings / new reading |
|---|---|---|---|
| YUA-R1 | S5-YUA-005, -006, -008, -009, -010, -011, -014 | BEH-E04_0006, STATE-E04_0006, VOI-E04_0002, HYP-0020, HYP-0023 | — |
| YUA-R2 | S5-YUA-012, -016, -017; c436 (new reading, D5-N3) | BEH-E05_0002, STATE-E05_0002, VOI-E05_0001 | R29 |
| YUA-R3 | S5-YUA-001, -005, -011, -019 | BEH-E04_0006, BEH-E05_0002, POST-CHK-E05-06 | R29 (よし) |

## Where a prediction exceeds the evidence

- Any adult or post-contest Yua: D2–D3; no rule travels.
- Yua meeting Mai again after E05 is untested. The dream reports a plan only.
- Yua's response to the witches or the shop after the reset: unknown whether she remembers them.
- Yua under a ranking threat after E05: R1 may have lapsed (YS4); predicting exit or acquisition there exceeds the evidence.
- Yua in any intimate or family situation: abstain.
