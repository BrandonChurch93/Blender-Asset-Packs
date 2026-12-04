# B1 BD195 Eclipse staff: side view NOT PASSED (side_t9 kept; one line of eleven fails; gate not changed)

Front used: version B (invented marks), the approved picture. Brandon chose it on December 4, 2026, 1:42 PM Mountain Time (STATED by the lead, his words: "Go with version B for the eclipse staff"). The side view was made earlier that day, 1:22 to 2:00 AM, from the same picture, with the shaft band made plain; versions A and B differ only in that band. These lines and the lines marked "added 2:00 PM" below were put in by trickster_a_worker on December 4, 2026, 2:00 PM Mountain Time, on the lead's order; nothing measured was changed.

**The side view did NOT pass the gate.** `side_t9` is kept and named as not passed, on the lead's word of 1:58 AM (the same way as BD140): a true redraw that misses one landmark of eleven, the disc rim's lower edge, by 21 px where 17.7 px are allowed (-0.59 % against 0.5 %; MEASURED, my pixel count). The gate was not changed. Twelve picture calls in two rounds: round 1 (calls 1 to 8) gave the front view again each time; round 2 (calls 9 to 12, the lead's order of 1:46 AM) gave real redraws with the head seen edge-on and no disc face, and all four fail the gate. Written December 4, 2026, 2:00 AM Mountain Time, by bardic_worker.

What not to trust in this side view: the head is drawn as a slab 101 px wide (median of rows 610 to 1457, MEASURED), which is the width our guide squeezed the disc to (k = 0.10; the guide's disc is 101 px wide there, MEASURED) and not knowledge: the thickness of the disc, the rays, the plate and the arm is UNKNOWN and is set in the build. The arm and the crescent are not shown. The chimes are drawn as three thin rods lying on the shaft, not tubes on hooks. The head's right side plate fades out about rows 700 to 1150 (by eye). The spike is the front's spike again. The disc's lower end is 21 px high (MEASURED, the gate's failing line). Use it for nothing but the rows of block, collars and shaft, which the front gives as well.

The tool's "Method" list above this text describes the usual way (the front as the reference). That holds for round 1 only. The kept take was made in round 2, this way:

- Method of round 2: a squeezed guide in place of the front. A script (`BD195/make_guide.py`, no picture call) made `BD195/guide_k010.png` (2160x3840, ground 110,110,112) from version B: every row keeps its height; what is round about the axis stays as it is; everything farther from the axis is pulled in to k = 0.10 of its distance; the shaft's marked band is covered with plain wood from the same shaft (353 rows covered; pale pixels in the band before 5,723, after 0; MEASURED). Each call was an edit of the guide with ONE reference, `BD195/guide_ref.jpg` (the guide at 1152x2048). The front was not given.
- The head's thickness in these takes is our choice of k and the picture model's drawing, not knowledge. The thickness of the disc, the rays, the moon plate and the arm stays UNKNOWN and is set in the build. (STATED from geometry: squeezing a flat plate to 0.10 of its width is the same as turning it about 84 degrees, not 90. No better guess for k can be measured from the front: the rim's drawn width there is its face, not its thickness.)
- Calls: 12 of 12 (MEASURED), all nano_banana_pro, 9:16. Round 1: 8 (4 plain, 2 edit calls on my own take, 2 with a worked example). Round 2: 4.
- Front used: `/home/user/workspace/mw/BD195/Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture with invented marks - 2160x3840.png` (version B). At that time Brandon had not chosen yet and the tools reached the picture through `mw/views/fronts_not_approved.json` (set up by the tools' owner at 1:29 AM). Added 2:00 PM: he has chosen B; the same picture is now `wap2/references/approved/Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture with invented marks - 2160x3840.png` (same sha256, starts f25eaa6f9e3d98a6, MEASURED), the entry is out of `fronts_not_approved.json`, and `landmarks.py` run again on the approved file gives the same rows, widths and gate (MEASURED).

## Version A against version B (MEASURED)

Both PNGs are 2160x3840. The copies in `mw/BD195/` and in `wap2/references/masters/full/` have the same sha256 (A starts b235e36e791a7e07, B starts f25eaa6f9e3d98a6).

- They differ in one box only: rows 2219 to 2694, cols 1038 to 1119 (the strip on the upper shaft with the four marks). 36,032 px differ at all; 31,392 by more than 1 level; 21,948 by more than 4; 12,067 by more than 12; 8,024 by more than 30.
- Share of the weapon's pixels that differ: 2.05 % (weapon = more than 12 levels off the ground colour: A 1,754,544 px, B 1,754,542 px).
- Outline: the same. The weapon at 12 levels differs in 2 px; the exact-ground pixels are the same in both (6,494,318 each, 0 differ); no differing pixel lies on the ground.
- So, as the lead expected: the shaft marks only, the outline the same.

## Takes

All takes are 1536x2752 and stay in `BD195/takes/`. The wordings are in `prompts/BD195.json` under the keys named here, unchanged since they were sent.

### Round 2: the squeezed guide (calls 9 to 12)

All four are real redraws (not the guide given back) and show no disc face. All four were placed (`BD195/work/side_tN.png`, ground pixels not exact: 0 in each) and gated with the same eleven landmarks; a copy of each gate result is in `BD195/work/gate-copy-side-tN.json`. Limits as for every weapon: rows within 0.5 % of the length (3536 px, so 17.7 px), round widths within 5 %. Rows marked "my count" were read by me from pixel counts on the placed take (the tool takes them as given, kind `by_eye`).

| take | prompt key | kept | gate | failing lines (front row / side row, MEASURED) | what is wrong besides (by eye) |
|---|---|---|---|---|---|
| side_t9 | `guide1` | yes, though it FAILS the gate (the lead's word, 1:58 AM) | FAIL, 1 of 11 | disc rim, lower edge on the axis: 1478 / 1457, -0.59 % (21 px; my count) | Arm lost. Chimes drawn as three thin rods lying on the shaft, not tubes on hooks. Crescent not shown. The right side plate of the head fades out. The spike is the front's spike again. |
| side_t10 | `guide2` (guide1 plus: do not make the disc shorter; arm as a narrow brass edge; chimes as full tubes on the middle line) | no | FAIL, 2 of 11 | longest chime, lower end: 2431 / 3010, +16.37 % (my count); upper dark collar widest: width 175 / 197 px, +12.6 % | A brass bracket sticks out to the right of the block and one long brass tube hangs from it beside the shaft, down to row 3010. The head is at least 150 px wide (MEASURED), with ray slivers left and right. |
| side_t11 | `guide3` (guide1 plus: the disc begins and ends at the heights of the squeezed disc) | no | FAIL, 1 of 11 | longest chime, lower end: 2431 / 2374, -1.61 % (my count) | The curved arm is drawn spread out to the left as in a front view (to col 833, 245 px left of the axis, MEASURED by `place.py`) with five chimes hanging beside the shaft: a mixed view, not a side view. The disc itself is a thin lens of the right length (595 to 1467 against 608 to 1478). |
| side_t12 | `guide4` (guide3 with the arm sentence changed to: a small brass end-plate on the block, one column of tubes on the middle line, nothing reaches out left or right) | no | FAIL, 2 of 11 | disc rim, lower edge on the axis: 1478 / 1450, -0.79 % (my count); brass ring under the arm block widest: width 136 / 225 px, +65.4 % | The chimes are good tubes on hooks ending at the right height (2433 against 2431) but hang as a bundle on the LEFT side of the shaft (to col 973, MEASURED by `place.py`), and a brass plate with scrollwork sticks out on the right of the block (to col 1196). |

`side_t9`, all eleven lines (MEASURED by `landmarks.py`, front row / side row, offset in % of the length; widths front / side):

| landmark | front | side | off | width | gate |
|---|---|---|---|---|---|
| top ray tip (top) | 152 | 151 | -0.03 | - | ok |
| disc rim, upper edge on the axis (my count) | 608 | 609 | +0.03 | - | ok |
| disc rim, lower edge on the axis (my count) | 1478 | 1457 | -0.59 | - | FAIL |
| brass ring under the arm block widest | 1828 | 1822 | -0.17 | 136 / 136, +0.0 % | ok |
| brass collar under the cord wrap widest | 2113 | 2110 | -0.08 | 171 / 175, +2.3 % | ok |
| longest chime, lower end (my count) | 2431 | 2426 | -0.14 | - | ok |
| wooden shaft narrowest | 2570 | 2570 | +0.00 | 113 / 113, +0.0 % | ok |
| upper dark collar widest | 2785 | 2784 | -0.03 | 175 / 174, -0.6 % | ok |
| lower dark collar widest | 3288 | 3293 | +0.14 | 182 / 181, -0.5 % | ok |
| spike widest | 3414 | 3420 | +0.17 | 183 / 180 (not a round part) | ok |
| spike tip (bottom) | 3687 | 3689 | +0.06 | - | ok |

No take passes. `side_t9` is kept as NOT PASSED because it is the only take that is a side view in every part it shows (nothing drawn out beside the shaft) and it misses one line by 3.3 px. The other three add parts beside the shaft or draw the arm as in a front view.

### Round 1: the front as the reference (calls 1 to 8)

All eight were looked at reduced and rejected at once by the README's step 4 ("the front view again"); none was placed. References: calls 1 to 4 one reference, `BD195/ref_front.jpg` (made from version B). Calls 5 and 6 were edit calls on my own take `side_t3` (the lead's word, 1:34 AM). Calls 7 and 8 had three references (the lead's word, 1:38 AM): image 1 `BD195/ref_front.jpg`; images 2 and 3 grey copies, without colour, of another weapon, SW184 Archangel scythe, its front and its accepted side view (`BD195/example_SW184_front_grey.jpg`, `BD195/example_SW184_side_grey.jpg`; SW184's own files untouched, checksums the same before and after).

| take | prompt key | kept | why |
|---|---|---|---|
| side_t1 | `side` | no | The front view again: disc face, rays to the left and right, curved arm and both chime rows as in the front, partly faded on the dark side. Over the middle of the disc a thin edge-on strip is laid (top blade, brass rim with points), and a stepped brass tube lies on the shaft. A doubled head. |
| side_t2 | `side2` (described; names what is hidden) | no | The front view again, the dark half and its chimes faded to a ghost, the same strip laid over the middle. |
| side_t3 | `side3` (described; head "as flat as a coin", everything inside one slim strip) | no | The front view again with the strip laid over the middle; the dark half of the disc smoothed to a plain dome, the chimes cut short and smeared at their lower ends. The strip here is the sharpest of the eight (ridged brass rim). |
| side_t4 | `side4` (described; "like a circular saw blade seen from its edge", "not image 1 with something laid over it") | no | The front view again; only a thin brass blade laid over the middle of the disc. |
| side_t5 | `edit1_of_side_t3` (edit call; the only image was side_t3; long wording: take away the disc face, rays, arm and chime rows, keep the strip and shaft) | no | Came back as side_t3, nearly unchanged, moved down a little (top of the weapon at row 183 of the take against 119, MEASURED). Nothing taken away. |
| side_t6 | `edit2_of_side_t3` (edit call; the only image was side_t3; short wording) | no | Came back as side_t3 with the pale shaft marks taken off and nothing else: disc, rays, arm and chimes stayed. |
| side_t7 | `side5` (three references, worked example in grey) | no | The front view again, close to the front as it is, with a thin brass edge laid over the middle of the disc. No SW184 part, no pink seen (by eye, reduced). |
| side_t8 | `side6` (three references; "the layout of image 3, not of image 1") | no | The front view again with the strip laid over the middle, the dark half smoothed as in side_t3. No SW184 part, no pink seen (by eye, reduced). |

One number for "the front again" (MEASURED, my own count on each take: columns holding anything more than 25 levels off the take's corner colour): the weapon is 1306 to 1308 px wide in every one of the eight takes, of 1536 px, that is 85 % of the picture's width. The front is 1828 px wide of 2160 (cols 166 to 1993), 85 %. A true side view of this staff would be about as wide as its widest collar, 182 px of 2160, 8 %.

What was tried, in plain words: the generic wording; three described wordings (naming what is hidden; not naming it and giving the strip's width; a saw blade seen from its edge); two edit calls on a take whose middle strip was a fair edge view; a worked example of another weapon in grey, twice. The picture model drew what the wording listed for the side (the thin top blade, the edge of the head, one tube in front of the shaft) each time, and kept the front under it each time.

## Marks and anything reading as writing, a rune or an emblem

Marks named. `side_t9`, the kept take, looked at enlarged to 300 % (by eye): the whole head and block, rows 150 to 1900, and the shaft band, rows 2180 to 2720.

- Shaft band: plain wood grain. No mark of any kind. The three chime rods lie on it down to row 2426.
- Head: a plain dark top blade; a slab with a brass middle strip that has long pointed slots and four-sided studs; blued side plates with small oval rivet heads. The bottom ray is a brass blade that turns into a bundle of fine twisted lines, like wire strands, from about row 1490 to 1680. Nothing reads as writing, a rune or an emblem.
- Spike: two plain brass rings with a dark middle.
- Seen on the way, on the FRONT, not on the take (by eye, at 300 %): the left brass ring on the front's spike, near row 3428, col 1033, has a short tail at its lower right and can read as a capital letter Q. It is in version A as well (A and B differ only in the shaft band). The right ring has no tail. The lead looked at 300 % and agrees; the lead names it to Brandon with the shaft question. The take's own spike shows two plain rings.
- `side_t12`: the brass plate on the block carries scrollwork (curls), no letters (by eye, at 100 %). `side_t10`: small engraved curls at the top of the rod on the shaft and on its bracket, no letters (by eye, at 135 %). Shaft bands of t10, t11 and t12, rows 2180 to 2720: plain wood (by eye, at 135 %).

Round 1, shaft bands at 200 % (by eye):

- side_t1, t2, t3, t4, t5, t7, t8: left and right of the brass tube the outer halves of version B's four invented marks still show on the wood (half of the sun mark, a short hook, the outer arc of the crescent, three short strokes, half of the ring with its dot), the same on both sides of the tube. They are pieces of the front's marks, cut by the tube. None of the pieces reads to me as real writing, a real rune or a real-world emblem.
- side_t6: the band is plain wood; two small pale specks are left at its top edge, left and right.
- None of the round-1 takes is kept, so none of these pieces goes anywhere.

## Thickness (side view)

UNKNOWN for every flat part. Round 2 does not change that.

- In `side_t9` the head is a slab 101 px wide (median of rows 610 to 1457; widest 103 px at row 1017; MEASURED). The guide's squeezed disc is 101 px wide over the same rows (median, MEASURED). So the picture model drew the head as wide as the guide was squeezed: this width is k = 0.10, our choice. It is not a measure of the disc.
- Top ray in `side_t9`: 13 to 15 px wide; bottom ray 19 to 23 px (MEASURED). The picture model's drawing, not knowledge.
- The round parts need no side view: a round part is as thick as it is wide. Widths in the front, version B (MEASURED, my own read-only count with the tools' recipe, the run through col 1080): brass collar under the cord wrap 172 px at row 2112; wooden shaft with the marks 113 to 115 px (rows 2200 to 2700); upper dark collar 175 px at rows 2783 to 2786; dark lower shaft 114 to 115 px (rows 2880 to 3100); lower dark collar 182 px at rows 3285 to 3296. The front's weapon: rows 151 to 3687, cols 166 to 1993 (MEASURED by `new_weapon.py`). `side_t9` agrees with these within 2.3 % (table above), which is no news: the guide carried the front's own shaft.
- Sun disc, rays, moon plate, crescent window, curved arm: they read as lying in one flat plane in the front (STATED, by eye). How thick the disc is, whether the rays are flat blades or four-sided spikes, and how far the glowing crescent sits back: UNKNOWN.
- Chimes: sixteen tubes on hooks in one row under the arm (8 blued, 8 brass, from the final picture's notes). Whether they hang in the disc's plane or in front of it: UNKNOWN. The spike: its depth is UNKNOWN; in the front it shows a middle ridge and two flanges (by eye).

## Faults

Of `side_t9`, the kept take (by eye unless a number is given):

- The disc is short at its lower end: 21 px (MEASURED, my count; the gate's failing line).
- The curved arm is not there. Nothing shows at the block where the arm passes through.
- The chimes are three thin rods (two brass, one dark between them) lying flat on the shaft from the block's top, about row 1690, to row 2426. The front has sixteen tubes on hooks.
- The glowing crescent and the moon plate are not shown. (Asked for: "Nothing glows", and no moon.)
- The right side plate of the head fades out between about rows 700 and 1150; the ground shows where the plate should be, with a blue-grey smear near rows 1100 to 1150.
- The spike is the front's spike drawn again, with both ring rivets: the guide kept the front's own picture below the head, and the spike is not a round part. A true side view of the spike would look different. Its depth stays UNKNOWN.
- The brass middle strip of the slab (slots, studs) is the picture model's idea of a rim. It is not in the front.

## Do not mirror

The sheet's back column is the front flipped left to right by script. It is not a picture of the back. Do not take these from the flip:

- The marks on the shaft, whichever version is picked: a flipped mark is a different mark.
- The glowing crescent: in the front it is on the right of the disc. Whether it shows from behind at all, and on which side, is UNKNOWN; the flip puts it on the left only because it flips.
- The moon plate with its engraving and its ring mark, on the left of the disc in the front: one-sided as far as the front tells. What the back of the disc shows is UNKNOWN.
- The two colours: blued steel is on the left and brass on the right in the front (rays, rim half, arm, chimes: 8 blued left, 8 brass right). From behind they swap sides, which the flip shows rightly for the outline; the engraved scrollwork on each arm half does not flip with it.
- The cord wrap under the block: its slant.
- The chime hooks and the slots near the top of each tube: which way they face from behind is UNKNOWN.
- The left ring rivet on the spike with its short tail (the one that can read as a Q): in the flip it lands on the right.

## What the side view cannot tell

The side view did not pass and its head is not knowledge. Open for the builder:

- Thickness of the disc, the rays, the moon plate and the curved arm: UNKNOWN.
- Depth of the glowing crescent and what is behind it: UNKNOWN.
- Where the chimes hang front to back: UNKNOWN.
- The back of the disc: UNKNOWN.
- Depth of the spike: UNKNOWN.

## If Brandon had picked version A (he picked B; kept for the record)

Asked by the lead before the choice: what would have to be redone. Added 2:00 PM: Brandon chose version B, so nothing here has to be redone.

- What hangs on B: the sheet's front and back columns, the notes' "Front used" lines, `BD195/ref_front.jpg` and the guide. The kept side view itself shows no shaft mark. Whichever he picks, once the picked picture is in `approved/`, the BD195 entry is to be taken out of `fronts_not_approved.json` (the tools' README says so; the tools' owner's file, not mine).
- With the round-1 method (the front as the reference) the lead's guess "nothing but the note" did not hold: in seven of eight takes the picture model carried the front's marks onto the shaft, and A's second mark reads as the othala rune.
- With the round-2 method the guess holds. The script covers the band with plain wood before any call, and the band came back as plain wood in all four takes (t9 at 300 %, t10 to t12 at 135 %, by eye). The outline of A and B is the same (2 px of 1.75 million) and the marks lie inside rows 2219 to 2694, cols 1038 to 1119, away from every edge, so a guide made from A would be the same picture as the guide from B outside the band, and placing and landmarks would not change. If he picks A, to be remade: the sheet (its front column and flipped back column show the front's marks) and the notes' "Front used" lines. The side view PNG, the placing and the landmarks stay as they are.

## Verdict

NOT PASSED. `side_t9` is kept as a record and named as not passed; the gate was not changed. Twelve calls, none passed.

- What not to trust in this side view: the head is drawn as a slab 101 px wide (median of rows 610 to 1457, MEASURED), which is the width our guide squeezed the disc to (k = 0.10; the guide's disc is 101 px wide there, MEASURED) and not knowledge: the thickness of the disc, the rays, the plate and the arm is UNKNOWN and is set in the build. The arm and the crescent are not shown. The chimes are drawn as three thin rods lying on the shaft, not tubes on hooks. The head's right side plate fades out about rows 700 to 1150 (by eye). The spike is the front's spike again. The disc's lower end is 21 px high (MEASURED, the gate's failing line). Use it for nothing but the rows of block, collars and shaft, which the front gives as well.
- The squeezed guide worked where the front did not: four of four calls gave an upright edge-on staff with no disc face. What failed is the head's detail: the picture model either lost the arm and chimes (t9) or drew them spread out beside the shaft (t10, t11, t12), and the disc's lower end lay 1 to 28 px off the front's, a different amount in each take.
- Do not build from any other take in `BD195/takes/`.

## Cost

- Picture calls: 12 of 12 (MEASURED; round 1: 8; round 2: 4). None left.
- Time: first command 1:22 AM, sheet and notes 2:00 AM Mountain Time (MEASURED from the clock), 38 minutes, of which about 6 were the wait for the tools to take a front from outside `approved/`, about 4 the wait for the lead's order for round 2 and about 2 the wait for the lead's word on side_t9.
