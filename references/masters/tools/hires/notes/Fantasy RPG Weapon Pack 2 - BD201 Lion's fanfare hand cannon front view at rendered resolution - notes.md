# BD201 Lion's fanfare hand cannon: front view at rendered resolution, 6400x3600

Written December 4, 2026 by `mw/hires/tools/hires.py` and `final.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (3840x2160) with its own rendered detail put back at the size it was rendered: 6400x3600, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - BD201 Lion's fanfare hand cannon front view at rendered resolution - 6400x3600.png` (10.8 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - BD201 Lion's fanfare hand cannon front view outline mask - 6400x3600.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - BD201 Lion's fanfare hand cannon front view outline mask closed for tracing - 6400x3600.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - BD201 Lion's fanfare hand cannon rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 6400x3600: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 2,250,696 weapon pixels, worst channel: mean difference 0.120 levels (0.1198; summed in double precision, as every mean of the lock in these notes; limit 0.3): pass; 99.9th percentile 1.04 (limit 2.5): pass; largest 8.0 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 1.11, 99.9th 10, largest 18; Lanczos mean 1.73, 99.9th 17, largest 31. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.81, 99.9th 9, largest 25; Lanczos mean 0.52, 99.9th 6, largest 18.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (92 pixels of the approved outline read just under half cover and 115 just over; the mask is at most 0.25 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 98.0% of the weapon's area (mean weight 0.977). 2.0% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 1.94 times. Gradient energy: 1.29 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.63 times. The takes' own detail adds 1.19 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 2.05, made exact only 2.76, this picture 3.31.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.38%, darker by more than 12 0.22%; by more than 24: 0.04% and 0.01%; largest 61 levels. Pixels at 0 or 255 in a channel: 1.07% (approved picture 0.66%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

1. Box [1653, 384, 1719, 447], 3,253 pixels. Why: STATED in the weapon's notes: the small pale ball beside the third valve keeps the close-up's own pixels (the notes give 52x33 pixels); section 3 changed it. MEASURED: takes over it: s3 BD201_s3_t3.png (disagreement median 19.1, section failed its measure); detail finer than the approved size (RMS) inside the box 2.07, round it 2.94.
2. Box [1198, 231, 1234, 314], 2,670 pixels. Why: STATED in the weapon's notes: the left valve stem; the close-up's own pixels stay there (keep_base), because the cut-out was mended after the sections were rendered. MEASURED: takes over it: s3 BD201_s3_t3.png (disagreement median 20.9, section failed its measure); in a keep_base place of the join (the close-up's own pixels stay); detail finer than the approved size (RMS) inside the box 6.49, round it 6.77.
3. Box [1541, 237, 1577, 320], 2,557 pixels. Why: STATED in the weapon's notes: the right valve stem; the close-up's own pixels stay there (keep_base), for the same reason. MEASURED: takes over it: s3 BD201_s3_t3.png (disagreement median 21.8, section failed its measure); in a keep_base place of the join (the close-up's own pixels stay); detail finer than the approved size (RMS) inside the box 8.18, round it 7.20.
4. Box [246, 1957, 319, 2029], 2,263 pixels. Why: UNKNOWN from the notes. MEASURED: takes over it: s2 BD201_s2_t1.png (disagreement median 9.0); detail finer than the approved size (RMS) inside the box 7.90, round it 6.54. Seen (MEASURED by eye at 100 % and 300 %): the lower end of the tassel: gold braided fringe ends against the ground. It does not read softer than what is round it.
5. Box [1949, 536, 2017, 597], 1,681 pixels. Why: UNKNOWN from the notes. MEASURED: takes over it: s3 BD201_s3_t3.png (disagreement median 62.0, section failed its measure); s4 BD201_s4_t3.png (disagreement median 9.2); detail finer than the approved size (RMS) inside the box 8.24, round it 5.67. Seen (MEASURED by eye at 100 % and 300 %): an engraved band on the barrel ring: a scroll with stippled ground. It does not read softer than what is round it.

## Edge specks, counted, not mended (MEASURED)

- Counted on this file by `mw/hires/tools/ab.py counts`. The count changes nothing. Boxes are in the pixels of this picture. A cluster is pixels joined within a 41 px reach.
- Ground-side specks: 545 pixels more than 10 levels off, 2 more than 30 (largest 35). The test: a pixel of the true outside (ground joined edge to edge, more than 600 px) with mask value 0 or 1 of 255 that is that far outside the span between exact ground and the plain enlargement at that pixel, and also that far beyond anything the approved picture has within one frame pixel. At mask value 0: 0; at mask value 1: 545. Paler than the plain enlargement: 264 of the 545; the rest are darker.
- Largest cluster over 10: box [4954, 351, 5146, 421], 39 px. Over 30: box [5489, 385, 5490, 386], 1 px; box [5662, 535, 5663, 536], 1 px. Most over 30 in any one 41 px window: 1.
- The pixels of this count lie on mask value 0 or 1 of 255, all of them: the test looks nowhere else. With the mask used as cover a pixel at mask value 1 shows with 1/255 of its weight; the farthest of them (35 levels off) moves a composite by 0.14 of a level. They do not show.
- The same test at every mask value under half cover (128): 3,250 pixels over 10 (4 over 30); 16.8 % of them at mask value 1 or less, 20.0 % at 8 or less; of those over 30, 50.0 % at 8 or less. So "they lie on mask value 1 of 255 or just above" holds for the count above, not for this wider one: 80.0 % of it sits at mask values 9 to 127, on the soft edge itself, where the picture's edge is sharper than the plain enlargement (see the overshoot line under "What was gained"). With the mask used as cover such a pixel shows by its mask value's share. Not looked at one by one: what they look like is UNKNOWN beyond the looks recorded in these notes.
- Weapon side, within 2 px inside the half-cover line (88,562 px): pixels more than 60 levels from the plain enlargement: 0; more than 40: 4, in 2 clusters. Largest clusters over 40: box [1249, 790, 1272, 797], 3 px; box [5517, 393, 5518, 394], 1 px. Most in any one 41 px window: 3.
- Pixels at 0,0,0 where the plain enlargement is not 0,0,0, whole picture: 90 (this counts every such pixel, also inside dark parts where the plain enlargement is 1 to 8).
- Outline mask against the cover enlarged plainly (bicubic): slits (mask under half cover where the enlarged cover is over it) 3,324 px in 1,870 groups, 21 of 10 px or more; ridges (the other way round) 3,909 px in 2,126 groups, 20 of 10 px or more. Longest slits: box [2570, 412, 2571, 464], 52 px; box [3977, 1459, 3998, 1460], 21 px; box [3079, 1432, 3097, 1433], 18 px. Longest ridges: box [307, 2940, 308, 2966], 26 px; box [1639, 1274, 1657, 1275], 18 px; box [1714, 1542, 1726, 1554], 17 px.
- A saw-tooth (pure-black teeth with pale dots beside them) was found at full strength at three places only: on SW127 and BD77 (second looks) and on TR94 (its second look had named the place without calling it a fault; this count showed it to be of the same kind, agreed by eye at 500 %); those three are mended. No fourth box, ruled by the lead. At the strength of the three there is none: over all 19 no frame pixel is over 12 at the cut-out line outside the three boxes, but 2 px at SW127's rose-gold tip (largest 16.48, named in SW127's notes). MEASURED by the mend's checker (sweetheart_b_worker, `mw/hires/second/mendcheck/results/`) and by the lead's own pair count (`mw/hires/lead_try/pair_count.json`), with looks at 500 to 900 %. The same kind, weaker, is named and not mended on BD197 and TR251 (the held solve was tried there and broke the lock), and a faint form is named on TR157 and TR284; see their notes. All seven places (three mended, four named) lie at the weapon's lower end, file rows about 5,880 to 6,165. MEASURED by the lead on the approved cut-outs: six of the seven (all but SW127) are the six weapons whose cut-out is cut hardest at the lower end by share of the outline pixels in the lowest 171 frame rows, among the 17 approved, cover stepping from full straight to none within one frame pixel; the notes of those weapons carry the numbers. That is a link, not a proven cause: the cause of the saw-tooth is UNKNOWN. Why the approved cut-outs are hard at the lower end is UNKNOWN. A rule over the whole picture was tried and not taken, because it would have spent the lock's margin (BD191: largest 9.04 -> 11.92, 99.9th 1.48 -> 1.68).
- On "the lowest 171 frame rows" for this weapon: it lies on its side in its picture, so those rows are a long side of the weapon, not an end (remark of the package checker, bardic_worker). Steps from full cover straight to none in the approved cut-out: 0 of 975 outline pixels in the lowest 171 frame rows (0.00 %), against 44 of 26,239 along the rest of the outline (0.168 %). MEASURED by the lead on the approved cut-out at frame size (`mw/hires/lead_try/hard_low.py`, numbers in `hard_low.json`).
- The test of record for "of the kind that was mended": pale ground-side specks over 30 together with pixels at 0,0,0 that the plain enlargement has not, at the same edge. Weapon-side pixels far from the plain enlargement alone are not the test: they also count clean sharpened lines.

## Named places, not mended

1. Box [4704, 1616, 4833, 1739] in the pixels of this picture. A smooth black outline with the approved cut-out's own pale rim line outside it, both harder than in the plain enlargement. Named, not of the kind. Counted and seen by the lead (`mw/hires/lead_try/pair_count.json`, looks in `mw/hires/lead_try/looks/`).

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 36,613 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255. The other way round is allowed: 1,005 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 838 pinholes and 79 loose specks of 6 pixels or fewer (MEASURED on the approved outline, at its own size). They come from the cut-out, not from this step.
- Extra file, closed for tracing = the plain mask, raised to 255 only where a closing at half cover shuts gaps up to 2 px: gaps of one or two pixels between parts of the same piece and thin slits just inside an edge, 0 of them over 200 px (none). No real opening is touched beyond its rim. MEASURED on the file: 16,284 pixels raised in 2,099 places, none lowered, none farther than 1.41 px from the plain mask at half cover; real openings (holes deeper than 2.0 px) 9 before, 9 after, each still one hole (0 bridges, 0 px, left open to keep them whole); slits 1,262 before, 4 after; new holes where the mouth of a bay was shut 5 (70 px in sum; deeper than 2.0 px: none); pieces 956 before, 25 after, 22 of them 6 px or under: drop pieces under 200 px when tracing (24 here), or use the outline curves. Thin holes kept by the rule: none. 104 raised pixels lie in clumps wider than 2 px (widest 3.0 px) where single mask pixels lie scattered on a soft edge. 4 raised pixels lie on exact ground in the picture, so "mask over 0 means weapon" is not a rule of this file. The picture itself is not changed by it.
- Made by `mw/hires/tools/closed.py` (trickster_b_worker) from the first mask in this folder and counted again on the file read back from disk (the same numbers). Boxes are x0,y0-x1,y1 in the pixels of the mask.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % (three at joins between sections: the mane behind the head, the mane over the barrel, the clef on the lock plate; three on the mane, the ear and the pearl inlay of the grip):

- Same picture as the approved one in every pair. The frame lies on its side as approved (6400x3600, muzzle right). Nothing added, nothing missing.
- Finer: the strands of the mane, the grain inside the ear, the leaf-and-berry engraving on the lock plate, the scroll engraving round the pearl inlay and the stipple on the brass are crisper.
- No doubled edges, no ghosting, no seam found, no halo, no added noise.
- The enlarged-only places are small (the two valve stems, the pale ball beside the third valve, two more spots); at 100 % none stood out in the pairs looked at. They were not each looked at closer.

## The details sheet

1. at a join between two sections: frame box [2457, 368, 2757, 656].
2. at a join between two sections: frame box [2558, 675, 2858, 963].
3. at a join between two sections: frame box [859, 421, 1159, 709].
4. densest detail: frame box [2764, 277, 3064, 565].
5. densest detail: frame box [3052, 205, 3352, 493].
6. densest detail: frame box [153, 920, 453, 1208].

## Sections used

- s1 BD201_s1_t1.png: frame box [96, 63, 1173, 1503], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.47 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 BD201_s2_t1.png: frame box [96, 657, 1173, 2094], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 6.09 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 BD201_s3_t3.png: frame box [954, 0, 2031, 1440], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.38 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 BD201_s4_t3.png: frame box [1809, 3, 2889, 1440], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.43 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 BD201_s5_t1.png: frame box [2667, 0, 3747, 1440], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.29 levels (sum of three channels); refitted, then 1.24.

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
