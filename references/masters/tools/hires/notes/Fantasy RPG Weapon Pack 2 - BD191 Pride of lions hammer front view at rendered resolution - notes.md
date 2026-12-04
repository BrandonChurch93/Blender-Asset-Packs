# BD191 Pride of lions hammer: front view at rendered resolution, 3600x6400

Written December 4, 2026 by `mw/hires/tools/hires.py` and `final.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - BD191 Pride of lions hammer front view at rendered resolution - 3600x6400.png` (11.3 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - BD191 Pride of lions hammer front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - BD191 Pride of lions hammer front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - BD191 Pride of lions hammer rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 2,304,172 weapon pixels, worst channel: mean difference 0.122 levels (0.1223; summed in double precision, as every mean of the lock in these notes; limit 0.3): pass; 99.9th percentile 1.48 (limit 2.5): pass; largest 9.0 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 1.03, 99.9th 9, largest 16; Lanczos mean 1.64, 99.9th 15, largest 30. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.92, 99.9th 8, largest 16; Lanczos mean 0.65, 99.9th 6, largest 13.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (40 pixels of the approved outline read just under half cover and 90 just over; the mask is at most 0.24 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 97.9% of the weapon's area (mean weight 0.975). 2.1% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.35 times. Gradient energy: 1.32 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.76 times. The takes' own detail adds 1.33 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.86, made exact only 2.60, this picture 3.46.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.37%, darker by more than 12 0.26%; by more than 24: 0.02% and 0.01%; largest 67 levels. Pixels at 0 or 255 in a channel: 0.96% (approved picture 0.37%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

1. Box [1561, 2517, 1601, 2633], 2,422 pixels. Why: UNKNOWN from the notes. MEASURED: takes over it: s4 BD191_s4_t1.png (disagreement median 34.2); s5 BD191_s5_t1.png (disagreement median 9.5); detail finer than the approved size (RMS) inside the box 9.61, round it 6.67. Seen (MEASURED by eye at 100 % and 300 %): the red and gold strands in the middle of the tassel, thin parallel lines. It does not read softer than what is round it.
2. Box [1255, 2410, 1307, 2530], 2,017 pixels. Why: UNKNOWN from the notes. MEASURED: takes over it: s4 BD191_s4_t1.png (disagreement median 31.6); s5 BD191_s5_t1.png (disagreement median 8.4); detail finer than the approved size (RMS) inside the box 8.73, round it 6.76. Seen (MEASURED by eye at 100 % and 300 %): tassel strands, thin parallel lines (the same kind as area 1). It does not read softer than what is round it.
3. Box [1452, 1578, 1557, 1638], 1,773 pixels. Why: UNKNOWN from the notes. MEASURED: takes over it: s2 BD191_s2_t1.png (disagreement median 21.6); s3 BD191_s3_t3.png (disagreement median 4.6); detail finer than the approved size (RMS) inside the box 5.41, round it 5.07. Seen (MEASURED by eye at 100 % and 300 %): the red and gold cord where it crosses the wood panel and a pearl inlay leaf; fine weave on the wood. It does not read softer than what is round it.
4. Box [1409, 1331, 1538, 1389], 1,699 pixels. Why: UNKNOWN from the notes. MEASURED: takes over it: s2 BD191_s2_t1.png (disagreement median 20.3); s3 BD191_s3_t3.png (disagreement median 3.0); detail finer than the approved size (RMS) inside the box 5.33, round it 4.24. Seen (MEASURED by eye at 100 % and 300 %): the red and gold cord and its knot over the wood panel beside the pearl band. It does not read softer than what is round it.

## Edge specks, counted, not mended (MEASURED)

- Counted on this file by `mw/hires/tools/ab.py counts`. The count changes nothing. Boxes are in the pixels of this picture. A cluster is pixels joined within a 41 px reach.
- Ground-side specks: 636 pixels more than 10 levels off, 2 more than 30 (largest 34). The test: a pixel of the true outside (ground joined edge to edge, more than 600 px) with mask value 0 or 1 of 255 that is that far outside the span between exact ground and the plain enlargement at that pixel, and also that far beyond anything the approved picture has within one frame pixel. At mask value 0: 0; at mask value 1: 636. Paler than the plain enlargement: 543 of the 636; the rest are darker.
- Largest cluster over 10: box [1698, 4350, 1699, 4484], 72 px. Over 30: box [2069, 4283, 2070, 4284], 1 px; box [1963, 6073, 1964, 6074], 1 px. Most over 30 in any one 41 px window: 1.
- The pixels of this count lie on mask value 0 or 1 of 255, all of them: the test looks nowhere else. With the mask used as cover a pixel at mask value 1 shows with 1/255 of its weight; the farthest of them (34 levels off) moves a composite by 0.13 of a level. They do not show.
- The same test at every mask value under half cover (128): 3,658 pixels over 10 (6 over 30); 17.4 % of them at mask value 1 or less, 22.1 % at 8 or less; of those over 30, 50.0 % at 8 or less. So "they lie on mask value 1 of 255 or just above" holds for the count above, not for this wider one: 77.9 % of it sits at mask values 9 to 127, on the soft edge itself, where the picture's edge is sharper than the plain enlargement (see the overshoot line under "What was gained"). With the mask used as cover such a pixel shows by its mask value's share. Not looked at one by one: what they look like is UNKNOWN beyond the looks recorded in these notes.
- Weapon side, within 2 px inside the half-cover line (86,130 px): pixels more than 60 levels from the plain enlargement: 0; more than 40: 2, in 2 clusters. Largest clusters over 40: box [1427, 642, 1428, 643], 1 px; box [1982, 829, 1983, 830], 1 px. Most in any one 41 px window: 1.
- Pixels at 0,0,0 where the plain enlargement is not 0,0,0, whole picture: 23 (this counts every such pixel, also inside dark parts where the plain enlargement is 1 to 8).
- Outline mask against the cover enlarged plainly (bicubic): slits (mask under half cover where the enlarged cover is over it) 3,152 px in 1,682 groups, 22 of 10 px or more; ridges (the other way round) 2,506 px in 1,379 groups, 9 of 10 px or more. Longest slits: box [1702, 4372, 1703, 4565], 193 px; box [2759, 3276, 2771, 3291], 19 px; box [1475, 798, 1478, 813], 17 px. Longest ridges: box [1697, 4228, 1698, 4322], 94 px; box [1697, 4125, 1698, 4204], 79 px; box [1697, 3936, 1698, 4015], 79 px.
- A saw-tooth (pure-black teeth with pale dots beside them) was found at full strength at three places only: on SW127 and BD77 (second looks) and on TR94 (its second look had named the place without calling it a fault; this count showed it to be of the same kind, agreed by eye at 500 %); those three are mended. No fourth box, ruled by the lead. At the strength of the three there is none: over all 19 no frame pixel is over 12 at the cut-out line outside the three boxes, but 2 px at SW127's rose-gold tip (largest 16.48, named in SW127's notes). MEASURED by the mend's checker (sweetheart_b_worker, `mw/hires/second/mendcheck/results/`) and by the lead's own pair count (`mw/hires/lead_try/pair_count.json`), with looks at 500 to 900 %. The same kind, weaker, is named and not mended on BD197 and TR251 (the held solve was tried there and broke the lock), and a faint form is named on TR157 and TR284; see their notes. All seven places (three mended, four named) lie at the weapon's lower end, file rows about 5,880 to 6,165. MEASURED by the lead on the approved cut-outs: six of the seven (all but SW127) are the six weapons whose cut-out is cut hardest at the lower end by share of the outline pixels in the lowest 171 frame rows, among the 17 approved, cover stepping from full straight to none within one frame pixel; the notes of those weapons carry the numbers. That is a link, not a proven cause: the cause of the saw-tooth is UNKNOWN. Why the approved cut-outs are hard at the lower end is UNKNOWN. A rule over the whole picture was tried and not taken, because it would have spent the lock's margin (BD191: largest 9.04 -> 11.92, 99.9th 1.48 -> 1.68).
- The test of record for "of the kind that was mended": pale ground-side specks over 30 together with pixels at 0,0,0 that the plain enlargement has not, at the same edge. Weapon-side pixels far from the plain enlargement alone are not the test: they also count clean sharpened lines.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 28,988 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255. The other way round is allowed: 992 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 335 pinholes and 43 loose specks of 6 pixels or fewer (MEASURED on the approved outline, at its own size). They come from the cut-out, not from this step.
- Extra file, closed for tracing = the plain mask, raised to 255 only where a closing at half cover shuts gaps up to 2 px: gaps of one or two pixels between parts of the same piece and thin slits just inside an edge, 0 of them over 200 px (none). No real opening is touched beyond its rim. MEASURED on the file: 9,874 pixels raised in 1,825 places, none lowered, none farther than 1.41 px from the plain mask at half cover; real openings (holes deeper than 2.0 px) 0 before, 0 after, each still one hole (0 bridges, 0 px, left open to keep them whole); slits 1,053 before, 0 after; new holes where the mouth of a bay was shut 4 (58 px in sum; deeper than 2.0 px: none); pieces 573 before, 28 after, 27 of them 6 px or under: drop pieces under 200 px when tracing (27 here), or use the outline curves. Thin holes kept by the rule: none. 61 raised pixels lie in clumps wider than 2 px (widest 3.0 px) where single mask pixels lie scattered on a soft edge. 0 raised pixels lie on exact ground in the picture, so "mask over 0 means weapon" is not a rule of this file. The picture itself is not changed by it.
- Made by `mw/hires/tools/closed.py` (trickster_b_worker) from the first mask in this folder and counted again on the file read back from disk (the same numbers). Boxes are x0,y0-x1,y1 in the pixels of the mask.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % (three at joins between sections: the mane at an ear, the mane beside the drum's rim, the mane's flame tips; three on the drum: the cord knot over the pearl inlay, and two rim bosses with the cord ends):

- Same picture as the approved one in every pair. Nothing added, nothing missing.
- Finer: the brushed lines of the mane, the strands of the red and gold cord and its knots, the edges of the pearl inlay, the beading on the drum's rim and the wood grain are crisper.
- No doubled edges, no ghosting, no seam found, no halo, no added noise.
- The four enlarged-only places are small (about 40 to 130 pixels a side); none lies in the pairs looked at, so they were not looked at closer.

## The details sheet

1. at a join between two sections: frame box [666, 979, 966, 1267].
2. at a join between two sections: frame box [752, 1646, 1052, 1934].
3. at a join between two sections: frame box [1275, 859, 1575, 1147].
4. densest detail: frame box [1251, 1483, 1551, 1771].
5. densest detail: frame box [1482, 1190, 1782, 1478].
6. densest detail: frame box [949, 1267, 1249, 1555].

## Sections used

- s1 BD191_s1_t1.png: frame box [339, 93, 1776, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 3.31 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 BD191_s2_t1.png: frame box [147, 951, 1584, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 5.24 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 BD191_s3_t3.png: frame box [573, 951, 2013, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.37 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 BD191_s4_t1.png: frame box [276, 1809, 1713, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 8.92 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 BD191_s5_t1.png: frame box [453, 1809, 1890, 2886], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 4.47 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 BD191_s6_t2.png: frame box [501, 2667, 1941, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.40 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
