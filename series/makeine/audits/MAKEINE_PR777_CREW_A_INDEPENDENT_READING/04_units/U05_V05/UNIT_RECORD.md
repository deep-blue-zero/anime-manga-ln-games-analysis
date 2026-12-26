# Crew A — U05 (V05 + BW-V05) — UNIT RECORD (accepted observation record)

Crew A identifiers (CA-*) carry no canonical repository authority.

This record integrates:
- the principal record (P, `PRINCIPAL_RECORD.md`);
- the independent specialist record (S, `SPECIALIST_RECORD.md`);
- the independent critical review (R, `REVIEW.md`).

The U05 principal wrote it at integration, after re-checking the source at every load-bearing point.

Conventions:
- Locators are `V05:sNNN:pNNNN`; a bare `sNNN:pNNNN` means V05. They are line-level, because the witness is degraded.
- BW locators carry `BW-V05:`.
- Anchors are ≤25 characters, joined across print-line breaks where the join is not in doubt.
- Statuses: OBSERVATION (OBS), SELF_REPORT, NARRATOR_PRESENTATION (NP), OTHER_REPORT, INFERENCE (INF), HYPOTHESIS (HYP), EVALUATION, UNRESOLVED.
- Claim IDs are retained from the source records:
  - `CA-CL-U05-NNN` from P;
  - `-S-NNN` from S;
  - `-R-NNN` from R.
- New integration claims are `CA-CL-U05-I-NNN`.

## 1. Unit identity and source boundary

**Unit.** 負けヒロインが多すぎる！ ５ (雨森たきび, illus. いみぎむる; Gagaga Bunko; ebook 2023-03-17, 底本 初版第1刷 2023-03-22; ISBN978-4-09-453118-3), plus its BOOK☆WALKER purchase bonus SS 「桃園中学３年２組　出席番号１７番」 (2023-03-17).

**Source fingerprints.**

| item | value |
|---|---|
| V05 source file SHA-256 | `5da570b24be106ba0a0416180ce669c9702d5cc20f4fb0c6f69d4ea311e2b168` |
| BW-V05 source file SHA-256 (= BW-V05-ALT text) | `ddd88730cff6bf3d99a4d361a1b84d4bad8302309e81264d203c93dfd6db6747` |
| V05 extraction (meta.json) | `normalized_text_sha256` `32d97dd3b26751fd96090eb484dc94ef9434291b60f517a0abe6fafb51fc2da6`; 117,394 characters; 4 spine items; 30 manifest images |

The two source-file hashes were supplied by the coordinator. The source files themselves lie outside the Crew A barrier, so participants could not recompute them.

**Admitted components.**
- V05:
  - s000 (front matter, prologue, 1敗目–3敗目 opening);
  - s001 (3敗目 end, Friday, Intermission 3, 4敗目 first half);
  - s002 (4敗目 second half, epilogue, あとがき, bonus SS 「今夜は寝かさない」 s002:p1601–1710, colophon, ガ報 images);
  - s003 (Document Outline).
- All 28 image positions in `images.tsv`.
- BW-V05: s000 cover, s001 SS text, s002 colophon image.

**Classification of paratext.** These items are not narrative evidence:
- the cover;
- the character page;
- the あとがき (s002:p1538–1600);
- the colophon;
- post-colophon ガ報 images 275–283 (publisher magazine, adverts, a real-world カルミア poll poster, a prize list, Q&A);
- the BW cover and colophon.

The bonus SS 「今夜は寝かさない」 is narrative: it is third-person story text.

**Exclusions.** No later unit, Crew-B, repository, web or fan material was used. Earlier-state citations to V01–V04 come from the admitted U04 UNIT_RECORD, NEUTRAL_STATE and ANALYTIC_STATE.

**Witness-defect statement (V05).**
- Lines break at print-line positions, mid-word and mid-sentence, including across s001:p1744 → s002:p0000.
- Ruby readings appear as detached lines before their base line (e.g. `し / き / や` s002:p0858–0860 → 志喜屋 p0861).
- Emphasis dots (﹅) appear as detached line runs. Where a run's count matches a word in the next line, the emphasised word is given as INF:
  - なんとなく, 5 dots, s000:p0800–0805;
  - テイ, 2 dots, p2978–2980;
  - 兄妹愛, 3 dots, s002:p0566–0569;
  - たまたま, 4 dots, p0346–0350.

  At s002:p0898–0904 (6 dots) both 「お兄ちゃんが」 and 「間違っていた」 fit: OPEN.
- The kanji 叱 is dropped from lines (s000:p0158–0159, p1471–1473; s002:p0370–0371), with a stray 𠮟 at s000:p1448 and s002:p0337 and a gaiji image (index-15). Two further unreferenced 叱 glyph images (index-65, index-220) exist in the extraction (R-021).
- Image positions are page-level, not line-level.
- **Correction.** P's report of "characters lost at line junctions" (s002:p1122–1123, p1131–1132, p1142–1143) is withdrawn. The reading copy and raw text are intact at all three sites: 「それ／と同じ」, 「もらわなかった／んですね」, 「今年は佳／樹が」. The apparent loss was produced by display truncation in P's own grep output, not by the witness.
- Probable source-level inconsistencies (not witness artefacts):
  - 『瑠璃色の王国』 (s000:p1817) vs 『瑠璃色の帝国』 (s001:p1446);
  - 「いつに間にか」 (s000:p2477; s002:p1244);
  - 「どこかからどう見ても」 (s002:p0861; present in the raw text; not load-bearing).
- One untagged speaker set: the epilogue triad (s002:p1476–1478) is attributed by voice to Y / Yk / Km. The middle line, 「えっと、オメデト」 → Yk, is the weakest attribution (S).

## 2. Narrative orientation

**Time.** V05 runs from about 3 February (prologue: 学年末テスト終盤; 「来週の日曜日は──２月１４日」 s000:p0030–0035; 節分 「昨日」 the next day, p0435) to Monday 15 February (s002:p1184, p1307).
- Fixed pivots:
  - Sat 6 Feb 豊川稲荷;
  - Tue 桃園中;
  - Thu 11 Feb (建国記念の日; 鬼祭) 小鞠 at the 温水 house (s000:p3238);
  - Fri 12 Feb (「明後日の１４日」 s001:p0759);
  - Sun 14 Feb, which is both Valentine's Day and Tsuwabuki's 学校見学会 (s001:p0765).
- The afterword (paratext) places the volume at 「２月の中旬。バレンタインデーの一幕」.

**Engine: N's misreading of his sister.**
- Kj says she has 「チョコをあげたい人」 this year (s000:p0106). Its referent is never stated (R-018).
- N overhears a phone call ending 「── 橘 君」 (p0180). The same call names Gon: 「ゴンちゃんは────うん、あの子は関係ないよね」 (s000:p0171–0172; R-001). This is a fair-play clue to the true axis.
- The shared calendar entry 『橘君と豊川稲荷にお出かけ♡』 (p0607) becomes 『お友達と勉強会』 (p0632).
- N concludes Kj has a boyfriend, 2nd-year 園芸部 boy 橘聡, and that the 14th means a confession.

**Escalating investigation.** It is not N's alone.
- A 勝負 with Y (s000:p0693–0711).
- A Saturday shadowing trip with Y to 豊川稲荷. Kj is not found (p1140), and photos of N and Y appear in the shared folder (p1217–1235).
- A Tuesday infiltration of 桃園中, which Yk proposes (「ついてきて彼氏さんの情報を探ればいいじゃん」 s000:p1529). As is present, plants audio 'bugs' and runs a twin role-play.
- 小鞠's offer to question Kj (s000:p2941, p2960), which leads to her Thursday visit.

**Resolution: layered secrecy, not a single deception.**
- (a) 橘 asked for secrecy: 「秘密にする約束だったのに」 (s001:p1596–1597; R-002).
- (b) Kj withheld honestly: 「ひ・み・つ、です」 (s000:p0211).
- (c) Kj told one outright lie: 「──お友達と勉強会をしてました」 (s000:p1295). The real Saturday was Kj, Gon and 橘 buying an お守り for a senior facing exams (s002:p0935–0936).
- (d) Kj confesses she decided to exploit N's misreading: 「悪いことを考えたんです。お兄様に、このまま誤解していてもらおうと」 (s002:p0945–0946). Her stated motive: 「もう少しだけ──お兄様に佳樹のことを見て欲しかった」 (p0998).
- (e) Kj had an agenda for Gon. N infers: 「権藤さんをたきつけるために──この計画に入れたのか？」. Kj startles (「ビクリと震える」 s002:p1039–1041) and answers in terms of Gon (p1042–1044).

**Outcome.**
- 橘 had found 甘夏's name in a newspaper teacher-transfer list two years earlier. Learning that a schoolmate's brother attends Tsuwabuki, he asked to join the 見学会 specifically to meet her: 「無理言って、先生に会いに見学会に参加させてもらったんです」 (s002:p0205–0208). Kj and Gon knew (p0266–0268).
- He confesses: 「ずっと憧れてました！　ずっと好きでした！」 (p0220).
- 甘夏 declines: 「君の気持ちは嬉しいが私は教師だ」 (p0238). Her comic coda: 「１４歳……あと４年か……」 (p0258).
- Kj had expected the refusal (「断るだろうって。それが分かっていたから」 p1019–1021).
- Kj's Friday prediction to Gon, 「きっと告白することになると思う」 (s001:p0759), was correct. The Intermission withholds only the target.

**The grove scene (third person, s002:p0611–0735), which N does not hear.**
- Gon refuses to approach 橘 after his rejection (「私がミジメじゃんね」 p0661–0664; 「私は聡と付き合いたいわけじゃないでね」 p0672).
- She calls Kj's pressure 「ヌクちゃんの押しつけ」 (p0710) and turns the charge back on her: 「自分の物にしたいんだら?!」 (p0713–0714); 「ヌクちゃんだってお兄様のこと大好きじゃん！」 (p0717).
- Kj: 「言えるわけないじゃん！　佳樹、妹だよ?!」 (p0719) … 「お兄様が好きな人は──男の人なんだもん！」 (p0733–0735).
- N hears only the end.

**At home that evening.**
- Kj explains the Eve sighting: N at a café with a male senior, 「一つの飲み物を二人で飲んで」 (p0865), カップルストロー (p0870). N says the senior has 「ラブラブの彼女」 (p0875).
- N delivers his 「積み重ね」 speech (p1062–1077) and 「正しいからって正解とは限らない」 (p1084).
- Kj gives a pre-wrapped 「本命の妹チョコ」 from her desk (p1128–1137).
- She revises N's claim that she would step back (「……ちょっとだけ違うかもです」 p1167), kisses his cheek (p1171), and says 「お母さんには内緒ですね」 (p1179).

**Aftermath.**
- Monday dawn: Gon and Kj reconcile in the greenhouse (third person, s002:p1184–1305).
- The epilogue gives Kj a council-issued 『臨時入構証』 (p1440–1449). The volume closes on 「これからもずーっと一緒ですよ──お兄様」 (p1537).

**Secondary lines.**
- Ti's tutoring 取引 and her presidential plan (s002:p0578).
- Sk's selfie gift and a two-person game agreement (s002:p0020–0027).
- 小鞠 as 副部長 and her unexplained extra heart chocolate.
- Y's chocolate economy and her unresolved ask (s002:p0490–0515).
- 甘夏's 「ボランティア」 rant and open class.
- The council Intermission: N gave 桜井 chocolate in thanks for last year's 見学会 materials.
- The Y/Hm bonus SS (Hm proposes homemade chocolate).

## 3. Consequential literary observations

**L1. Focalisation structure (CA-CL-U05-002/003; S-016; R-012).**

The main line is N's first person. The non-N sections are:

