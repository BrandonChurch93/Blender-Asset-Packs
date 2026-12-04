# TR157 Mirror-shard daggers - side and back views - notes

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 2:09 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - TR157 Mirror-shard daggers side view - 2160x3840.png` (take `side_t1f`)
- `Fantasy RPG Weapon Pack 2 - TR157 Mirror-shard daggers front, side and back views - 3670x2076.jpg`
- No back picture: the back column of the sheet is the approved front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/wap2/references/approved/Fantasy RPG Weapon Pack 2 - TR157 Mirror-shard daggers final picture - 2160x3840.png`
- Takes: `TR157/takes/`. Placed pictures, masks, records: `TR157/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`). 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/TR157.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| side_t1 | TR157_side_t1.png | 1.3989 | 243-3593 | 418-1739 |
| side_t1f | TR157_side_t1.png | 1.3989 | 243-3593 | 418-1739 |

Hand mends of `side_t1f` (MEASURED; done after placing, the take itself is unchanged):
- fill, box cols 579-588, rows 2112-2187: 757 px that the cut-out had taken from the weapon put back from the take TR157_side_t1.png itself (same scale and place as the placing step, Lanczos; nothing painted): 260 px that were exact ground and 497 px of cut edge; set to weapon in the mask. 0 px in the box were left as they are because the take shows its own ground there (within 4 levels of RGB 114,112,115). 0 px changed outside the filled pixels. left dagger, just above the guard: slit between the strip and the thin brown fin. The take shows a dull grey band there, not its ground: the same band runs on unbroken above the slit (rows 2040 to 2117, kept by the cut-out) and sits at the same place on the right dagger (kept there). It is close to the ground's colour (about 10 levels off the take's ground), which is why the cut-out took it; thr=4 for that reason. What part the band is, is not known.

## Takes

MEASURED: 1 picture call, 1 picture, none failed. Cap is 5; calls 2 to 5 were not used, because take 1 passed the gate for each dagger on its own and the full-size look.

| take | prompt key | kept | why |
|---|---|---|---|
| side_t1 | `side2` | yes, as `side_t1f` (the same take with one hole of the cut-out put back from the take, see Faults) | both daggers shown, each turned 90 degrees on its own long axis and each in its own place (bell columns within 3 px of the front's, see below); each blade is one thin strip on the middle line of its grip, each half mask is seen in profile. Not as asked in one point: the two daggers are turned opposite ways, so the left dagger's mask stands out to the right and the right dagger's mask to the left (the prompt asked for both turned the same way). Faults below. |

A described variant (`side2`) was used instead of the generic `side` prompt with `"own"`, because the generic text speaks of one camera move round one axis, and from there one dagger would hide the other.

The two daggers are the same design. In the approved front they are near mirror images of each other and differ only in small things (cracks, chips and smudges of the glass, the steel-grey upper frame edge of the right dagger, and the gold wire winding the opposite way). In the side view they are mirror images of each other with no difference that can be seen at full size. One side view is enough to build both; take the small differences from the front.

Which side each is seen from: the right dagger is seen from its right (its front, with the mask, points left); the left dagger is seen from its left (its front points right). Each dagger is seen from its outer side, and the two masks face each other. The sheet's heading says so: "SIDE: each dagger turned on its own axis; the masks face each other" (set by the lead's order, 12:39 AM; the lead accepted the pair turned this way, no retake).

## Numbers

