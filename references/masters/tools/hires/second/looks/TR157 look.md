VERDICT: CLEAN, THINGS NAMED

TR157 Mirror-shard daggers, high-resolution front view, second look. Written 01:44 AM MT, Dec 4, 2026, by trickster_b_worker. Nothing in mw/hires/TR157/out/ or mw/hires/tools/ was changed.

## Tiles

- 38 tiles at 100 % (grid 6 x 7, pane 590 x 930 hi-res px; 4 tiles of bare ground between the grips left out, MEASURED: no weapon pixel in them). Looked at: 38 of 38. None reduced. The tiles cover the picture's whole not-ground box [138, 404, 3459, 5989], MEASURED.
- Also looked at: masks overview, 4 mask spot sheets (8 places at 100 %), 3 pairs at 300 % (extra/zoom_bell_left.jpg, extra/zoom_bell_right.jpg, extra/zoom_worst.jpg), 1 mask view at 300 % (extra/mz_slit.jpg).
- The maker lists no enlarged-only area for this weapon ("None").

## What was found

(a) Joins between sections: none seen, by eye; looked along every yellow tick on both blades, both masks, guards and grips.

(b) Doubled edges, ghosting, halo, ground biting in, fringe: none that the approved picture does not have. Named:
- Both bells, lower edge, [702, 5880, 1070, 5989] and [2522, 5880, 2760, 5989]: the stair-stepped lower edge has a slightly darker rim in the hi-res picture, by eye at 300 %; the steps themselves, and the flat cut at the very bottom, are the same in the approved picture. This is where the tool's overshoot count is densest. Reads as a crisper edge, not as a halo.
- Pale lilac rim, 2 to 3 px, along both purple grips (for example [684, 4283, 1100, 5213]): in both pictures, same width, by eye.
- Soft orange fringe outside the left dagger's right frame edge [1366, 2151, 1449, 3368] and [1261, 1222, 1374, 2147]: in both pictures (MEASURED below).

(c) Added, lost, moved, changed: nothing, by eye, in 38 tiles. Cracks in both mirrors, both half masks, eyes, teeth, stars, scroll guards, grip bands and bells read the same.

(d) Marks reading as writing, runes or emblems: none. The scrolls on the guards read the same in both.

(e) Noise, banding, blotches, soft patches: none seen, by eye. Velvet weave of the grips and the speckle on the right dagger's frame are a little crisper; same pattern as approved.

(f) Overshoot: does not read as a fault at 100 %, by eye. MEASURED: over 12 levels brighter 0.03 %, darker 0.03 %; over 24 brighter 0.001 %, darker 0.004 %; largest +44 / -60 (approved plainly enlarged: 0.00 % / 0.00 %, largest +22 / -32). Densest places over 24: [750, 5903, 847, 5980], [2535, 5915, 2625, 5983], [951, 5914, 1063, 5985], [2681, 5978, 2720, 5993] (the bells' lower edge, named above), [570, 3677, 630, 3751].

## Masks (step 3)

- Holes: the picture has no closed ground region of 400 px or more inside the weapon (128 small ones, 2 of 25 px or more, 213 px in all); the 2 of 25 px or more are open in both masks (picture holes not open: 0 and 0), MEASURED.
- Islands on bare ground: none in either mask, MEASURED.
- Closed ground regions, MEASURED: picture 128 (2 of 25 px up, 0 of 400 up). Outline mask at 0: 84 (2 / 0); below half cover 531 (9 / 0). Closed mask at 0: 98 (0 / 0); below half cover 212 (3 / 0). They differ only in pinholes along the soft edge.
- Small holes and specks at half cover (expected for a soft mask; counted, not a fault): outline mask 362 pieces besides the first dagger, one of them the second dagger; the rest 306 of 1 to 4 px, 49 of 5 to 24, 6 of 25 or more (largest 80 px [3388, 3664, 3418, 3693], on the weapon's edge). Closed mask 191 (165 / 24 / 2, one of the 2 being the second dagger; largest other 29 px). None on bare ground more than 3 px from the weapon.
- Strips or slits of 100 px or longer (tools/alpha_check.py), MEASURED: one, in the outline mask only.
  - [3065, 2154, 3067, 2267] slit of 119 px, 2 px wide, along the right dagger's outer frame edge. Hi-res row 2210 reads 253, 61, 182, 255, 152, 1; the approved alpha (mw/TR157/final_alpha.png) row 1326 reads 255, 108, 235, 55, 8: the same dip, one closed region of 46 frame px (frame box [1839, 1292, 1840, 1338]). It is in the approved alpha; the hi-res step did not make it. The closed mask closes it (226, 255, 255, 151). Named, not a fault. Next to it [3064, 2297, 3065, 2385], 88 px, the same thing.
- Mask edge against the picture's edge: by eye in 8 places at 100 %, the half-cover edge sits on the picture's edge. MEASURED: weapon colour (more than 12 levels off ground) more than 3 px outside the edge: 11,126 px against 10,552 in the approved enlarged (over 30 levels: 285 against 208), nearly all in the orange fringe named under (b). The approved picture has the same rim: named, not a fault. Exact ground more than 3 px inside the edge: 1 px.

## Numbers (step 4), all MEASURED

- Size 3600 x 6400 (5/3 of 2160 x 3840: true).
- Four corners: 110,110,112 each.
- Mask 0 but picture not 110,110,112: 0 (outline mask), 0 (closed mask).
- Reduced with cv2 INTER_AREA to 2160 x 3840 against approved, over 2,580,445 weapon pixels: worst channel mean 0.117 (limit 0.30: pass), 99.9th 0.64 (limit 2.5: pass), largest 10.84 (limit 12: pass). Pixels over 12: 0. Largest at hi-res (672, 3442), then (672, 3444), (707, 3422), (674, 3442): the white edge of the crack in the left mirror; looked at 300 %, nothing visible but a crisper edge.
- Outline band (3 px inside the edge, 86,939 px), hi-res against approved enlarged: darker by more than 12 in 0.6 % (0.0 %), over 24 in 0.14 %; brighter by more than 12 in 0.5 % (0.0 %), over 24 in 0.01 %.

## UNKNOWN

- How the picture looks in the game engine or after later compression: not looked at.
- The 4 bare-ground tiles were not opened; no weapon pixel in them.

Lead, December 4, 2026, 3:58 AM Mountain Time. On the closed mask only. Every line above about the closed mask was written on the earlier closed mask. After this look the mask closed for tracing was made again by another rule (the plain mask with pixels raised to 255 only where a closing at half cover shuts gaps of up to 2 px, nothing lowered; `closed.py`, sha256 67ee66b3...75fc), and that is the file in the folder now. It was tested by a worker who did not write the rule (`report_closed.md`: all 19 pass), and its numbers stand in this weapon's notes and measures.json. The lines on the closed mask in this look were not counted again one by one. The first line of this look stays as it is.
