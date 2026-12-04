# Outlines of the 17 weapons, and of BD195 (approved since December 4, 1:42 PM; see the note), as curves (SVG and JSON), for the Blender build

**Note of December 4, 2026, 2:17 PM Mountain Time, by trickster_a_worker on the lead's order.** BD195 Eclipse staff is approved with shaft version B (Brandon, 1:42 PM: "Go with version B for the eclipse staff"; STATED by the lead). Its entry left `fronts_not_approved.json`, and `profiles.py BD195` and `outlines.py BD195` were run again at 2:01 PM: the front's files are now named `front view`, the keys `front_not_approved*` are gone, and every number for BD195 came out as before (MEASURED: pieces, slivers, holes, thin slits, points, overlaps; `numbers.json` and `table.md` beside this page are from that run). The rest of this page was written while BD195's front was not approved and is left as written: where it says `front view (not approved)` or NOT APPROVED for BD195, the view is the same one and it is approved now. `thin_parts.json`, `thin_parts.md`, `slits/` and `slivers/` were not made again and still carry the old view name.

Made Dec 4, 2026 by sweetheart_a_worker. Folder: `/home/user/workspace/mw/views/outlines/`.
Slivers named by sweetheart_b_worker at 1:58 AM Mountain Time, Dec 4, 2026 (see "Slivers").
Thin slit holes flagged and left out of the SVG, BD195 added, and every table and total below refreshed by sweetheart_b_worker from the run of
2:15 AM Mountain Time, Dec 4, 2026 (see "Thin slit holes" and "BD195"). Numbers in the older sections that name "the 36 views" or "1:58 AM"
are of the 17 weapons before BD195 and are left as they were measured then.

**The SVG is the mask's half-cover line WITHOUT its thin slit holes** (241 holes in the 38 files: 1 to 2 px lines of empty mask just inside the
edge). The polygons JSON holds every hole, the slits flagged. To write them into the SVG too: `python3 outlines/outlines.py --keep-slits`.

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
- **Slivers** (thin strips of mask along an edge of the body, not parts of the weapon; see "Slivers") have the ids `sliver_001`, `sliver_002` ...
  and stand after all pieces in the file, so each comes in as its own small curve object named `sliver_NNN` (83 in the 36 files, MEASURED at the
  run of 1:58 AM). A build can delete every object whose name starts with `sliver_`, or write the files without them: `outlines.py --no-slivers`.
  Real pieces are `piece_001` ... (largest first, 43 in the 36 files); two of them are under 200 px and are listed under "Slivers".
- The same rings are in the `outline polygons.json` files as plain numbers, for building the curves or a mesh by script without the importer.
- **Thin slit holes** (added by sweetheart_b_worker, 2:22 AM): a hole is a spline inside its piece's curve and has no name of its own, so the
  241 thin slit holes are not written into the SVG at all (default); each piece comes in with its outer spline and its real holes only.
  With `--keep-slits` they are written as before, as further splines of their piece. Counts at the run of 2:15 AM, 38 files (MEASURED):
  132 paths = 45 `piece_NNN` + 87 `sliver_NNN`; 517 holes in the JSON, 276 of them in the SVG. Nothing here was run in Blender.

Words on the numbers: MEASURED = a script measured it here. STATED = copied from another file, not measured here. UNKNOWN = not known.

## What the files are

In `out/<CODE>/`, for every view of the weapon:

- `Fantasy RPG Weapon Pack 2 - <CODE> <name> <view> outline for Blender.svg`: the outline as curves.
  `width`, `height` and `viewBox` are the frame (`0 0 2160 3840`; BD201 `0 0 3840 2160`). One `<path>` per separate piece of
  weapon; its holes (negative spaces) are further sub-paths of the same path. Only absolute `M`, `L`, `Z`; `fill-rule="evenodd"`;
  no transforms, no CSS, no groups; `fill="none"` (or a flat grey with `--fill grey`), stroke 1 wide. One XML comment line says what the file is,
  that it is WITHOUT its thin slit holes, how many were left out in this view and how to get them back (an XML comment cannot hold two dashes
  in a row, so it says "the option keep-slits, two dashes before it").
  **Thin slit holes are not in the SVG** unless the run had `--keep-slits`; every other hole is.
  Every path has an `id`: `piece_001`, `piece_002` ... for the real pieces, largest first, then `sliver_001`, `sliver_002` ... for the slivers,
  largest first (left out with `--no-slivers`).
