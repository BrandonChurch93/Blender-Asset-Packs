# Outlines of the 17 weapons as curves (SVG and JSON), for the Blender build

Made Dec 4, 2026 by sweetheart_a_worker. Folder: `/home/user/workspace/mw/views/outlines/`.

**Import into Blender is NOT tested (Blender stays closed until Brandon gives the word).**
The files hold frame pixels (2160 x 3840; BD201 3840 x 2160), nothing else, and y runs down in them.
What Blender's own SVG importer does with them is STATED below from its source code, read by the lead; nobody has run it.

### What Blender's SVG importer will do with these files (added by the lead, Dec 4, 2026, 1:41 AM Mountain Time)

STATED: read from the importer's source, `scripts/addons_core/io_curve_svg/import_svg.py` and `svg_util.py`, branch `main` of
https://github.com/blender/blender as fetched on Dec 4, 2026 (copies in `mw/views/lead/blender_src/`). Not run. The Blender version the
build will use is UNKNOWN; check these numbers on the first import, against a known width from the JSON.

- **Scale.** `width` and `height` carry no unit, so the importer's unit step is skipped and its base scale holds:
  1 px = 1/90 inch = 0.3048 / 12 / 90 m = 0.000282222 m. The 2160 x 3840 frame comes in 0.6096 m wide and 1.08373 m tall
  (BD201: 1.08373 m wide, 0.6096 m tall). Real sizes are set in the build; this is only what the import gives.
- **Axes and origin.** The importer flips y and moves the viewBox's bottom edge to zero. A point (x, y) of the file lands at
  X = 0.000282222 * x, Y = 0.000282222 * (frame height - y), Z = 0: the frame's bottom left corner is the world origin, the weapon stands
  upright along +Y in the XY plane (it lies on the floor seen from the front view; turn it 90 degrees about X to stand it up).
  Back to frame pixels: x = X / 0.000282222, y = frame height - Y / 0.000282222.
- **What it reads.** Path commands M, L and Z are in its table; numbers are split at spaces. `fill="none"` is read from the attribute,
  so each `<path>` becomes one unfilled 3D curve object with one closed (cyclic) spline per ring, vector handles (straight segments),
  named by the path's `id` (`piece_001`, largest first). The XML comment is skipped. `fill-rule`, `stroke` and `stroke-width` are not read:
  with `--fill grey` the path becomes a filled 2D curve, and whether Blender's fill then leaves the holes open is UNKNOWN (not tested).
- **Pieces under 200 px** come in as their own small curve objects (83 in the 36 files at the first run). They are slivers along an edge,
  see "Thin parts"; a build can delete objects by the `area_px` in the JSON.
- The same rings are in the `outline polygons.json` files as plain numbers, for building the curves or a mesh by script without the importer.

Words on the numbers: MEASURED = a script measured it here. STATED = copied from another file, not measured here. UNKNOWN = not known.

## What the files are

In `out/<CODE>/`, for every view of the weapon:

- `Fantasy RPG Weapon Pack 2 - <CODE> <name> <view> outline for Blender.svg`: the outline as curves.
  `width`, `height` and `viewBox` are the frame (`0 0 2160 3840`; BD201 `0 0 3840 2160`). One `<path>` per separate piece of
  weapon; its holes (negative spaces) are further sub-paths of the same path. Only absolute `M`, `L`, `Z`; `fill-rule="evenodd"`;
  no transforms, no CSS, no groups; `fill="none"` (or a flat grey with `--fill grey`), stroke 1 wide. One XML comment line says what the file is.
- `... <view> outline polygons.json`: the same rings as numbers. `frame`, `units`, `rule`, `picture`, `check` (all numbers of the
  check below, and `mask_file`), `axis`, and `pieces`: per piece `outer` (list of [x, y]), `holes` (list of rings), `area_px`,
  `bounding_box` [x0, y0, x1, y1], `nodes`. Rings are closed; the first point is not repeated at the end. Pieces are sorted, largest first.
- `... outline curves drawn on the pictures - WxH.jpg` (one per weapon, 2,000 px tall): the curves on the pictures, outer lines green, holes orange.

