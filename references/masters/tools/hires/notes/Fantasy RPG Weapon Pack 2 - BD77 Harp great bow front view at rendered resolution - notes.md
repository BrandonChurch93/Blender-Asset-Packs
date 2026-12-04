# BD77 Harp great bow: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:45 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - BD77 Harp great bow front view at rendered resolution - 3600x6400.png` (7.5 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - BD77 Harp great bow front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - BD77 Harp great bow front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - BD77 Harp great bow rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): FAIL on largest only

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 1,415,808 weapon pixels, worst channel: mean difference 0.121 levels (limit 0.3): pass; 99.9th percentile 1.48 (limit 2.5): pass; largest 23.5 (limit 12.0): FAIL.
- The 3 pixels over the limit for the largest difference sit in 1 place(s) (frame boxes): [1524, 3651, 1545, 3669] (3 px, up to 23.5, on the outline). Each is a hard step of one pixel in the approved picture (a near-white or near-black pixel beside its opposite or beside the ground). At a size ratio of 5 to 3 the finer pixels straddle the approved ones, so such a step cannot be met exactly without going below 0 or above 255. The limit is not loosened: this is a FAIL on that one number.
- Why "largest" fails (MEASURED per failing pixel, `mw/hires/tools/why_largest.py`, numbers in `mw/hires/why_largest.json`): of the 3 failing pixels, 2 of the range-and-ground kind: a near-black weapon pixel straight against exact ground at the outline, where the value range and the flat ground together prevent it: the finer pixels shared with the ground side must stay at the ground colour, so the weapon side would need values below 0 (best possible 14.5 to 17.3); 1 of the reachable kind: values from 0 to 255 exist that bring it within 12 if its 5x5 block is set on its own (best possible 10.3); the narrow passes stop short there. Run in floating point with no clipping to 0..255 and no rounding, the same narrow passes bring every one of them to 1.5 levels; the values they then need run from -82 to 172, which no 8-bit picture holds. The best any picture with values 0 to 255 and flat ground can reach for this weapon is 17.3: still over the limit. The limit is not changed and this stays a FAIL.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 1.07, 99.9th 9, largest 21; Lanczos mean 1.65, 99.9th 15, largest 31. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.93, 99.9th 10, largest 23; Lanczos mean 0.68, 99.9th 8, largest 19.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9998 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (75 pixels of the approved outline read just under half cover and 175 just over; the mask is at most 0.26 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 98.5% of the weapon's area (mean weight 0.983). 1.5% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.65 times. Gradient energy: 1.29 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.84 times. The takes' own detail adds 1.44 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.83, made exact only 2.59, this picture 3.61.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.44%, darker by more than 12 0.32%; by more than 24: 0.06% and 0.02%; largest 69 levels. Pixels at 0 or 255 in a channel: 2.35% (approved picture 1.79%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

None.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 60,812 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (50,216 in the second mask). The other way round is allowed: 2,096 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 639 pinholes and 126 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 3,926 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 4; intersection over union with the approved outline 0.9970). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % (three at joins between sections: the arrow's fletching, the grip's leather with its brass band, the upper limb's wood; three on the brass scrolls, the fletching's lower end and the scrollwork above the strings), and at 3 times size on the place of the largest difference (frame x 1540, y 3655):

- Same picture as the approved one in every pair. Nothing added, nothing missing.
- Finer: the barbs of the gold fletching, the leather grain and stitching of the grip, the wood's figure, the edges of the brass scrolls and the bright harp strings are crisper.
- No doubled edges, no ghosting, no seam found, no halo, no added noise.
- The place over the "largest" limit is the lower tip of the bow (frame x 1512 to 1565, y 3628 to 3673): there the approved cut-out's edge is a hard staircase, near-black weapon pixels straight against the ground with no soft edge. The staircase is in the approved picture; in this picture the same edge is a little smoother. Six pixels on it differ by more than 12 levels after reducing.
- The mended spot on the arrow head (frame x 1899 to 1925, y 1050 to 1090, the close-up's own pixels, STATED in the weapon's notes) is smaller than 40x40 and so not in the list; it was not looked at closer.

## The details sheet

1. at a join between two sections: frame box [1635, 2443, 1935, 2731].
2. at a join between two sections: frame box [454, 1713, 754, 2001].
3. at a join between two sections: frame box [1016, 796, 1316, 1084].
4. densest detail: frame box [272, 1022, 572, 1310].
5. densest detail: frame box [1664, 2731, 1964, 3019].
6. densest detail: frame box [675, 1147, 975, 1435].

## Sections used

- s1 BD77_s1_t1.png: frame box [156, 96, 1596, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 6.80 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 BD77_s2_t1.png: frame box [564, 96, 2004, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.77 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 BD77_s3_t1.png: frame box [156, 951, 1596, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.51 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 BD77_s4_t1.png: frame box [564, 951, 2004, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 8.91 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 BD77_s5_t2.png: frame box [372, 1809, 1809, 2889], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.52 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 BD77_s6_t1.png: frame box [564, 1809, 2001, 2889], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 7.36 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s7 BD77_s7_t1.png: frame box [666, 2667, 2106, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.23 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
