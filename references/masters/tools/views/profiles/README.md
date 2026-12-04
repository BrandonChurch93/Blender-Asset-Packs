# The outlines as numbers

Per weapon: where the weapon starts and ends in every row of the frame, in the front view and in the side view, so the Blender build can read widths and depths without opening a picture.

Written December 4, 2026, 1:05 AM Mountain Time. Words used here: MEASURED = counted by the script on the files; STATED = taken over from another file; UNKNOWN = not known.

## The command

```
python3 /home/user/workspace/mw/views/profiles/profiles.py              every weapon that has an entry in lead/status.json
python3 /home/user/workspace/mw/views/profiles/profiles.py SW216 TR94   only the named ones
```

- It writes only into `profiles/out/<CODE>/` and reads everything else. Three files a weapon; older files of the same weapon are replaced.
- All weapons take about a minute and a half (MEASURED: 1 min 30 s for 17 on this machine). Run it alone; it is a heavy script.
- A weapon is STOPPED, and the others go on, when it has no entry in `lead/status.json`, when a file is missing, or when a mask does not belong to its picture (see "The belonging check"). The reason is printed. If the folder already holds files from an earlier run, a `STOPPED.txt` is put beside them, because they may no longer match the pictures; it goes away when the weapon goes through again.
- The script reads which take is the side view at the moment it runs. If somebody is working on a weapon at that moment, that weapon can stop; run it again when they are done.
- The printed lines of the last full run are in `out/last_run.log`.

## The files

All names begin with "Fantasy RPG Weapon Pack 2 - <CODE> <name> ".

### 1. "... outline by row, front and side.csv"

One line per row of the 2160x3840 frame, from the first row in which any view has weapon to the last.

| column | meaning |
|---|---|
| row | row of the frame, top row = 0 |
| front_left | first picture column with weapon in that row (left edge = 0) |
| front_right | last picture column with weapon in that row |
| front_width | right - left + 1, that is from the outermost left to the outermost right, gaps included |
| front_spans | how many separate runs of weapon the row has |
| front_runs | every run, as "x0-x1;x2-x3", both ends included |
| side_left ... side_runs | the same five for the side view |

- The first line begins with `#` and is a comment; the second line is the header. Read it with a comment sign set, for example `pandas.read_csv(path, comment='#')`.
- A view that has no weapon in a row has five empty cells there.
- Three weapons have other names and columns:
  - BD201 lies in its picture (3840x2160). Its file is "... outline by column, front and top.csv": one line per column; `front_top`, `front_bottom`, `front_height`, `front_spans`, `front_runs`, then `topview_top`, `topview_bottom`, `topview_height`, `topview_spans`, `topview_runs`. Top and bottom are picture rows (top edge = 0). The second view is a view from above, not from the side. The prefix is `topview_` so that no column is called "top_top".
  - BD191 and TR94 have three views. Their file is "... outline by row, approved, strict front and side.csv" with the prefixes `approved_` (the approved picture, in which the head is turned), `front_` (the strict front view) and `side_`.
- TR157 is two daggers and BD77 is a bow with an arrow beside it: left, right and width run across both things. Use the runs.

### 2. "... landmarks.json"

Everything in it is STATED, copied from what `tools/landmarks.py` wrote into the weapon's views folder (`<CODE>/work/landmarks_out.json`, and `landmarks_strict_out.json` for BD191 and TR94). Nothing was measured again.

- `landmarks_front_against_side` (BD201: `..._against_topview`; BD191 and TR94 also `landmarks_approved_against_strict_front`): for each landmark its name, kind, front row, side row, `offset_pct_of_length`, `round`, the two widths, `width_offset_pct`, `inside_the_gate`. Also the take, the length in px and the top and bottom row of each view as landmarks.py found them.
- `weapon_ends_in_the_csv`: top and bottom row of each view by the masks (MEASURED). These differ from the landmark ends by a few px, see "Two rules".
- `frame`, `ground_rgb` (110, 110, 112), `side_view_take`, `strict_front_take`, `gate` and `cautions` (word for word from `lead/status.json`).
- `mask_checks` and `mask_edge_inside_colour_edge_px`: the numbers of the belonging check and of the comparison of the two rules (MEASURED). `files`: which picture and which mask each view was read from.

### 3. "... outline by row drawn back on the pictures - WxH.jpg"

The check picture, at most 2,000 px tall. The views side by side; green = the outermost left and right of each row from the CSV (BD201: top and bottom of each column, front above the top view); orange marks in the dark margin = rows with more than one run. Where the outermost edge jumps from one row to the next, the green line runs straight across; that is the line joining two rows, not an edge of the weapon.

## The rule for weapon pixels

A pixel is weapon where its cut-out mask is at half cover or more (value 128 or more of 255). No colour rule, because grey steel is close to the ground colour.

- Front (and `approved_`): the approved picture's own alpha, `mw/<CODE>/final_alpha.png`, the same file the hi-res tool reads. If a folder `mw/<CODE>?` also has one, the script takes the one that fits the approved picture in `wap2/references/approved/` (fewest pixels that are clear in the alpha but not ground colour in the picture) and prints which. For SW127 that is `mw/SW127/final_alpha.png` (MEASURED: 0 such pixels; `mw/SW127A/final_alpha.png` has 1,113; `mw/SW127R` holds only a blade mask).
- Side, strict front, top view: `mw/views/<CODE>/work/<take>_mask.png` of the take named as "side" (or "strict_front") in `mw/views/landmarks/<CODE>.json`, checked against the PNG in `mw/views/<CODE>/out/`.
- BD201: the tools work on that weapon turned a quarter turn; its work mask is turned back before use, so all its numbers are in the lying 3840x2160 frame.

