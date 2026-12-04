# Build-aid package: outline files read once more (jobs A and B)

bardic_worker, written 2:43 AM MT, Dec 4 2026. Read only; everything of mine is in `mw/build_aids/check/`. 0 picture calls, no git.
Every number here is MEASURED by `svgread.py`, `svgread2.py`, `svgsum.py`, `svgrule.py` unless it says STATED or UNKNOWN.

## What was read

- **The pack as it stands** (`access-test/lead/references/build-aids/`, files of the 2:16 AM packing, manifest passes): 38 SVG = 36 views of the 17 weapons + 2 of `not-approved/BD195/`. These are the outline files of the 1:58 AM writing: the thin slit holes are still IN the SVG, the JSON has no `holes_slit` and no `svg_as_written`.
- **The remade files** in `wap2/references/masters/views/` (written 2:14 to 2:15 AM, set in place 2:24:55 AM; slit holes left out of the SVG, JSON with `holes_slit` and `check.svg_as_written`): the same 38 names, against the same masks of the pack. They are NOT in the pack yet: 38 SVG, 38 polygons JSON, 18 "curves drawn on the pictures" JPG and 3 views notes differ in bytes from the pack (97 of 204 files of the same name).

Libraries: cairosvg 2.9.1 (cairocffi 1.17.2 over cairo 1.18.4), installed with pip. A second one for a cross reading: resvg-py 0.5.0. Nothing left the machine.

## Counts

Weight 3: 0. Weight 2: 0. Weight 1: 3 (below). No file is read differently by the standard libraries than by our own fill.

## A. Outline check on not-approved/BD195/ (pack as it stands): 0 faults

- front (not approved): 4 paths (1 piece, 3 slivers), 24 rings, 20 holes, SVG = JSON in every coordinate (largest difference 0.0), frame 2160x3840 in width, height, viewBox and JSON, ids piece_NNN / sliver_NNN and unique, only M, L, Z in the paths, every path closed, nothing outside the frame. Rings area 1,708,885.3 px against the mask's 1,706,350 px at 128 (+2,535.3 px, +0.1486 %). Index mask_px_at_half_cover 1,706,350 = mask = JSON mask_pixels. Weapon ends in the index rows 153 to 3684 = the mask's first and last row at 128 (curve 152.684 to 3684.901). Axis: index = outline JSON (column 1078, x 1078.5).
- side: 2 paths (1 piece, 1 sliver), 8 rings, 6 holes, SVG = JSON (0.0), rings area 307,260.0 px against 307,194 (+66.0 px, +0.0215 %), index 307,194 = mask = JSON, ends 151 to 3687 = mask (curve 151.0 to 3688.0), axis index = JSON (column 1079, x 1079.5).
- The same check on the remade BD195 files: 0 faults; front 10 holes in the SVG, 10 left out (328.0 px), side 1 hole in the SVG, 5 left out (141.5 px).

The same check with the new slit rules on all 38 remade files: the SVG holds exactly the JSON's rings without the holes flagged in `holes_slit` (largest coordinate difference 0.0 in all 38); `holes_slit` has one flag per hole; `thin_slit_holes` = the flags; `svg_as_written.pieces`, `.holes`, `.slit_holes_left_out` = counted; `.slit_holes_left_out_area_px` = the area of the left-out rings (largest difference 0.07 px); the SVG comment names the same number. Sums for the 36 views of the 17: 126 paths = 43 pieces + 83 slivers, 491 holes in the JSON, 265 in the SVG, 226 left out (5,823.0 px). With BD195: 132 paths, 517 holes, 276 in the SVG, 241 left out (6,292.5 px STATED in the JSONs, 6,292.2 px from the rings).

## B. The SVGs read by a standard library