| # | section | locator | focus | name forms |
|---|---|---|---|---|
| 1 | Intermission 生徒会役員共 | s000:p1304–1447 | No single focal character; ends on 桜井's 「４人目の存在」 coda (p1446–1447) | — |
| 2 | Intermission 居残りさん | s000:p2702–2799 | Y and Km | — |
| 3 | Intermission 友情と夜の狭間で | s001:p0704–0763 | Gon and Kj | Narrator calls Gon ゴンちゃん (s001:p0722) |
| 4 | Unlabelled ◇ insert in 4敗目 | s002:p0611–0735 | Gon-focal | Narrator calls her アサミ and N 温水 (「温水が厄介女子にからまれていた、ちょうどそのころ」 p0613) |
| 5 | Monday greenhouse | s002:p1184–1305 | Moves from Kj's thought (「兄の将来。自分の将来」 p1281–1285) to Gon's (p1300–1302) | ゴンちゃん in narration |
| 6 | Bonus SS | s002:p1601–1710 | Internal to Hm (「親友がちょっとばかり食欲にまっすぐでも友情は変わらない」 p1674), then to Y (p1704–1710) | — |

- Section 4 opens with an external profile of Kj: 「成績優秀、男子の間で人気も高い。一つだけ、走るのは少し苦手」, with a ファンクラブ (p0624–0626; R-009).
- The volume's most private disclosures sit in these sections: Gon's position, Kj's statements about N, Y's not knowing of N's Yk outing, and Km's 「部長、役立たず」. The narrator is structurally excluded from them (INF).
- N hears only the end of the grove scene (s002:p0739 「最後の方しか聞こえなかった」).

**L2. Misdirection is fair-play and layered.**
- The prologue call names Gon (R-001).
- 橘's 「お兄さん」 (s001:p1566) and his 「今日は勇気を出して、想いを伝えよう」 (p1601) are positioned to feed N's model. Afterwards お兄さん reads as 橘's polite term for a friend's elder brother: Gon too says お兄さん (p1110).
- N's genre vocabulary misdirects N himself (「告白イベント」 s001:p1613; 「スキップボタン」 s002:p0216; S-012). The narrator never lies about events. He mis-models them.

