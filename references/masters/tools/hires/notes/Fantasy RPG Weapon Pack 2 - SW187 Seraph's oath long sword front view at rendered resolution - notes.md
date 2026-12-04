# SW187 Seraph's oath long sword: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:15 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - SW187 Seraph's oath long sword front view at rendered resolution - 3600x6400.png` (6.5 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - SW187 Seraph's oath long sword front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - SW187 Seraph's oath long sword front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - SW187 Seraph's oath long sword rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 1,333,354 weapon pixels, worst channel: mean difference 0.118 levels (limit 0.3): pass; 99.9th percentile 0.72 (limit 2.5): pass; largest 5.9 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 1.04, 99.9th 9, largest 18; Lanczos mean 1.61, 99.9th 17, largest 37. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.87, 99.9th 10, largest 18; Lanczos mean 0.61, 99.9th 6, largest 12.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9998 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (57 pixels of the approved outline read just under half cover and 154 just over; the mask is at most 0.24 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 99.6% of the weapon's area (mean weight 0.994). 0.4% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.11 times. Gradient energy: 1.27 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.63 times. The takes' own detail adds 1.30 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.58, made exact only 2.14, this picture 2.88.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.38%, darker by more than 12 0.28%; by more than 24: 0.06% and 0.03%; largest 57 levels. Pixels at 0 or 255 in a channel: 0.96% (approved picture 0.53%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

None.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 38,985 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (32,841 in the second mask). The other way round is allowed: 1,596 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 898 pinholes and 88 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 3,652 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 6; intersection over union with the approved outline 0.9971). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % and on three further places at 2 and 4 times size (the blade's left edge near frame x 1002, y 473; the tip of the fourth window; the wing feathers):

- Same picture as the approved one in every pair: same shapes, same parts, same colours. Nothing added, nothing missing.
- Finer: the rims of the feathers, the bevels of the windows, the gold lines along the blade and the speckle in the crystal are crisper; the enlarged approved picture is soft beside it.
- No doubled edges and no ghosting, at the three joins between sections or anywhere else looked at.
- No seam: I could not find where one section ends and the next begins.
- No halo round the weapon. The thin dark line along parts of the outline is in the takes and in the approved picture (there it is softer); it is not new.
- No added noise on the plain white enamel or on the ground.
- The outline of the approved cut-out is rough at the pixel level in places (single pixels of low cover just inside the edge). It shows in the outline mask as a slightly ragged edge; the extra mask closed for tracing is smoother.

## The details sheet

1. at a join between two sections: frame box [747, 2558, 1047, 2846].
2. at a join between two sections: frame box [891, 1713, 1191, 2001].
3. at a join between two sections: frame box [891, 777, 1191, 1065].
4. densest detail: frame box [493, 2222, 793, 2510].
5. densest detail: frame box [978, 484, 1278, 772].
6. densest detail: frame box [1064, 2529, 1364, 2817].

## Sections used

- s1 SW187_s1_t1.png: frame box [366, 96, 1806, 1176], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.41 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 SW187_s2_t1.png: frame box [360, 954, 1800, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.04 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 SW187_s3_t3.png: frame box [288, 1809, 1728, 2889], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.81 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 SW187_s4_t1.png: frame box [432, 1809, 1872, 2889], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.51 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 SW187_s5_t1.png: frame box [360, 2667, 1800, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.92 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
