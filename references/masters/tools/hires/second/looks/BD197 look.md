VERDICT: CLEAN, THINGS NAMED

BD197 Cathedral bell flail, front view 3600x6400, second look by sweetheart_a_worker (did not make it). Written 01:34 AM Mountain Time, December 4, 2026.
Tiles: 36 made by look.py (6 more skipped by it: no weapon in them). Looked at: 36 of 36 at 100 %, plus mask/overview.jpg, mask/spot_1 to spot_4 (8 places at 100 %), and 7 zooms at 300 % in extra/. No tile reduced, none skipped.

## What I found, by letter

a. Joins between sections: none seen. I looked along every yellow tick (section borders x 235, 265, 795, 950, 1160, 2440, 2630, 2665, 3190, 3345; y 1660, 2170, 2945, 3455, 4230, 4740). No step in an edge, no straight line, no change of sharpness, colour or brightness across any of them. By eye.

b. Doubled edges, ghosting, halo, ground biting in, fringe: nothing new in the hi-res. Three things are there and are the SAME in the approved picture:
  1. [2821, 2388, 3124, 3979] right-hand edge of the wooden handle: a soft dark brown-grey rim lies outside the mask's half-cover edge. Row y 3000: mask at half cover or more ends at x 2924; picture is more than 12 levels off the ground from x 2925 to x 2930 (6 px), colours 147,127,119 down to 96,77,71 and back to 129,121,115; mask there 1 to 73 of 255. Approved picture enlarged shows the same colours at the same pixels (within 7 levels). MEASURED (extra/probe.py, extra/rim.py). Over rows y 2400 to 3400 of the handle: right side, weapon colour outside the half-cover edge median 4 px, 90th 6 px, largest 9 px, 809 of 1000 rows over 2 px; left side median 0, largest 4, 11 rows over 2 px. MEASURED. Pictures: extra/mz_handle_edge.jpg (300 %, mask edges drawn), extra/zoom_handle_edge_pair.jpg (300 % pair). This answers step 3 "off by more than 2 hi-res px": YES here, by 4 to 6 px, on one side of the handle. It is not made by the hi-res step: whole weapon, picture more than 12 off ground and more than 3 px outside the edge: 24,518 px hi-res against 23,652 px for the approved plainly enlarged (MEASURED by look.py). Over 30 levels off ground: 1,803 against 928 (MEASURED by look.py): the rim is a little darker in the hi-res, the same width.
  2. [490, 1792, 526, 1885] between the rope and the left brass end cap, and [2729, 1719, 2783, 1748] between the ring and the right end cap: a hole of bare ground with a pale rim round it (row y 1840: exact ground x 498 to 508, pale 126,123,124 to 137,131,128 at x 512 to 514, mask 10 to 80 there). Same in the approved picture. look.py counts them as "mask open where picture is not ground" (1,790 px and 997 px, about a third of each is exact ground). MEASURED. Not a hi-res fault.
  3. [385, 3445, 404, 3602] gap between the tassel's knot and the first strand: shows pale grey (about 130,125,122, lighter than the ground), both masks full there; a speck of exact ground colour inside it, 17 px, [389, 3565, 397, 3578] (MEASURED by look.py for the closed mask). Same in the approved picture (extra/zoom_tassel.jpg). Not a hi-res fault.
  4. [3092, 5880, 3459, 5927] bottom edge of the brass end cap of the grip: the cut edge runs in steps with single dark and single light pixels on it, in both pictures; the hi-res shows the steps a little lighter at the corners. Tool's worst reduced-picture differences are here (10.04 at [3174, 5902], 8.56 at [3199, 5912], 8.2 at [3382, 5900], all under the limit of 12, MEASURED). At 100 % (tile r7_c6) the edge reads as slightly ragged in both panes alike. extra/zoom_cap_bottom.jpg, extra/mz_cap_bottom_mask.jpg. Comes from the approved cut-out.

