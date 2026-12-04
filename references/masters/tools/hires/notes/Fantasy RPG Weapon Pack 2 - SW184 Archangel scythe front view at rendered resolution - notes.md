# SW184 Archangel scythe: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:15 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - SW184 Archangel scythe front view at rendered resolution - 3600x6400.png` (8.3 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - SW184 Archangel scythe front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - SW184 Archangel scythe front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - SW184 Archangel scythe rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 1,616,219 weapon pixels, worst channel: mean difference 0.126 levels (limit 0.3): pass; 99.9th percentile 1.68 (limit 2.5): pass; largest 8.2 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 1.26, 99.9th 11, largest 19; Lanczos mean 2.06, 99.9th 20, largest 34. The approved picture plainly enlarged and reduced the same way: bicubic mean 1.02, 99.9th 9, largest 20; Lanczos mean 0.67, 99.9th 6, largest 13.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (62 pixels of the approved outline read just under half cover and 150 just over; the mask is at most 0.29 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 98.0% of the weapon's area (mean weight 0.975). 2.0% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.06 times. Gradient energy: 1.36 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.76 times. The takes' own detail adds 1.17 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 2.23, made exact only 3.10, this picture 3.67.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.51%, darker by more than 12 0.38%; by more than 24: 0.05% and 0.02%; largest 65 levels. Pixels at 0 or 255 in a channel: 0.60% (approved picture 0.09%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

1. Box [1151, 953, 1221, 1008], 1,650 pixels. Why: UNKNOWN from the notes. MEASURED: takes over it: s1 SW184_s1_t1.png (disagreement median 62.0); s2 SW184_s2_t1.png (disagreement median 8.9); detail finer than the approved size (RMS) inside the box 9.26, round it 7.49. Seen (MEASURED by eye at 100 % and 300 %): where two crystal feathers pass behind the ring: dense pink speckle on the crystal, the ring's edge crossing it. It does not read softer than what is round it.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 45,971 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (39,120 in the second mask). The other way round is allowed: 1,160 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 703 pinholes and 62 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 2,647 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 6; intersection over union with the approved outline 0.9983). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % (three at joins between sections: the heart crystal, the small heart window beside it, the wing with the bow; three on the wing feathers and the three pearls):

- Same picture as the approved one in every pair. Nothing added, nothing missing.
- Finer: the facet edges and specks in the heart crystal, the rim of the small heart window, each feather's ridge line, the bow's stitching and the pearls' rims are crisper.
- No doubled edges, no ghosting, no seam found, no halo, no added noise.
- The one enlarged-only place (a 70x55 patch at frame x 1151 to 1221, y 953 to 1008) was not looked at closer.

## The details sheet

1. at a join between two sections: frame box [786, 1219, 1086, 1507].
2. at a join between two sections: frame box [1083, 1219, 1383, 1507].
3. at a join between two sections: frame box [651, 1507, 951, 1795].
4. densest detail: frame box [1155, 1560, 1455, 1848].
5. densest detail: frame box [483, 1204, 783, 1492].
6. densest detail: frame box [531, 1795, 831, 2083].

## Sections used

- s1 SW184_s1_t1.png: frame box [24, 531, 1461, 1608], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 5.78 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 SW184_s2_t1.png: frame box [564, 531, 2001, 1608], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 3.85 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 SW184_s3_t1.png: frame box [174, 1380, 1614, 2460], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 5.14 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 SW184_s4_t1.png: frame box [696, 1380, 2133, 2460], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.93 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 SW184_s5_t1.png: frame box [291, 2232, 1731, 3309], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.30 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
