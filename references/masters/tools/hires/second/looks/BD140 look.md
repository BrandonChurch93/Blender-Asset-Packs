VERDICT: CLEAN, THINGS NAMED

BD140 Treble-clef great sword, front view 3600x6400, second look by sweetheart_a_worker (did not make it). Written 01:39 AM Mountain Time, December 4, 2026.
Tiles: 17 made by look.py (4 more skipped by it: no weapon in them). Looked at: 17 of 17 at 100 %, plus mask/overview.jpg, mask/spot_1 to spot_4 (8 places at 100 %), and 9 zooms at 300 % in extra/ (two more files there, mz_blade_right_edge_mask.jpg and pair_tip_pair_100.jpg, were made and not looked at). No tile reduced, none skipped.

## What I found, by letter

a. Joins between sections: none made by the hi-res step. Looked along the section borders (x 1230; y 1585, 1955, 3015, 3385, 4445, 4810): no step, line or change across them. By eye.
  1. [1990, 2395, 2075, 2420] on the blade's right bevel: the metal changes from pale pink above to grey below along a ragged line with a dotted top. It is the SAME in the approved picture (extra/zoom_bevel_step.jpg, 300 % pair). A second, weaker change of the same kind at about y 3034 on the same bevel (tile r4_c3), also in both. Comes from the approved picture. By eye.

b. Doubled edges, halo, ringing, fringe:
  1. [1040, 2480, 1110, 2760] outer left edge of the left loop of the clef: the approved picture has a soft rim there; in the hi-res the rim shows one or two faint thin lines beside the edge. Row y 2560, MEASURED (BD197/extra/probe.py): outside the half-cover edge (x 1061) the hi-res reads 136, 127, 152, 176 in red from x 1057 to 1060, the approved enlarged 125, 133, 142, 159: a dip of 9 levels that the approved does not have. Weak; at 100 % (tile r3_c1, mask/spot_4) I can find it only when I look for it. I do not call it a fault. Pictures: extra/zoom_ring_left_edge.jpg (300 % pair), tiles/BD140_r3_c1.jpg (100 % pair).
  2. Soft dark rim outside the mask's half-cover edge along the blade: over rows y 600 to 2900, left side median 1 px, 90th 3 px, largest 6 px, 259 of 2300 rows over 2 px; right side median 0, 90th 1, largest 5, 93 rows over 2 px. MEASURED (BD197/extra/rim.py). Whole weapon, picture more than 12 off ground and more than 3 px outside the edge: 3,711 px hi-res against 3,721 px approved enlarged (outline mask); 3,838 against 3,880 (closed mask). MEASURED by look.py. Not widened by the hi-res step; same rim as the approved. Over 30 levels off ground: 653 against 240: the rim is darker in the hi-res, not wider.
  3. Blade's right edge [2100, 1600, 2180, 2900]: small one-pixel steps about every 70 px, with the dark rim stepping with them; same steps in the approved picture (extra/zoom_blade_right_edge.jpg). From the approved cut-out.

c. In one picture and not the other: nothing. Blade, both glow lines, five staff lines, every note and the ring mark, the clef with its engraving, grip wrap, collar, pommel ball, small ring, cord, tassel: same count and shape in all 17 pairs. By eye. Three small things are in BOTH pictures and are named for the record:
  1. [1955, 315, 2010, 425] a pale grey smudge on the ground beside the tip, on the right; both masks cover it (extra/mz_tip_right_mask.jpg). In the approved picture too.
  2. [1890, 4985, 1935, 5045] the hole of the small ring under the pommel is filled pale white, not ground; both masks are closed there (mask/spot_4.jpg). In the approved picture too.
  3. [1975, 3780, 1984, 3806] a small light nick on the grip's right edge. In the approved picture too (extra/zoom_grip_right.jpg).

d. Marks that now read as real writing or emblem: none new. The notes and staff read the same in both.

e. Noise, banding, blocky patches, soft patches:
  1. A fine comb or bead pattern along three steep edges: [1935, 300, 2030, 500] right edge of the tip, [1650, 3430, 1705, 3610] inner left edge of the large loop, [1040, 2480, 1110, 2760] outer edge of the left loop. It is in the approved picture as the same teeth, softer; the hi-res shows them a little stronger (extra/zoom_tip_right.jpg, extra/zoom_ring_teeth.jpg, 300 % pairs). At 100 % it reads as a fine dotted line along the edge, in both panes, a little clearer on the right. Comes from the approved picture; the hi-res step did not make it. By eye.
  2. The 5 enlarged-only areas (hi-res about [1903, 433, 2077, 1765], [1825, 3258, 2369, 3412], [1518, 3020, 1610, 3319], [2405, 3541, 2484, 3697], [1448, 3430, 1552, 3587]): none reads softer than what is round it at 100 %. By eye.

