# TR287 Carousel charger war axe: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:15 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe front view at rendered resolution - 3600x6400.png` (10.9 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 2,228,672 weapon pixels, worst channel: mean difference 0.128 levels (limit 0.3): pass; 99.9th percentile 1.88 (limit 2.5): pass; largest 10.6 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 0.95, 99.9th 10, largest 19; Lanczos mean 1.58, 99.9th 18, largest 34. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.85, 99.9th 10, largest 26; Lanczos mean 0.60, 99.9th 7, largest 19.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (81 pixels of the approved outline read just under half cover and 152 just over; the mask is at most 0.21 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 96.9% of the weapon's area (mean weight 0.965). 3.1% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.45 times. Gradient energy: 1.38 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.91 times. The takes' own detail adds 1.28 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.88, made exact only 2.72, this picture 3.47.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.43%, darker by more than 12 0.28%; by more than 24: 0.07% and 0.02%; largest 69 levels. Pixels at 0 or 255 in a channel: 1.01% (approved picture 0.47%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

1. Box [592, 1760, 804, 1872], 6,631 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: the takes over it do not agree with the approved picture closely enough in the fine engraving. MEASURED: takes over it: s2 TR287_s2_t1.png (disagreement median 7.5); s3 TR287_s3_t1.png (disagreement median 26.3); s4 TR287_s4_t2.png (disagreement median 10.8); s5 TR287_s5_t2.png (disagreement median 13.2); detail finer than the approved size (RMS) inside the box 7.12, round it 5.69. Seen (MEASURED by eye at 100 % and 300 %): engraved gold scrollwork on the left blade: a leaf-shaped panel with bright flecks on a stippled ground. It does not read softer than what is round it.
2. Box [623, 1566, 767, 1660], 5,576 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: the takes over it do not agree with the approved picture closely enough in the fine engraving. MEASURED: takes over it: s2 TR287_s2_t1.png (disagreement median 7.5); s3 TR287_s3_t1.png (disagreement median 38.8); detail finer than the approved size (RMS) inside the box 7.93, round it 4.92. Seen (MEASURED by eye at 100 % and 300 %): MEASURED by numbers only, not looked at one by one: engraved gold scrollwork on the left blade; fine detail inside is not below what is round it (7.9 against 4.9).
3. Box [404, 1536, 582, 1673], 5,558 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: the takes over it do not agree with the approved picture closely enough in the fine engraving. MEASURED: takes over it: s2 TR287_s2_t1.png (disagreement median 3.0); detail finer than the approved size (RMS) inside the box 6.45, round it 5.15. Seen (MEASURED by eye at 100 % and 300 %): an engraved gold band between two stars on the left blade: bright flecks on a stippled ground. It does not read softer than what is round it.
4. Box [585, 1893, 731, 2002], 4,053 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: the takes over it do not agree with the approved picture closely enough in the fine engraving. MEASURED: takes over it: s2 TR287_s2_t1.png (disagreement median 15.7); s3 TR287_s3_t1.png (disagreement median 29.5); s4 TR287_s4_t2.png (disagreement median 4.0); s5 TR287_s5_t2.png (disagreement median 13.6); detail finer than the approved size (RMS) inside the box 7.90, round it 5.51. Seen (MEASURED by eye at 100 % and 300 %): MEASURED by numbers only: engraved gold scrollwork on the left blade; fine detail inside is not below what is round it (7.9 against 5.5).
5. Box [400, 1921, 508, 1998], 3,050 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: the takes over it do not agree with the approved picture closely enough in the fine engraving. MEASURED: takes over it: s2 TR287_s2_t1.png (disagreement median 42.1); s4 TR287_s4_t2.png (disagreement median 7.9); s5 TR287_s5_t2.png (disagreement median 38.6); detail finer than the approved size (RMS) inside the box 8.45, round it 6.27. Seen (MEASURED by eye at 100 % and 300 %): MEASURED by numbers only: engraved gold scrollwork on the left blade; fine detail inside is not below what is round it (8.5 against 6.3).
6. Box [1203, 2890, 1233, 3010], 2,246 pixels. Why: STATED in the weapon's notes: section 6 (grip and end bell) failed its own measure in all three takes, on tone, so its take is not used. MEASURED: takes over it: s6 TR287_s6_t3.png (disagreement median 9.7, section failed its measure); detail finer than the approved size (RMS) inside the box 5.62, round it 5.37. Seen (MEASURED by eye at 100 % and 300 %): MEASURED by numbers only: a 30-pixel-wide strip on the purple and black grip wrap; fine detail inside is level with what is round it (5.6 against 5.4).
7. Box [431, 2175, 490, 2251], 1,971 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: the takes over it do not agree with the approved picture closely enough in the fine engraving. MEASURED: takes over it: s4 TR287_s4_t2.png (disagreement median 8.7); s5 TR287_s5_t2.png (disagreement median 38.7); detail finer than the approved size (RMS) inside the box 7.18, round it 3.41. Seen (MEASURED by eye at 100 % and 300 %): a small engraved leaf at the lower point of the left blade, stippled with bright dots. It does not read softer than what is round it.
8. Box [334, 1954, 396, 2003], 1,664 pixels. Why: UNKNOWN from the notes (they name no mend, kept place or failed section here). MEASURED: the takes over it do not agree with the approved picture closely enough in the fine engraving. MEASURED: takes over it: s2 TR287_s2_t1.png (disagreement median 40.7); s4 TR287_s4_t2.png (disagreement median 10.1); s5 TR287_s5_t2.png (disagreement median 38.1); detail finer than the approved size (RMS) inside the box 8.45, round it 6.56. Seen (MEASURED by eye at 100 % and 300 %): MEASURED by numbers only: engraved gold scrollwork on the left blade; fine detail inside is not below what is round it (8.5 against 6.6).

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 41,269 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (33,632 in the second mask). The other way round is allowed: 1,232 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 1034 pinholes and 100 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 4,256 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 9; intersection over union with the approved outline 0.9980). The picture itself is not changed by it.