c. In one picture and not the other: nothing. Chain links, straps and their scroll work, lion, bell with its two rows of notes, scroll band, clapper ball and every spike, rope, knot, tassel, handle, both rings, grip wrap and both caps are the same count and shape in every pair. By eye, 36 tiles.

d. Marks that now read as real writing or a real emblem: none new. The notes on the bell's staff are in both pictures and read the same.

e. Noise, banding, blotches, soft patches: none. I looked at each of the 13 enlarged-only areas (cyan brackets); none reads softer than what is round it at 100 %. By eye.

f. Overshoot (maker names BD197 among the worst): it does NOT read as a fault at 100 %. Where it is densest, the tassel and rope [198, 3118, 678, 4081] and [365, 2049, 504, 2756], the strands are darker in the gaps and lighter on the crowns than in the approved picture, same strands, same count, no bright or dark line beside an edge, no ringing. At 300 % (extra/zoom_tassel.jpg) the same: more contrast inside the weave, nothing outside it. By eye. Numbers below.

## Step 3, masks

- Every hole that shows ground in the picture is open in both masks: picture holes of 25 px or more not open in the mask: 0 (outline mask), 0 (closed mask). MEASURED by look.py.
- Islands of mask on bare ground: 0 (outline mask), 0 (closed mask), at half cover and at any cover. MEASURED by look.py. The outline mask has 1,330 small loose pieces at half cover (1,130 of 1 to 4 px, 179 of 5 to 24 px, 21 of 25 px or more, largest 90 px at [2584, 2443, 2594, 2502]); all lie on weapon-coloured pixels in the soft rim, most along the handle. The closed mask has 497 (448 of 1 to 4 px, 49 of 5 to 24 px, none of 25 px or more). MEASURED by look.py.
- Mask edge off the picture's edge by more than 2 px: yes, right-hand edge of the handle, see b.1. Elsewhere at 100 % (8 spots) the green edge sits on the picture's edge.
- Closed ground regions, MEASURED by look.py:

| | all | 25 px or more | 400 px or more |
|---|---|---|---|
| picture, exact ground colour | 271 | 15 | 14 |
| outline mask, below half cover | 907 | 37 | 14 |
| outline mask, at 0 | 207 | 16 | 14 |
| closed mask, below half cover | 697 | 16 | 14 |
| closed mask, at 0 | 185 | 15 | 14 |

  Where they differ: the 14 large regions agree in all five rows. The outline mask below half cover has 22 more small regions (25 to 399 px) than the picture: they are thin slivers in the soft rim along the handle edge, e.g. [2643, 2788, 2660, 2876] 158 px and [2613, 2612, 2628, 2697] 136 px, where the picture is not ground colour. The closed mask has 1 more than the picture.

## Step 4, numbers (all MEASURED by look.py, numbers.json)

- Size 3600x6400, 5/3 of the approved 2160x3840: yes. Both masks 3600x6400.
- Four corners: 110,110,112 each.
- Mask 0 but picture not 110,110,112: 0 px (outline mask), 0 px (closed mask).
- Picture reduced with cv2 INTER_AREA against approved, over 2,372,828 weapon pixels, worst channel: mean 0.1295 (limit 0.30), 99.9th 1.88 (limit 2.5), largest 10.48 (limit 12), pixels over 12: 0. All inside the limits. Largest is at hi-res [1427, 1407].
- Overshoot beyond the approved 3x3 range, share of weapon pixels: more than 12 brighter 0.86 %, darker 0.36 %; more than 24 brighter 0.123 %, darker 0.024 %; largest +74 and -48. Approved plainly enlarged, same test: 0.025 %, 0.012 %, 0, 0, largest +32 and -23.

## UNKNOWN

- Whether the dark rim on the handle (b.1) should be inside the outline or outside it: the mask and the picture disagree in the approved set already; I cannot judge which is meant.
- I compared against the approved picture enlarged with Lanczos by look.py; I did not look at the approved picture at its own size.
