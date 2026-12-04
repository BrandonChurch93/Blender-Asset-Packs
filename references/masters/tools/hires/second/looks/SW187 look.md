VERDICT: CLEAN, THINGS NAMED

SW187 Seraph's oath long sword, front view 3600x6400, second look by sweetheart_a_worker (did not make it). Written 02:40 AM Mountain Time, December 4, 2026.
Approved picture used: "Fantasy RPG Weapon Pack 2 - SW187 Seraph's oath long sword final picture - 2160x3840.png". Weapon box, hi-res: [576, 246, 3024, 6154].
Tiles: 24 made by look.py (grid 5 x 7; 11 skipped by look.py as holding no weapon). Looked at: 24 of 24 at 100 %, plus mask/overview.jpg, mask/spot_1 to spot_4, 14 zooms at 300 % in extra/ (tipleft, tipleft2, bladeright, feather, window, window2, gold, wingR, island, lowR, grip, heart, pearls, gapworst), 8 mask zooms at 300 % (extra/mz_tipleft, mz_feather, mz_featherL, mz_lowR, mz_lowL, mz_hole152, mz_hole123, mz_grip).
This file describes the out/ files as they were when I ran look.py at about 2:30 AM: picture and outline mask written 12:58 AM, closed mask 12:58 AM (file times, MEASURED again at 2:38 AM: unchanged). The lead has said a rule over all 19 fronts is still to come; nothing below describes files made after 12:58 AM.

No FAULT. One number is over a line the lead set and was ruled NAMED by the lead (the rim, below). No crops saved.

## The rim outside the mask: test (a) reads +12.0 %, over the lead's 10 % line; ruled NAMED by the lead at 2:35 AM

Plainly: the lead's test (a) is "weapon colour more than 3 px outside the mask's half-cover edge, hi-res count more than 10 % above the approved enlarged = FAULT". Here it reads +12.0 % with both masks, and that is over the line.
- MEASURED (look.py, numbers.json): px more than 12 levels off the ground and more than 3 px outside the half-cover edge: outline mask 15,456 hi-res against 13,800 approved enlarged 5/3 (+12.0 %); closed mask 15,919 against 14,219 (+12.0 %). More than 2 px outside: 33,372 (outline), 34,117 (closed). Of the ones beyond 3 px, more than 30 levels off: 1,875 against 968 (outline), 1,908 against 952 (closed). Exact ground more than 3 px inside the edge: 0 and 0.
- The lead ruled it NAMED, not FAULT, because the 10 % line was set to catch a wider rim or a halo, and the table below shows this is neither:
  - the faint end is narrower, not wider: at more than 4 levels off ground and beyond 3 px, 31,789 hi-res against 35,070 approved enlarged (-9.4 %);
  - the summed levels off the ground beyond 3 px are lower than the enlargement's: 530,983 against 536,624;
  - it is spread over the whole outline with no single place: 133 cells of 200 px hold any such px, 100 of them above the approved enlarged and 33 below; the largest excess in one cell is 98 px ([2600, 3200, 2800, 3400]: 413 against 315), then 93, 85, 84, 78, 67 (all on the right wing), 60 [600, 3000, 800, 3200], 56 [800, 3400, 1000, 3600], 50 [1600, 400, 1800, 600]; excess summed over the cells above: 1,959;
  - nothing seen by eye in 24 tiles and the zooms at 300 %: no halo, no doubled edge, no fringe that the approved pane does not show.
  It is the known "edges come out harder": the same rim with more contrast. The same px that were 5 to 12 levels off the ground in the enlargement are now over 12, so a count at one level goes up while the rim itself does not grow.
- MEASURED table (extra/rimtab.py, printout extra/rimtab.txt; outline mask; px on the ground side of the half-cover edge, farther out than D px and more than T levels off the ground; hi-res / approved enlarged 5/3):

