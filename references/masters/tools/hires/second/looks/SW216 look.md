VERDICT: CLEAN, THINGS NAMED

SW216 Rose in bloom great axe, front view 3600x6400, second look by sweetheart_a_worker (did not make it). Written 02:52 AM Mountain Time, December 4, 2026.
Approved picture used: "Fantasy RPG Weapon Pack 2 - SW216 Rose in bloom great axe final picture - 2160x3840.png". Weapon box, hi-res: [238, 249, 3361, 6146].
Tiles: 31 made by look.py (grid 6 x 7; 11 skipped by look.py as holding no weapon). Looked at: 31 of 31 at 100 %, plus mask/overview.jpg, mask/spot_1 to spot_4, 16 zooms at 300 % in extra/ (shafttop, horn, bladeinner, budright, leafup, flourishLR, flourishUL, shaftgrain, tipcrystal, gripleft, stemworst, crystalpattern, heartglow, worst2, join4810, join2860), 6 mask zooms at 300 % (extra/mz_shafttop, mz_gap2, mz_gap3, mz_gap4, mz_horn, mz_bladeinner).
This file describes the out/ files as they were when I ran look.py: picture and both masks written 1:04 AM (file times, MEASURED again at 2:50 AM: unchanged). The lead has said a rule over all 19 fronts is still to come; nothing below describes files made after 1:04 AM.

No FAULT by my reading. One number is over a line the lead set (the rim, +10.5 % and +11.0 % against a line of 10 %). I called it NAMED by applying the lead's ruling on SW187 (2:35 AM), because the table shows the same pattern. The lead has not ruled on SW216 itself; if he rules otherwise the first line changes. No crops saved.

## The rim outside the mask: test (a) reads +10.5 % (outline mask) and +11.0 % (closed mask), over the lead's 10 % line

