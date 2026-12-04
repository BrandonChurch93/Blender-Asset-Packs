VERDICT: CLEAN, THINGS NAMED

TR54 Masked sabre, high-resolution front view, second look. Written 01:55 AM MT, Dec 4, 2026, by trickster_b_worker. Nothing in mw/hires/TR54/out/ or mw/hires/tools/ was changed.

## Tiles

- 28 tiles at 100 % (grid 4 x 7, pane 590 x 930 hi-res px; none left out). Looked at: 28 of 28. None reduced. The tiles cover the picture's whole not-ground box [883, 251, 2715, 6152], MEASURED.
- Also looked at: masks overview, 4 mask spot sheets (8 places at 100 %), 6 pairs at 300 % (extra/zoom_blade_edge.jpg, zoom_ring.jpg, zoom_scratch.jpg, zoom_worst.jpg, zoom_teeth.jpg, zoom_bell_top.jpg), 2 mask views at 300 % (extra/mz_ring.jpg, extra/mz_edge_slit.jpg).
- The maker lists 1 enlarged-only area: hi-res [1157, 1230, 1289, 1305], the top of the second gold bell on the chain. Looked at in tile r2_c1 and at 300 %.

## What was found

(a) Joins between sections: none seen, by eye; looked along every yellow tick on the checker panel, the gold rail, the flame teeth, the blade, the bells, the jester mask, the grip and the pommel.

(b) Doubled edges, ghosting, halo, ground biting in, fringe: none that the approved picture does not have. Named:
- Blade's cutting edge, [2600, 1640, 2675, 2320]: a thin dark ragged rim lies outside the bright bevel. The approved picture has the same rim in the same places; in the hi-res it is darker and a little more ragged, by eye at 300 % (extra/zoom_blade_edge.jpg) and just visible at 100 % (tiles r2_c4, r3_c4). MEASURED in that box: pixels with every channel under 60: 139 hi-res, 84 approved enlarged; under 80: 646 against 566. The outline mask's edge is doubled along it (see Masks).
- Soft orange glow round every flame tooth between the gold rails (for example [2192, 2045, 2388, 2355]): in both pictures, same width, by eye at 300 % (extra/zoom_teeth.jpg). MEASURED under Masks.
- Lower edge of the pommel, [1789, 6080, 1985, 6152]: the cut-out's staircase is the same in both; a few near-black pixels at the notch (1887, 6092) are a little darker in the hi-res, by eye at 300 % (extra/zoom_worst.jpg). This is the place of the largest step 4 difference (9.44, inside the limit).

(c) Added, lost, moved, changed: nothing, by eye, in 28 tiles. All nine bells with their slots and rings, the checker diamonds and every scratch on them, the triangles on the gold rail, the notches on the blade, the jester mask's face, teeth, scrolls and three small bells, the wrapped grip and the pommel's two bells read the same.

(d) Marks reading as writing, runes or emblems: none. The triangles on the gold rail and the scrollwork read the same in both.

(e) Noise, banding, blotches, soft patches: none seen, by eye. Hammered gold of the bells, the grip's twill and the brushed blade are a little crisper; same pattern as approved.
- Enlarged-only bell top [1157, 1230, 1289, 1305]: by eye at 100 % and 300 % (extra/zoom_bell_top.jpg) it does not read softer than the rest of the bell or the bells beside it; no edge shows at the box. MEASURED (fine detail = picture minus a blur of sigma 2, RMS): inside the box 21.67 hi-res against 17.67 approved enlarged (gain 1.23); same bell below the box [1157, 1310, 1289, 1385] 20.05 against 15.43 (gain 1.30); next bell's top [1265, 1480, 1397, 1555] 22.94 against 18.07 (gain 1.27).

(f) Overshoot: the strongest of my weapons so far, and it does not read as a fault at 100 %, by eye. MEASURED: over 12 levels brighter 0.60 %, darker 0.23 %; over 24 brighter 0.096 %, darker 0.023 %; largest +90 / -71 (approved plainly enlarged: 0.01 % / 0.01 %, 0.000 % / 0.000 %, largest +31 / -22). Densest places over 24: [1611, 1138, 1786, 1675] 604 px and [1326, 988, 1690, 1459] 552 px (the white scratches across the checker panel), [1854, 1874, 1934, 2141] 186 px, [1319, 1421, 1432, 1621] 132 px, [1355, 3857, 1428, 4068] 129 px. At 300 % (extra/zoom_scratch.jpg) the scratches are the same lines as in the approved, whiter and thinner, with no bright or dark band running beside them on the cream or the black; at 100 % they read as crisp scratches (tiles r1_c2, r2_c2, r3_c3).

## Masks (step 3)