- `... <view> outline polygons.json`: the same rings as numbers. `frame`, `units`, `rule`, `picture`, `check` (all numbers of the
  check below, and `mask_file`), `axis`, and `pieces`: per piece `outer` (list of [x, y]), `holes` (list of rings), `area_px`,
  `bounding_box` [x0, y0, x1, y1], `nodes`, and `id` (the id of its path in the SVG), `sliver` (true or false), `piece` (running number in
  the file's order). Rings are closed; the first point is not repeated at the end. Same order as the SVG: real pieces largest first, then the
  slivers largest first. The JSON always holds the slivers, also with `--no-slivers`.
  In `check`: `slivers`, `slivers_of_200_px_or_more`, `small_pieces_not_slivers`, `slivers_written_to_svg`, `slivers_inside_a_hole_of_a_larger_piece`,
  `sliver_rule` (the rule's numbers), `small_pieces` (every piece the rule measured, with its numbers), `thin_slit_holes`, `thin_slit_holes_list`.
  **Every hole is in the JSON, in place.** `holes_slit` (per piece) has one true or false per hole, in the order of `holes`: true = a thin slit
  hole. Its numbers are in `check.thin_slit_holes_list` (`of` = the piece's id, `hole` = its number in `holes` counted from 1, `"slit": true`,
  `bounding_box`, area, length, width, share of length near another ring, gap). Also in `check`: `slit_rule`, `thin_slit_holes_area_px`,
  `slit_holes_written_to_svg`, and `svg_as_written` (what the SVG holds: `pieces`, `holes`, `slit_holes_left_out`, `slit_holes_left_out_area_px`,
  `polygon_area_px`, and its own `filled_back_at_mask_size`).
- `... outline curves drawn on the pictures - WxH.jpg` (one per weapon, 2,000 px tall): the curves on the pictures, outer lines green, holes orange,
  thin slit holes magenta; the head line of each view says how many there are and whether they are in the SVG.

In `out/`: `numbers.json` (every check number), `table.md` (the first table below), `thin_parts.json` and `thin_parts.md` (the second table), `last_run.log`.
In `out/slivers/`: 13 sheets `small pieces at 4x or more - sheet NN of 13.jpg` (every piece the rule measured, picture and mask side by side,
enlarged 6 to 10 times), `small_pieces.md` and `small_pieces.json` (one line per piece with its numbers).
In `out/slits/`: 30 sheets `thin slit holes at 6x or more - sheet NN of 30.jpg` (every thin slit hole, picture and mask side by side, enlarged
6 to 8 times, its ring magenta), `slit_holes.md` and `slit_holes.json` (one line per hole with its numbers and its sheet).

Views are the ones `profiles/` uses, with the same pictures and the same masks (read from `profiles/out/<CODE>/... landmarks.json`, key `files`):
front view and side view; BD201 front view and top view; BD191 and TR94 approved picture, strict front view and side view. 17 weapons, 36 views.
With BD195 (front view (not approved) and side view; see "BD195"): 18 weapons, 38 views, 18 of them from soft masks and 20 from hard masks.
No weapon was waiting: BD77 had a `STOPPED.txt` in `profiles/out/` when I first read the folder (between 1:06 and 1:12 AM); it was gone
when the run started at 1:12 AM and BD77 ran with the others.

## The command

    cd /home/user/workspace/mw/views
    python3 outlines/outlines.py                    # every weapon in profiles/out/, one after the other (58 to 62 s for all 17, MEASURED in three runs)
    python3 outlines/outlines.py SW216 TR94         # only the named ones
    python3 outlines/outlines.py --no-slivers       # the same, slivers left out of the SVG (the JSON keeps them, flagged)
    python3 outlines/outlines.py --keep-slits       # the same, thin slit holes written into the SVG too (default: left out; the JSON always keeps them, flagged)
    python3 outlines/thin_parts.py                  # the second table; reads what outlines.py wrote (10 s)
    python3 outlines/slivers_sheet.py               # the sheets in out/slivers/; reads what outlines.py wrote (6 s)
    python3 outlines/slits_sheet.py                 # the sheets in out/slits/; reads what outlines.py wrote (6 s)
    python3 outlines/same_rings.py outlines/work/before_slits   # proof that a run holds the same rings as another run (here: the files before the slit holes were flagged)

Options of `outlines.py`:

- `--front-masks PATTERN`: take the mask of the approved picture (`mw/<CODE>/final_alpha.png`) from somewhere else. PATTERN holds `{code}`,
  for example `--front-masks '/some/where/{code}/final_alpha_3600x6400.png'`. Any size, as long as it has the frame's shape.
  Coordinates still come out in frame pixels, only finer: every mask pixel is frame/mask wide.
  Tested once (MEASURED) with my own 2x enlargement of TR157's front mask (4320 x 7680, cubic, made only for this test, in /tmp): the left dagger's
  bounding box came out at x 86.016 to 966.312 against 86.030 to 966.926 from the mask at frame size. Use `--out` with it if the frame-size results should stay.
- `--out DIR` (default `outlines/out/`), `--tol 0.25` (frame pixels), `--min-area 12` (frame pixels of area), `--fill none|grey`.
- `--no-slivers`: leave the slivers out of the SVG. Default: slivers in, named `sliver_NNN`, after all pieces. `-h` prints the help.
- `--keep-slits`: write the thin slit holes into the SVG as before. Default: left out of the SVG, kept and flagged in the JSON.
- `outlines_before_slivers.py` is the tool as it was before the slivers were named, `outlines_before_slits.py` as it was before the slit
  holes were flagged (both kept for the proof, not for use).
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
6. **Holes.** A hole belongs to the smallest piece that holds it. A piece inside a hole is its own path. Thin slit holes (rule under
   "Thin slit holes") stay in the JSON and are left out of the SVG unless `--keep-slits`.
7. **Axis.** `axis` in the JSON is STATED: copied from `mw/views/<CODE>/work/landmarks_out.json` (`landmarks_strict_out.json` for the approved
   pictures of BD191 and TR94), the column `tools/landmarks.py` measures across. The profiles' landmarks.json holds no axis column.
   `axis_x` = column + 0.5 (pixel centre, in the rule above). BD201 lies: its axis is a row, turned back from the work column
   (row = 2159 - work column; front view row 658, top view row 1069).

## The check (all MEASURED, by `outlines.py` at every run)

- **Tracer.** Every traced ring (nothing dropped, not simplified) filled back at mask size differs from the mask at half cover by 0 pixels,
  in all 38 views. Lines not closed: 0. Holes without a piece: 0.
- **Largest distance** between the curve and the traced half-cover line: measured at every traced node against the piece of curve that
  replaced it. Largest of all views 0.250 px (soft masks), 0.224 px (hard masks, whose nodes sit on half-pixel steps).
- **Filled back at mask size, ALL rings of the JSON** (slit holes in; a pixel is inside if its centre is, even-odd) and compared with
  mask > 127.5: 0.027 % to 0.287 % of the mask's pixels differ; intersection over union 0.99713 to 0.99973; 57,768 pixels in the 38 views
  together. "of them specks" = pixels changed by dropping the specks alone; the rest are pixels whose centre lies within 0.25 px of the line
  (soft masks only; on all 20 hard-mask views all of the difference is dropped specks).
- **Filled back at mask size, THE SVG AS WRITTEN** (the same rings without the 241 thin slit holes; `check.svg_as_written`, column "the SVG as
  written differs, px"): 0.035 % to 0.291 % of the mask's pixels differ; intersection over union 0.99710 to 0.99965; 64,585 pixels in the 38
  views together, 6,817 more than with the slit holes. Those 6,817 are the pixels of the slit holes: empty in the mask, filled in the SVG.
  (The 241 slit rings hold 6,292 px of traced area; a traced ring on a hard mask cuts the pixel corners, so its area is under its pixel count.)
  Largest rise in one view: TR94 strict front, 750 to 1,278 px (0.034 % to 0.058 % of the mask); BD140 side, 381 to 879 px (0.109 % to 0.252 %).
- **Filled back at 4x** against the mask enlarged 4x (linear) at half cover, all rings of the JSON: 0.039 % to 0.255 % differ; intersection over
  union 0.99746 to 0.99961. Part of this is the method: straight chords between pixel centres against a bilinear surface (SW216, all rings,
  nothing dropped, not simplified: front 0.027 %, side 0.067 %). Not repeated for the SVG as written.
- All 38 SVG parse as XML and hold only M, L, Z and numbers; no `style` and no `transform` attribute; `fill="none"` as an attribute and an `id` on
  every one of the 132 paths, no id twice in a file, every `sliver_NNN` after every `piece_NNN`; all 38 JSON load; paths and ids in the SVG = pieces
  and ids in the JSON, same order; every SVG ring is the JSON ring written with three decimals, the flagged slit holes left out (checked on the
  files of the 2:15 AM run by `same_rings.py`).
- Totals (run of 2:15 AM, 18 weapons, 38 views): 132 pieces and 517 holes kept in the JSON; 241 of the 517 holes are thin slit holes and are
  not in the SVG, 276 are. Of the 132 pieces 87 are under 200 px; 87 are slivers (85 of those under 200 px and two long strips of 224.7 and
  264.3 px); 45 are real pieces, two of them under 200 px. 7,310 pieces and 11,237 holes under 12 px dropped; 932,130 traced nodes, 238,809 kept.
  Of that, BD195 (front not approved at that run): 6 pieces (2 real, 4 slivers), 26 holes (15 thin slits), 182 pieces and 808 holes dropped.
  The 17 weapons alone are as at 1:58 AM: 126 pieces, 491 holes (226 thin slits), 83 slivers; 7,128 and 10,429 dropped; 870,142 and 230,467 nodes.
  (Run of 1:19 AM: 486 holes, 7,108 and 10,387 dropped, 868,206 and 229,514 nodes; the side-view masks of SW190, TR284 and TR157 changed in between.)

### Numbers per weapon and view

"px" in the dropped columns is traced area; "differ" counts pixels; "% of mask" is the share of the mask's own pixels (not of the frame).
"differ at mask size", "of them specks", "% of mask", "IoU" and the two enlarged columns are for ALL rings of the JSON (slit holes in);
"the SVG as written differs, px" is for the rings the SVG holds (slit holes left out). Run of 2:15 AM. BD195's front was not approved then.

| weapon | view | pieces | of them under 200 px | of them slivers | holes | of them thin slits | slits left out of the SVG (px) | dropped: pieces (px) | dropped: holes (px) | nodes traced | nodes kept | largest distance, px | differ at mask size, px | of them specks | % of mask | IoU | the SVG as written differs, px | differ enlarged, % of mask | IoU enlarged |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BD140 | front view | 6 | 5 | 5 | 22 | 15 | 15 (282) | 253 (169) | 425 (419) | 20250 | 4088 | 0.250 | 2158 | 1454 | 0.2451 | 0.99755 | 2547 | 0.1854 (4x) | 0.99815 |
| BD140 | side view | 6 | 5 | 4 | 13 | 12 | 12 (492) | 73 (156) | 80 (149) | 12196 | 2967 | 0.224 | 381 | 381 | 0.1092 | 0.99891 | 879 | 0.1705 (4x) | 0.99830 |
| BD191 | approved picture | 1 | 0 | 0 | 0 | 0 | 0 (0) | 132 (58) | 255 (80) | 24818 | 4554 | 0.250 | 1615 | 591 | 0.0716 | 0.99928 | 1615 | 0.0671 (4x) | 0.99933 |
| BD191 | strict front view | 1 | 0 | 0 | 17 | 12 | 12 (289) | 173 (272) | 263 (528) | 26828 | 8828 | 0.224 | 1018 | 1018 | 0.0457 | 0.99954 | 1313 | 0.0836 (4x) | 0.99916 |
| BD191 | side view | 1 | 0 | 0 | 17 | 12 | 12 (363) | 32 (49) | 189 (416) | 17854 | 5528 | 0.224 | 575 | 575 | 0.0417 | 0.99958 | 944 | 0.0746 (4x) | 0.99925 |
| BD195 | front view (not approved) | 4 | 3 | 3 | 20 | 10 | 10 (328) | 139 (48) | 733 (635) | 51024 | 5766 | 0.250 | 3799 | 1727 | 0.2226 | 0.99778 | 4189 | 0.2148 (4x) | 0.99786 |
| BD195 | side view | 2 | 1 | 1 | 6 | 5 | 5 (142) | 43 (106) | 75 (154) | 10964 | 2576 | 0.224 | 318 | 318 | 0.1035 | 0.99896 | 462 | 0.1659 (4x) | 0.99834 |
| BD197 | front view | 7 | 6 | 6 | 17 | 3 | 3 (69) | 484 (428) | 421 (393) | 37474 | 9426 | 0.250 | 3329 | 1913 | 0.1454 | 0.99855 | 3415 | 0.1257 (4x) | 0.99874 |
| BD197 | side view | 3 | 2 | 2 | 17 | 10 | 10 (190) | 182 (334) | 239 (526) | 26000 | 9518 | 0.224 | 1071 | 1071 | 0.0636 | 0.99936 | 1266 | 0.1106 (4x) | 0.99889 |
| BD201 | front view | 2 | 1 | 1 | 13 | 4 | 4 (62) | 334 (92) | 560 (390) | 26044 | 6026 | 0.250 | 2477 | 1434 | 0.1125 | 0.99888 | 2565 | 0.0887 (4x) | 0.99911 |
| BD201 | top view | 5 | 4 | 4 | 6 | 6 | 6 (99) | 115 (256) | 155 (286) | 13142 | 4389 | 0.224 | 677 | 677 | 0.0477 | 0.99952 | 779 | 0.0745 (4x) | 0.99926 |
| BD77 | front view | 5 | 2 | 3 | 10 | 1 | 1 (13) | 189 (166) | 524 (385) | 50508 | 14902 | 0.250 | 2841 | 1368 | 0.2190 | 0.99781 | 2854 | 0.2207 (4x) | 0.99780 |
| BD77 | side view | 10 | 8 | 8 | 17 | 17 | 17 (430) | 80 (182) | 77 (178) | 17056 | 3926 | 0.224 | 438 | 438 | 0.0737 | 0.99926 | 876 | 0.1212 (4x) | 0.99879 |
| SW127 | front view | 7 | 6 | 6 | 5 | 4 | 4 (67) | 230 (206) | 117 (151) | 15244 | 3091 | 0.250 | 1483 | 913 | 0.1055 | 0.99895 | 1579 | 0.0798 (4x) | 0.99920 |
| SW127 | side view | 1 | 0 | 0 | 13 | 13 | 13 (482) | 41 (42) | 68 (145) | 11314 | 3229 | 0.224 | 242 | 242 | 0.0596 | 0.99940 | 731 | 0.1312 (4x) | 0.99869 |
| SW184 | front view | 2 | 0 | 0 | 9 | 0 | 0 (0) | 199 (70) | 501 (168) | 36754 | 7750 | 0.250 | 2547 | 938 | 0.1652 | 0.99835 | 2547 | 0.1439 (4x) | 0.99856 |
| SW184 | side view | 4 | 3 | 2 | 5 | 3 | 3 (76) | 106 (204) | 144 (259) | 13030 | 4300 | 0.224 | 588 | 588 | 0.1607 | 0.99839 | 665 | 0.2532 (4x) | 0.99747 |
| SW187 | front view | 2 | 1 | 1 | 15 | 3 | 3 (51) | 282 (116) | 618 (483) | 33162 | 7098 | 0.250 | 3016 | 1661 | 0.2380 | 0.99762 | 3097 | 0.1914 (4x) | 0.99809 |
| SW187 | side view | 2 | 1 | 1 | 8 | 2 | 2 (31) | 34 (53) | 88 (207) | 14344 | 3077 | 0.224 | 321 | 321 | 0.0661 | 0.99934 | 353 | 0.1138 (4x) | 0.99886 |
| SW190 | front view | 11 | 9 | 10 | 26 | 2 | 2 (38) | 1186 (721) | 537 (390) | 54062 | 17073 | 0.250 | 4482 | 3000 | 0.2105 | 0.99790 | 4532 | 0.1814 (4x) | 0.99819 |
| SW190 | side view | 2 | 1 | 1 | 15 | 11 | 11 (312) | 80 (87) | 105 (240) | 18690 | 6221 | 0.224 | 420 | 420 | 0.0643 | 0.99936 | 737 | 0.1610 (4x) | 0.99839 |
| SW216 | front view | 1 | 0 | 0 | 4 | 0 | 0 (0) | 65 (38) | 264 (99) | 25656 | 4689 | 0.250 | 1600 | 474 | 0.0822 | 0.99918 | 1600 | 0.0775 (4x) | 0.99923 |
| SW216 | side view | 4 | 3 | 3 | 5 | 4 | 4 (90) | 52 (76) | 41 (86) | 12184 | 3964 | 0.224 | 209 | 209 | 0.0385 | 0.99962 | 301 | 0.1007 (4x) | 0.99899 |
| SW218 | front view | 1 | 0 | 0 | 39 | 2 | 2 (34) | 963 (280) | 644 (451) | 55288 | 14994 | 0.250 | 4076 | 2299 | 0.2872 | 0.99713 | 4125 | 0.2547 (4x) | 0.99746 |
| SW218 | side view | 4 | 3 | 3 | 43 | 8 | 8 (220) | 165 (166) | 230 (544) | 39984 | 14150 | 0.224 | 907 | 907 | 0.0870 | 0.99913 | 1131 | 0.2249 (4x) | 0.99775 |
| TR157 | front view | 2 | 0 | 0 | 3 | 3 | 3 (53) | 97 (68) | 195 (182) | 19356 | 2853 | 0.250 | 1447 | 695 | 0.0570 | 0.99943 | 1566 | 0.0490 (4x) | 0.99951 |
| TR157 | side view | 3 | 1 | 1 | 8 | 7 | 7 (254) | 21 (44) | 95 (190) | 18724 | 4923 | 0.224 | 293 | 293 | 0.0272 | 0.99973 | 551 | 0.0642 (4x) | 0.99936 |
| TR251 | front view | 2 | 1 | 1 | 38 | 6 | 6 (184) | 244 (85) | 696 (574) | 32900 | 6766 | 0.250 | 2980 | 1686 | 0.1274 | 0.99873 | 3183 | 0.1071 (4x) | 0.99893 |
| TR251 | side view | 5 | 4 | 4 | 1 | 1 | 1 (14) | 56 (106) | 85 (134) | 12466 | 4400 | 0.224 | 311 | 311 | 0.0332 | 0.99967 | 325 | 0.0713 (4x) | 0.99929 |
| TR284 | front view | 3 | 2 | 2 | 19 | 2 | 2 (26) | 210 (113) | 495 (359) | 28560 | 6414 | 0.250 | 2340 | 1320 | 0.1612 | 0.99839 | 2382 | 0.1412 (4x) | 0.99859 |
| TR284 | side view | 3 | 2 | 2 | 9 | 4 | 4 (80) | 84 (154) | 143 (358) | 17024 | 5749 | 0.224 | 625 | 625 | 0.0548 | 0.99945 | 707 | 0.0960 (4x) | 0.99904 |
| TR287 | front view | 3 | 2 | 2 | 12 | 4 | 4 (90) | 544 (196) | 672 (399) | 33314 | 7358 | 0.250 | 3367 | 1956 | 0.1555 | 0.99845 | 3473 | 0.1139 (4x) | 0.99886 |
| TR287 | side view | 4 | 3 | 3 | 19 | 14 | 14 (316) | 136 (172) | 279 (548) | 22570 | 7623 | 0.224 | 927 | 927 | 0.0777 | 0.99922 | 1250 | 0.1426 (4x) | 0.99857 |
| TR54 | front view | 3 | 2 | 2 | 5 | 1 | 1 (16) | 122 (86) | 419 (239) | 29402 | 6616 | 0.250 | 2092 | 943 | 0.1135 | 0.99887 | 2111 | 0.1007 (4x) | 0.99899 |
| TR54 | side view | 2 | 1 | 1 | 6 | 5 | 5 (94) | 44 (69) | 172 (297) | 13208 | 4550 | 0.224 | 474 | 474 | 0.0666 | 0.99933 | 570 | 0.1193 (4x) | 0.99881 |
| TR94 | approved picture | 3 | 2 | 2 | 4 | 4 | 4 (132) | 55 (34) | 245 (122) | 13696 | 2151 | 0.250 | 990 | 480 | 0.0412 | 0.99959 | 1141 | 0.0391 (4x) | 0.99961 |
| TR94 | strict front view | 2 | 1 | 1 | 16 | 16 | 16 (520) | 33 (42) | 219 (582) | 14182 | 3372 | 0.224 | 750 | 750 | 0.0341 | 0.99966 | 1278 | 0.0465 (4x) | 0.99953 |
| TR94 | side view | 3 | 2 | 2 | 15 | 15 | 15 (354) | 32 (60) | 169 (424) | 12858 | 3904 | 0.224 | 584 | 584 | 0.0392 | 0.99961 | 946 | 0.0633 (4x) | 0.99937 |

## Slivers (added Dec 4, 2026, about 2 AM Mountain Time, by sweetheart_b_worker; all MEASURED unless marked)

A sliver is a thin strip of mask lying along an edge of the body: on the soft masks a place where the cover dips under half between the body
and its outermost pixels, on the hard masks a row of pixels that touches the body only by corners or not at all. It is not a part of the weapon.
On import every path becomes its own curve object, so the slivers are told apart by a rule and named.

**The rule** (`is_sliver` in `outlines.py`; its numbers are in every JSON under `check.sliver_rule`). A piece is a sliver when all three hold:

1. **Small:** its area is under 200 px, or it is under 3 px across over its whole length (the short side of the smallest turned rectangle
   around it is under 3 px), however long it is.
2. **Thin:** its width is under 3.0 px. Width = area divided by the long side of that rectangle.
3. **Along a larger piece:** its nearer side lies within 3.5 px of a ring (outer line or hole) of a larger piece along more than half of its
   length. The ring is walked in steps of 0.25 px and cut into slices 1 px long along the rectangle's long side; in each slice the smallest
   distance to a larger piece counts. "Larger piece" = any piece that is not small in the sense of point 1.

**How the numbers were set.** I looked at every measured piece enlarged (sheets in `out/slivers/`, tiles at 6x to 10x; my viewer showed them
at about 0.7 of that, so at 4.3x or more) and compared the rule with what I saw.

- Width: the widest sliver is 2.58 px wide (SW216 side, 99.5 px), the next 2.50; the one small piece that is not thin is 4.05 px wide. 3.0 lies between.
- Distance: with 3.0 px two pieces that are slivers by eye failed (TR54 front `sliver_002`, a streak along the top edge, share of length 0.47;
  TR284 front `sliver_001`, a fleck in the soft fringe, share 0.50). With 3.5 px and with 4.0 px every verdict is what I saw (shares 0.59 and 0.63
  for those two, a thin margin). With 4.5 px the cut-off tip of SW184 (below) would be called a sliver. Tried: 2.0, 2.5, 3.0, 3.25, 3.5, 4.0, 4.5, 5.0, 6.0 px.
- Area: the lead's bound of 200 px misses two strips that are slivers by eye and by every other number: BD77 front `sliver_001` (224.7 px,
  215.3 px long, 1.04 px wide, 1.1 px from the arrow shaft along all of its length) and SW190 front `sliver_001` (264.3 px, 182.6 px long,
  1.45 px wide, 0.7 px from the edge of a hole of the body, inside that hole). That is why "small" also takes any piece under 3 px across.
  Without that addition these two would be `piece_003` and `piece_002`.

**Counts, all 36 views (run of 1:58 AM):**

- 126 pieces = 43 real pieces + 83 slivers. Per view in the first table, column "of them slivers". 28 of the 36 views hold at least one sliver;
  41 slivers are in views with a soft mask, 42 in views with a hard mask.
- The 83 slivers: 7.3 to 264.3 px of area (2,341 px together), 7.0 to 215.3 px long, 0.13 to 2.58 px wide; the gap to the larger piece
  (median along the sliver) is 0.64 to 3.3 px; 78 of the 83 lie within 3.5 px along all of their length, the lowest share is 0.59.
- 9 slivers lie inside a hole of the body, along the hole's edge (BD197 side, SW187 front and side, SW190 front two, SW218 side, TR251 front,
  TR284 front and side). The hole is the real opening there (450 to 79,270 px), not a slit.
- **Small pieces that are NOT slivers: 2.** Neither is a loose bead or a chain link; both are the last pixels of a part, cut off from it by a gap in the hard mask:
  - SW184 side view `piece_002`: x 1113 to 1117, y 1013 to 1021; 19.5 px, 8.0 px long, 2.44 px wide. The end of a pointed tip; it stands on
    end to the body (within 3.5 px along 0.44 of its length), so it is thin but not along an edge. The curve of the tip ends a few pixels short there.
  - BD140 side view `piece_002`: x 1152 to 1159, y 3681 to 3687; 26.5 px, 6.5 by 6.3 px, width 4.05 px. A round crumb at the end of the tassel,
    2.5 px below the body; not thin.
- Real pieces per view: one, except BD77 front and side 2 (bow and arrow), TR157 front and side 2 (two daggers), SW184 front 2 (the body and
  the ring with crystals that floats above the wings, 57,333 px, a real separate thing; looked at), SW184 side 2 and BD140 side 2 (the two cut-off ends above).

**Holes (counted only; no hole was changed).** No hole lies between a sliver and the body: a sliver is not joined to the body, so the ground
between them is open at the sliver's ends (0 thin holes within 3.5 px of a sliver). The same flaw does make holes where the strip IS joined
to the body at both ends: then the strip is part of the body and the slit of ground behind it is closed all round and counts as a hole.
With the same measure (hole under 200 px, under 3.0 px wide, within 3.5 px of another ring of its own piece along more than half of its
length): **226 of the 491 holes are such thin slits** (54 in soft-mask views, 172 in hard-mask views; 9.8 to 186.5 px each, 5,823 px together,
up to 126 px long, up to 2.59 px wide). 202 of them lie beside the outer line of their piece, 24 beside a larger hole only. Per view:
`check.thin_slit_holes`, with a list. Looked at: a sample of 24 of them on two sheets (`work/slit_holes_sample 01.jpg` and `03.jpg`): each is a
line of empty mask pixels 1 to 2 px wide, 1 to 3 px inside the edge, where the picture shows weapon. The other 202 were counted, not looked at.
(Written at 2:02 AM. Since 2:15 AM these holes are flagged in the JSON and left out of the SVG, and every one of them was looked at: see
"Thin slit holes" below. "24 beside a larger hole only" was counted by the median distance of the hole's ring to the outer line; by the
rule's own measure, share of length within 3.5 px of the outer line alone, it is 17 of the 226.)

**Nothing else moved (proof, `same_rings.py`).** The tool as it was (`outlines_before_slivers.py`) was run on today's masks into
`work/before/`, the new tool into `out/`. For all 36 views: every piece of the old file is in the new file with exactly the same outer ring
(every number equal), the same holes in the same order, the same `area_px`, `bounding_box` and `nodes`; `frame`, `units`, `rule`, `picture`
and `axis` are equal; every check value of the old file has the same value in the new one; the path data of the SVG are the same strings.
Compared: 126 pieces, 617 rings, 230,467 nodes, 756 check values, 126 SVG paths; views that differ: 0 (`work/same_rings.log`). What differs,
by design: the ids, the order (slivers last), the keys `id`, `sliver`, and the new check keys, and the `what` text. `--no-slivers` was tested on SW184
and BD140 (`work/noslivers/`): the SVG holds only the real pieces, the JSON holds the same pieces as the default run.

**Seen at 4x or more, for the build:**

- SW216 side view: `sliver_001` (99.5 px, x 1140 to 1149, y 3544 to 3582) and `sliver_002` (78.5 px, x 969 to 993, y 525 to 551) are the weapon's own
  bright rim, cut from the body by a slit in the hard mask (gap to the body 2.0 and 1.9 px, median; the slivers are up to 4.9 and 4.8 px across).
  The true edge there is the sliver's outer side (by eye); the body's curve runs inside the rim. With `--no-slivers` the rim is missing at these two places.
- TR251 side view: four slivers in one column (x 1158 to 1164, y 2148 to 2200), one broken strip beside the hilt's edge.
- BD77 side view: eight slivers 1.0 to 1.8 px wide, 8 to 22 px long, beside the edges of bow and arrow.
- The hard masks (side, strict front, top views) have stepped edges with single pixels standing off them; that is where their slivers and most of the thin slit holes come from.

## Thin slit holes (added Dec 4, 2026, 2:22 AM Mountain Time, by sweetheart_b_worker; all MEASURED unless marked)

A thin slit hole is a line of empty mask 1 to 2 px wide, closed all round, lying just inside the edge of its piece (or just inside the edge
of a real hole): the mask's flaw that makes slivers where the strip is loose, and makes a hole where the strip is joined to the body at both
ends. In Blender a hole is a spline inside its piece's curve and cannot be picked out by name. So the tool flags them and leaves them out
of the SVG.

**The rule** (`check.slit_rule` in every JSON; the sliver measure, used on holes). A hole is a thin slit when all three hold:

1. its area is under 200 px;
2. its width is under 3.0 px (area divided by the long side of the smallest turned rectangle around it);
3. it lies within 3.5 px of another ring of its own piece (the outer line or a larger hole) along more than half of its length.

Only holes of pieces of 200 px or more are measured. The rule was not changed by the look below.

**What is done with them.**

- JSON: nothing is removed. Every hole stays in `holes`, in its place; `holes_slit` (one true or false per hole) flags the slits, and
  `check.thin_slit_holes_list` has each one's numbers with `"slit": true`.
- SVG: the slit holes are left out (default). `--keep-slits` writes them as before. The SVG's comment line says which it is and how many
  were left out in that view. 3 of the 38 views have no slit hole (BD191 approved picture, SW184 front, SW216 front).
- Check: both numbers, see "The check": all rings against the mask, and the SVG as written against the mask.
- Slivers inside a real hole (9): unchanged, still paths `sliver_NNN`.

**Counts (run of 2:15 AM, 38 views).** 241 of the 517 holes are thin slits: 64 in the 18 soft-mask views, 177 in the 20 hard-mask views.
The 17 weapons 226 (as counted at 1:58 AM), BD195 15 (front 10, side 5). 9.8 to 186.5 px each, 6,292 px together; up to 126.2 px long, up
to 2.59 px wide; 14 are over 60 px. 221 lie beside the outer line of their piece, 20 beside a larger hole only (by the rule's own measure).
In 8 views every hole is a slit, so the SVG has no hole there: BD201 top (6), BD77 side (17), SW127 side (13), TR157 front (3), TR251 side (1),
TR94 approved picture (4), TR94 strict front (16), TR94 side (15). Per view: the first table, columns "of them thin slits" and "slits left
out of the SVG (px)".

**Looked at: all 241**, on 30 sheets (picture left, mask right, the hole's ring magenta, 6x to 8x; the sheets are 1,072 px at most, so my
viewer showed them at full size). The 14 over 60 px and the 9 named below come first (sheets 1 to 6). The sheets I looked at are kept in
`work/slits_look/`; on them one tile, BD195 front hole 11 (126 px long, slanted), was reduced to 2.8x. I then changed how `slits_sheet.py`
cuts the three holes longer than 100 px into stretches (that one, SW127 side hole 1, TR157 side `piece_002` hole 1), made the sheets in
`out/slits/` again and looked at those three again at 6x (sheets 3, 4, 5). The other 238 tiles are drawn by the same lines of the script
as before and only stand at other places on the sheets (STATED from the script; the two sets were not compared pixel by pixel). What I saw: every one is a line or a small fleck of empty mask, 1 to 3 px inside the outer line or the edge of a real hole,
with only the edge's rim on its far side. **None is a gap between two parts of a weapon** (no gap between blades, no chain link, no slot).
So no hole was taken back and the rule stands as it was.

`slits_sheet.py` also measured, per hole, the share of its pixels where the picture is within 12 levels of the ground colour (110, 110, 112):
0.00 for 182 of the 241 (the picture shows weapon all along the slit), under 0.5 for 50 more, 0.5 or more for 9. For those 9 the colour
cannot tell weapon from ground; by eye each lies inside the weapon's edge line, the weapon is grey or in soft shadow there:

- BD191 side view hole 15 (12.5 px, x 1015 to 1017, y 554 to 561, share 1.00): a grey fleck in the shaft, 3 px inside its edge.
- BD201 front view hole 10 (23.1 px, share 0.67); BD77 side view `piece_002` hole 3 (14.5 px, 0.53); TR54 side view hole 3 (19.5 px, 0.60):
  lines 1 px wide along the edge of a grey or dark part.
- TR251 front view holes 33, 35, 36, 37, 38 (13.2 to 41.7 px, 0.50 to 0.74): one broken line along the lower left edge (x 435 to 668,
  y 2124 to 2336), 1.5 px inside the outer line, where the weapon is grey-brown.

UNKNOWN: what the artist meant at these 9 places; they hold 218.9 px together. All 9 are in the JSON and come back with `--keep-slits`.

**What the rule cannot tell (STATED, from how it is built, not met in these 18 weapons).** A real gap is safe when it has thick weapon on both
sides (it is then not near another ring along half its length) or is 3 px wide or more, or 200 px or more. A real gap under 3 px wide and
under 200 px that runs within 3.5 px of the outer line, for example the gap behind a string or wire under 3.5 px thick, would be flagged.
For a new weapon: look at its sheet in `out/slits/` before trusting the default SVG.

**Nothing else moved (proof, `same_rings.py`).** `work/before_slits/` is a copy of the SVG and JSON of all 38 views as they were at 2:08 AM,
before this change. Compared with `out/` (default run of 2:15 AM), `work/same_rings_slits_default.log`: all 38 views SAME. In the JSON every
piece has the same outer ring, the same holes in the same order, the same `area_px`, `bounding_box` and `nodes` (132 pieces, 649 rings,
238,809 nodes); 1,140 old check values are equal (in `thin_slit_holes_list` the added `"slit": true` aside); `holes_slit` agrees with the
list, hole by hole. In the SVG, read as text ring by ring: of the 649 rings of the old files 408 are in the new files as the identical
strings, in the same order, and the 241 missing ones are exactly the holes flagged in `holes_slit`.
Compared with a run with `--keep-slits` (`work/keep_slits/`, 2:17 AM), `work/same_rings_keep_slits.log`: all 38 views SAME, all 649 rings the
identical strings; and by a second script on the raw text: the `d` strings of all 132 paths in all 38 SVG are identical to the old files, and
the files differ only in the comment line. What differs by design in the default run: the SVG's comment line and its missing slit holes; in
the JSON the keys `holes_slit`, `slit` in the list, the new check keys and the `what` text; on the check picture the slit holes are magenta
and the head line counts them. The file `same_rings.py` as it was for the sliver proof: `work/same_rings_before_slits.py`.

## BD195 Eclipse staff: how its front was handled while it was not approved (added Dec 4, 2026, 2:08 AM Mountain Time, by sweetheart_b_worker)

No longer so: approved with version B on December 4, 1:42 PM; see the note at the top of this page. Left as written:

STATED from `mw/views/fronts_not_approved.json` and `lead/status.json`: Brandon has not picked BD195's shaft; the front used here is version B,
made ahead of his pick; the side view is side_t9, gate NOT PASSED. `profiles.py` marks this in its `landmarks.json` (`front_not_approved`),
and `outlines.py` carries it on:

- the front's files are named `... BD195 Eclipse staff front view (not approved) outline for Blender.svg` and `... front view (not approved)
  outline polygons.json` (a three-view weapon would get `front picture (not approved)`); the side view's names are the usual ones;
- the front's JSON holds `"front_not_approved": true`, `front_not_approved_label` and `front_not_approved_why`; `"view"` is
  `front view (not approved)`; `numbers.json` holds `front_not_approved` for the weapon;
- the SVG's comment line ends with FRONT NOT APPROVED (version B, made ahead of Brandon's pick); the check picture carries the same words in orange.

When the entry leaves `fronts_not_approved.json` and the picture is in `references/approved/`, both tools run the usual way; `outlines.py`
then removes the SVG and JSON with "(not approved)" in the name by itself. Scripts that tell soft masks from hard ones by the view's word must
take `front view (not approved)` as a soft-mask view.
MEASURED (2:07 AM): SW216 and TR94 run before and after this change gave 5 SVG and 2 check JPG with the same sha256.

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
  by the leaf edges (the largest 99.5 px). They are in the files as their own paths, named `sliver_NNN` (column "of them slivers"; rule and counts under "Slivers").
  "Under 200 px" alone is not the test: two pieces under 200 px are not slivers and two slivers are over 200 px.
- **Soft edges of the fronts.** The half-cover line sits inside the soft fringe of the mask. The outermost point of the curve lies up to
  4.0 px (SW187 front, bottom; next 3.9 px, SW190 front, left) inside the first pixel with one-eighth cover; every side is in the second table. Tips are that much shorter than the faintest edge of the cut-out.
- **Hard masks** (side, strict front, top views) have no part cover; nothing falls below half cover there. Their edges are rough
  in places; by eye, around the arrow head of BD77 in the side view the line runs a few pixels off the picture's edge (not measured).
  The curve follows the mask, not the picture.
- Pieces per view of the five: BD77 front 5, side 10; BD197 front 7, side 3; SW218 front 1, side 4; TR157 front 2 (the two daggers), side 3;
  SW216 front 1, side 4. Real separate things: BD77 two (bow and arrow), TR157 two (two daggers), the others one. Without the slivers
  (MEASURED, run of 1:58 AM): BD77 front 2, side 2; BD197 1 and 1; SW218 1 and 1; TR157 2 and 2; SW216 1 and 1.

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
| BD195 | front view (not approved) | soft | 4 | 6 | 2 | 20 | 1.4, 0.7, 0.8, 3.1 | 20738 | 3554 | 515 |
| BD195 | side view | hard | 2 | 1 | 1 | 6 | 0.0, 0.0, 0.0, 0.0 | 4725 | 83 | 30 |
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
| SW190 | side view | hard | 2 | 1 | 1 | 15 | 0.0, 0.0, 0.0, 0.0 | 7453 | 44 | 20 |
| SW216 | front view | soft | 1 | 1 | 1 | 4 | 0.9, 1.2, 0.8, 2.0 | 9086 | 4438 | 686 |
| SW216 | side view | hard | 4 | 1 | 1 | 5 | 0.0, 0.0, 0.0, 0.0 | 4715 | 69 | 34 |
| SW218 | front view | soft | 1 | 4 | 3 | 39 | 1.1, 2.7, 2.9, 1.2 | 19011 | 16181 | 3337 |
| SW218 | side view | hard | 4 | 2 | 2 | 43 | 0.0, 0.0, 0.0, 0.0 | 14463 | 83 | 52 |
| TR157 | front view | soft | 2 | 3 | 3 | 3 | 2.0, 2.1, 2.2, 0.0 | 7713 | 4892 | 388 |
| TR157 | side view | hard | 3 | 2 | 2 | 8 | 0.0, 0.0, 0.0, 0.0 | 7811 | 33 | 12 |
| TR251 | front view | soft | 2 | 3 | 2 | 38 | 0.7, 1.6, 0.7, 0.0 | 11885 | 4098 | 1032 |
| TR251 | side view | hard | 5 | 4 | 4 | 1 | 0.0, 0.0, 0.0, 1.0 | 4881 | 69 | 32 |
| TR284 | front view | soft | 3 | 5 | 2 | 19 | 2.2, 0.9, 0.4, 0.1 | 10882 | 3447 | 893 |
| TR284 | side view | hard | 3 | 3 | 3 | 9 | 0.0, 0.0, 0.0, 0.0 | 6854 | 102 | 45 |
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
- The default SVG is not the mask's line at the 241 thin slit holes: it is filled there (6,817 pixels in the 38 views). That is meant; the JSON and `--keep-slits` give the line as traced.
- BD195's front was not approved when this was written. Brandon has since approved version B (December 4, 1:42 PM), which its curves, counts and table rows are of.
- The tables above are from the run of 2:15 AM, Dec 4, 2026, on the masks at frame size (`thin_parts.py` at 2:18 AM). A later run writes fresh `out/table.md` and
  `out/numbers.json`; this README's tables do not change by themselves.
