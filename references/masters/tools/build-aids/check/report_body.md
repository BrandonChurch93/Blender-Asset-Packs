# Check of the build-aid package (references/build-aids/)

By bardic_worker, for the lead. Begun 2:08 AM, written {{NOW}} Mountain Time, December 4, 2026. Read only: nothing outside `mw/build_aids/check/` was changed, no picture calls, no git.

Words on the numbers: MEASURED = my own script or my own eyes, here. STATED = copied from a file, not measured by me. UNKNOWN = not known.

## Result in short

- Weight 3 (a wrong file, a mask that does not lie on its picture, a wrong mapping): **0**.
- Weight 2 (a number or name differs): **2**. README.md is not in the manifest; the mask "closed for tracing" is not what its words say ("nothing removed").
- Weight 1 (a word): **4**.
- The five weapons without a second look were known; they are three now (SW127, SW187, SW216). Not a finding.

## Which state was checked

- MEASURED (file dates): the folder was packed again at 2:16:31 to 2:16:39 AM, in the middle of the check. The 17 folders, `index.json` and `MANIFEST.sha256` were written again; `README.md` and `not-approved/BD195/` (29 files) are new; SW218 and BD77 gained a second look; the second look of SW184 and the views notes of SW187 and TR157 are newer than my first run.
- First run, 2:08 to 2:16 AM, on the pack before that: manifest (344 lines), bytes, format, index, outline, mapping, mask against picture: 0 findings.
- Second run, 2:19 to 2:24 AM, on the pack as it is now: manifest, index, format, bytes, outline and mapping again, all 17. MEASURED: the results of format, outline and mapping are the same number for number; bytes and index differ only by the two new second looks (SW218, BD77: 19 files become 20).
- Mask against picture (item 4), the closed mask, the narrow places and the mirror and turn scores were measured between 2:10 and 2:19 AM and not run a second time. They hold for the pack as it is now for this reason, MEASURED: every PNG in the 17 folders but one carries a date before 2:00 AM and equals its source byte for byte in both runs; the one is BD201's top mask, written again at 2:16:34 AM, and its pixels equal the same work mask turned the same way in both runs.
- The lead's word of 2:22 AM: the pack is not written again before this report; README.md is a test writing with two open places (second look sentence, slit holes line), which I left out.

## Overview per weapon (all MEASURED, on the pack as it is now)

{{TABLE}}

Reading the table: "largest cluster" is the largest connected group of picture pixels more than 12 levels off the ground that lie where the mask is 0. In the fronts there are none. In the side, top and strict front views they are the drawn rim outside the hard mask (see item 4).

## Item by item

### 1. Manifest

- MEASURED: 375 lines, 375 files there, 375 sha256 right (my own hashing, and `sha256sum -c` ends with 0).
- MEASURED: 376 files are in the folder besides the manifest itself. The one not listed is `README.md`. Finding 2a.
- MEASURED: `index.json` names 345 files in the 17 folders and 29 in `not-approved/BD195/`; with `index.json` itself that is the 375 of the manifest. Nothing is in a folder that the index does not name, nothing named is missing, no folder but the 17 and `not-approved/BD195/`. `README.md` is not named in the index.

### 2. Same bytes as the source

- MEASURED: every copied file has its source's bytes: 18 a weapon (17 where there is no second look; 21 for BD191 and TR94), 0 differ. Nothing at the sources is missing from a folder, nothing in a folder is without a source. Sources: `mw/hires/<CODE>/out/`, `mw/hires/second/<CODE>/look.md`, `wap2/references/masters/views/<CODE>/`.
- MEASURED: the 17 approved pictures are the same bytes in the clone and in `wap2/references/approved/`.
- MEASURED: every frame-size mask (17 approved-picture masks, 16 side, 2 strict front) equals the source mask named in `landmarks.json` pixel for pixel, and byte for byte.
- MEASURED: BD201's top mask equals the work mask `mw/views/BD201/work/top_t3_mask.png` (2160x3840, upright) turned **a quarter turn anticlockwise** (numpy `rot90` with k = 1); pixels equal, bytes not, as it must be. Proof on the picture: turned anticlockwise it overlaps what the top-view picture shows (pixels more than 12 levels off the ground) with 0.9813 (intersection over union), 17,088 picture px outside it; turned clockwise 0.6175, 340,230 picture px outside it. By eye as well (item 8).

