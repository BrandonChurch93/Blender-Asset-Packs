# BD197 Cathedral bell flail: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:15 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - BD197 Cathedral bell flail front view at rendered resolution - 3600x6400.png` (12.5 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - BD197 Cathedral bell flail front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - BD197 Cathedral bell flail front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - BD197 Cathedral bell flail rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 2,372,828 weapon pixels, worst channel: mean difference 0.130 levels (limit 0.3): pass; 99.9th percentile 1.88 (limit 2.5): pass; largest 10.5 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 1.38, 99.9th 10, largest 18; Lanczos mean 2.19, 99.9th 18, largest 37. The approved picture plainly enlarged and reduced the same way: bicubic mean 1.23, 99.9th 11, largest 24; Lanczos mean 0.86, 99.9th 7, largest 15.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (66 pixels of the approved outline read just under half cover and 143 just over; the mask is at most 0.27 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 93.5% of the weapon's area (mean weight 0.926). 6.6% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.19 times. Gradient energy: 1.33 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.79 times. The takes' own detail adds 1.22 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 2.57, made exact only 3.61, this picture 4.48.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.87%, darker by more than 12 0.37%; by more than 24: 0.12% and 0.03%; largest 74 levels. Pixels at 0 or 255 in a channel: 0.98% (approved picture 0.21%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

