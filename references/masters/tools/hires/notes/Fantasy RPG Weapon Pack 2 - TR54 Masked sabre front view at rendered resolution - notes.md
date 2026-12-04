# TR54 Masked sabre: front view at rendered resolution, 3600x6400

Written December 4, 2026, 1:15 AM Mountain Time by `mw/hires/tools/hires.py`. Not published. No picture model was called: computed from the approved picture and the takes on disk.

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
- Reduced to the approved size by area averaging (cv2 INTER_AREA) against the approved picture, over the 1,902,283 weapon pixels, worst channel: mean difference 0.122 levels (limit 0.3): pass; 99.9th percentile 0.84 (limit 2.5): pass; largest 9.4 (limit 12.0): pass.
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

## The outline masks

- One rule ties both masks to the picture: wherever a mask is 0, the picture is exactly 110, 110, 112 (MEASURED: 0 pixels break it in the first mask, 0 in the second). It is held from the mask's side, so the picture and the lock are not touched: 37,017 pixels whose mask rounded to 0 but whose colour is off the ground (the faint outer end of the soft edge, and pinholes) carry mask value 1 of 255 (33,059 in the second mask). The other way round is allowed: 1,402 pixels have a mask above 0 and are exactly ground.
- The first outline mask is the approved outline as it is: the approved picture's own cut-out at this size, soft edge kept. Reduced, it gives the approved outline back (numbers above). The second is for tracing.
- The approved cut-out's edge is not clean at the pixel level: at half cover it has 482 pinholes and 71 loose specks of 6 pixels or fewer (MEASURED on the approved outline). They come from the cut-out, not from this step.
- Extra file, for tracing: the same outline with gaps of one pixel closed (nothing removed, 2,323 frame pixels added at half cover, none more than 1 frame pixel outside; pinholes 0, specks 3; intersection over union with the approved outline 0.9987). The picture itself is not changed by it.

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