Weapon length 3349 px (rows 243 to 3591 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| left dagger tip | end, set by placing | 243 | 241 | -0.06 | - | - | ok |
| left dagger mask top | by eye, good to about 15 px | 1120 | 1115 | -0.15 | - | - | ok |
| left dagger eye, middle | by eye, good to about 15 px | 1390 | 1390 | +0.00 | - | - | ok |
| left dagger nose tip | by eye, good to about 15 px | 1580 | 1577 | -0.09 | - | - | ok |
| left dagger chin bottom | by eye, good to about 15 px | 2040 | 2035 | -0.15 | - | - | ok |
| left dagger guard widest | from the outline | 2338 | 2346 | +0.24 | 841 / 206 | - | ok |
| left dagger neck above the bell narrowest | from the outline | 3385 | 3387 | +0.06 | 149 / 152 | +2.0 % | ok |
| left dagger bell widest | from the outline | 3468 | 3471 | +0.09 | 257 / 260 | +1.2 % | ok |
| left dagger pommel end | end, set by placing | 3590 | 3596 | +0.18 | - | - | ok |
| right dagger tip | end, set by placing | 250 | 241 | -0.27 | - | - | ok |
| right dagger mask top | by eye, good to about 15 px | 1120 | 1115 | -0.15 | - | - | ok |
| right dagger eye, middle | by eye, good to about 15 px | 1390 | 1390 | +0.00 | - | - | ok |
| right dagger nose tip | by eye, good to about 15 px | 1580 | 1574 | -0.18 | - | - | ok |
| right dagger chin bottom | by eye, good to about 15 px | 2040 | 2035 | -0.15 | - | - | ok |
| right dagger guard widest | from the outline | 2337 | 2342 | +0.15 | 830 / 208 | - | ok |
| right dagger neck above the bell narrowest | from the outline | 3386 | 3388 | +0.06 | 151 / 153 | +1.3 % | ok |
| right dagger bell widest | from the outline | 3468 | 3470 | +0.06 | 257 / 260 | +1.2 % | ok |
| right dagger pommel end | end, set by placing | 3591 | 3595 | +0.12 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **PASS**. Largest offset -0.27 % (right dagger tip). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - TR157 Mirror-shard daggers side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 58117 px not exactly the ground colour, reaching 6.4 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

All widths MEASURED on the placed pictures (own pixels more than 12 levels off the ground), in px of the 2160x3840 canvas; the pair is 3349 px high. The depths themselves are STATED by the picture model, not known. Left / right dagger.

- Place kept: bell at row 3450 front cols 434-661 / side 435-660 (left), front 1498-1725 / side 1497-1722 (right). Tip row front 243 / side 241 (left), front 250 / side 241 (right, 9 px, -0.27 %, the largest landmark offset). Pommel end front 3590 / side 3596 (left), 3591 / 3595 (right).
- Blade: front 356 px wide at row 800, 500 at row 1000, 549 / 543 at row 1700, 650 / 645 at row 2100. Side: one strip, 32 px at row 300, 69 / 68 px at row 500, 69 to 80 px over rows 600-1100 (median 74), 83 to 85 px at rows 2050-2150, on the middle line of the grip (left cols 518-593 at row 900, grip middle col 549). So the side says the frame is about 75 to 85 px thick, a little over a third of the grip's width. Thick for a mirror blade; the model's guess.
- Half mask: front mask top row 1120, chin bottom 2040 (by eye); side 1115 to 2035 (MEASURED from the outline). Depth: the nose tip stands 226 px in front of the strip's front face (left: col 819 at row 1577, strip to col 593; right: col 1337 at row 1574, strip from col 1563); whole depth with the strip 304 px at the nose, 274 / 273 px at row 1500, 214 / 210 px at row 1700. A deep relief. Believable as a solid half mask standing on the glass, as the front's notes read it; the amount is the model's guess.
- Guard: front 841 / 830 px wide at its widest (row 2338 / 2337); side 206 / 208 px deep at row 2346 / 2342. Seen end-on.
- Grip: front 191 to 225 px (median 212) left, 188 to 220 (median 208) right; side 187 to 216 (median 209) left, 186 to 216 (median 208) right, rows 2560-3300. Round, agrees.
- Neck above the bell: front 149 / 151, side 152 / 153 px (+2.0 % / +1.3 %). Bell: front 257 / 257, side 260 / 260 px (+1.2 %). Round, agree.

## Faults

Looked at at full size from row 220 to row 3630, both daggers, beside the front.

- Turned opposite ways (see Takes): the pair is drawn as a mirrored pair, not both from the same side. Each is still a true side view.
- Guard, made up (rows about 2200-2480): the side shows the guard end-on as a block with a faceted point standing out on BOTH sides at row about 2345, and two small prongs pointing down. In the front the five-point star sits on the front; whether there is a star or a point on the back is UNKNOWN. The guard's two curls are not drawn as scrolls. Build the guard from the front; from the side take only its height and that it is about 206 px deep at most.
- Gold wire on the grip, changed (rows 2540-3340): the front shows one wire wound as a spiral, 5 turns, slanting down to the right on the left dagger and up to the right on the right dagger. The side shows 5 bands at about the same heights, but each is drawn as an arch, the same on both daggers; the spiral's slant is lost. Take the winding from the front.
- Bell slot (rows 3490-3580): the slot with its round hole points at the viewer in the side view as it does in the front, so the bell was not turned with the dagger. Its place round the bell is UNKNOWN from this picture; take it from the front.
- Blade strip, colour: the top of each strip (rows 241 to about 600) is bright steel, fading to gold below. In the front the left dagger's frame is gold all the way to the tip; only the right dagger's upper right frame edge reads steel grey. Take colours from the front. A small step shows in each strip at row about 930-960, where the front's frame has its shoulder.
- Mask: softer than the front's, and a little pinker gold. One glowing eye on each, with warm light on the mask and on the strip beside it (rows about 1280-1430), on the surfaces, not in the air. The mask is cut off flat where it meets the strip; the front shows the half mask cut off by the frame, so this agrees.
- Not shown, because they are edge-on: the mirror glass, its cracks, chips and smudges, the gold line across the lower mirror.
- Parts counted: 2 daggers, each with 1 strip, 1 mask with 1 eye, 1 guard, 5 wire bands, 1 collar, 1 bell. Nothing doubled, no third weapon.
- Flares, haze, sparkles, floating parts: none seen. Ground check of the out picture: 0 px off the ground farther than 8 px from the weapon (MEASURED by `sheet.py`). No text.
- Writing, runes, emblems: none seen at full size.
- **Slit in the left dagger just above the guard, found by the second look (bardic_worker, 1:01 AM Dec 4), now filled** (by trickster_a_worker). It was 260 px of exact ground at rows 2118 to 2184, cols 581 to 587 (MEASURED), between the strip and the thin brown fin. The take, looked at at 5x, shows a dull grey band there, not its ground: the same band runs on unbroken above the slit (rows about 2040 to 2117, kept by the cut-out) and sits at the same place on the right dagger (cols about 1569 to 1575, kept there). In the take the band is RGB about 111,101,103 against the take's ground 114,112,115: 5 to 26 levels off it, 10 in the middle (MEASURED); that closeness is why the cut-out took it. So it was a hole of the cut-out, not a gap in the drawing. `fill.py` (with thr=4 for that reason) put the take's own pixels back in the box cols 579-588, rows 2112-2187: 757 px (260 px that were exact ground and 497 px of cut edge); 0 px left as ground; 0 px changed outside the filled pixels (MEASURED by the tool). Nothing painted. The gate table is the same line for line after the fill. What part the band is (an inner face between the strip and the fin) is UNKNOWN; it is not in the front. The band is so close to the ground's grey that it hardly shows.
- The pale specks at the slit's top end (two, at rows about 2110 and 2122, col about 581) are in the take itself, on that band: the picture model drew them. Left as they are; what they are is UNKNOWN. Do not build them.

## Do not mirror

The back column of the sheet is the approved front flipped by script. It is right for the outline only. Do not take these from it:

- Which dagger is which: the flip swaps them. The dagger on the left of the back column is the right dagger flipped, and the other way round.
- The half masks: they are on the front only in every approved picture. The flipped picture shows a mask on the back; what the back of each blade carries (a second mirror, plain metal, a second mask) is UNKNOWN.
- The star on each guard: on the front only in the approved picture; the back is UNKNOWN (the side take draws a point on both sides, which is the model's guess).
- The gold wire on the grips: a spiral seen from behind slants the same way as from the front; the flipped picture shows it slanting the wrong way.
- The cracks, chips and smudges of the glass and the gold line across the lower mirror: a flipped crack is a different crack, and whether the back has glass at all is UNKNOWN.
- The bell slots and the curls' scroll lines.
- The steel-grey upper frame edge of the right dagger: in the back column it sits on the other dagger's place.

## What the side view cannot tell

- Thickness of flat parts (blades, wings, plates): the picture model's guess, not a measure.
- Depth of gems and of anything set into a face: made up.
- All engraving and marks in the side view: invented; take engraving from the front only.
- Whether the frame's thickness is the same all round, how deep the glass sits in it and how deep the cracks go: UNKNOWN. The blade is seen edge-on from one side only on each dagger (the other edge was not tried; it would show the same strip).
- The back face of each blade and of each guard: UNKNOWN.
- How far the guard's two curls reach: they point at and away from the viewer here. Take it from the front.
- Where the gold wire runs round the grip and where the bell's slot sits: wrong in the side view (see Faults); from the front only.

## Verdict

Usable with named cautions. Good for: the heights of all parts of both daggers, the blade as a thin strip on the grip's middle line, the half mask's profile and its depth as a first guess, the round grip, collar, neck and bell. Cautions: (1) the two daggers are turned opposite ways, so the masks face each other (accepted by the lead, named in the sheet's heading); (2) the guard is made up (point on both sides, prongs, no scrolls), build it from the front; (3) the wire is drawn as arches, not a spiral; (4) the bell slot was not turned; (5) the strip's steel top and the 75 to 85 px thickness are the model's guesses; (6) the back of the blades is unknown, and the back column swaps the two daggers.

## Cost

MEASURED: 1 picture call of 5, none failed. Clock: first command 12:32:50 AM Mountain Time, December 4, 2026; report sent about 12:38 AM, so about 5 minutes.

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (1499 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side_left` (1497 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side2` (3163 characters):

> Image 1 shows one fantasy weapon from the front: a matched pair of two daggers with cracked mirror blades, standing side by side; the pair of two daggers is the one weapon. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. Image 1 shows the two daggers side by side, points up, each seen from the front. In the new picture both daggers stay exactly where they are in image 1: the left dagger in the left half of the picture, the right dagger in the right half, the same wide gap of plain grey between them, the same heights, the same size. The middle of the picture is the empty grey gap between the two daggers. Each dagger has been turned 90 degrees on its own vertical long axis (the line through the middle of its grip and its bell), both turned the same way, so that each one is now seen exactly from its side: a true 90 degree side elevation of each dagger. Neither dagger hides or touches the other. What each dagger shows from its side: the mirror blade in its gold frame is a flat plate, so it is nothing but one thin, straight, vertical strip of gold frame edge standing on the middle line of the grip, much thinner than the grip, running from the guard straight up to the sharp tip, with the tip at the same height as in image 1. The blade's broad face is turned away to the left and is not in the picture. The gold half mask is a raised relief on the front face of the blade only: it is now seen in profile as a low gold bump standing out to the left of the thin strip, at the same height as in image 1, with the brow, the nose and the grinning lips as its outline; nothing stands out on the right of the strip. The guard is a flat bar, now seen end-on and narrow, with the five-point star standing out a little to the left. The purple velvet grip wound with gold wire is round and exactly as wide as in image 1. The round gold bell at the bottom is exactly as wide as in image 1. There are exactly two daggers, each a slim upright column, each with exactly one mask bump. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By bardic_worker, Friday Dec 4, 2026, 1:01 AM Mountain Time.
Looked at: the side view PNG (2160x3840) in 5 overlapping pieces, rows 221 to 3616, both daggers, each beside the same rows of the approved front (pieces cut at 100 %, shown to me at 88 %; front reduced to 20 %); the left mask (rows 1130 to 1530) at a true 100 % beside the front at 100 %; rows 2090 to 2210 of the left dagger at 500 %.

### Marks
- none found. The guard's star is the front's plain five-point star, seen end-on as a point. No writing, letters, numbers or runes.

### Not named in the notes
- Left dagger, a slit of ground inside the weapon: 260 px of exact ground at rows 2118 to 2184, cols 581 to 587 (MEASURED), between the strip and a thin brown fin beside it, just above the guard. A few pale specks sit at its top end, rows about 2105 to 2125 (by eye at 500 %). The right dagger has no such slit at the same place (by eye). Whether it is meant as a gap or is a hole from the cut-out: UNKNOWN.
- A thin dark fin runs beside each strip on the mask's side, rows about 1800 to 2190 and again about 700 to 900 (by eye). The front has no part there that I can match it to; it may be the frame's shoulder seen from the side.
- 34 loose slivers of 1 to 11 px off the two daggers along the outlines, the largest 11 px at rows 1599 to 1610, col 1640 (MEASURED). Not seen by eye.

### Notes that are wrong
- none found (5 wire bands on each grip, 1 mask with 1 eye each, step in the strips, bell slots are as the notes say; the dark brow on the mask is in the front too).

### Do-not-mirror list
- complete

Verdict: notes need the lines above (the slit in the left dagger)

## What the lead did with it

Written by the lead, December 4, 2026, 1:32 AM Mountain Time.

- The slit of ground in the left dagger above the guard was a hole of the cut-out, not the picture model's gap: the take shows a dull grey band there, only 5 to 26 levels off its own ground. It was put back from the take's own pixels at 1:21 AM (trickster_a_worker, `fill.py` with threshold 4, box cols 579 to 588, rows 2112 to 2187: 757 px, 0 px changed outside; nothing painted). The lead looked at before and after at 6 times size. What part the band is: UNKNOWN; the front shows none. It runs on above the slit and sits at the same place on the right dagger. The gate is the same line for line as before.
- Two pale specks at the top end of that band (rows about 2110 and 2122, col about 581) are in the take itself: left, do not build them.
- The thin dark fin beside each strip stays, named, cause not known: the front shows no such part.
- Added 2:29 AM, from the independent check of the build-aid package (bardic_worker), measured again by the lead: at the two dagger tips, side view rows 241 to 271, the cut-out mask is narrower than the drawing. Over both daggers the mask has 20 px a row (median) where the picture has 29 px more than 12 levels off the ground, so each tip's outline is about a third narrower than drawn. It is under the line of the narrow-mask rule (5 px a piece), so it is not in the list of narrow places; it is the soft rim of the cut-out at a very thin part. The side view's outline curve and outline numbers are that much too narrow at the tips: take the tips' shape from the picture.

<!-- second look: end -->
