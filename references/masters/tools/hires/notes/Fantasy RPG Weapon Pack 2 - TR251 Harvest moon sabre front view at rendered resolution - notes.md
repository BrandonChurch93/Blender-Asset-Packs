# TR251 Harvest moon sabre: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:15 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - TR251 Harvest moon sabre front view at rendered resolution - 3600x6400.png` (10.7 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - TR251 Harvest moon sabre front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - TR251 Harvest moon sabre front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - TR251 Harvest moon sabre rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 2,397,322 weapon pixels, worst channel: mean difference 0.118 levels (limit 0.3): pass; 99.9th percentile 0.68 (limit 2.5): pass; largest 9.2 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 0.78, 99.9th 9, largest 16; Lanczos mean 1.22, 99.9th 14, largest 29. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.51, 99.9th 7, largest 34; Lanczos mean 0.34, 99.9th 4, largest 28.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (86 pixels of the approved outline read just under half cover and 142 just over; the mask is at most 0.25 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 99.7% of the weapon's area (mean weight 0.995). 0.4% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 1.85 times. Gradient energy: 1.26 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.58 times. The takes' own detail adds 1.17 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.38, made exact only 1.85, this picture 2.16.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.14%, darker by more than 12 0.07%; by more than 24: 0.01% and 0.00%; largest 51 levels. Pixels at 0 or 255 in a channel: 0.70% (approved picture 0.31%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

None.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 36,432 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (27,440 in the second mask). The other way round is allowed: 937 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 880 pinholes and 62 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 3,728 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 0; intersection over union with the approved outline 0.9984). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, six crops at 100 % of this picture beside the same crops of the approved picture enlarged (three at joins between sections: the blade's back near the tip, the scrollwork low on the blade, the gold band with its scratches beside the moon inlay; three on the densest detail: the diamond ornament and round studs, the two star-shaped holes, the chains with the hanging stars).

- Same picture in all six. Every scroll, stud, scratch, star hole and chain link sits where it sits in the approved picture; nothing added, nothing missing.
- Finer: the edges of the gold scrolls, the scratches on the gold band, the dotted texture of the steel and the rims of the star holes are crisper.
- The chain links and hanging stars have a faint paler rim against the ground in the approved picture (the cut-out's soft edge over the glow). It is the same here, no wider and no brighter.
- No doubled edges, no ghosting, no seam at the three joins, no added noise.

## The details sheet

1. at a join between two sections: frame box [1170, 91, 1470, 379].
2. at a join between two sections: frame box [1170, 2188, 1470, 2476].
3. at a join between two sections: frame box [536, 1632, 836, 1920].
4. densest detail: frame box [867, 2232, 1167, 2520].
5. densest detail: frame box [771, 273, 1071, 561].
6. densest detail: frame box [1525, 456, 1825, 744].

## Sections used

- s1 TR251_s1_t1.png: frame box [111, 93, 1548, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.29 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 TR251_s2_t1.png: frame box [624, 93, 2064, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.94 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 TR251_s3_t1.png: frame box [99, 951, 1536, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.20 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 TR251_s4_t1.png: frame box [438, 951, 1875, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 5.69 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 TR251_s5_t1.png: frame box [186, 1809, 1623, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.78 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 TR251_s6_t1.png: frame box [531, 1809, 1968, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 5.02 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s7 TR251_s7_t1.png: frame box [324, 2667, 1761, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.27 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