f. Overshoot on the glow lines (maker names BD140): it does NOT read as a fault at 100 %. The yellow glow lines and their red and white border lines are narrower and brighter than in the approved enlarged, with no coloured fringe, no second line and no ringing beside them (tiles r2_c2, r3_c2, r3_c3; extra/zoom_glow_left.jpg at 300 %). The engraved line round the clef (extra/zoom_ring_edge.jpg) is brighter with a darker line beside it; at 100 % it reads as a crisp highlight. By eye. Numbers below.

## Step 3, masks

- Every hole that shows ground in the picture is open in both masks: picture holes of 25 px or more not open in the mask: 0 and 0. MEASURED by look.py.
- Islands of mask on bare ground: 0 (outline mask), 0 (closed mask). Exact ground more than 3 px inside the edge: 0 px in both. MEASURED by look.py.
- Loose pieces at half cover: outline mask 277 (216 of 1 to 4 px, 48 of 5 to 24 px, 13 of 25 px or more), closed mask 109 (99, 9, 1). All on weapon-coloured pixels. One strip longer than 100 px: [1224, 2478, 1333, 2541], 229 px, 109 px long, on the top edge of the left loop (outline mask). MEASURED by look.py.
- Slits in the outline mask at half cover where the picture is not ground (56 of 25 px or more; closed mask 7, the longest 37 px). Three are longer than 100 px, all along the blade's right edge in the dark rim: [2113, 1665, 2119, 1797] 215 px, 132 long; [2122, 1956, 2127, 2067] 134 px, 111 long; [2143, 2574, 2147, 2681] 124 px, 107 long. MEASURED by look.py. Not looked at in the approved alpha: UNKNOWN whether they are in it.
- Mask edge off the picture's edge by more than 2 px: only the soft rim, see b.2 (largest 6 px, not widened against the approved).
- Closed ground regions, MEASURED by look.py:

| | all | 25 px or more | 400 px or more |
|---|---|---|---|
| picture, exact ground colour | 138 | 7 | 7 |
| outline mask, below half cover | 1270 | 63 | 7 |
| outline mask, at 0 | 79 | 7 | 7 |
| closed mask, below half cover | 458 | 14 | 7 |
| closed mask, at 0 | 63 | 7 | 7 |

  Where they differ: the 7 large regions agree in all rows. The extra small regions of the outline mask below half cover (56 more of 25 px or more) are the slits in the soft rim named above; the closed mask has 7 more.

## Step 4, numbers (all MEASURED by look.py, numbers.json)

- Size 3600x6400, 5/3 of the approved: yes. Both masks 3600x6400.
- Four corners: 110,110,112 each.
- Mask 0 but picture not 110,110,112: 0 px (outline mask), 0 px (closed mask).
- Picture reduced with cv2 INTER_AREA against approved, over 913,414 weapon pixels, worst channel: mean 0.1463 (limit 0.30), 99.9th 2.36 (limit 2.5), largest 7.76 (limit 12), pixels over 12: 0. All inside the limits. Largest at hi-res [1587, 2949].
- Overshoot beyond the approved 3x3 range, share of weapon pixels: more than 12 brighter 0.835 %, darker 1.467 %; more than 24 brighter 0.092 %, darker 0.22 %; largest +74 and -58. Approved plainly enlarged, same test: 0.042 %, 0.08 %, 0, 0.002 %, largest +26 and -32. Densest place over 24: [1417, 2611, 1617, 3257] (927 px), the engraved left limb of the clef.

## UNKNOWN

- Whether the three long slits and the one long strip of the outline mask are in the approved alpha.
- I compared against the approved picture enlarged with Lanczos by look.py; I did not look at the approved picture at its own size.

## Added 03:03 AM Mountain Time, December 4, 2026: speck count and rim table, run at the lead's word so that all 17 have had the same tests

Reads only. Run on the out/ files this look describes (file times MEASURED again at 2:56 AM: unchanged, picture and masks written 1:07 AM). The lead withdrew the rule over all 19 fronts at 2:57 AM, so this picture stays as it is. The verdict above is not changed by this entry by me; one place is with the lead for a ruling (below). Printouts: extra/speck4.txt, extra/rimtab.txt, extra/far30.txt, extra/speck2.txt, extra/speck3.txt. All numbers MEASURED.

