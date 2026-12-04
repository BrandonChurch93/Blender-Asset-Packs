VERDICT: FAULT

The fault is in both masks only (one strip made by the hi-res step, Masks item 1). The picture itself is clean, things named. The front is not approved; the second mark of the shaft band is the open question with Brandon.

BD195 Eclipse staff, high-resolution front view, version A (shaft as picked), second look. Written 02:26 AM MT, Dec 4, 2026, by trickster_a_worker. Nothing in mw/hires/BD195A/out/, mw/hires/BD195B/out/, mw/hires/tools/ or mw/hires/second/tools/ was changed. No picture calls.
The left pane of every pair is the FINAL picture (not approved) enlarged by 5/3; the label on the pairs says "approved" because the shared tiler (second/tools/look.py, not edited) prints that word. BD195A/run_look.py wraps it and only gives it the two BD195 pictures.

## Tiles

- 32 tiles at 100 % (grid 6 x 7, pane 590 x 930 hi-res px; 10 tiles left out, MEASURED: no weapon pixel in them). Looked at: 32 of 32. None reduced.
- Also looked at: masks overview, 4 mask spot sheets (8 places at 100 %), the shaft band as one pair at 100 % (extra/pair_shaft.jpg), 7 pairs at 300 % (extra/zoom_m1.jpg to zoom_m4.jpg, zoom_worst1.jpg, zoom_chased.jpg, zoom_tip.jpg), 2 mask views at 300 % (extra/mz_strip_l.jpg, mz_strip_r.jpg).
- The maker lists 11 enlarged-only areas (hi-res boxes in numbers.json). Looked at in the tiles that hold them and measured, see (e).

## What was found

(a) Joins between sections: none seen, by eye; looked along the yellow ticks of every tile.

(b) Doubled edges, ghosting, halo, ground biting in, fringe: none that the final picture does not have, by eye. Named:
- Pale rim 2 to 3 px wide round the blued and the brass chimes (about [900, 2980, 2760, 3810]): in both pictures, same width, by eye. The masks' doubled edges sit on it (Masks).
- Foot spike tip [1702, 5975, 1898, 6285] at 300 % (extra/zoom_tip.jpg): the same pale line round the edge in both; the last few px of the tip are a little more stepped in the hi-res. Not visible at 100 %, by eye.

(c) Added, lost, moved, changed: nothing, by eye, in 32 tiles. Rays, disc, chased lines and bead lines, the glowing crescent, the arm with its scroll panels, hooks, rings and chimes, cord wrap, collars, shaft band, foot spike and its two rivet rings read the same.

(d) Marks reading as writing, runes or emblems: nothing that the final picture does not show the same. What the high-resolution picture shows:
- Shaft band, four marks, in [1730, 3698, 1867, 4492] (extra/pair_shaft.jpg at 100 %, zoom_m1.jpg to zoom_m4.jpg at 300 %, by eye): the same four shapes as in the final picture. The pale lines are a little finer; the inlay is a double line in both. Nothing added, nothing lost, none changed in shape.
  Mark 2, about [1753, 3925, 1845, 4072]: a diamond standing on its corner whose two lower sides run on past their crossing into two straight legs; the right leg's foot is cut slanted. The same shape as in the final picture, neither more nor less plain. It is the shape that mw/BD195/notes.md line 12 names (othala). The picture shows nothing more of it.
  Marks 1, 3 and 4 (about [1765, 3723, 1840, 3858], an upright with two raised arms; [1785, 4130, 1805, 4265], a short upright bar with small openings; [1760, 4327, 1835, 4465], an angular hook) read the same in both pictures. Named in mw/BD195/notes.md line 12 already.
- Chased shapes on the dark disc, in [1492, 2110, 1688, 2420] (extra/zoom_chased.jpg at 300 %, by eye): small rings, a spiral, a leaf and a hook open to the left, about 20 to 40 px each; at 100 % the row can look like "o n o C". The same in both pictures; no word, no letter standing alone.
- Foot spike, left brass rivet ring, about [1700, 5693, 1752, 5740] (tile r7_c3, by eye): the ring has a short tail to the lower right and reads as a capital Q, the same in both pictures. The right ring has no tail. Named by the lead already.

(e) Noise, banding, blotches, soft patches: none seen, by eye. The 11 enlarged-only areas do not read softer than what is round them at 100 %, by eye. MEASURED (fine detail = largest channel of the picture minus a blur of sigma 2, RMS over mask 250 or more; inside the box over a ring of 60 px round it): hi-res 1.06 to 2.41, the final picture enlarged 1.03 to 2.37 for the same boxes; the largest fall of that ratio in any box is 0.015. No box is softer against its surroundings than the final picture has it.

