# TR284 Spring trap great maul: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:15 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - TR284 Spring trap great maul front view at rendered resolution - 3600x6400.png` (7.0 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - TR284 Spring trap great maul front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - TR284 Spring trap great maul front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - TR284 Spring trap great maul rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 1,503,934 weapon pixels, worst channel: mean difference 0.119 levels (limit 0.3): pass; 99.9th percentile 0.92 (limit 2.5): pass; largest 8.1 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 0.83, 99.9th 10, largest 20; Lanczos mean 1.33, 99.9th 17, largest 36. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.67, 99.9th 8, largest 17; Lanczos mean 0.46, 99.9th 5, largest 12.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (39 pixels of the approved outline read just under half cover and 106 just over; the mask is at most 0.24 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 99.2% of the weapon's area (mean weight 0.990). 0.8% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.03 times. Gradient energy: 1.29 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.67 times. The takes' own detail adds 1.21 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.57, made exact only 2.15, this picture 2.64.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.24%, darker by more than 12 0.11%; by more than 24: 0.03% and 0.00%; largest 72 levels. Pixels at 0 or 255 in a channel: 0.74% (approved picture 0.25%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

None.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 33,999 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (26,675 in the second mask). The other way round is allowed: 1,093 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 586 pinholes and 73 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 3,044 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 5; intersection over union with the approved outline 0.9979). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, six crops at 100 % of this picture beside the same crops of the approved picture enlarged (three at joins between sections: the left spiral eye with the chequered head, the right side of the face with the brass plate, the striped haft with its brass collar; three on the densest detail: the dark chain with crescents over the purple wrap, the left spring with its chain and bell, the right spring).

- Same picture in all six. The spiral of the eye, the chequer lines, the teeth, the grain of the brass plate, the collar, every chain link, the crescents and the spring coils sit where they sit in the approved picture; nothing added, nothing missing.
- Finer: the spiral's rings, the chequer's gold lines, the brass plate's grain, the highlights on the chain links and the spring coils' edges are crisper.
- The purple wrap has a thin pale lilac rim against the ground in the approved picture (the cut-out's soft edge). It is the same here.
- No doubled edges, no ghosting, no seam at the three joins, no added noise.

## The details sheet

1. at a join between two sections: frame box [685, 782, 985, 1070].
2. at a join between two sections: frame box [1218, 801, 1518, 1089].
3. at a join between two sections: frame box [834, 2534, 1134, 2822].
4. densest detail: frame box [949, 2904, 1249, 3192].
5. densest detail: frame box [493, 1257, 793, 1545].
6. densest detail: frame box [1328, 1257, 1628, 1545].

## Sections used

- s1 TR284_s1_t1.png: frame box [384, 96, 1821, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.78 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 TR284_s2_t1.png: frame box [342, 954, 1782, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.01 levels (sum of three channels); refitted, then 0.98.
- s3 TR284_s3_t1.png: frame box [348, 1809, 1785, 2889], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.09 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 TR284_s4_t1.png: frame box [360, 2667, 1800, 3747], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.34 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