| farther than | T > 4 | T > 12 | T > 20 | T > 30 |
|---|---|---|---|---|
| 1 px | 95,897 / 102,290 (-6.2 %) | 58,610 / 55,584 (+5.4 %) | 35,396 / 31,088 (+13.9 %) | 17,375 / 14,053 (+23.6 %) |
| 2 px | 60,692 / 66,302 (-8.5 %) | 33,372 / 32,521 (+2.6 %) | 18,404 / 15,778 (+16.6 %) | 7,742 / 5,787 (+33.8 %) |
| 3 px | 31,789 / 35,070 (-9.4 %) | 15,456 / 13,800 (+12.0 %) | 6,446 / 4,588 (+40.5 %) | 1,875 / 968 (+93.7 %) |
| 4 px | 15,391 / 17,570 (-12.4 %) | 6,064 / 4,919 (+23.3 %) | 1,614 / 685 (+135.6 %) | 220 / 62 |
| 5 px | 4,575 / 5,674 (-19.4 %) | 952 / 609 (+56.3 %) | 179 / 27 | 24 / 0 |
| 6 px | 682 / 987 | 78 / 55 | 8 / 1 | 1 / 0 |

  At T > 12, farther than 3 px: brighter than ground 9,380 against 7,315; darker 6,076 against 6,485. The same cell of the table for the two weapons before this one: BD77 +5.4 %, SW127 +5.9 % (SW127's read on its remade file).
- Read straight: the strong end did grow. Beyond 4 px and over 20 levels off: 1,614 against 685; beyond 5 px and over 30: 24 against 0. These are small counts on an outline of this length, and I could not find them by eye, but they are not "no change".
- MEASURED, the strong end by place (BD197/extra/far30.py, closed mask, more than 30 off ground and more than 3 px out; printout extra/far30.txt): 1,908 against 952 in 111 places. Largest: [1669, 351, 1775, 730] 194 against 61 (blade's left edge near the tip; largest 82 levels off ground, farthest 6.2 px); [865, 3430, 1031, 3644] 152 against 106; [2667, 3565, 2814, 3798] 117 against 68; [2340, 4596, 2559, 4832] 96 against 107; [2885, 3085, 2951, 3308] 84 against 18; [2570, 3423, 2657, 3635] 73 against 23.
- Largest places by look.py (outline mask, over 12, beyond 3 px): [676, 3102, 1030, 3642] 1,099 px (left wing's feather tips); [1833, 313, 1948, 767] 842 (blade's right edge at the tip); [1675, 346, 1774, 724] 747 (blade's left edge at the tip).
- What it is, by eye:
  - Blade's edges near the tip (extra/zoom_tipleft.jpg, zoom_tipleft2.jpg, mz_tipleft.jpg, zoom_bladeright.jpg): a dark outline line with a thin pale line outside it. The pale line is in the approved picture too (seen in the left pane of each pair); in the hi-res it is thinner and brighter. The mask's half-cover edge runs inside the dark line, so the pale line lies outside the mask in both. The known "mask edge a few px inside the colour edge" of the approved cut-out.
  - Feather tips of both wings (extra/zoom_feather.jpg, zoom_wingR.jpg, zoom_lowR.jpg, mz_feather.jpg, mz_featherL.jpg, mz_lowR.jpg, mz_lowL.jpg): the same soft pale-grey rim in both panes; the dark outline is stronger in the hi-res; no halo, no second edge.
- MEASURED at those places (BD77/extra/edge.py; px outside the edge, hi-res against approved enlarged): [1593, 507, 1789, 817] brighter than ground by more than 12: 375 against 478, by more than 30: 195 against 173; darker by more than 12: 492 against 380, more than 30: 100 against 60. [1847, 745, 2043, 1055]: brighter 273 against 495; more than 30: 189 against 301; darker 350 against 204; 3 against 1. [2820, 3045, 3016, 3355]: brighter 275 against 281; 173 against 176; darker 1,068 against 954; more than 30: 118 against 23.
- MEASURED against the approved near each px (BD77/extra/beyond.py, 6 px ground side of the edge; brighter than anything near in the approved by more than 12 / 24 / 40, largest): [1593, 507, 1789, 817], about 501 px of edge: 82 / 30 / 1, +40; [1847, 745, 2043, 1055], about 816 px: 42 / 24 / 10, +53; [2820, 3045, 3016, 3355]: 6 / 0 / 0, +18; [574, 3397, 770, 3707], about 898 px: 83 / 30 / 0, +39.

## Speck count over the whole picture (MEASURED, BD77/extra/speck4.py, reads only; printout extra/speck4.txt)

Rule: hi-res px on the ground side of the outline mask (below half cover), more than 30 levels off the ground, AND more than 24 levels beyond everything the approved picture (enlarged 5/3) has within 2 px.
- Whole picture: brighter 137 px, darker 17 px; of them at mask 8 or less: brighter 2, darker 8. 120 groups of touching px: 103 of one pixel, 12 of 2 to 3, 5 of 4 or more; largest 6 px. Largest beyond the approved: +53 and -33.
- 19 cells of 200 px hold any; 6 hold 10 px or more: [629, 3508, 716, 3597] 31 px (29 brighter; 1 at mask 8 or less), left wing's upper feather edge; [1681, 604, 1701, 720] 30 px (all brighter; 0 at mask 8 or less), blade's left edge near the tip; [672, 3824, 796, 3894] 15; [1938, 739, 1944, 779] 13, blade's right edge; [803, 3898, 897, 3952] 12; [2716, 3906, 2783, 3944] 10. Then [1946, 801, 1965, 985] 7; [1206, 4600, 1279, 4698] 7 (6 darker, 3 at mask 8 or less); [2822, 3815, 2928, 3884] 5; [2435, 4712, 2441, 4721] 5 (2 at mask 8 or less); the rest 5, 5, 3, 1, 1, 1 and smaller.
- No place of the BD77 / SW127 kind. There the specks sat on pixels whose mask is 1 (BD77's tip 13 px, SW127's crystal 32 px by this count); here 10 px in the whole picture, no more than 3 in one cell, and the two largest cells are the pale line and the feather rim described above, on the soft edge (mask over 8). Looked at 300 % at both (zoom_tipleft, zoom_feather): the line is brighter, there are no loose dots.
- The simple count (outline mask 8 or less and picture more than 30 off ground, no test against the approved; BD77/extra/speck2.py): 1,466 px (578 brighter, 888 darker), 1,077 groups (827 of one pixel, 215 of 2 to 3, 35 of 4 or more, largest 9 px); at mask 2 or less: 1,247; with the closed mask 542 px (157 brighter, 385 darker). The approved at its own size has 0 such px under its own alpha (BD77/extra/speck3.py). Of the 1,466, all but the 10 above are within 24 levels of what the approved has within 2 px. So this number is high because of the mask, not the picture: see "pinholes" in Step 3.

## What I found, by letter

a. Joins between sections: none seen.
  - Borders inside the weapon box: x 600, 610, 720 (tiles of column 1), x 2880, 3000, 3010 (column 5); y 1590, 1960 (rows 2 and 3), 3015, 3385 (row 4), 4445 (rows 5 and 6), 4815 (row 6). By eye on those tiles: no step, line or change of sharpness across them.
  - MEASURED (BD201/extra/join.py, printout extra/join.txt): mean jump of (hi-res minus approved enlarged, brightness) across each border line over the weapon px on it, against the same on 8 lines 5 to 20 px either side: x 600: 2.565 against median 2.120 (largest 3.852), 69 px on the line; x 610: 1.965 against 2.272 (3.852), 86 px; x 720: 1.637 against 1.846 (1.930); x 2880: 1.544 against 1.835 (2.069); x 3000: 2.259 against 2.617 (3.123), 54 px; x 3010: no value (31 px on the line, the tool gave none: UNKNOWN); y 1590: 0.689 against 0.815 (0.889); y 1960: 0.598 against 0.738 (0.811); y 3015: 1.032 against 1.164 (1.334); y 3385: 1.223 against 1.348 (1.600); y 4445: 1.748 against 1.814 (1.922); y 4815: 1.861 against 1.972 (2.395).
  - None stands above its neighbours. x 600 is over its median and under its largest neighbour, on 69 px at the left wing's outer end.

b. Doubled edges, ghosting, halo, ringing, ground biting in, fringe: none found.
  1. The rim outside the mask: above. NAMED by the lead's ruling.
  2. The thin pale line outside the blade's dark outline near the tip, both edges, about [1669, 351, 1775, 730] (left) and [1833, 313, 1948, 767] with [1935, 760, 1981, 1121] (right): in the approved picture too, crisper and brighter in the hi-res. By eye at 300 %; numbers above. At 100 % (tiles r1_c3, r1_c4) it reads as a thin bright line along the blade's edge, the same as in the left pane. NAMED.
  3. Pale grey rim under the lower feathers' edges and pale lilac-grey wedges where two feathers meet (tiles r5_c1, r5_c5, r6_c2, r6_c4; zoom_lowR, mz_hole152): in both panes, so from the approved. NAMED.
  4. Ground biting into the weapon: none. MEASURED: exact ground more than 3 px inside the half-cover edge: 0 px (both masks).

c. Anything in one picture and not in the other: nothing found. Blade, three windows, gold lines and crystal inlay, rings and their gaps, both wings feather by feather, heart gem, grip with stitching, pearl strings, star charms, the hanging gold charm, pommel pearl: the same in every pair (tiles; zoom_island, zoom_heart, zoom_grip, zoom_pearls).

d. A mark that now reads as real writing, a rune or an emblem: none. The star charms and the heart are shapes the approved has, not sharper into anything new.

e. Noise, banding, blocky or blotchy, a patch clearly softer than round it: none at 100 %.
  - Enlarged-only areas: none listed (maker's notes: "None"; look.py lists 0; maker STATED detail in 99.6 % of the weapon's area). I saw no patch softer than round it.
  - Faint mottling on the plain white enamel of the blade, seen at 300 % (extra/zoom_gold.jpg), not at 100 %. MEASURED (extra/flat.py: standard deviation of brightness minus its own blur of 3 px): [1660, 1340, 1715, 1620] 0.92 hi-res against 0.56 approved enlarged, largest 4.7 against 3.2; [1660, 2300, 1715, 2600] 0.77 against 0.41, largest 3.2 against 1.8. Under one level. NAMED, not a fault at 100 %.
  - The same measure on three boxes with drawn detail in them, for scale: [1750, 5900, 1850, 6050] (lower end) 7.48 against 6.83; [900, 3600, 1000, 3700] (left wing) 8.25 against 6.99; [1890, 1340, 1945, 1620] (blade, right of the upper window) 21.01 against 20.14.
  - The woven dot pattern of the pink grip wrap (zoom_heart, zoom_pearls): in the approved pane too; a little more marked in the hi-res; even, no blocks.

f. Overshoot (MEASURED by look.py against the approved's 3x3 range): brighter by more than 12: 0.37 % of weapon px, darker 0.28 %; by more than 24: 0.061 % and 0.029 %; largest +58 and -55. The approved plainly enlarged, same test: 0.02 %, 0.01 %, 0.001 %, 0.000 %, +27 and -25. In the band 3 px inside the edge (145,872 px), hi-res / approved enlarged: darker by more than 12: 1.2 % / 0.1 %; more than 24: 0.18 % / 0.00 %; brighter by more than 12: 5.5 % / 0.4 %; more than 24: 1.29 % / 0.03 %.
  - Does it read as a fault at 100 %: no. Densest places over 24: [1777, 2352, 1815, 2719] 402 px, the lowest window's left bevel (zoom_window at 300 %: a crisper pink bevel, no ringing line beside it); [1727, 1270, 1744, 1685] 318 px, the gold line beside the crystal (zoom_gold: crisper line); [1777, 1854, 1793, 2112] 241 px and [1829, 1849, 1844, 2080] 207 px, the middle window's two edges (zoom_window2 at 300 %: the pink bevel lines are crisper and the white sparkle dots in the crystal are smaller and brighter; no ringing line, no second edge); [1935, 760, 1981, 1121] 219 px, the blade's right edge (zoom_bladeright: the pale line of b.2).
  - In [1847, 745, 2043, 1055] the whole box has 331 px brighter than the approved enlarged by more than 24 and 32 by more than 48 (largest -45 / +58): the bright bevel line along the blade's edge; by eye a sharper line, not a second line.

## Step 3, masks

Overview (mask/overview.jpg): both masks cover the whole weapon in one piece; the three blade windows and the gaps between the rings and the blade are open in both. 100 % at the thin parts and the holes (spots 1 to 4): nothing cut off, nothing covered that is bare ground. The mask at the ring's lower edge is a little ragged (spot_1, spot_4; mz_hole123).

Closed ground regions (MEASURED):

| | all | 25 px or more | 400 px or more |
|---|---|---|---|
| picture, exact ground | 190 | 12 | 12 |
| outline mask, below half cover | 1,595 | 49 | 12 |
| outline mask, at 0 | 115 | 12 | 12 |
| closed mask, below half cover | 696 | 14 | 12 |
| closed mask, at 0 | 102 | 12 | 12 |

Where they differ:
- The 12 big holes are the same in the picture and both masks (extra/regions.py, printout extra/regions.txt): three windows 15,417 px [1789, 1293, 1833, 1696], 15,735 px [1789, 1797, 1834, 2198], 15,677 px [1788, 2310, 1834, 2709]; then 931 px [1791, 2821, 1832, 2855]; 1,774 px [1790, 2938, 1833, 2985]; 5,655 px [1394, 2942, 1638, 2982]; 6,420 px [1980, 2942, 2229, 2983]; 5,430 px [1789, 3075, 1833, 3222]; 1,592 px [1790, 3375, 1834, 3413]; 2,443 px [1482, 3382, 1638, 3411]; 2,370 px [1982, 3385, 2136, 3412]; 9,286 px [1790, 3495, 1834, 3732]. Every one open in both masks: 0 px at half cover on them.
- Picture holes of 25 px or more not open in a mask: 0 and 0.
- Mask holes of 25 px or more (below half cover) where the picture is not exact ground: outline 37, closed 2. Outline, largest: 152 px [2618, 3535, 2668, 3603], between two feathers of the right wing, the pale wedge of b.3 (mz_hole152); 142 px [1948, 831, 1957, 910], 79 px long, a slit just inside the blade's right edge; 123 px [2109, 3054, 2180, 3060], 71 px long, the ring's lower edge (mz_hole123); 79 px [2744, 2677, 2745, 2756], 79 px long; then 73, 68, 68, 64 px along the ring's lower edge. Closed mask: 44 px [2074, 3059, 2108, 3061], 38 px [2109, 3057, 2131, 3059], the same ring edge.
- Strips or slits longer than about 100 px: none. Longest 79 px.
- Loose pieces at half cover: outline 556 (555 islands: 493 of 1 to 4 px, 55 of 5 to 24, 7 of 25 or more), closed 265 (264 islands: 234, 28, 2). On bare ground: 0 and 0. Largest islands, outline: 61 px [1793, 3070, 1829, 3072], 46 px [1977, 3388, 1980, 3408], 33 px [1705, 5262, 1708, 5285]; closed: 84 px [1697, 5446, 1699, 5491] (grip's left edge, 45 px long), 44 px [1697, 5496, 1700, 5520], 20 px.
- Pieces at mask value over 0: outline 6 (5 islands, largest 54 px [1793, 6151, 1812, 6154] at the pommel's lowest edge), closed 4 (3 islands). Islands on bare ground: 0 and 0.
- Pinholes: the outline mask has single px of value 1 inside its soft edge, with values over 100 on both sides. Example, row 3527, x 644 to 650: 255, 255, 254, 1, 131, 241, 42; the picture there is 192, 152, 144 (approved enlarged 182, 142, 136). On the left wing's upper feather edge they come every 5 px along the diagonal ([632, 3512], [637, 3517], [642, 3522], [647, 3527], [652, 3532], [657, 3537]). MEASURED: 1,247 px of the picture more than 30 off ground carry mask 2 or less. The dip is in the approved alpha itself: frame row 2116, x 384 to 392: 255, 255, 255, 255, 103, 160, 41, 21, 9; row 2122, x 390 to 398: 255, 255, 255, 255, 102, 125, 35, 18, 4 (a value near 100 between 255 and a higher one). The known soft-mask pinholes of the lead's ruling; maker STATED 898 pinholes and 88 loose specks of 6 px or fewer in the approved outline at half cover. The closed mask has fewer (542 against 1,466 by the simple count). NAMED.
- Half-cover edge against the picture's edge: off by more than 2 px where the rim is (33,372 px beyond 2 px with the outline mask, hi-res; 32,521 approved enlarged: +2.6 %); the same in the approved. No real part of the weapon lies outside the mask (test b): what lies outside is the pale line and the feathers' soft rim. Mask on bare ground more than 3 px from the weapon (test c): none seen; islands on bare ground 0.

## Step 4, numbers (MEASURED by look.py, numbers.json)

- Size 3600x6400, 5/3 of 2160x3840: yes. Both masks 3600x6400.
- Four corners: 110,110,112 each.
- Mask 0 but picture not 110,110,112: outline mask 0 px, closed mask 0 px. (Maker STATED how: 38,985 px whose mask rounded to 0 but whose colour is off the ground carry mask value 1, 32,841 in the closed mask. So this test passes by the way the mask is written; the speck count above is the test that looks at those px.)
- Reduced (INTER_AREA) against approved over 1,333,354 weapon px: mean 0.118 (limit 0.30): pass; 99.9th 0.72 (limit 2.5): pass; largest 5.92 (limit 12): pass; 0 px over 12. The five largest: hi-res [1994, 2987] 5.92, [1995, 2987] 5.48, [1175, 4732] 5.36, [1992, 2987] 5.04, [842, 4092] 5.0.
- At 300 % at the largest place ([1994, 2987], the lower edge of the ring gap right of the blade; extra/zoom_gapworst.jpg, box [1896, 2832, 2092, 3142]): the gap's edge is a little crisper; nothing else seen there.
- Seen in the same zoom, at 300 % only: a small dark dot in the gap's upper left corner, hi-res [1983, 2943] brightness 99 and [1984, 2944] 120 on ground 111 (MEASURED; approved enlarged 108 and 114). The approved has a pixel there at its own size: frame [1190, 1766] brightness 114 with alpha 30, alone on alpha 0. So the approved's own stray pixel, 12 levels off the ground now against 3. Under the 30 levels of the speck count; the outline mask is 1 and 65 on those two px. NAMED.

## UNKNOWN

- Join line x 3010: my tool gave no value (31 weapon px on it). By eye nothing on tile column 5.
- Whether the rule still to come over all 19 fronts (pull ground-side pixels back) changes anything else in this picture: to be looked at when the lead says the files are final (a dated line will be added below).
- Maker's numbers quoted as STATED (99.6 %, 898 pinholes, 88 specks, 38,985 px at value 1): not checked by me.

## Added 02:58 AM Mountain Time, December 4, 2026 (from the lead's mail of 2:57 AM)

- The rule over all 19 fronts that was still to come is WITHDRAWN by the lead. So this picture stays as it is (written 12:58 AM) and this look stands as written; the UNKNOWN line about that rule falls away. Nothing was looked at again for this entry.

Lead, December 4, 2026, 3:58 AM Mountain Time. On the closed mask only. Every line above about the closed mask was written on the earlier closed mask. After this look the mask closed for tracing was made again by another rule (the plain mask with pixels raised to 255 only where a closing at half cover shuts gaps of up to 2 px, nothing lowered; `closed.py`, sha256 67ee66b3...75fc), and that is the file in the folder now. It was tested by a worker who did not write the rule (`report_closed.md`: all 19 pass), and its numbers stand in this weapon's notes and measures.json. Counted on the file as it is now by the package checker (bardic_worker): the rim test with the closed mask reads +12.1 % (15,268 against 13,615), not 15,919 against 14,219. With the plain outline mask it stands as above, +12.0 % (15,456 against 13,800). The other lines on the closed mask in this look were not counted again one by one. The first line of this look stays as it is.
