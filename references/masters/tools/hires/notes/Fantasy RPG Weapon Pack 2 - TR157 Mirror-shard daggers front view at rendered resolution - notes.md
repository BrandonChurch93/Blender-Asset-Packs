# TR157 Mirror-shard daggers: front view at rendered resolution, 3600x6400

Written December 4, 2026 by `mw/hires/tools/hires.py` and `final.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - TR157 Mirror-shard daggers front view at rendered resolution - 3600x6400.png` (10.6 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - TR157 Mirror-shard daggers front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - TR157 Mirror-shard daggers front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - TR157 Mirror-shard daggers rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 2,580,445 weapon pixels, worst channel: mean difference 0.117 levels (0.1172; summed in double precision, as every mean of the lock in these notes; limit 0.3): pass; 99.9th percentile 0.64 (limit 2.5): pass; largest 10.8 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 0.61, 99.9th 8, largest 16; Lanczos mean 0.91, 99.9th 12, largest 30. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.37, 99.9th 6, largest 23; Lanczos mean 0.26, 99.9th 4, largest 13.
- Outline, reduced, against the approved outline at half cover: intersection over union 1.0000 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (21 pixels of the approved outline read just under half cover and 52 just over; the mask is at most 0.24 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 99.7% of the weapon's area (mean weight 0.995). 0.3% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 1.99 times. Gradient energy: 1.20 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.60 times. The takes' own detail adds 1.25 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.11, made exact only 1.49, this picture 1.81.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.03%, darker by more than 12 0.03%; by more than 24: 0.00% and 0.00%; largest 60 levels. Pixels at 0 or 255 in a channel: 0.79% (approved picture 0.49%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

None.

## Edge specks, counted, not mended (MEASURED)

- Counted on this file by `mw/hires/tools/ab.py counts`. The count changes nothing. Boxes are in the pixels of this picture. A cluster is pixels joined within a 41 px reach.
- Ground-side specks: 333 pixels more than 10 levels off, 0 more than 30 (largest 27). The test: a pixel of the true outside (ground joined edge to edge, more than 600 px) with mask value 0 or 1 of 255 that is that far outside the span between exact ground and the plain enlargement at that pixel, and also that far beyond anything the approved picture has within one frame pixel. At mask value 0: 0; at mask value 1: 333. Paler than the plain enlargement: 260 of the 333; the rest are darker.
- Largest cluster over 10: box [696, 5786, 1125, 5985], 130 px. Over 30: none. Most over 30 in any one 41 px window: 0.
- The pixels of this count lie on mask value 0 or 1 of 255, all of them: the test looks nowhere else. With the mask used as cover a pixel at mask value 1 shows with 1/255 of its weight; the farthest of them (27 levels off) moves a composite by 0.11 of a level. They do not show.
- The same test at every mask value under half cover (128): 679 pixels over 10 (0 over 30); 49.0 % of them at mask value 1 or less, 50.7 % at 8 or less. So "they lie on mask value 1 of 255 or just above" holds for the count above, not for this wider one: 49.3 % of it sits at mask values 9 to 127, on the soft edge itself, where the picture's edge is sharper than the plain enlargement (see the overshoot line under "What was gained"). With the mask used as cover such a pixel shows by its mask value's share. Not looked at one by one: what they look like is UNKNOWN beyond the looks recorded in these notes.
- Weapon side, within 2 px inside the half-cover line (66,684 px): pixels more than 60 levels from the plain enlargement: 0; more than 40: 0, in 0 clusters. No cluster.
- Pixels at 0,0,0 where the plain enlargement is not 0,0,0, whole picture: 419 (this counts every such pixel, also inside dark parts where the plain enlargement is 1 to 8).
- Outline mask against the cover enlarged plainly (bicubic): slits (mask under half cover where the enlarged cover is over it) 1,517 px in 845 groups, 10 of 10 px or more; ridges (the other way round) 1,433 px in 793 groups, 7 of 10 px or more. Longest slits: box [2207, 2709, 2208, 2739], 30 px; box [3065, 2249, 3066, 2267], 18 px; box [3212, 3403, 3214, 3412], 17 px. Longest ridges: box [2880, 4109, 2900, 4110], 20 px; box [3077, 1932, 3078, 1949], 17 px; box [3074, 1978, 3076, 1990], 17 px.
- A saw-tooth (pure-black teeth with pale dots beside them) was found at full strength at three places only: on SW127 and BD77 (second looks) and on TR94 (its second look had named the place without calling it a fault; this count showed it to be of the same kind, agreed by eye at 500 %); those three are mended. No fourth box, ruled by the lead. At the strength of the three there is none: over all 19 no frame pixel is over 12 at the cut-out line outside the three boxes, but 2 px at SW127's rose-gold tip (largest 16.48, named in SW127's notes). MEASURED by the mend's checker (sweetheart_b_worker, `mw/hires/second/mendcheck/results/`) and by the lead's own pair count (`mw/hires/lead_try/pair_count.json`), with looks at 500 to 900 %. The same kind, weaker, is named and not mended on BD197 and TR251 (the held solve was tried there and broke the lock), and a faint form is named on TR157 and TR284; see their notes. All seven places (three mended, four named) lie at the weapon's lower end, file rows about 5,880 to 6,165. MEASURED by the lead on the approved cut-outs: six of the seven (all but SW127) are the six weapons whose cut-out is cut hardest at the lower end by share of the outline pixels in the lowest 171 frame rows, among the 17 approved, cover stepping from full straight to none within one frame pixel; the notes of those weapons carry the numbers. That is a link, not a proven cause: the cause of the saw-tooth is UNKNOWN. Why the approved cut-outs are hard at the lower end is UNKNOWN. A rule over the whole picture was tried and not taken, because it would have spent the lock's margin (BD191: largest 9.04 -> 11.92, 99.9th 1.48 -> 1.68).
- What the place shares with the other places of the kind: it lies where the approved cut-out most often steps from full cover straight to none within one frame pixel, with no soft pixel between: 78 of 1,355 outline pixels in the lowest 171 frame rows (5.76 %), against 1 of 19,082 along the rest of the outline (0.005 %); the six weapons named for such places but SW127 have 4.00 to 5.76 % such steps in their lowest rows (this one 5.76 %), the other eleven approved weapons 0 to 2.93 %, SW127 with 0.76 % among them. This is a link, not a proven cause. Counted by the checker, the pure-black pixels of the places sit on or beside such a step two to three times as often as the outline there does, but most such steps carry no tooth, a third to a half of the teeth are not at one, and the share does not sort the places by strength (TR157 and TR284, the faint ones, have the highest). The cause is UNKNOWN, and so is why the approved cut-out is hard at the lower end. MEASURED by the lead on the approved cut-out at frame size (`mw/hires/lead_try/hard_low.py`, numbers in `hard_low.json`); counted again to the pixel by the checker with his own code (`mw/hires/second/mendcheck/results/hardlow.json`).
- The test of record for "of the kind that was mended": pale ground-side specks over 30 together with pixels at 0,0,0 that the plain enlargement has not, at the same edge. Weapon-side pixels far from the plain enlargement alone are not the test: they also count clean sharpened lines.

## Named places, not mended

1. Box [860, 5890, 1070, 5990] in the pixels of this picture. Lower rims, this box and box [2600, 5880, 2810, 5990]: a faint form of the kind that was mended. Named only. Seen by the mend's checker (sweetheart_b_worker) at 500 %: a hard black stepped line on the edge (23 of the black pixels are one flat row at y 5985), 3 pale dots in all; lock largest at the line 8.32. MEASURED by the checker.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 19,789 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255. The other way round is allowed: 820 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 214 pinholes and 40 loose specks of 6 pixels or fewer (MEASURED on the approved outline, at its own size). They come from the cut-out, not from this step.
- Extra file, closed for tracing = the plain mask, raised to 255 only where a closing at half cover shuts gaps up to 2 px: gaps of one or two pixels between parts of the same piece and thin slits just inside an edge, 0 of them over 200 px (none). No real opening is touched beyond its rim. MEASURED on the file: 5,723 pixels raised in 980 places, none lowered, none farther than 1.41 px from the plain mask at half cover; real openings (holes deeper than 2.0 px) 0 before, 0 after, each still one hole (0 bridges, 0 px, left open to keep them whole); slits 531 before, 1 after; new holes where the mouth of a bay was shut 7 (144 px in sum; deeper than 2.0 px: none); pieces 363 before, 65 after, 58 of them 6 px or under: drop pieces under 200 px when tracing (63 here), or use the outline curves. Thin holes kept by the rule: none. 38 raised pixels lie in clumps wider than 2 px (widest 3.0 px) where single mask pixels lie scattered on a soft edge. 0 raised pixels lie on exact ground in the picture, so "mask over 0 means weapon" is not a rule of this file. The picture itself is not changed by it.
- Made by `mw/hires/tools/closed.py` (trickster_b_worker) from the first mask in this folder and counted again on the file read back from disk (the same numbers). Boxes are x0,y0-x1,y1 in the pixels of the mask.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % (three at joins between sections: a crack in the right mirror, the chin of each gold mask; three on the frame edges near the points, the left guard scroll and the right grip):

- Same picture as the approved one in every pair, both daggers. Nothing added, nothing missing.
- Finer: the ground bevel along the mirror edges, the cracks, the brushed lines on the gold masks, the guard scroll and the weave of the purple grip are crisper.
- No doubled edges, no ghosting, no seam found, no halo. The mirror panes stay smooth: no added noise.

## The details sheet

1. at a join between two sections: frame box [1352, 830, 1652, 1118].
2. at a join between two sections: frame box [531, 1771, 831, 2059].
3. at a join between two sections: frame box [1299, 1737, 1599, 2025].
4. densest detail: frame box [1429, 504, 1729, 792].
5. densest detail: frame box [114, 2088, 414, 2376].
6. densest detail: frame box [1453, 2515, 1753, 2803].

## Sections used

- s1 TR157_s1_t1.png: frame box [246, 186, 1683, 1266], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.25 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 TR157_s2_t2.png: frame box [480, 186, 1920, 1266], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.18 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 TR157_s3_t1.png: frame box [168, 984, 1605, 2061], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.07 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 TR157_s4_t1.png: frame box [555, 984, 1992, 2061], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.15 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 TR157_s5_t1.png: frame box [27, 1779, 1464, 2856], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.09 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 TR157_s6_t1.png: frame box [696, 1779, 2133, 2856], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.96 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s7 TR157_s7_t1.png: frame box [360, 2574, 1797, 3651], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.41 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
