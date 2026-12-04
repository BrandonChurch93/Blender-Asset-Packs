# SW190 Armillary staff: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:15 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - SW190 Armillary staff front view at rendered resolution - 3600x6400.png` (12.9 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - SW190 Armillary staff front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - SW190 Armillary staff front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - SW190 Armillary staff rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 2,264,040 weapon pixels, worst channel: mean difference 0.132 levels (limit 0.3): pass; 99.9th percentile 2.04 (limit 2.5): pass; largest 8.8 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 1.71, 99.9th 11, largest 17; Lanczos mean 2.83, 99.9th 20, largest 32. The approved picture plainly enlarged and reduced the same way: bicubic mean 1.46, 99.9th 10, largest 21; Lanczos mean 0.94, 99.9th 7, largest 16.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (80 pixels of the approved outline read just under half cover and 184 just over; the mask is at most 0.19 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 96.4% of the weapon's area (mean weight 0.956). 3.6% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.11 times. Gradient energy: 1.39 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.74 times. The takes' own detail adds 1.22 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 2.96, made exact only 4.11, this picture 5.07.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.70%, darker by more than 12 0.98%; by more than 24: 0.04% and 0.08%; largest 54 levels. Pixels at 0 or 255 in a channel: 1.69% (approved picture 0.82%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

None.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 74,332 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (58,478 in the second mask). The other way round is allowed: 2,061 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 964 pinholes and 492 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 7,519 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 16; intersection over union with the approved outline 0.9965). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % (three at joins between sections: a ring with the wing root, a ring's scroll band, the shaft beside the wing scroll; three on the two heart stones, the ribbon with the pearl string, and two ring bands):

- Same picture as the approved one in every pair. Nothing added, nothing missing.
- Finer: the scroll engraving on the rings, the facets of the heart stones, the weave and stitching of the ribbon, the pearls' rims and the fine lines of the white feathers are crisper.
- No doubled edges, no ghosting, no seam found, no added noise.
- The thin dark line round the outline (rings, pearls, ribbon) is in the approved picture too. Here it reads a little harder, because it is sharper; it is not wider and not a new halo.

## The details sheet

1. at a join between two sections: frame box [646, 1646, 946, 1934].
2. at a join between two sections: frame box [387, 840, 687, 1128].
3. at a join between two sections: frame box [1026, 1843, 1326, 2131].
4. densest detail: frame box [925, 547, 1225, 835].
5. densest detail: frame box [1126, 2131, 1426, 2419].
6. densest detail: frame box [1395, 825, 1695, 1113].

## Sections used

- s1 SW190_s1_t1.png: frame box [360, 93, 1800, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.63 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 SW190_s2_t1.png: frame box [228, 951, 1668, 2028], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 9.01 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 SW190_s3_t2.png: frame box [492, 951, 1929, 2028], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 5.21 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 SW190_s4_t1.png: frame box [288, 1806, 1728, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.89 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 SW190_s5_t2.png: frame box [432, 1806, 1872, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.49 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 SW190_s6_t3.png: frame box [363, 2664, 1800, 3741], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 3.84 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
