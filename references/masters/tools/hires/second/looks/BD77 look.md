VERDICT: FAULT

BD77 Harp great bow, front view 3600x6400, second look by sweetheart_a_worker (did not make it). Written 02:15 AM Mountain Time, December 4, 2026.
Tiles: 35 made by look.py (7 more skipped by it: no weapon in them). Looked at: 35 of 35 at 100 %, plus mask/overview.jpg, mask/spot_1 to spot_4 (8 places at 100 %), 15 zooms at 300 % in extra/ (string1, string2, scrolledge, largest, rope, ropeleft, fletch, shaftedge, headleft, gripleft, tipleft, tipright, tip300b, join2660a, mended), 3 mask zooms at 300 % (extra/mz_shaftstrip, mz_largest, mz_headnotch) and one extra pair at 100 % (extra/pair_tip100). No tile reduced, none skipped, no file made and not looked at.
The FAULT was sent to the lead at 2:07 AM; the lead agreed at 2:10 AM and passed it to hires_front_worker for a mend. This file describes the out/ files as they were at 2:01 AM (before any mend).

## THE FAULT

Lower tip of the bow, the scroll's lower right edge, hi-res box about [2340, 6000, 2640, 6145]. Letters b and f. It is the place where the maker's "largest" number fails.
- What: the approved cut-out is hard there: near-black edge pixels (brightness 7 to 30) go straight to ground, approved alpha 255 to 0, in one-pixel stair steps. The hi-res step turned the stair into a thin black saw-tooth line and put pale dots on the ground side of it, at the corners of the steps.
- MEASURED, hi-res, box [2250, 5850, 2750, 6160]: pixels outside the outline mask (below half cover) and more than 30 levels brighter than the ground: 30 px in 26 specks (23 of one pixel, largest 3 px; touching counted with diagonals), brightness 140 to 178 against ground 110, at x 2346 to 2634, y 6004 to 6141. The outline mask is 1 on every one of them (so "mask 0 but picture not ground" still reads 0). All 30 are below half cover in the closed mask too.
- MEASURED, approved at its own size, the same place (frame box [1350, 3510, 1650, 3696]): 0 such px; brightest pixel outside the approved alpha 120. Approved enlarged 5/3 (Lanczos), same test in [2469, 5937, 2665, 6247]: 0 px against 27 hi-res.
- MEASURED, mask pieces: two loose islands of mask value 1 sit there off the weapon: [2523, 6123, 2527, 6126] 12 px and [2348, 6128, 2351, 6131] 9 px (numbers.json, pieces_mask_over_0).
- MEASURED, reduced against approved: largest 23.48 at hi-res [2567, 6092] (limit 12); also 18.96 at [2562, 6097], 13.08 at [2547, 6107], 11.56 at [2565, 6094]; 3 px over 12.
- MEASURED, the edge line: pixels darker than 30 in the 4 px band inside the edge, box [2469, 5937, 2665, 6247]: 427 hi-res against 340 approved enlarged; box [2300, 5950, 2500, 6160]: 214 against 86; box [2562, 5745, 2758, 6055] (the scroll's right edge above the tip): 117 against 65, pale px outside 2 against 0.
- By eye: plain at 300 % (FAULT_lower_tip_300.jpg, FAULT_lower_tip_300_b.jpg). At 100 % (FAULT_lower_tip_100.jpg, tile r7_c5) it shows as a thin black jagged edge with a few pale dots along about 290 px of edge, lower right of the scroll; the approved-enlarged pane has a soft dark edge there and no dots. Small, but made by the hi-res step and not in the approved.
- Why FAULT and not NAMED: the lead's test (a), the hi-res step made it (30 px against 0); and a pale speck on a pixel whose mask is 1 is not a soft edge.
- Crops beside this file: FAULT_lower_tip_100.jpg (pair at 100 %, box [2230, 5290, 2820, 6220]), FAULT_lower_tip_300.jpg (pair at 300 %, box [2432, 5955, 2628, 6265]), FAULT_lower_tip_300_b.jpg (pair at 300 %, box [2469, 5937, 2665, 6247]). Left approved enlarged, right hi-res.

## Speck count over the whole picture (MEASURED, extra/speck4.py, reads only)

Rule: hi-res px on the ground side of the outline mask (below half cover), more than 30 levels off the ground, AND more than 24 levels beyond everything the approved picture (enlarged 5/3) has within 2 px. So the weapon's own soft rim and the mask's dip do not count; only brightness or darkness the approved does not have near that place.
- Whole picture: brighter 104 px, darker 179 px; of them at mask 8 or less: brighter 27, darker 86. 207 groups of touching px: 148 of one pixel, 54 of 2 to 3, 5 of 4; largest 4 px. Largest beyond the approved: +53 and -66. 27 cells of 200 px hold any; 8 cells hold 10 px or more.
- Lower tip [2503, 6093, 2569, 6130]: 13 px, all brighter, all 13 at mask 8 or less. The only place where every speck is on bare-ground mask. (This stricter rule counts 13 of the 30 px of the simple count above.)
- Arrow head, left edge, [2916, 1279, 3067, 1837]: 172 px, all DARKER (69 + 65 + 28 + 10 in four cells; 85 of them at mask 8 or less). This is the head's black outline line drawn blacker, see b.3. It sits on the mask's dip, not on bare ground.
- Bowstring (twisted cord), right edge, x 2627 to 2632, y 1246 to 1794: 43 px (38 brighter, 5 darker; 7 at mask 8 or less), and its left edge x 2598 to 2600, y 1267 to 1373: 7 px. See b.4.
- Harp strings, [1158, 2283, 1373, 3045]: 25 px in 5 cells, brighter, 6 at mask 8 or less: in the strings' glow.
- The simple count (outline mask 8 or less and picture more than 30 off ground, no test against the approved; extra/speck2.py): 1,902 px (1,473 brighter, 429 darker), 1,379 groups, largest 6 px; the approved at its own size has 0 such px under its own alpha (extra/speck3.py). Most of the 1,902 are the glow round the harp strings and the dark outline line on the mask's dip (mask reads 1 on the line between the rim and the body, e.g. row 1402, x 2994 to 3002: mask 2, 35, 9, 1, 1, 43, 255, 255, 255 over brightness 109, 123, 130, 121, 40, 199, 252, 251, 250). So this simple count cannot be used alone as a fault count; the dip is deeper in the hi-res mask (1) than in the approved alpha (18 to 107 on the arrow shaft).

## What I found, by letter

a. Joins between sections: none.
  - By eye on the tiles that hold the borders (x 620, 940, 1110: r2_c1, r2_c2, r3_c1, r3_c2, r4_c1, r4_c2, r5_c2; x 2660: r1_c5, r1_c6, r7_c5, r7_c6; x 3015: r2_c6 to r6_c6; y 1585 and 1955: rows 2 and 3; y 3015 and 3385: row 4; y 4445 and 4815: rows 5 and 6): no step, line or change of sharpness across them.
  - MEASURED (BD201/extra/join.py, printout in extra/join.txt): mean jump of (hi-res minus approved enlarged, brightness) across each border line over the weapon px on it, against the same on 8 lines 5 to 20 px either side: x 620: 1.866 against median 2.030 (largest 2.347); x 940: 1.685 against 1.725 (1.819); x 1110: 1.839 against 1.799 (1.926); x 3015: 4.225 against 4.209 (4.617); y 1585: 1.599 against 1.621 (1.785); y 1955: 2.068 against 2.108 (2.315); y 3015: 1.818 against 1.720 (1.960); y 3385: 1.502 against 1.585 (1.653); y 4445: 2.670 against 2.665 (2.780); y 4815: 2.061 against 2.185 (2.406).
  - x 2660: 3.634 against median 2.619 (largest 3.353) over 415 px. Split: y 5200 to 6144 (341 px): 2.267 against 2.087 (2.947), does not stand out; y 249 to 1300 (67 px): 10.761 against 2.636 (4.034). There the line runs along the pale rim of the top scroll's right edge (the edge is at x about 2655), so it measures the edge, not a join; at 300 % (extra/zoom_join2660a.jpg, zoom_scrolledge.jpg) no seam. By eye: no join.

b. Doubled edges, halo, ringing, fringe:
  1. THE FAULT above (lower tip).
  2. Soft rim outside the mask's half-cover edge, whole weapon; widest round the 7 harp strings (an orange glow, in the approved the same). Picture more than 12 off ground and more than 3 px outside the edge: 36,266 px hi-res against 34,411 approved enlarged (outline mask, +5.4 %); 36,286 against 34,399 (closed mask, +5.5 %); more than 2 px outside: 75,346 and 75,478. Under the 10 % line. The brighter part, more than 30 levels off ground: 1,027 against 630 (outline), 1,047 against 646 (closed), in 135 places, the largest 63 px against 56 ([2902, 4443, 2947, 4605], fletching's left edge), 61 against 49 ([2958, 4077, 3044, 4305]), 57 against 30 ([2585, 3831, 2610, 3975], bowstring's left edge); none of the 14 largest farther than 6.0 px from the edge (MEASURED, BD197/extra/far30.py). Largest rim places: [1726, 2047, 2254, 3969] 2,718 px, [1581, 2155, 2101, 3983] 2,632, [1513, 2140, 1988, 3764] 2,343 (the strings). Arrow shaft [2990, 2000, 3130, 3500], 1,500 rows: left side median 1 px of weapon colour outside the edge, 90th 2, largest 6; right side median 1, 90th 4, largest 7, 317 rows over 2 px (BD197/extra/rim.py). NAMED under the 1:40 AM ruling. Note the over-30 part is 63 % above the approved enlarged (1,027 against 630); the main count is 5.4 % above.
  3. Arrow head, left edge, [2916, 1279, 3067, 1837]: the black outline line of the head is in the approved; the hi-res draws it blacker and sharper. 172 px darker than anything near in the approved by more than 24 (speck count above); in [2848, 1521, 3044, 1831] the 4 px band inside the edge has 253 px darker than 30 against 155 approved enlarged. Not doubled, no pale line outside it (extra/zoom_headleft.jpg, tile r2_c6). At 100 % it reads as the same dark outline, a little stronger. By eye: not a fault. NAMED (overshoot, f).
  4. Bowstring (twisted cord) [2590, 1215, 2640, 4400]: at 300 % the cord's two edges show a fine dotted line, pale and dark px in turn (extra/zoom_rope.jpg, zoom_ropeleft.jpg); the approved enlarged has a soft brown edge. Row 1400, x 2626 to 2631: hi-res brightness 94, 90, 60, 156, 122, 115 against approved enlarged 72, 89, 113, 125, 122, 117; mask 94, 157, 87, 35, 69, 50 (so on the cord's own soft edge, not on bare ground). In [2516, 1195, 2712, 1505], ground side, brighter than anything near in the approved by more than 24: 30 px on about 1,050 px of edge; in [2499, 3745, 2695, 4055]: 0. At 100 % (tiles r2_c5, r3_c5, r4_c5, r5_c5, r6_c5) the cord reads crisper, no dotted line seen. By eye: not a fault at 100 %. NAMED; it is the same kind of overshoot as the tip, on the weapon's own edge.
  5. Harp strings: the dotted white edge on each string's right side and the orange glow are in the approved, same beads (extra/zoom_string1.jpg, zoom_string2.jpg). The two thin left strings show their wound texture more strongly (tile r4_c3); in the approved too. From the approved.
  6. Top scroll, right edge [2557, 445, 2753, 755]: pale lilac rim, the same in both; largest difference -22 and +30, 1 px over 24 (extra/zoom_scrolledge.jpg).
  7. Grip, left edge [825, 3460, 1021, 3770]: a thin pale line on the leather's edge; in the approved the same, largest difference -9 and +8, 0 px over 24 (MEASURED; extra/zoom_gripleft.jpg).
  8. Arrow shaft, right edge, x about 3105, y 2090 to 3000: a thin grey line 1 px outside the dark edge, with a small notch at about [3115, 2580, 3120, 2625]; the same in both (tiles r3_c6, r4_c6; extra/zoom_shaftedge.jpg). From the approved.
  9. No ground biting into the weapon seen. Exact ground more than 3 px inside the half-cover edge: 25 px (outline mask), 25 px (closed mask), no place of 5 px or more (MEASURED).