### 3. Pictures and masks as files

- MEASURED, all 17: 7 PNGs a weapon with the approved picture (9 for BD191 and TR94). Size in the name = size of the file = size in the index, for PNG and JPG. Pictures 8-bit, colour type 2 (RGB, no alpha); masks 8-bit, colour type 0 (grey); none interlaced; no chunk but IHDR, IDAT, IEND in any of them (so no colour profile, no text). The four corners of every picture are 110,110,112. 0 faults.

### 4. Mask against picture

- MEASURED, fronts, all 17, approved picture with its mask, hi-res front with its mask, hi-res front with its closed mask: same size; where the mask is 0 the picture is exact ground, 0 pixels break it; 0 pixels more than 12 levels off the ground lie where the mask is 0.
- MEASURED, side views (16), top view (1), strict fronts (2): same size; the masks are hard (0 and 255 only). Where the mask is 0 the picture is not exact ground in 31,071 to 128,805 px a view and more than 12 levels off in 14,218 to 79,236 px. All of it is the drawn rim: no such pixel is farther than 6.2 px from the mask (5.0 to 6.2 px per view), 0 pixels that are not exact ground lie farther than 8 px from the mask. Largest cluster per view in the table (largest of all: SW218 side 14,320 px, x 862 to 2078, y 319 to 2637, the rim round the many thin edges of the head; TR94 side 6,922 px, x 484 to 1680, y 149 to 843, the rim of the round head).
- MEASURED, "mask clearly narrower than its picture": I wrote the lead's rule again from `mw/views/lead/mask_narrow.py` (per piece of the mask: picture pixels more than 12 off and outside the mask, at least 5 px and at least a quarter of the mask's width, over 20 rows or more) and ran it on the package's files: the places it finds are the same as `mw/views/lead/mask_narrow.json` row for row in all 19 views: SW184 rows 847 to 878; SW218 983 to 1014; SW190 159 to 183 and 3661 to 3688; BD77 792 to 826 and 920 to 972; BD140 3061 to 3106. These are the five known. No other view has a place by that rule.
- MEASURED, by a looser rule of my own (the whole row, picture a quarter wider than the mask, 20 rows up) two thin tips show beyond the five: finding 1a.
- MEASURED: no mask is mirrored, turned or moved. For all 70 pairs (17 x approved, hi-res, hi-res closed; 16 side; 1 top; 2 strict front) the overlap of mask and picture is highest with the mask as it is, against mirrored left-right, mirrored top-bottom, turned half, and moved 4 px each way. Lowest overlap as it is: 0.9288 (SW218 side). Smallest lead over a mirror or a turn: 0.0088 (TR157 front: two daggers, close to mirror images of each other). Smallest lead over a move of 4 px: 0.0012 (TR94 side, the round head). Table at the end.

### 5. The mapping

- MEASURED, all 17: 3600x6400 to 2160x3840 (BD201 6400x3600 to 3840x2160) divides exactly 5 to 3, so plain area averaging is frame = (hires + 0.5) x 0.6 - 0.5 at pixel centres, as the index says.
- MEASURED: hi-res mask reduced against the approved-picture mask: mean difference 0.0153 to 0.0788 levels, largest 48.3 to 80.7 levels, 99.7164 to 99.9556 % of pixels within 8 levels (lowest SW190). With the approved mask moved 1 px any way the mean difference is 7 to 25 times larger in every weapon: the unmoved fit is the best.
- MEASURED: the weapon sits on the same rows and columns in both: first and last row and column at half cover are the same frame px in all 17 (for example SW127 rows 154 to 3685, columns 657 to 1498; BD201 rows 123 to 2035, columns 153 to 3687).
- MEASURED: hi-res picture reduced against the approved picture, mean absolute difference inside the mask (mean of the three channels): 0.117 to 0.141 levels. Largest single pixel (mean of three channels) 3.7 to 20.1; above 12 in SW127 (13.4), BD77 (20.1), TR94 (17.1), the three the README names as failing "largest" only (its numbers are the worst channel: 17.9, 23.5, 17.4, STATED from measures.json).
- MEASURED: `axis_hires` = `axis` / 0.6 by the edge rule the index states, in all 17 (for example SW127 1052.5 to 1754.167; BD201 658.5 to 1097.5).
- MEASURED: front and side axis agree within 2 px in all 16 side views: 0 px in 8 (SW218, SW127, SW216, BD191, BD77, BD140, TR284, TR157), 1 px in 6 (SW190, SW187, BD197, TR251, TR94, TR54), 2 px in 2 (SW184, TR287). Strict front against the approved picture: 1 px (BD191, TR94). So the lead's "0 to 2 px" holds. BD201: front `axis_y` 658.5, top `axis_y` 1069.5; these are two different lines (height in the front, depth in the top view) and cannot be compared; finding 1c is about the words.