1. Box [817, 730, 895, 942], 5,698 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: takes over it: s1 BD197_s1_t1.png (disagreement median 34.2); s2 BD197_s2_t1.png (disagreement median 7.9); detail finer than the approved size (RMS) inside the box 8.58, round it 5.25. Seen (MEASURED by eye at 100 % and 300 %): an engraved strap over the wooden beam: a dense scroll on a dark ground. The scroll reads as light blobs and short strokes, as in the approved picture; its lines cannot be followed one by one. Not softer than the strap round it.
2. Box [222, 1115, 331, 1224], 5,426 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: takes over it: s1 BD197_s1_t1.png (disagreement median 60.5); s3 BD197_s3_t1.png (disagreement median 9.1); detail finer than the approved size (RMS) inside the box 7.52, round it 6.05. Seen (MEASURED by eye at 100 % and 300 %): the rope knot: twisted strands, each strand readable. It does not read softer than what is round it.
3. Box [1061, 751, 1136, 933], 5,417 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: takes over it: s1 BD197_s1_t1.png (disagreement median 42.9); s2 BD197_s2_t1.png (disagreement median 8.7); detail finer than the approved size (RMS) inside the box 8.90, round it 5.48. Seen (MEASURED by eye at 100 % and 300 %): the second engraved strap: the same dense scroll, blobs and short strokes. Not softer than the strap round it.
4. Box [588, 1380, 665, 1530], 4,292 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: takes over it: s3 BD197_s3_t1.png (disagreement median 7.9); s4 BD197_s4_t1.png (disagreement median 50.7); detail finer than the approved size (RMS) inside the box 8.57, round it 6.67. Seen (MEASURED by eye at 100 % and 300 %): between the two lion heads on the collar: fine fur strokes. It does not read softer than what is round it.
5. Box [1202, 623, 1318, 696], 4,153 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: takes over it: s1 BD197_s1_t1.png (disagreement median 51.2); s2 BD197_s2_t1.png (disagreement median 9.7); detail finer than the approved size (RMS) inside the box 9.07, round it 8.89. Seen (MEASURED by eye at 100 % and 300 %): the top lion's mane, fine wavy locks. It does not read softer than what is round it.
6. Box [1295, 751, 1363, 854], 2,605 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: takes over it: s1 BD197_s1_t1.png (disagreement median 46.1); s2 BD197_s2_t1.png (disagreement median 8.7); detail finer than the approved size (RMS) inside the box 9.96, round it 7.29. Seen (MEASURED by eye at 100 % and 300 %): the top lion's mane behind the jaw, fine locks. It does not read softer than what is round it.
7. Box [1027, 957, 1083, 1048], 2,545 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: takes over it: s1 BD197_s1_t1.png (disagreement median 75.8); s2 BD197_s2_t1.png (disagreement median 9.6); s3 BD197_s3_t1.png (disagreement median 81.1); s4 BD197_s4_t1.png (disagreement median 88.9); detail finer than the approved size (RMS) inside the box 10.72, round it 4.72. Seen (MEASURED by eye at 100 % and 300 %): the lower end of an engraved strap: the same dense scroll. Not softer than the strap round it.
8. Box [630, 1525, 680, 1610], 2,092 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: takes over it: s3 BD197_s3_t1.png (disagreement median 9.2); s4 BD197_s4_t1.png (disagreement median 70.9); detail finer than the approved size (RMS) inside the box 9.52, round it 6.15. Seen (MEASURED by eye at 100 % and 300 %): fur under the lion's jaw above the collar ring, fine strokes. It does not read softer than what is round it.
9. Box [1298, 625, 1356, 703], 2,030 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: takes over it: s1 BD197_s1_t1.png (disagreement median 64.5); s2 BD197_s2_t1.png (disagreement median 9.7); detail finer than the approved size (RMS) inside the box 8.62, round it 8.31. Seen (MEASURED by eye at 100 % and 300 %): the top lion's ear and the locks round it. It does not read softer than what is round it.
10. Box [163, 2166, 213, 2235], 1,837 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: takes over it: s5 BD197_s5_t1.png (disagreement median 9.8); detail finer than the approved size (RMS) inside the box 10.70, round it 8.77. Seen (MEASURED by eye at 100 % and 300 %): the ball of the rope tassel: fine woven strands. It does not read softer than what is round it.
11. Box [1322, 1458, 1352, 1583], 1,820 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: takes over it: s3 BD197_s3_t1.png (disagreement median 9.2); s4 BD197_s4_t1.png (disagreement median 55.0); detail finer than the approved size (RMS) inside the box 9.71, round it 6.26. Seen (MEASURED by eye at 100 % and 300 %): the cheek fur of the right lion head on the collar. It does not read softer than what is round it.
12. Box [1183, 710, 1243, 777], 1,774 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: takes over it: s1 BD197_s1_t1.png (disagreement median 61.6); s2 BD197_s2_t1.png (disagreement median 8.9); detail finer than the approved size (RMS) inside the box 11.01, round it 8.47. Seen (MEASURED by eye at 100 % and 300 %): the lower locks of the top lion's mane on the stippled body. It does not read softer than what is round it.
13. Box [1572, 915, 1584, 1096], 1,701 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: takes over it: s1 BD197_s1_t1.png (disagreement median 16.9); s2 BD197_s2_t1.png (disagreement median 12.2); s3 BD197_s3_t1.png (disagreement median 17.7); s4 BD197_s4_t1.png (disagreement median 15.7); detail finer than the approved size (RMS) inside the box 8.90, round it 3.58. Seen (MEASURED by eye at 100 % and 300 %): a 12-pixel-wide strip: the left edge of the brass end cap against the wood, a straight double line. It does not read softer than what is round it.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 45,851 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (36,193 in the second mask). The other way round is allowed: 1,307 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 579 pinholes and 226 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 5,023 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 1; intersection over union with the approved outline 0.9978). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % (three at joins between sections: the leaf band at the bell's lip, the yoke's straps with the bell's crown, the raised music stave with three notes; three on the lion on the yoke, the rope tassel and the lion mask on the bell):

- Same picture as the approved one in every pair. Nothing added, nothing missing. The notes on the stave keep their shapes.
- Finer: the lion's mane and face, the leaf band, the stipple on the straps, the strands of the rope tassel and the lion mask's fur and teeth are crisper.
- No doubled edges, no ghosting, no seam found, no halo, no added noise.
- This weapon has the most enlarged-only places so far (13 of 40x40 or more, 6.5 % of the weapon). They sit in dense engraving, where the take differs from the approved picture by a little more than the tolerance. None stood out in the pairs looked at; they were not each looked at closer.

## The details sheet

1. at a join between two sections: frame box [718, 1958, 1018, 2246].
2. at a join between two sections: frame box [776, 912, 1076, 1200].
3. at a join between two sections: frame box [1069, 1713, 1369, 2001].
4. densest detail: frame box [526, 614, 826, 902].
5. densest detail: frame box [152, 2083, 452, 2371].
6. densest detail: frame box [814, 1238, 1114, 1526].

## Sections used

- s1 BD197_s1_t1.png: frame box [159, 225, 1599, 1302], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 10.06 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 BD197_s2_t1.png: frame box [477, 225, 1914, 1302], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.75 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 BD197_s3_t1.png: frame box [141, 996, 1578, 2073], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.34 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 BD197_s4_t1.png: frame box [477, 996, 1914, 2073], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 10.45 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 BD197_s5_t1.png: frame box [27, 1767, 1464, 2844], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 7.44 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 BD197_s6_t1.png: frame box [570, 1767, 2007, 2844], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.90 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s7 BD197_s7_t1.png: frame box [27, 2538, 1464, 3615], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 14.74 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s8 BD197_s8_t1.png: frame box [696, 2538, 2133, 3615], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.02 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
