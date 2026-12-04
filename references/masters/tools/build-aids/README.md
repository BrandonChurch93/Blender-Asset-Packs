# Build-aid package: how it is put together and how it was checked

Written by the Building chat, December 4, 2026, 3:39 AM Mountain Time. Words on the numbers: MEASURED = run or looked at here; STATED = taken from a file or a source, not run; UNKNOWN = not known.

The build aids themselves (high-resolution fronts, side views, masks, outline numbers and curves) are in the build repo, `references/build-aids/` (private). This folder holds no picture: only the tools that pack them and the record of the independent check.

## What is here

- `collect.py`: copies every aid of the 17 approved weapons into the build repo's `references/build-aids/<CODE>/`, writes `index.json` and `MANIFEST.sha256`, and keeps the Eclipse staff (BD195, shaft not chosen) apart in `not-approved/BD195/`.
- `readme_aids.py` and `readme_extra.json`: write the package's README. Every count in it is computed from the files at the moment of writing; the sentences that are judgement are in `readme_extra.json`.
- `masters_readme.py`: writes the high-resolution part of this repo's `references/masters/` notes.
- `record_hires_tools.sh`, `record_aids_tools.sh`: copy the records into this repo (no pictures over 400 KB).
- `check/`: the independent check of the package by a second worker who built none of it, with its scripts, logs and results: `report.md` (the package as first packed), `report_AB.md` (the outline files), `report_closed.md` (the rule that makes the mask closed for tracing; `report_closed_0252.md` is its first run on an earlier form of the rule), and `report_C.md` when it is written (the whole package after the last repack).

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

The edge mend of three high-resolution fronts (SW127, BD77, TR94; one box each) was checked by a different worker, who made none of it. Its record is under `../hires/second/mendcheck/`, the maker's under `../hires/mend/`, the lead's own counts and trials under `../hires/lead/`.

## Not done yet

- The check of the whole package once more after the last repack (packed and pushed to the build repo at 3:39 AM with 381 of 381 checksums OK): running as this is written; its result goes into `check/report_C.md`.
- UNKNOWN: how Blender's own importer reads the outline files. Blender has not been opened; it stays closed until Brandon gives the word to build.
