# TR157 Mirror-shard daggers: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:15 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - TR157 Mirror-shard daggers front view at rendered resolution - 3600x6400.png` (10.6 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - TR157 Mirror-shard daggers front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - TR157 Mirror-shard daggers front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - TR157 Mirror-shard daggers rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 2,580,445 weapon pixels, worst channel: mean difference 0.117 levels (limit 0.3): pass; 99.9th percentile 0.64 (limit 2.5): pass; largest 10.8 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 0.61, 99.9th 8, largest 16; Lanczos mean 0.91, 99.9th 12, largest 30. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.37, 99.9th 6, largest 23; Lanczos mean 0.26, 99.9th 4, largest 13.
- Outline, reduced, against the approved outline at half cover: intersection over union 1.0000 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (21 pixels of the approved outline read just under half cover and 52 just over; the mask is at most 0.24 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 99.7% of the weapon's area (mean weight 0.995). 0.3% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 1.99 times. Gradient energy: 1.20 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.60 times. The takes' own detail adds 1.25 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.11, made exact only 1.49, this picture 1.81.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.03%, darker by more than 12 0.03%; by more than 24: 0.00% and 0.00%; largest 60 levels. Pixels at 0 or 255 in a channel: 0.79% (approved picture 0.49%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

None.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 19,789 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (16,763 in the second mask). The other way round is allowed: 820 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 214 pinholes and 40 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 1,250 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 1; intersection over union with the approved outline 0.9995). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % (three at joins between sections: a crack in the right mirror, the chin of each gold mask; three on the frame edges near the points, the left guard scroll and the right grip):

- Same picture as the approved one in every pair, both daggers. Nothing added, nothing missing.
- Finer: the ground bevel along the mirror edges, the cracks, the brushed lines on the gold masks, the guard scroll and the weave of the purple grip are crisper.
- No doubled edges, no ghosting, no seam found, no halo. The mirror panes stay smooth: no added noise.

## The details sheet

1. at a join between two sections: frame box [1352, 830, 1652, 1118].
2. at a join between two sections: frame box [531, 1771, 831, 2059].
3. at a join between two sections: frame box [1299, 1737, 1599, 2025].
4. densest detail: frame box [1429, 504, 1729, 792].
5. densest detail: frame box [114, 2088, 414, 2376].
6. densest detail: frame box [1453, 2515, 1753, 2803].

## Sections used

- s1 TR157_s1_t1.png: frame box [246, 186, 1683, 1266], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.25 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 TR157_s2_t2.png: frame box [480, 186, 1920, 1266], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.18 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 TR157_s3_t1.png: frame box [168, 984, 1605, 2061], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.07 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 TR157_s4_t1.png: frame box [555, 984, 1992, 2061], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.15 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 TR157_s5_t1.png: frame box [27, 1779, 1464, 2856], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.09 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 TR157_s6_t1.png: frame box [696, 1779, 2133, 2856], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.96 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s7 TR157_s7_t1.png: frame box [360, 2574, 1797, 3651], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.41 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
