VERDICT: CLEAN, THINGS NAMED

BD197 Cathedral bell flail, front view 3600x6400, second look by sweetheart_a_worker (did not make it). Written 01:34 AM Mountain Time, December 4, 2026.
Tiles: 36 made by look.py (6 more skipped by it: no weapon in them). Looked at: 36 of 36 at 100 %, plus mask/overview.jpg, mask/spot_1 to spot_4 (8 places at 100 %), and 7 zooms at 300 % in extra/. No tile reduced, none skipped.

## What I found, by letter

a. Joins between sections: none seen. I looked along every yellow tick (section borders x 235, 265, 795, 950, 1160, 2440, 2630, 2665, 3190, 3345; y 1660, 2170, 2945, 3455, 4230, 4740). No step in an edge, no straight line, no change of sharpness, colour or brightness across any of them. By eye.

b. Doubled edges, ghosting, halo, ground biting in, fringe: nothing new in the hi-res. Three things are there and are the SAME in the approved picture:
  1. [2821, 2388, 3124, 3979] right-hand edge of the wooden handle: a soft dark brown-grey rim lies outside the mask's half-cover edge. Row y 3000: mask at half cover or more ends at x 2924; picture is more than 12 levels off the ground from x 2925 to x 2930 (6 px), colours 147,127,119 down to 96,77,71 and back to 129,121,115; mask there 1 to 73 of 255. Approved picture enlarged shows the same colours at the same pixels (within 7 levels). MEASURED (extra/probe.py, extra/rim.py). Over rows y 2400 to 3400 of the handle: right side, weapon colour outside the half-cover edge median 4 px, 90th 6 px, largest 9 px, 809 of 1000 rows over 2 px; left side median 0, largest 4, 11 rows over 2 px. MEASURED. Pictures: extra/mz_handle_edge.jpg (300 %, mask edges drawn), extra/zoom_handle_edge_pair.jpg (300 % pair). This answers step 3 "off by more than 2 hi-res px": YES here, by 4 to 6 px, on one side of the handle. It is not made by the hi-res step: whole weapon, picture more than 12 off ground and more than 3 px outside the edge: 24,518 px hi-res against 23,652 px for the approved plainly enlarged (MEASURED by look.py). Over 30 levels off ground: 1,803 against 928 (MEASURED by look.py): the rim is a little darker in the hi-res, the same width.
  2. [490, 1792, 526, 1885] between the rope and the left brass end cap, and [2729, 1719, 2783, 1748] between the ring and the right end cap: a hole of bare ground with a pale rim round it (row y 1840: exact ground x 498 to 508, pale 126,123,124 to 137,131,128 at x 512 to 514, mask 10 to 80 there). Same in the approved picture. look.py counts them as "mask open where picture is not ground" (1,790 px and 997 px, about a third of each is exact ground). MEASURED. Not a hi-res fault.
  3. [385, 3445, 404, 3602] gap between the tassel's knot and the first strand: shows pale grey (about 130,125,122, lighter than the ground), both masks full there; a speck of exact ground colour inside it, 17 px, [389, 3565, 397, 3578] (MEASURED by look.py for the closed mask). Same in the approved picture (extra/zoom_tassel.jpg). Not a hi-res fault.
  4. [3092, 5880, 3459, 5927] bottom edge of the brass end cap of the grip: the cut edge runs in steps with single dark and single light pixels on it, in both pictures; the hi-res shows the steps a little lighter at the corners. Tool's worst reduced-picture differences are here (10.04 at [3174, 5902], 8.56 at [3199, 5912], 8.2 at [3382, 5900], all under the limit of 12, MEASURED). At 100 % (tile r7_c6) the edge reads as slightly ragged in both panes alike. extra/zoom_cap_bottom.jpg, extra/mz_cap_bottom_mask.jpg. Comes from the approved cut-out.

c. In one picture and not the other: nothing. Chain links, straps and their scroll work, lion, bell with its two rows of notes, scroll band, clapper ball and every spike, rope, knot, tassel, handle, both rings, grip wrap and both caps are the same count and shape in every pair. By eye, 36 tiles.

d. Marks that now read as real writing or a real emblem: none new. The notes on the bell's staff are in both pictures and read the same.

e. Noise, banding, blotches, soft patches: none. I looked at each of the 13 enlarged-only areas (cyan brackets); none reads softer than what is round it at 100 %. By eye.

