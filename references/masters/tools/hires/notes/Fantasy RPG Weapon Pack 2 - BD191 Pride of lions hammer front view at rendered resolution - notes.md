# BD191 Pride of lions hammer: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:15 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - BD191 Pride of lions hammer front view at rendered resolution - 3600x6400.png` (11.3 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - BD191 Pride of lions hammer front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - BD191 Pride of lions hammer front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - BD191 Pride of lions hammer rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 2,304,172 weapon pixels, worst channel: mean difference 0.122 levels (limit 0.3): pass; 99.9th percentile 1.48 (limit 2.5): pass; largest 9.0 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 1.03, 99.9th 9, largest 16; Lanczos mean 1.64, 99.9th 15, largest 30. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.92, 99.9th 8, largest 16; Lanczos mean 0.65, 99.9th 6, largest 13.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (40 pixels of the approved outline read just under half cover and 90 just over; the mask is at most 0.24 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 97.9% of the weapon's area (mean weight 0.975). 2.1% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.35 times. Gradient energy: 1.32 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.76 times. The takes' own detail adds 1.33 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.86, made exact only 2.60, this picture 3.46.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.37%, darker by more than 12 0.26%; by more than 24: 0.02% and 0.01%; largest 67 levels. Pixels at 0 or 255 in a channel: 0.96% (approved picture 0.37%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

1. Box [1561, 2517, 1601, 2633], 2,422 pixels. Why: UNKNOWN from the notes. MEASURED: takes over it: s4 BD191_s4_t1.png (disagreement median 34.2); s5 BD191_s5_t1.png (disagreement median 9.5); detail finer than the approved size (RMS) inside the box 9.61, round it 6.67. Seen (MEASURED by eye at 100 % and 300 %): the red and gold strands in the middle of the tassel, thin parallel lines. It does not read softer than what is round it.
2. Box [1255, 2410, 1307, 2530], 2,017 pixels. Why: UNKNOWN from the notes. MEASURED: takes over it: s4 BD191_s4_t1.png (disagreement median 31.6); s5 BD191_s5_t1.png (disagreement median 8.4); detail finer than the approved size (RMS) inside the box 8.73, round it 6.76. Seen (MEASURED by eye at 100 % and 300 %): tassel strands, thin parallel lines (the same kind as area 1). It does not read softer than what is round it.
3. Box [1452, 1578, 1557, 1638], 1,773 pixels. Why: UNKNOWN from the notes. MEASURED: takes over it: s2 BD191_s2_t1.png (disagreement median 21.6); s3 BD191_s3_t3.png (disagreement median 4.6); detail finer than the approved size (RMS) inside the box 5.41, round it 5.07. Seen (MEASURED by eye at 100 % and 300 %): the red and gold cord where it crosses the wood panel and a pearl inlay leaf; fine weave on the wood. It does not read softer than what is round it.
4. Box [1409, 1331, 1538, 1389], 1,699 pixels. Why: UNKNOWN from the notes. MEASURED: takes over it: s2 BD191_s2_t1.png (disagreement median 20.3); s3 BD191_s3_t3.png (disagreement median 3.0); detail finer than the approved size (RMS) inside the box 5.33, round it 4.24. Seen (MEASURED by eye at 100 % and 300 %): the red and gold cord and its knot over the wood panel beside the pearl band. It does not read softer than what is round it.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 28,988 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (25,189 in the second mask). The other way round is allowed: 992 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 335 pinholes and 43 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 1,385 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 0; intersection over union with the approved outline 0.9994). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % (three at joins between sections: the mane at an ear, the mane beside the drum's rim, the mane's flame tips; three on the drum: the cord knot over the pearl inlay, and two rim bosses with the cord ends):

- Same picture as the approved one in every pair. Nothing added, nothing missing.
- Finer: the brushed lines of the mane, the strands of the red and gold cord and its knots, the edges of the pearl inlay, the beading on the drum's rim and the wood grain are crisper.
- No doubled edges, no ghosting, no seam found, no halo, no added noise.
- The four enlarged-only places are small (about 40 to 130 pixels a side); none lies in the pairs looked at, so they were not looked at closer.

## The details sheet

1. at a join between two sections: frame box [666, 979, 966, 1267].
2. at a join between two sections: frame box [752, 1646, 1052, 1934].
3. at a join between two sections: frame box [1275, 859, 1575, 1147].
4. densest detail: frame box [1251, 1483, 1551, 1771].
5. densest detail: frame box [1482, 1190, 1782, 1478].
6. densest detail: frame box [949, 1267, 1249, 1555].

## Sections used

- s1 BD191_s1_t1.png: frame box [339, 93, 1776, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 3.31 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 BD191_s2_t1.png: frame box [147, 951, 1584, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 5.24 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 BD191_s3_t3.png: frame box [573, 951, 2013, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.37 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 BD191_s4_t1.png: frame box [276, 1809, 1713, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 8.92 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 BD191_s5_t1.png: frame box [453, 1809, 1890, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.47 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 BD191_s6_t2.png: frame box [501, 2667, 1941, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.40 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
