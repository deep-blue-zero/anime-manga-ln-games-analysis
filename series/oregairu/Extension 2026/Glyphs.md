---
series: OREGAIRU
artifact_type: source_verification
scope: Main V2 inline type and reading risks across the 18 numbered EPUBs
generation: V2-extension-1
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
---

# When a character drops out of the line

A plain-text comparison can lose part of a sentence even in a digital edition. In all 18 books the coordinator tested every spine paragraph with text for embedded images, inspected each resulting book and image-path pair visually and compared local readings. The test returned 83 uses in 71 distinct paragraphs. There are 38 paths counted within books, 33 distinct image byte strings and eleven affected books. All images in this set are 128 by 128 pixels. No additional image of class gaiji appeared outside this set in the spine. This diagnostic covers inline type. It gives no assurance about entire illustrated pages, and adds no claim of a full main reread. The [locator audit](References.md) remains a test of the indicated text layer.

The table uses one-based spine and raw paragraph (S/P), including blank positions. The book-qualified path is the key. A reading in roman letters identifies printed ruby on the image. The sign itself is described or glossed, without substituting a Unicode lookalike as an exact transcription. A dash means there is no direct ruby. Rotated design elements are identified by function or appearance. Index these locations by concept or surrounding text and reopen the rendered passage before quoting.

| Book | Image in package | S/P | Ruby | Function |
|---|---|---|---|---|
| V03 | `images/00010.jpeg` | 14/86 | — | Inverted A in a work title |
| V03 | `images/00011.jpeg` | 14/92, 21/89 | — | Versus |
| V04 | `OEBPS/Images/cid-07776.png` | 14/138 | hatsu | First sign of the expression for liveliness |
| V04 | `OEBPS/Images/s_010.png` | 18/11 | ten | Top ten |
| V04 | `OEBPS/Images/cid-07839.png` | 22/5 | san | Cooking rice |
| V04 | `OEBPS/Images/s_komarigao.png` | 28/15 | — | Distressed face element |
| V06 | `images/00016.jpeg` | 21/3 | hatsu | Lively |
| V06 | `images/00027.jpeg` | 34/128 | kō | First sign of bat in cave decoration |
| V06.5 | `images/00001.jpeg` | 2/2, 40/2 | — | Volume 6.5 |
| V06.5 | `images/00006.jpeg` | 7/12, 34/1 | — | Bonus track abbreviation |
| V06.5 | `images/00014.jpeg` | 16/238, 30/116, 34/818, 34/956 | yoji | Twist or wriggle |
| V06.5 | `images/00015.jpeg` | 16/425 | shitsu | First sign of rebuke |
| V06.5 | `images/00027.jpeg` | 34/3 | — | Circled 6.5 |
| V07 | `EPUB/Image00004.jpg` | 7/12, 41/1 | — | Dot in track abbreviation |
| V07 | `EPUB/Image00012.jpg` | 17/50 | — | Approximate equivalence after rotation |
| V07 | `EPUB/Image00013.jpg` | 17/234, 21/195, 41/401, 41/734 | yoji | Twist or wriggle |
| V07.5 | `images/00001.jpeg` | 2/2, 35/2 | — | Volume 7.5 |
| V07.5 | `images/00006.jpeg` | 7/3, 7/7, 7/11, 7/15, 10/1, 17/1, 24/1, 31/1 | — | Short Story abbreviation |
| V07.5 | `images/00007.jpeg` | 7/3, 10/1 | — | Circled 1 |
| V07.5 | `images/00008.jpeg` | 7/5, 7/13, 12/1, 26/1 | — | Special Act abbreviation |
| V07.5 | `images/00009.jpeg` | 7/5, 7/13, 12/1, 26/1 | — | Asterisk |
| V07.5 | `images/00010.jpeg` | 7/7, 17/1 | — | Circled 2 |
| V07.5 | `images/00011.jpeg` | 7/9, 19/1 | — | Bonus track abbreviation |
| V07.5 | `images/00012.jpeg` | 7/11, 24/1 | — | Circled 3 |
| V07.5 | `images/00013.jpeg` | 7/15, 31/1 | — | Circled 4 |
| V07.5 | `images/00019.jpeg` | 12/83 | — | Approximate equivalence after rotation |
| V07.5 | `images/00020.jpeg` | 12/340 | — | Slashed O |
| V08 | `OEBPS/Images/cid-07829.png` | 12/187, 13/71, 15/88, 21/220, 29/448 | yoji | Twist or wriggle |
| V08 | `OEBPS/Images/cid-13803.png` | 12/369, 27/55 | shika | Scold |
| V09 | `OEBPS/Images/cid-07829.png` | 12/147, 18/216, 19/321, 26/108 | yoji | Twist or wriggle |
| V10 | `images/00013.jpeg` | 20/184, 27/337, 30/384, 31/47 | yoji | Twist or wriggle |
| V10 | `images/00020.jpeg` | 27/137 | katayo | Skewed grades |
| V10 | `images/00021.jpeg` | 27/678 | ao | Fan by hand |
| V10.5 | `images/00001.jpeg` | 2/2, 24/9, 26/2 | — | Volume 10.5 |
| V10.5 | `images/00009.jpeg` | 11/26 | — | Copyright sign in vertical setting |
| V10.5 | `images/00010.jpeg` | 11/128 | hatsu | Lively |
| V10.5 | `images/00011.jpeg` | 11/260, 17/151, 17/181, 21/176 | yoji | Twist or wriggle |
| V14.5 | `OEBPS/Images/image00191.jpeg` | 9/15 | — | Scold in a negated construction |

