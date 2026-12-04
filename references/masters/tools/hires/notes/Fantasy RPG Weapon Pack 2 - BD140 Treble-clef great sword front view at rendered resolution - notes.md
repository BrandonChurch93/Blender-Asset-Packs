# BD140 Treble-clef great sword: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:15 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - BD140 Treble-clef great sword front view at rendered resolution - 3600x6400.png` (4.3 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - BD140 Treble-clef great sword front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - BD140 Treble-clef great sword front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - BD140 Treble-clef great sword rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 913,414 weapon pixels, worst channel: mean difference 0.146 levels (limit 0.3): pass; 99.9th percentile 2.36 (limit 2.5): pass; largest 7.8 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 1.23, 99.9th 11, largest 22; Lanczos mean 2.04, 99.9th 19, largest 38. The approved picture plainly enlarged and reduced the same way: bicubic mean 1.20, 99.9th 12, largest 21; Lanczos mean 0.89, 99.9th 8, largest 16.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9998 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (49 pixels of the approved outline read just under half cover and 98 just over; the mask is at most 0.22 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 89.1% of the weapon's area (mean weight 0.884). 10.9% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.23 times. Gradient energy: 1.36 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.84 times. The takes' own detail adds 1.21 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 2.62, made exact only 3.78, this picture 4.71.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.84%, darker by more than 12 1.47%; by more than 24: 0.09% and 0.22%; largest 74 levels. Pixels at 0 or 255 in a channel: 3.10% (approved picture 2.03%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

1. Box [1142, 260, 1246, 1059], 13,842 pixels. Why: STATED in the weapon's notes: section 1 failed its own measure when the sections were made (accepted by the lead's eye), so its take is not used; the second take over it does not agree closely enough here. MEASURED: takes over it: s1 BD140_s1_t1.png (disagreement median 3.8, section failed its measure); s2 BD140_s2_t1.png (disagreement median 6.9); detail finer than the approved size (RMS) inside the box 3.68, round it 4.80. Seen (MEASURED by eye at 100 % and 300 %): the right half of the upper blade, a strip 104 wide and 800 tall: flat grey metal, the right staff lines with three note heads, the yellow glow line with its red border. It reads a little softer than the same blade lower down and than the left half (MEASURED 3.7 against 4.8), mostly in the faint brushed grain of the metal. The lines and note heads are clean. There is little here to resolve.
2. Box [1095, 1955, 1421, 2047], 10,329 pixels. Why: STATED in the weapon's notes: section 3 failed its own measure, so its take is not used; the other take over it disagrees (median 30.9). MEASURED: takes over it: s2 BD140_s2_t1.png (disagreement median 30.9); s3 BD140_s3_t1.png (disagreement median 8.5, section failed its measure); detail finer than the approved size (RMS) inside the box 7.91, round it 5.94. Seen (MEASURED by eye at 100 % and 300 %): MEASURED by numbers only, not looked at one by one: fine detail inside is not below what is round it (7.9 against 5.9).
3. Box [911, 1812, 966, 1991], 3,629 pixels. Why: STATED in the weapon's notes: section 3 failed its own measure, so its take is not used; the other take over it does not agree closely enough here. MEASURED: takes over it: s2 BD140_s2_t1.png (disagreement median 9.5); s3 BD140_s3_t1.png (disagreement median 44.5, section failed its measure); detail finer than the approved size (RMS) inside the box 10.16, round it 6.05. Seen (MEASURED by eye at 100 % and 300 %): MEASURED by numbers only: fine detail inside is not below what is round it (10.2 against 6.1).
4. Box [1443, 2125, 1490, 2218], 2,493 pixels. Why: STATED in the weapon's notes: section 3 failed its own measure, so its take is not used. MEASURED: takes over it: s3 BD140_s3_t1.png (disagreement median 10.9, section failed its measure); detail finer than the approved size (RMS) inside the box 10.71, round it 7.90. Seen (MEASURED by eye at 100 % and 300 %): MEASURED by numbers only: fine detail inside is not below what is round it (10.7 against 7.9).
5. Box [869, 2058, 931, 2152], 1,989 pixels. Why: STATED in the weapon's notes: section 3 failed its own measure, so its take is not used. MEASURED: takes over it: s3 BD140_s3_t1.png (disagreement median 8.8, section failed its measure); detail finer than the approved size (RMS) inside the box 7.22, round it 6.40. Seen (MEASURED by eye at 100 % and 300 %): MEASURED by numbers only: fine detail inside is not below what is round it (7.2 against 6.4).

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 23,237 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (19,074 in the second mask). The other way round is allowed: 722 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 494 pinholes and 72 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 3,877 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 2; intersection over union with the approved outline 0.9956). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, six crops at 100 % of this picture beside the same crops of the approved picture enlarged (blade with the staff lines and notes at two section joins and once more lower down, the grip, collar and pommel ball at a join, the tassel, the engraved guard ring).

- Same picture in all six. The staff lines, the three note heads, the engraved scrolls and dots on the guard ring, the leather grain of the grip and the tassel strands sit where they sit in the approved picture; only their edges are crisper.
- The thin white, red and yellow glow lines along the blade are narrower and brighter than in the enlarged picture. That is the edge sharpening named below, strongest on this weapon. No coloured fringe beside them.
- The blade's outer edge is feathered and streaky in the approved picture (a soft, partly see-through edge). It is the same here, a little more defined. Not a doubled edge.
- No doubled edges, no ghosting, no halos, no seam at the two section joins, no added noise. Nothing that is not in the approved picture.
- The blade above the guard (sections 1 and 3 failed their measure when the sections were made) is enlarged-only: it is as clean as the rest but carries no rendered detail. It is flat metal with a few lines, so little is lost there.

## The details sheet

1. at a join between two sections: frame box [973, 878, 1273, 1166].
2. at a join between two sections: frame box [968, 1737, 1268, 2025].
3. at a join between two sections: frame box [1035, 2577, 1335, 2865].
4. densest detail: frame box [906, 3384, 1206, 3672].
5. densest detail: frame box [1227, 2040, 1527, 2328].
6. densest detail: frame box [992, 1209, 1292, 1497].

## Sections used

- s1 BD140_s1_t1.png: frame box [738, 93, 1545, 1173], laid in at 1.0000 x 1.0000 of its own pixels; disagreement with the approved picture, median 3.39 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 BD140_s2_t1.png: frame box [315, 951, 1752, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.81 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 BD140_s3_t1.png: frame box [426, 1809, 1863, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.75 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 BD140_s4_t3.png: frame box [480, 2667, 1917, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.30 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