## The belonging check

Before a mask is used it is held against its picture. Printed for every view:

- same size, yes or no;
- the share of mask pixels that are exactly ground colour in the picture;
- the share of non-mask pixels that are more than 12 levels off the ground colour;
- how much the mask and the colour rule (more than 12 levels off the ground) overlap.

The weapon stops if the sizes differ, if either share is above 2 %, or if the overlap is below 90 %. The limits are mine; a mask of another take lands far outside them (MEASURED on BD77 at 1:03 AM, when its settings named a take that is not the published picture: 82.9 % of mask pixels exactly ground, overlap 8.7 %).

MEASURED over the 36 views that went through (17 weapons): mask pixels exactly ground 0 to 0.0008 %; non-mask pixels more than 12 levels off the ground 0.19 to 1.49 %; overlap 92.88 to 98.75 %; pixels clear in the front alpha but not ground in the picture: 0 for all 17.

## Two rules, a few pixels apart

landmarks.py finds the weapon by colour (more than 12 levels off the ground); the CSV uses the masks. The mask edge sits a little inside the colour edge, because the soft rim of the cut-out is below half cover.

- MEASURED per view: the middle value is 1 to 4 px a side; 99 of 100 rows are within 4 to 16 px.
- So a width from the CSV is a few px smaller than the width of the same row in landmarks.json, and the top and bottom rows differ by a few px (example, MEASURED: BD77 front 154 to 3684 by the mask, 152 to 3684 by colour).
- In a few rows a thin part is below half cover and drops out of the mask: bow strings, the last pixels of a tip, tassel threads, hair-thin feather ends. There the CSV edge sits far inside (MEASURED: largest 1,370 px in row 597 of the SW184 front, where the mask has the top of the left wing tip and not yet the soft top of the right one; the BD77 front has 13 such rows, largest 697 px). Each weapon's count of rows more than 8 px apart is in its landmarks.json.
- A run of one or two px, or a gap of one px, is the rim of the cut-out and not a part of the weapon; `spans` counts them all the same.

## What the numbers can be used for

- Front widths and row positions of every part: the front is the approved picture; these are measures of it, good to the few px above.
- Rows in the side view: a part's row in the side agrees with the front as far as the landmark offsets in landmarks.json say (the gate allows 0.5 % of the length). Between landmarks it is not checked.
- Side widths of round parts (grips, poles, pommels, rings, bells): they agree with the front widths as far as `width_offset_pct` in landmarks.json says, and only for the parts listed there as round.

## What they cannot be used for

- Side widths of flat parts (blades, wings, plates, ribbons, feathers): they are the picture model's guess. No picture of the real thickness exists. The CSV's first line says so too.
- Anything the `cautions` in landmarks.json name as made up, hidden or not shown in the side view.
- Weapons whose side view did not pass the gate (STATED from status.json at the time of writing: BD77, BD201, TR284, SW216; BD140 has one line that fails). Their side numbers are a build aid, not a measure; the gate text says which landmark is off and by how much.
- Flails (SW218, BD197): the chain hangs differently in the two views, so rows and columns of chain, head and handle against each other mean nothing; use each part on its own.
- BD77: the arrow stands in another place in the side view than in the front; its column position means nothing.
- TR94 strict front: in rows 678 to 817 the right edge is the nose of the mask on the end face (it reaches column 1956 in row 793), not the barrel (the barrel's rim ends at column 1895 in row 547) (MEASURED).
- BD191 and TR94 `approved_` columns: the head is turned in that picture, so its widths are not front widths; use `front_`.
- Real sizes: all numbers are picture pixels of the 2160x3840 frame. How many px make a metre is UNKNOWN here.

## A front that is NOT APPROVED (added Dec 4, 2026, 2:08 AM Mountain Time, by sweetheart_b_worker)

If a weapon has no picture in `wap2/references/approved/` AND `mw/views/fronts_not_approved.json` lists its code, `profiles.py` takes the
front picture and its mask from that entry (keys `picture`, `mask`, `why`; optional `label`). A weapon with a picture in approved/ is never
read from the list. Every output then says so in plain words:

- the CSV has a second head line starting `# FRONT NOT APPROVED (...)` (so two `#` lines before the column names instead of one);
- `landmarks.json` holds `"front_not_approved": true`, `front_not_approved_label` and `front_not_approved_why` (the entry's why);
- the check picture's title ends with FRONT NOT APPROVED (...) in orange and the front panel is headed FRONT (NOT APPROVED).

File names do not change. When this was written it was BD195 Eclipse staff only (version B; side view side_t9, gate NOT PASSED, STATED from lead/status.json). Since December 4, 2:00 PM no weapon is handled this way: BD195 was approved with version B at 1:42 PM and taken off the list, and `profiles.py BD195` run again at 2:01 PM wrote the usual files, every number in the CSV the same (MEASURED by trickster_a_worker; note added 2:17 PM).
MEASURED: SW216, TR94 and BD201 were run before and after the change; all 9 files have the same sha256 (byte for byte).
When the entry leaves the list and the picture is in approved/, the tool runs the usual way; nothing to undo.
`profiles_before_not_approved.py` is the tool as it was.
