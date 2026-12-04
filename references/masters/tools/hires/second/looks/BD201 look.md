VERDICT: CLEAN, THINGS NAMED

BD201 Lion's fanfare hand cannon, front view 6400x3600 (lying), second look by sweetheart_a_worker (did not make it). Written 02:00 AM Mountain Time, December 4, 2026.
Tiles: 33 made by look.py (11 more skipped by it: no weapon in them). Looked at: 33 of 33 at 100 %, plus mask/overview.jpg, mask/spot_1 to spot_4 (8 places at 100 %), 16 zooms at 300 % in extra/ (valveL, a1ball, a2stem, a3stem, a4tassel, a5band, mane, trigger, spikehole, fangs, lowfang, bladeedge, largest, dense1, dense2, dense3) and 4 mask zooms at 300 % (extra/mz_hole1, mz_hole2, mz_strip, mz_tasselend). No tile reduced, none skipped, no file made and not looked at.

Tool note (look.py, lying weapon only): the yellow section ticks on the BD201 tiles are drawn with x and y swapped (it reads measures.json box_frame, which for BD201 is in upright order; the maker's notes give the boxes in lying order). Right borders, hi-res: x 160, 1590, 1955, 3015, 3385, 4445, 4815, 6245; y 0, 5, 105, 1095, 2400, 2505, 3490. I checked the joins along these, not along the ticks. Told the lead and trickster_b_worker at about 1:50 AM. look.py not edited.

## What I found, by letter

a. Joins between sections: none.
  - By eye on the tiles that hold the right borders (x 1590 and 1955: r1_c3, r1_c4, r2_c3, r2_c4; x 3015 and 3385: r1_c6, r2_c6; x 4445 and 4815: r1_c8, r1_c9, r2_c8, r2_c9; y 1095 and 2505 over the grip and tassel: r1_c1 to r1_c3, r2_c1 to r2_c3, r4_c1): no step, line or change of sharpness across them.
  - MEASURED (extra/join.py, printout in extra/join.txt): mean jump of (hi-res minus approved enlarged, brightness) across each border line over the weapon pixels on it, against the same on 8 lines 5 to 20 px either side: x 1590: 1.520 against median 1.533 (largest 1.644); x 1955: 1.542 against 1.705 (2.262); x 3015: 1.684 against 1.720 (2.088); x 3385: 1.246 against 1.289 (1.327); x 4445: 0.867 against 0.895 (0.915); x 4815: 1.939 against 1.982 (2.068); y 1095: 2.540 against 2.649 (2.826); y 2505: 1.773 against 1.904 (2.147). No border line stands out from its neighbours. Borders y 105 and y 2400 (x 1590 to 6245) cross no weapon pixel on the line.

b. Doubled edges, halo, ringing, fringe:
  1. Soft pale rim outside the mask's half-cover edge, whole weapon (clef, valve caps and stems, pale ball, tops and undersides of the coil rings, trigger and guard, ring and tassel, mane, jaw and teeth). Picture more than 12 off ground and more than 3 px outside the edge: 3,673 px hi-res against 4,586 px approved enlarged (outline mask); 3,985 against 5,053 (closed mask). Not widened (MEASURED). The brighter part, more than 30 levels off ground: 273 against 209 (outline), 261 against 176 (closed); the 261 lie in 65 places, the largest 22 px against 9 ([2048, 443, 2073, 512], right side of the left valve stem); in the 14 largest places none is farther than 4.4 px from the edge (MEASURED, BD197/extra/far30.py). Per row along the tassel [249, 2560, 620, 3150], 590 rows: left side median 3 px of weapon colour outside the edge, 90th 4, largest 5, 306 rows over 2 px; right side median 1, 90th 3, largest 7, 67 rows over 2 px (outline mask; closed mask the same within 15 rows) (MEASURED, BD197/extra/rim.py). The same rim is in the approved picture. NAMED under the lead's 1:40 AM ruling, not a fault.
  2. [2278, 396, 2308, 487] the left edge of the middle valve stem, and the same on the left stem [1990, 400, 2005, 500]: a thin pale line on the edge. It IS in the approved; the hi-res draws it brighter. Brightest pixel per row across the edge (largest channel): middle stem, 85 rows: hi-res median 224, approved enlarged median 203, rows over 200: 81 against 68; left stem, 100 rows: 200 against 181, rows over 200: 47 against 0; right stem [2560, 400, 2578, 520], 120 rows: 192 against 193, rows over 200: 50 against 26 (MEASURED). Not wider, not doubled. At 100 % it reads as the light edge of a polished rod, as in the approved (tiles r1_c4, r1_c5; extra/zoom_a2stem.jpg, zoom_a3stem.jpg, zoom_dense3.jpg). By eye: not a fault. Named because it is the one place where the hi-res step visibly lifts the approved rim.
  3. [1809, 474, 2005, 784] left edge of the left valve body (extra/zoom_valveL.jpg): no doubled edge; the same soft pale rim in both.
  4. Lower edge of the blade, [2400, 1720, 4700, 1960]: a thin pale line just outside the dark edge line, broken into short dashes. Same in the approved, dashes in the same places (tiles r3_c5 to r3_c9, extra/zoom_bladeedge.jpg). By eye. From the approved.
  5. No ground biting into the weapon seen. Exact ground more than 3 px inside the half-cover edge: 2 px (outline mask), 4 px (closed mask), no place of 5 px or more (MEASURED).

c. In one picture and not the other: nothing. Clef, valves with caps, stems and glow windows, pale ball, lock plate with scrolls and stud, grip with pearl inlays and diamond, grip cap, ring and tassel with its band, trigger and guard, blade with its slot and strap, coil rings with engraved bands, mane, lion head with nose, fangs and glow in the mouth: same parts, same count and shape, pair by pair, in all 33 pairs. By eye. Named for the record, in BOTH pictures:
  1. [5837, 1130, 6033, 1440] and [5732, 1310, 5928, 1620] the mouth: the edges of the jaw, the fangs and the chin are stepped and ragged, with a small grey bit between the two upper fangs (about [5925, 1280, 5945, 1300]) and one above the lower fang (about [5820, 1470, 5840, 1480]). Same in the approved (extra/zoom_fangs.jpg, zoom_lowfang.jpg). By eye.
  2. [1617, 714, 1663, 745] a small ragged ground hole in the dark grip just under its top edge line, right of the clef's lower loop, with grey specks below it. It is the approved cut-out's own hole: approved alpha is 0 there and the approved picture is exact ground there (about frame [970, 428, 998, 447], MEASURED on the approved alpha and the approved picture); the hi-res has it the same (extra/mz_hole2.jpg).

d. Marks that now read as real writing, rune or emblem: none. The clef is a clef in both; the engraved scrolls on the lock plate and the three barrel bands and the weave on the tassel band read the same in both (extra/zoom_a5band.jpg, zoom_dense1.jpg, zoom_dense2.jpg).

e. Noise, banding, blocky patches, soft patches:
  1. The 5 enlarged-only areas, each looked at at 100 % and at 300 %: 1 [2755, 640, 2865, 745] pale ball beside the third valve (extra/zoom_a1ball.jpg); 2 [1997, 385, 2057, 524] left valve stem (zoom_a2stem.jpg); 3 [2569, 395, 2629, 534] right valve stem (zoom_a3stem.jpg); 4 [410, 3262, 532, 3382] tassel end (zoom_a4tassel.jpg); 5 [3249, 894, 3362, 995] engraved band on the barrel ring (zoom_a5band.jpg). None reads softer than what is round it. By eye.
  2. No banding, no blocks, no noise patch seen in the gold, the dark wood, the pearl, the blade's grey or the ground.

f. Overshoot: does not read as a fault at 100 %.
  - MEASURED over 6,118,145 weapon px, against the approved 3x3 range: brighter by more than 12: 0.374 %, darker: 0.217 %; by more than 24: 0.036 % and 0.011 %; largest +51 and -61. The approved plainly enlarged, same test: 0.016 %, 0.011 %, 0, 0, +34 and -27. In the 3 px band inside the outline (110,872 px): brighter by more than 12: 3.11 % (plainly enlarged 0.07 %), by more than 24: 0.19 %; darker by more than 12: 0.97 %, by more than 24: 0.04 %.
  - Densest places over 24, each looked at at 300 %: [2880, 863, 3029, 1069] 191 px, engraved band (zoom_dense1.jpg): crisper lights on the scroll edges, no ringing line; [3567, 798, 3706, 969] 118 px, engraved band (zoom_dense2.jpg): the same; [2292, 396, 2308, 487] 106 px, middle valve stem (zoom_dense3.jpg): the pale edge line of b.2; [326, 3245, 520, 3380] 103 px, tassel end (zoom_a4tassel.jpg): brighter glints on the gold thread, no halo.

## Step 3, masks

Overview (mask/overview.jpg): both masks cover the whole weapon, nothing on bare ground. 100 % at the thin parts and holes (spots 1 to 4, 4 mask zooms): the mask edge follows the picture's colour edge; the pale rim of b.1 lies outside it.

Closed ground regions (MEASURED):

| | all | 25 px or more | 400 px or more |
|---|---|---|---|
| picture, exact ground | 259 | 10 | 9 |
| outline mask, below half cover | 1,271 | 32 | 9 |
| outline mask, at 0 | 178 | 10 | 9 |
| closed mask, below half cover | 526 | 11 | 9 |
| closed mask, at 0 | 168 | 11 | 8 |

Where they differ:
- The 9 big holes are the same 9 in the picture and both masks: clef upper loop [1419, 307, 1487, 466], clef lower loop [1550, 619, 1646, 709], the small hole of c.2 [1626, 721, 1658, 744], the long gap between coil and blade [2807, 1259, 4163, 1455], the small gap at the blade's heel [2678, 1261, 2714, 1290], the trigger guard [1330, 1277, 1768, 1612], the gap by the small spike [4317, 1347, 4363, 1405], the gap between mane and blade [4414, 1414, 4759, 1556], the ring [372, 2142, 432, 2199] (boxes of the mask-0 regions, MEASURED).
- The one "8 against 9": the hole of c.2 is 420 px at 0 in the outline mask and 387 px in the closed mask, so it falls just under the 400 line. It is open in both.
- Every picture hole of 25 px or more is open in both masks: 0 not open, 0 not open.
- Mask holes of 25 px or more where the picture is not exact ground: outline 25, closed 4. Two are real holes with a pale rim: [2672, 1256, 2720, 1297] 1,250 px (0.49 exact ground; extra/mz_hole1.jpg) and [1617, 714, 1663, 745] 1,023 px (0.41 exact ground; c.2). The other 23 (outline) and 2 (closed) are thin slits 1 to 3 px wide just inside an edge, the longest 72 px ([3950, 1459, 3998, 1462]); none reaches 100 px.
- The many small regions "below half cover" (1,271 and 526) against the picture's 259 are the soft mask's small holes along the edge, as in the lead's ruling.
- Loose pieces at half cover: outline 955 (868 of 1 to 4 px, 83 of 5 to 24, 4 of 25 or more), closed 302 (275, 26, 1). On bare ground: 0 and 0. Longest strip: [2151, 611, 2153, 708] 99 px, outline mask, on the right edge of the left valve body (extra/mz_strip.jpg). Row 660 across the edge, outline mask: 236, 95, 106, 171, 12, 0. The dip is in the approved alpha itself: frame rows 370, 380, 395, 410, 420, columns 1289 to 1292: 225, 121, 117, 0; 234, 114, 140, 60; 238, 100, 125, 0; 255, 98, 154, 54; 232, 110, 139, 56 (MEASURED). Closed mask at the same row: 231, 126, 128, 163, 11, so it sits on the half line there too; its longest slit at this edge is 27 px ([2150, 639, 2152, 654]).
- No island of mask on bare ground. Half-cover edge against the picture's edge: off by more than 2 px only where the pale rim of b.1 is (the tassel's left side, median 3 px); the same in the approved; no real part of the weapon outside the mask; no mask over bare ground more than 3 px from the weapon seen or measured.

## Step 4, numbers (MEASURED by look.py, numbers.json)

- Size 6400x3600, 5/3 of 3840x2160: yes. Both masks 6400x3600.
- Four corners: 110,110,112 each.
- Mask 0 but picture not 110,110,112: 0 (outline mask), 0 (closed mask).
- Reduced (INTER_AREA) against the approved over 2,250,695 weapon px: mean 0.120 (limit 0.30), 99.9th 1.04 (limit 2.5), largest 8.04 at hi-res [2742, 845] (limit 12), px over 12: 0. All three pass. The place of the largest (extra/zoom_largest.jpg, the dark groove between barrel and first coil ring): nothing visible.

## UNKNOWN

- Nothing left unjudged on this weapon. The two join borders y 105 and y 2400 cross no weapon pixel on the line, so there is nothing to measure on them.