f. Overshoot (maker names BD197 among the worst): it does NOT read as a fault at 100 %. Where it is densest, the tassel and rope [198, 3118, 678, 4081] and [365, 2049, 504, 2756], the strands are darker in the gaps and lighter on the crowns than in the approved picture, same strands, same count, no bright or dark line beside an edge, no ringing. At 300 % (extra/zoom_tassel.jpg) the same: more contrast inside the weave, nothing outside it. By eye. Numbers below.

## Step 3, masks

- Every hole that shows ground in the picture is open in both masks: picture holes of 25 px or more not open in the mask: 0 (outline mask), 0 (closed mask). MEASURED by look.py.
- Islands of mask on bare ground: 0 (outline mask), 0 (closed mask), at half cover and at any cover. MEASURED by look.py. The outline mask has 1,330 small loose pieces at half cover (1,130 of 1 to 4 px, 179 of 5 to 24 px, 21 of 25 px or more, largest 90 px at [2584, 2443, 2594, 2502]); all lie on weapon-coloured pixels in the soft rim, most along the handle. The closed mask has 497 (448 of 1 to 4 px, 49 of 5 to 24 px, none of 25 px or more). MEASURED by look.py.
- Mask edge off the picture's edge by more than 2 px: yes, right-hand edge of the handle, see b.1. Elsewhere at 100 % (8 spots) the green edge sits on the picture's edge.
- Closed ground regions, MEASURED by look.py:

| | all | 25 px or more | 400 px or more |
|---|---|---|---|
| picture, exact ground colour | 271 | 15 | 14 |
| outline mask, below half cover | 907 | 37 | 14 |
| outline mask, at 0 | 207 | 16 | 14 |
| closed mask, below half cover | 697 | 16 | 14 |
| closed mask, at 0 | 185 | 15 | 14 |

  Where they differ: the 14 large regions agree in all five rows. The outline mask below half cover has 22 more small regions (25 to 399 px) than the picture: they are thin slivers in the soft rim along the handle edge, e.g. [2643, 2788, 2660, 2876] 158 px and [2613, 2612, 2628, 2697] 136 px, where the picture is not ground colour. The closed mask has 1 more than the picture.

## Step 4, numbers (all MEASURED by look.py, numbers.json)

- Size 3600x6400, 5/3 of the approved 2160x3840: yes. Both masks 3600x6400.
- Four corners: 110,110,112 each.
- Mask 0 but picture not 110,110,112: 0 px (outline mask), 0 px (closed mask).
- Picture reduced with cv2 INTER_AREA against approved, over 2,372,828 weapon pixels, worst channel: mean 0.1295 (limit 0.30), 99.9th 1.88 (limit 2.5), largest 10.48 (limit 12), pixels over 12: 0. All inside the limits. Largest is at hi-res [1427, 1407].
- Overshoot beyond the approved 3x3 range, share of weapon pixels: more than 12 brighter 0.86 %, darker 0.36 %; more than 24 brighter 0.123 %, darker 0.024 %; largest +74 and -48. Approved plainly enlarged, same test: 0.025 %, 0.012 %, 0, 0, largest +32 and -23.

## UNKNOWN

- Whether the dark rim on the handle (b.1) should be inside the outline or outside it: the mask and the picture disagree in the approved set already; I cannot judge which is meant.
- I compared against the approved picture enlarged with Lanczos by look.py; I did not look at the approved picture at its own size.

## Added 03:03 AM Mountain Time, December 4, 2026: speck count and rim table, run at the lead's word so that all 17 have had the same tests

Reads only. Run on the out/ files this look describes (file times MEASURED again at 2:56 AM: unchanged, picture and masks written 1:05 AM). The lead withdrew the rule over all 19 fronts at 2:57 AM, so this picture stays as it is. The verdict above is not changed by this entry. Printouts: extra/speck4.txt, extra/rimtab.txt, extra/far30.txt, extra/speck2.txt, extra/speck3.txt. All numbers MEASURED.

Speck count (BD77/extra/speck4.py). Rule: hi-res px on the ground side of the outline mask (below half cover), more than 30 levels off the ground, AND more than 24 levels beyond everything the approved picture (enlarged 5/3) has within 2 px.
- Whole picture: brighter 16 px, darker 4 px; of them at mask 8 or less: brighter 3, darker 0. 19 groups of touching px: 18 of one pixel, 1 of 2 to 3, none of 4 or more; largest 2 px. Largest beyond the approved: +41 and -28.
- 12 cells of 200 px hold any, none holds 10 or more: [1207, 1060, 1286, 1190] 4 px; [375, 2455, 383, 2523] 3; [3208, 5904, 3379, 5920] 3 (all three at mask 8 or less); [470, 2757, 472, 2789] 2; eight cells of 1 px.
- No place of the BD77 / SW127 kind (pale pixels on mask value 1 beside dark teeth, in a cluster).
- The simple count (outline mask 8 or less and picture more than 30 off ground, no test against the approved; BD77/extra/speck2.py): 1,018 px (559 brighter, 459 darker), 774 groups (613 of one pixel, 141 of 2 to 3, 20 of 4 or more, largest 11 px); at mask 2 or less: 843; with the closed mask 275 px (131 brighter, 144 darker). The approved at its own size has 0 such px under its own alpha (speck3.py). All but the 3 above are within 24 levels of what the approved has within 2 px: the mask's pinholes and the soft rim, not specks made by the hi-res step.