How: a copy in memory, every `fill="none"` turned to white and every stroke to none (counted: as many as paths), rendered at the frame's own size on black with the file's own fill-rule, cut at grey 128 = half cover, compared with the mask at 128. Twice: all paths, and only the piece_ paths. "Own fill" is the lead's `crossings` + `fill_band` from `outlines.py` (imported, not rewritten) on the rings the SVG holds; it gives the JSON's own numbers back (pixels that differ: -4 to +3 px off the JSON's, filled pixels -5 to +3).

| | pack as it stands (38) | remade (38) |
|---|---|---|
| cairo, all paths, against the mask: pixels that differ | 209 to 5,767 (0.027 to 0.392 % of the mask) | 301 to 5,813 (0.035 to 0.395 %) |
| overlap | 0.996090 to 0.999728 | 0.996060 to 0.999653 |
| cairo, piece_ paths only: pixels that differ | 242 to 6,027 | 366 to 6,073 |
| overlap | 0.996090 to 0.999708 | 0.996060 to 0.999580 |
| cairo against own fill, 20 side / top / strict views | 0 or 1 px | 0 or 1 px |
| cairo against own fill, 18 fronts cut from the soft masks | 249 to 1,517 px (at most 0.115 % of the mask) | 234 to 1,511 px |
| deepest such pixel inside its clump | 1.00 px in every view | 1.00 px in every view |
| largest clump | 85 px (BD195 front: one column, x 1507, rows 1983 to 2067) | 85 px (the same) |
| cairo's grey sum (area as cairo sees it) minus the rings' area | -6.0 to +6.0 px | -6.0 to +6.2 px |
| resvg, all paths, against the mask: differ / overlap | 209 to 6,355 / 0.995541 to 0.999726 | 301 to 6,612 / 0.995526 to 0.999652 |
| resvg against cairo | 0 to 2,781 px, never deeper than 1.00 px | 0 to 2,751 px, never deeper than 1.00 px |
| evenodd against nonzero put in its place (cairo) | 0 px in all 38 | 0 px in all 38 |

Reading: where cairo and our own fill differ, it is single pixels along the line, never two pixels thick, in no view a hole or a piece. They are the edge pixels where the line runs almost through the pixel's centre: own fill asks whether the centre is inside, cairo whether half the pixel is covered. In the BD195 clump the mask holds 86 to 127 (all under half) in all 85 pixels; of all 992 differing pixels of that view the mask holds 48 to 185. On the hard-edged masks (side, top, strict front) the two fills are the same to 1 pixel. cairo's own exactness: the same pixel away from any slit hole came out grey 128 with the pack's SVG and 119 with the remade one (TR287 front, x 792, y 1052), so one or a few grey levels hang on what else lies on the row. resvg is coarser (its grey sum is -97 to +103 px off the rings' area).

### The slit holes left out (remade files only)