- Holes: the picture has 4 closed ground regions of 25 px or more, the openings of four bell rings: 151 px [1387, 1456, 1403, 1471], 186 px [1509, 1969, 1528, 1991], 195 px [1551, 2512, 1573, 2535], 256 px [1504, 3085, 1524, 3111]. All 4 are open in both masks (picture holes not open: 0 and 0), MEASURED; seen at 300 % in extra/mz_ring.jpg. The other ring openings are filled with gold or shadow in both pictures, by eye.
- Islands on bare ground: none in either mask, MEASURED.
- Closed ground regions, MEASURED: picture 249 (4 of 25 px up, 0 of 400 up, 1,084 px). Outline mask at 0: 158 (4 / 0); below half cover 1,675 (9 / 4; 7,511 px). Closed mask at 0: 146 (4 / 0); below half cover 656 (6 / 4; 3,976 px).
- The 4 regions of 400 px or more below half cover are those four ring openings, wider than the exact-ground part because the soft pale rim inside each ring is below half cover too: 767 px [1497, 3081, 1531, 3118], 656 px [1502, 1965, 1537, 1998], 647 px [1544, 2508, 1578, 2540], 501 px [1382, 1451, 1409, 1478] (29 to 33 % of each is exact ground in the picture). The approved alpha has all four (274, 238, 228 and 184 frame px; x 25/9 = 761, 661, 633, 511), MEASURED with tools/alpha_check.py.
- Small holes and specks at half cover (expected for a soft mask; counted, not a fault): outline mask 238 loose pieces (200 of 1 to 4 px, 35 of 5 to 24, 3 of 25 or more; largest 78 px [1832, 671, 1861, 675]); closed mask 142 (129 / 10 / 3; largest 70 px [1478, 3404, 1487, 3421]). All touch weapon pixels; none on bare ground. Pieces over 0: 2 in each mask (the weapon and one 7 px speck [1486, 3378, 1489, 3381] on weapon pixels).
- Strips or slits of 100 px or longer (tools/alpha_check.py), MEASURED: none in either mask.
- Doubled outline-mask edge on the blade's cutting edge, [2632, 2098, 2640, 2180] (147 px below half cover, 82 px long, under the 100 px mark; picture is not ground there): hi-res row 2139 reads 255, 1, 83, 255, 141, 1; closed mask 255, 213, 255, 255, 110, 1 (closed); approved alpha row 1283 reads 255, 23, 220, 40, 11, the same dip, and has a loose strip of 38 frame px there (frame box [1581, 1265, 1584, 1300]). In the approved alpha itself, so NAMED under the 1:40 AM ruling. Seen in extra/mz_edge_slit.jpg.
- Mask edge against the picture's edge: by eye in 8 places at 100 %, the half-cover edge sits on the picture's edge; on the flame teeth it sits on the bright body and the soft glow lies outside it. MEASURED: weapon colour (more than 12 levels off ground) more than 3 px outside the edge: 15,626 px against 14,813 in the approved enlarged (over 30 levels: 1,057 against 592); closed mask 15,683 against 14,855 (1,052 against 602). Largest places are all the glow round the flame teeth: [2219, 2053, 2354, 2347] 1,028 px, [2053, 1638, 2240, 1915] 946 px, [2087, 1946, 2227, 2130] 649 px. The approved has the same glow there (zoom_teeth.jpg); NAMED under the 1:40 AM ruling. Exact ground more than 3 px inside the edge: 0.

## Numbers (step 4), all MEASURED

- Size 3600 x 6400 (5/3 of 2160 x 3840: true).
- Four corners: 110,110,112 each.
- Mask 0 but picture not 110,110,112: 0 (outline mask), 0 (closed mask).
- Reduced with cv2 INTER_AREA to 2160 x 3840 against approved, over 1,902,282 weapon pixels: worst channel mean 0.122 (limit 0.30: pass), 99.9th 0.84 (limit 2.5: pass), largest 9.44 (limit 12: pass). Pixels over 12: 0. Largest at hi-res (1887, 6094), then (1889, 6092) 9.24, (1887, 6090) 7.16, (1454, 2667) 6.52.
- Outline band (3 px inside the edge, 128,280 px), hi-res against approved enlarged: darker by more than 12 in 0.6 % (0.0 %), over 24 in 0.03 %; brighter by more than 12 in 1.7 % (0.0 %), over 24 in 0.31 %.

## UNKNOWN

- Whether the stronger overshoot on the checker panel's scratches (largest +90) is wanted: taste, not judged; no defect seen there.
- How the picture looks in the game engine or after later compression: not looked at.

Lead, December 4, 2026, 3:58 AM Mountain Time. On the closed mask only. Every line above about the closed mask was written on the earlier closed mask. After this look the mask closed for tracing was made again by another rule (the plain mask with pixels raised to 255 only where a closing at half cover shuts gaps of up to 2 px, nothing lowered; `closed.py`, sha256 67ee66b3...75fc), and that is the file in the folder now. It was tested by a worker who did not write the rule (`report_closed.md`: all 19 pass), and its numbers stand in this weapon's notes and measures.json. The lines on the closed mask in this look were not counted again one by one. The first line of this look stays as it is.
