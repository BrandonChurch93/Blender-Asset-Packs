# TR54 Masked sabre: front view at rendered resolution, 3600x6400

Written December 4, 2026 by `mw/hires/tools/hires.py` and `final.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

## What it is

- The approved picture (2160x3840) with its own rendered detail put back at the size it was rendered: 3600x6400, 5/3 times the approved size.
- Made as: the approved picture enlarged by 5/3 (Lanczos), plus the fine detail of each take the join used, laid in with the join's own recorded fit, only where that take, reduced, agrees with the approved picture; then set so that reducing it gives the approved picture back.
- Ground: flat RGB 110, 110, 112 outside the approved outline.

## Files

- Picture: `Fantasy RPG Weapon Pack 2 - TR54 Masked sabre front view at rendered resolution - 3600x6400.png` (10.2 MB)
- Outline mask, the approved outline at this size: `Fantasy RPG Weapon Pack 2 - TR54 Masked sabre front view outline mask - 3600x6400.png`
- Outline mask closed for tracing (extra, see below): `Fantasy RPG Weapon Pack 2 - TR54 Masked sabre front view outline mask closed for tracing - 3600x6400.png`
- Details at full size beside the approved picture enlarged: `Fantasy RPG Weapon Pack 2 - TR54 Masked sabre rendered resolution beside the approved picture enlarged, full-size details - 2060x1648.jpg`
- Numbers: `measures.json`

## The lock (all MEASURED): PASS

- What the lock says: reduced by area averaging (cv2 INTER_AREA) this picture gives the approved picture back. It is not locked for any other way of reducing; the numbers for two other filters are given below.
- Size 3600x6400: pass. Ground corner pixel [110, 110, 112], ground flat everywhere outside the outline: pass.
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 1,902,283 weapon pixels, worst channel: mean difference 0.122 levels (0.1222; summed in double precision, as every mean of the lock in these notes; limit 0.3): pass; 99.9th percentile 0.84 (limit 2.5): pass; largest 9.4 (limit 12.0): pass.
- Not part of the lock, for the record. Reduced with other filters (Pillow, antialiased; largest channel per pixel, over the same weapon pixels): bicubic mean 1.09, 99.9th 9, largest 16; Lanczos mean 1.74, 99.9th 16, largest 29. The approved picture plainly enlarged and reduced the same way: bicubic mean 1.10, 99.9th 11, largest 26; Lanczos mean 0.84, 99.9th 8, largest 20.
- Outline, reduced, against the approved outline at half cover: intersection over union 0.9999 (limit 0.999): pass. Farthest any weapon pixel sits outside the approved outline: 0.84 frame pixels (limit 1.0): pass.
- Bitten off: 0 pixels lost by more than a tenth of full cover, 0 weapon pixels turned to ground: pass. (35 pixels of the approved outline read just under half cover and 107 just over; the mask is at most 0.23 of full cover away from the approved outline at any pixel.)

## What was gained (MEASURED)

- Rendered detail went into 97.7% of the weapon's area (mean weight 0.974). 2.3% stayed enlarged-only.
- Sharpness (Laplacian energy over the weapon) against the approved picture enlarged: 3.37 times. Gradient energy: 1.35 times.
- Of that, an enlargement that is only made exact (the same back-projection, no detail from the takes) gives 1.94 times. The takes' own detail adds 1.74 times on top of that.
- Detail that the approved size cannot hold (what is lost going down to the approved size and back, RMS in levels): approved picture enlarged 1.97, made exact only 2.85, this picture 4.64.

- Edges are sharpened; share of weapon pixels beyond the approved picture's local range (3x3 frame pixels, per channel): brighter by more than 12 levels 0.60%, darker by more than 12 0.23%; by more than 24: 0.10% and 0.02%; largest 90 levels. Pixels at 0 or 255 in a channel: 0.37% (approved picture 0.10%).

## Areas that stayed enlarged-only (1,600 frame pixels or more, boxes in frame pixels x0, y0, x1, y1)

1. Box [694, 738, 773, 783], 1,802 pixels. Why: UNKNOWN from the notes. MEASURED: takes over it: s1 TR54_s1_t1.png (disagreement median 9.6); detail finer than the approved size (RMS) inside the box 8.08, round it 7.65. Seen (MEASURED by eye at 100 % and 300 %): the top of one gold bell on the chain, its rim and ring: hammered, mottled gold. It does not read softer than what is round it.

## Edge specks, counted, not mended (MEASURED)

- Counted on this file by `mw/hires/tools/ab.py counts`. The count changes nothing. Boxes are in the pixels of this picture. A cluster is pixels joined within a 41 px reach.
- Ground-side specks: 418 pixels more than 10 levels off, 2 more than 30 (largest 38). The test: a pixel of the true outside (ground joined edge to edge, more than 600 px) with mask value 0 or 1 of 255 that is that far outside the span between exact ground and the plain enlargement at that pixel, and also that far beyond anything the approved picture has within one frame pixel. At mask value 0: 0; at mask value 1: 418. Paler than the plain enlargement: 136 of the 418; the rest are darker.
- Largest cluster over 10: box [2634, 1370, 2665, 1697], 87 px. Over 30: box [1161, 1424, 1163, 1426], 2 px. Most over 30 in any one 41 px window: 2.
- The pixels of this count lie on mask value 0 or 1 of 255, all of them: the test looks nowhere else. With the mask used as cover a pixel at mask value 1 shows with 1/255 of its weight; the farthest of them (38 levels off) moves a composite by 0.15 of a level. They do not show.
- The same test at every mask value under half cover (128): 2,330 pixels over 10 (23 over 30); 17.9 % of them at mask value 1 or less, 21.6 % at 8 or less; of those over 30, 13.0 % at 8 or less. So "they lie on mask value 1 of 255 or just above" holds for the count above, not for this wider one: 78.5 % of it sits at mask values 9 to 127, on the soft edge itself, where the picture's edge is sharper than the plain enlargement (see the overshoot line under "What was gained"). With the mask used as cover such a pixel shows by its mask value's share. Not looked at one by one: what they look like is UNKNOWN beyond the looks recorded in these notes.
- Weapon side, within 2 px inside the half-cover line (102,805 px): pixels more than 60 levels from the plain enlargement: 1; more than 40: 68, in 27 clusters. Largest clusters over 40: box [2653, 1551, 2659, 1614], 9 px; box [1356, 1439, 1379, 1475], 8 px; box [1111, 980, 1115, 993], 7 px; box [943, 3668, 977, 3729], 6 px; box [1248, 1207, 1252, 1224], 5 px. Most in any one 41 px window: 8.
- Pixels at 0,0,0 where the plain enlargement is not 0,0,0, whole picture: 47 (this counts every such pixel, also inside dark parts where the plain enlargement is 1 to 8).
- Outline mask against the cover enlarged plainly (bicubic): slits (mask under half cover where the enlarged cover is over it) 4,182 px in 2,312 groups, 15 of 10 px or more; ridges (the other way round) 2,237 px in 1,369 groups, 4 of 10 px or more. Longest slits: box [2591, 4090, 2606, 4110], 25 px; box [2659, 1809, 2662, 1830], 23 px; box [2403, 3428, 2422, 3430], 19 px. Longest ridges: box [2355, 1806, 2356, 1824], 18 px; box [2107, 2278, 2108, 2291], 13 px; box [1525, 688, 1536, 695], 13 px.
- A saw-tooth (pure-black teeth with pale dots beside them) was found at full strength at three places only: on SW127 and BD77 (second looks) and on TR94 (its second look had named the place without calling it a fault; this count showed it to be of the same kind, agreed by eye at 500 %); those three are mended. No fourth box, ruled by the lead. At the strength of the three there is none: over all 19 no frame pixel is over 12 at the cut-out line outside the three boxes, but 2 px at SW127's rose-gold tip (largest 16.48, named in SW127's notes). MEASURED by the mend's checker (sweetheart_b_worker, `mw/hires/second/mendcheck/results/`) and by the lead's own pair count (`mw/hires/lead_try/pair_count.json`), with looks at 500 to 900 %. The same kind, weaker, is named and not mended on BD197 and TR251 (the held solve was tried there and broke the lock), and a faint form is named on TR157 and TR284; see their notes. All seven places (three mended, four named) lie at the weapon's lower end, file rows about 5,880 to 6,165. MEASURED by the lead on the approved cut-outs: six of the seven (all but SW127) are the six weapons whose cut-out is cut hardest at the lower end by share of the outline pixels in the lowest 171 frame rows, among the 17 approved, cover stepping from full straight to none within one frame pixel; the notes of those weapons carry the numbers. That is a link, not a proven cause: the cause of the saw-tooth is UNKNOWN. Why the approved cut-outs are hard at the lower end is UNKNOWN. A rule over the whole picture was tried and not taken, because it would have spent the lock's margin (BD191: largest 9.04 -> 11.92, 99.9th 1.48 -> 1.68).
- The test of record for "of the kind that was mended": pale ground-side specks over 30 together with pixels at 0,0,0 that the plain enlargement has not, at the same edge. Weapon-side pixels far from the plain enlargement alone are not the test: they also count clean sharpened lines.

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 37,017 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255. The other way round is allowed: 1,402 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 482 pinholes and 71 loose specks of 6 pixels or fewer (MEASURED on the approved outline, at its own size). They come from the cut-out, not from this step.
- Extra file, closed for tracing = the plain mask, raised to 255 only where a closing at half cover shuts gaps up to 2 px: gaps of one or two pixels between parts of the same piece and thin slits just inside an edge, 0 of them over 200 px (none). No real opening is touched beyond its rim. MEASURED on the file: 10,151 pixels raised in 2,419 places, none lowered, none farther than 1.41 px from the plain mask at half cover; real openings (holes deeper than 2.0 px) 4 before, 4 after, each still one hole (0 bridges, 0 px, left open to keep them whole); slits 1,671 before, 3 after; new holes where the mouth of a bay was shut 6 (126 px in sum; deeper than 2.0 px: none); pieces 239 before, 34 after, 28 of them 6 px or under: drop pieces under 200 px when tracing (33 here), or use the outline curves. Thin holes kept by the rule: none. 50 raised pixels lie in clumps wider than 2 px (widest 2.83 px) where single mask pixels lie scattered on a soft edge. 9 raised pixels lie on exact ground in the picture, so "mask over 0 means weapon" is not a rule of this file. The picture itself is not changed by it.
- Made by `mw/hires/tools/closed.py` (trickster_b_worker) from the first mask in this folder and counted again on the file read back from disk (the same numbers). Boxes are x0,y0-x1,y1 in the pixels of the mask.

## What I saw at full size

MEASURED by eye, six crops at 100 % of this picture beside the same crops of the approved picture enlarged (three at joins between sections: the scratched black and ivory diamond panel twice, the gold frame beside the dark steel; three on the densest detail: the bell with the keyhole in its scrollwork, the engraved collar under the grip, the guard's scrolls).

- Same picture in all six. Every scratch on the diamonds, stroke for stroke, the specks on the dark steel, the scrolls, the keyhole bell and the grip's stitches sit where they sit in the approved picture; nothing added, nothing missing.
- Finer: this weapon gains most of the 17. The scratches, the pitted gold of the collar, the speckle of the scroll grounds and the weave of the grip are clearly crisper, not only at the edges.
- The gold spikes have a soft warm glow rim against the ground in the approved picture. It is the same here, no wider.
- No doubled edges, no ghosting, no seam at the three joins, no added noise.

## The details sheet

1. at a join between two sections: frame box [930, 763, 1230, 1051].
2. at a join between two sections: frame box [920, 1651, 1220, 1939].
3. at a join between two sections: frame box [1218, 1713, 1518, 2001].
4. densest detail: frame box [968, 2073, 1268, 2361].
5. densest detail: frame box [934, 3326, 1234, 3614].
6. densest detail: frame box [584, 2078, 884, 2366].

## Sections used

- s1 TR54_s1_t1.png: frame box [372, 96, 1812, 1173], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.96 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s2 TR54_s2_t1.png: frame box [444, 951, 1884, 2031], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.86 levels (sum of three channels); refitted, then 1.82.
- s3 TR54_s3_t1.png: frame box [360, 1809, 1800, 2889], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 1.85 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).
- s4 TR54_s4_t1.png: frame box [360, 2667, 1800, 3744], laid in at 1.0000 x 0.9956 of its own pixels; disagreement with the approved picture, median 2.69 levels (sum of three channels); the join's recorded fit kept (a refit did not lower it).

Tolerance, set on the pilot (SW187) and kept: a take counts fully where it is within 6 levels of the approved picture in the fine band, not at all beyond 12 (sum of three channels, over about 2 frame pixels).