### 6. Outline files

- MEASURED, 36 views: every SVG parses; the path data hold only M, L, Z and numbers; one path per piece, ids `piece_NNN` and `sliver_NNN`, none twice; the JSON's rings are the SVG's (largest coordinate difference 0.0); every coordinate inside the frame.
- MEASURED: 43 pieces, 83 slivers, 491 holes over the 36 views, the same as the README says.
- MEASURED: rings' area (holes taken off) against the mask's pixels at 128 or more, per view in the table: fronts +164.5 to +3,003.2 px (+0.012 % to +0.2315 %, largest BD77 front); side, top and strict front -2.5 to +641 px (-0.0004 % to +0.0413 %). My area equals each JSON's own `polygon_area_px` within 0.6 px and its `mask_pixels` exactly; the index's `mask_px_at_half_cover` equals my count in every view.
- MEASURED: the "weapon ends" in the index equal the mask's first and last row at 128 (column for BD201) in every view; the axis in the index equals the axis in the outline JSON.
- These files are to be made once more tonight (thin slit holes); checked as they are now.

### 7. index.json against the folders

- MEASURED: every file named in "views" and "files" exists; bytes and size right for all 345; one of each role where there is one (hi-res picture, its two masks, details sheet, hi-res notes, measures, three-view sheet, views notes, outline numbers, landmarks, approved mask, and side or top, strict front where they exist); gate words and cautions equal `mw/views/lead/status.json` letter for letter; every name begins "Fantasy RPG Weapon Pack 2 - <CODE> <name> "; slots S1 to S4, S6, S7, B2 to B6, T1 to T6, none twice. 0 faults.

### 8. By eye

Four weapons: SW190 (Sweetheart), BD201 and BD140 (Bardic), TR94 (Trickster). For each I made the hi-res front, its mask, its closed mask and the picture with the mask's edge drawn on it side by side, reduced; the same for the side view (BD201: top view; TR94: strict front too); and one place of the hi-res front at full size with the mask's edge drawn (the top end; BD201 the grip end). Pictures: `look_*.png` in my folder.