In `out/`: `numbers.json` (every check number), `table.md` (the first table below), `thin_parts.json` and `thin_parts.md` (the second table), `last_run.log`.

Views are the ones `profiles/` uses, with the same pictures and the same masks (read from `profiles/out/<CODE>/... landmarks.json`, key `files`):
front view and side view; BD201 front view and top view; BD191 and TR94 approved picture, strict front view and side view. 17 weapons, 36 views.
No weapon was waiting: BD77 had a `STOPPED.txt` in `profiles/out/` when I first read the folder (between 1:06 and 1:12 AM); it was gone
when the run started at 1:12 AM and BD77 ran with the others.

## The command

    cd /home/user/workspace/mw/views
    python3 outlines/outlines.py                    # every weapon in profiles/out/, one after the other (55 s for all 17, MEASURED)
    python3 outlines/outlines.py SW216 TR94         # only the named ones
    python3 outlines/thin_parts.py                  # the second table; reads what outlines.py wrote

Options of `outlines.py`:

- `--front-masks PATTERN`: take the mask of the approved picture (`mw/<CODE>/final_alpha.png`) from somewhere else. PATTERN holds `{code}`,
  for example `--front-masks '/some/where/{code}/final_alpha_3600x6400.png'`. Any size, as long as it has the frame's shape.
  Coordinates still come out in frame pixels, only finer: every mask pixel is frame/mask wide.
  Tested once (MEASURED) with my own 2x enlargement of TR157's front mask (4320 x 7680, cubic, made only for this test, in /tmp): the left dagger's
  bounding box came out at x 86.016 to 966.312 against 86.030 to 966.926 from the mask at frame size. Use `--out` with it if the frame-size results should stay.
- `--out DIR` (default `outlines/out/`), `--tol 0.25` (frame pixels), `--min-area 12` (frame pixels of area), `--fill none|grey`.
- With a finer mask the tolerance stays 0.25 FRAME pixels unless `--tol` says otherwise; give a smaller `--tol` to keep more of the finer line.
- The enlarged check runs at 4x of the mask up to masks 4,000 px wide, at 16000 // width above that, and not at all above 8,000 px wide.

Reads only; writes only `outlines/out/` (or `--out`). `thin_parts.py` is skipped for masks that are not at frame size.

## The rules

1. **Pixel rule.** Coordinates are frame pixels, origin at the top left corner of the picture, x to the right, y down.
   **x = 0.0 is the LEFT EDGE of the first pixel, not its centre.** The pixel in column c covers x from c to c + 1; its centre is at c + 0.5.
   The same for y and rows. One rule in every file.
2. **Tracing.** Marching squares (contourpy 1.4.0) at half cover: level 127.5 of 255, linear between pixel centres, so the line is sub-pixel
   on the soft masks of the fronts. Not the enlarge-4x way. The mask is padded with one ring of empty pixels so every line closes.
   Outer outlines and every closed-in hole.
3. **Corners.** Pixels that touch only by a corner are not joined by a hard mask (the mean of the four pixels at the corner is 127.5, not above
   the level); a soft mask joins them only if that mean is above half cover. A part that hangs on by a corner comes out as its own piece.
   Nothing is bridged by hand.
4. **Specks.** Pieces and holes under 12 px of traced area are dropped and counted. On a hard mask the traced line cuts the pixel corners, so
   one lone pixel has a traced area of 0.5 px; that is why the dropped area in the table is smaller than the count of pixels it changes.
   `area_px` in the JSON is the area after simplifying (outer ring minus holes).
5. **Simplifying.** Douglas-Peucker on each closed ring, distance to the segment, tolerance 0.25 frame px. No smoothing, no curve fitting:
   every kept node is a traced node, corners stay corners.
