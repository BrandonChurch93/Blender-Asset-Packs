# Build-aid package: how it is put together and how it was checked

Written by the Building chat, December 4, 2026, 4:06 AM Mountain Time. Words on the numbers: MEASURED = run or looked at here; STATED = taken from a file or a source, not run; UNKNOWN = not known.

The build aids themselves (high-resolution fronts, side views, masks, outline numbers and curves) are in the build repo, `references/build-aids/` (private). This folder holds no picture: only the tools that pack them and the record of the independent check.

## What is here

- `collect.py`: copies every aid of the 17 approved weapons into the build repo's `references/build-aids/<CODE>/`, writes `index.json` and `MANIFEST.sha256`, and keeps the Eclipse staff (BD195, shaft not chosen) apart in `not-approved/BD195/`.
- `readme_aids.py` and `readme_extra.json`: write the package's README. Every count in it is computed from the files at the moment of writing; the sentences that are judgement are in `readme_extra.json`.
- `masters_readme.py`: writes the high-resolution part of this repo's `references/masters/` notes.
- `record_hires_tools.sh`, `record_aids_tools.sh`: copy the records into this repo (no pictures over 400 KB).
- `looks_closed_line.py`: wrote the lead's dated line at the end of each of the 19 second looks (their lines on the closed mask describe the earlier closed mask).
- `check/`: the independent check of the package by a second worker who built none of it, with its scripts, logs and results: `report.md` (the package as first packed), `report_AB.md` (the outline files), `report_closed.md` (the rule that makes the mask closed for tracing; `report_closed_0252.md` is its first run on an earlier form of the rule), and `report_C.md` (the whole package as packed at 3:35 AM).

## What the check found (MEASURED by the checker, read by the lead)

First check, on the package as packed at 2:16 AM (`check/report.md`):

- Weight 3 (a wrong file, a mask that does not lie on its picture, a wrong mapping): 0.
- Weight 2 (a number or a name differs): 2. The README was not in the manifest (mended in the collector). The mask "closed for tracing" was not what its words said: it was lower than the plain mask at 29,039 to 110,842 px a weapon. It was rebuilt, not reworded (third check, below).
- Weight 1 (a word): 4, all mended: two thin tips where a side view's mask is narrower than its drawing (TR157, TR54) are named in the notes; the README's table of file names lists every wording with its own count; the axis sentence is computed; the paths sentence names the views notes.

Second check, outline files (`check/report_AB.md`): the outline check on `not-approved/BD195/`, and an independent render of all 38 outline SVGs with a standard library (cairosvg 2.9.1; a second reading with resvg) against the masks.