- BD201, by eye: hi-res mask and closed mask lie on the picture: lion's head right, grip and tassel left, three pistons and the clef on top in both; no shift, no turn, no mirror. Top-view mask lies on the top view: lion's head right, grip left, the wider head and the bumps of the coil at the picture's places. At full size (grip end) the mask's edge runs on the picture's rim.
- SW190, by eye: both hi-res masks lie on the picture (rings, wings, ribbons and both pearl swags at their places); the side mask lies on the side view (the slanted bar runs from lower left to upper right in both, the ribbon is on the left in both). At full size (top crystal) the edge runs on the rim.
- BD140, by eye: both hi-res masks lie on the picture (clef loop to the left in both); the side mask lies on the side view. Full-size crop made, not looked at.
- TR94, by eye: both hi-res masks lie on the picture; the side mask and the strict-front mask lie on their pictures (the strict front's nose tip stands out to the right in both). Full-size crop made, not looked at.
- By eye I cannot tell a shift of a few pixels at the reduced size; that is what the measured scores of item 4 are for.

## Findings by weight

### Weight 3

None.

### Weight 2

**2a. README.md is not in the manifest.** MEASURED on the pack as it is now: `MANIFEST.sha256` has 375 lines; the folder holds 376 files besides the manifest; `README.md` (37,508 bytes, written 2:16:39 AM) is the one not listed. The order's line "no file in a folder is missing from the list" is broken by this one file. The README itself says "a checksum for every file". STATED by the lead at 2:22 AM: the next writing lists it and the README then says "every file in this folder but itself".

**2b. The mask "closed for tracing" is not "the same mask with gaps closed, nothing removed".** The words: index and README, "The same mask with one-pixel gaps closed (for tracing)"; every weapon's hi-res notes, "nothing removed, N frame pixels added at half cover, none more than 1 frame pixel outside"; measures.json, `closed_mask.frame_px_removed` = 0. MEASURED on the file that is in the pack, all 17:

- Against the hi-res mask beside it the closed mask is lower at 29,039 to 110,842 pixels a weapon (and higher at 63,187 to 230,011). At 430 to 3,721 hi-res pixels a weapon the plain mask is at half cover or more and the closed one is below it; at 50 to 389 pixels the plain mask is above 0 and the closed one is 0.
- Reduced 5 to 3 by area and set against the approved-picture mask at half cover: 5 to 32 frame pixels are removed in every weapon (the notes say none). Added pixels: within 1.41 px (one step on the diagonal) in 16 weapons; TR54 has one pixel 2.24 px out. The added counts differ from the notes by a few to about 100 (SW184 2,752 against 2,647 in the notes; SW190 7,722 against 7,519).
- Cause, read in `mw/hires/tools/hires.py` lines 607 to 634 (STATED from the code, not run): the closing is done on the frame-size mask and counted there, before it is enlarged; the file in the pack is the enlargement, a different grid from the plain hi-res mask.
- What it is not: the file is not wrong and it lies on the picture (0 pixels break "mask 0 = exact ground"; overlap with the picture as it is 0.9445 and higher, and higher than mirrored, turned or moved in all 17). The differences are along the soft edge. But a reader who takes "nothing removed" as true of the 3600x6400 file is told a number that the file does not keep.
- The same holds in `not-approved/BD195/` by the same tool (its two closed masks were not counted this way; UNKNOWN in numbers).

Per weapon:

{{CLOSED}}

### Weight 1

**1a. Two thin tips where the side mask is narrower than the picture, beyond the five named, but under the rule's line.** MEASURED: TR157 side, rows 241 to 271 (the two dagger tips, columns 540 to 1615): mask 20 px a row (10 a dagger, median), picture 29 px, 9 px outside the mask (45 % of the mask's width, median). TR54 side, rows 159 to 179 (the blade tip, columns 1073 to 1086): mask 5 px a row, picture 8 px, 4 px outside (67 %). By the lead's rule neither counts: per piece the picture shows 4 to 5 px more, under the rule's 5 px, in runs of 3 to 5 rows. So "clearly narrower" by the rule is the five named and no more; these two are the same soft rim at a very thin part. A word in the two weapons' views notes would cover it: the outline of the tip is about a third narrower than drawn.

**1b. README name table: some counts are not the count of folders that hold exactly that name.** MEASURED against the index: "front, side and back views - WxH.jpg" 17, exact name in 16 (BD201: "front, top and back views"); "side and back views - notes.md" 17, in 16 (BD201: "top and back views - notes.md"); "outline by row, front and side.csv" 17, in 14 (BD201: "outline by column, front and top.csv"; BD191, TR94: "outline by row, approved, strict front and side.csv"); "outline by row drawn back on the pictures" 17, in 16 (BD201: "outline by column drawn back on the pictures"); "front view outline for Blender.svg" and "front view outline polygons.json" 17, the approved picture's outline has that name in 15 (said under the table). No row for the outline SVG and JSON of the side view (16), top view (1) and strict front (2). The index has every name right.

**1c. README, two places about the axis that do not agree in words.** The name table says the side view has the "same rows and axis column as the approved picture"; the axis paragraph says "front and side axes differ by 0 to 2 px". MEASURED: the same column in 8 of 16, 1 px in 6, 2 px in 2. And "Line the views up on their axes ... (`axis_y` for BD201)" does not say that BD201's top-view axis (row 1069.5) is another line than its front axis (row 658.5): the two are 411 px apart and are not to be laid on each other.