6. **Holes.** A hole belongs to the smallest piece that holds it. A piece inside a hole is its own path.
7. **Axis.** `axis` in the JSON is STATED: copied from `mw/views/<CODE>/work/landmarks_out.json` (`landmarks_strict_out.json` for the approved
   pictures of BD191 and TR94), the column `tools/landmarks.py` measures across. The profiles' landmarks.json holds no axis column.
   `axis_x` = column + 0.5 (pixel centre, in the rule above). BD201 lies: its axis is a row, turned back from the work column
   (row = 2159 - work column; front view row 658, top view row 1069).

## The check (all MEASURED, by `outlines.py` at every run)

- **Tracer.** Every traced ring (nothing dropped, not simplified) filled back at mask size differs from the mask at half cover by 0 pixels,
  in all 36 views. Lines not closed: 0. Holes without a piece: 0.
- **Largest distance** between the curve and the traced half-cover line: measured at every traced node against the piece of curve that
  replaced it. Largest of all views 0.250 px (soft masks), 0.224 px (hard masks, whose nodes sit on half-pixel steps).
- **Filled back at mask size** (a pixel is inside if its centre is, even-odd) and compared with mask > 127.5: 0.025 % to 0.287 % of the mask's
  pixels differ; intersection over union 0.99713 to 0.99975. "of them specks" = pixels changed by dropping the specks alone; the rest are pixels
  whose centre lies within 0.25 px of the line (soft masks only; on hard masks all of the difference is dropped specks).
- **Filled back at 4x** against the mask enlarged 4x (linear) at half cover: 0.039 % to 0.255 % differ; intersection over union 0.99746 to 0.99961.
  Part of this is the method: straight chords between pixel centres against a bilinear surface (SW216, all rings, nothing dropped, not
  simplified: front 0.027 %, side 0.067 %).
- All 36 SVG parse as XML and hold only M, L, Z and numbers; all 36 JSON load; paths in the SVG = pieces in the JSON.
- Totals: 126 pieces (83 of them under 200 px) and 486 holes kept; 7,108 pieces and 10,387 holes under 12 px dropped; 868,206 traced nodes, 229,514 kept.

### Numbers per weapon and view

"px" in the dropped columns is traced area; "differ" counts pixels; "% of mask" is the share of the mask's own pixels (not of the frame).