Checked against the same SVG with the slits in (the pack's file; the rings of the two JSONs are the same node for node in all 38; apart from them only `what` and the slit keys of `check` differ):

- area as cairo sees it (grey sum), remade minus pack, against `svg_as_written.slit_holes_left_out_area_px`: largest difference in one view 0.28 px; sum 6,293.2 px against 6,292.5 px STATED. Holds in all 38 (3 views have no slit hole: SW184 front, SW216 front, BD191 approved picture).
- in whole pixels at half cover cairo fills 6,568 px more; by pixel centres (own fill) 6,849 px more, every one of those centres filled by cairo too; 6,833 of the 6,849 are empty in the mask (the 16 others are edge pixels in 7 fronts).
- 20 side / top / strict views: 177 holes, 4,846.5 px STATED, 4,935 px by cairo and by centres alike (1.01 to 1.04 times the area).
- 18 soft fronts: 64 holes, 1,446.0 px STATED, 1,633 px by cairo at half cover (0.74 to 1.38 times), 1,914 px by centres (1.03 to 2.25 times; TR157 front: 52.9 px STATED, 119 pixel centres, 39 px by cairo).
- no pixel outside is touched but one: 1 px (TR287 front, above) is filled with the pack's SVG and not with the remade one; that is cairo's rounding, not the file.

The raw surplus over the MASK is not the slit area in any view and should not be read as it: all paths of the remade SVG fill -251 to +2,131 px against the mask (SW127 front -251, SW190 front -217: fewer than the mask, slits left out and all), because the line smoothed to 0.25 px differs from the mask in more pixels than the slits add.

## Findings of weight 1

- **1e. An area in px is not a number of pixels (word).** `svg_as_written.words` says "The pixels that differ more are the pixels of the slit holes left out". True by count for our own fill. But the area given beside it (`slit_holes_left_out_area_px`) is the area inside the line; on the soft fronts the pixels are up to 2.25 times that (TR157 front 119 against 52.9). If the README gives the slit area, it should not call it a pixel count.
- **1f. polygon_area_px against the file's own rings.** Summing the JSON's rings as written (3 decimals) gives up to 0.6 px another area than `check.polygon_area_px`: SW187 front 1,268,840.8 against 1,268,841.4 STATED, BD195 front +0.5, SW216 front and BD201 front -0.3, the rest 0.2 or less, the hard-edged views 0.0. Same in pack and remade. Cause UNKNOWN (likely the rounding of the coordinates to 3 decimals on long straight edges; not measured). 0.00005 % of the area.
- **1g. "should fill a few pixels more than the mask"** does not hold for SW190 front and SW127 front (see above); a word for whoever writes the README line on it.

## UNKNOWN

- How Blender itself reads the SVGs (its importer was not run). What two standard renderers make of them is above; the fill-rule makes no difference in either set (0 px).
- The README's wording on the slit holes (the pack's README is the test writing with that place open).
- The cause of 1f.
- The 18 "curves drawn on the pictures" JPG and 3 views notes that differ between pack and masters/views were not looked at.
- The pack was not checked again as a whole (job C waits for the lead's word).

## Per view

```

== pack: 38 views, findings 1 ==
  FINDING {"w": 2, "view": "SW187 front", "what": "outline files", "bad": ["JSON polygon_area_px 1268841.4, all rings of the JSON give 1268840.8"]}
view | paths | holes in SVG | left out n (area) | cairo all: differ, overlap, surplus | cairo pieces only: differ, overlap | cairo against own fill: px, largest clump, deepest | crisp against own: px | own against mask: differ (JSON says)
SW184 front        |  2 |   9 |  0 (   0.0) |  3512 0.997725  +704 |  3512 0.997725 |  995   9 1.00 |  599 |  2545 ( 2547, filled 1542319 against 1542317)
SW184 side         |  4 |   5 |  0 (   0.0) |   588 0.998394   +74 |   617 0.998315 |    0   0 0.00 |  411 |   588 (  588, filled 365972 against 365972)
SW190 front        | 11 |  26 |  0 (   0.0) |  5767 0.997296  -263 |  6027 0.997173 | 1298  15 1.00 |  672 |  4481 ( 4482, filled 2128930 against 2128935)
SW190 side         |  2 |  15 |  0 (   0.0) |   421 0.999356  +167 |   452 0.999308 |    1   1 1.00 |  376 |   420 (  420, filled 653359 against 653359)
SW218 front        |  1 |  39 |  0 (   0.0) |  5561 0.996090  +389 |  5561 0.996090 | 1517  25 1.00 | 1082 |  4072 ( 4076, filled 1419489 against 1419491)
SW218 side         |  4 |  43 |  0 (   0.0) |   908 0.999130  +412 |   993 0.999048 |    1   1 1.00 |  662 |   907 (  907, filled 1042851 against 1042851)
SW127 front        |  7 |   5 |  0 (   0.0) |  1932 0.998627  -336 |  2070 0.998528 |  469   8 1.00 |  294 |  1485 ( 1483, filled 1405562 against 1405560)
SW127 side         |  1 |  13 |  0 (   0.0) |   242 0.999404  +116 |   242 0.999404 |    0   0 0.00 |  515 |   242 (  242, filled 406237 against 406237)
SW187 front        |  2 |  15 |  0 (   0.0) |  3845 0.996972 +1053 |  3861 0.996959 |  868  12 1.00 |  550 |  3015 ( 3016, filled 1267989 against 1267986)
SW187 side         |  2 |   8 |  0 (   0.0) |   321 0.999339  +181 |   334 0.999312 |    0   0 0.00 |  130 |   321 (  321, filled 485626 against 485626)
SW216 front        |  1 |   4 |  0 (   0.0) |  2088 0.998927  +462 |  2088 0.998927 |  549   7 1.00 |  278 |  1601 ( 1600, filled 1945863 against 1945862)
SW216 side         |  4 |   5 |  0 (   0.0) |   209 0.999615    +5 |   403 0.999258 |    0   0 0.00 |  200 |   209 (  209, filled 543332 against 543332)
BD191 front        |  1 |   0 |  0 (   0.0) |  1995 0.999116  +445 |  1995 0.999116 |  431   7 1.00 |  215 |  1618 ( 1615, filled 2255108 against 2255105)
BD191 strict_front |  1 |  17 |  0 (   0.0) |  1018 0.999543  +300 |  1018 0.999543 |    0   0 0.00 |  916 |  1018 ( 1018, filled 2229182 against 2229182)
BD191 side         |  1 |  17 |  0 (   0.0) |   575 0.999583  +445 |   575 0.999583 |    0   0 0.00 |  602 |   575 (  575, filled 1380290 against 1380290)
BD197 front        |  7 |  17 |  0 (   0.0) |  4364 0.998096  +342 |  4450 0.998059 | 1050   7 1.00 |  939 |  3328 ( 3329, filled 2290073 against 2290072)
BD197 side         |  3 |  17 |  0 (   0.0) |  1072 0.999364  +222 |  1143 0.999322 |    1   1 1.00 |  629 |  1071 ( 1071, filled 1684730 against 1684730)
BD201 front        |  2 |  13 |  0 (   0.0) |  3308 0.998499  +480 |  3326 0.998491 |  853  24 1.00 |  531 |  2479 ( 2477, filled 2202768 against 2202770)
BD201 top          |  5 |   6 |  0 (   0.0) |   678 0.999523   +50 |   781 0.999450 |    1   1 1.00 |  130 |   677 (  677, filled 1419726 against 1419726)
BD77 front         |  5 |  10 |  0 (   0.0) |  4285 0.996704  +671 |  4568 0.996486 | 1488  13 1.00 |  902 |  2839 ( 2841, filled 1297920 against 1297922)
BD77 side          | 10 |  17 |  0 (   0.0) |   438 0.999263    -6 |   578 0.999027 |    0   0 0.00 |  597 |   438 (  438, filled 593930 against 593930)
BD140 front        |  6 |  22 |  0 (   0.0) |  2856 0.996763  +684 |  2984 0.996618 |  719  13 1.00 |  895 |  2159 ( 2158, filled 881012 against 881011)
BD140 side         |  6 |  13 |  0 (   0.0) |   381 0.998909    -3 |   478 0.998631 |    0   0 0.00 | 1033 |   381 (  381, filled 348989 against 348989)
TR251 front        |  2 |  38 |  0 (   0.0) |  3751 0.998398 +1283 |  3761 0.998394 |  813  14 1.00 |  584 |  2982 ( 2980, filled 2340185 against 2340189)
TR251 side         |  5 |   1 |  0 (   0.0) |   311 0.999668   +43 |   380 0.999595 |    0   0 0.00 |  271 |   311 (  311, filled 937471 against 937471)
TR287 front        |  3 |  12 |  0 (   0.0) |  4252 0.998039  +592 |  4269 0.998031 |  929  31 1.00 |  835 |  3367 ( 3367, filled 2166454 against 2166452)
TR287 side         |  4 |  19 |  0 (   0.0) |   928 0.999223  +448 |  1014 0.999151 |    1   1 1.00 |  572 |   927 (  927, filled 1194263 against 1194263)
TR284 front        |  3 |  19 |  0 (   0.0) |  3128 0.997848  +758 |  3151 0.997832 |  807  11 1.00 |  707 |  2341 ( 2340, filled 1452355 against 1452358)
TR284 side         |  3 |   9 |  0 (   0.0) |   626 0.999452  +234 |   714 0.999375 |    1   1 1.00 |  265 |   625 (  625, filled 1141473 against 1141473)
TR157 front        |  2 |   3 |  0 (   0.0) |  1737 0.999317  +487 |  1737 0.999317 |  322  33 1.00 |  321 |  1447 ( 1447, filled 2540658 against 2540658)
TR157 side         |  3 |   8 |  0 (   0.0) |   293 0.999728  +183 |   314 0.999708 |    0   0 0.00 |  405 |   293 (  293, filled 1076191 against 1076191)
TR94 front         |  3 |   4 |  0 (   0.0) |  1219 0.999492  +297 |  1254 0.999478 |  249   5 1.00 |  190 |   992 (  990, filled 2401301 against 2401303)
TR94 strict_front  |  2 |  16 |  0 (   0.0) |   750 0.999659  +634 |   767 0.999651 |    0   0 0.00 |  280 |   750 (  750, filled 2198015 against 2198015)
TR94 side          |  3 |  15 |  0 (   0.0) |   584 0.999609  +432 |   614 0.999588 |    0   0 0.00 |  355 |   584 (  584, filled 1491635 against 1491635)
TR54 front         |  3 |   5 |  0 (   0.0) |  2882 0.998439  +616 |  2944 0.998405 |  826  10 1.00 |  379 |  2092 ( 2092, filled 1844333 against 1844333)
TR54 side          |  2 |   6 |  0 (   0.0) |   475 0.999333  +293 |   490 0.999312 |    1   1 1.00 |  420 |   474 (  474, filled 711814 against 711814)
BD195 front        |  4 |  20 |  0 (   0.0) |  4720 0.997239 +1752 |  4791 0.997198 |  992  85 1.00 |  947 |  3798 ( 3799, filled 1707978 against 1707979)
BD195 side         |  2 |   6 |  0 (   0.0) |   318 0.998965   +64 |   337 0.998904 |    0   0 0.00 |  271 |   318 (  318, filled 307258 against 307258)

== source: 38 views, findings 1 ==
  FINDING {"w": 2, "view": "SW187 front", "what": "outline files", "bad": ["JSON polygon_area_px 1268841.4, all rings of the JSON give 1268840.8", "svg_as_written.polygon_area_px 1268892.7, the SVG rings give 1268892.1"]}
view | paths | holes in SVG | left out n (area) | cairo all: differ, overlap, surplus | cairo pieces only: differ, overlap | cairo against own fill: px, largest clump, deepest | crisp against own: px | own against mask: differ (JSON says)
SW184 front        |  2 |   9 |  0 (   0.0) |  3512 0.997725  +704 |  3512 0.997725 |  995   9 1.00 |  599 |  2545 ( 2547, filled 1542319 against 1542317)
SW184 side         |  4 |   2 |  3 (  75.5) |   665 0.998185  +151 |   694 0.998105 |    0   0 0.00 |  350 |   665 (  665, filled 366049 against 366049)
SW190 front        | 11 |  24 |  2 (  38.4) |  5813 0.997274  -217 |  6073 0.997152 | 1294  15 1.00 |  663 |  4531 ( 4532, filled 2128980 against 2128985)
SW190 side         |  2 |   4 | 11 ( 311.5) |   738 0.998871  +484 |   769 0.998824 |    1   1 1.00 |  273 |   737 (  737, filled 653676 against 653676)
SW218 front        |  1 |  37 |  2 (  34.1) |  5604 0.996060  +436 |  5604 0.996060 | 1511  25 1.00 | 1063 |  4121 ( 4125, filled 1419538 against 1419540)
SW218 side         |  4 |  35 |  8 ( 220.0) |  1132 0.998915  +636 |  1217 0.998834 |    1   1 1.00 |  543 |  1131 ( 1131, filled 1043075 against 1043075)
SW127 front        |  7 |   1 |  4 (  67.4) |  2015 0.998568  -251 |  2153 0.998470 |  456   8 1.00 |  253 |  1581 ( 1579, filled 1405660 against 1405658)
SW127 side         |  1 |   0 | 13 ( 482.5) |   731 0.998203  +605 |   731 0.998203 |    0   0 0.00 |  249 |   731 (  731, filled 406726 against 406726)
SW187 front        |  2 |  12 |  3 (  51.3) |  3905 0.996924 +1117 |  3921 0.996912 |  847  12 1.00 |  533 |  3096 ( 3097, filled 1268072 against 1268069)
SW187 side         |  2 |   6 |  2 (  31.0) |   353 0.999273  +213 |   366 0.999246 |    0   0 0.00 |  130 |   353 (  353, filled 485658 against 485658)
SW216 front        |  1 |   4 |  0 (   0.0) |  2088 0.998927  +462 |  2088 0.998927 |  549   7 1.00 |  278 |  1601 ( 1600, filled 1945863 against 1945862)
SW216 side         |  4 |   1 |  4 (  90.0) |   301 0.999446   +97 |   495 0.999089 |    0   0 0.00 |  175 |   301 (  301, filled 543424 against 543424)
BD191 front        |  1 |   0 |  0 (   0.0) |  1995 0.999116  +445 |  1995 0.999116 |  431   7 1.00 |  215 |  1618 ( 1615, filled 2255108 against 2255105)
BD191 strict_front |  1 |   5 | 12 ( 289.0) |  1313 0.999411  +595 |  1313 0.999411 |    0   0 0.00 |  767 |  1313 ( 1313, filled 2229477 against 2229477)
BD191 side         |  1 |   5 | 12 ( 363.0) |   944 0.999316  +814 |   944 0.999316 |    0   0 0.00 |  429 |   944 (  944, filled 1380659 against 1380659)
BD197 front        |  7 |  14 |  3 (  69.1) |  4430 0.998067  +416 |  4516 0.998030 | 1030   7 1.00 |  924 |  3414 ( 3415, filled 2290161 against 2290160)
BD197 side         |  3 |   7 | 10 ( 190.0) |  1267 0.999248  +417 |  1338 0.999206 |    1   1 1.00 |  517 |  1266 ( 1266, filled 1684925 against 1684925)
BD201 front        |  2 |   9 |  4 (  62.0) |  3371 0.998471  +543 |  3389 0.998462 |  828  24 1.00 |  529 |  2567 ( 2565, filled 2202856 against 2202858)
BD201 top          |  5 |   0 |  6 (  99.0) |   780 0.999451  +152 |   883 0.999378 |    1   1 1.00 |  111 |   779 (  779, filled 1419828 against 1419828)
BD77 front         |  5 |   9 |  1 (  12.6) |  4295 0.996696  +683 |  4578 0.996478 | 1485  13 1.00 |  901 |  2852 ( 2854, filled 1297933 against 1297935)
BD77 side          | 10 |   0 | 17 ( 429.5) |   876 0.998527  +432 |  1016 0.998291 |    0   0 0.00 |  409 |   876 (  876, filled 594368 against 594368)
BD140 front        |  6 |   7 | 15 ( 281.7) |  3136 0.996446 +1002 |  3264 0.996301 |  610  13 1.00 |  616 |  2548 ( 2547, filled 881403 against 881402)
BD140 side         |  6 |   1 | 12 ( 492.0) |   879 0.997486  +495 |   976 0.997209 |    0   0 0.00 |  625 |   879 (  879, filled 349487 against 349487)
TR251 front        |  2 |  32 |  6 ( 184.4) |  3947 0.998315 +1491 |  3957 0.998310 |  806  14 1.00 |  571 |  3185 ( 3183, filled 2340398 against 2340402)
TR251 side         |  5 |   0 |  1 (  13.5) |   325 0.999653   +57 |   394 0.999580 |    0   0 0.00 |  269 |   325 (  325, filled 937485 against 937485)
TR287 front        |  3 |   8 |  4 (  90.0) |  4335 0.998001  +699 |  4352 0.997993 |  906  31 1.00 |  773 |  3473 ( 3473, filled 2166560 against 2166558)
TR287 side         |  4 |   5 | 14 ( 316.0) |  1251 0.998953  +771 |  1337 0.998881 |    1   1 1.00 |  461 |  1250 ( 1250, filled 1194586 against 1194586)
TR284 front        |  3 |  17 |  2 (  26.5) |  3154 0.997830  +784 |  3177 0.997815 |  791   9 1.00 |  681 |  2383 ( 2382, filled 1452397 against 1452400)
TR284 side         |  3 |   5 |  4 (  80.0) |   708 0.999380  +316 |   796 0.999303 |    1   1 1.00 |  249 |   707 (  707, filled 1141555 against 1141555)
TR157 front        |  2 |   0 |  3 (  52.9) |  1776 0.999301  +526 |  1776 0.999301 |  242   8 1.00 |  202 |  1566 ( 1566, filled 2540777 against 2540777)
TR157 side         |  3 |   1 |  7 ( 254.5) |   551 0.999488  +441 |   572 0.999469 |    0   0 0.00 |  202 |   551 (  551, filled 1076449 against 1076449)
TR94 front         |  3 |   0 |  4 ( 131.5) |  1357 0.999435  +445 |  1392 0.999420 |  234   5 1.00 |  167 |  1143 ( 1141, filled 2401458 against 2401460)
TR94 strict_front  |  2 |   0 | 16 ( 520.0) |  1278 0.999419 +1162 |  1295 0.999411 |    0   0 0.00 |  135 |  1278 ( 1278, filled 2198543 against 2198543)
TR94 side          |  3 |   0 | 15 ( 354.5) |   946 0.999366  +794 |   976 0.999346 |    0   0 0.00 |  261 |   946 (  946, filled 1491997 against 1491997)
TR54 front         |  3 |   4 |  1 (  16.0) |  2899 0.998429  +633 |  2961 0.998396 |  824  10 1.00 |  377 |  2111 ( 2111, filled 1844352 against 1844352)
TR54 side          |  2 |   1 |  5 (  93.5) |   571 0.999198  +389 |   586 0.999177 |    1   1 1.00 |  382 |   570 (  570, filled 711910 against 711910)
BD195 front        |  4 |  10 | 10 ( 328.0) |  5067 0.997037 +2131 |  5138 0.996995 |  949  85 1.00 |  808 |  4188 ( 4189, filled 1708376 against 1708377)
BD195 side         |  2 |   1 |  5 ( 141.5) |   462 0.998498  +208 |   481 0.998436 |    0   0 0.00 |  226 |   462 (  462, filled 307402 against 307402)

== slit holes: the remade SVG (holes left out) against the SVG of the pack (holes in), same masks ==
view | holes left out | JSON area px | rings area px | cairo cover area: remade - pack | cairo half cover px: remade - pack | px that differ remade/pack | of them outside the left-out holes + 1 px | pixel centres in the holes | filled by cairo (remade) | empty in mask | remade surplus over mask px | pack surplus px
SW184 front        |  0 |    0.0 |    0.00 |    +0.0 |    +0 |     0 (only in pack 0) | centres    0, cairo fills    0, mask empty    0 | own fill    +0 | surplus  +704 /  +704 | same rings True
SW184 side         |  3 |   75.5 |   75.50 |   +75.5 |   +77 |    77 (only in pack 0) | centres   77, cairo fills   77, mask empty   77 | own fill   +77 | surplus  +151 /   +74 | same rings True
SW190 front        |  2 |   38.4 |   38.41 |   +38.3 |   +46 |    46 (only in pack 0) | centres   50, cairo fills   50, mask empty   50 | own fill   +50 | surplus  -217 /  -263 | same rings True
SW190 side         | 11 |  311.5 |  311.50 |  +311.5 |  +317 |   317 (only in pack 0) | centres  317, cairo fills  317, mask empty  317 | own fill  +317 | surplus  +484 /  +167 | same rings True
SW218 front        |  2 |   34.1 |   34.07 |   +34.1 |   +47 |    47 (only in pack 0) | centres   49, cairo fills   49, mask empty   49 | own fill   +49 | surplus  +436 /  +389 | same rings True
SW218 side         |  8 |  220.0 |  220.00 |  +220.0 |  +224 |   224 (only in pack 0) | centres  224, cairo fills  224, mask empty  224 | own fill  +224 | surplus  +636 /  +412 | same rings True
SW127 front        |  4 |   67.4 |   67.36 |   +67.4 |   +85 |    85 (only in pack 0) | centres   98, cairo fills   98, mask empty   97 | own fill   +98 | surplus  -251 /  -336 | same rings True
SW127 side         | 13 |  482.5 |  482.50 |  +482.6 |  +489 |   489 (only in pack 0) | centres  489, cairo fills  489, mask empty  489 | own fill  +489 | surplus  +605 /  +116 | same rings True
SW187 front        |  3 |   51.3 |   51.28 |   +51.3 |   +64 |    64 (only in pack 0) | centres   83, cairo fills   83, mask empty   82 | own fill   +83 | surplus +1117 / +1053 | same rings True
SW187 side         |  2 |   31.0 |   31.00 |   +31.0 |   +32 |    32 (only in pack 0) | centres   32, cairo fills   32, mask empty   32 | own fill   +32 | surplus  +213 /  +181 | same rings True
SW216 front        |  0 |    0.0 |    0.00 |    +0.0 |    +0 |     0 (only in pack 0) | centres    0, cairo fills    0, mask empty    0 | own fill    +0 | surplus  +462 /  +462 | same rings True
SW216 side         |  4 |   90.0 |   90.00 |   +90.0 |   +92 |    92 (only in pack 0) | centres   92, cairo fills   92, mask empty   92 | own fill   +92 | surplus   +97 /    +5 | same rings True
BD191 front        |  0 |    0.0 |    0.00 |    +0.0 |    +0 |     0 (only in pack 0) | centres    0, cairo fills    0, mask empty    0 | own fill    +0 | surplus  +445 /  +445 | same rings True
BD191 strict_front | 12 |  289.0 |  289.00 |  +289.1 |  +295 |   295 (only in pack 0) | centres  295, cairo fills  295, mask empty  295 | own fill  +295 | surplus  +595 /  +300 | same rings True
BD191 side         | 12 |  363.0 |  363.00 |  +363.1 |  +369 |   369 (only in pack 0) | centres  369, cairo fills  369, mask empty  369 | own fill  +369 | surplus  +814 /  +445 | same rings True
BD197 front        |  3 |   69.1 |   69.07 |   +69.1 |   +74 |    74 (only in pack 0) | centres   88, cairo fills   88, mask empty   87 | own fill   +88 | surplus  +416 /  +342 | same rings True
BD197 side         | 10 |  190.0 |  190.00 |  +190.1 |  +195 |   195 (only in pack 0) | centres  195, cairo fills  195, mask empty  195 | own fill  +195 | surplus  +417 /  +222 | same rings True
BD201 front        |  4 |   62.0 |   61.96 |   +61.8 |   +63 |    63 (only in pack 0) | centres   88, cairo fills   88, mask empty   88 | own fill   +88 | surplus  +543 /  +480 | same rings True
BD201 top          |  6 |   99.0 |   99.00 |   +99.0 |  +102 |   102 (only in pack 0) | centres  102, cairo fills  102, mask empty  102 | own fill  +102 | surplus  +152 /   +50 | same rings True
BD77 front         |  1 |   12.6 |   12.57 |   +12.6 |   +12 |    12 (only in pack 0) | centres   13, cairo fills   13, mask empty   13 | own fill   +13 | surplus  +683 /  +671 | same rings True
BD77 side          | 17 |  429.5 |  429.50 |  +429.5 |  +438 |   438 (only in pack 0) | centres  438, cairo fills  438, mask empty  438 | own fill  +438 | surplus  +432 /    -6 | same rings True
BD140 front        | 15 |  281.8 |  281.73 |  +281.9 |  +318 |   318 (only in pack 0) | centres  391, cairo fills  391, mask empty  390 | own fill  +391 | surplus +1002 /  +684 | same rings True
BD140 side         | 12 |  492.0 |  492.00 |  +492.1 |  +498 |   498 (only in pack 0) | centres  498, cairo fills  498, mask empty  498 | own fill  +498 | surplus  +495 /    -3 | same rings True
TR251 front        |  6 |  184.4 |  184.42 |  +184.7 |  +208 |   208 (only in pack 0) | centres  213, cairo fills  213, mask empty  208 | own fill  +213 | surplus +1491 / +1283 | same rings True
TR251 side         |  1 |   13.5 |   13.50 |   +13.5 |   +14 |    14 (only in pack 0) | centres   14, cairo fills   14, mask empty   14 | own fill   +14 | surplus   +57 /   +43 | same rings True
TR287 front        |  4 |   90.0 |   89.99 |   +89.9 |  +107 |   109 (only in pack 1) | centres  106, cairo fills  106, mask empty  106 | own fill  +106 | surplus  +699 /  +592 | same rings True
TR287 side         | 14 |  316.0 |  316.00 |  +316.2 |  +323 |   323 (only in pack 0) | centres  323, cairo fills  323, mask empty  323 | own fill  +323 | surplus  +771 /  +448 | same rings True
TR284 front        |  2 |   26.5 |   26.48 |   +26.5 |   +26 |    26 (only in pack 0) | centres   42, cairo fills   42, mask empty   42 | own fill   +42 | surplus  +784 /  +758 | same rings True
TR284 side         |  4 |   80.0 |   80.00 |   +80.0 |   +82 |    82 (only in pack 0) | centres   82, cairo fills   82, mask empty   82 | own fill   +82 | surplus  +316 /  +234 | same rings True
TR157 front        |  3 |   52.9 |   52.91 |   +52.9 |   +39 |    39 (only in pack 0) | centres  119, cairo fills  119, mask empty  119 | own fill  +119 | surplus  +526 /  +487 | same rings True
TR157 side         |  7 |  254.5 |  254.50 |  +254.5 |  +258 |   258 (only in pack 0) | centres  258, cairo fills  258, mask empty  258 | own fill  +258 | surplus  +441 /  +183 | same rings True
TR94 front         |  4 |  131.5 |  131.52 |  +131.4 |  +148 |   148 (only in pack 0) | centres  157, cairo fills  157, mask empty  154 | own fill  +157 | surplus  +445 /  +297 | same rings True
TR94 strict_front  | 16 |  520.0 |  520.00 |  +520.1 |  +528 |   528 (only in pack 0) | centres  528, cairo fills  528, mask empty  528 | own fill  +528 | surplus +1162 /  +634 | same rings True
TR94 side          | 15 |  354.5 |  354.50 |  +354.5 |  +362 |   362 (only in pack 0) | centres  362, cairo fills  362, mask empty  362 | own fill  +362 | surplus  +794 /  +432 | same rings True
TR54 front         |  1 |   16.0 |   15.98 |   +16.0 |   +17 |    17 (only in pack 0) | centres   19, cairo fills   19, mask empty   19 | own fill   +19 | surplus  +633 /  +616 | same rings True
TR54 side          |  5 |   93.5 |   93.50 |   +93.6 |   +96 |    96 (only in pack 0) | centres   96, cairo fills   96, mask empty   96 | own fill   +96 | surplus  +389 /  +293 | same rings True
BD195 front        | 10 |  328.0 |  327.99 |  +327.8 |  +379 |   379 (only in pack 0) | centres  398, cairo fills  398, mask empty  394 | own fill  +398 | surplus +2131 / +1752 | same rings True
BD195 side         |  5 |  141.5 |  141.50 |  +141.6 |  +144 |   144 (only in pack 0) | centres  144, cairo fills  144, mask empty  144 | own fill  +144 | surplus  +208 /   +64 | same rings True

```
