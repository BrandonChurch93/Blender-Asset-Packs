# BD77 Harp great bow: front view at rendered resolution, 3600x6400

Written December 4, 2026 by `mw/hires/tools/hires.py` and `final.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - BD77 Harp great bow front view at rendered resolution - 3600x6400.png` (7.5 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - BD77 Harp great bow front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - BD77 Harp great bow front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - BD77 Harp great bow rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): FAIL on largest only

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 1,415,808 weapon pixels, worst channel: mean difference 0.122 levels (limit 0.3): pass; 99.9th percentile 1.52 (limit 2.5): pass; largest 26.4 (limit 12.0): FAIL.
- The 34 pixels over the limit for the largest difference (frame boxes): 34 lie inside the mended box [2243, 5901, 2669, 6147] (in frame pixels, with one frame pixel of margin: [1344, 3539, 1603, 3690]), in 5 place(s): [1505, 3624, 1569, 3678] (22 px, up to 26.4); [1480, 3674, 1503, 3687] (6 px, up to 19.6); [1381, 3657, 1404, 3675] (3 px, up to 15.7); [1452, 3680, 1461, 3689] (1 px, up to 13.0); [1419, 3676, 1435, 3687] (2 px, up to 12.4); none lies outside it (largest outside 5.28).
- Why "largest" fails, as the picture is now. Before the mend 3 pixels were over the limit (largest 23.48): 3 at this very edge, inside the box, and 0 outside it. Measured per failing pixel before the mend (`mw/hires/tools/why_largest.py`, numbers in `mw/hires/why_largest.json`): the best any picture with values 0 to 255 and flat ground could reach for this weapon, as it was built, was 17.3; still over the limit. After the mend 34 pixels inside the box are over the limit (largest 26.40), on purpose: the lock step that came closer to the approved picture there is what made the black saw-tooth and the pale dots. The held solve keeps that edge inside the approved picture's own values, and such a picture does not give a hard cut-out edge back within 12 levels. So inside the box the picture now is NOT the closest that can be reached; it is the one that looks like the approved edge. Outside the box no pixel is over the limit (largest 5.28), as before the mend. The limit is not changed and this stays a FAIL, on largest only.
- The count of 34 is the tool's own, in single precision, the same way for all 19. Counted exactly in whole numbers by the mend's checker (sweetheart_b_worker; 25 times the reduced value is a whole number): 34 pixels over 12, and 1 standing at exactly 12.00, which single precision puts a hair over or under. To keep the two counts apart: by the tool 34 = 34 in the mended box + 0 outside it; counted exactly 34 = 34 + 0.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 1.07, 99.9th 9, largest 23; Lanczos mean 1.65, 99.9th 15, largest 31. The approved picture plainly enlarged and reduced the same way: bicubic mean 0.93, 99.9th 10, largest 23; Lanczos mean 0.68, 99.9th 8, largest 19.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9998 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (75 pixels of the approved outline read just under half cover and 175 just over; the mask is at most 0.26 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 98.5% of the weapon's area (mean weight 0.983). 1.5% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 2.65 times. Gradient energy: 1.29 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.84 times. The takes' own detail adds 1.44 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.83, made exact only 2.59, this picture 3.61.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.43%, darker by more than 12 0.31%; by more than 24: 0.06% and 0.02%; largest 69 levels. Pixels at 0 or 255 in a channel: 2.34% (approved picture 1.79%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

None.

## Mended after the second look (MEASURED)

1. Box [2243, 5901, 2669, 6147] in the pixels of this picture (frame box [1345, 3540, 1602, 3689]). Lower tip of the bow, the scroll's lower and right edge: the hi-res step had turned the approved cut-out's one-pixel staircase into a thin black saw-tooth line and put pale dots on the ground side of it (30 pixels in 26 specks outside the outline, brightness 140 to 178 against the ground's 110). The box holds the whole run of hard cut-out edge at this tip; the place first named was about [2340, 6000, 2640, 6145]. Found by the second look (sweetheart_a_worker), agreed by the lead.
   - What the held solve is: inside the box, a band along the cut-out line (full up to 2.0 px either side of the half-cover line of the outline mask, fading out at 3.5 px, and over the last 6 px to the box border) is solved again from the plain enlargement, in ten passes that pull the reduced picture toward the approved one. In every pass each band pixel is held, per channel, between the lowest and the highest value the approved picture has within one frame pixel (3 x 3), so nothing in the band is blacker or paler than the approved picture is there, and exact ground under mask 0 stays exact ground.
   - Band 5,603 px. Changed 4,156 px (3,025 at half cover or more, 1,131 under it), by up to 77 levels; that is 0.11 % of the weapon's pixels.
   - On the details sheet: no crop touches the box, so the sheet is the file it was. To see the mend: `mw/hires/BD77/look/BD77_look_mend_now_1.jpg` to `_3.jpg` (rows: before, now, plain enlargement; 5 times size).
   - In the box, before then after: ground-side pixels beyond the approved picture's values within one frame pixel by more than 10 levels: 224 then 0; by more than 30: 43 then 0; weapon-side pixels within 2 px of the line more than 40 levels from the plain enlargement: 11 then 1; pixels at 0,0,0 where the plain enlargement is over 8: 81 then 0 (22 more lie elsewhere in the picture, not touched).
- The lock, mean / 99.9th percentile / largest / frame pixels over 12 (limits 0.3 / 2.5 / 12; not changed). Inside the box (the weapon's frame pixels under it, one frame pixel of margin), before: 0.1534 / 5.80 / 23.48 / 3; after: 0.1925 / 12.27 / 26.40 / 34. Outside the box, before: 0.1210 / 1.40 / 5.28 / 0; after: 0.1210 / 1.40 / 5.28 / 0. Whole weapon, before: 0.1214 / 1.48 / 23.48 / 3; after: 0.1222 / 1.52 / 26.40 / 34.
- Outside the box not one pixel differs from the file before the mend (MEASURED: 0 pixels differ outside; the file before is kept in `mw/hires/BD77/work/before_mend/`, sha256 before c72441f064bd11e4a72053239cf482e070a564e723f459521505fc18fb839221, after c3387b9eaac4db0d4b241528319df5a50747cf5d037a0791ac107b78e9a6de53). The plain outline mask is byte for byte the same.
- Tried and not taken (MEASURED at the time; lock as mean / 99.9th / largest / px over 12):
   - First band mend (the band along the hard cut-out edge enlarged only, capped per channel by the mask's blend): lock 0.1214 / 1.48 / 23.48 / 3 px -> 0.1228 / 1.56 / 21.28 / 51 px over 12. Withdrawn with SW127's, where the same rule broke the 99.9th limit.
   - Weapon-side clamps toward the plain enlargement at 60, 40 and 25 levels: 0, 11 and 153 px changed (largest 23.7).
   - Stretches along the edge: withdrawn by the lead before a picture was made; no numbers.
   - A ground-side rule over the whole picture, with a put-back at 12: 577 px changed, 126 left; lock 0.1229 / 1.60 / 21.00 / 3. Not taken for all 19. Without the put-back threshold: 270,357 px, 99.9th 7.40.

## Edge specks, counted, not mended (MEASURED)

- Counted on this file by `mw/hires/tools/ab.py counts`. The count changes nothing. Boxes are in the pixels of this picture. A cluster is pixels joined within a 41 px reach.
- Ground-side specks: 533 pixels more than 10 levels off, 67 more than 30 (largest 62). The test: a pixel of the true outside (ground joined edge to edge, more than 600 px) with mask value 0 or 1 of 255 that is that far outside the span between exact ground and the plain enlargement at that pixel, and also that far beyond anything the approved picture has within one frame pixel. At mask value 0: 0; at mask value 1: 533. Paler than the plain enlargement: 277 of the 533; the rest are darker.
- Largest cluster over 10: box [2910, 1274, 3082, 1863], 171 px. Over 30: box [2940, 1278, 3068, 1615], 62 px; box [2629, 1411, 2630, 1412], 1 px; box [2628, 1620, 2629, 1621], 1 px; box [2911, 1833, 2912, 1834], 1 px; box [1280, 2781, 1281, 2782], 1 px. Most over 30 in any one 41 px window: 13.
- The pixels of this count lie on mask value 0 or 1 of 255, all of them: the test looks nowhere else. With the mask used as cover a pixel at mask value 1 shows with 1/255 of its weight; the farthest of them (62 levels off) moves a composite by 0.24 of a level. They do not show.
- The same test at every mask value under half cover (128): 3,389 pixels over 10 (172 over 30); 15.7 % of them at mask value 1 or less, 19.9 % at 8 or less; of those over 30, 44.8 % at 8 or less. So "they lie on mask value 1 of 255 or just above" holds for the count above, not for this wider one: 80.1 % of it sits at mask values 9 to 127, on the soft edge itself, where the picture's edge is sharper than the plain enlargement (see the overshoot line under "What was gained"). With the mask used as cover such a pixel shows by its mask value's share. Not looked at one by one: what they look like is UNKNOWN beyond the looks recorded in these notes.
- Weapon side, within 2 px inside the half-cover line (165,574 px): pixels more than 60 levels from the plain enlargement: 3; more than 40: 187, in 30 clusters. Largest clusters over 40: box [2913, 1281, 3067, 1819], 99 px; box [2196, 1636, 2234, 1783], 18 px; box [2428, 1300, 2444, 1362], 9 px; box [3188, 1543, 3201, 1599], 6 px; box [2626, 1558, 2631, 1623], 6 px. Most in any one 41 px window: 14.
- Pixels at 0,0,0 where the plain enlargement is not 0,0,0, whole picture: 37 (this counts every such pixel, also inside dark parts where the plain enlargement is 1 to 8).
- Outline mask against the cover enlarged plainly (bicubic): slits (mask under half cover where the enlarged cover is over it) 4,845 px in 3,027 groups, 14 of 10 px or more; ridges (the other way round) 4,189 px in 2,564 groups, 14 of 10 px or more. Longest slits: box [2440, 6134, 2479, 6136], 39 px; box [3232, 4879, 3233, 4916], 37 px; box [2629, 4764, 2630, 4795], 31 px. Longest ridges: box [2630, 1089, 2632, 1120], 32 px; box [3106, 2808, 3107, 2839], 31 px; box [3106, 2642, 3107, 2664], 22 px.
- A saw-tooth (pure-black teeth with pale dots beside them) was found at full strength at three places only: on SW127 and BD77 (second looks) and on TR94 (found by this count, agreed by eye at 500 %); those three are mended. No fourth box, ruled by the lead. At the strength of the three there is none: over all 19 no frame pixel is over 12 at the cut-out line outside the three boxes, but 2 px at SW127's rose-gold tip (largest 16.48, named in SW127's notes). MEASURED by the mend's checker (sweetheart_b_worker, `mw/hires/second/mendcheck/results/`) and by the lead's own pair count (`mw/hires/lead_try/pair_count.json`), with looks at 500 to 900 %. The same kind, weaker, is named and not mended on BD197 and TR251 (the held solve was tried there and broke the lock), and a faint form is named on TR157 and TR284; see their notes. All seven places (three mended, four named) lie at the weapon's lower end, file rows about 5,880 to 6,165. MEASURED by the lead on the approved cut-outs: six of the seven (all but SW127) are the six weapons whose cut-out is cut hardest at the lower end, cover stepping from full straight to none within one frame pixel; the notes of those weapons carry the numbers. Why the approved cut-outs are hard at the lower end is UNKNOWN. A rule over the whole picture was tried and not taken, because it would have spent the lock's margin (BD191: largest 9.04 -> 11.92, 99.9th 1.48 -> 1.68).
- Why the place lies at the lower end: it lies where the approved cut-out is cut hardest. There its cover steps from full straight to none within one frame pixel, with no soft pixel between: 32 of 801 outline pixels in the lowest 171 frame rows (4.00 %), against 34 of 50,618 along the rest of the outline (0.067 %). So a near-black outline pixel stands straight against the exact ground, and at 5 hi-res pixels to 3 frame pixels the lock cannot follow that step without pure-black teeth. The other approved weapons have 0 to 2.93 % such steps at the lower end. Why the approved cut-out is hard at the lower end: UNKNOWN. MEASURED by the lead on the approved cut-out at frame size (`mw/hires/lead_try/hard_low.py`, numbers in `hard_low.json`).
- The test of record for "of the kind that was mended": pale ground-side specks over 30 together with pixels at 0,0,0 that the plain enlargement has not, at the same edge. Weapon-side pixels far from the plain enlargement alone are not the test: they also count clean sharpened lines.

## Named places, not mended

1. Box [2911, 1284, 3065, 1872] in the pixels of this picture. Arrow head's left edge, the thin dark outline along the blade's white rim. Named, not of the kind. By the lead's count 21 pure-black pixels the plain enlargement has not and 108 pale pixels, most of them on the white rim where the soft mask dips under half cover; by this count 99 weapon-side pixels over 40 from plain in one cluster (most in any one 41 px window: 14) and 62 ground-side pixels over 30, dark, not pale (brightness 28 to 56). Seen by the lead at 900 %, by sweetheart_a_worker at 500 % and 100 %, by the maker at 500 % and by the mend's checker (sweetheart_b_worker): one smooth black outline, blacker and crisper than in the plain enlargement, with the approved picture's own pale fringe; no saw-tooth, no dots. Lock largest there 1.68 (MEASURED by the checker).

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 60,812 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255. The other way round is allowed: 2,372 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 639 pinholes and 126 loose specks of 6 pixels or fewer (MEASURED on the approved outline, at its own size). They come from the cut-out, not from this step.
- Extra file, closed for tracing = the plain mask, raised to 255 only where a closing at half cover shuts gaps up to 2 px: one-pixel gaps between parts of the same piece and thin slits just inside an edge, 0 of them over 200 px (none). No real opening is touched beyond its rim. MEASURED on the file: 16,587 pixels raised in 4,091 places, none lowered, none farther than 1.41 px from the plain mask at half cover; real openings (holes deeper than 2.0 px) 9 before, 9 after, each still one hole (0 bridges, 0 px, left open to keep them whole); slits 1,326 before, 2 after; new holes where the mouth of a bay was shut 7 (177 px in sum; deeper than 2.0 px: none); pieces 562 before, 46 after, 41 of them 6 px or under: drop pieces under 200 px when tracing (44 here), or use the outline curves. Thin holes kept by the rule: none. 119 raised pixels lie in clumps wider than 2 px (widest 4.0 px) where single mask pixels lie scattered on a soft edge. 1 raised pixels lie on exact ground in the picture, so "mask over 0 means weapon" is not a rule of this file. The picture itself is not changed by it.
- Made by `mw/hires/tools/closed.py` (trickster_b_worker) from the first mask in this folder and counted again on the file read back from disk (the same numbers). Boxes are x0,y0-x1,y1 in the pixels of the mask.

## What I saw at full size

MEASURED by eye, December 4, 2026, on the six pairs of the details sheet at 100 % (three at joins between sections: the arrow's fletching, the grip's leather with its brass band, the upper limb's wood; three on the brass scrolls, the fletching's lower end and the scrollwork above the strings), and at 3 times size on the place of the largest difference (frame x 1540, y 3655):

- Same picture as the approved one in every pair. Nothing added, nothing missing.
- Finer: the barbs of the gold fletching, the leather grain and stitching of the grip, the wood's figure, the edges of the brass scrolls and the bright harp strings are crisper.
- No doubled edges, no ghosting, no seam found, no halo, no added noise.
- The lower tip of the bow (the mended box; in frame pixels with one frame pixel of margin [1344, 3539, 1603, 3690]). There the approved cut-out's edge is a hard staircase, near-black weapon pixels straight against the ground with no soft edge; that is the approved picture's own. Before the mend this picture had a thin black saw-tooth on it with pale dots on the ground side. After the mend (seen December 4, 2026 on windows of the mended box in three rows, the file before the mend, the file now and the approved picture enlarged plainly (`mw/hires/BD77/look/BD77_look_mend_now_1.jpg` to `_3.jpg`, made at 5 times size, looked at at about 3.6 times)): the black teeth and the pale dots of the row before are not there; the rim reads as a soft stair like the plain enlargement, the brass and the wood inside it stay crisper than plain. A paler stepped lip at the lower right of the rim is in the plain enlargement too. The details sheet has no crop on this place.
- Over the "largest" limit now: 34 pixels, all inside the mended box, on that edge; none outside it.
- The mended spot on the arrow head (frame x 1899 to 1925, y 1050 to 1090, the close-up's own pixels, STATED in the weapon's notes) is smaller than 40x40 and so not in the list; it was not looked at closer.

## The details sheet

1. at a join between two sections: frame box [1635, 2443, 1935, 2731].
2. at a join between two sections: frame box [454, 1713, 754, 2001].
3. at a join between two sections: frame box [1016, 796, 1316, 1084].
4. densest detail: frame box [272, 1022, 572, 1310].
5. densest detail: frame box [1664, 2731, 1964, 3019].
6. densest detail: frame box [675, 1147, 975, 1435].

## Sections used

- s1 BD77_s1_t1.png: frame box [156, 96, 1596, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 6.80 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 BD77_s2_t1.png: frame box [564, 96, 2004, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.77 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s3 BD77_s3_t1.png: frame box [156, 951, 1596, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.51 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 BD77_s4_t1.png: frame box [564, 951, 2004, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 8.91 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s5 BD77_s5_t2.png: frame box [372, 1809, 1809, 2889], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.52 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s6 BD77_s6_t1.png: frame box [564, 1809, 2001, 2889], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 7.36 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s7 BD77_s7_t1.png: frame box [666, 2667, 2106, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.23 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
