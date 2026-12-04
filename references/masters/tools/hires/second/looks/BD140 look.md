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
