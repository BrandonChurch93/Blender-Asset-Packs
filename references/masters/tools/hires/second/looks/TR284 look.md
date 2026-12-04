VERDICT: CLEAN, THINGS NAMED

TR284 Spring trap great maul, high-resolution front view, second look. Written 01:41 AM MT, Dec 4, 2026, by trickster_b_worker. Nothing in mw/hires/TR284/out/ or mw/hires/tools/ was changed.

## Tiles

- 22 tiles at 100 % (grid 4 x 7, pane 590 x 930 hi-res px; 6 tiles of bare ground left out, MEASURED: no weapon pixel in them). Looked at: 22 of 22. None reduced.
- Also looked at: masks overview, 4 mask spot sheets (8 places at 100 %), 3 pairs at 300 % (extra/zoom_cap_edge.jpg, extra/zoom_grip_chain.jpg) and 5 mask views at 300 % (extra/mz_*.jpg).
- The maker lists no enlarged-only area for this weapon (0 in the tool's list), so there was none to look at.

## What was found

(a) Joins between sections: none seen, by eye, in any tile; looked along every yellow tick (section border) across the cap, the jaw, the shaft and the grip.

(b) Doubled edges, ghosting, halo, ground biting in, fringe: none that the approved picture does not have. Named:
- [1880, 4880, 1895, 5180] pale lilac rim along the right edge of the purple grip, 2 to 4 px wide, by eye. It is in the approved picture as well, same width and place (extra/zoom_grip_chain.jpg). Not made by the hi-res step.
- [2520, 1590, 2610, 1670] ragged, stepped edge on the dark diamond of the right cap flap, by eye. Same steps in the approved picture enlarged (extra/zoom_cap_edge.jpg). See the mask note below.

(c) Added, lost, moved, changed: nothing, by eye, in 22 tiles. Bells, both jester masks, both moons on chains, the three small moons on the grip, the knife behind the cap, teeth, tongue and the chain round the grip all read the same.

(d) Marks reading as writing, runes or emblems: none new. The crown's scrollwork and the knife's scroll read the same in both pictures.

(e) Noise, banding, blotches, soft patches: none seen, by eye. The velvet weave, the checker cloth weave and the grain on the gold bell are a little crisper; same pattern as approved.

(f) Overshoot: does not read as a fault at 100 %, by eye. MEASURED: over 12 levels brighter 0.24 % of weapon pixels, darker 0.11 %; over 24 brighter 0.027 %, darker 0.004 %; largest +67 / -44 (approved plainly enlarged: 0.01 % / 0.00 %, largest +36 / -25). Densest places over 24: [1747, 5152, 1887, 5255], [1844, 4797, 1948, 4880], [1730, 4862, 1841, 4943], [1680, 5027, 1818, 5075] (the glints on the dark chain round the grip) and [2115, 1630, 2165, 1681]. Looked at them at 100 % and one at 300 %: the glints are sharper, with no bright or dark line beside them.

## Masks (step 3)

- Holes: every closed ground region of the picture is open in both masks (picture holes not open: 0 and 0), MEASURED.
- Islands on bare ground: none in either mask, MEASURED.
- Closed ground regions inside the weapon, MEASURED: picture (exact ground) 180, of which 18 of 25 px or more and 15 of 400 px or more. Outline mask at value 0: 125 (18 / 15); below half cover: 1,274 (29 / 17). Closed mask at 0: 115 (19 / 15); below half cover: 518 (20 / 17). The 15 large holes agree in all three; the difference is in the small ones along the soft edge.
- Small holes and specks at half cover (expected for a soft 8-bit mask, lead's ruling 1:40 AM MT; counted, not a fault): outline mask 779 specks (703 of 1 to 4 px, 70 of 5 to 24, 6 of 25 or more, largest 117 px); closed mask 271 specks (248 / 23 / 0, largest 18 px). None on bare ground more than 3 px from the weapon.
- Strips or slits of 100 px or longer: none in either mask, MEASURED (tools/alpha_check.py). Two shorter ones were checked against the approved alpha (mw/TR284/final_alpha.png) and are in it, so the hi-res step did not make them:
  - [1675, 3109, 1677, 3177] strip of 117 px on the shaft's left edge. Hi-res row 3143 reads 34, 95, 164, 154, 125, 249; approved alpha row 1886 reads 13, 71, 160, 155, 255: the same shelf at the edge.
  - [1884, 4888, 1887, 4981] slit of 158 px on the grip's right edge (the pale rim named under b). Hi-res row 4900 reads 207, 57, 82, 177, 44; approved alpha row 2940 reads 229, 69, 130, 15: the same dip. The closed mask closes it.
- Mask edge off the picture's edge by more than 2 px, named:
  - [2520, 1590, 2610, 1670] right cap flap. The picture's ragged dark edge lies outside the mask's half-cover edge: 502 pixels more than 12 levels off ground with the outline mask below half (495 for the closed mask), farthest 6.4 px from the mask edge, 90 of them more than 3 px away, MEASURED. The approved alpha is the same there (row 976 reads 138, 115, 80, 77, 103, 72, 65 across the same band, all near or under half cover), and the approved picture has the same rim. Named, not a fault, under the lead's ruling.
  - Crown points [1347, 336, 1445, 467], [2109, 336, 2190, 451], [1716, 385, 1832, 416]: soft glow of weapon colour more than 3 px outside the edge, 6,458 px in all against 6,742 in the approved enlarged (over 30 levels: 618 against 336). In both pictures; the hi-res one is a little stronger. Named.
- Holes of the outline mask where the picture is not exact ground (15 of 25 px or more): the three largest, [2418, 2352, 2448, 2417], [1883, 5185, 1913, 5232], [1103, 2355, 1123, 2400], are true holes (492, 164 and 162 exact ground pixels inside) with a soft rim of weapon colour round them; the approved alpha is open at each (456, 221, 228 frame px) and the approved picture has the same mean colour there. Not a fault.
- Exact ground more than 3 px inside the mask edge: 0, MEASURED.

## Numbers (step 4), all MEASURED

- Size 3600 x 6400 (5/3 of 2160 x 3840: true).
- Four corners: 110,110,112 each.
- Mask 0 but picture not 110,110,112: 0 (outline mask), 0 (closed mask).
- Reduced with cv2 INTER_AREA to 2160 x 3840 against approved, over 1,503,934 weapon pixels: worst channel mean 0.119 (limit 0.30: pass), 99.9th 0.92 (limit 2.5: pass), largest 8.08 (limit 12: pass). Pixels over 12: 0. Largest at hi-res (1647, 6090), then (1649, 6092), (1790, 4762), (1644, 6087).
- Outline band (3 px inside the edge, 123,575 px), hi-res against approved enlarged: darker by more than 12 in 0.9 % (0.0 %), brighter in 1.5 % (0.0 %); over 24: darker 0.03 %, brighter 0.12 %.

## UNKNOWN

- How the picture looks in the game engine or after any later compression: not looked at.
- The six bare-ground tiles were not opened; they hold no weapon pixel and no pixel off 110,110,112 was counted outside the mask.

Lead, December 4, 2026, 3:58 AM Mountain Time. On the closed mask only. Every line above about the closed mask was written on the earlier closed mask. After this look the mask closed for tracing was made again by another rule (the plain mask with pixels raised to 255 only where a closing at half cover shuts gaps of up to 2 px, nothing lowered; `closed.py`, sha256 67ee66b3...75fc), and that is the file in the folder now. It was tested by a worker who did not write the rule (`report_closed.md`: all 19 pass), and its numbers stand in this weapon's notes and measures.json. The lines on the closed mask in this look were not counted again one by one. The first line of this look stays as it is.