| weapon | view | pieces | of them under 200 px | holes | dropped: pieces (px) | dropped: holes (px) | nodes traced | nodes kept | largest distance, px | differ at mask size, px | of them specks | % of mask | IoU | differ enlarged, % of mask | IoU enlarged |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BD140 | front view | 6 | 5 | 22 | 253 (169) | 425 (419) | 20250 | 4088 | 0.250 | 2158 | 1454 | 0.2451 | 0.99755 | 0.1854 (4x) | 0.99815 |
| BD140 | side view | 6 | 5 | 13 | 73 (156) | 80 (149) | 12196 | 2967 | 0.224 | 381 | 381 | 0.1092 | 0.99891 | 0.1705 (4x) | 0.99830 |
| BD191 | approved picture | 1 | 0 | 0 | 132 (58) | 255 (80) | 24818 | 4554 | 0.250 | 1615 | 591 | 0.0716 | 0.99928 | 0.0671 (4x) | 0.99933 |
| BD191 | strict front view | 1 | 0 | 17 | 173 (272) | 263 (528) | 26828 | 8828 | 0.224 | 1018 | 1018 | 0.0457 | 0.99954 | 0.0836 (4x) | 0.99916 |
| BD191 | side view | 1 | 0 | 17 | 32 (49) | 189 (416) | 17854 | 5528 | 0.224 | 575 | 575 | 0.0417 | 0.99958 | 0.0746 (4x) | 0.99925 |
| BD197 | front view | 7 | 6 | 17 | 484 (428) | 421 (393) | 37474 | 9426 | 0.250 | 3329 | 1913 | 0.1454 | 0.99855 | 0.1257 (4x) | 0.99874 |
| BD197 | side view | 3 | 2 | 17 | 182 (334) | 239 (526) | 26000 | 9518 | 0.224 | 1071 | 1071 | 0.0636 | 0.99936 | 0.1106 (4x) | 0.99889 |
| BD201 | front view | 2 | 1 | 13 | 334 (92) | 560 (390) | 26044 | 6026 | 0.250 | 2477 | 1434 | 0.1125 | 0.99888 | 0.0887 (4x) | 0.99911 |
| BD201 | top view | 5 | 4 | 6 | 115 (256) | 155 (286) | 13142 | 4389 | 0.224 | 677 | 677 | 0.0477 | 0.99952 | 0.0745 (4x) | 0.99926 |
| BD77 | front view | 5 | 2 | 10 | 189 (166) | 524 (385) | 50508 | 14902 | 0.250 | 2841 | 1368 | 0.2190 | 0.99781 | 0.2207 (4x) | 0.99780 |
| BD77 | side view | 10 | 8 | 17 | 80 (182) | 77 (178) | 17056 | 3926 | 0.224 | 438 | 438 | 0.0737 | 0.99926 | 0.1212 (4x) | 0.99879 |
| SW127 | front view | 7 | 6 | 5 | 230 (206) | 117 (151) | 15244 | 3091 | 0.250 | 1483 | 913 | 0.1055 | 0.99895 | 0.0798 (4x) | 0.99920 |
| SW127 | side view | 1 | 0 | 13 | 41 (42) | 68 (145) | 11314 | 3229 | 0.224 | 242 | 242 | 0.0596 | 0.99940 | 0.1312 (4x) | 0.99869 |
| SW184 | front view | 2 | 0 | 9 | 199 (70) | 501 (168) | 36754 | 7750 | 0.250 | 2547 | 938 | 0.1652 | 0.99835 | 0.1439 (4x) | 0.99856 |
| SW184 | side view | 4 | 3 | 5 | 106 (204) | 144 (259) | 13030 | 4300 | 0.224 | 588 | 588 | 0.1607 | 0.99839 | 0.2532 (4x) | 0.99747 |
| SW187 | front view | 2 | 1 | 15 | 282 (116) | 618 (483) | 33162 | 7098 | 0.250 | 3016 | 1661 | 0.2380 | 0.99762 | 0.1914 (4x) | 0.99809 |
| SW187 | side view | 2 | 1 | 8 | 34 (53) | 88 (207) | 14344 | 3077 | 0.224 | 321 | 321 | 0.0661 | 0.99934 | 0.1138 (4x) | 0.99886 |
| SW190 | front view | 11 | 9 | 26 | 1186 (721) | 537 (390) | 54062 | 17073 | 0.250 | 4482 | 3000 | 0.2105 | 0.99790 | 0.1814 (4x) | 0.99819 |
| SW190 | side view | 2 | 1 | 10 | 55 (94) | 67 (198) | 16488 | 5169 | 0.224 | 353 | 353 | 0.0565 | 0.99943 | 0.1327 (4x) | 0.99867 |
| SW216 | front view | 1 | 0 | 4 | 65 (38) | 264 (99) | 25656 | 4689 | 0.250 | 1600 | 474 | 0.0822 | 0.99918 | 0.0775 (4x) | 0.99923 |
| SW216 | side view | 4 | 3 | 5 | 52 (76) | 41 (86) | 12184 | 3964 | 0.224 | 209 | 209 | 0.0385 | 0.99962 | 0.1007 (4x) | 0.99899 |
| SW218 | front view | 1 | 0 | 39 | 963 (280) | 644 (451) | 55288 | 14994 | 0.250 | 4076 | 2299 | 0.2872 | 0.99713 | 0.2547 (4x) | 0.99746 |
| SW218 | side view | 4 | 3 | 43 | 165 (166) | 230 (544) | 39984 | 14150 | 0.224 | 907 | 907 | 0.0870 | 0.99913 | 0.2249 (4x) | 0.99775 |
| TR157 | front view | 2 | 0 | 3 | 97 (68) | 195 (182) | 19356 | 2853 | 0.250 | 1447 | 695 | 0.0570 | 0.99943 | 0.0490 (4x) | 0.99951 |
| TR157 | side view | 3 | 1 | 8 | 23 (48) | 90 (163) | 18808 | 4950 | 0.224 | 268 | 268 | 0.0249 | 0.99975 | 0.0622 (4x) | 0.99938 |
| TR251 | front view | 2 | 1 | 38 | 244 (85) | 696 (574) | 32900 | 6766 | 0.250 | 2980 | 1686 | 0.1274 | 0.99873 | 0.1071 (4x) | 0.99893 |
| TR251 | side view | 5 | 4 | 1 | 56 (106) | 85 (134) | 12466 | 4400 | 0.224 | 311 | 311 | 0.0332 | 0.99967 | 0.0713 (4x) | 0.99929 |
| TR284 | front view | 3 | 2 | 19 | 210 (113) | 495 (359) | 28560 | 6414 | 0.250 | 2340 | 1320 | 0.1612 | 0.99839 | 0.1412 (4x) | 0.99859 |
| TR284 | side view | 3 | 2 | 9 | 87 (162) | 144 (358) | 17206 | 5821 | 0.224 | 635 | 635 | 0.0557 | 0.99944 | 0.0973 (4x) | 0.99903 |
| TR287 | front view | 3 | 2 | 12 | 544 (196) | 672 (399) | 33314 | 7358 | 0.250 | 3367 | 1956 | 0.1555 | 0.99845 | 0.1139 (4x) | 0.99886 |
| TR287 | side view | 4 | 3 | 19 | 136 (172) | 279 (548) | 22570 | 7623 | 0.224 | 927 | 927 | 0.0777 | 0.99922 | 0.1426 (4x) | 0.99857 |
| TR54 | front view | 3 | 2 | 5 | 122 (86) | 419 (239) | 29402 | 6616 | 0.250 | 2092 | 943 | 0.1135 | 0.99887 | 0.1007 (4x) | 0.99899 |
| TR54 | side view | 2 | 1 | 6 | 44 (69) | 172 (297) | 13208 | 4550 | 0.224 | 474 | 474 | 0.0666 | 0.99933 | 0.1193 (4x) | 0.99881 |
| TR94 | approved picture | 3 | 2 | 4 | 55 (34) | 245 (122) | 13696 | 2151 | 0.250 | 990 | 480 | 0.0412 | 0.99959 | 0.0391 (4x) | 0.99961 |
| TR94 | strict front view | 2 | 1 | 16 | 33 (42) | 219 (582) | 14182 | 3372 | 0.224 | 750 | 750 | 0.0341 | 0.99966 | 0.0465 (4x) | 0.99953 |
| TR94 | side view | 3 | 2 | 15 | 32 (60) | 169 (424) | 12858 | 3904 | 0.224 | 584 | 584 | 0.0392 | 0.99961 | 0.0633 (4x) | 0.99937 |

