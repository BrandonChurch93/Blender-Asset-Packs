# SW127 Prism scimitar: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:45 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar front view at rendered resolution - 3600x6400.png` (6.0 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): FAIL on largest only

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 1,436,971 weapon pixels, worst channel: mean difference 0.123 levels (limit 0.3): pass; 99.9th percentile 1.64 (limit 2.5): pass; largest 17.9 (limit 12.0): FAIL.
- The 7 pixels over the limit for the largest difference sit in 6 place(s) (frame boxes): [951, 3672, 960, 3681] (1 px, up to 17.9, on the outline); [999, 3678, 1008, 3687] (1 px, up to 17.2, on the outline); [1361, 672, 1370, 682] (2 px, up to 16.5, on the outline); [1152, 3669, 1161, 3678] (1 px, up to 16.3, on the outline); [1029, 3660, 1038, 3669] (1 px, up to 13.3, on the outline); [966, 3678, 975, 3687] (1 px, up to 12.2, on the outline). Each is a hard step of one pixel in the approved picture (a near-white or near-black pixel beside its opposite or beside the ground). At a size ratio of 5 to 3 the finer pixels straddle the approved ones, so such a step cannot be met exactly without going below 0 or above 255. The limit is not loosened: this is a FAIL on that one number.
- Why "largest" fails (MEASURED per failing pixel, `mw/hires/tools/why_largest.py`, numbers in `mw/hires/why_largest.json`): of the 7 failing pixels, 2 of the range kind: a hard step of one pixel between near-white and dark with no ground in its block (a single bright speck between dark pixels, or a white rim beside a dark line) that no values from 0 to 255 can give back within 12 levels (the best any picture can do there: 15.0); 1 of the range-and-ground kind: a near-black weapon pixel straight against exact ground at the outline, where the value range and the flat ground together prevent it: the finer pixels shared with the ground side must stay at the ground colour, so the weapon side would need values below 0 (best possible 12.7); 4 of the reachable kind: values from 0 to 255 exist that bring it within 12 if its 5x5 block is set on its own (best possible 8.8 to 11.8); the narrow passes stop short there. Run in floating point with no clipping to 0..255 and no rounding, the same narrow passes bring every one of them to 1.5 levels; the values they then need run from -57 to 282, which no 8-bit picture holds. The best any picture with values 0 to 255 and flat ground can reach for this weapon is 15.0: still over the limit. The limit is not changed and this stays a FAIL.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 0.66, 99.9th 8, largest 20; Lanczos mean 1.01, 99.9th 13, largest 36. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.53, 99.9th 9, largest 38; Lanczos mean 0.40, 99.9th 7, largest 31.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (57 pixels of the approved outline read just under half cover and 43 just over; the mask is at most 0.29 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 97.6% of the weapon's area (mean weight 0.974). 2.4% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.55 times. Gradient energy: 1.26 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.79 times. The takes' own detail adds 1.42 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.29, made exact only 1.82, this picture 2.58.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.14%, darker by more than 12 0.12%; by more than 24: 0.01% and 0.01%; largest 90 levels. Pixels at 0 or 255 in a channel: 3.27% (approved picture 2.19%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

1. Box [1024, 1199, 1117, 1682], 3,968 pixels. Why: STATED by recut-SW127/compose.py, not named in the notes: the edge band of the recut blade, where the blade's colours were filled in from the nearest solid blade pixel when it was cut into the delivered picture, so no take shows these pixels. It is the strip of the blade beside the pearl channel. MEASURED: takes over it: SW127 s2 SW127_s2_t5.png (hilt and picture as delivered) (disagreement median 4.4); SW127A s2 SW127A_s2_t2.png (recut blade A) (disagreement median 6.8); SW127A s3 SW127A_s3_t2.png (recut blade A) (disagreement median 10.7); detail finer than the approved size (RMS) inside the box 5.34, round it 3.30.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 20,266 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (16,404 in the second mask). The other way round is allowed: 526 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 137 pinholes and 122 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 2,172 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 3; intersection over union with the approved outline 0.9985). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % (three at the joins of the recut blade and the pearl channel, three on the heart gem, the bottom crystal and the blade), and at 3 times size on the place of the largest difference (frame x 1365, y 676):

- Same picture as the approved one in every pair: the recut blade's facets and cracks, the 28 pearls, the heart gem, the bow and the bottom crystal are in the same place, shape and colour. Nothing added, nothing missing.
- Finer: the white facet lines of the blade, the hairline cracks, the rim of each pearl, the stitching on the bow and the gem's facets are crisper. The recut blade gains most: its sections were rendered 2.2 times closer than the frame, so there the picture is sharp to the pixel.
- No doubled edges and no ghosting, also where the recut blade meets the pearl channel (the blade mask's border).
- No seam found between sections, or between the recut blade and the picture as delivered.
- No halo, no added noise.
- Not new, the approved picture's own: the bottom heart crystal has a serrated dark outline at its lower left and right (frame x 920 to 1160, y 3650 to 3690); it shows the same in the approved picture enlarged. The six places over the "largest" limit (7 pixels) are single pixels on that outline and one at the tip of the rose-gold frame (x 1365, y 676), where a near-white pixel sits beside a near-black one.

## The details sheet

1. at a join between two sections: frame box [1045, 864, 1345, 1152].
2. at a join between two sections: frame box [843, 1684, 1143, 1972].
3. at a join between two sections: frame box [882, 1382, 1182, 1670].
4. densest detail: frame box [896, 2400, 1196, 2688].
5. densest detail: frame box [920, 3388, 1220, 3676].
6. densest detail: frame box [853, 1972, 1153, 2260].

## Sections used

- SW127 s1 SW127_s1_t6.png (hilt and picture as delivered): frame box [354, 93, 1794, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.15 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- SW127 s2 SW127_s2_t5.png (hilt and picture as delivered): frame box [318, 951, 1758, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.06 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- SW127 s3 SW127_s3_t3.png (hilt and picture as delivered): frame box [360, 1809, 1800, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.41 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- SW127 s4 SW127_s4_t5.png (hilt and picture as delivered): frame box [279, 2667, 1716, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.29 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- SW127A s1 SW127A_s1_t2.png (recut blade A): frame box [648, 93, 1458, 1170], laid in at 1.0000 x 1.0000 of its own pixels; disagreement with the approved picture, median 1.39 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- SW127A s2 SW127A_s2_t2.png (recut blade A): frame box [606, 798, 1413, 1875], laid in at 1.0000 x 1.0000 of its own pixels; disagreement with the approved picture, median 1.78 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- SW127A s3 SW127A_s3_t2.png (recut blade A): frame box [483, 1500, 1293, 2580], laid in at 1.0000 x 1.0000 of its own pixels; disagreement with the approved picture, median 2.38 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