## What I saw at full size

MEASURED by eye, six crops at 100 % of this picture beside the same crops of the approved picture enlarged (three at joins between sections: the engraved gold scrollwork of the left blade, the horse's head with two stars, the jester engraving and the purple strap, the gold and purple mane; three on the densest detail: the engraved band with the gold star on the left blade, the purple and black grip wrap, the three engraved collar rings).

- Same picture in all six. The engraved scrolls and their bright flecks, the stars, the jester's cap and collar lines, the strap, the bell loops, the mane's strands, the weave of the grip wrap and the engraving on the collar rings sit where they sit in the approved picture; nothing added, nothing missing.
- Finer: the edges of the gold bands, the bright flecks in the engraving, the stars' ridges and the weave of the wrap are crisper. The engraving itself is not more readable than in the approved picture: it is flecks and short strokes in both.
- No doubled edges, no ghosting, no seam at the three joins, no halo, no added noise.

## The details sheet

1. at a join between two sections: frame box [579, 1704, 879, 1992].
2. at a join between two sections: frame box [1107, 1704, 1407, 1992].
3. at a join between two sections: frame box [1309, 888, 1609, 1176].
4. densest detail: frame box [277, 1862, 577, 2150].
5. densest detail: frame box [1026, 3110, 1326, 3398].
6. densest detail: frame box [1170, 2049, 1470, 2337].

## Sections used

- s1 TR287_s1_t1.png: frame box [312, 93, 1749, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.88 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 TR287_s2_t1.png: frame box [96, 951, 1533, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 5.37 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 TR287_s3_t1.png: frame box [627, 951, 2064, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.19 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 TR287_s4_t2.png: frame box [96, 1809, 1533, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 7.69 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 TR287_s5_t2.png: frame box [297, 1809, 1734, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 3.17 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 TR287_s6_t3.png: frame box [441, 2667, 1878, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.71 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