## Thin parts: what the half-cover line does (MEASURED by `thin_parts.py`, and looked at)

I looked at the check JPG of BD77, BD197, SW218, TR157 and SW216 and at enlarged crops (2x to 8x) of their thin places.

- **No real part of these five breaks.** The strings of BD77 are not thin in the mask and stay one piece with the bow; the gaps between
  them are holes. MEASURED on the front mask, along the row (the strings are slanted, so their true width is a little less): harp strings,
  rows 1300 to 2300, every 10th row, x 620 to 1500: 679 runs above half cover shorter than 60 px, 659 of them 5 px or longer (657 of them
  8 px or longer), 20 of them 1 px (slivers beside a string's edge, see below). Twisted bow string, rows 700 to 3175, every 25th row: 15 to 43 px. Chains (BD197, SW218), tassels, the ring under the heart of SW218,
  the spike tips and crystal tips all stay joined and the line runs to the tip.
- **The extra pieces are slivers 1 to 2 px wide along an edge**, not weapon parts: places where the mask dips under half cover (soft
  masks) or touches only by a corner (hard masks) between the body and its outermost column of pixels. Examples: BD77 front, three
  slivers 1 px wide beside the arrow shaft (x 1863 to 1864, the longest 215 px long); BD197 front, six along the handle (three looked at, the other three by their position); SW216 side, three
  by the leaf edges (the largest 99.5 px). They are in the files as their own paths; a build can ignore pieces under 200 px (column "of them under 200 px").
- **Soft edges of the fronts.** The half-cover line sits inside the soft fringe of the mask. The outermost point of the curve lies up to
  4.0 px (SW187 front, bottom; next 3.9 px, SW190 front, left) inside the first pixel with one-eighth cover; every side is in the second table. Tips are that much shorter than the faintest edge of the cut-out.
- **Hard masks** (side, strict front, top views) have no part cover; nothing falls below half cover there. Their edges are rough
  in places; by eye, around the arrow head of BD77 in the side view the line runs a few pixels off the picture's edge (not measured).
  The curve follows the mask, not the picture.
- Pieces per view of the five: BD77 front 5, side 10; BD197 front 7, side 3; SW218 front 1, side 4; TR157 front 2 (the two daggers), side 3;
  SW216 front 1, side 4. Real separate things: BD77 two (bow and arrow), TR157 two (two daggers), the others one.

Columns: "pieces if corner contacts joined" = groups of mask pixels above half cover of 12 pixels or more, touching by an edge or a corner
(counted in pixels, so it can be larger than "pieces", which are counted by traced area); "pieces at one-eighth cover" = the same count
where the mask has at least one eighth cover; "pixels in parts under 2 px wide, kept" = what a 2x2 opening takes away inside the curve
(thin slivers and single-pixel steps on edges); "cover left more than 2 px outside the curve" = pixels with at least one eighth cover there.

| weapon | view | mask | pieces | pieces if corner contacts joined | pieces at one-eighth cover | holes | curve ends short of one-eighth cover: left, top, right, bottom, px | pixels in parts under 2 px wide, kept | cover left more than 2 px outside the curve, px | in groups |
|---|---|---|---|---|---|---|---|---|---|---|
| BD140 | front view | soft | 6 | 8 | 1 | 22 | 2.6, 1.2, 1.8, 1.0 | 7212 | 2870 | 389 |
| BD140 | side view | hard | 6 | 3 | 3 | 13 | 0.0, 0.0, 0.0, 0.0 | 5273 | 88 | 39 |
| BD191 | approved picture | soft | 1 | 4 | 1 | 0 | 0.6, 2.1, 1.1, 1.0 | 9415 | 3164 | 798 |
| BD191 | side view | hard | 1 | 1 | 1 | 17 | 0.0, 0.0, 0.0, 0.0 | 7158 | 29 | 11 |
| BD191 | strict front view | hard | 1 | 1 | 1 | 17 | 0.0, 0.0, 1.0, 0.0 | 10437 | 168 | 74 |
| BD197 | front view | soft | 7 | 12 | 1 | 17 | 2.2, 1.8, 0.3, 0.0 | 13706 | 10381 | 2030 |
| BD197 | side view | hard | 3 | 3 | 3 | 17 | 0.0, 0.0, 0.0, 0.0 | 9396 | 210 | 104 |
| BD201 | front view | soft | 2 | 2 | 1 | 13 | 2.4, 0.4, 2.8, 1.2 | 9502 | 2629 | 894 |
| BD201 | top view | hard | 5 | 3 | 3 | 6 | 0.0, 0.0, 0.0, 0.0 | 5073 | 150 | 42 |
| BD77 | front view | soft | 5 | 7 | 4 | 10 | 1.7, 2.6, 0.8, 0.0 | 20880 | 17423 | 1929 |
| BD77 | side view | hard | 10 | 11 | 11 | 17 | 0.0, 0.0, 0.0, 0.0 | 7491 | 104 | 46 |
| SW127 | front view | soft | 7 | 8 | 2 | 5 | 2.1, 0.6, 0.2, 0.2 | 6181 | 4220 | 608 |
| SW127 | side view | hard | 1 | 1 | 1 | 13 | 0.0, 0.0, 0.0, 1.0 | 4597 | 19 | 13 |
| SW184 | front view | soft | 2 | 2 | 2 | 9 | 1.0, 0.2, 1.5, 1.0 | 12605 | 4641 | 1134 |
| SW184 | side view | hard | 4 | 3 | 3 | 5 | 1.0, 0.0, 0.0, 0.0 | 5158 | 133 | 55 |
| SW187 | front view | soft | 2 | 2 | 1 | 15 | 1.1, 1.2, 1.4, 4.0 | 12563 | 5601 | 816 |
| SW187 | side view | hard | 2 | 2 | 2 | 8 | 0.0, 0.0, 0.0, 0.0 | 6191 | 37 | 19 |
| SW190 | front view | soft | 11 | 18 | 2 | 26 | 3.9, 2.2, 2.6, 2.4 | 18939 | 25323 | 2934 |
| SW190 | side view | hard | 2 | 3 | 3 | 10 | 0.0, 0.0, 0.0, 0.0 | 6452 | 62 | 27 |
| SW216 | front view | soft | 1 | 1 | 1 | 4 | 0.9, 1.2, 0.8, 2.0 | 9086 | 4438 | 686 |
| SW216 | side view | hard | 4 | 1 | 1 | 5 | 0.0, 0.0, 0.0, 0.0 | 4715 | 69 | 34 |
| SW218 | front view | soft | 1 | 4 | 3 | 39 | 1.1, 2.7, 2.9, 1.2 | 19011 | 16181 | 3337 |
| SW218 | side view | hard | 4 | 2 | 2 | 43 | 0.0, 0.0, 0.0, 0.0 | 14463 | 83 | 52 |
| TR157 | front view | soft | 2 | 3 | 3 | 3 | 2.0, 2.1, 2.2, 0.0 | 7713 | 4892 | 388 |
| TR157 | side view | hard | 3 | 2 | 2 | 8 | 0.0, 0.0, 0.0, 0.0 | 7846 | 36 | 13 |
| TR251 | front view | soft | 2 | 3 | 2 | 38 | 0.7, 1.6, 0.7, 0.0 | 11885 | 4098 | 1032 |
| TR251 | side view | hard | 5 | 4 | 4 | 1 | 0.0, 0.0, 0.0, 1.0 | 4881 | 69 | 32 |
| TR284 | front view | soft | 3 | 5 | 2 | 19 | 2.2, 0.9, 0.4, 0.1 | 10882 | 3447 | 893 |
| TR284 | side view | hard | 3 | 3 | 3 | 9 | 0.0, 0.0, 0.0, 0.0 | 6923 | 111 | 48 |
| TR287 | front view | soft | 3 | 5 | 1 | 12 | 0.8, 2.9, 0.3, 1.1 | 12283 | 6425 | 1196 |
| TR287 | side view | hard | 4 | 3 | 3 | 19 | 0.0, 0.0, 0.0, 0.0 | 8267 | 141 | 60 |
| TR54 | front view | soft | 3 | 2 | 5 | 5 | 3.0, 1.1, 1.6, 0.4 | 10994 | 3349 | 849 |
| TR54 | side view | hard | 2 | 1 | 1 | 6 | 0.0, 0.0, 0.0, 0.0 | 5076 | 39 | 13 |
| TR94 | approved picture | soft | 3 | 2 | 1 | 4 | 2.7, 1.1, 1.5, 0.3 | 5406 | 1576 | 231 |
| TR94 | side view | hard | 3 | 3 | 3 | 15 | 0.0, 0.0, 0.0, 0.0 | 4932 | 46 | 18 |
| TR94 | strict front view | hard | 2 | 2 | 2 | 16 | 0.0, 0.0, 0.0, 0.0 | 5839 | 27 | 16 |

## Not done, not known

- Import into Blender is NOT tested (Blender stays closed until Brandon gives the word). Scale and y direction on import are STATED from the importer's source near the top of this file, not measured.
- The curve follows the masks. Where a mask is wrong, the curve is wrong with it; this job did not judge the masks.
- The tables above are from the run of 1:19 AM, Dec 4, 2026, on the masks at frame size. A later run writes fresh `out/table.md` and
  `out/numbers.json`; this README's tables do not change by themselves.
