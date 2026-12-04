# Side views as build aids - how to run one weapon

Owner of these tools: trickster_a_worker; **`sheet.py` alone is owned by trickster_b_worker since 2:18 AM Dec 4 (the lead's order).** **Nobody else edits anything in `mw/views/tools/`.** If a script fails or lacks something, message the lead; do not patch it.
Five workers run at once. You write only: `mw/views/<CODE>/`, `mw/views/landmarks/<CODE>.json`, `mw/views/prompts/<CODE>.json` for your own weapon codes.

Rules: model `nano_banana_pro` only; no other model, service or website gets a picture. Nothing is published, committed or pushed. Approved pictures are read only. Times in Mountain Time from the clock (`TZ=America/Boise date`). Never write a number you did not measure. Label claims MEASURED, STATED or UNKNOWN.

## Changes to the tools (newest first). Read these if you started before the time given.

- 2:31 AM Dec 4: `sheet.py`, left labels of the upright sheets, on the lead's order (by trickster_b_worker). **Nothing to re-run**: the 13 sheets it changes are already rewritten in their `out/` folders (BD140, BD191, BD195, BD197, SW127, SW184, SW218, TR157, TR251, TR284, TR287, TR54, TR94; same file names, same pixel sizes); BD77, SW187, SW190, SW216 and the lying BD201 come out byte for byte as before. (1) No label reaches a picture column: each label is measured and has 392 px of room (x 10 to 402; the gutter is 430 wide, the guide line starts at x 416). A label wider than that goes onto **two lines at the same size 17**, `row N` kept whole, the second line set in 16 px. It is not set smaller, because size 17 is already 6.5 px when a three-column sheet is shown 1,400 px wide (5.0 px on a four-column sheet), under the 9 px floor the lead set; `fit()` (the one way of setting text smaller, now with the words "title" or "label" in what it prints) is called for a label only where shrinking stays at or over that floor, or as the last resort when a wrapped line is still too wide, and it says so. (2) The push-down rule stays, now by the real height of the label above (a two-line label is 38 px high). (3) New: a label pushed more than 3 px off its guide line gets a thin lead line from the end of its first text line, through the lane x 405-416, to the start of its guide line, so pushed labels can still be matched to their lines. (4) The script prints every two-line label and every lead line, and `LABEL CUT AT THE FOOT` if a label would end below the sheet (none does). (5) A dry run (`python3 tools/sheet.py CODE DIR`) also writes `DIR/labels.json`: where each label was drawn (box, lines, size, push); nothing extra is written in a real run. The side, top and strict-front PNGs, the ground checks, landmarks and notes are not changed by any of this (hashes compared before and after).
- 2:11 AM Dec 4: five small changes, on the lead's order. **Nothing to re-run** unless one is your case. (1) `notes.py`: the Gate line's "Largest offset" is now the largest over all rows, the two ends included, as `landmarks.py` gates them (before, the ends were left out; it changed the line for SW187 and TR157 only). (2) `notes.py`: when nothing but the "Written" time would change, the notes file is left as it is and the old stamp stays; it prints so. (3) `sheet.py` and `notes.py` take a second argument, a folder: `python3 tools/sheet.py CODE /tmp/somewhere` writes there and leaves `out/` and `work/` alone (a dry run; `notes.py` also says whether the result differs from `out/`'s notes). (4) `sheet.py`: a column title wider than its column (1048 px of 1080) is set one size smaller until it fits, and the script prints `title set at size N instead of M`; no title of the 17 sheets made so far needed it. (5) A front that is not approved: its entry may hold `line` (one sentence, printed in yellow in the sheet's header band and in the notes) and `notes_head` (lines put right under the notes' title); the strict-front wording then says "the front (not approved)" where it said "the approved picture". See "A front that is not approved yet". Checked: 15 of 17 sheets with their side and strict pictures come out byte for byte as in `out/`; the other two (SW184, TR251) differ in the left labels only and did so before this change, because their sheets were made before the rule that pushes overlapping labels down.
- 1:29 AM Dec 4: a front that is not approved yet can be used, through `fronts_not_approved.json` (BD195). One finder, `vcommon.front_source`, gives every tool the front; the approved path now stands in `vcommon.py` only (the unused copies in `place.py`, `profile.py`, `ruled.py`, `look.py`, `cmp.py` are gone). For approved weapons nothing changed: SW187 `landmarks.py`, `sheet.py`, `notes.py`, `profile.py` and TR94 `landmarks.py` (both ways) give the same output byte for byte before and after, but for the notes' "Written" line. **Nothing to re-run.** See "A front that is not approved yet".
- 1:21 AM Dec 4: new `fill.py` for hand fills: it puts back, in one named box, the weapon's pixels that the cut-out took for ground, from the take itself. See "Hand fills" below. Made from sweetheart_a_worker's one-off for SW216. One line added to step 7 on how a round part's width is read (the measure itself is unchanged). **Nothing to re-run.**
- 12:58 AM Dec 4: three additions, asked for by the lead after BD77 and SW216. **Nothing to re-run** unless one of them is your case.
  - `place.py` reads `"shift_cols": n` from `landmarks/CODE.json` (side and top views; not the strict front): the placed view is moved n columns, minus = left, plus = right. For a view that is wider on one side than the canvas has room for (BD77: the arrow fell off the right edge). `place.py` now also **prints a WARNING** with the pixel count when any of the weapon falls off the canvas, and the record gets `"shift_cols"` and `"off_canvas"`. Heights and the gate are not touched by a shift; the sheet shows the view where it was placed. See step 5.
  - `mend.py` takes an optional last argument `keep=x,y`: the connected piece that holds this point is the weapon, not the largest piece (SW216: the piece to take out was larger than the weapon). It also measures `view_rows` and `view_cols` again on the mended mask; before, the notes' "Placed takes" table printed the old column range after a mend. Records of mends made before this keep the old range until `mend.py` is run again; the pictures and the gate were never affected. See "Hand mends".
  - `notes.py`: the "Placed takes" table says when a take was moved by `shift_cols` and when it was cut at the canvas edge.
  - Section B (strict fronts): the side call may take two reference images; an edit call on your own take is allowed as a try. See B, step 8.
- 12:25 AM Dec 4: new `mend.py` for hand mends of a detached flare or doubled part, and a `"side_title"` setting for the sheet. See "Hand mends" and "A side view that is only partly turned" below. Nothing to re-run.
- **12:23 AM Dec 4: widths are measured differently. RE-RUN `landmarks.py` (then `sheet.py` and `notes.py`) on every take gated before this.** Before, the front was measured on its own pixels and the side take on its cut-out mask, which sits 3 to 5 px inside the drawn edge on each side; round parts read 6 to 9 % too narrow in the side view and failed the 5 % line wrongly (found by sweetheart_a_worker on SW184). Now `landmarks.py` and `profile.py` measure **both** pictures the same way: the picture's own pixels more than 12 levels off the ground colour. The gate itself (0.5 % and 5 %) is unchanged. Nothing has to be placed again and no call has to be repeated. A take rejected **only** for round widths 5 to 9 % too narrow may pass now: run it again before spending a call. Rows move by a few px, so check your windows for WINDOW EDGE HIT again. Top and bottom now print the few px left by placing instead of 0 ("end, set by place.py"). If a `widest` or `narrowest` now reads 0 or far too small in the front, the part is close to the ground grey at the axis: use the `_ext` kind with `half_cols` for it.
- 12:23 AM Dec 4: an approved picture named "... final picture with recut blade A - 2160x3840.png" (SW127 Prism scimitar) is found too; out files are named "... SW127 Prism scimitar side view ..." as for the others.
- 12:19 AM Dec 4: lying weapon (BD201), strict fronts (BD191, TR94) and two weapons in one picture (TR157): last section.

What is made per weapon, in `mw/views/<CODE>/out/`:
- `Fantasy RPG Weapon Pack 2 - <CODE> <name> side view - 2160x3840.png`
- `Fantasy RPG Weapon Pack 2 - <CODE> <name> front, side and back views - 3670x2076.jpg` (front | side | the front mirrored by script, with guide lines)
- `Fantasy RPG Weapon Pack 2 - <CODE> <name> side and back views - notes.md`
There is no picture-model back view. The back column is the approved front flipped by script; your notes say what must not be mirrored.

Call caps: **5 picture calls a weapon; 8 for BD191, TR94 and BD201.** A failed call counts. Stop at the cap and report what you have.

All commands run from `/home/user/workspace/mw/views`. `T=tools`.

## Steps

**1. Set up.** `python3 tools/new_weapon.py CODE`
Makes `CODE/takes`, `work`, `out`, `CODE/ref_front.jpg` (the approved front at 1152x2048), `landmarks/CODE.json`, `prompts/CODE.json`, `CODE/findings.md`, and prints the weapon's rows and columns in the front. Look at the approved front at full size and read the weapon's notes in `wap2/references/masters/` (hard to build, marks) before you go on.

**2. Prompt.** Generic first. Open `prompts/CODE.json`:
- `"own"`: you may add one to three sentences saying which parts are flat (seen edge-on, thin, in one plane) and which are round (as wide as in image 1). Example (SW187): "The blade and the two wings lie in one flat plane, so from the side the blade is one thin vertical edge and the two wings are thin and lie one behind the other, as high as in image 1. The three rings round the blade are level round hoops and are as wide as in image 1. The grip, the collars and the pearl at the bottom are round and as wide as in image 1."
- Run `python3 tools/prompts.py CODE`. It writes the texts under `"prompts"`: `side` (camera 90 degrees to the right) and `side_left` (to the left).
- Simple, flat weapons: the generic prompt worked on the first call in the pilot.
- **Deep or one-sided heads** (an animal head, a hammer head with a face, anything that looks one way): the generic prompt fails (the pilot got the front view again with a second head set in). Add a described variant under `"variants"`, for example
  `"side2": {"what": "a war axe whose head is a carousel horse's head", "shows": "The camera stands exactly in front of the horse's nose, 90 degrees round the vertical long axis from where image 1 was taken, and looks straight at the horse's face. What this view shows: the weapon is a slim, upright, left-right symmetrical column. In the middle, from top to bottom: ... (every part by name, as it looks from there) ... The axe blade is a flat plate; from this side it points straight away from the camera, behind the horse, so it is NOT seen as a fan shape. Do not show the fan-shaped face of the blade. There is exactly one horse head."}`
  then run `prompts.py CODE` again. The full pilot wording is in `prompts/TR287.json` (keys `side2`, `side3`). Say what is hidden, say "exactly one" of anything the model might double, and forbid emblems by name if a take shows one ("no fleur-de-lis, no coat of arms, no heraldic emblem").
- Never change a wording that has been sent; add a new key (`side3`, ...). The notes print every prompt on file.
- **Which side.** Where a blade or head would be hidden from the right (it points away behind a wider part), pick the side, 90 right or 90 left, that shows most. You may spend up to 2 calls (inside your cap) on the opposite side to get the hidden part's thickness; if that fails, record its thickness as UNKNOWN. Set `"direction": "left"` in `landmarks/CODE.json` if the kept take is from the left.

**3. Render one take.** With the built-in picture tool: model `nano_banana_pro`, aspect ratio `9:16`, one reference image `/home/user/workspace/mw/views/CODE/ref_front.jpg`, the prompt text exactly as in `prompts/CODE.json`, output file `/home/user/workspace/mw/views/CODE/takes/CODE_side_t1` (the tool adds `.png`). The file name must be `CODE_side_tN.png`: N counts up, never reuse a number. One take at a time; look at it before the next call.

**4. Look at the take** (reduced is enough here). Reject at once, without placing: the front view again, a three-quarter angle, a doubled part, a second weapon, text. Then change the wording (step 2), not the luck.

**5. Place.** `python3 tools/place.py CODE side CODE/takes/CODE_side_t1.png` (about 20 s)
Cuts the take out with the pack's matte tool, scales it by one factor so that its top and bottom rows are the front's, sets it on the front's axis column, ground 110,110,112. Writes `CODE/work/side_t1.png`, `side_t1_mask.png`, `side_t1.json`.
- If the cut-out left a window shut (ground seen through the weapon, still filled with the take's grey): add hand points in take pixels: `python3 tools/place.py CODE side CODE/takes/CODE_side_t1.png 8 s "775,640;780,900"` writes `side_t1s.*`. Look at what each point removed before you keep it.
- If the cut-out bit into steel that is close to the ground's grey: look at the take at full size; if the take shows the weapon there, `fill.py` brings the take's own pixels back in a named box (see "Hand fills"). Otherwise name it as a fault with its place. Never mend by hand painting.
- If `place.py` prints `WARNING: N px of the weapon fall off the canvas`: the view is wider on one side of the front's axis than the canvas (a bow's arrow, a long spike). Add `"shift_cols": -300` (your number; minus = left, plus = right; the warning names how many columns fell off which edge) to `landmarks/CODE.json` and run `place.py` again on the same take: no new call. The setting holds for every side take of that weapon placed after it. The side view then no longer stands on the front's axis column in the sheet; rows are unchanged. `landmarks.py` finds the side view's axis on the placed take itself, so the gate numbers do not change with a shift (tried on SW187 with -300: the gate table came out the same line for line). Only if you set `"axis": {"side": n}` by hand: give the column as it is after the shift.

**6. Landmarks.** Set `"side": "side_t1"` (or `side_t1s`) in `landmarks/CODE.json` and list **5 to 7 landmarks besides top and bottom**, spread over the whole length: ends of the grip, collars, guard, bottom and widest row of the head, round pommel. The format and the kinds are at the top of `tools/landmarks.py`; `landmarks/SW187.json` and `landmarks/TR287.json` are worked examples. Mark every round part `"round": true`.
- To choose row windows: `python3 tools/profile.py CODE side_t1 20` prints, row by row, the width of the run through the axis and the full extent, front and side. `python3 tools/ruled.py CODE side_t1` writes `work/ruled_side_t1_<n>.jpg`: front and side at half size with row numbers.
- Run `python3 tools/landmarks.py CODE`. If a line says WINDOW EDGE HIT, the window cut the part off: move it and run again. A window must hold the same part in both pictures and nothing wider (a wing, a blade, a ribbon at the same rows spoils it; use `widest_ext` with `half_cols`, or another part).
- Use `by_eye` only for things the outline cannot give (eyes, a mouth); they are good to about 15 px.

**7. Accept gate.** `landmarks.py` prints PASS or FAIL:
- every landmark within **0.5 % of the weapon's height** of its row in the front;
- every round part within **5 % of the front's width**.
- What the width number is: the width at **one row**, the middle row of the part's widest stretch (all rows in the window within 2 px of the widest), in the front and in the side each at its own such row. It is not the widest width itself; it can read 1 or 2 px under it. For `narrowest` the same with the narrowest stretch. If a window holds two bulges of the same width, the middle row falls between them and reads too narrow: keep one part to a window.
Then the look at full size (`python3 tools/look.py CODE x y w h 1.0 side_t1` writes `/tmp/look_CODE_x_y.jpg`: the front and the side at the same box; go down the whole weapon in boxes of about 900x900): **flares, haze or sparkles; added parts; doubled parts; lost parts; emblems, real writing, real runes.** A take that fails the numbers, or has a doubled or added main part, is rejected: new take, inside the cap. Small faults stay and are named in the notes with their rows.

**8. Out files.** `python3 tools/sheet.py CODE` copies the kept take to `out/` under its name, checks the ground (it must print `not_ground_farther_than_8px: 0`) and writes the sheet. Look at the sheet.

**9. Notes.** Fill in `CODE/findings.md` (every TODO; keep the headings). The two sections "Do not mirror" and "What the side view cannot tell" are for the modeller: be exact about this weapon. Thickness numbers come from `profile.py`. Then `python3 tools/notes.py CODE` writes the notes file (it refuses while a TODO is left). Read the notes once through.

**10. Report** to the lead: paths, gate numbers (largest offset, largest round-width offset), faults, calls, minutes, verdict (usable as it is / usable with named cautions / not usable).

## Hand mends: taking out a detached flare, speck or doubled part

Only for something that **does not touch the weapon**: a blob of haze beside it, a speck, a second small part floating free. Not for anything joined to the weapon and not for redrawing.

1. Find the box of the blob in the placed take's own pixels (`work/side_t3.png`; the same numbers as in `ruled.py` and `look.py`): `x0 y0 x1 y1`, a little air round it, no weapon inside.
2. `python3 tools/mend.py CODE side_t3 x0 y0 x1 y1 "detached pink haze right of the blade, not in the front"` (for a blob at cols 1482-1736, rows 815-1048: `... side_t3 1475 808 1743 1055 "..."`).
   - Everything in the box becomes the ground colour 110,110,112, in the picture and in the mask. The take in `takes/` and `work/side_t3.*` are not changed.
   - It writes `work/side_t3m.png`, `side_t3m_mask.png` and `side_t3m.json` with a `"hand_mend"` line: the box, the pixel count, your reason.
   - It **refuses** if the box holds any pixel of the weapon itself (the largest connected piece, counted from 4 levels off the ground, so a haze that joins the blob to the weapon counts as joined). Then shrink the box. If the blob really is joined to the weapon, do not cut it by hand: name it under Faults, or make a new take if it spoils the outline.
   - If the piece to take out is **larger than the weapon** (a second head, a face), or the weapon is in several pieces: add `keep=x,y` as the last argument, a point on the weapon in the same pixels: `... side_t3 1250 950 1950 2050 "a face beside the blade, not in the front" keep=1086,1500`. The piece that holds that point is then the protected one. A point on the ground is refused. The record names the keep point.
   - The record's `view_rows` and `view_cols` are measured again on the mended mask, so the notes' "Placed takes" table shows the mended extent.
3. In `landmarks/CODE.json` set `"side": "side_t3m"`, then `landmarks.py`, `sheet.py`, `notes.py` again. A second blob: run `mend.py` on `side_t3m`; it is changed in place and the record gets a second line.
4. `notes.py` lists every hand mend of the kept take under Method by itself. In `findings.md` say it too: in the Takes table ("kept, as side_t3m") and under Faults (what was there, that it was cut by hand, pixel count from the record).

A hand mend costs no call. Do not write your own mending script; if `mend.py` cannot do it, message the lead.

## Hand fills: putting back what the cut-out took from the weapon

`fill.py` is the other way round from `mend.py`: `mend.py` takes out something that is not the weapon; `fill.py` puts back something that is. **It brings back what the take shows. It never paints**, never copies from another place and never makes a pixel up: every pixel it writes is the take's own pixel, scaled and set as `place.py` did it.

**Use it when** the placed take has a hole, slit or bite of exact ground (110,110,112) inside the weapon or at its edge, **and the take, looked at at full size, shows the weapon whole there** (steel, cream or grey close to the ground's colour, which the cut-out took for ground).

**Do not use it when**
- the take shows ground there: then the gap is the picture model's own (a real slot, a gap it drew). Leave it and name it under Faults. `fill.py` refuses such a box by itself;
- the hole is a window that should be open and is shut: that is `place.py` with hand points (step 5);
- you want a part that the take does not have, or a better edge than the take's: there is nothing to bring back. New take, or name the fault;
- the box lies along a true outline with no bite in it: it would only put back the take's soft edge beside the weapon. Where a box does cross the outline, the edge pixels in it become the take's own edge pixels in place of the placing step's blended ones (SW187 test: up to 12 levels' difference, within about 4 px of the outline).

1. Look at the take and the placed take side by side at the place (`look.py`), 4x or more. Decide: weapon or ground in the take.
2. Take a small box round the hole in the placed take's own pixels (`work/side_t1.png`; the same numbers as in `ruled.py`, `look.py`, `mend.py`), a few px of margin, and no real air you can leave out.
3. `python3 tools/fill.py CODE side_t1 x0 y0 x1 y1 "what was put back and why"` (TR284: `... side_t1 1286 874 1312 948 "ragged bite out of the cream head beside the lever; the take shows the head whole"`).
   - In the box a pixel is put back if the placed picture differs from the take there **and** the take is more than 12 levels off **the take's own ground** (the median of the take over the nearest clear air round the box; printed, with how even it is). Pixels where the take shows its ground are real air: left, and counted.
   - It prints: px put back (how many were exact ground, how many were cut edge), px left as air, and `0 px changed outside the filled pixels` (it checks that the rest of the picture is byte for byte the picture it read, and stops if not).
   - It **refuses**, writing nothing, if the box leaves the picture, if the scaled take does not lie on the placed picture, if nothing in the box differs from the take, if everything that differs is the take's ground, or if the take's ground beside the box is not even enough for the line (99 in 100 px of the nearest clear air must be within fewer levels than the line: a haze or glow beside the box fails this; then look at the take again and do not fill haze back in).
   - `thr=N` as the last argument (3 to 60) lowers or raises the 12 levels. Only for a part that the take shows closer than 12 levels to its ground (TR157: a dull grey band 5 to 26 levels off, `thr=4`), after you have measured that the take's ground near it is quieter than N; it refuses if the ground there is too uneven for N. Say the thr in the notes.
   - It writes `work/side_t1f.png`, `side_t1f_mask.png`, `side_t1f.json` with a `"hand_mend"` line (kind fill: box, counts, your words) and `view_rows` / `view_cols` measured again. A take whose name ends in `f` is changed in place and gets a second line. The take in `takes/` and `work/side_t1.*` are not changed.
4. In `landmarks/CODE.json` set `"side": "side_t1f"`, then `landmarks.py`, `sheet.py`, `notes.py`. The gate should come out as before; if a line moved, the fill touched an outline: look again.
5. `notes.py` lists the fill under Method with the other hand mends. In `findings.md` say it in the Takes table ("kept, as side_t1f") and under Faults (what the take showed, px put back, px left as air, thr if not 12).

A hand fill costs no call. Look at the filled place in the out PNG at full size afterwards.

## A front that is not approved yet

- Only on the lead's order. The picture stays where it is and is **never** put into `approved/`. Add the code to `/home/user/workspace/mw/views/fronts_not_approved.json`: `{"CODE": {"picture": path, "mask": path of the cut-out alpha that belongs to it, "why": "who ordered it and why this picture"}}`. The picture must be named like an approved one (`.. - CODE name final picture.. - 2160x3840.png`); the name and upright / lying are read from the file name.
- The tools then use that picture wherever they use the approved one, and each prints `FRONT NOT APPROVED: CODE uses <file> ...` and a line that checks the mask against the picture (both counts should be 0 or a few px). The front's weapon is still taken from the picture's own pixels, as for every weapon; the mask is only checked. The sheet's front column is titled "FRONT (NOT approved; made ahead of Brandon's pick)" and the notes say near the top "Front used: <file> (not approved; made ahead of Brandon's pick)". Say it in your findings and your report too.
- Two more keys, both optional. `"line"`: one sentence about the front; `sheet.py` prints it in yellow in the header band to the right of the sheet's title (set smaller if the band is too short) and `notes.py` puts it under the notes' title. `"notes_head"`: a list of lines for the top of the notes, in order, each followed by an empty line, right under the title; if the list does not hold the `line` sentence, the sentence is added after it. These are fixed words: if a `notes_head` line states a gate result (BD195: "Side view: NOT PASSED ..."), change it by hand when the gate changes. No extra script is needed after `sheet.py` or `notes.py` for this (BD195's `add_front_line.py` did it before).
- Where a strict front is made for such a weapon, the fixed wording of the notes and the sheet says "the front (not approved)" in place of "the approved picture". What you write yourself in `findings.md` is not changed: write it so.
- If the code is in `approved/`, the approved picture wins and the entry is ignored, with a printed NOTE; take the entry out then and run `landmarks.py`, `sheet.py`, `notes.py` again, because the approved picture may differ from the one you gated against.

## A side view that is only partly turned (flails, chains: BD197, SW218)

If the kept take has only the head turned and the handle and chain are the front again, the sheet must say so. In `landmarks/CODE.json` add, beside `"side"`:

`"side_title": "SIDE: head turned a quarter turn; handle and chain as in the front"`

`sheet.py` then prints that line over the SIDE column in place of "SIDE (camera 90 degrees to the right) - picture-model take". Keep it under about 70 characters (the column is 1080 px wide). Say the same under Faults and under "What the side view cannot tell" in `findings.md`, and gate only landmarks on the part that really is turned as round or not; the unturned part's rows still count for heights.

## What the pilot found (expect the same)

- Heights and round widths come out right (0.3 % and a few px). Thickness of flat parts, depth of gems and all engraving in a side view are the model's guesses.
- The model adds flares beside glowing gems although told not to, small spikes near heads, and emblems in engraving (a fleur-de-lis on TR287). Look for them.
- Takes are enlarged about 1.4 times, so the side view is softer than the front and has a blended edge up to about 7 px wide. That is normal and is in the notes automatically.
- One take costs about 25 s, placing about 20 s.

## Lying weapon (BD201) and strict fronts (BD191, TR94)

READY (Dec 4, 12:19 AM Mountain Time). Both paths were run end to end with stand-in pictures (the approved picture used as the take), not yet with a real take: if a script fails, message the lead, do not edit the script.

### A. Lying weapon: BD201 Lion's fanfare hand cannon (3840x2160, long axis lying). Cap 8 calls.

The build aid is a **top view**: the camera moved 90 degrees up around the long axis, looking straight down. The steps are the ten above with these differences.

1. `python3 tools/new_weapon.py BD201` prints "LYING weapon", makes `BD201/ref_front.jpg` at 2048x1152 and sets `"side": "top_t1"` in `landmarks/BD201.json`.
2. Prompt: in `prompts/BD201.json` fill `"own_top"` with one paragraph that says what is seen from above for this weapon, part by part (which parts stand on top and are seen end-on: the three pistons, the treble clef; which hang below and are hidden: the blade, the trigger guard, the tassel; that the barrel and the lion's head are round and keep their width; that the blade is thin and under the barrel). Then `python3 tools/prompts.py BD201`. The prompt key is `top`.
3. Call: `aspect_ratio: "16:9"`, reference `BD201/ref_front.jpg`, filename `/home/user/workspace/mw/views/BD201/takes/BD201_top_t1` (then `_t2` ...).
4. Place: `python3 tools/place.py BD201 top BD201/takes/BD201_top_t1.png`. The take's left and right ends are set on the front's left and right ends (the front's end columns), one scale factor, and the weapon is centred on the middle of the picture's height.
5. **Working position.** All work files (`work/top_t1.png`, masks, `ruled`, `look`, `profile`, the numbers in `landmarks.json`) are the picture turned a quarter turn clockwise: the left end is at the top. So a tool "row" r is **column r of the 3840x2160 picture**, and a tool column c is picture row 2159 - c. `sheet.py` turns the out files back. To look at a work file the right way up, turn it a quarter turn anticlockwise.
6. Landmarks are places **along the length** (picture columns). The outline of a gun is not round about one axis, so: use `widest_ext` / `narrowest_ext` with `"cols": [0, 2159]` (whole width) or a narrower `cols`, and `by_eye` for parts the outline cannot give (piston centres, the trigger, the front edge of the lion's mane), read with `python3 tools/ruled.py BD201 top_t1`. Mark `"round": true` only on parts that are round about the barrel's axis and stand free in **both** views (a barrel ring, the muzzle); for those the top view's width must be within 5 % of the front's.
7. Gate and look: as step 7. In the look, also check that nothing that hangs below (blade, guard, tassel) was drawn beside the barrel as if seen from the side: that is the front again, not a top view. Reject it.
8. `python3 tools/sheet.py BD201` writes `... top view - 3840x2160.png` and a sheet of three rows (FRONT / TOP / BACK) with guide lines at the landmark columns. The BACK row is the approved front flipped top to bottom, so that the columns still line up; turned half a turn it is the back with the weapon the right way up. Say that in "Do not mirror".
9. Notes: `findings.md` and `notes.py` as before; the notes file is named `... top and back views - notes.md`. Under "What the side view cannot tell" write what the **top** view cannot tell (the width of the blade across, the depth of the lion's face, all engraving).

If after 8 calls no top view passes: say so plainly, keep the best take named as failed, and report. A side elevation from the muzzle end is not a substitute.

### B. Strict front first: BD191 Pride of lions hammer, TR94 Strongman's great mallet. Cap 8 calls each, strict front and side together.

Their approved picture shows the head turned (the close-up's view), so a side view cannot be placed against it part for part. First make a strict front, accept it, then make the side view from the strict front.

1. `python3 tools/new_weapon.py CODE`.
2. In `prompts/CODE.json` add (beside `"own"`):
   `"strict_front": {"what": "a great mallet with a barrel-shaped head on a long pole", "shows": "In this front view the head's long axis runs left to right across the picture: one striking face points exactly left, the other exactly right, each seen edge-on as a thin rim; the barrel's side with the star fills the middle. Neither striking face is turned towards the camera; the face on the striking end is seen in profile only."}`
   Write `what` and `shows` for your weapon from the approved picture and the weapon's notes in `wap2/references/masters/`: say which way the head's axis runs and what each end shows edge-on. Then `python3 tools/prompts.py CODE`. The prompt key is `front`.
3. Call: `aspect_ratio: "9:16"`, reference `CODE/ref_front.jpg`, filename `.../CODE/takes/CODE_front_t1`.
4. Place it on the approved picture: `python3 tools/place.py CODE front CODE/takes/CODE_front_t1.png`.
5. In `landmarks/CODE.json` set `"strict_front": "front_t1"` and write the landmarks (pole and grip parts: collars, bands, the end bell; the head's top and bottom). Run `python3 tools/landmarks.py CODE strict`: the strict front against the approved picture. **Heights must pass (0.5 %).** Widths of the pole and grip parts must pass (5 %). The head's width will differ, because the approved picture shows it turned: do not mark head parts `"round"` for this check; if you want other landmarks for the side view later, put the strict-front set under `"strict_landmarks"` and the side set under `"landmarks"`.
6. Accept by eye at full size: `python3 tools/look.py CODE x y w h 1.0 front_t1` shows approved | strict front. Same parts, same count (studs, bands, stars, rings), same materials and colours, same face; nothing added; the head square-on, both striking faces edge-on. A strict front with a changed design is rejected, however good its numbers.
7. When accepted, in `landmarks/CODE.json` set `"front": "strict"`. From here on the tools take the strict front as the front. `python3 tools/make_refs.py CODE` writes `CODE/ref_strict_front.jpg`.
8. Side view: steps 2 to 9 above, with **`CODE/ref_strict_front.jpg` as the reference image** and the `side` prompt. `"own"` should say that the head is now seen end-on: the round striking face fills the head's outline, the face on it looks at the camera. `place.py CODE side ...` places it on the strict front; `landmarks.py CODE` gates it against the strict front.
   - **Two reference images are allowed in the side call** when the strict front hides a part the side view must show (the striking face, now edge-on): image 1 `CODE/ref_strict_front.jpg`, image 2 `CODE/ref_front.jpg`, and the prompt says that image 2 is there only to learn what that end looks like. Used on TR94. The take is still placed on and gated against the strict front. Say in the notes that two references were used.
   - **An edit call with your own take as the reference** (to move one part) is allowed as a try, for any weapon, on two conditions from the lead: the result is still gated against the approved front (or the accepted strict front), and the notes name which take was the reference. It counts as a call. On TR284 two such calls moved the part but added a chain and restyled other parts; look at the whole picture at full size.
9. `sheet.py` writes four columns (APPROVED | STRICT FRONT | SIDE | BACK = strict front mirrored) and also `... strict front view - 2160x3840.png`. `notes.py` adds a "Strict front" section with its gate table by itself. In `findings.md` list the strict front's takes in the Takes table too, and under Faults say every way the strict front differs from the approved picture: the modeller must know that the approved picture rules where they differ.

If no strict front passes within the cap: say so plainly, then make the side view from the approved picture (the plain path), name in the notes that the head rows cannot be compared, and report.

### C. Two weapons in one picture (TR157 Mirror-shard daggers)

- `place.py` places the **whole picture** with one scale factor: the topmost and the bottommost weapon row of the pair. That is right if each dagger kept its own place and size in the take. Ask in `"own"` for each dagger turned 90 degrees on its own long axis, staying in its own place, the same gap between them.
- Gate **each dagger on its own** with `"cols": [x0, x1]` (the dagger's column range in the front, with some air either side; the same range is used in the side view): `{"name": "left dagger tip", "kind": "top", "cols": [300, 1000]}`, `{"name": "left dagger pommel end", "kind": "bottom", "cols": [300, 1000]}`, `{"name": "left dagger guard widest", "kind": "widest_ext", "rows": [..], "cols": [300, 1000], "round": false}` and the same for the right dagger. Plain `widest` / `narrowest` do not work here (they measure through the picture's one axis, which lies between the daggers): use the `_ext` kinds with `cols`. A `top` or `bottom` with `cols` is a real check of that dagger's ends.
- `profile.py`'s "run through the axis" columns mean nothing for two weapons; read the full-extent columns, or use `ruled.py`.
- If the gate fails because the two daggers moved or were scaled differently from each other (one passes, the other is off as a whole), the tools cannot place each dagger by itself. Do not mend it by hand: message the lead; it needs a change to `place.py` by the tools' owner.