**1d. Paths of the work machine inside files.** MEASURED: `/home/user/workspace/...` stands in all 17 `landmarks.json`, in all 36 outline polygons JSONs and in the 17 views notes (one line each, two in one of them: "Front the side view is placed on: ..."), and in BD195's files of the same kinds. The README covers the JSON files ("Read file names from here: the paths written inside the other JSON files are those of the machine that made them"); it does not name the notes.

## README.md: its facts against the pack (all MEASURED unless said)

- 17 folders, 345 files, 265 MB: 17, 345, 264.6 MB (millions of bytes). BD195: 29 files, 30.3 MB: the same.
- The hi-res table (17 rows: size, mean / 99.9th / largest, lock, px over the limit, outline overlap, fine detail, enlarged only): every cell equals the weapon's measures.json. The "independent look" column equals the first line of each second look (13 CLEAN, THINGS NAMED; 1 FAULT, BD77; 3 without a file).
- The side-view table: gate words and cautions equal the index letter for letter in all 17; the views named are the views there.
- Outline sums 36 views, 43 pieces, 83 slivers, 491 holes: the same as my count. "226 are thin slits", "within 0.25 px of the half-cover line", "overlap 0.9971 or better": UNKNOWN, not measured by me.
- "Wherever the mask is 0 the picture is exactly 110,110,112, 0 pixels break it, in both masks of all 17": the same by my count. "The 51 high-resolution PNGs hold only IHDR, IDAT, IEND": the same (and so do all the others).
- "Front and side axes differ by 0 to 2 px": the same.
- 1 px = 0.000282222 m gives 0.6096 m by 1.08373 m: the sum is right (2160 and 3840 times 0.000282222); what Blender does is STATED there and not tried by me either.
- BD195 table (versions A and B): every cell equals its measures.json. "36,032 px, x 1038 to 1119, y 2219 to 2694": the same by my count on the two final pictures.
- Not checked, UNKNOWN: the edge numbers ("pixels darker than 40"), the 4320x7680 test, the "marks named" paragraph, the second-look examples (TR287 island 341 px, BD191 slit 198 px), the Blender importer's behaviour.

## not-approved/BD195/ (came with the repack; not in the order; a light check, all MEASURED)

- 29 files = the 29 the index names; bytes and sizes as in the index; all in the manifest with the right sha256; names begin with pack, code and name.
- 11 PNG pictures and masks: 8-bit, pictures RGB without alpha, masks grey, not interlaced, no extra chunks, corners 110,110,112.
- Front mask against both final pictures and both hi-res fronts against their masks and closed masks: same size, 0 pixels break "mask 0 = exact ground". Side view against its mask: 12,060 px more than 12 off where the mask is 0, none farther than 6.2 px from the mask (the rim, as in the others). No mask mirrored, turned or moved 4 px by the overlap score.
- The masks of versions A and B are the same pixels. Final pictures A and B differ in 36,032 px, x 1038 to 1119, y 2219 to 2694, as the index says.
- Hi-res mask reduced against the front mask: mean 0.0604, largest 57.2, 99.82 % within 8 levels; picture inside the mask 0.139 (A) and 0.141 (B). `axis_hires` 1797.5 = 1078.5 / 0.6. Front axis 1078.5, side 1079.5.
- Same bytes as a same-named file at the sources (anywhere under `mw/` or `wap2/references/`) for 25 of 29. The other four have another name at the source and were not compared, UNKNOWN: the two measures.json and the two frame-size masks (front, side).
- Its outline files were not run through the outline check of item 6: UNKNOWN.

## Mirror, turn and move scores (overlap of the mask at 128 with the picture's pixels more than 12 levels off the ground; MEASURED)

{{SCORES}}

## Files in `mw/build_aids/check/`

- `check.py` (parts manifest, bytes, format, maskpic, mapping, outline, index, narrow, closed), `eye.py`, `closed2.py`, `bd195.py`, `readme.py`, `make_report.py`.
- `res_*.json`: every number of this report per weapon and view. `before_repack/`: the results of the first run.
- `look_*.png`: the pictures of item 8.