Rim table (SW187/extra/rimtab.py; outline mask; px on the ground side of the half-cover edge, farther out than D px and more than T levels off the ground; hi-res / approved enlarged 5/3):
| farther than | T > 4 | T > 12 | T > 20 | T > 30 |
|---|---|---|---|---|
| 1 px | 129,536 / 134,620 (-3.8 %) | 91,441 / 88,917 (+2.8 %) | 58,036 / 48,818 (+18.9 %) | 25,941 / 17,963 (+44.4 %) |
| 2 px | 86,859 / 91,194 (-4.8 %) | 56,162 / 55,393 (+1.4 %) | 31,820 / 26,718 (+19.1 %) | 11,346 / 7,351 (+54.3 %) |
| 3 px | 48,322 / 52,242 (-7.5 %) | 24,518 / 23,652 (+3.7 %) | 9,418 / 6,779 (+38.9 %) | 1,803 / 928 (+94.3 %) |
| 4 px | 23,763 / 25,422 (-6.5 %) | 8,761 / 7,455 (+17.5 %) | 1,921 / 683 (+181.3 %) | 133 / 22 |
| 5 px | 7,433 / 7,844 (-5.2 %) | 1,897 / 1,333 (+42.3 %) | 454 / 95 | 37 / 0 |
| 6 px | 1,620 / 1,822 | 303 / 250 | 82 / 13 | 7 / 0 |

- The lead's test (a) is the cell "3 px, T > 12": +3.7 % (closed mask, look.py: 25,241 against 24,448, +3.2 %). Under the 10 % line.
- Summed levels off the ground beyond 3 px: 779,526 hi-res against 802,391 approved enlarged (lower). At T > 12 beyond 3 px: brighter than ground 17,925 against 16,952; darker 6,593 against 6,700.
- By place: 177 cells of 200 px hold any such px, 83 of them below the approved enlarged; largest excess 91 px ([2400, 2200, 2600, 2400]: 348 against 257), then 73 ([2600, 800, 2800, 1000]), 69, 65, 63, 59, 58, 56, 53, 51; excess summed over the cells above: 1,940.
- Read straight: the faint end is narrower and the strong end grew, the "edges come out harder" pattern the lead ruled NAMED on SW187 and SW216. The strong end grew about as much as on SW187: beyond 3 px and over 30 levels 1,803 against 928; beyond 5 px and over 30: 37 against 0.
- The strong end by place (BD197/extra/far30.py, closed mask, more than 30 off ground and more than 3 px out): 1,867 against 937 in 251 places. Largest: [483, 1466, 522, 1655] 128 against 126; [2508, 2102, 2575, 2421] 121 against 72 (largest 60 levels off ground, farthest 5.8 px); [2850, 2602, 2930, 2936] 46 against 0 (largest 42, farthest 6.2 px); [1915, 1663, 1950, 1776] 44 against 14; [2813, 2315, 2855, 2512] 40 against 13; [2910, 2940, 2950, 3051] 37 against 11.
- Looked at 300 % at the place with 46 against 0 (extra/zoom_far30a.jpg, box [2792, 2614, 2988, 2924], a long straight edge of an orange-brown part with a pale line along it): the same dark outline line beside the pale edge line in both panes, darker and thinner in the hi-res; no second edge, no halo. The other places were not looked at again for this entry.

## Added 03:14 AM Mountain Time, December 4, 2026: one more named thing, the grey wedge between the thin cord and the tassel

