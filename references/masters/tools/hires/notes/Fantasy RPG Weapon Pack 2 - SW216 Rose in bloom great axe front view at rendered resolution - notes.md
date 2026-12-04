# SW216 Rose in bloom great axe: front view at rendered resolution, 3600x6400

Written December 4, 2026 by `mw/hires/tools/hires.py` and `final.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - SW216 Rose in bloom great axe front view at rendered resolution - 3600x6400.png` (9.8 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - SW216 Rose in bloom great axe front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - SW216 Rose in bloom great axe front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - SW216 Rose in bloom great axe rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 1,999,426 weapon pixels, worst channel: mean difference 0.122 levels (0.1219; summed in double precision, as every mean of the lock in these notes; limit 0.3): pass; 99.9th percentile 1.36 (limit 2.5): pass; largest 6.4 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 0.99, 99.9th 9, largest 15; Lanczos mean 1.55, 99.9th 15, largest 32. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.73, 99.9th 8, largest 17; Lanczos mean 0.50, 99.9th 5, largest 11.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (30 pixels of the approved outline read just under half cover and 107 just over; the mask is at most 0.20 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 98.7% of the weapon's area (mean weight 0.984). 1.3% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.24 times. Gradient energy: 1.28 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.75 times. The takes' own detail adds 1.28 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.75, made exact only 2.42, this picture 3.05.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.29%, darker by more than 12 0.16%; by more than 24: 0.02% and 0.01%; largest 64 levels. Pixels at 0 or 255 in a channel: 1.74% (approved picture 1.03%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

None.

## Edge specks, counted, not mended (MEASURED)

- Counted on this file by `mw/hires/tools/ab.py counts`. The count changes nothing. Boxes are in the pixels of this picture. A cluster is pixels joined within a 41 px reach.
- Ground-side specks: 506 pixels more than 10 levels off, 0 more than 30 (largest 30). The test: a pixel of the true outside (ground joined edge to edge, more than 600 px) with mask value 0 or 1 of 255 that is that far outside the span between exact ground and the plain enlargement at that pixel, and also that far beyond anything the approved picture has within one frame pixel. At mask value 0: 0; at mask value 1: 506. Paler than the plain enlargement: 10 of the 506; the rest are darker.
- Largest cluster over 10: box [242, 1342, 416, 1856], 79 px. Over 30: none. Most over 30 in any one 41 px window: 0.
- The pixels of this count lie on mask value 0 or 1 of 255, all of them: the test looks nowhere else. With the mask used as cover a pixel at mask value 1 shows with 1/255 of its weight; the farthest of them (30 levels off) moves a composite by 0.12 of a level. They do not show.
- The same test at every mask value under half cover (128): 1,676 pixels over 10 (3 over 30); 30.2 % of them at mask value 1 or less, 37.3 % at 8 or less; of those over 30, 0.0 % at 8 or less. So "they lie on mask value 1 of 255 or just above" holds for the count above, not for this wider one: 62.7 % of it sits at mask values 9 to 127, on the soft edge itself, where the picture's edge is sharper than the plain enlargement (see the overshoot line under "What was gained"). With the mask used as cover such a pixel shows by its mask value's share. Not looked at one by one: what they look like is UNKNOWN beyond the looks recorded in these notes.
- Weapon side, within 2 px inside the half-cover line (86,411 px): pixels more than 60 levels from the plain enlargement: 0; more than 40: 11, in 6 clusters. Largest clusters over 40: box [1572, 4262, 1583, 4271], 5 px; box [1724, 1060, 1726, 1061], 2 px; box [2490, 1027, 2491, 1028], 1 px; box [1414, 1030, 1415, 1031], 1 px; box [1682, 1482, 1683, 1483], 1 px. Most in any one 41 px window: 5.
- Pixels at 0,0,0 where the plain enlargement is not 0,0,0, whole picture: 0 (this counts every such pixel, also inside dark parts where the plain enlargement is 1 to 8).
- Outline mask against the cover enlarged plainly (bicubic): slits (mask under half cover where the enlarged cover is over it) 3,100 px in 1,645 groups, 18 of 10 px or more; ridges (the other way round) 2,104 px in 1,297 groups, 4 of 10 px or more. Longest slits: box [1722, 3600, 1723, 3627], 27 px; box [1722, 3525, 1723, 3547], 22 px; box [482, 1251, 493, 1263], 17 px. Longest ridges: box [2403, 777, 2405, 792], 16 px; box [1802, 1360, 1803, 1375], 15 px; box [1682, 4316, 1684, 4323], 10 px.
- A saw-tooth (pure-black teeth with pale dots beside them) was found at full strength at three places only: on SW127 and BD77 (second looks) and on TR94 (its second look had named the place without calling it a fault; this count showed it to be of the same kind, agreed by eye at 500 %); those three are mended. No fourth box, ruled by the lead. At the strength of the three there is none: over all 19 no frame pixel is over 12 at the cut-out line outside the three boxes, but 2 px at SW127's rose-gold tip (largest 16.48, named in SW127's notes). MEASURED by the mend's checker (sweetheart_b_worker, `mw/hires/second/mendcheck/results/`) and by the lead's own pair count (`mw/hires/lead_try/pair_count.json`), with looks at 500 to 900 %. The same kind, weaker, is named and not mended on BD197 and TR251 (the held solve was tried there and broke the lock), and a faint form is named on TR157 and TR284; see their notes. All seven places (three mended, four named) lie at the weapon's lower end, file rows about 5,880 to 6,165. MEASURED by the lead on the approved cut-outs: six of the seven (all but SW127) are the six weapons whose cut-out is cut hardest at the lower end by share of the outline pixels in the lowest 171 frame rows, among the 17 approved, cover stepping from full straight to none within one frame pixel; the notes of those weapons carry the numbers. That is a link, not a proven cause: the cause of the saw-tooth is UNKNOWN. Why the approved cut-outs are hard at the lower end is UNKNOWN. A rule over the whole picture was tried and not taken, because it would have spent the lock's margin (BD191: largest 9.04 -> 11.92, 99.9th 1.48 -> 1.68).
- The test of record for "of the kind that was mended": pale ground-side specks over 30 together with pixels at 0,0,0 that the plain enlargement has not, at the same edge. Weapon-side pixels far from the plain enlargement alone are not the test: they also count clean sharpened lines.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 29,044 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255. The other way round is allowed: 773 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 314 pinholes and 25 loose specks of 6 pixels or fewer (MEASURED on the approved outline, at its own size). They come from the cut-out, not from this step.
- Extra file, closed for tracing = the plain mask, raised to 255 only where a closing at half cover shuts gaps up to 2 px: gaps of one or two pixels between parts of the same piece and thin slits just inside an edge, 0 of them over 200 px (none). No real opening is touched beyond its rim. MEASURED on the file: 8,201 pixels raised in 1,869 places, none lowered, none farther than 1.41 px from the plain mask at half cover; real openings (holes deeper than 2.0 px) 4 before, 4 after, each still one hole (0 bridges, 0 px, left open to keep them whole); slits 1,228 before, 0 after; new holes where the mouth of a bay was shut 3 (41 px in sum; deeper than 2.0 px: none); pieces 357 before, 35 after, 31 of them 6 px or under: drop pieces under 200 px when tracing (34 here), or use the outline curves. Thin holes kept by the rule: none. 35 raised pixels lie in clumps wider than 2 px (widest 3.0 px) where single mask pixels lie scattered on a soft edge. 1 raised pixels lie on exact ground in the picture, so "mask over 0 means weapon" is not a rule of this file. The picture itself is not changed by it.
- Made by `mw/hires/tools/closed.py` (trickster_b_worker) from the first mask in this folder and counted again on the file read back from disk (the same numbers). Boxes are x0,y0-x1,y1 in the pixels of the mask.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % (three at joins between sections: the rose-gold heart beside the crystal petals, a petal's edge, the blade's rim with a petal; three on the petals' rims, the small engraved leaves and the facets inside the crystal):

- Same picture as the approved one in every pair. Nothing added, nothing missing.
- Finer: the rims and inner edges of the crystal petals, the sparkle grain along the petals' dark pink edges, the facet edges inside the crystal, the small engraved leaves and the brushed lines on the rose-gold heart are crisper.
- No doubled edges, no ghosting, no seam found, no halo, no added noise.

## The details sheet

1. at a join between two sections: frame box [1030, 964, 1330, 1252].
2. at a join between two sections: frame box [656, 854, 956, 1142].
3. at a join between two sections: frame box [147, 844, 447, 1132].
4. densest detail: frame box [1640, 801, 1940, 1089].
5. densest detail: frame box [1338, 849, 1638, 1137].
6. densest detail: frame box [1587, 1296, 1887, 1584].

## Sections used

- s1 SW216_s1_t1.png: frame box [87, 93, 1524, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.39 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 SW216_s2_t1.png: frame box [636, 93, 2073, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 3.30 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 SW216_s3_t1.png: frame box [87, 951, 1524, 2028], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 3.10 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 SW216_s4_t1.png: frame box [636, 951, 2073, 2028], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 3.53 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 SW216_s5_t1.png: frame box [360, 1809, 1797, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.98 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 SW216_s6_t1.png: frame box [279, 2667, 1716, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.76 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
