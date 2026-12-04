# TR94 Strongman's great mallet: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:45 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - TR94 Strongman's great mallet front view at rendered resolution - 3600x6400.png` (9.9 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - TR94 Strongman's great mallet front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - TR94 Strongman's great mallet front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - TR94 Strongman's great mallet rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): FAIL on largest only

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 2,425,857 weapon pixels, worst channel: mean difference 0.118 levels (limit 0.3): pass; 99.9th percentile 0.96 (limit 2.5): pass; largest 17.4 (limit 12.0): FAIL.
- The 5 pixels over the limit for the largest difference sit in 2 place(s) (frame boxes): [1107, 3678, 1118, 3688] (3 px, up to 17.4, on the outline); [951, 3614, 963, 3627] (2 px, up to 12.6, on the outline). Each is a hard step of one pixel in the approved picture (a near-white or near-black pixel beside its opposite or beside the ground). At a size ratio of 5 to 3 the finer pixels straddle the approved ones, so such a step cannot be met exactly without going below 0 or above 255. The limit is not loosened: this is a FAIL on that one number.
- Why "largest" fails (MEASURED per failing pixel, `mw/hires/tools/why_largest.py`, numbers in `mw/hires/why_largest.json`): of the 5 failing pixels, 4 of the range-and-ground kind: a near-black weapon pixel straight against exact ground at the outline, where the value range and the flat ground together prevent it: the finer pixels shared with the ground side must stay at the ground colour, so the weapon side would need values below 0 (best possible 12.4 to 14.9); 1 of the reachable kind: values from 0 to 255 exist that bring it within 12 if its 5x5 block is set on its own (best possible 7.3); the narrow passes stop short there. Run in floating point with no clipping to 0..255 and no rounding, the same narrow passes bring every one of them to 1.5 levels; the values they then need run from -82 to 195, which no 8-bit picture holds. The best any picture with values 0 to 255 and flat ground can reach for this weapon is 14.9: still over the limit. The limit is not changed and this stays a FAIL.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 0.59, 99.9th 7, largest 20; Lanczos mean 0.93, 99.9th 12, largest 27. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.42, 99.9th 6, largest 24; Lanczos mean 0.31, 99.9th 4, largest 17.
- Outline, reduced, against the approved outline at half cover: intersection over union 1.0000 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (17 pixels of the approved outline read just under half cover and 54 just over; the mask is at most 0.25 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 99.6% of the weapon's area (mean weight 0.995). 0.4% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.40 times. Gradient energy: 1.25 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.74 times. The takes' own detail adds 1.38 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.09, made exact only 1.52, this picture 2.03.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.05%, darker by more than 12 0.07%; by more than 24: 0.00% and 0.01%; largest 53 levels. Pixels at 0 or 255 in a channel: 2.47% (approved picture 2.00%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

1. Box [1480, 681, 1553, 736], 3,102 pixels. Why: UNKNOWN from the notes. MEASURED: both takes over it disagree with the approved picture here (medians 25.1 and 21.9): the stud was rendered differently in the sections. MEASURED: takes over it: s1 TR94_s1_t1.png (disagreement median 25.1); s2 TR94_s2_t1.png (disagreement median 21.9); detail finer than the approved size (RMS) inside the box 2.21, round it 3.05. Seen (MEASURED by eye at 100 % and 300 %): a round brass stud on the brass ring round the mask: a smooth dome with one glint. It reads a little softer than the brushed ring round it (MEASURED 2.2 against 3.1): the faint brushed lines of the ring stop at the stud. A smooth part; nothing in it is unreadable.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 14,875 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (12,962 in the second mask). The other way round is allowed: 557 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 291 pinholes and 47 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 1,087 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 9; intersection over union with the approved outline 0.9995). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, six crops at 100 % of this picture beside the same crops of the approved picture enlarged (three at joins between sections: the brass hoop over the diamond band, the brass collar over the purple grip, the mask's chin and teeth; three on the densest detail: the gold star on the diamonds, the diamond band's lower rim, the end bell with its engraved wave band), and at 3 times size on the place of the largest difference (frame x 1113, y 3682):

- Same picture in all six. The hoop, the diamonds and their brown lines, the grip's stitch line and dotted cloth, the teeth, the star's ridges and the wave band on the bell sit where they sit in the approved picture; nothing added, nothing missing.
- Finer: the leather grain of the ivory diamonds, the brushed lines on the mask's chin, the star's ridges and the beads of the wave band are crisper.
- The grip has a thin pale lilac fringe along both outer edges in the approved picture (STATED in the weapon's notes as the close-up's own edge light). It is the same here, no wider.
- No doubled edges, no ghosting, no seam at the three joins, no added noise.
- The places over the "largest" limit are 5 single pixels on the lower rim of the end bell (frame x 1107 to 1118, y 3678 to 3688, and x 951 to 976, y 3614 to 3643): there the approved cut-out is a hard staircase, pure black weapon pixels straight against the ground. In this picture the same edge is a little smoother.

## The details sheet

1. at a join between two sections: frame box [1021, 1027, 1321, 1315].
2. at a join between two sections: frame box [891, 2520, 1191, 2808].
3. at a join between two sections: frame box [1650, 854, 1950, 1142].
4. densest detail: frame box [589, 451, 889, 739].
5. densest detail: frame box [718, 1017, 1018, 1305].
6. densest detail: frame box [939, 3278, 1239, 3566].

## Sections used

- s1 TR94_s1_t1.png: frame box [60, 93, 1497, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.23 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 TR94_s2_t1.png: frame box [663, 93, 2100, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 3.06 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 TR94_s3_t1.png: frame box [87, 951, 1527, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.57 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 TR94_s4_t2.png: frame box [639, 951, 2079, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.80 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 TR94_s5_t1.png: frame box [372, 1809, 1809, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.92 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 TR94_s6_t1.png: frame box [372, 2667, 1812, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.20 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s7 TR94_s7_t3.png: frame box [771, 2370, 1410, 2850], laid in at 1.0003 x 1.0000 of its own pixels; disagreement with the approved picture, median 2.76 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