Speck count (BD77/extra/speck4.py). Rule: hi-res px on the ground side of the outline mask (below half cover), more than 30 levels off the ground, AND more than 24 levels beyond everything the approved picture (enlarged 5/3) has within 2 px.
- Whole picture: brighter 32 px, darker 13 px; of them at mask 8 or less: brighter 19, darker 1. 40 groups of touching px: 37 of one pixel, 2 of 2 to 3, 1 of 4 or more; largest 4 px. Largest beyond the approved: +38 and -31.
- 14 cells of 200 px hold any; 1 holds 10 or more: [1801, 6021, 1998, 6144] 13 px (12 brighter, 1 darker; 12 at mask 8 or less). Then [1289, 2892, 1365, 2993] 6 (5 darker); [1427, 2621, 1473, 2675] 5; [1978, 5548, 1979, 5554] 5 (darker); [1822, 3763, 1828, 3770] 3 (all at mask 8 or less); [2050, 3947, 2056, 3951] 3; two cells of 2 px, six of 1 px.
- The simple count (speck2.py): 216 px (163 brighter, 53 darker), 178 groups (147 of one pixel, 29 of 2 to 3, 2 of 4 or more, largest 4 px); at mask 2 or less: 192; with the closed mask 76 px (76 brighter, 0 darker). The approved at its own size: 0 (speck3.py).