(f) Overshoot: does not read as a fault at 100 %, by eye. At 300 % a thin dark line round the pale inlays of the shaft band and round the chased lines of the disc is stronger than in the final picture. Numbers below.

The "largest" place at 300 % (extra/zoom_worst1.jpg, box [1199, 1850, 1395, 2160]), by eye: small near-white dots of a chased bead figure on the dark disc, smaller and brighter in the hi-res; same dots in the same places. Nothing else visible. This agrees with the maker's account in mw/hires/tools/README.md.

## Masks (step 3)

Both masks of A and B are the same files byte for byte (MEASURED, md5), so this section is the same in BD195A/look.md and BD195B/look.md.
Looked at: whole weapon reduced with both edges drawn (mask/overview.jpg), 8 places at 100 % (mask/spot_1.jpg to spot_4.jpg), 2 places at 300 % (BD195A/extra/mz_strip_l.jpg, mz_strip_r.jpg).

- Holes: every hole that shows ground in the picture is open in both masks, by eye and MEASURED: picture holes of 25 px or more not open: 0 (outline mask), 0 (closed mask). The gaps between the rays, between the chimes and inside the hanger rings are open.
- Islands on bare ground: 0 in either mask, MEASURED.
- Closed ground regions, MEASURED: picture 264 (11 of 25 px up, 10 of 400 up, 407,191 px). Outline mask at 0: 167 (11 / 10; 406,908 px); below half cover 1,719 (50 / 10; 456,524 px). Closed mask at 0: 157 (11 / 10; 406,942 px); below half cover 362 (22 / 10; 449,878 px). The count of 400 px or more is 10 in all. The difference in the small ones is the soft mask's small holes along the edges.
- Loose pieces at half cover, MEASURED: outline mask 909 (839 of 1 to 4 px, 56 of 5 to 24, 14 of 25 or more; largest 1,021 px); closed mask 273 (221 / 41 / 11; largest 161 px). None on bare ground. Pieces over 0: 13 and 8.
- Outline mask holes of 25 px or more where the picture is not ground: 40; closed mask: 12 (largest 93 px [2510, 3034, 2512, 3126]).
- FAULT (mask). Strips and slits of 100 px or longer (the shared tools/alpha_check.py, run through BD195A/strips.py because its file-name patterns do not match the BD195 names), MEASURED. Closed mask: 2 strips, 0 slits. Outline mask: 7 strips, 3 slits. Every one is a doubled edge: going in from the ground the mask rises, dips, and rises again. Along the chimes the picture has a dark edge line with a pale rim 2 to 3 px wide outside it (the final picture has both too, by eye). Row counts below are: rows across that edge with a dip of 10 levels or more, and rows where the outer ridge is at half cover or more with the dip below half cover ("strip").
  1. [2089, 3423, 2090, 3584], left side of a brass chime, 161 px long, 1 px wide, in BOTH masks (outline 160 px, closed 161 px). Hi-res row 3503 from x 2083: 0, 1, 24, 40, 55, 108, 138, 109, 215, 255 (closed mask 0, 1, 24, 40, 55, 110, 141, 109, 214, 255). Outline mask: dip in 159 of 161 rows, strip in 158; closed mask 159 and 159. Final alpha (mw/BD195/final_alpha.png, frame rows 2053 to 2150): no dip in any of 97 rows (row 2102 from x 1250: 0, 31, 63, 127, 150, 255). So this one is not in the final alpha: the hi-res step made it. The dip is 1 px wide, median 112 to 113 against a ridge of 139 to 140, so a trace at half cover gets a sliver 161 px long beside the chime; a trace at 100 does not. Crops: FAULT_mask_strip_100.jpg (upper pair, box [1770, 3220, 2360, 3680]) and FAULT_mask_strip_300.jpg (box [1991, 3345, 2187, 3655]).
  2. [2286, 3671, 2288, 3803], right side of a brass chime, in both masks (outline 102 px [2287, 3697, 2288, 3799], closed 135 px). Hi-res row 3737 from x 2280: 255, 255, 255, 255, 197, 85, 105, 165, 7, 0 (closed 255, 255, 255, 253, 198, 119, 129, 158, 7, 0). The final alpha has the same dip in 75 of 81 rows, ridge median 110, at half cover in 0 rows (row 2242 from x 1368: 255, 255, 221, 92, 122, 0); hi-res ridge median 146 (outline), 143 (closed), strip in 128 and 132 of 132 rows. The doubled edge is the final alpha's; the hi-res step lifts its ridge over half cover (the case judged NAMED in SW190/look.md).
  3. Outline mask only, in the final alpha at half cover too: [2513, 3004, 2515, 3594] 1,021 px, 590 long (alpha: strip in 322 of 347 rows; closed mask in 243 of 580); [2167, 3260, 2169, 3589] 378 px (alpha 144 of 198; closed 214 of 329); [2281, 3034, 2285, 3151] 337 px (alpha 62 of 71; closed 19 of 117); [2642, 2759, 2644, 3040] 333 px (alpha 74 of 170, dip in 121; closed 187 of 281).
  4. Outline mask only, the alpha's ridge mostly under half cover: [2404, 3526, 2405, 3693] 167 px (alpha: dip in 102 of 102 rows, ridge median 116, strip in 20; outline mask ridge median 154, strip in 167 of 167; closed mask 41 of 167).
  5. Outline mask slits, 3, all on the edges of rays, where the picture is blue-grey close to the ground colour: 391 px [1140, 572, 1254, 725] (picture median 101, 103, 117; the alpha has a slit there 40 frame px long), 295 px [1818, 422, 1840, 591] (110, 112, 128; alpha 48 frame px long), 221 px [1292, 778, 1373, 891] (99, 100, 118; alpha 6 frame px long as one piece, the same dip in its row 500: 181, 54, 236, 144, 67). The closed mask closes all three (lowest value 142 to 176).
  Judged: item 1 a FAULT of both masks under the 1:40 AM ruling as SW190, TR251 and TR54 look.md apply it (I have not read the ruling's own words); items 2 to 5 NAMED. The picture is not touched by any of them.
- Mask edge against the picture's edge: by eye in 8 places at 100 %, the half-cover edge sits on the picture's dark edge line; the pale rim lies outside it. MEASURED: weapon colour (more than 12 levels off ground) more than 3 px outside the edge: outline mask 7,281 px against 10,205 in the final picture enlarged (over 30 levels: 660 against 276); closed mask 6,974 against 9,167 (692 against 289). Largest places are sides of the brass chimes: [2281, 3195, 2291, 3526] 634 px, [2320, 3154, 2329, 3534] 369 px. Exact ground more than 3 px inside the edge: 3 px.

## Numbers (step 4), all MEASURED

- Size 3600 x 6400 (5/3 of 2160 x 3840: true). Both masks 3600 x 6400.
- Four corners: 110,110,112 each.
- Mask 0 but picture not 110,110,112: 0 (outline mask), 0 (closed mask). Mask over 0 where the picture is exact ground: 3,081 and 2,357 px (the soft edge).
- Reduced with cv2 INTER_AREA to 2160 x 3840 against the final picture, over 1,800,082 weapon pixels: worst channel mean 0.1421 (limit 0.30: pass), 99.9th 1.96 (limit 2.5: pass), largest 18.2 (limit 12: FAILS, as the maker states). Pixels over 12: 12. Largest places, hi-res: (1297, 2005) 18.2, (1217, 1624) 16.48, (1297, 2004) 16.32, (1167, 1694) 15.08, (1854, 5502) 13.96, (1297, 1992) 13.64, (1852, 5502) 13.32, (1299, 2005) 12.6.
- Ground pixels of the final picture where the reduced picture differs by more than 1 level: 4,977.
- Overshoot (share of 4,740,394 hi-res weapon pixels beyond the final picture's local 3x3 range): brighter by more than 12 levels 0.72 %, darker 0.458 %; by more than 24: 0.188 % and 0.053 %; largest +95 / -74. The final picture plainly enlarged, same test: 0.026 % / 0.022 % over 12, largest +41 / -35.
- Weapon box (not-ground pixels) [276, 251, 3325, 6147]; the tiles cover it.

## UNKNOWN

- The 1:40 AM ruling's own words: I took the rule from how SW190, TR251 and TR54 look.md apply it. The lead may rule Masks item 1 NAMED.
- Whether the build traces the masks at half cover: traced at 100 or lower, item 1 leaves nothing.
- Why the 11 areas stayed enlarged-only: UNKNOWN in the maker's notes too.
- A against B: outside the shaft box (hi-res x 1730 to 1867, y 3698 to 4492, both ends counted) 399 pixels differ, each by 1 level, MEASURED; the maker's 497 leaves the box's last column and row out, MEASURED (same pictures, two ways of counting).
