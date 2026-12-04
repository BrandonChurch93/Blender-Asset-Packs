# BD195 Eclipse staff (shaft with invented marks): front view at rendered resolution, 3600x6400

Made ahead of Brandon's pick. Not approved.

- This is version B of two: shaft with invented marks. The other is in `mw/hires/BD195A/out/`.
- Source picture, given to the tool by path and not moved or renamed: `mw/BD195/Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff final picture with invented marks - 2160x3840.png`.
- Neither source picture is in `references/approved`. Where these notes say "final picture" they mean that source picture.

Written December 4, 2026, 1:45 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the final picture and the takes on disk.

## What it is

- The final picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the final picture's size.
- Made as: the final picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the final picture; then set so that reducing it gives the final picture back.
- Ground: flat RGB 110, 110, 112 outside the final picture's outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff front view at rendered resolution (shaft with invented marks) - 3600x6400.png` (8.5 MB)
- Outline mask, the final picture's outline at this size: `Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff front view outline mask (shaft with invented marks) - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff front view outline mask closed for tracing (shaft with invented marks) - 3600x6400.png`
- Details at full size beside the final picture enlarged: `Fantasy RPG Weapon Pack 2 - BD195 Eclipse staff rendered resolution beside the final picture enlarged (shaft with invented marks), full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): FAIL on largest only

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the final picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the final picture's size by area averaging (cv2 INTER_AREA) against the final picture, over the 1,800,083 weapon pixels, worst channel: mean difference 0.143 levels (limit 0.3): pass; 99.9th percentile 2.08 (limit 2.5): pass; largest 18.2 (limit 12.0): FAIL.
- The 13 pixels over the limit for the largest difference sit in 7 place(s) (frame boxes): [774, 1191, 784, 1208] (4 px, up to 18.2, inside the weapon); [726, 970, 736, 979] (2 px, up to 16.5, inside the weapon); [696, 1012, 705, 1022] (2 px, up to 15.1, inside the weapon); [1107, 3297, 1117, 3306] (2 px, up to 14.0, inside the weapon); [696, 1066, 705, 1075] (1 px, up to 12.5, inside the weapon); [813, 598, 822, 607] (1 px, up to 12.2, inside the weapon); [1076, 2613, 1085, 2622] (1 px, up to 12.1, inside the weapon). Each is a hard step of one pixel in the final picture (a near-white or near-black pixel beside its opposite or beside the ground). At a size ratio of 5 to 3 the finer pixels straddle the approved ones, so such a step cannot be met exactly without going below 0 or above 255. The limit is not loosened: this is a FAIL on that one number.
- Why "largest" fails (MEASURED per failing pixel, `mw/hires/tools/why_largest.py`, numbers in `mw/hires/why_largest.json`): of the 13 failing pixels, 9 of the range kind: a hard step of one pixel between near-white and dark with no ground in its block (a single bright speck between dark pixels, or a white rim beside a dark line) that no values from 0 to 255 can give back within 12 levels (the best any picture can do there: 12.3 to 16.3); 4 of the reachable kind: values from 0 to 255 exist that bring it within 12 if its 5x5 block is set on its own (best possible 11.0 to 11.3); the narrow passes stop short there. Run in floating point with no clipping to 0..255 and no rounding, the same narrow passes bring every one of them to 1.5 levels; the values they then need run from -25 to 285, which no 8-bit picture holds. The best any picture with values 0 to 255 and flat ground can reach for this weapon is 16.3: still over the limit. The limit is not changed and this stays a FAIL.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 1.08, 99.9th 13, largest 26; Lanczos mean 1.76, 99.9th 22, largest 43. The final picture plainly enlarged and reduced the same way: bicubic mean 1.01, 99.9th 15, largest 29; Lanczos mean 0.76, 99.9th 10, largest 25.
- Outline, reduced, against the final picture's outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the final picture's outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (49 pixels of the final picture's outline read just under half cover and 197 just over; the mask is at most 0.22 of full cover away from the final picture's outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 93.5% of the weapon's area (mean weight 0.931). 6.6% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the final picture enlarged: 2.40 times. Gradient energy: 1.39 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.99 times. The takes' own detail adds 1.21 times on top of that.
- Detail that the final picture's size cannot hold (what is lost going down to the final picture's size and back, RMS in levels): final picture enlarged 2.45, made exact only 3.64, this picture 4.40.

- Edges are sharpened; share of weapon pixels beyond the final picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.73%, darker by more than 12 0.47%; by more than 24: 0.19% and 0.06%; largest 95 levels. Pixels at 0 or 255 in a channel: 2.83% (final picture 1.49%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

1. Box [1420, 1493, 1620, 1650], 5,830 pixels. Why: UNKNOWN from the notes (mw/BD195/notes.md and join.json name no mend, kept place or failed section here). MEASURED: no take agrees with the final picture there within the tolerance. MEASURED: takes over it: s3 BD195_s3_t3.png (the six sections) (disagreement median 10.7); s4 BD195_s4_t3.png (the six sections) (disagreement median 4.0); detail finer than the final picture's size (RMS) inside the box 9.42, round it 6.38. Seen (MEASURED by eye at 100 % and 300 %): a brass arc of the chime frame with a dense chased scroll. The scroll reads as light blobs and short strokes, as in the final picture; its lines cannot be followed one by one. Not softer than the arc round it. No doubled edge.
2. Box [551, 1509, 731, 1648], 5,171 pixels. Why: UNKNOWN from the notes (mw/BD195/notes.md and join.json name no mend, kept place or failed section here). MEASURED: no take agrees with the final picture there within the tolerance. MEASURED: takes over it: s3 BD195_s3_t3.png (the six sections) (disagreement median 3.9); s4 BD195_s4_t3.png (the six sections) (disagreement median 8.5); detail finer than the final picture's size (RMS) inside the box 10.48, round it 7.39. Seen (MEASURED by eye at 100 % and 300 %): the dark steel arc of the chime frame with the same dense scroll, pale on dark. Blobs and short strokes; the two thin bright rim lines are clean. Not softer than what is round it.
3. Box [1036, 1838, 1140, 1900], 4,245 pixels. Why: UNKNOWN from the notes. MEASURED: three sections overlap on the cord wrap and their takes disagree with the final picture there (medians 53.5, 11.0 and 56.7 levels): each take rendered the cord's grain differently. MEASURED: takes over it: s3 BD195_s3_t3.png (the six sections) (disagreement median 53.5); s4 BD195_s4_t3.png (the six sections) (disagreement median 11.0); s5 BD195_s5_t2.png (the six sections) (disagreement median 56.7); detail finer than the final picture's size (RMS) inside the box 7.94, round it 6.96. Seen (MEASURED by eye at 100 % and 300 %): the cord wrap below the top collar: grain of the cord. It reads a little coarser than a rendered grain would (enlarged grain made exact), not softer than the wrap round it. No seam.
4. Box [806, 724, 1001, 817], 3,904 pixels. Why: UNKNOWN from the notes (mw/BD195/notes.md and join.json name no mend, kept place or failed section here). MEASURED: no take agrees with the final picture there within the tolerance. MEASURED: takes over it: s1 BD195_s1_t2.png (the six sections) (disagreement median 1.7); s2 BD195_s2_t2.png (the six sections) (disagreement median 5.7); detail finer than the final picture's size (RMS) inside the box 7.31, round it 5.26. Seen (MEASURED by eye at 100 % and 300 %): the dark moon disc: a chased line figure (a ring, a curved stroke, small beads). Lines clean, beads readable. Not softer than the disc round it.
5. Box [1044, 1977, 1140, 2043], 3,829 pixels. Why: UNKNOWN from the notes. MEASURED: the takes of the three sections over the cord wrap disagree with the final picture there (medians 53.2, 49.4 and 10.5 levels). MEASURED: takes over it: s3 BD195_s3_t3.png (the six sections) (disagreement median 53.2); s4 BD195_s4_t3.png (the six sections) (disagreement median 49.4); s5 BD195_s5_t2.png (the six sections) (disagreement median 10.5); detail finer than the final picture's size (RMS) inside the box 7.64, round it 6.31. Seen (MEASURED by eye at 100 % and 300 %): the cord wrap above the lower collar: the same grain, a little coarse, not softer than the wrap round it.
6. Box [496, 714, 699, 831], 2,292 pixels. Why: UNKNOWN from the notes (mw/BD195/notes.md and join.json name no mend, kept place or failed section here). MEASURED: no take agrees with the final picture there within the tolerance. MEASURED: takes over it: s1 BD195_s1_t2.png (the six sections) (disagreement median 1.4); s2 BD195_s2_t2.png (the six sections) (disagreement median 6.4); detail finer than the final picture's size (RMS) inside the box 6.29, round it 6.43. Seen (MEASURED by eye at 100 % and 300 %): a black steel ray with a fine light speckle on its upper face. The speckle is in the final picture too. Edges clean, no halo against the ground.
7. Box [1058, 1936, 1136, 1984], 2,095 pixels. Why: UNKNOWN from the notes. MEASURED: the takes of the three sections over the cord wrap disagree with the final picture there (medians 52.5, 46.0 and 11.1 levels). MEASURED: takes over it: s3 BD195_s3_t3.png (the six sections) (disagreement median 52.5); s4 BD195_s4_t3.png (the six sections) (disagreement median 46.0); s5 BD195_s5_t2.png (the six sections) (disagreement median 11.1); detail finer than the final picture's size (RMS) inside the box 8.13, round it 7.85. Seen (MEASURED by eye at 100 % and 300 %): the middle of the cord wrap: the same grain, not softer than the wrap round it.
8. Box [711, 928, 866, 1053], 2,090 pixels. Why: UNKNOWN from the notes (mw/BD195/notes.md and join.json name no mend, kept place or failed section here). MEASURED: no take agrees with the final picture there within the tolerance. MEASURED: takes over it: s1 BD195_s1_t2.png (the six sections) (disagreement median 2.2); s2 BD195_s2_t2.png (the six sections) (disagreement median 7.3); s3 BD195_s3_t3.png (the six sections) (disagreement median 8.6); s4 BD195_s4_t3.png (the six sections) (disagreement median 9.3); detail finer than the final picture's size (RMS) inside the box 7.84, round it 6.56. Seen (MEASURED by eye at 100 % and 300 %): the hub on the dark disc: two rings and a broken bright bead line between them. The beads are small hard specks, as in the final picture; rings clean.
9. Box [1056, 502, 1107, 604], 2,004 pixels. Why: UNKNOWN from the notes (mw/BD195/notes.md and join.json name no mend, kept place or failed section here). MEASURED: no take agrees with the final picture there within the tolerance. MEASURED: takes over it: s1 BD195_s1_t2.png (the six sections) (disagreement median 4.9); s2 BD195_s2_t2.png (the six sections) (disagreement median 23.7); detail finer than the final picture's size (RMS) inside the box 9.02, round it 4.25. Seen (MEASURED by eye at 100 % and 300 %): the foot of a pale steel ray with a small hatched (knurled) wedge. The hatching reads as short strokes; the ray's fine dot grain beside it is finer. Not softer.
10. Box [1214, 714, 1379, 777], 2,001 pixels. Why: UNKNOWN from the notes (mw/BD195/notes.md and join.json name no mend, kept place or failed section here). MEASURED: no take agrees with the final picture there within the tolerance. MEASURED: takes over it: s1 BD195_s1_t2.png (the six sections) (disagreement median 9.8); s2 BD195_s2_t2.png (the six sections) (disagreement median 2.3); detail finer than the final picture's size (RMS) inside the box 5.00, round it 4.41. Seen (MEASURED by eye at 100 % and 300 %): the pale steel rim over the glowing crystal, with a thin dark cut in it. Plain surface, clean edges; nothing to lose here.
11. Box [674, 1059, 813, 1161], 1,751 pixels. Why: UNKNOWN from the notes (mw/BD195/notes.md and join.json name no mend, kept place or failed section here). MEASURED: no take agrees with the final picture there within the tolerance. MEASURED: takes over it: s1 BD195_s1_t2.png (the six sections) (disagreement median 3.0); s2 BD195_s2_t2.png (the six sections) (disagreement median 8.7); s3 BD195_s3_t3.png (the six sections) (disagreement median 6.7); s4 BD195_s4_t3.png (the six sections) (disagreement median 8.4); detail finer than the final picture's size (RMS) inside the box 9.48, round it 6.95. Seen (MEASURED by eye at 100 % and 300 %): the dark disc below the hub: bead lines and two small ringed studs. Beads are small hard specks, as in the final picture. Not softer than what is round it.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 63,681 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (46,840 in the second mask). The other way round is allowed: 3,081 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the final picture's outline as it is: the final picture's own cut-out at this size, soft edge kept. Reduced, it gives the final picture's outline back (numbers above). The second is for tracing.
- The final picture's cut-out's edge is not clean at the pixel level: at half cover it has 884 pinholes and 46 loose specks of 6 pixels or fewer (MEASURED on the final picture's outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 4,064 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 0; intersection over union with the final picture's outline 0.9976). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, December 4, 2026. This version differs from version A only in the shaft box, so the six pairs of the sheet and the 11 areas are the same pixels as A's (MEASURED: no pixel differs farther than 10 hi-res pixels from the box) and what was seen on A holds; the shaft with the invented marks was looked at on its own at 100 % (enlarged beside rendered, and beside version A):

- Same picture as the final one in every pair: same shapes, same parts, same colours. Nothing added, nothing missing.
- Finer: the bright rim lines of the dark disc, the chased marks and bead lines on it, the scroll panels of the chime frame, the hooks and slots of the chimes and the brushed grain of the pale steel are crisper; the enlarged final picture is soft beside it.
- No doubled edges and no ghosting, at the joins between sections (pairs 1 to 3) or anywhere else looked at.
- No seam: I could not find where one section ends and the next begins.
- No halo round the weapon against the ground.
- No added noise on the plain dark steel or on the ground. The pale steel shows a fine dot grain that the enlarged picture smooths away; it comes from the takes, where they agree with the final picture.
- The 11 enlarged-only areas, each looked at at 100 % and its middle at 300 %: none reads softer than what is round it. The cord wrap (three of them) has a slightly coarse grain: it is the final picture's grain made exact, not a rendered one.
- The places over the largest limit (13 pixels in 7 places: the 12 pixels in 6 places of version A, and one pixel, 12.1, on the top rim of the invented eclipse ring, frame x 1080, y 2617, a 255 pixel beside dark wood): looked at the worst at 3 times size. They are single near-white specks of the chased bead lines on the dark disc, one frame pixel wide between dark pixels (253 between 154 and 49). Reduced, the speck comes back at 235. Nothing wrong shows there at 100 %.
- Bright specks on the bead lines are harder than in the enlarged picture (sharpened); they were hard single pixels in the final picture already.
- Shaft with the invented marks (sun over wave, crescent, spreading sound, eclipse): the marks are crisper than in the enlarged picture, edges clean, the pale fill even. No doubled edge, no ghost of the picked marks under them, and no line where the changed strip meets the rest of the shaft.

## The details sheet

1. at a join between two sections: frame box [891, 1190, 1191, 1478].
2. at a join between two sections: frame box [714, 1689, 1014, 1977].
3. at a join between two sections: frame box [512, 907, 812, 1195].
4. densest detail: frame box [1074, 1656, 1374, 1944].
5. densest detail: frame box [1371, 1468, 1671, 1756].
6. densest detail: frame box [1102, 523, 1402, 811].

## Sections used

- s1 BD195_s1_t2.png (the six sections): frame box [108, 93, 1545, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the final picture, median 2.31 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 BD195_s2_t2.png (the six sections): frame box [615, 93, 2052, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the final picture, median 3.96 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 BD195_s3_t3.png (the six sections): frame box [108, 951, 1545, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the final picture, median 3.93 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 BD195_s4_t3.png (the six sections): frame box [615, 951, 2052, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the final picture, median 3.36 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 BD195_s5_t2.png (the six sections): frame box [360, 1809, 1800, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the final picture, median 1.37 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 BD195_s6_t2.png (the six sections): frame box [360, 2667, 1797, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the final picture, median 1.73 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- alt_t2.png with its tone steps (shaft take with the invented marks): frame box [855, 2151, 1305, 2748], laid in at 1.0000 x 1.0000 of its own pixels; disagreement with the final picture, median 2.91 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the final picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).


## Is join.json the join that made the delivered picture (checked before use)

- MEASURED: `mw/BD195/join.json` names the delivered picture as its file and the takes s1_t2, s2_t2, s3_t3, s4_t3, s5_t2, s6_t2; all six are in `mw/BD195/sections/`. The delivered picture's sha256 is the one in `sheet.json`.
- MEASURED: each of those takes, laid in by the join's recorded fit and reduced, gives the delivered picture back within the usual residual: disagreement medians 2.31, 3.96, 3.93, 3.36, 1.08, 1.73 levels (the 17 approved weapons: about 1 to 5). A free refit moves them by at most 0.27 frame pixels and does not lower the residual.
- MEASURED: the older takes in `pilot_v2/` (the `_t1` files), tried with the same fits, do not: medians 6.5, 26.1, 11.0, 6.3, 24.0, 14.3. So the pilot folders are not the join that made the picture, and they were not used.

## The shaft take of version B

- The invented marks came from one take, `mw/BD195/alt/alt_t2.png`, laid into the strip frame x 1036 to 1120, y 2218 to 2696 by `work/alt_marks.py`. `alt.json` does not record its fit.
- MEASURED: `tools/bd195_take.py check` ran that lay step again in memory. Its fit correlation and its colour gain are the ones in `alt.json` to the last digit, and the re-laid picture is `alt/before_tone.png` exactly (0 pixels differ). The fit is in `mw/hires/BD195B/work/alt_fit.json`.
- MEASURED: the delivered picture B differs from `before_tone.png` in 6,773 pixels (largest 43 levels), inside frame box [1049, 2234, 1108, 2678]. `alt.json` names this as a tone step (middles of the wider marks lifted and warmed, mark pixels only). UNKNOWN: its script; it is not on disk.
- So that the take can be compared with the delivered picture, the same two tone steps were put on the take in its own pixels: the colour gain of `alt_marks.py`, and the last step as the ratio between the delivered picture and `before_tone.png` (1.00 to 1.71). This changes tone on the marks only; the fine detail is the take's. File: `mw/hires/BD195B/work/alt_take_toned.png`.
- MEASURED: with that, the take agrees with picture B in the strip (disagreement median 2.91 levels) and no enlarged-only area of 40x40 or more lies in the strip.
- The take counts inside the strip only. Outside it version B is made from the six sections, as version A is.

## Version A against version B at this size

- STATED by bardic_worker, and MEASURED again here: the two source pictures differ in one box only, frame cols 1038 to 1119, rows 2219 to 2694 (36,032 pixels).
- That box at this size: x 1730 to 1867, y 3698 to 4492.
- MEASURED: the two pictures at this size differ in 103,133 pixels, all inside x 1723 to 1877, y 3689 to 4502.
- MEASURED: outside the box, 497 pixels differ, every one by 1 level and none by more; outside the box widened by 5 pixels, 24; outside the box widened by 10 pixels, 0. The farthest differing pixel is 10 hi-res pixels (6 frame pixels) from the box. That rim is the feather: the enlarging filter and the lock reach a few pixels past a changed pixel.
- MEASURED: the two outline masks are the same file, pixel for pixel (0 differ); so are the two masks closed for tracing (0 differ).
- MEASURED inside the box: detail finer than the final picture's size (RMS, levels): A 6.19 (enlarged 3.03), B 5.12 (enlarged 2.75). Sharpness against enlarged: A 2.57 times, B 2.58 times. Reduced against the source picture in the box: A mean 0.138, largest 5.8; B mean 0.193, largest 12.12.

## The lead's check

- `mw/views/lead/check_hires.py` looks for the picture in `references/approved` and for a mask named `... outline mask - ...`; it finds neither for these two (not approved, and the version is in the file names). It was not edited and not run. The numbers above are from `hires.py`, the same measures as for the 17.