**L3. The narrated chocolate tally is an explicit category, not concealment (R-006; revises P's DX-04).**
- N sets the frame in the prologue: 「バレンタインデーとは家族にチョコをもらう日だ」, adding that after the club's birthday gifts 「今年は義理チョコをもらえる可能性が高い」 (s000:p0036–0041).
- He then names the classification problem: 「部室で味見したチョコを義理チョコに入れるか迷っていた」 → 「ついに家族以外からチョコをもらった」 (s002:p0453–0456).
- Epilogue: 「１個だけだし、義理チョコなのは間違いない」 and 「文芸部の連中からはもらえなかった」 (p1335–1338).
- His mother's box and Kj's 本命の妹チョコ fall outside the stated non-family frame.
- Within the frame there are two real counterexamples:
  - 小鞠's wrapped bag (「し、試食しろ」 s001:p0157);
  - Y's truffle, explicitly framed as giving: 「はい、温水君にも１個あげる」 (s002:p0403), plus a second at his request (p0523–0530).
- CA-CL-U05-I-001 (NP + INF): N's tally reflects a chosen category, "Valentine 義理 given as such". The category is narrated and therefore partly transparent. Readers should not take "N got nothing from the club" as fact.

**L4. Embedded texts (S-037; P §1).**
- 小鞠, 『汚れつちまつた異世界で』 (s000:p3045–3236).
  - Continues 月之木's 三島/太宰 story with 中也, without permission and with roles reversed (「三島攻め」 p2878).
- 八奈見, 『お正月の置き土産』 (s001:p0510–0564), header 「文芸部活動報告　～増刊号」.
  - An A子 who no longer sees ○○君 since she stopped leaving early.
  - A ××君 who sits 「席を二つ空けて」 (p0532) and gives her a 豆腐バー (p0559).
  - Her 「モヤモヤ」 when another girl bites ××君's food (p0564).
  - The seat gap echoes her V04 story (V04:s026:p0267).
  - Identity mapping (A子≈Y, ○○君≈袴田, ××君≈N) is HYP; nothing confirms it.
- 佳樹, 『出来の悪い邦画みたい』 (s001:p1267–1355), a 持ちこみ原稿.
  - A sister and brother live together for ten years: 「初めて兄と同じ布団で目覚めた朝」 (p1308).
  - On his departure she places a palm 「ヘソの下、少しぷっくらとした辺り」 and says 「大丈夫、一人じゃないから」 / 「──ずっと一緒だよ。兄さん。」 (p1348–1355).
  - INF (strong): an implied pregnancy, never stated.
  - Audience: N 「どういう顔をすれば」 (p1358); 小鞠 「……じ、自首しろ」 (p1377) and later 「妹の告発文」 (p1468); N 「これ私小説じゃないからな？」 (p1378).
  - N's epilogue gloss keeps only 「積み上げた日々は消えたりしない」 (s002:p1428–1429). That selective reading is NP.
- Also titled but not embedded: Gon's 時代劇 『暴れ剣客』 (s001:p1406); N's story title 『俺の彼女には彼氏がいる。ただし、俺以外にも』 (p1474–1475).
- There is no 『婚約破棄は高らかに！』 instalment.

**L5. Structural echo (R-020).**
- Kj's story ends 「──ずっと一緒だよ。兄さん。」 (s001:p1355).
- The volume ends 「これからもずーっと一緒ですよ──お兄様」 (s002:p1537).
- Kj's cheek-chocolate gambit in the prologue (「……お兄様、そういうとこです」 s000:p0119–0126) is reversed in the epilogue kiss (「ホッペにチョコが付いてたので、佳樹が綺麗にしてあげました」 s002:p1177; S-020).
- These frames keep the romantic reading live at the level of design (L5 is OBS; its significance is INF). They are not Kj's self-description.

**L6. Comedy mechanics (S-033–036).**
- One-line deflations: 「すでに半分こ済みだった」 s000:p0943.
- Euphemism:
  - As's 「スマートバグ」 (p2258), which N reasons himself into (p2255–2261);
  - N's 「正義のストーカー」 (p1955);
  - As's 「──プレイです」 (p2385).
- Literal-vs-romantic mishearings, with N always the literal party about himself:
  - 小鞠's 「身、ひと──っ?!」 (s000:p3021–3022);
  - 姫宮's 「責任っ?!」 (s001:p1036–1041);
  - Ti's 「大事な話って、そういうことですか?!」 (s002:p0594–0596).
- Running gags:
  - Ti's two nosebleeds: s000:p1404–1409 at the imagined N–桜井 link, self-glossed 「興奮し過ぎて」; s002:p0758–0761 after 「男の人なんだもん」. The second is INF as a BL reaction by parallel.
  - The bra-hook complaint, 「３度目」 this year (s000:p1323).
  - 小鞠's 「死ね」 variants (「いつもとちょっと違う罵倒」 p3412).
- The epilogue 入浴剤 slip (s002:p1490–1511) produces 「「なにしたのっ?!」」.

**L7. Genre reframing (CA-CL-U05-005, EVALUATION).** The 敗目 are distributed and soft:
- 橘 loses to an adult.
- Gon declines to pursue.
- Kj declares her own position unspeakable.
- N rejects no one.

**L8. Pacing and juxtaposition.**
- The Y/Km Intermission, in which Y learns of N's Yk outing (「……なにそれ。私、知らないんだけど」 s000:p2746–2747), directly follows N's day with Yk and As.
- The Friday Gon/Kj Intermission precedes Sunday.
- The grove scene is placed between Y's 「伝わったよ」 exchange and the home conversation.
- 4敗目 (s001:p0764–s002:p1305) compresses the 見学会, Valentine's, two confessional exchanges and the reconciliation into one day.

## 4. Character observations

### 4.1 温水和彦 (N)

**Protective interventionism toward Kj (an older disposition, now disclosed).**
- 「やはりここは兄として、しっかりと介入を──」 (s000:p0508–0509).
- The surveillance escalates (calendar, 豊川, 桃園中, bugs). He voices 「お兄ちゃんそういうのは認めないんだけど！」 aloud (s000:p2286; S-001).
- Role-origin evidence: the 2nd-birthday memory 「──自分はお兄ちゃんなんだ」 (p2482). N flags this memory as reconstructed: 「親に聞いた話や…混ざり合ってできた思い出」 (p2448; S-017). Its status is SELF_REPORT of a constructed memory.
- **Revised (R V12):** 「優しいお兄ちゃんを演じる」 (s000:p1612–1613) is tactical concealment (「明日の『観測』を気取られないように」), not a statement of a standing role.
- Earlier located states:
  - his middle-school memory 「押しかけてくる佳樹から逃げ回っていた」 (s000:p1576);
  - BW-V05: he aimed for Tsuwabuki so that Kj would not give it up to follow him (BW-V05:s001:p0146–0147), immediately doubted as 「うぬぼれ」 (p0148).
- Turn to acceptance after meeting 橘: 「もし佳樹が初めて好きになった人が彼なら。きっと幸運なことだと、そう思う」 (s002:p0326–0327). He admits loneliness: 「寂しさを感じてないと言ったら噓になる」 (p1051–1053; S-067).
- Counterexample to "simply controlling": he tells Kj not to decide for Gon (「周りが勝手に決めつけちゃいけないよ」 s002:p1076–1077). He does not apply that principle to his own surveillance; the text shows no self-correction.

**部長 conduct (CA-CL-U05-007, revised by R-019).** The behavioural evidence is stronger than the talk:
- N's own 自己紹介シート initiative (s001:p0409–0412);
- the 「部誌の作成体験」 plan, in which visitors bind the 部誌 (s000:p2893–2898);
- obtaining last year's 見学会 materials from 桜井 (s000:p1395–1396);
- talk: 「一応責任とる立場だし」 to Hm (s001:p1031) and 「責任感みたいなもの」 to 橘 (p1183).

Earlier located states: the claim at the 部長会 (V03:s035:p0577); acting as 部長 (V04:s011:p0410).
**Revised (R V13):** the narration supplies the reason for withholding Y's chocolate from visitors: 「部長として、ＪＫの歯形つきチョコを他人に食わせるわけにはいかん」 (s001:p1032–1033), after 「並んだ３つの歯形」 (p1022). The jealousy rival is retained only as a low-weight HYP.

**Social range (CA-CL-U05-008).**
- New exchanges with Sk (a selfie and a game appointment) and As (chocolate).
- H: 「一学期のころに比べたら全然違う」 (s001:p0321, OTHER_REPORT).
- Y: 「温水君、成長したね」 (p0591, OTHER_REPORT).
- His self-label stays 「知り合い以上、友達未満」 (about Sk, s002:p0000–0001).
- Earlier located state: no crepes with anyone outside the family before Ti (V04:s013:p0516).

**Withholding and lies (trait).**
- He hides the Ti tutoring from Y (s002:p0375).
- He hides his guide role from 小鞠 (s001:p0910–0911).
- He keeps the Kj trouble from the club: 「他人に言うような話じゃない」 (s002:p1418–1420).
- 小鞠 detects his lie about Y coming: 「お前は噓をつくとき、いつも死んでる目が、キ、キラキラする」 (s001:p1509–1510).

**モヤモヤ (revised, R V11).** The text names the trigger: 「自宅の風呂に同級生の女子が入ってるのってなんかこう──モヤモヤするな」 (s000:p3333–3334). The feeling recurs after 小鞠's 「……ば、馬鹿」 (p3410–3414), which he resolves to keep 「墓場まで」. It sits alongside 「可愛──」 (p3391) and the 中学生の妄想 narration (p3474–3475). It is a self-conscious, possibly attraction-tinged reaction to 小鞠's presence (INF), not jealousy over 小鞠–Kj.

**Self-image.** He contests the シスコン label (s000:p2815; p3350) while others apply it (Y: 「シスコンぶり」 p2739). The afterword and ガ報 also apply it, but those are paratext.

### 4.2 温水佳樹 (Kj)
- **Status.** Council 副会長 「先月から」 (s000:p1570); previously 庶務 (V04). Her council labour for the 卒業生を送る会 (s000:p1550; s001:p0725–0726; R-023).
- **Public standing.**
  - The narrator's profile in the grove scene (s002:p0624–0626).
  - Ti, reporting the summer city council 合宿: 「初対面の集団で自然とリーダー役」 (s002:p0563–0564).
  - 放虎原, per Ti: 「実に優秀」 (p0558).
  - Ti: 「彼女の兄妹愛に心打たれました」 (p0569; R-008). The emphasis on 兄妹愛 is INF from the detached dots.
- **Agency and deception.**
  - The calendar edit (s000:p0632).
  - Photo uploads to the shared folder (p1217–1235). Kj knew she was being followed (CA-CL-U05-004, confirmed). Her 「悪ーいイタズラ妖精さん」 list includes 「行く先々に現れたり、姿を変えてお友達をダマしたり」 (s001:p0038–0046).
  - The お稲荷さん dinner after the 豊川 day (s000:p1299–1300) is INF as a coded "I know" (S-025).
  - One outright lie (p1295; S-076).
  - Confessed exploitation of N's misreading (s002:p0945–0946).
  - That Kj returned bug No.2 to As's bag (s000:p2683) is INF from As's 「可愛いモリアーティ」 (p2696).
- **Stated anxieties.**
  - N's new world: 「高校に入ってから学校の話をあまりしてくれない」 (s001:p1141–1142).
  - Losing her caretaking role.
  - Separation, voiced already to Gon before the 14th: 「ツワブキに入れても一緒にいられるのは１年だけ」 (s002:p0703–0705; R-010).
  - She was 「本当に嬉しかった」 that N made friends (p0957–0958; a counterexample to "wants N only for herself").
- **Gon.** The initiative for the 見学会 meeting was 橘's (「無理言って」 s002:p0207). Kj expected 甘夏 to refuse (p1019–1021). Her agenda was Gon's future (p1042–1044). She apologises and gives Gon a 友チョコ on Monday (p1242–1252).
  - **Revised (S-068, R V22):** "Kj planned 橘's confession for 橘's sake" is not supported.
- **Feelings toward N.** UNRESOLVED; see §10.1.
  - She does not deny Gon's 「お兄様のこと大好きじゃん！」. She argues only that it cannot be said (s002:p0717–0719; CA-CL-U05-010).
- **Register.** Self-reference 佳樹 in every register (S-002).
  - Desu-masu to N even at high emotion (「本命の妹チョコです！」 p1137).
  - Fully plain with Gon and with 橘 on the phone (「１４日は空けとくね」 s000:p0180).
  - Shouted じゃん only in the quarrel (s002:p0719).
  - In her fiction, narrator 私 and brother 兄さん.
- **Earlier located states.**
  - The V04 ideal-partner list describing N (V04:s016:p0039).
  - 『お兄様ノート』 (V04:s024:p0249).
  - The 「見守らせていただきます！」 policy (V04:s033:p0038).
  - BW-V05: in her 1st year she borrows a book right after N so their names line up on the 貸出カード (「もうほとんど夫婦みたいなものじゃないですか」 BW-V05:s001:p0109).

  V05 discloses these dispositions rather than changing them (CA-CL-U05-011, INF).
- **Book list (revised, R V24).** The claim that Kj's 自己紹介シート lists every book N borrowed is N's perception and inference: 「網羅されてないか」 / 「チェックしたのだろうか」 (s001:p1452–1455). Kj only says 「はい、そう思います」 (p1461).

### 4.3 八奈見杏菜 (Y)
- **Ordinary-life pattern (trait).**
  - Buys food for N unasked (s000:p0854, p0924, p1117).
  - Eats from shared packages: the inari box was 「すでに半分こ済み」 (p0943); N's mother's chocolate (s001:p0896).
  - Buys two おぐらパン 「無意識に」, gives N one, then eats half of his (s001:p0695–0703).
  - Made 恵方巻 at home (s000:p0436) and heaped 桜でんぶ on N's, which he silently dislikes (p0440–0442).
- **Counsel.** 「そっとしておこうよ」 (s000:p0519); 「あんまり反対するとさ…イザって時に相談できなくなっちゃう」 (s001:p0673–0674).
- **Self-theory of loss (S-023).** 「相手の一番は変わっても、自分の一番がすぐに変わるわけじゃない」 (s000:p1163–1164), with a 「寂しそうな笑み」.
  - N reads it as her standing by him 「先輩として」 (p1157).
  - Rivals: she speaks from her own experience (N half-raises and drops this, p1175–1177); or the lines anticipate Kj's anxieties.
- **縁切り (S-022).**
  - 「すごく楽しみにしてた」 (s000:p0875) refers to the 縁切り power spot (p0877–0883; R-017), not to the outing with N.
  - 「…………さあ？」 (p0891, p0995): the object of the 縁切り is UNRESOLVED.
- **Chocolates (revised, R V09).**
  - The truffles were bought for herself: 「自分用のチョコを買う日でもあるの。これも滅多に手に入らない逸品」 (s002:p0392–0394).
  - The chocolate made at Hm's flat is the softball-sized sphere. N: 「あの丸いやつだよね？」 → Hm: 「うん、そうだよ」 (s001:p1015–1018). It was shared at the club tasting (p0841–0861).
  - The bonus SS has Y decide on homemade chocolate to take 「文芸部に持っていく」, adding 「最近どうも自分を女子扱いしないヤツが一人いる」 (s002:p1704–1706) and 「私の女子力を見せつけてやりますか」 (p1710).
  - Hm's 「大切な人にあげるんじゃないかな」 (s001:p1010) is Hm's guess.
  - CA-CL-U05-012 is REJECTED as framed. A residual HYP survives: the sphere's 女子力 display was aimed at the unnamed ヤツ (INF: N).
- **The ask (revised, R V10; S-032).**
  - Y: 「先に言うことないかな」 (s002:p0490).
  - N guesses 「チョコを八奈見さんから受け取らなかったこと？」 → 「ピクリ。八奈見の眉が上がる。正解だ」 (p0497–0498). The grievance topic is his refusal of her hand-feeding (p0403–0418). This is N's inference from her reaction.
  - After his microbiological explanation she says 「全然私の欲しかった答えじゃないけど…伝わったよ」 (p0514–0515). What answer she wanted remains OPEN.
- **Other markers.**
  - Stake claim: 「私だって、君が巻きこんだ関係者なんだからね」 (s002:p0433).
  - Sharp reactions to N's time with Yk (s000:p2746–2747) and with Ti (s002:p0373). The same sharpness occurs around food and status, which counts against a romantic-jealousy-only reading (S-072).
- **Self-reference.** 私; zero あたし.

### 4.4 小鞠知花 (Km)
- **副部長 conduct.**
  - Logistics: 「そ、それにそろそろ…部室での対応が大切」 (s001:p1519–1520). N: 「うちの副部長、頼りになるな」 (p1521).
  - 「あいつら２年生だから再来年、だろ」 (p1517).
  - 「来年、新入生来なかったら、つ、潰れるぞ」 (s001:p0115). Her stated reason for helping is club survival.
- **Initiative.**
  - Offers to question Kj: 「わ、私のトークスキルで…聞き出して、やる」 (s000:p2960).
  - Herself proposes the venue: 「ぬく、温水の、家……あの……」 (p2991; revised from S X-11, R V27). N then invites her (p2998).
  - Her stated pretext is learning chocolate-making from Kj (p2973–2974). 「テイ」 is N's gloss (p2980).
- **With Kj.**
  - Near-mute; N acts as 「小鞠係」 (s000:p3462).
  - 「か、佳樹──ちゃん！」 (s001:p0023).
  - Defects instantly after Kj's 妖精 rebuke: 「反省、しろ」 (p0055).
  - Has Kj's contact by Sunday: 「妹からメッセ、きた」 (p1531).
  - Later refers to Kj as 妹さん (s002:p1411). Earlier she said 「お前の妹」 (s001:p0042; S-006).
- **The red heart** (§10.3).
  - A wrapped bag with four kinds, three of which N saw made, plus 「一つだけ赤みの強いハート形」 tasting of cassis (s001:p0150–0170). N's 「ラッピングなんかいつしたんだ？」 goes unanswered (p0154–0156). She watches him eat (p0176–0180).
  - N's uptake: 「なんとなく最近の文芸部への不義理が許されたような気がした」 (p0214; R-003).
  - On Sunday: 「あ、あれ、１個だけ！　その、材料が足りなく、て！」, red-faced (p0822–0824).
- **「そ、そういうとこだぞ！」 (s001:p1549; revised, R V26).** It follows N backing her into a corner (「近いっ、から！」 p1524; 「壁際に追いこんで」 p1537). It reproaches his obliviousness to physical proximity. It echoes Kj's 「……お兄様、そういうとこです」 (s000:p0126) and V04's cross-character verdict (CA-CL-U04-006).
- **部長 (referential).** To Y: 「こ、ここんとこ部長、役立たずだし」 (s000:p2737). This is the first Km 部長 token since the V03 vocative 「頼むぞ──部長」 (V03:s035:p0806).
- **Notices N's mood.** 「……い、妹さんとなにかあったのか」 (s002:p1411).
- **Hobby and reading.** Delighted by the microbe book (s000:p3036–3038). Continued Tk's story without permission (p2873–2878).

### 4.5 Others
- **Yk.**
  - In 補習 under a special teacher team, per Y; 進級判定 at stake (s000:p0454–0456). Writing a 『社会貢献活動』 report in place of a 追試 by helping 桃園中's track club (p1510–1525), under 甘夏's 『誰にも言うな』.
  - Instigates the 桃園中 infiltration (p1529).
  - Memory insert: she said 「温水」 and N noted 「あいつ、俺の名前知ってたんだな」 (p1868–1870). In BW-V05 she asks 「同じクラスの人だっけ」 (BW-V05:s001:p0018). If the BW spring scene precedes the memory scene, both can be true (S-084; OPEN).
  - 「借りはそのうちまとめて返すから」 (s001:p0311), in reply to N's 「焼塩は当日も陸上部のほうだよな」 (p0310). INF: the debt is for leaving 見学会 duty to the others (R V25).
  - Counsels N: 「もう少し信用してあげなって」 (s000:p2589–2590). Notices 「あんまり嬉しそうじゃないね」 (s002:p1421).
  - No resumption of her 2nd-year decision thread.
- **Gon (権藤アサミ).**
  - 桃園中 2-1; 園芸部; bonsai left by the retired 高松先生 (s001:p0709ff); tall (character page); Mikawa dialect.
  - Her feeling for 橘 is OTHER_REPORT + INF (revised, R D3 / S-070). She never self-applies 好き. Kj's 「でもゴンちゃんって、昔から橘君のこと」 is cut off with 「やめてくれん？」 (s002:p0658–0659).
  - Monday: 「どショック」 if he had a girlfriend, but 「付き合いたいかと言ったら、違う」 (p1230–1233); 「心変わりするような聡は聡じゃないら？」 (p1237–1238).
  - The 子供会 and 通学班 ties are Gon–橘 (s001:p0741; p1425; R-016).
- **橘聡.**
  - 2-4; 園芸部; 「どう育ってもそれも経験のうち」 (s000:p2125–2126).
  - Back-story: as a child he was mocked as girlish for tending plants, and 甘夏 defended him (s002:p0180–0185).
  - Initiated the 見学会 visit (p0205–0208).
  - Calls N 温水さん → お兄さん (s001:p1181; p1566). Says 「俺の成績じゃツワブキは無理」 (p1586–1587).
- **As.** Memorised school records (s000:p2008); twin role-play as 渡辺 (p2057–2069); bugs and a mobile Wi-Fi (p2640–2642); care for N after his daze (p2497–2510); chocolate to N, 「いつもお世話になっていますから」 (s002:p0441–0447).
- **Sk.**
  - 「悪い子……見つけた……」 (s000:p0298).
  - Selfie gift: 「これあげるから……人から買っちゃ……ダメだよ……？」 (s001:p1718).
  - Game: 「そのゲーム……二人用」 → N 「じゃあ今度──二人で行きますか」 → 「うん……」 (s002:p0020–0027).
  - Confirms she attended last summer's 市の生徒会合宿 and says of Kj 「君に……似てる」 (s002:p0032–0037).
- **Ti.**
  - 「温水さん。最近、私を避けていませんか？」 (s000:p0235). The narrator labels her 「チョロい」 (p0246, NP).
  - Tutoring 取引 with 「お礼」. She ties it to 「来週は──あれがありますよね」 (p0277), which N first takes as Valentine's and dismisses (p0281–0282). INF: she meant Valentine's (S-074). No chocolate from her appears.
  - Presidential plan: 「来年は生徒会長の選挙に出馬するつもり」 (s002:p0578).
  - Suspects N: 「会長だけでは飽き足らず、桜井君も毒牙に」 (s000:p1398).
- **甘夏.**
  - 「ボランティア」 rant (s001:p0249–0272).
  - Open class: 「そこに文芸部の部長がいるな。温水！」 (p1644).
  - A 桃園中 alumna; did teaching practice at アオキ小学校 six years ago (s002:p0149; R-013).
  - Put 橘's classroom flowers 「家の仏壇に」 (p0202).
- **Hm / H.** Hm mishears 「責任」 (s001:p1031–1041). H cooks a 「サプライズ」 at Hm's flat on the 14th (p0989–0990). H's rumour report: N 「修羅場」 / 「二股」 with council members (p0352–0364); 「どこかではっきりさせた方がいいぞ」 (p0374).
- **Council.** 桜井 calls Sk 夢子さん and Ti 馬剃ちゃん (s000:p1370, p1376). Why a 1st-year uses 夢子さん for a 2nd-year is unexplained (S-009). 放虎原: 「馬剃君と志喜屋はそういう仲なのだろう？」 (p1350); her teapot handle breaks (p1438).
- **小抜.** Peeks in, then 「先生そういうのも応援しちゃう」 (s001:p1552).

## 5. Material ordinary-life and family evidence

**温水 household (S-038–S-045).**
- *Parents.*
  - Both work: 「両親は共働きだから、佳樹がいままで過ごした時間が一番多いのは俺だ」 (s002:p1049, NP).
  - They go to a film together on the 11th (s000:p2996) and return by car on the 14th (「父さんたち帰ってきたな」 s002:p1151).
  - The mother gave N a box of chocolate 「みんなで食べろって」 (s001:p0888–0899). She painted Kj's nails on the 豊川 morning (s000:p0900–0901).
  - In N's reconstructed memory, the mother called the two-year-old 「お兄ちゃん」 (p2469–2482).
  - Kj's 「お母さんには内緒ですね」 (s002:p1179) positions the mother as the household norm-holder (INF).
- *Meals.*
  - N cooks curry with 八丁味噌 when the others are late (s000:p1539–1611); Kj makes the salad (p1562–1564).
  - Kj leaves N's lunch in the fridge on Saturday, and he forgets it (p0753; p1285–1286).
  - Kj cooks 「お兄様の好きなお稲荷さん」 for dinner (p1299).
  - 「昔からおやつは佳樹が作ってくれてたし」 (p3353–3354).
  - On the 14th Kj: 「お夕飯の支度をしないと」 (s002:p1152).
  - INF: Kj carries the larger share of meals.
- *Hosting 小鞠.*
  - Kj takes command: she has N run the bath, dismisses N from the 脱衣所 (「……お兄様、早く出ていってください」 s000:p3302–3311), lends a new gothic dress (「新品の服がこれしかなかった」 p3379–3380), and washes 小鞠's clothes (s001:p0064).
  - N brushes and vacuums the coat (s000:p3342–3343).
  - N walks 小鞠 to the tram stop carrying her bag, 「佳樹と出かける時のクセ」 (s001:p0069–0077).
  - Kj invites 小鞠 back with 「新しい入浴剤」 (s002:p1490–1491).
- *Shared technology.* N's calendar and storage are shared with Kj and password-locked by her (s000:p0595–0600).
- *Physical routines.*
  - 「お兄様バッテリーが０％」 back-hug (s000:p1553).
  - Pat requests (p0756).
  - Lap-sitting (s002:p1056–1057).
  - 「ちっちゃなころみたいに佳樹をギュッとしてください」 (p1089), which N does not remember doing (p1090).
  - Her room has 「壁の俺ポスター、また新作が追加されてる」 (p0806).
- *Family archive.* The album: 七五三, N's school entrance with a crying four-year-old Kj, a beach trip, and Kj's first 桃園中 photo with the quarrel over a joint photo (s002:p0817–0822, p0965–0991).
  - Annual chocolate from Kj since she was one (s000:p0153).
  - N's temple wish since childhood: 家内安全 (p0983–0984).
- *Places.* マッターホーン, 「我が家でもよく使う」 (s000:p2512); the 鬼祭, attended as children (p3250).

**Other households, money and study.**
- *八奈見.*
  - Her mother works at the 市役所 and asked her to buy office chocolate (SS s002:p1623–1624).
  - Y bought 文芸部 chocolate at カルミア and opened it herself (p1627, p1663–1667).
  - おぐらパン 「週に８回」 (s001:p0583).
  - The 豊川 bet ended in 割り勘 (s000:p1250–1252).
- *姫宮.* Lives alone (SS s002:p1679). H cooks at her flat on the 14th. The SS implies an overnight stay on Saturday (p1688–1697, INF).
- *Club.*
  - 「今年の部費は使い果たした」 (s001:p1383); 小抜 copies Kj's story in the staff room (p1387).
  - The 部誌作成体験 plan (s000:p2893–2898).
  - N gave 桜井 chocolate as thanks for the 見学会 materials, per 桜井: 「去年の学校見学会の資料をあげたら、お礼にって」 (s000:p1395–1396), with 「手作りらしいよ」 (p1380). INF: these were Kj's trial chocolates (cf. 「試作品３号」 p0468).
- *N's writing process.* 微生物図鑑 research; heroine 「猫耳眼鏡メイド」 (s000:p2859–2868).
- *Study and exams (NP).*
  - Term-end tests close the prologue week (s000:p0214).
  - Yk's 補習 and report.
  - 月之木 has sat five universities and failed one so far.
  - 玉木 has finished the 共通試験 and is studying for the national second-stage exam, reportedly at the borderline (s000:p2881–2884).
  - 甘夏's open class on Byzantium and plague (s001:p1652–1668).
- *Gon / 橘.* Gon owns 『暴れ剣客』 DVD boxes 78–89 (s001:p1408–1409). Her bonsai is the girls' age (s001:p0731).

## 6. Directed relationship developments

| direction | located evidence | readings (R = romantic; NR = non-romantic) | status |
|---|---|---|---|
| N→Kj | Interventionism (s000:p0508); surveillance; acceptance after meeting 橘 (s002:p0326–0327); 「積み重ね」 speech; loneliness admitted (p1051–1053); 「お兄ちゃんは降参する他ないのだ」 at the kiss (p1182) | NR: protective role, fear of change. No N-internal R statement | NR primary (INF); the jealousy component is OPEN |
| Kj→N | 大好き not denied (s002:p0717–0719); 「妹として愛してくれてる」 (p0730–0731); grove logic (R-011); fiction (s001:p1267–1355); 本命の妹チョコ; kiss with 「お母さんには内緒」; closing echo | R-type construal favoured by the grove's dialogic frame. Her self-statements concern presence and separation (p0721–0726) | UNRESOLVED (§10.1) |
| N→Y | Accepts food; reflection 「相当可愛いしモテる」 (s000:p1053) and why she stays when the club is no longer a refuge (p1059–1064); refuses the hand-feeding; 「クセになる」 (s002:p0529) | Comradeship, teasing habit; small R-compatible attention | UNRESOLVED |
| Y→N | Bet; 豊川 (her 楽しみ concerned 縁切り, R-017); stake claim (s002:p0433); hand-feeding offer and 「正解」 grievance (p0497–0498); SS 「女子扱いしないヤツ」 (p1705–1706) | NR: pride, 女子力, 先輩-style counsel. R: wants N's recognition as 女子 | UNRESOLVED; no self-statement of feeling |
| N→Km | Invites her; 「お前の友達だろ」 (s001:p0194); 「頼りになるな」 (p1521); bag-carrying; bath モヤモヤ and 「可愛──」 (s000:p3333–3334, p3391) | NR partnership, quasi-sibling care; a possibly attraction-tinged self-consciousness is now attested | NR primary with an R-compatible cue (revised from P) |
| Km→N | Extra heart; unexplained wrapping; watching; Sunday blush and 「１個だけ！」; 「そういうとこだぞ！」 (proximity); lie-detection; mood notice; 「部長、役立たず」 to Y | A: concealed gift. B/C: Kj-assisted leftover, club-reconciliation gesture | OPEN (§10.3) |
| Km↔Kj | Mute → question → defection; messaging; Kj's 「小鞠さんは放っておいていいんですか？」 (s001:p1561); 「小鞠さんにも？」 (s002:p1111–1112) | Kj coaching or reading 小鞠; 小鞠's curiosity and protectiveness (「姉歴、長いから」) | OPEN |
| N↔Sk | 「知り合い以上、友達未満」; selfie; game appointment; N keeps です/ます (「最近どうしてました？」 s002:p0002) | NR warming vs post-V04 「間違えた」 history | UNRESOLVED |
| N↔Ti | Tutoring 取引; withheld from Y; 「避けていませんか？」; 「毒牙」 suspicion | Obligation and goodwill; moral suspicion | NR |
| Yk→N | 隣の席 memory; arm-link 「正解はぬっくんでした！」 (s000:p1653); counsel; mood notice | Friendship and care (V01 feelings history) | NR in V05 behaviour |
| As→N | Bugging, care, chocolate | Courtesy and play (As is in a couple with Ay) | NR |
| Gon→橘 | Declines pursuit; 「どショック」 | OTHER_REPORT + INF love; childhood near-family bond (「家族みたいな友達みたいな」 s001:p0741–0742) | Mixed; no self-applied 好き |
| 橘→Am / Am→橘 | 「ずっと憧れてました！　ずっと好きでした！」 / 「私は教師だ」 + 「あと４年か……」 | N: 「恋愛も憧れも分ける必要なんてない」 (s002:p0299) | Declared; declined (precariously, comic) |
| Kj↔Gon | Quarrel → apologies both ways, 友チョコ, shears and a head-pat (s002:p1242–1265) | Close friendship; repair initiated by Kj at Gon's place | Repaired |

## 7. Linguistic and formal observations

### 7.1 Address and self-reference matrix (Δ = change or first attestation since U04)

| speaker → addressee/referent | V05 forms | locator | Δ |
|---|---|---|---|
| N → Y | 八奈見さん (speech); 八奈見 (narration) | passim | unchanged |
| Y → N | 温水君; 君 | s000:p0531; s002:p0433 | unchanged |
| N → Km | 小鞠; お前 | s000:p2998 | unchanged |
| Km → N | 温水; お前 | s000:p2991; s001:p1509 | unchanged in address |
| Km → N, said to Y | 「部長」 (referential, complaining) | s000:p2737 | **Δ** First Km 部長 since V03:s035:p0806 |
| Km → Kj | 「佳樹──ちゃん」; 「お前の妹」 → 妹さん | s001:p0023; p0042; s002:p1411 | Δ |
| Kj → Km | 小鞠さん | s000:p3277; s001:p1561 | Δ |
| N → Kj | 佳樹; お前 (once, startled); self-reference お兄ちゃん; parental imperatives 「聞きなさい」 | s002:p0863; s000:p0083, p2286; s002:p0904, p1459 | carried; more instances |
| Kj → N | お兄様 + desu-masu | passim | unchanged |
| Kj → 橘 | 橘君 (plain register) | s000:p0180 | Δ |
| 橘 → N | 温水さん → お兄さん | s001:p1181; p1566; s002:p0313 | Δ (N registers it: 「俺のこと『お兄さん』と呼んだか？」 s001:p1568) |
| 橘 → Kj / Gon | 佳樹さん / アサミ | s002:p0317; s001:p1411, p1425 | Δ |
| Gon → N | ヌクちゃんのお兄さん; お兄さん | s001:p1073; p1110 | Δ |
| Gon ↔ Kj | ヌクちゃん / ゴンちゃん | s002:p0710; s000:p0171 | carried |
| Gon → 橘 | 聡 | s000:p2204; s002:p0640 | Δ |
| N → Gon / 橘 | 権藤さん / 橘君 | s001:p0971; p1103 | Δ |
| N → Ti | Speech: 馬剃さん (s002:p0575, p0589) and 天愛星さん (p0541 → objection 「下の名前で呼ばないでください」 p0542; p0760, not objected to, during her nosebleed). Narration: mostly 天愛星さん; 馬剃さん also occurs (s000:p0275) | — | mixed; revised (R V23, D8) |
| Ti → N | 温水さん | s000:p0235 | unchanged |
| N → Sk | 志喜屋先輩 + です/ます | s001:p1680; s002:p0002 | carried |
| Sk → N / Ti | 温水君 / 天愛星ちゃん | s001:p1718; s000:p0337 | carried |
| Yk → N | ぬっくん (present); 温水 (memory insert) | s000:p1464; p1868 | Δ past form |
| Yk → Y / As | 八奈ちゃん / チハちゃん | s000:p1492; p1687 | carried |
| As → N | 温水さん; 和彦さん (to Kj); カズ君 (in role; 「口調まで変わってるぞ」 p2111) | s000:p2615; p2383; p2068 | Δ role-play |
| Y → Kj | 妹ちゃん | s000:p0498; s002:p1484 | — |
| 桜井 → Sk / Ti / Hb | 夢子さん / 馬剃ちゃん / ひば姉 | s000:p1370; p1376; p1426 | Δ |
| Hb → Ti / 桜井 | 馬剃君 / 弘人 | s000:p1350; p1438 | — |
| 甘夏 → N / 橘 | 温水; 「文芸部の部長」 / 「橘聡君、だったな」 | s001:p1644; s002:p0236 | Δ |
| N narration → 甘夏 | 甘夏ちゃん (alongside 甘夏先生 in speech) | s001:p1631, p1732 | narrational familiarity (S) |
| Hm → Y; Y → H | 杏菜; 草介 | s001:p1002; p0301 | carried |
| N → teachers | self-reference 自分 | s001:p1546 | carried |

**Third-person narrator naming (CA-CL-U05-015, R-014; revised).**
- The council Intermission writes 桜井君, with 君 (s000:p1372, p1379, p1384), but bare 天愛星 / 志喜屋 / 放虎原 (p1378, p1383).
- The grove scene writes アサミ / 佳樹 / 温水. The Friday and Monday scenes write ゴンちゃん.
- The SS writes 八奈見 (surname) but 華恋 (given name) (s002:p1614–1620).
- These asymmetries vary by section. P's "N-coloured naming" rival is weakened. The best description is section-specific naming close to the focal character's own usage (INF).

**Self-reference.**
- N: 俺; お兄ちゃん to Kj.
- Y: 私, zero あたし.
- Yk: あたし.
- Km: 私 (s000:p2960, calm). Also a truncated 「わ、わた、一人とか無理……っ！」 (s001:p0924), distressed, whose target (わたし or 私) is undeterminable.
- Kj: 佳樹; 私 only in her fiction.
- 桜井: 僕.
- Gon, 甘夏: 私.

### 7.2 Register and anchors
- **Gon's 三河 dialect (S-003).**
  - Features: じゃんね (s000:p2204; s002:p1305); だら / ら (s001:p0753; s002:p1238); かん (s000:p2208); ほいじゃ (p2214); -りん (s002:p0657, p1198, p1259); くれん？ (p0659); でね / だで (s001:p0741; s002:p0669); -とる (p0648); ど- (p0637, p1230); だもんで (s001:p1232).
  - Dialect leaks into her keigo to N under stress: 「お手洗いに行ってくるじゃんねっ」 (s002:p0166).
- **Kj's register split** (see 4.2). Her fiction shifts to 私 / 兄さん, which marks distance from her own address forms (OBS).
- **Km's fragmentation** rises with self-exposure (「…材料が足りなく、て！」 s001:p0822). It falls in logistics (「部室での対応が大切」 p1520).
- **Sk's ellipsis rhythm.** Her unbroken 「うん……」 (s002:p0027) is consent.
- **Y's 女子力** self-framing: 「──女子力、だよ」 (s000:p2799); SS p1710.
- **Ambiguity anchors.**
  - Kj 「…ちょっとだけ違うかもです」 (s002:p1167).
  - Y 「全然私の欲しかった答えじゃないけど」 (p0514).
  - Km 「１個だけ！」 (s001:p0822).
  - Kj's 「この服は対お兄様の────ごにょごにょ」 (s000:p3400–3401).
  - Kj's 「チョコをあげたい人」 (s000:p0106; referent unstated).

## 8. Illustration–prose findings (integrated register; all images viewed by P and S; 13 re-viewed by R)

| image | locator | depicted (viewed) | relation to prose | discrepancy / note |
|---|---|---|---|---|
| index-1, 3 (cover) | s000:p0000, p0005 | Long black hair, blunt bangs; brown sailor uniform, yellow tie, orange brooch; finger-hearts | No prose scene. Identified as 佳樹 by design match and by the afterword (paratext) | The finger-heart gesture is absent from the prose. The BW cover is a variant of the same art |
| index-4 (plate) | s000:p0006 | Yk in a red sleeveless crop/sports top with white stripes, leaning at N's desk; N (gakuran) chin on hand, facing the window. Label 「桃園中学3-2」; caption 「やっぱこの角度だ。ねえ、あたしこの席だったよね？」「いや……そうかな」 | Caption verbatim = s000:p1910–1911 | No school mark visible: S's "Tsuwabuki" is unsupported (R). N's window-gazing echoes the memory narration 「いつも窓の外を眺めて」 (p1803); INF that the image fuses memory and present (S) |
| index-5 (plate) | p0007 | Kj (orange turtleneck) presents 小鞠 in a black gothic dress, white collar with small crosses, lace headband, hairline braid, cross hairpins. Captions 「お兄様、感想はいかがですか？」 / 「……ば、馬鹿」; label 「いつもとちょっと違う」 | s000:p3371–3412; prose details match (p3373–3388) | **Not verbatim**: the prose has 「ほら、感想は…」 (p3382). The label repurposes N's 「いつもとちょっと違う罵倒だ」 (p3412) for her appearance. Kj's clothing and 小鞠's knee socks are not shown in the prose / not visible in the image respectively |
| index-6 (plate) | p0008 | Kj prunes a pine bonsai (sweat drop); Gon, short brown hair, hands behind back, smiling; caption 「どう育ってもそれはそれで──／いいじゃんね」 | Caption **verbatim** = Gon, s002:p1305 (dash after それで; P's "drops the dash" withdrawn) | Prose: Gon raises both hands 「降参とばかりに」 (p1304); the image shows hands behind back. Bonsai wires (p1267) not visible. Echoes 橘's 「どう育っても」 (s000:p2125) |
| index-7 (contents) | p0009 | Chibis: Y eating; an unidentified long-reddish-haired Tsuwabuki girl with black headband; Kj; a brown-bob 桃園 girl (= Gon by design) | — | Two of four chibis are middle-schoolers |
| index-9 | p0019 | Monochrome title page | — | — |
| index-10 (character page) | p0020 | 17 cards | Paratext | **Both 袴田 and 橘 are absent.** Tk, Tm and Ay are carded despite little or no V05 presence. Kj's card says 中学2年生 and omits 副会長 |
| index-15 | s000:p0138 | Glyph 叱 | Witness artefact | — |
| index-18 | p0212 | Kj in frilled apron over sailor uniform, spatula, wink, finger to lips | After 「ひ・み・つ、です」 (p0211) | Prose gives the apron (p0066) but not a uniform at home |
| index-49 | p1077 | Y in profile, coat, hair loose, dark nails, drop earring, hand at lips | Between Y's offer to tie her hair back (p1076) and 「横顔を見せつけてくる」 (p1079) | Nails and earring unattested for Y; prose nail-polish that morning is **Kj's** (s000:p0900–0901). Hair loose vs the offer to tie it |
| index-62 | p1405 | Ti (badge 馬剃天愛星), spiral eyes, one hand at nose; 桜井 with ? marks | After 「両手で鼻を押さえた」 (p1404) | One hand vs 両手 |
| index-92 | p2186 | Tall Gon from a low angle, mole by the mouth, hoe handle | After 「肩にクワを担いだ背の高い女生徒」 (p2185) | Mole is a design detail |
| index-102 | p2422 | Yk (crop top, lemon pin) princess-carries a startled Kj, winking | After p2421 | Exact |
| index-141 | s001:p0000 | 小鞠 in goth dress and apron stirring; N eyes closed, sweat | Cooking, s000:p3469–3486 | N's embarrassment visualised |
| index-173 | s001:p0843 | Y holds the sphere; insets of 小鞠, Yk, N | 「思わず黙りこむ三人」 (p0842) | Exact |
| index-205 | s001:p1717 | Sk leans back against a blushing N | 「自撮りのシャッター」 (p1714–1716) | No phone visible: selfie framing is INF. N's blush is not narrated |
| index-215 | s002:p0225 | 甘夏 with mug and spiral eyes; 橘 blushing | After p0220–0224 | 橘's only depiction |
| index-250 | s002:p1172 | Kj kisses N's cheek; N in blazer and tie, Kj in sailor uniform | p1171 | Uniforms plausible but unstated |
| index-275 | post-colophon | ガ報 No.191 wrap: 「佳樹が手作りチョコを贈るのは──まさかの兄以外!?」; 「ブラコン妹×シスコン兄」 | Paratext | Publisher misdirection |
| index-276–278, 280–283 | post-colophon | Adverts, media news, prize results, Q&A, editors' notes | Paratext | No Makeine content |
| index-279 | post-colophon | 「負けヒロインキャラ総選挙 in 豊橋カルミア杯」 poster (Y, Yk, 小鞠, Kj, Sk; taglines) | Paratext | Marketing labels (e.g. 「兄ラブなパーフェクト妹」) are not evidence |
| index-65, 220 | — | 叱 glyphs, unreferenced | — | R-021 |
| BW cover / i001 | BW-V05:s000, s002 | Kj finger-heart variant; colophon 2023-03-17 | Paratext | — |

**Synthesis (S-066, revised per R V21).**
- (1) The monochrome inserts follow the depicted moment and add reaction faces (spirals, sweat, insets).
- (2) Colour-plate captions are verbatim (plates 4, 6) or near-verbatim (plate 5). CA-CL-U05-001 is revised accordingly.
- (3) The programme is **mixed**. Publisher paratext (cover, ガ報 blurb) misdirects toward Kj. The story plates and contents page foreground Gon before the prose does (plate 6, the contents chibi, Gon's card). The character page omits 橘, but also 袴田, so "withholding to protect the misdirection" has salience and space as rivals.
- (4) Images can establish costume, design and staging. They cannot establish Kj's motive for the kiss, Sk's intent, whether N admired Y's profile, or 小鞠's feelings.

## 9. Evidence locators and short anchors

| ID | locator | anchor | status | supports |
|---|---|---|---|---|
| CA-EV-U05-001 | s000:p0180 | 「それじゃまた学校で── 橘 君」 | OBS | Kj's plain register |
| CA-EV-U05-002 | s001:p1520 | 「部室での対応が大切」 | OBS | 小鞠's fluent logistics |
| CA-EV-U05-003 | s000:p0106 | 「チョコをあげたい人がいますし」 | SELF_REPORT | Seed; referent unstated |
| CA-EV-U05-004 | s000:p0607 / p0632 | 『お友達と勉強会』 | OBS | Calendar edit |
| CA-EV-U05-005 | s000:p2737 | 「ここんとこ部長、役立たずだし」 | OBS | Km referential 部長 |
| CA-EV-U05-006 | s000:p2746–2747 | 「私、知らないんだけど」 | OBS | Y's non-knowledge |
| CA-EV-U05-007 | s000:p2881–2884 | 「早くも１つは落ちている」 | NP | Exams |
| CA-EV-U05-008 | s001:p0163–0170 | 「一つだけ赤みの強いハート形」 | OBS + N's INF | The heart |
| CA-EV-U05-009 | s001:p0822 | 「１個だけ！　その、材料が」 | SELF_REPORT | 小鞠's cover |
| CA-EV-U05-010 | s001:p0759 | 「きっと告白することになる」 | SELF_REPORT | Kj's (accurate) expectation |
| CA-EV-U05-011 | s002:p0220 | 「ずっと好きでした！」 | OBS | 橘→甘夏 |
| CA-EV-U05-012 | s002:p0719 | 「佳樹、妹だよ?!」 | OBS (3rd person) | Kj: unspeakable |
| CA-EV-U05-013 | s002:p0735 | 「──男の人なんだもん！」 | SELF_REPORT of belief | Kj's belief |
| CA-EV-U05-014 | s002:p0865 | 「一つの飲み物を二人で飲んで」 | OTHER_REPORT (Kj) | Eve source |
| CA-EV-U05-015 | s002:p0945–0946 | 「このまま誤解していてもらおう」 | SELF_REPORT | Kj's exploitation |
| CA-EV-U05-016 | s002:p1137 | 「本命の妹チョコです！」 | OBS | Invented category |
| CA-EV-U05-017 | s002:p1338 | 「文芸部の連中からはもらえなかった」 | NP | Tally |
| CA-EV-U05-018 | s002:p0490 / p0498 | 「先に言うことないかな」 / 「正解だ」 | OBS / NP | Y's ask |
| CA-EV-U05-019 | s001:p1032–1033 | 「ＪＫの歯形つきチョコを」 | NP | 部長 reason |
| CA-EV-U05-020 | s000:p1395–1396 | 「資料をあげたら、お礼にって」 | OTHER_REPORT | N→桜井 |
| CA-EV-U05-021 | s002:p1440–1449 | 『臨時入構証』 | OBS | Kj's access |
| CA-EV-U05-022 | BW-V05:s001:p0146–0147 | 「無理してツワブキを目指した」 | SELF_REPORT | School choice |
| CA-EV-U05-023 | s002:p0578 | 「生徒会長の選挙に出馬する」 | SELF_REPORT | Ti's plan |
| CA-EV-U05-024 | s002:p0020–0027 | 「じゃあ今度──二人で行きますか」 | OBS | N–Sk |
| CA-EV-U05-025 | s000:p0171–0172 | 「ゴンちゃんは────うん」 | OBS | Fair-play clue (R-001) |
| CA-EV-U05-026 | s001:p1596–1597 | 「秘密にする約束だったのに」 | OBS | 橘's secrecy (R-002) |
| CA-EV-U05-027 | s002:p0205–0208 | 「無理言って、先生に会いに」 | SELF_REPORT | 橘's initiative |
| CA-EV-U05-028 | s001:p1015–1018 | 「あの丸いやつだよね？」 | OBS | Hm's chocolate = sphere |
| CA-EV-U05-029 | s002:p0392–0394 | 「自分用のチョコを買う日」 | SELF_REPORT | Y's truffles |
| CA-EV-U05-030 | s002:p0403 | 「温水君にも１個あげる」 | OBS | Y gives |
| CA-EV-U05-031 | s000:p3333–3334 | 「同級生の女子が入ってる」 | NP | モヤモヤ trigger |
| CA-EV-U05-032 | s002:p1111–1112 | 「小鞠さんにも？」 | OBS | Kj expected 小鞠's chocolate |
| CA-EV-U05-033 | s001:p0214 | 「不義理が許されたような」 | NP | N's uptake of the heart |
| CA-EV-U05-034 | s002:p0703–0705 | 「一緒にいられるのは１年だけ」 | OTHER_REPORT (Gon quoting Kj) | Prior separation anxiety |
| CA-EV-U05-035 | s002:p0569 | 「彼女の兄妹愛に心打たれました」 | OTHER_REPORT | Outsider frame |
| CA-EV-U05-036 | s002:p0032–0037 | 「市の生徒会合宿」 / 「似てる」 | OBS | Kj met Sk (and Ti) at the summer 合宿 |
| CA-EV-U05-037 | s000:p0036–0041 | 「家族にチョコをもらう日だ」 | NP | Tally frame |
| CA-EV-U05-038 | s000:p1529 | 「ついてきて彼氏さんの情報を」 | OBS | Yk instigates |

## 10. Competing interpretations and counterevidence

### 10.1 Kj's love for N (CA-CL-U05-016; R §2.1; S X-13/X-14). Status: UNRESOLVED / HYP

**(A) Romantic-type attachment judged unspeakable.**
- 「言えるわけないじゃん！　佳樹、妹だよ?!」 (s002:p0719).
- The grove's argument logic (R-011). Gon disputes Kj's claim that N loves her 「妹として」 with 「そんなの分かんないじゃん！」 (p0730–0732). Kj rebuts by citing N's supposed romantic object, 男の人 (p0733–0735). Both speakers therefore treat N's capacity to love her other than as a sister as the point at issue. Gon's 「自分の物にしたいんだら?!」 (p0713–0714) and 「私と同じじゃん！」 (p0727) point the same way.
- Kj's fiction (implied pregnancy).
- The closing echo (L5).
- The V04 ideal-partner list (V04:s016:p0039).
- The kiss with 「お母さんには内緒」.

**(B) Intense sibling attachment and separation anxiety.**
- Her positive statements are about presence: 「お兄様がいて、それだけで佳樹はいいの！」 (p0725–0726).
- And separation: 「兄妹なんていつかは離れ離れになるんだよ！」 (p0721–0722), already confided earlier (R-010).
- Her motive for the deception is to be looked at (p0998).
- 「本命の妹チョコ」 keeps her inside the sister frame.
- The epilogue programme is 「素敵な過去を積み上げていこう」 (p1466–1469).
- Ti's outsider label: 兄妹愛 (R-008).
- Counterweight to the grove logic: the parallel Gon offers is her own non-pursuit (「付き合いたいわけじゃないでね」 p0672), so 「同じ」 cuts both ways.

**(C) Mixed.**

**Narrator's framing (NP, not fact).**
- 「佳樹は俺たちの関係を二人に投影している」 (s002:p1046).
- 「お兄ちゃんは降参する他ないのだ」 (p1182).

**Adjudication.** The dialogic frame of the grove scene favours a romantic-type construal over a purely familial one. Kj never self-applies 恋 or 異性 to N. Her 「異性として好きとかじゃなくて」 (s002:p0928) concerns 橘. P's "both equally supported" is revised: the balance tilts slightly toward (A) at the level of the scene's argument, while Kj's self-description stays within (B).

**Discriminators.** An explicit Kj statement using 恋 or 異性 about N. Whether she treats a future partner of N as a rival or as a loss.

### 10.2 The Eve sighting (CA-CL-U05-017, revised per R V04)
- **Resolved.** The source of Kj's 「男の人」 belief: N at the café with a male senior, sharing a カップルストロー (s002:p0856–0870). By event this is the V04 Tm café scene (V04:s027:p0215–0232). Tm is unnamed in V05.
- N's Sk assumption survived until this moment: 「志喜屋先輩はどこかからどう見ても女性」 (p0861).
- **Not reconciled.** Kj's V04 remark 「あの方、ツワブキの方ですよね？　夏の合宿で見覚えがあります！」 (V04:s033:p0030).
  - V05 shows Kj attended last summer's 市の生徒会合宿, where Sk was (s002:p0032–0037) and where Ti met her (p0553–0555, p0569). The 合宿 remark therefore fits Sk well.
  - Per carried state, Kj had also watched the 文芸部 camp, which would fit Tm.
  - Whether the V04 「あの方」 is the same person as the V05 male senior is OPEN.
- After N's 「ラブラブの彼女がいるし、単なる代打」 (p0875), Kj's 「…………ホントに？」 and 「複雑な表情でホッと息をつく」 (p0876–0879) leave her conviction unstated (S-081). A rival reading: 「男の人なんだもん！」 was partly a rhetorical shield in the quarrel. Against it: she raises Eve spontaneously at home (p0856).

### 10.3 小鞠's red heart (CA-CL-U05-014; S X-10; R V07 / D6). Status: OPEN
- **(A) Concealed personal gift.**
  - A single extra heart.
  - Private wrapping, with N's question about when it was wrapped unanswered (s001:p0154–0156).
  - The insistence 「し、試食しろ」.
  - Watching him eat.
  - The Sunday blush and 「１個だけ！…材料が足りなく、て！」 (p0822–0824).
  - The V01 confession history.
- **(B) Leftover made with Kj's cassis sauce, possibly with Kj's help.**
  - N's inference (p0172–0174; p0823).
  - Kj's stage-management of 小鞠's appearance (「対お兄様の────ごにょごにょ」 s000:p3400–3401).
  - Kj's 「小鞠さんにも？」 (s002:p1111–1112), which fits coaching as well as Kj's reading of 小鞠.
  - P's earlier support "Kj dismissed N from the kitchen" is withdrawn: the dismissal is from the 脱衣所 (s000:p3302–3311).
- **(C) Club-reconciliation gesture.**
  - N's own uptake: 「文芸部への不義理が許されたような気がした」 (s001:p0214; R-003).
  - Weakened by the heart's exclusion from the Sunday box (S).
- (A) and (B) are compatible. S's ranking A > B is not compelled. Private motive is not established.

### 10.4 Y and N
- Y's truffles: self-purchased (R V09).
- The sphere: made at Hm's and shared with the club.
- The 女子扱い grievance is the strongest R-compatible cue, and it is presented as pride and 女子力 (SS).
- 「正解だ」 fixes the grievance topic as the refused hand-feeding. The wanted answer remains OPEN (§4.3).
- Counter-generalisation: Y's sharpness about N's time with Yk and Ti matches her sharpness over food and status (S-072).

### 10.5 Growth vs reiteration (CA-CL-U05-018, EVALUATION)
- For growth: 部長 initiatives (R-019); accepting Yk's and Y's counsel; the 「正しいからって正解とは限らない」 maxim; H's and Y's reports.
- Against: N repeats acting on a misread; he does not self-correct his surveillance; he hides problems from the club.
- Best description: consolidation with relapses.

### 10.6 「チョコをあげたい人」 (R-018)
- The referent is never stated. Two candidates:
  - N, who receives a pre-wrapped 本命の妹チョコ from her desk drawer (s002:p1128–1137);
  - Gon, who receives a 友チョコ (p1252).
- Kj's prologue probe 「あら、お兄様は佳樹があげなくても学校でもらえるでしょう？」 (s000:p0088–0093) recurs at s002:p1100, now explained as 「女子のプライド」 (p1105; S-018).

## 11. Independent review findings and DISPOSITION

Each item was re-checked against the reading copy (and, for the witness sites, against the grep output) before a decision. "P" = principal, "S" = specialist, "R" = reviewer.

### 11.1 Reviewer verdicts (REVISE / REJECT / UNRESOLVED, and CONFIRMED-with-revision)

| R item | finding | disposition | basis / reason |
|---|---|---|---|
| V01 | 橘 joined the 見学会 deliberately to meet 甘夏; Kj and Gon knew | ADOPTED | s002:p0205–0208, p0266–0268 verified; §2 rewritten |
| V02 | Secrecy partly promise-bound (橘's request; Kj's 「相手の方に迷惑」) | ADOPTED | s001:p1596–1597; p0035; layered-secrecy account in §2 |
| V03 | "Kj's (mistaken) expectation" is wrong; her expectation was accurate | ADOPTED | s001:p0759 vs s002:p0220 |
| V04 | Eve: resolved for the 男の人 belief; the V04 合宿 remark is unreconciled | REVISED | Adopted, with an addition: V05 shows Kj attended the city council 合宿 where Sk and Ti met her (s002:p0032–0037, p0553–0569). The 文芸部 camp (Tm) is a rival. OPEN (§10.2) |
| V05 | Kj's love: balance revised; grove logic; R-008/010/020 | ADOPTED | §10.1. "Both equally supported" withdrawn; a slight tilt to (A) at scene level |
| V07 | Heart: "kitchen" misreading; add 「小鞠さんにも？」, the wrapping, N's uptake | ADOPTED | s000:p3302–3311 (脱衣所) verified; s002:p1111–1112; s001:p0154–0156, p0214 |
| V08 | Tally is a narrated category, not concealment; S should not count family gifts | ADOPTED | s000:p0036–0041; s002:p0453–0456, p1336 (L3) |
| V09 | Y's truffles self-bought; Hm's chocolate = the sphere; SS → 文芸部 | ADOPTED (residual HYP kept) | s002:p0392–0394; s001:p1015–1018; s002:p1704–1705. The residual: 女子力 display aimed at the ヤツ |
| V10 | 「正解だ」 flags Y's grievance topic | ADOPTED | s002:p0497–0498 |
| V11 | モヤモヤ trigger is the bath, not Km–Kj bonding | ADOPTED | s000:p3333–3334, p3410–3414; N→Km row revised |
| V12 | 「優しいお兄ちゃんを演じる」 is tactical | ADOPTED | s000:p1612–1613 |
| V13 | 責任 reason supplied (歯形); jealousy rival low-weight | ADOPTED | s001:p1022, p1032–1033 |
| V15 | Gon insert opens with Kj's profile; Monday shifts Kj→Gon | ADOPTED | s002:p0624–0626; p1281–1285, p1300–1302 |
| V17 | Dropped-character witness sites are intact | ADOPTED | Verified intact. The error arose from display truncation in P's own grep command, not from the witness |
| V18 | Plate 6 caption is verbatim (dash present) | ADOPTED | Image re-viewed: 「…それはそれで──」／「いいじゃんね」 |
| V20 | Both 袴田 and 橘 are absent from the character page | ADOPTED | index-10 re-viewed; 17 cards |
| V21 | The visual programme is mixed, not uniformly misdirecting | ADOPTED | §8 synthesis |
| V22 | Kj did not plan 橘's confession "for 橘's sake" | ADOPTED | s002:p0207, p1019–1021, p1039–1044 |
| V23 | N says 天愛星さん aloud at least twice | ADOPTED | s002:p0541, p0760 verified |
| V24 | The book list is N's inference | ADOPTED | s001:p1452–1455, p1461 |
| V25 | Yk's 借り context: 陸上部 on the day | ADOPTED (as INF) | s001:p0310–0311 |
| V26 | 「そういうとこだぞ」 follows physical proximity | ADOPTED | s001:p1524, p1537, p1549 |
| V27 | 小鞠 herself proposed N's house | ADOPTED | s000:p2991 |
| V28 | Intelligence framing: Km offers; 「テイ」 is N's gloss | ADOPTED | s000:p2960, p2980; s001:p0113–0115 |

**Reviewer's principal–specialist disagreements (R §5).**

| R item | disposition | note |
|---|---|---|
| D1 | ADOPTED | — |
| D2 | ADOPTED | — |
| D3 | ADOPTED | Gon's love is OTHER_REPORT + INF |
| D4 | ADOPTED | — |
| D5 | ADOPTED | — |
| D6 | OPEN | — |
| D7 | ADOPTED | — |
| D8 | ADOPTED | N's spoken forms for Ti are mixed |
| D9 | ADOPTED | Emphasis readings are kept as INF; s002:p0898–0904 is OPEN |

**Reviewer's prediction rescoring (R §7).** ADOPTED, except U05-15:
- U05-15 is kept at PARTIAL. Its HIT condition depends on reading 「対お兄様」 as Kj stage-managing 小鞠 for N, which is not established (§10.3). Scoring is now consistent with the record's OPEN status.
- PRED-35's planting note and PRED-26's Ti route are ADOPTED.
- PRED-36 (low specificity) is dropped.

**Reviewer's NSO errors 1–7.** All ADOPTED. NEUTRAL_STATE_OUT is corrected:
1. 甘夏's teaching practice was at アオキ小.
2. 子供会 is Gon–橘.
3. 製本 was answered.
4. The book list is N's inference.
5. Y's chocolate made at Hm's = the sphere.
6. N infers Gon's feelings.
7. The Eve caveat is added.

**Reviewer's omissions.** All ADOPTED into §§3–5:
- the Kj profile;
- Ti's account of Kj's leadership;
- Kj's council labour;
- N's prologue tally frame;
- Yk as instigator;
- N's memory of fleeing Kj;
- 橘's back-story;
- 河合 as 桃園中 president (in NSO).

**Reviewer's coverage limitation.** R did not read the 桃園中 Tuesday chapter (s000:p1616–2701), most of the embedded texts, s001:p0508–0697 / p1066–1266 / p1605–1744, or BW-V05. P's and S's findings located only there are retained on P's and S's reading, unaudited by R:
- bug audio and placement;
- As's role-play;
- memory inserts;
- Yk's 隣の席;
- the Sk photo exchange;
- Y's and 小鞠's texts;
- the BW backstory.

P and S agree on all of these except the order of Yk's name knowledge (OPEN).

### 11.2 Specialist findings conflicting with or additional to P

| S item | disposition | note |
|---|---|---|
| S-001 N's お兄ちゃん self-reference and parental imperatives | ADOPTED | §7.1 |
| S-002/003/004 register profiles; dialect inventory | ADOPTED | §7 |
| S-009 桜井's 夢子さん unexplained | ADOPTED (OPEN) | — |
| S-012 genre framing misdirects N himself | ADOPTED | L2 |
| S-017 2nd-birthday memory flagged as reconstructed | ADOPTED | 4.1 |
| S-018 Kj's prologue probe recurs at s002:p1100 as 「女子のプライド」 | ADOPTED | 10.6 |
| S-020 cheek-chocolate frame reversed in the epilogue | ADOPTED | L5 |
| S-025 お稲荷さん as a coded "I know" | ADOPTED (INF) | R confirmed |
| S-037 Kj's fiction implies pregnancy | ADOPTED (INF) | R confirmed |
| S-038–051 household and money register | ADOPTED | §5 |
| S-042 Kj planted or returned the bugs | ADOPTED as INF | Only As's 「モリアーティ」 supports it |
| S-052c index-4 "Tsuwabuki" track top | REJECTED | No mark visible (R) |
| S-052h 橘's omission protects the misdirection | REVISED | 袴田 is also absent; rival explanations exist |
| S-066(3) visual programme reinforces the misdirection | REVISED | Mixed (V21) |
| S-068 "plans 橘's confession for 橘's sake" | REVISED | V22 |
| S-070 Gon's 好き never self-applied | ADOPTED | P corrected |
| S-074 Ti's 「来週は──あれ」 = Valentine's | ADOPTED (INF) | s000:p0277–0282 verified |
| S-075 counts the mother's and Kj's chocolates against N's tally | REVISED | Outside N's stated non-family frame (V08) |
| S-076 Kj lies once | ADOPTED | — |
| S-077 (D1) N's Ti forms: one spoken slip | REVISED | At least two spoken 天愛星さん |
| S-081 Kj's conviction unstated | ADOPTED | — |
| S-084 Yk's name knowledge: BW vs memory | ADOPTED (OPEN) | — |
| S X-10 heart: HYP A > B | REVISED → OPEN | §10.3 |
| S X-11 visit motive not stated | REVISED | 小鞠 proposed the venue |
| S §10 emphasis dots "not used" | REJECTED with reason | Run counts consistently match a following word. Readings are kept as INF, and the 6-dot site is OPEN |
| S-087 瑠璃色 王国/帝国 | ADOPTED | — |
| S epilogue-triad attribution by voice | ADOPTED | Middle line weakest |

### 11.3 P items withdrawn or corrected at integration (summary)
- §0.1(d) dropped characters: withdrawn.
- Plate-6 dash: withdrawn.
- "No 袴田" corrected to "no 袴田 and no 橘".
- 「優しいお兄ちゃんを演じる」 as a role statement: withdrawn.
- モヤモヤ object: corrected.
- Kitchen/脱衣所: corrected.
- CL-012 (truffles as a masked gift): rejected as framed.
- "Kj's (mistaken) expectation": withdrawn.
- "happens to meet": withdrawn.
- Book list as fact: corrected.
- Gon "self-described love": corrected.
- 子供会 attribution (NSO): corrected.
- 甘夏 practice location (NSO): corrected.
- 製本 "unanswered" (NSO, PRED-35 note): corrected.
- Y's 「すごく楽しみにしてた」 (§6 Y→N): corrected to the 縁切り referent.

## 12. Prediction ledger

### 12.1 Entering expectations (CA-PRED-U05-01…22), corrected

DS = discriminating; LI = low-information.

| ID | expectation (short) | score | info | locator / note |
|---|---|---|---|---|
| 01 | First marker 1 Jan–14 Feb | HIT | DS-moderate | s000:p0030–0035 |
| 02 | ～N敗目～ 3–5 + ≥2 Intermissions | HIT | DS | 4 + 3 (s000:p0010–0018) |
| 03 | Non-N section focal on a new character | HIT (provisional) | DS | SS internal to Hm (s002:p1674); council closes on 桜井 (s000:p1442–1447). Provisional: whether Hm had an earlier non-N section is not checkable within the admitted state |
| 04 | Km addresses N with zero 部長; bare 温水 | HIT (letter) | DS | One referential 部長 to Y (s000:p2737) |
| 05 | N↔Y address unchanged | HIT | LI | — |
| 06 | Y zero あたし | HIT | LI | grep-verified |
| 07 | Pen recurs | MISS | DS | Y's red ballpoint (s000:p0516) is a different object |
| 08 | ⚠ Exam with outcome | HIT | DS | s000:p2881–2884 (NP) |
| 09a | ⚠ Valentine's referenced | HIT | DS-moderate | Central |
| 09b | A club member gives N chocolate | HIT | DS | Y: 「温水君にも１個あげる」 (s002:p0403); Km's bag (s001:p0157) |
| 10 | Muffler recurs | HIT | DS | s000:p0796–0805 (not worn, 「なんとなく」) |
| 11 | Yk's 2nd-year thread resumes with N | MISS | DS | 補習 only (s000:p0455) |
| 12 | Embedded club text (weak) / Km serial (strong) | HIT / MISS | weak LI; strong DS | Three embedded texts; no 婚約破棄 |
| 13 | N not shown learning s027 | HIT | LI | Low opportunity |
| 14 | Kj's Eve witness stays unresolved | PARTIAL | DS | Falsifier ("named") not met. The belief source is answered; the V04 合宿 remark is unreconciled |
| 15 | Kj breaks 見守らせて | PARTIAL | DS | Manipulation of N's perception (s002:p0945–0946); nudge about 小鞠 (s001:p1561). No intervention in a romance of N's established |
| 16 | Marked N↔Y food transfer | HIT | DS-moderate | s000:p0854; p1250–1252; s001:p0695–0703, p0896 |
| 17 | N withholds, with narration flagging it | HIT | DS-moderate | s002:p0375; s001:p0910–0911; s002:p1418–1420 |
| 18 | All plate captions in-prose | PARTIAL | DS | Plate 5 only (お兄様 vs ほら); plate 6 verbatim |
| 19 | Sk sequel re Ti and N | HIT (weak) | test too loose | s000:p0298, p0337ff; council p1320–1339 |
| 20 | N 部長 self ≥1; outsiders ≥2 | HIT | DS | s001:p1031–1032; 橘 p1181; 甘夏 p1644 |
| 21 | No pairing | HIT | LI | — |
| 22 | BW: N first person, comic, inconsequential, Y or Kj | PARTIAL | DS-moderate | Backstory-consequential (BW-V05:s001:p0146–0147) |

**Tally.**
- Discriminating HIT 11: 01, 02, 03p, 08, 09a, 09b, 10, 16, 17, 19w, 20.
- LI HIT 4: 05, 06, 13, 21.
- Letter-HIT 1: 04.
- PARTIAL 4: 14, 15, 18, 22.
- MISS 3: 07, 11, 12-strong.

**Information-content note.** Hits cluster on structure, address and ordinary-life patterns. Misses cluster on V04 object-continuity: the pen, the serial, Yk's thread. No entering item anticipated the volume's consequential new content: the Gon axis, 橘→甘夏, or Kj's grove disclosure.

### 12.2 Carried U04 predictions

| ID | score | note |
|---|---|---|
| U04-23 | HIT (LI) | — |
| U04-24 | HIT | The prediction is about address; the token at s000:p2737 is referential, said to Y |
| U04-25 | HIT (LI) | — |
| U04-26 | HIT | 温水さん; spoken 天愛星さん at s002:p0541, p0760 |
| U04-27 | UNTESTED | Ti does not name Tk |
| U04-28 | MISS | — |
| U04-29 | HIT | — |
| U04-30 | HIT (LI) | — |
| U04-31 | HIT | — |
| U04-32 | MISS | — |
| U04-33 | MISS | — |
| U04-34 | HIT | — |
| U04-35 | UNTESTED | No わたし token; 「わ、わた、」 (s001:p0924) cannot trigger the conditional |
| U04-36 | HIT | — |
| U04-37 | HIT (LI) | — |

Tally: HIT 10 · MISS 3 · UNTESTED 2.

### 12.3 New predictions for U06

These are anchored to planted V05 text. No contamination was detected by R. ⚠ marks a generic seasonal prior.

| ID | expectation | falsifier | info | conf. |
|---|---|---|---|---|
| CA-PRED-U05-23 | First dated or seasonal marker falls after 15 Feb and by 30 Apr | earliest marker outside the window | LI | Medium-high |
| CA-PRED-U05-24 | ⚠ A pass/fail outcome for Tm's national exam or Tk's private-university applications is stated | none stated | DS | Medium |
| CA-PRED-U05-25 | Kj is physically at Tsuwabuki in ≥1 scene, citing the 臨時入構証 or the president's permission | no such scene | DS | Medium |
| CA-PRED-U05-26 | N is not shown learning the grove-scene content (s002:p0717–0735). Note that Ti, present for its end, is a possible route | a scene where N learns it | DS | Medium |
| CA-PRED-U05-27 | No explicit statement of who made 小鞠's heart, or for whom | an explicit statement | DS | Medium |
| CA-PRED-U05-28 | Km addresses N as 温水 / お前, with zero vocative 部長 | any vocative 部長 | DS | Medium |
| CA-PRED-U05-29 | Y zero あたし; N↔Y address unchanged | any | LI | High |
| CA-PRED-U05-30 | The N–Sk two-person game outing is shown or referenced | no reference | DS | Medium-low |
| CA-PRED-U05-31 | Yk's 進級 / 補習 outcome is stated | none | DS | Medium-low |
| CA-PRED-U05-32 | ≥2 non-N third-person sections, ≥1 disclosing what N lacks | fewer | DS-moderate | Medium-high |
| CA-PRED-U05-33 | Ti objects to her given name (or equivalent) ≥1 | none, though N says 天愛星さん in her hearing | DS | Medium |
| CA-PRED-U05-34 | ⚠ White Day or お返し is referenced (planted s002:p1338–1339) | none | DS | Medium-low |
| CA-PRED-U05-35 | The 部誌 (binding, upload or the 作成体験) is referenced as an object or task | none | DS | Medium-low |
| CA-PRED-U05-37 | No romantic pairing for N | a mutual declared pairing | LI | Medium-high |
| CA-PRED-U05-38 | Ti's presidential-candidacy plan is referenced again | none | DS | Medium-low |
| CA-PRED-U05-39 | Y's 女子扱い grievance (SS) is voiced to N, or N is shown treating Y as 女子 in a way the narration marks | neither | DS | Low |
| CA-PRED-U05-40 | Kj uses 私 as self-reference to N at least once | none | DS (expect a MISS; tests stability) | Low |

CA-PRED-U05-36 has been withdrawn (low specificity).

## 13. Unit diagnostic register

| # | ID | tag | anchor / locator | why diagnostic |
|---|---|---|---|---|
| 1 | CA-DX-U05-01 | LITERARY | 「──男の人なんだもん！」 s002:p0735 | Disclosure in a third-person scene N does not hear. Tests knowledge attribution to N |
| 2 | CA-DX-U05-02 | ROMANCE-COMPETING | 「佳樹、妹だよ?!」 p0719 + grove logic p0730–0735 | Romantic-type vs familial construal; the scene's frame vs Kj's self-statements |
| 3 | CA-DX-U05-03 | SUBTLE-CHAR | 「一つだけ赤みの強いハート形」 s001:p0165; 「１個だけ！」 p0822 | Maker and intent unstated. Attribution trap |
| 4 | CA-DX-U05-04 | COUNTER-GENERALISATION | 「文芸部の連中からはもらえなかった」 s002:p1338 vs 「１個あげる」 p0403 | A narrated category, not the facts |
| 5 | CA-DX-U05-05 | LING-AMBIGUITY | Km 「部長、役立たず」 s000:p2737 | Referential 部長, said to a third party |
| 6 | CA-DX-U05-06 | LITERARY | 「無理言って、先生に会いに」 s002:p0207; 「ずっと好きでした！」 p0220 | Misdirection inversion. The 見学会 was deliberately sought |
| 7 | CA-DX-U05-07 | SUBTLE-CHAR | 「このまま誤解していてもらおう」 s002:p0945–0946 | Self-reported exploitation, layered with promise-keeping (s001:p1596–1597) |
| 8 | CA-DX-U05-08 | ORDINARY-LIFE | 自分用のチョコ s002:p0392–0394; sphere = Hm's s001:p1015–1018 | Provenance of chocolates. Over-reading trap |
| 9 | CA-DX-U05-09 | LING-AMBIGUITY | 「先に言うことないかな」 → 「正解だ」 s002:p0490–0498 | Topic flagged; wanted answer open |
| 10 | CA-DX-U05-10 | SUBTLE-CHAR | 「同級生の女子が入ってる…モヤモヤ」 s000:p3333–3334 | The object of a state is easily misplaced |
| 11 | CA-DX-U05-11 | LITERARY | 「ゴンちゃんは────うん」 s000:p0171–0172 | Fair-play clue in the seeding call |
| 12 | CA-DX-U05-12 | LING-AMBIGUITY | Gon dialect: 「やめてくれん？」 s002:p0659; 「じゃんねっ」 p0166 | Dialect as a stress marker. 好き never self-applied |
| 13 | CA-DX-U05-13 | ROMANCE-COMPETING | 「本命の妹チョコです！」 s002:p1137 | Invented category |
| 14 | CA-DX-U05-14 | COUNTER-GENERALISATION | BW-V05:s001:p0146–0147 | N chose the school with Kj's preference in mind |
| 15 | CA-DX-U05-15 | LITERARY | 「ずっと一緒だよ。兄さん。」 s001:p1355 → 「ずーっと一緒ですよ──お兄様」 s002:p1537 | Structural echo of the fiction's ending |
| 16 | CA-DX-U05-16 | LING-AMBIGUITY | N→Ti: 馬剃さん / 天愛星さん (s002:p0541, p0575, p0760) | Mixed spoken forms. The objection fires once |
| 17 | CA-DX-U05-17 | ORDINARY-LIFE | Kj's 卒業生を送る会 labour s000:p1550; s001:p0725–0726 | Kj's institutional life beyond N |
| 18 | CA-DX-U05-18 | COUNTER-GENERALISATION | 「すごく楽しみにしてた」 → 縁切り s000:p0875–0883 | Romantic reading deflated in the next line |
| 19 | CA-DX-U05-19 | LITERARY | Plate 5 caption 「お兄様、感想は…」 vs prose 「ほら、…」 s000:p3382 | Plate caption adds an address |
| 20 | CA-DX-U05-20 | SUBTLE-CHAR | 「夏の合宿で見覚え」 (V04) vs 「市の生徒会合宿」 s002:p0032 | Unreconciled Eve identification |

## 14. Coverage and limitations

**Principal (P).**
- *Text:* read V05 part00–05 completely, in order. One out-of-order jump (part04 lines 881–1361) was caught by a locator gap and corrected before continuing.
- *Images:* viewed all 28 `images.tsv` positions with Read, including post-colophon 275–283.
- *BW-V05:* read in full; both images viewed.
- *Entering state:* NEUTRAL_STATE, ANALYTIC_STATE and the U04 UNIT_RECORD.
- *Context:* compacted once, after the V05 reading. Located scratch notes preserved the work.
- *At integration:* re-checked every load-bearing review item against the reading copy and re-viewed index-6 and index-10.
- *Own error:* P's "dropped characters" witness claim came from byte-truncated display (`cut -c`) in its own grep output. It is withdrawn. Anchors elsewhere were taken from full lines or re-verified.

**Specialist (S).**
- *Text:* read V05 and BW-V05 in full.
- *Images:* viewed all 30 images (28 V05 + 2 BW).
- *Entering state:* NEUTRAL_STATE only.
- *Method:* did not use emphasis-dot inference.

**Reviewer (R).**
- *Text:* read about 3,300 V05 lines directly, covering all headline-claim loci, plus about 965 off-list lines.
- *Not read:*
  - s000:p0217–0697;
  - s000:p1616–2701 (the 桃園中 Tuesday chapter);
  - s000:p3045–3229 (Km's text);
  - s001:p0508–0697, p1066–1266, p1605–1744;
  - BW-V05.
- *Images:* viewed 13, including two unreferenced glyphs. Did not re-view the cover.
- *Raw-text checks:* checked raw `s000.txt` / `s002.txt` at the witness sites.

**Limitations.**
- Source-file SHA-256 values could not be recomputed inside the barrier.
- Emphasis-dot readings are INF.
- Identities in uncaptioned images rest on design matching (index-49 Y; the long-haired contents chibi is unidentified).
- Japanese glosses are the participants' renderings.
- No participant reports specific recognition of V05 events. All three bracketed a generic "brother-devoted sister" fandom image.

## 15. Participants

| role | model | files | coverage summary |
|---|---|---|---|
| Unit principal; integrator | Claude Opus 5.5 (`claude-opus-5-5`), Claude Code subagent | PRINCIPAL_RECORD.md; NEUTRAL_STATE_OUT.md; UNIT_RECORD.md; cumulative updates | Full V05 + BW-V05; all images; one compaction |
| Specialist (linguistic, ordinary life, illustration) | Claude Opus 5.5 (`claude-opus-5-5`) | SPECIALIST_RECORD.md | Full V05 + BW-V05; all 30 images |
| Independent critical reviewer | Claude Opus 5.5 (`claude-opus-5-5`) | REVIEW.md | Partial V05 (≈⅓ plus samples); 13 images; no BW |