c. In one picture and not the other: nothing but the pale dots of the FAULT. Bow limbs with gold scrolls, the two brass bands, leather grip with stitch line, 7 harp strings with their pegs, twisted bowstring with leather ends and hooks, arrow with head, steel and brass bands, shaft, fletching and nock: same parts, same count and shape, pair by pair, in all 35 pairs. By eye.
  - The mended spot on the arrow head (hi-res about [3165, 1750, 3209, 1817], not looked at closer by the maker): same in both, the small beads on the head's right edge are in the approved (extra/zoom_mended.jpg). By eye.

d. Marks that now read as real writing, rune or emblem: none. The scrolls read as the same scrolls in both.

e. Noise, banding, blocky patches, soft patches:
  - Enlarged-only areas of 40x40 frame px or more: none (maker's notes; look.py lists 0).
  - The wood of the lower limb [1300, 4400, 2600, 5500] is soft (blurred figure) in both panes: from the approved, not a patch made softer by the hi-res step (tiles r6_c3, r6_c4, r6_c5). By eye.
  - No banding, no blocks, no noise patch seen in the wood, the gold, the leather, the steel or the ground.

f. Overshoot: reads as a fault at 100 % only at the lower tip (the FAULT). Elsewhere it does not.
  - MEASURED over 1,415,797 weapon px, against the approved 3x3 range: brighter by more than 12: 0.43 %, darker: 0.32 %; by more than 24: 0.054 % and 0.022 %; largest +65 and -59. The approved plainly enlarged, same test: 0.01 %, 0.01 %, 0, 0, +24 and -22. In the 3 px band inside the outline (212,514 px): darker by more than 12: 1.6 %, by more than 24: 0.11 %; brighter by more than 12: 1.3 %, by more than 24: 0.24 %.
  - Densest places over 24: [2590, 1215, 2638, 1493] 170 px, bowstring's upper part (extra/zoom_rope.jpg at 300 %): b.4; [2917, 4435, 3045, 4635] 150 px, fletching (extra/zoom_fletch.jpg at 300 %): crisper barbs, no halo, no line outside the edge; [2595, 4099, 2637, 4362] 114 px, bowstring (100 % only: tile r5_c5, mask/spot_2; the nearest 300 % zoom is zoom_ropeleft, y 3745 to 4055): as b.4; [2593, 967, 2668, 1198] 108 px, bowstring's upper leather end (100 % only, tile r1_c5): nothing seen; [2360, 1282, 2453, 1601] 86 px, top of a harp string (extra/zoom_string1.jpg): b.5.

## Step 3, masks

Overview (mask/overview.jpg): both masks cover the whole weapon; bow and arrow are two pieces, as in the picture. 100 % at the thin parts (spots 1 to 4: harp strings, arrow head, bowstring, lower tip, fletching): each harp string and the bowstring lie inside both masks from end to end; the glow round the strings lies outside.

Closed ground regions (MEASURED):

| | all | 25 px or more | 400 px or more |
|---|---|---|---|
| picture, exact ground | 360 | 9 | 9 |
| outline mask, below half cover | 1,335 | 24 | 9 |
| outline mask, at 0 | 184 | 9 | 9 |
| closed mask, below half cover | 646 | 14 | 9 |
| closed mask, at 0 | 160 | 10 | 9 |

Where they differ:
- The 9 big holes are the same 9 in the picture and both masks: the space between bow and bowstring, the opening in the bow's frame left of the strings, and the 7 spaces between and beside the harp strings (boxes of the closed mask's regions at 0, largest [1661, 912, 2623, 5509], MEASURED).
- The "10 against 9" of the closed mask: [3083, 1301, 3088, 1308] 29 px at the arrow head's tip, right side; a notch of exact ground that the closed mask shuts off from the outside by a bridge one pixel wide (row 1304, x 3083 to 3093: closed mask 2, 0, 0, 0, 0, 57, 163, 46, 38, 82, 10; outline mask 1, 0, 0, 0, 0, 1, 1, 1, 4, 91, 13). Open to the ground in the outline mask.
- Every picture hole of 25 px or more is open in both masks: 0 not open, 0 not open.
- Mask holes of 25 px or more where the picture is not exact ground: outline 15, closed 4. All thin slits 1 to 12 px wide just inside an edge; largest outline 71 px [3193, 1578, 3200, 1609] (arrow head's right edge), 48 px [2627, 3874, 2629, 3901] (bowstring's right edge), 46 px [2429, 6134, 2470, 6136] (lower tip's under edge, 41 px long); closed 90 px [3080, 1294, 3089, 1309], 52 px [3104, 2623, 3105, 2675]. None reaches 100 px in length.
- Loose pieces at half cover: outline 562 (561 islands: 456 of 1 to 4 px, 97 of 5 to 24, 8 of 25 or more), closed 263 (262 islands: 225, 35, 2). The largest island is the arrow, a real separate part (485,930 px outline, 490,030 px closed). On bare ground: 0 and 0.
- Strips longer than 100 px, outline mask, both on the arrow shaft's right edge: [3105, 2094, 3107, 2467] 707 px, 373 px long, and [3105, 2583, 3108, 2839] 412 px, 256 px long (closed mask: [3105, 2928, 3106, 2992] 64 px). They are the thin grey line of b.8, cut from the shaft by a dip in the mask: row 2300, x 3102 to 3109, outline mask 255, 118, 1, 176, 219, 88, 14, 1 (closed 255, 232, 180, 214, 179, 100, 16, 1). The dip is in the approved alpha itself: frame rows 1260, 1300, 1380, 1440, 1640, 1700, columns 1861 to 1865: 255, 50, 193, 84, 7; 255, 46, 205, 93, 5; 255, 31, 196, 100, 6; 255, 18, 171, 105, 7; 255, 62, 198, 104, 8; 255, 16, 101, 56, 8 (MEASURED; extra/mz_shaftstrip.jpg). NAMED, the approved alpha's own (lead agreed 2:10 AM). The closed mask holds there.
- Arrow head, right side near the tip, [3060, 1280, 3200, 1620]: the outline mask's edge is ragged and cut into the head's dark right face; the small pale beads of the head's right edge lie partly outside it (extra/mz_headnotch.jpg, mask/spot_2). The face is within about 10 levels of the ground there. It is the approved alpha's own: frame row 778, columns 1846 to 1852: 255, 211, 0, 0, 56, 0, 16; row 782: 255, 255, 255, 139, 0, 0, 0, 0, 0, 45 (MEASURED). In [3040, 1270, 3250, 1840]: picture more than 12 off ground below half cover: outline 1,236 px, closed 835, approved at its own size 425 px (x 25/9 = 1,181); more than 30 off ground: outline 305, closed 218, approved 79 (x 25/9 = 219); of the 305, 21 px are farther than 2 px from the edge and 6 farther than 4 px, farthest 6.0 px (approved: 11 farther than 1.2 frame px, farthest 3.6 frame px). NAMED, from the approved; read against the lead's test (b) the beads are a real part of the edge, but they are outside the approved alpha in the same way, so the hi-res step did not make it. For the lead to rule if wanted.
- Island of mask on bare ground at half cover: none. At mask value over 0: the two small islands of value 1 at the lower tip (THE FAULT).
- Half-cover edge against the picture's edge: off by more than 2 px where the rim of b.2 is (the strings' glow; shaft right side 317 of 1,500 rows) and at the arrow head's right side; the same in the approved.