## Consequences for retrieval

**G01 · Hiratsuka.** V08 S12 P358–373 moves from a contested assessment to her admission of favoritism and a claim to teach by praising. When Hachiman doubts it she adds that she scolds in equal measure, then touches his shoulder and warns that his method will fail someone he wants to help. The image supplies the verb stem at P369. Her warning fits the procedure she has just claimed. His poor recollection of praise counts against treating that procedure as an impartial description of her record. At S27 P54–56 the same type occurs in a son's private joke about parents who merely feed, sometimes scold and love him, followed by concern for their health. The association between care and correction is available twice in different voices. Neither is a general theory nor proof that a listener accepts a correction.

**G02 · Movement and access.** V09 S26 P103–111 distinguishes the teacher's possibility that someone else might reach the girls, Hachiman's private certainty, a twinge and a twist of his body as if to disguise it, and her express wish involving both Hachiman and Yui. A stripped version loses the action at P108. Even a witness to the motion cannot identify the private pain by sight. The same type serves an attempt to evade Yui's hand at V10.5 S21 P176, a move to remove a blazer at S17 P181 and simple inspection of a uniform at V08 S15 P88. The motion alone cannot distinguish romance, embarrassment or refusal. Compare [M10.5f](Middle.md).

**G03 · Conditions of work and leisure.** V04 S18 P11 restores the size of the lists of favorite anime Hachiman and Hiratsuka exchange. It supports a shared topic despite his complaint. V10.5 S11 P128 marks expected energy in Hachiman's view of job applications, against the idealized certainty he attributes to Yukino. V07.5 S12 P83 makes a comic approximation between wishing to marry and wishing to be supported. In V07 S17 P49–51 the corresponding sign connects thinking to making things up immediately before Hachiman admits how little he knows about Tobe. Preserve the framing before accepting an assessment of Tobe.

**G04 · Sequence and qualification.** At V06.5 S34 P3 the circled volume number identifies the script link in the prose notice. It supplies no separate audio observation. V14.5 S9 P12–17 moves from the remembered journey home to a New Year completed without the imagined vicissitudes. The unglossed glyph at P15 restores a negative reference to being scolded. There is no positive incident or identified scolder to place on the timeline.

These are verification and recovery notes. They justify testing additional mundane and voice evidence where relevant. The presence of image type alone establishes no error by an earlier reader and no independent recurrence across editions.
