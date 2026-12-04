VERDICT: CLEAN, THINGS NAMED

Until the mask strip was mended this read: "The fault is in both masks only (one strip made by the hi-res step, Masks item 1)." That strip is mended (see the dated section at the end). The picture itself is clean, things named. The front is not approved; the second mark of the shaft band is the open question with Brandon.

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

## After the mask mend, looked at again 3:33 AM MT, Dec 4, 2026, by trickster_a_worker

First line was FAULT until the mask strip was mended; it is CLEAN, THINGS NAMED from this look on, because the one fault (Masks item 1) is gone and nothing new is wrong there. The Masks section above is left as it was written at 2:26 AM: its item 1 and every closed-mask number in it speak of the masks as they were then (kept in mw/hires/second/mendcheck/before/BD195A/). Read only; nothing in any out/ folder or in mw/hires/tools/ was changed; no picture calls. Crops, scripts and numbers: mw/hires/second/BD195A/relook/. The masks of A and B are the same files and the seven strip and slit crops are byte for byte the same in both relook folders (MEASURED, md5), so this section reads the same in BD195B/look.md.

Counted with my own code (relook/count.py, edge.py, slits.py, whole.py), all MEASURED:
- Plain mask now against the before file: 181 pixels differ, 0 outside the box [2084, 3415, 2096, 3592]; 178 raised (from 85 to 127, to 128 to 148), 3 lowered: [2089, 3580] 128 to 127, [2089, 3581] 128 to 127, [2089, 3583] 129 to 127. The changed pixels lie in x 2089 to 2092, y 3415 to 3591. As the maker's record says.
- Closed mask lower than the plain mask: 0 pixels. Higher: 19,559 pixels, every one of them 255.
- A's and B's masks the same files (sha256): plain yes, closed yes. The pictures are the same files as before the mend: yes, both.

1. The mended strip (relook/strip_500_upper.png, strip_500_lower.png and the same two at half cover, _half.png; 500 %; picture | plain mask before | plain mask now | closed mask now):
- The fault is gone. Before: a white line 1 px wide at x 2089 beside the chime, cut off from the body by a dark line 1 px wide at x 2090 (by eye). Now the body runs out to x 2089 in one piece, in the plain and in the closed mask (by eye). MEASURED: rows 3423 to 3583 that cross half cover more than once: before 160 of 161, plain now 0, closed now 0; pieces at half cover cut off from the body in x 2070 to 2110, y 3380 to 3640: before 5 (one of 160 px), plain now 3 (2 px each, above the box, rows 3382 to 3400, as before), closed now 0.
- Nothing new there, by eye. The 3 lowered pixels trim the lower end of the old line by 1 px; the closed mask sets two of them (rows 3580, 3581) and [2089, 3422] to 255.
- The mask follows the picture's edge as it did. MEASURED, rows 3423 to 3583: half-cover edge at x 2089 to 2090 (mean 2089.02; before 2089.01, the outer edge of the old line), the picture's first pixel more than 12 levels off the ground at x 2086 to 2087 (mean 2086.11): the mask edge sits 2.9 px inside it, before and now. In the 60 rows above the box it sits 3.6 px inside, in the 60 rows below 3.2 px. By eye the edge is on the dark edge line, the pale rim outside it, as in the rest of the chime.
- Left as it was, outside the box, plain mask only, NAMED (the soft mask's small holes, as in the Masks section): slits 1 px wide at x 2092 under the box (2, 9, 2 and 24 px in rows 3592 to 3640, where my window ends). The closed mask has none of them.
- The shared second/tools/alpha_check.py through BD195A/strips.py, run again (relook/strips_now_A.txt): plain mask 6 strips of 100 px or longer (7 before; item 1 is not among them) and 3 slits (the same three); closed mask 0 strips and 0 slits (2 strips before).

2. The three slits over 200 px that the closed mask shuts (relook/slit_1.png, slit_2.png, slit_3.png; 400 %, 300 %, 400 %; picture | plain now | closed now | picture with the raised pixels in magenta):
- [1818, 422, 1840, 591], [1140, 572, 1254, 725], [1292, 778, 1373, 891]: each is a dark line 1 to 2 px wide in the plain mask along the edge of a ray, just inside its dark edge line. The picture has blue-grey ray there and no opening (by eye). Nothing that is an opening in the picture is filled.
- MEASURED: slit pixels 295, 391, 221; left under half cover in the closed mask 12, 9, 0; pixels of exact ground in the slits 0, 0, 0; picture median there 17, 13, 24 levels off the ground; raised pixels in the boxes 283, 385, 235, none on exact ground. In slit 3 a few raised pixels stand 1 px out of the edge as single steps (by eye); none is on exact ground.
- Whole mask, MEASURED: the picture's openings of 25 px or more (exact ground, 11 of them, 406,870 px): 0 pixels raised by the closing, 0 at half cover in the closed mask. The closed mask has 25 places under half cover cut off from the ground, 10 of them over 200 px.

NAMED, not faults of the look:
- The closed mask sets 4 pixels of exact ground to 255 where the plain mask is 0: [1827, 6062], [1827, 6063], [1787, 6127], [1787, 6128], two specks of 2 px each in the pale rim at the staff's lower tip (relook/ground_raised_1.png, ground_raised_2.png, 800 %). Neither is an opening (by eye); the maker's measures.json states the 4.
- Both versions fail the lock's "largest": 12 pixels over 12 in this version (12 in A, 13 in B), largest 18.20, none at the cut-out line; small bright glints on dark metal inside the staff. STATED by the lead as MEASURED by the maker and by sweetheart_b_worker; not measured again in this look. My Numbers section above (2:26 AM) has the same largest and the same count for this version.

UNKNOWN: whether the build traces the plain or the closed mask, and at which level.

Lead, December 4, 2026, 3:59 AM Mountain Time. On the closed mask only. The Masks section of 2:26 AM speaks of the earlier closed mask, as the section "After the mask mend" says. After it the mask closed for tracing was made again by another rule (the plain mask with pixels raised to 255 only where a closing at half cover shuts gaps of up to 2 px, nothing lowered; `closed.py`, sha256 67ee66b3...75fc), and that is the file in the folder now. The section "After the mask mend" of 3:33 AM was written on the masks as they are now; the package checker (bardic_worker) counted the same on the files: 19,559 pixels raised, none lowered, the three slits 295, 391 and 221 px with 12, 9 and 0 px left under half cover. The first line of this look stays as it is.

Lead, December 4, 2026, 4:17 AM Mountain Time. On the mean only. This look gives 0.1421 as the mean difference of the reduced picture against the final picture; the weapon's notes, its measures.json and the README table give 0.1419. Both count the same differences. The table sums them in double precision and equals the exact count of the package checker (bardic_worker, second pass, finding D1), so the table's figure rules. MEASURED by the lead (`looks_means.json`): summed in single precision down one column, the same differences give 0.1421, the look's figure to the digit. So the look's figure is a single-precision sum. The verdict on the mean is the same either way (limit 0.30: pass). Nothing above this line is changed.
