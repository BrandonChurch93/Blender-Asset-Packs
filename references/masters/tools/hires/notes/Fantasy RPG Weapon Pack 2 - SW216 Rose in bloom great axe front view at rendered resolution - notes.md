# SW216 Rose in bloom great axe: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:15 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - SW216 Rose in bloom great axe front view at rendered resolution - 3600x6400.png` (9.8 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - SW216 Rose in bloom great axe front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - SW216 Rose in bloom great axe front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - SW216 Rose in bloom great axe rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 1,999,426 weapon pixels, worst channel: mean difference 0.122 levels (limit 0.3): pass; 99.9th percentile 1.36 (limit 2.5): pass; largest 6.4 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 0.99, 99.9th 9, largest 15; Lanczos mean 1.55, 99.9th 15, largest 32. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.73, 99.9th 8, largest 17; Lanczos mean 0.50, 99.9th 5, largest 11.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (30 pixels of the approved outline read just under half cover and 107 just over; the mask is at most 0.20 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 98.7% of the weapon's area (mean weight 0.984). 1.3% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.24 times. Gradient energy: 1.28 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.75 times. The takes' own detail adds 1.28 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.75, made exact only 2.42, this picture 3.05.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.29%, darker by more than 12 0.16%; by more than 24: 0.02% and 0.01%; largest 64 levels. Pixels at 0 or 255 in a channel: 1.74% (approved picture 1.03%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

None.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 29,044 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (25,704 in the second mask). The other way round is allowed: 773 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 314 pinholes and 25 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 1,343 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 3; intersection over union with the approved outline 0.9993). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % (three at joins between sections: the rose-gold heart beside the crystal petals, a petal's edge, the blade's rim with a petal; three on the petals' rims, the small engraved leaves and the facets inside the crystal):

- Same picture as the approved one in every pair. Nothing added, nothing missing.
- Finer: the rims and inner edges of the crystal petals, the sparkle grain along the petals' dark pink edges, the facet edges inside the crystal, the small engraved leaves and the brushed lines on the rose-gold heart are crisper.
- No doubled edges, no ghosting, no seam found, no halo, no added noise.

## The details sheet

1. at a join between two sections: frame box [1030, 964, 1330, 1252].
2. at a join between two sections: frame box [656, 854, 956, 1142].
3. at a join between two sections: frame box [147, 844, 447, 1132].
4. densest detail: frame box [1640, 801, 1940, 1089].
5. densest detail: frame box [1338, 849, 1638, 1137].
6. densest detail: frame box [1587, 1296, 1887, 1584].

## Sections used

- s1 SW216_s1_t1.png: frame box [87, 93, 1524, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.39 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 SW216_s2_t1.png: frame box [636, 93, 2073, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 3.30 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 SW216_s3_t1.png: frame box [87, 951, 1524, 2028], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 3.10 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 SW216_s4_t1.png: frame box [636, 951, 2073, 2028], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 3.53 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 SW216_s5_t1.png: frame box [360, 1809, 1797, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.98 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 SW216_s6_t1.png: frame box [279, 2667, 1716, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.76 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
