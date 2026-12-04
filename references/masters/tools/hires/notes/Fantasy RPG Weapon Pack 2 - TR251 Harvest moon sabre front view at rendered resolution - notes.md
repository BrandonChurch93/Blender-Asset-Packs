# TR251 Harvest moon sabre: front view at rendered resolution, 3600x6400

Written December 4, 2026 by `mw/hires/tools/hires.py` and `final.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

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
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 2,397,322 weapon pixels, worst channel: mean difference 0.118 levels (0.1179; summed in double precision, as every mean of the lock in these notes; limit 0.3): pass; 99.9th percentile 0.68 (limit 2.5): pass; largest 9.2 (limit 12.0): pass.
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

## Edge specks, counted, not mended (MEASURED)

- Counted on this file by `mw/hires/tools/ab.py counts`. The count changes nothing. Boxes are in the pixels of this picture. A cluster is pixels joined within a 41 px reach.
- Ground-side specks: 750 pixels more than 10 levels off, 7 more than 30 (largest 38). The test: a pixel of the true outside (ground joined edge to edge, more than 600 px) with mask value 0 or 1 of 255 that is that far outside the span between exact ground and the plain enlargement at that pixel, and also that far beyond anything the approved picture has within one frame pixel. At mask value 0: 0; at mask value 1: 750. Paler than the plain enlargement: 473 of the 750; the rest are darker.
- Largest cluster over 10: box [549, 2729, 738, 2907], 65 px. Over 30: box [1832, 6093, 1840, 6105], 3 px; box [1902, 6063, 1911, 6069], 3 px; box [2083, 6039, 2084, 6040], 1 px. Most over 30 in any one 41 px window: 3.
- The pixels of this count lie on mask value 0 or 1 of 255, all of them: the test looks nowhere else. With the mask used as cover a pixel at mask value 1 shows with 1/255 of its weight; the farthest of them (38 levels off) moves a composite by 0.15 of a level. They do not show.
- The same test at every mask value under half cover (128): 2,999 pixels over 10 (7 over 30); 25.0 % of them at mask value 1 or less, 28.2 % at 8 or less; of those over 30, 100.0 % at 8 or less. So "they lie on mask value 1 of 255 or just above" holds for the count above, not for this wider one: 71.8 % of it sits at mask values 9 to 127, on the soft edge itself, where the picture's edge is sharper than the plain enlargement (see the overshoot line under "What was gained"). With the mask used as cover such a pixel shows by its mask value's share. Not looked at one by one: what they look like is UNKNOWN beyond the looks recorded in these notes.
- Weapon side, within 2 px inside the half-cover line (115,555 px): pixels more than 60 levels from the plain enlargement: 0; more than 40: 5, in 3 clusters. Largest clusters over 40: box [3207, 579, 3212, 583], 2 px; box [589, 2858, 591, 2859], 2 px; box [640, 2500, 641, 2501], 1 px. Most in any one 41 px window: 2.
- Pixels at 0,0,0 where the plain enlargement is not 0,0,0, whole picture: 19 (this counts every such pixel, also inside dark parts where the plain enlargement is 1 to 8).
- Outline mask against the cover enlarged plainly (bicubic): slits (mask under half cover where the enlarged cover is over it) 4,259 px in 2,475 groups, 19 of 10 px or more; ridges (the other way round) 3,909 px in 2,353 groups, 18 of 10 px or more. Longest slits: box [1486, 4222, 1513, 4223], 27 px; box [3004, 3792, 3016, 3803], 20 px; box [3032, 3767, 3044, 3779], 19 px. Longest ridges: box [2760, 1018, 2761, 1044], 26 px; box [2187, 5841, 2188, 5866], 25 px; box [2545, 675, 2546, 700], 25 px.
- A saw-tooth (pure-black teeth with pale dots beside them) was found at full strength at three places only: on SW127 and BD77 (second looks) and on TR94 (its second look had named the place without calling it a fault; this count showed it to be of the same kind, agreed by eye at 500 %); those three are mended. No fourth box, ruled by the lead. At the strength of the three there is none: over all 19 no frame pixel is over 12 at the cut-out line outside the three boxes, but 2 px at SW127's rose-gold tip (largest 16.48, named in SW127's notes). MEASURED by the mend's checker (sweetheart_b_worker, `mw/hires/second/mendcheck/results/`) and by the lead's own pair count (`mw/hires/lead_try/pair_count.json`), with looks at 500 to 900 %. The same kind, weaker, is named and not mended on BD197 and TR251 (the held solve was tried there and broke the lock), and a faint form is named on TR157 and TR284; see their notes. All seven places (three mended, four named) lie at the weapon's lower end, file rows about 5,880 to 6,165. MEASURED by the lead on the approved cut-outs: six of the seven (all but SW127) are the six weapons whose cut-out is cut hardest at the lower end by share of the outline pixels in the lowest 171 frame rows, among the 17 approved, cover stepping from full straight to none within one frame pixel; the notes of those weapons carry the numbers. That is a link, not a proven cause: the cause of the saw-tooth is UNKNOWN. Why the approved cut-outs are hard at the lower end is UNKNOWN. A rule over the whole picture was tried and not taken, because it would have spent the lock's margin (BD191: largest 9.04 -> 11.92, 99.9th 1.48 -> 1.68).
- What the place shares with the other places of the kind: it lies where the approved cut-out most often steps from full cover straight to none within one frame pixel, with no soft pixel between: 60 of 1,375 outline pixels in the lowest 171 frame rows (4.36 %), against 25 of 33,805 along the rest of the outline (0.074 %); the six weapons named for such places but SW127 have 4.00 to 5.76 % such steps in their lowest rows (this one 4.36 %), the other eleven approved weapons 0 to 2.93 %, SW127 with 0.76 % among them. This is a link, not a proven cause. Counted by the checker, the pure-black pixels of the places sit on or beside such a step two to three times as often as the outline there does, but most such steps carry no tooth, a third to a half of the teeth are not at one, and the share does not sort the places by strength (TR157 and TR284, the faint ones, have the highest). The cause is UNKNOWN, and so is why the approved cut-out is hard at the lower end. MEASURED by the lead on the approved cut-out at frame size (`mw/hires/lead_try/hard_low.py`, numbers in `hard_low.json`); counted again to the pixel by the checker with his own code (`mw/hires/second/mendcheck/results/hardlow.json`).
- The test of record for "of the kind that was mended": pale ground-side specks over 30 together with pixels at 0,0,0 that the plain enlargement has not, at the same edge. Weapon-side pixels far from the plain enlargement alone are not the test: they also count clean sharpened lines.

## Named places, not mended

1. Box [1630, 6030, 2040, 6135] in the pixels of this picture. Lower rim of the middle lobe: the same kind as the three mended places, weaker. Counted, tried, not mended. Counted by the mend's checker (sweetheart_b_worker): 11 pale specks and 16 pure-black pixels the plain enlargement has not; per 100 px of outline 0.98 specks and 1.43 black pixels, against 3.2 to 4.0 and 4.4 to 6.1 in the three mended boxes before their mend; lock largest there 9.20. By this count it is the weapon's largest counted place (7 ground-side specks over 30, all paler than the plain enlargement). Tried by the lead: the held solve in box [1785, 6030, 1925, 6135] takes the weapon from pass (largest 9.20) to FAIL on "largest" (20.04, 8 px over 12). Not mended: the lock's limit binds. MEASURED by the checker and by the lead (`mw/hires/lead_try/TR251_f.json`, `pair_count.json`).

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 36,432 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255. The other way round is allowed: 937 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 880 pinholes and 62 loose specks of 6 pixels or fewer (MEASURED on the approved outline, at its own size). They come from the cut-out, not from this step.
- Extra file, closed for tracing = the plain mask, raised to 255 only where a closing at half cover shuts gaps up to 2 px: gaps of one or two pixels between parts of the same piece and thin slits just inside an edge, 1 of them over 200 px (box 792,3617-1005,3814: 659 px, 64 left). No real opening is touched beyond its rim. MEASURED on the file: 17,798 pixels raised in 2,827 places, none lowered, none farther than 1.41 px from the plain mask at half cover; real openings (holes deeper than 2.0 px) 31 before, 31 after, each still one hole (8 bridges, 83 px, left open to keep them whole); slits 1,791 before, 10 after; new holes where the mouth of a bay was shut 2 (57 px in sum; deeper than 2.0 px: box 607,3382-615,3388: 37 px; box 1614,6053-1619,6058: 20 px); pieces 984 before, 68 after, 63 of them 6 px or under: drop pieces under 200 px when tracing (67 here), or use the outline curves. Thin holes kept by the rule: none. 189 raised pixels lie in clumps wider than 2 px (widest 4.0 px) where single mask pixels lie scattered on a soft edge. 26 raised pixels lie on exact ground in the picture, so "mask over 0 means weapon" is not a rule of this file. The picture itself is not changed by it.
- Made by `mw/hires/tools/closed.py` (trickster_b_worker) from the first mask in this folder and counted again on the file read back from disk (the same numbers). Boxes are x0,y0-x1,y1 in the pixels of the mask.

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