Plainly: the lead's test (a) is "weapon colour more than 3 px outside the mask's half-cover edge, hi-res count more than 10 % above the approved enlarged = FAULT". Here it is over the line with both masks.
- MEASURED (look.py, numbers.json): px more than 12 levels off the ground and more than 3 px outside the half-cover edge: outline mask 12,876 hi-res against 11,653 approved enlarged 5/3 (+10.5 %); closed mask 13,155 against 11,850 (+11.0 %). More than 2 px outside: 29,130 (outline), 29,485 (closed). Of the ones beyond 3 px, more than 30 levels off: 1,369 against 932 (outline), 1,361 against 914 (closed). Largest off ground beyond 3 px: 72 (outline), 67 (closed). Exact ground more than 3 px inside the edge: 0 and 0.
- Why I read it as the SW187 case (the lead's reasons there, checked here one by one):
  - the faint end is narrower, not wider: at more than 4 levels off ground and beyond 3 px, 29,640 hi-res against 31,612 approved enlarged (-6.2 %);
  - the summed levels off the ground beyond 3 px are lower than the enlargement's: 465,704 against 470,189;
  - it is spread over the outline with no single place: 119 cells of 200 px hold any such px, 32 of them below the approved enlarged; the largest excess in one cell is 120 px ([1800, 2200, 2000, 2400]: 614 against 494), then 91 ([1400, 1400, 1600, 1600]: 348 against 257), 59 ([2400, 2800, 2600, 3000]: 101 against 42), 58 ([1000, 800, 1200, 1000]: 78 against 20), 56 ([1600, 4000, 1800, 4200]), 48, 43, 42, 36, 35; excess summed over the cells above: 1,456;
  - nothing seen by eye in 31 tiles and the zooms at 300 %: no halo, no doubled edge, no fringe that the approved pane does not show.
  The known "edges come out harder": the same rim with more contrast.
- MEASURED table (SW187/extra/rimtab.py, printout extra/rimtab.txt; outline mask; px on the ground side of the half-cover edge, farther out than D px and more than T levels off the ground; hi-res / approved enlarged 5/3):

| farther than | T > 4 | T > 12 | T > 20 | T > 30 |
|---|---|---|---|---|
| 1 px | 83,041 / 85,738 (-3.1 %) | 49,831 / 47,372 (+5.2 %) | 30,238 / 28,503 (+6.1 %) | 16,184 / 14,518 (+11.5 %) |
| 2 px | 54,902 / 57,275 (-4.1 %) | 29,130 / 27,382 (+6.4 %) | 15,474 / 14,242 (+8.7 %) | 7,157 / 6,031 (+18.7 %) |
| 3 px | 29,640 / 31,612 (-6.2 %) | 12,876 / 11,653 (+10.5 %) | 4,683 / 4,120 (+13.7 %) | 1,369 / 932 (+46.9 %) |
| 4 px | 14,954 / 16,411 (-8.9 %) | 4,704 / 3,791 (+24.1 %) | 756 / 473 (+59.8 %) | 88 / 42 |
| 5 px | 4,057 / 4,827 (-16.0 %) | 709 / 391 (+81.3 %) | 59 / 14 | 6 / 2 |
| 6 px | 655 / 874 | 62 / 26 | 11 / 4 | 1 / 0 |

  At T > 12, farther than 3 px: brighter than ground 7,598 against 5,733; darker 5,278 against 5,920.
- Read straight: the strong end did grow, as on SW187 and by less than there (SW187's same cells: +12.0 %, +40.5 %, +93.7 %). Beyond 4 px and over 20 levels off: 756 against 473; beyond 5 px and over 30: 6 against 2. Small counts; I could not find them by eye; they are not "no change".
- MEASURED, the strong end by place (BD197/extra/far30.py, closed mask, more than 30 off ground and more than 3 px out; printout extra/far30.txt): 1,361 against 914 in 113 places. Largest: [1100, 1010, 1438, 1329] 173 against 133 (left blade's inner edge; largest 54 levels off ground, farthest 5.0 px); [2180, 1037, 2492, 1316] 136 against 112; [1671, 5885, 1755, 6081] 56 against 35 (bottom crystal's left edge; largest 67); [1642, 4905, 1712, 5115] 48 against 20 (grip's left edge); [1888, 4862, 1913, 4967] 42 against 18; [1907, 2464, 1972, 2584] 38 against 27; [1522, 5068, 1610, 5143] 33 against 18; [2175, 2460, 2276, 2540] 32 against 10; [1944, 344, 1983, 448] 25 against 5.
- Largest places by look.py (outline mask, over 12, beyond 3 px): [1108, 1016, 1437, 1322] 705 px (left blade's inner edge); [1491, 1353, 1588, 1672] 489 (the horn's outer edge); [1938, 2145, 1995, 2374] 435 (the vine's outer edge beside the top of the shaft); [1539, 2713, 1717, 2901] 423; [1554, 2940, 1627, 3137] 372; [2167, 2455, 2367, 2601] 342; [2249, 1036, 2489, 1264] 321; [1956, 425, 2036, 620] 320.
- What it is, by eye (extra/zoom_bladeinner.jpg, mz_bladeinner.jpg, zoom_horn.jpg, mz_horn.jpg, zoom_shafttop.jpg, mz_shafttop.jpg, zoom_budright.jpg, zoom_gripleft.jpg, zoom_tipcrystal.jpg): a soft dark red-brown outline line along the copper and crystal edges, with the mask's half-cover edge running just inside it; on the pink crystal and the grip a soft pink glow rim on the ground. Both are in the approved pane; in the hi-res the dark line is darker and the glow is narrower. No second edge, no halo.
- MEASURED at those places (BD77/extra/edge.py, printout extra/edge.txt; px in a band 4 px outside the edge, hi-res against approved enlarged):
  - left blade's inner edge [1172, 1015, 1368, 1325]: brighter than ground by more than 12: 52 against 49; by more than 30: 24 against 20; darker by more than 12: 460 against 474; by more than 30: 210 against 113.
  - horn [1442, 1355, 1638, 1665]: brighter 14 against 18; 6 against 6; darker 1,084 against 1,089; by more than 30: 653 against 579.
  - top of the shaft and the vine [1797, 2145, 1993, 2455]: brighter 770 against 784; 362 against 364; darker 713 against 593; by more than 30: 72 against 30.
  - bud's right tip [1865, 241, 2061, 551]: brighter 343 against 349; 62 against 96; darker 342 against 334; by more than 30: 102 against 63.
  So the gain is on the dark side: the dark outline outside the mask is darker; the bright rim is the same or less.
- MEASURED against the approved near each px (BD77/extra/beyond.py, printout extra/beyond.txt; 6 px ground side of the edge; brighter / darker than anything near in the approved by more than 12, 24, 40): shaft top, about 862 px of edge: 0, 0, 0 / 0, 0, 0 (largest +5); horn, about 370 px: 0, 0, 0 / 0, 0, 0; blade inner, about 233 px: 0, 0, 0 / 1, 0, 0; bud right, about 358 px: 0, 0, 0 / 4, 0, 0. Nothing on the ground side at these four places that the approved does not have within 2 px.

## Speck count over the whole picture (MEASURED, BD77/extra/speck4.py, reads only; printout extra/speck4.txt)

Rule: hi-res px on the ground side of the outline mask (below half cover), more than 30 levels off the ground, AND more than 24 levels beyond everything the approved picture (enlarged 5/3) has within 2 px.
- Whole picture: brighter 4 px, darker 3 px; of them at mask 8 or less: brighter 0, darker 2. 6 groups of touching px: 5 of one pixel, 1 of 2 to 3, none of 4 or more; largest 2 px. Largest beyond the approved: +29 and -30.
- 5 cells of 200 px hold any, none holds 10 or more: [1894, 4243, 1895, 4245] 2 px; [1854, 6069, 1858, 6074] 2 px, darker, both at mask 8 or less (bottom crystal's lower edge); [1850, 1391, 1851, 1392] 1; [3332, 2109, 3333, 2110] 1; [1985, 3453, 1986, 3454] 1.
- No place of the BD77 / SW127 kind (there 13 px and 32 px of this count on pixels whose mask is 1, in one place each). Here 2 px in the whole picture.
- The simple count (outline mask 8 or less and picture more than 30 off ground, no test against the approved; BD77/extra/speck2.py, extra/speck2.txt): 790 px (149 brighter, 641 darker), 514 groups (379 of one pixel, 112 of 2 to 3, 23 of 4 or more, largest 42 px); at mask 2 or less: 653; with the closed mask 322 px (38 brighter, 284 darker). The approved at its own size has 0 such px under its own alpha (BD77/extra/speck3.py, extra/speck3.txt). Of the 790, all but the 2 above are within 24 levels of what the approved has within 2 px: the mask's pinholes and the dark outline outside the soft edge, not specks made by the hi-res step.

## What I found, by letter

a. Joins between sections: none seen.
  - Borders inside the weapon box: x 465, 600, 1060, 2540, 2860, 2995; y 1585, 1955, 3015, 3380, 4445, 4810. By eye on the tiles: no step, line or change of sharpness across them.
  - MEASURED (BD201/extra/join.py, printout extra/join.txt): mean jump of (hi-res minus approved enlarged, brightness) across each border line over the weapon px on it, against the same on 8 lines 5 to 20 px either side (median, largest): x 465: 2.114 against 2.223 (2.368), 1,220 px on the line; x 600: 1.521 against 1.468 (1.543); x 1060: 1.221 against 1.276 (1.399); x 2540: 1.542 against 1.509 (1.780); x 2860: 2.756 against 2.377 (2.778); x 2995: 1.649 against 1.594 (1.748); y 1585: 1.612 against 1.714 (1.968); y 1955: 1.275 against 1.288 (1.350); y 3015: 0.646 against 0.655 (0.715), 226 px; y 3380: 2.394 against 2.462 (2.695); y 4445: 0.876 against 1.103 (3.336), 258 px; y 4810: 1.657 against 1.537 (1.645), 309 px.
  - One line is above all its 8 neighbours: y 4810, by 0.012 of a level (1.657 against 1.645). Looked at 300 % across it on the grip (extra/zoom_join4810.jpg, box [1652, 4655, 1848, 4965]): no line, no step. x 2860 is over its median and under its largest neighbour; looked at 300 % (extra/zoom_join2860.jpg, box [2762, 1595, 2958, 1905]): no line, no step.

b. Doubled edges, ghosting, halo, ringing, ground biting in, fringe: none found.
  1. The rim outside the mask: above. NAMED (the lead's SW187 ruling applied by me).
  2. Pale grey smudge at the top of the gap between the white shaft and the vine, under the heart, about [1880, 2195, 1900, 2260] (zoom_shafttop, mz_shafttop): ragged pale streaks on the ground just under the place where shaft and vine meet. In both panes, a little more streaky in the hi-res. The lower part lies outside the mask's half cover. MEASURED (extra/gap.py, printout extra/gap.txt) over the px below half cover in [1875, 2200, 1914, 2418] (5,049 px): more than 12 off the ground 1,377 hi-res against 1,313 approved enlarged; of them farther than 3 px from the edge 279 against 222; more than 30 off and farther than 3 px: 37 against 32; farther than 6 px and over 12: 0 against 0; largest off ground beyond 3 px 45 against 41; summed levels beyond 3 px 9,267 against 9,208. The approved at its own size, frame box [1125, 1320, 1148, 1451]: 1,829 px below half alpha, 490 of them more than 12 off the ground, 242 more than 30. So the approved's own; not a real part of the weapon by eye (no shape, a smear). NAMED. For the lead to rule if he reads test (b) otherwise.
  3. Row through that gap, y 2230, x 1877 to 1899 (BD197/extra/probe.py, MEASURED): shaft 218, 209, 208 at mask 255; then 200, 181, 156, 128 (red channel) at mask 231, 139, 104, 48; ground 110, 110, 112 at mask 0 from x 1886 to 1889; then the vine's dark edge 114 to 125 (red) at mask 12 to 36, 145 at mask 109, 169 at 221, 177 at 181, 158 at mask 96, 130 at 247. The approved enlarged reads within 9 levels of the hi-res on every px of that row. The mask 96 between 181 and 247 is one of the soft-mask dips.
  4. Soft pink glow rim on the ground round the crystal buds, the heart, the grip's left edge and the bottom crystal (tiles; zoom_budright, zoom_heartglow, zoom_gripleft, zoom_tipcrystal): in both panes, narrower in the hi-res. The approved's own. NAMED.
  5. Thin pale line outside the dark outline on the left edge of the right blade's upper tip (zoom_worst2, box [2314, 635, 2510, 945]): in both panes. NAMED.
  6. Ground biting into the weapon: none. MEASURED: exact ground more than 3 px inside the half-cover edge: 0 px (both masks).

c. Anything in one picture and not in the other: nothing found. Rose bud and its sepals, stem with thorns, both crystal blades with their copper frames and inner crystal, the leaves, the heart, the horn, the white shaft, the vine with its thorns round the shaft, the collar, the pink grip wrap with its bead rows, the bottom crystal: the same in every pair.

d. A mark that now reads as real writing, a rune or an emblem: none. Four small engraved leaf flourishes on the blades' corners (tiles r2_c1, r2_c6, r3_c1, r3_c6; zoom_flourishUL [500, 1245, 696, 1555], zoom_flourishLR [2912, 2345, 3108, 2655]): in the approved too, crisper in the hi-res, the same shape; they read as engraved leaf ornament, not as letters.

e. Noise, banding, blocky or blotchy, a patch clearly softer than round it: no fault found at 100 %. Three things named.
  - Enlarged-only areas: none listed (maker's notes: "None"; look.py lists 0; maker STATED detail in 98.7 % of the weapon's area). I saw no patch softer than round it.
  - Fine grain on the plain white shaft, lower half. Seen faintly at 100 % (tile r5_c3: an even, fine matt grain, no blotches, no pattern) and plainly at 300 % (extra/zoom_shaftgrain.jpg). The approved has it weaker. MEASURED (SW187/extra/flat.py, printout extra/flat.txt: standard deviation of brightness minus its own blur of 3 px): [1750, 3700, 1850, 3900] 2.03 hi-res against 1.10 approved enlarged, largest 11.3 against 5.8; [1760, 3900, 1850, 4100] 1.98 against 1.06, largest 11.1 against 5.5; upper shaft [1750, 2900, 1850, 3100] 1.08 against 0.90, largest 5.3 against 5.3. About two levels where the approved has one. More than on SW187's enamel (0.92 against 0.56). I read it as the approved's surface grain made stronger, not as noise laid on: NAMED, and the one thing on this weapon the lead may want to look at himself.
  - Fine regular dot pattern in the crystal facets of the right blade (tile r2_c5; extra/zoom_crystalpattern.jpg, box [2516, 1150, 2712, 1460]; also seen in zoom_join2860): in the approved pane too, more marked in the hi-res, even. MEASURED [2560, 1250, 2700, 1420]: 5.62 against 4.64, largest 71.3 against 70.9. NAMED.
  - Finer grain on the copper leaf and the rose stem's cup (zoom_leafup, zoom_stemworst): the approved's metal sparkle, finer and more marked. MEASURED on boxes with drawn detail in them, for scale: [1560, 1100, 1640, 1180] 17.40 against 14.69; [1790, 1000, 1870, 1060] 19.48 against 17.90; [1780, 2500, 1860, 2800] 12.29 against 11.43; [1750, 4300, 1850, 4420] 13.15 against 11.44.
  - The woven dot pattern of the pink grip wrap (zoom_join4810, zoom_gripleft): in the approved pane too; even, no blocks.

f. Overshoot (MEASURED by look.py against the approved's 3x3 range): brighter by more than 12: 0.29 % of weapon px, darker 0.15 %; by more than 24: 0.017 % and 0.005 %; largest +56 and -64. The approved plainly enlarged, same test: 0.00 %, 0.00 %, 0.000 %, 0.000 %, +24 and -20. In the band 3 px inside the edge (109,006 px), hi-res / approved enlarged: darker by more than 12: 0.3 % / 0.0 %; more than 24: 0.01 % / 0.00 %; brighter by more than 12: 1.9 % / 0.1 %; more than 24: 0.15 % / 0.00 %.
  - Does it read as a fault at 100 %: no. Densest places over 24 (53 places in all): [1575, 1096, 1700, 1235] 66 px, the upper left leaf (zoom_leafup at 300 %: finer grain and crisper veins, no ringing line); [2940, 2429, 3080, 2576] 65 px, the lower right engraved flourish (zoom_flourishLR: crisper, same shape); [433, 1582, 490, 1685] 26; [3143, 1742, 3193, 1825] 25; [2373, 1168, 2440, 1259] 22; [2093, 1712, 2142, 1792] 18; [1693, 4210, 1726, 4270] 17; [2810, 1427, 2878, 1483] 15. The last six were not zoomed one by one; on their tiles at 100 % nothing reads as a fault.
  - Whole-box difference against the approved enlarged at the four edge places (edge.py): by more than 24 levels: 0, 1, 0 and 8 px; by more than 48: 0 in all four; largest -34 and +27.

## Step 3, masks

Overview (mask/overview.jpg): both masks cover the whole weapon in one piece; the four gaps between the white shaft and the vine are open in both. 100 % at the thin parts and the holes (spots 1 to 4) and 300 % at the gaps, the horn and the blade's inner edge (mz_*): nothing cut off, nothing covered that is bare ground. The mask's edge is a little ragged along the vine's inner edge in the gaps (mz_gap2, mz_gap3), a pixel or two.

Closed ground regions (MEASURED):

| | all | 25 px or more | 400 px or more |
|---|---|---|---|
| picture, exact ground | 144 | 4 | 3 |
| outline mask, below half cover | 1,232 | 7 | 4 |
| outline mask, at 0 | 68 | 4 | 3 |
| closed mask, below half cover | 649 | 4 | 4 |
| closed mask, at 0 | 61 | 4 | 3 |

Where they differ:
- The four holes are the same in the picture and both masks (SW127/extra/regions.py, printout extra/regions.txt), the four gaps between shaft and vine. Picture's exact ground / outline mask's region below half cover / closed mask's:
  - 2,603 px [1883, 2216, 1903, 2407] / 5,030 px [1879, 2205, 1910, 2413] / 5,023 px;
  - 4,848 px [1687, 2877, 1717, 3144] / 7,745 px [1682, 2867, 1721, 3153] / 7,721 px;
  - 505 px [1882, 3627, 1890, 3726] / 1,786 px [1870, 3613, 1893, 3742] / 1,742 px;
  - 311 px [1700, 4086, 1717, 4131] / 1,082 px [1692, 4075, 1721, 4155] / 1,066 px.
  Every one open in both masks: 0 px at half cover on the picture's ground. The mask's hole is larger than the picture's exact ground each time because the soft edges of shaft and vine reach into the gap from both sides; the fourth is under 400 px of exact ground in the picture and over 400 in the masks, which is the "3 against 4" in the table.
- MEASURED in the two narrow gaps (extra/gap.py): [1868, 3605, 1896, 3745]: 1,792 px below half cover, 531 exact ground hi-res against 483 approved enlarged; more than 12 off the ground 588 against 576, of them farther than 3 px from the edge 68 against 68; more than 30 and farther than 3 px: 3 against 0. [1688, 4070, 1724, 4160]: 1,100 px, 334 against 327; 299 against 296, farther than 3 px 9 against 3; more than 30 and farther than 3 px: 0 against 0. Same as the approved.
- Picture holes of 25 px or more not open in a mask: 0 and 0.
- Mask holes of 25 px or more (below half cover) where the picture is not exact ground: outline 5, closed 2. The two narrow gaps above (share of exact ground 0.30 and 0.31) in both masks; then, outline mask only, 29 px [2050, 2327, 2056, 2342], 27 px [2482, 1013, 2492, 1027], 27 px [1722, 3600, 1723, 3627] (a slit 27 px long).
- Strips or slits longer than about 100 px: none. The only regions below half cover longer than 100 px are the gaps themselves (208, 286 and 129 px long), and they are real gaps.
- Loose pieces at half cover: outline 357 (356 islands: 332 of 1 to 4 px, 23 of 5 to 24, 1 of 25 or more), closed 243 (242 islands: 233, 9, 0). On bare ground: 0 and 0. Largest islands, outline: 40 px [1710, 1191, 1712, 1218] (27 px long), 21 px [1645, 4391, 1647, 4404], 19 px [1614, 890, 1622, 899], 17 px [1914, 4315, 1917, 4325], 15 px [1576, 2134, 1579, 2148]; closed: 17 px [1918, 4462, 1921, 4470], 9 px [1577, 2139, 1578, 2148].
- Pieces at mask value over 0: outline 1, closed 1 (no islands).
- Pinholes: the same soft-mask dips as on SW187 (example in b.3: 221, 181, 96, 247 across the vine's edge). MEASURED: 653 px of the picture more than 30 off ground carry outline mask 2 or less. Maker STATED 314 pinholes and 25 loose specks of 6 px or fewer in the approved outline at half cover. The known soft-mask holes of the lead's ruling. NAMED.
- Half-cover edge against the picture's edge: off by more than 2 px where the rim is (29,130 px beyond 2 px with the outline mask, hi-res; 27,382 approved enlarged: +6.4 %); the same in the approved. BD197/extra/rim.py on the four gaps (rows where an unbroken run of weapon colour goes on beyond the half-cover edge): median 0, 90th 0, largest 1 px, rows over 2 px: 0, both masks. No real part of the weapon lies outside the mask (test b): what lies outside is the dark soft outline, the pink glow and the smudge of b.2. Mask on bare ground more than 3 px from the weapon (test c): none seen; islands on bare ground 0.
- Mask over 0 on px where the picture is exactly ground (look.py): 773 px (outline), 1,051 px (closed). Not judged further; the pieces test finds none of it apart from the weapon.

## Step 4, numbers (MEASURED by look.py, numbers.json)

- Size 3600x6400, 5/3 of 2160x3840: yes. Both masks 3600x6400.
- Four corners: 110,110,112 each.
- Mask 0 but picture not 110,110,112: outline mask 0 px, closed mask 0 px. (Maker STATED how: 29,044 px whose mask rounded to 0 but whose colour is off the ground carry mask value 1, 25,704 in the closed mask. So this test passes by the way the mask is written; the speck count above is the test that looks at those px.)
- Reduced (INTER_AREA) against approved over 1,999,426 weapon px: mean 0.122 (limit 0.30): pass; 99.9th 1.36 (limit 2.5): pass; largest 6.44 (limit 12): pass; 0 px over 12. The largest: hi-res [1827, 1052] 6.44, [2412, 790] 6.4, [1827, 1060] 5.92, [1827, 1054] 5.88, [247, 1965] 5.84, [1827, 1055] 5.8, [1737, 1424] 5.76, [1742, 1299] 5.64.
- At 300 % at the two largest places: [1827, 1052], the rose stem under the bud's cup (extra/zoom_stemworst.jpg, box [1729, 900, 1925, 1210]): the bright lines along the stem are crisper and the cup's grain finer; nothing else seen. [2412, 790], the right blade's upper tip (extra/zoom_worst2.jpg): a crisper tip, the pale line of b.5; nothing else seen.
- Approved ground px where the reduced picture differs by more than 1 level: 476 (look.py). Not looked at one by one.

## UNKNOWN

- The lead's ruling on SW216's rim itself: not given yet. I applied his SW187 ruling.
- Whether the rule still to come over all 19 fronts (pull ground-side pixels back) changes anything else in this picture: to be looked at when the lead says the files are final (a dated line will be added below).
- Six of the eight densest overshoot places were looked at on their tiles at 100 % only, not at 300 %.
- Maker's numbers quoted as STATED (98.7 %, 314 pinholes, 25 specks, 29,044 and 25,704 px at value 1): not checked by me.

## Added 02:58 AM Mountain Time, December 4, 2026 (rulings by the lead, mail of 2:56 and 2:57 AM)

- The rim (+10.5 % outline mask, +11.0 % closed mask): NAMED, ruled by the lead on SW216 itself. The first line stays CLEAN, THINGS NAMED. The first UNKNOWN line above is settled by this.
- The fine grain on the plain white shaft: the lead looked at extra/zoom_shaftgrain.jpg and ruled it NAMED, not a fault ("even, fine, no blotches, no pattern"; 2.03 against 1.10). His words for the notes: "for a flat white take the tone from the approved picture".
- The rule over all 19 fronts that was still to come is WITHDRAWN by the lead (2:57 AM). So this picture stays as it is (written 1:04 AM) and this look stands as written; the second UNKNOWN line above falls away. Nothing was looked at again for this entry.

Lead, December 4, 2026, 3:58 AM Mountain Time. On the closed mask only. Every line above about the closed mask was written on the earlier closed mask. After this look the mask closed for tracing was made again by another rule (the plain mask with pixels raised to 255 only where a closing at half cover shuts gaps of up to 2 px, nothing lowered; `closed.py`, sha256 67ee66b3...75fc), and that is the file in the folder now. It was tested by a worker who did not write the rule (`report_closed.md`: all 19 pass), and its numbers stand in this weapon's notes and measures.json. Counted on the file as it is now by the package checker (bardic_worker): the rim test with the closed mask reads +10.6 % (12,736 against 11,512), not +11.0 % (13,155 against 11,850). With the plain outline mask it stands as above, +10.5 % (12,876 against 11,653). The other lines on the closed mask in this look were not counted again one by one. The first line of this look stays as it is.