A place of the BD77 / SW127 kind, smaller: the ends of the tassel strands, box [1801, 6021, 1998, 6144]. Sent to the lead at 3:01 AM; not ruled yet when this was written.
- The 12 brighter px of the speck count all carry mask value 1. One by one (hi-res against approved enlarged): [1987, 6021] 140,146,152 against 120,116,116; [1989, 6033] 143,146,149 against 115,111,111; [1993, 6056] 134,146,153 against 112,115,119; [1993, 6057] 134,144,150 against 113,115,118; [1997, 6091] 146,156,161 against 120,118,117; [1985, 6119] 144,150,155 against 121,122,125; [1962, 6123] 147,164,167 against 124,125,127; [1841, 6128] 147,158,161 against 128,126,127; [1872, 6138] 153,163,166 against 126,122,123; [1876, 6142] 151,162,163 against 127,126,126; [1877, 6143] 153,163,164 against 130,131,130; [1937, 6143] 156,162,166 against 130,129,130. Each lies beside dark outline px (the approved's darkest within 2 px: 32 to 57).
- Box count (SW127/extra/boxspeck.py, printout extra/boxspeck_bottom.txt; outside the outline mask and more than 30 brighter than ground, no test against the approved): 47 px in 34 groups (25 of one pixel, largest 4), brightness 141 to 161 (mean of the three channels); 24 of them on mask value 0 or 1, 23 on mask 9 to 127. The approved enlarged, same test: 5 px, none at mask 8 or less. The approved at its own size, frame box [1080, 3612, 1199, 3687]: 0 brighter. For scale, the same count on BD77's lower tip box: 30 px, all on mask 1 (140 to 178), approved enlarged 0; on SW127's bottom crystal box: 96 on mask 0 or 1. The rest of the tassel above it, box [1700, 5300, 2100, 6021]: 18 px, 2 on mask 0 or 1.
- By eye (PLACE_tassel_ends_300.jpg, PLACE_tassel_ends_300_mask.jpg, box [1821, 5927, 2017, 6237]; PLACE_tassel_ends_100.jpg, box [1620, 5300, 2210, 6230]): at 300 % a thin pale rim with a few brighter dots outside the dark outline of the strand ends and of the right strand's right edge, where the approved has a soft pale rim. At 100 % I do not see it. Weaker than BD77's tip.
- My reading: the same kind as BD77 by the test that made BD77 a FAULT (12 px against 13 by the speck count), smaller in brightness. The lead's line "a cluster of more than 20" is met by the box count (24) and not by the speck count (12). The first line of this file stays as it is until the lead rules; a dated line will be added below.

Rim table (SW187/extra/rimtab.py; outline mask; px on the ground side of the half-cover edge, farther out than D px and more than T levels off the ground; hi-res / approved enlarged 5/3):
| farther than | T > 4 | T > 12 | T > 20 | T > 30 |
|---|---|---|---|---|
| 1 px | 39,398 / 41,292 (-4.6 %) | 20,977 / 18,864 (+11.2 %) | 12,301 / 8,745 (+40.7 %) | 5,229 / 3,612 (+44.8 %) |
| 2 px | 21,621 / 22,834 (-5.3 %) | 9,109 / 9,252 (-1.5 %) | 5,338 / 4,393 (+21.5 %) | 2,223 / 1,423 (+56.2 %) |
| 3 px | 9,077 / 9,105 (-0.3 %) | 3,711 / 3,721 (-0.3 %) | 2,001 / 1,460 (+37.1 %) | 653 / 240 (+172.1 %) |
| 4 px | 4,249 / 4,280 (-0.7 %) | 1,173 / 1,168 (+0.4 %) | 392 / 226 (+73.5 %) | 82 / 16 |
| 5 px | 1,569 / 1,362 (+15.2 %) | 135 / 84 | 25 / 5 | 6 / 3 |
| 6 px | 353 / 256 | 22 / 7 | 4 / 0 | 0 / 0 |

- The lead's test (a) is the cell "3 px, T > 12": -0.3 % (closed mask, look.py: 3,838 against 3,880, -1.1 %). Under the 10 % line.
- Summed levels off the ground beyond 3 px: 157,422 hi-res against 161,610 approved enlarged (lower). At T > 12 beyond 3 px: brighter than ground 2,898 against 2,872; darker 813 against 849.
- By place: 55 cells of 200 px hold any such px, 26 of them below the approved enlarged; largest excess 98 px ([2200, 4200, 2400, 4400]: 526 against 428), then 39 ([1000, 2400, 1200, 2600]), 30, 29, 14, 10; excess summed over the cells above: 287.
- Read straight: the count at the lead's line did not grow; the strong end did: beyond 3 px and over 30 levels 653 against 240; beyond 4 px and over 30: 82 against 16. Different from the other weapons in one cell: the faint end beyond 5 px is wider here (more than 4 levels off and beyond 5 px: 1,569 against 1,362; beyond 6 px: 353 against 256). Small counts; where they lie I did not find out: UNKNOWN.
- The strong end by place (far30.py, closed mask): 707 against 259 in 44 places. Largest: [2182, 4247, 2330, 4423] 150 against 37 (largest 55 levels off ground, farthest 5.4 px); [1650, 3444, 1715, 3643] 70 against 18; [1050, 2612, 1138, 2820] 57 against 0 (the left loop's outer edge, beside the weak ringing named in b.1 above); [1389, 3565, 1415, 3677] 50 against 45; [1745, 368, 1833, 548] 43 against 1 (the blade's left edge near the tip); [1698, 4600, 1834, 4782] 34 against 18.
- Looked at 300 % at the largest (extra/zoom_far30a.jpg, box [2158, 4180, 2354, 4490], the outer edge of a curved gold band): the same soft dark outline in both panes, darker in the hi-res; no second edge, no halo. The other places were not looked at again for this entry.

## Added 03:14 AM Mountain Time, December 4, 2026: the tassel ends, ruled

- RULED by the lead (mail of 3:05 AM): the tassel ends [1801, 6021, 1998, 6144] are NOT a third box. NAMED, not mended. This settles the "not ruled yet" in the section above. The first line stays CLEAN, THINGS NAMED.
- The place goes in as the largest cluster of counted specks. My numbers, MEASURED at 3:00 AM on the out/ files: speck count in the cell 13 px, 12 of them brighter, all 12 on mask value 1; box count 47 px more than 30 brighter than the ground on the ground side, 24 of them on mask value 0 or 1, brightness 141 to 167; approved enlarged 5; approved at its own size 0. Not seen at 100 %; at 300 % pale dots only, no black teeth.
- The lead's reasons, STATED by the lead as measured by him, not measured by me: the held solve tried there clears the ground side (beyond the approved's range by more than 10 / more than 30: 243 / 17 -> 1 / 0) but costs BD140 its lock: 99.9th 2.36 -> 2.64 (limit 2.5), largest 7.76 -> 13.92 (limit 12), 5 px over 12; BD140 passes today. Not of BD77's kind: weapon side more than 40 from the plain enlargement 0 px, pixels at 0: 0 (BD77's box had 11 and 110, SW127's 67 and 100). The lead looked at my 300 % crop: a crisper outline with a faint pale fringe the enlargement has too.
- Crops kept beside this file: PLACE_tassel_ends_100.jpg, PLACE_tassel_ends_300.jpg, PLACE_tassel_ends_300_mask.jpg.

Lead, December 4, 2026, 3:58 AM Mountain Time. On the closed mask only. Every line above about the closed mask was written on the earlier closed mask. After this look the mask closed for tracing was made again by another rule (the plain mask with pixels raised to 255 only where a closing at half cover shuts gaps of up to 2 px, nothing lowered; `closed.py`, sha256 67ee66b3...75fc), and that is the file in the folder now. It was tested by a worker who did not write the rule (`report_closed.md`: all 19 pass), and its numbers stand in this weapon's notes and measures.json. The lines on the closed mask in this look were not counted again one by one. The first line of this look stays as it is.

Lead, December 4, 2026, 4:17 AM Mountain Time. On the mean only. This look gives 0.1463 as the mean difference of the reduced picture against the approved picture; the weapon's notes, its measures.json and the README table give 0.1468. Both count the same differences. The table sums them in double precision and equals the exact count of the package checker (bardic_worker, second pass, finding D1), so the table's figure rules. MEASURED by the lead (`looks_means.json`): summed in single precision down one column, the same differences give 0.1463, the look's figure to the digit. So the look's figure is a single-precision sum. The verdict on the mean is the same either way (limit 0.30: pass). Nothing above this line is changed.