- Weight 3: 0. Weight 2: 0. No SVG is read differently by a standard library than by our own fill: the pixels that differ are single edge pixels, never more than 1 px thick.
- Weight 1: 3. `slit_holes_left_out_area_px` is an area, not a count of pixels (the README says so now, with the checker's ratios). `check.polygon_area_px` differs from the rings as written by up to 0.6 px: MEASURED by the lead, it is summed before the coordinates are rounded to 3 decimals. The sentence "the SVG fills a few pixels more than the mask" did not hold as a rule and is gone: against its mask an SVG as written fills from 251 px fewer (SW127 front) to 1,491 px more (TR251 front) over the 36 views.

Third check, the rule for the mask closed for tracing (`check/report_closed.md`, on `closed.py` sha256 67ee66b3fd62639b84e47242e36f195f31e19ba88ca1b51fe3e70e9e815275fc): the new mask is the plain mask with pixels only raised to 255, never lowered, where a closing shuts gaps of up to 2 px; a real opening stays one hole; where the closing would part two pieces that the plain mask joins, the bridge is put back.

- Weight 3: 0. Weight 2: 0. All 19 masks pass (the 17 approved weapons and both versions of the Eclipse staff, whose plain masks are the same file).
- Weight 1: 2. The notes named two thin holes kept by the rule where the rule's own facts have four (TR94, TR287, BD197, TR284): the notes and the README name four now. 66 of 76 put-back groups are not needed one by one, because a second group holds the same pieces together: the rule is kept as written, so more is put back than the least possible.
- The 19 masks as written are byte for byte the files of the dry run that was checked (MEASURED by the lead: 19 of 19, by sha256).

Fourth check, the whole package as packed and pushed at 3:35 AM (`check/report_C.md`; read only, the checker's own code, no picture calls):

- Weight 3: 0. The manifest has 381 lines and all 381 hashes are right; `index.json` names 379 files with their true sizes; every picture, mask and sheet is byte for byte its source; the 17 approved pictures are byte for byte those of this repo; the three mended pictures differ from their before files only inside their boxes (SW127 6,919 px, BD77 4,156, TR94 8,497; 0 outside) and the 14 others not at all; all 19 closed masks are pixel for pixel the arrays that passed the third check; 70 mask and picture pairs fit (lowest overlap 0.9288, SW218 side; smallest lead over a mirrored, turned or moved mask 0.0012, TR94 side); the mapping from high resolution to frame holds.
- Weight 2: 3, all numbers and words, no file. (1) The mean of the lock was one off in the last digit in 5 of 17 rows (SW190, BD197, BD140, TR287, TR94): the tool summed a column in single precision. (2) The README gave the rim test on SW216 as +11.0 %, which was the reading of the earlier closed mask; with the closed mask as it is now it reads +10.6 %. (3) The second looks give numbers for the closed mask as it was before it was made again, and no line said so.
- Weight 1: 6. `index.json` does not name the README and itself (the README says 379 now); "one-pixel gaps" where the rule also shuts gaps of two pixels between parts of one piece; "pale pixels" that are in part darker than the ground (SW127 57 paler, 25 darker; TR94 102 and 4; BD77 43 and 0); "the other approved weapons have 0 to 2.93 %" where that is the range of the eleven outside the six; the Eclipse staff's role texts in `index.json` called its picture approved; the notes name files by `mw/` paths of the making machine and the README did not say where those lead.
- Could not be counted by the checker and so STATED in the README: the split of the 15 failing pixels and the best reachable "largest" (they need the lead's block solve, `../hires/why_largest.json`); the mends tried on copies of BD197 and TR251 (the copies are not in the package; the numbers are in `../hires/lead/`); everything seen by eye.

What was done with the nine: all nine are mended in numbers and words, and the package was repacked and pushed to the build repo at 4:05 AM (381 of 381 checksums OK; 60 text files changed: 19 notes, 19 measures, 19 second looks, `index.json`, the README and the checksum list; no picture, mask, sheet or curve). The maker sums the means in double precision now (`../hires/final.py`, test record `../hires/mend/means_test.json`: the five rows come out as the checker's exact values, and the 99.9th, the largest, every count and every verdict stand as before in all 19). The README gives the rim test with the plain mask and with the closed mask as it is now, says that the second looks' lines on the closed mask describe the earlier one, gives the ratios per 100 pixels of outline with their numbers, TR157's two boxes and where paths beginning `mw/` lead. Each of the 19 second looks ends with a dated line of the lead on the closed mask (`looks_closed_line.py`). The Eclipse staff's role texts in `index.json` no longer call its picture approved.

A read of the README by the worker who checked the edge mend (`../hires/second/mendcheck/readme_read_message.md`, his message word for word and what the lead did with each finding): counts right throughout; eight word findings, three of weight 2 (pale pixels that are in part darker; a cause sentence that said more than the count; who found TR94's place). All eight taken: the cause sentence is out, and the README and the notes say "a link, not a proven cause; the cause is UNKNOWN".

The edge mend of three high-resolution fronts (SW127, BD77, TR94; one box each) was checked by a different worker, who made none of it. Its record is under `../hires/second/mendcheck/`, the maker's under `../hires/mend/`, the lead's own counts and trials under `../hires/lead/`.

## Not done yet

- A second pass of the checker over the package after the nine findings of the fourth check were mended: running as this is written; its result goes into `check/report_D.md`.
- UNKNOWN: how Blender's own importer reads the outline files. Blender has not been opened; it stays closed until Brandon gives the word to build.