## Step 4, numbers (MEASURED by look.py, numbers.json)

- Size 3600x6400, 5/3 of 2160x3840: yes. Both masks 3600x6400.
- Four corners: 110,110,112 each.
- Mask 0 but picture not 110,110,112: outline mask 0 px, closed mask 0 px. (At the lower tip the pale dots carry mask value 1, so this test does not see them.)
- Reduced (INTER_AREA) against approved over 1,415,797 weapon px: mean 0.121 (limit 0.30): pass; 99.9th 1.48 (limit 2.5): pass; largest 23.48 (limit 12): FAIL, 3 px over 12, all at the lower tip (hi-res [2567, 6092] 23.48, [2562, 6097] 18.96, [2547, 6107] 13.08). The maker says so in its notes (frame box [1524, 3651, 1545, 3669]).
- At 300 % at that place: something IS visible, the FAULT above.

## UNKNOWN

- Whether the same kind of pale dots sits on other weapons' hard one-pixel steps: not known from this file; the lead has asked hires_front_worker for a count over all fronts, and I run extra/speck4.py on each of my remaining weapons.
- The two densest overshoot places on the bowstring that I saw at 100 % only ([2595, 4099, 2637, 4362] and [2593, 967, 2668, 1198]) were not zoomed to 300 %.
- Whether the mend changes anything else in the picture: to be looked at when the new out/ is made (a dated line will be added below).

## Added 02:58 AM Mountain Time, December 4, 2026 (rulings by the lead, mail of 2:56 and 2:57 AM; nothing looked at again)

- The bowstring's right edge (dotted fringe, x 2627 to 2632, y 1246 to 1794, 43 px) and the arrow head's left outline (darker, 172 px, [2916, 1279, 3067, 1837]): NAMED by the lead, as written above.
- The ragged mask at the arrow head's right edge near the tip [3040, 1270, 3250, 1840]: the approved cut-out's own; NAMED under test (b) by the lead, not a fault of the hi-res step.
- The first mend (out/ written 2:28 AM) was taken back at 2:38 AM after the independent check failed it. MEASURED at 2:52 AM: the out/ picture and masks carry the file time 1:06 AM again, the files this look describes.
- STATED by the lead, to come: in the box [2243, 5901, 2669, 6147] the band within 3.5 px of the cut-out line is to be solved again from the plain enlargement, held inside the approved picture's own lowest and highest values within one frame pixel. Only that box changes. I look at that place again when the lead says the file is final and add a dated line here. The verdict above (FAULT) describes the file of 1:06 AM.