- NAMED (found by the package checker, measured by the lead, looked at by me at 300 %, 600 % and, in the approved, 1000 %): between the thin cord and the tassel there is a wedge of neutral grey a little paler than the ground, which the approved cut-out counts as weapon. Box: frame x 231 to 241, y 2080 to 2153; hi-res about x 386 to 402, y 3467 to 3589. The approved picture's own; build it as a gap.
- By eye: a gap between the two cords, widening downward to a blunt end on the knot; flat grey, paler than the ground, with a pale rim along each cord. Same shape, same tone, same rims in the hi-res front; nothing added, nothing lost. My eye agrees with the lead.
- MEASURED (BD197/extra/wedge.py): approved, px of neutral grey (channel spread 6 or less, brightness 116 to 140) with cut-out cover 255: 192 in one group, frame x 232 to 240, y 2102 to 2152, brightness 118 to 139, median 125 (ground 110, 110, 112); widest row 9 px. The lead's count by his rule is 220: STATED. Above y 2102 the same strip goes on upward, 2 to 3 px wide and paler (median 146), unbroken by my rule up to frame y 2093. Hi-res, same rule on mask at half or more: 532 px in one group, x 386 to 402, y 3503 to 3589, median 125 (192 frame px x 25/9 = 533).
- Inside the wedge, near its lower end, the approved has an island of exact ground with cover 0: 12 frame px, x 234 to 236, y 2140 to 2145; it shows as a slightly darker blot in the paler grey. The hi-res has it too: 17 px of exact ground, x 391 to 394, y 3567 to 3575, outline mask 0 there (a hole of 17 px, with 69 px of part cover round it), closed mask 255. The approved's own as well.
- Pictures: extra/wedge_approved_x10.png (approved at its own size x10 | cut-out cover | the 192 px outlined in red), extra/big_cordwedge.png (600 %, box [364, 3450, 424, 3606]: approved enlarged | hi-res | hi-res marked: no made specks), extra/zoom_cordwedge.jpg and extra/mz_cordwedge.jpg (300 %, box [296, 3373, 492, 3683]).

## Added 03:27 AM Mountain Time, December 4, 2026: the island in the grey wedge under the closed mask as rewritten (rule B)

- The island of ground in the grey wedge stays a hole in the closed mask. STATED in mw/hires/BD197/out/measures.json (closed_mask > holes > thin_holes_kept_by_the_rule): box [390, 3566, 395, 3577] in file px, 34 px before, 28 px after, deepest 2.83 px, one hole after. MEASURED by me on the files in out/ (closed mask file time 3:23 AM; picture and plain mask 1:05 AM, not changed): px below half cover in the plain mask 34 in one group, x 390 to 394, y 3566 to 3576; in the closed mask 28 in one group, x 390 to 394, y 3569 to 3575. Px at 0: plain 17, closed 15. The closed mask is nowhere lower than the plain mask (0 px in the whole file); closed mask 0 but picture not ground: 0 in the whole file.
- This replaces what the entry above says of the closed mask ("closed mask 255" over the island): that was the closed mask of before, a file that is no longer there.
- Looked at once at 500 % and at 2000 % beside the picture (extra/island_closed_500.png, box [354, 3486, 432, 3672], and extra/island_closed_2000.png, box [384, 3560, 402, 3584]: picture | plain mask | closed mask). What I see: in the picture the small darker blot near the lower end of the pale-grey wedge; in both masks one small black hole on the same spot, the same shape; in the closed mask it is a little smaller, its thin upper end (three rows) and its one-px lower tip are filled, the body is as in the plain mask. Nothing else differs in the crop. Of the picture's 17 px of exact ground there, 15 lie on closed mask 0 and 2 on the filled upper end.

Lead, December 4, 2026, 3:58 AM Mountain Time. On the closed mask only. Every line above about the closed mask was written on the earlier closed mask. After this look the mask closed for tracing was made again by another rule (the plain mask with pixels raised to 255 only where a closing at half cover shuts gaps of up to 2 px, nothing lowered; `closed.py`, sha256 67ee66b3...75fc), and that is the file in the folder now. It was tested by a worker who did not write the rule (`report_closed.md`: all 19 pass), and its numbers stand in this weapon's notes and measures.json. The lines on the closed mask in this look were not counted again one by one. The first line of this look stays as it is.

Lead, December 4, 2026, 4:17 AM Mountain Time. On the mean only. This look gives 0.1295 as the mean difference of the reduced picture against the approved picture; the weapon's notes, its measures.json and the README table give 0.1292. Both count the same differences. The table sums them in double precision and equals the exact count of the package checker (bardic_worker, second pass, finding D1), so the table's figure rules. MEASURED by the lead (`looks_means.json`): summed in single precision down one column, the same differences give 0.1295, the look's figure to the digit. So the look's figure is a single-precision sum. The verdict on the mean is the same either way (limit 0.30: pass). Nothing above this line is changed.
