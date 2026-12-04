# SW127 Prism scimitar - side and back views - notes

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 12:49 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar side view - 2160x3840.png` (take `side_t5`)
- `Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar front, side and back views - 3670x2076.jpg`
- No back picture: the back column of the sheet is the approved front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/wap2/references/approved/Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar final picture with recut blade A - 2160x3840.png`
- Takes: `SW127/takes/`. Placed pictures, masks, records: `SW127/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`). 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/SW127.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| side_t1 | SW127_side_t1.png | 1.3957 | 153-3688 | 929-1175 |
| side_t5 | SW127_side_t5.png | 1.3985 | 153-3688 | 931-1174 |

## Takes

MEASURED: 5 picture calls, 5 pictures, none failed. The cap of 5 is reached.

| take | prompt key | kept | why |
|---|---|---|---|
| side_t1 | `side` | no | true side view from the spine side, but it failed the numbers: the sleeve under the heart is 153 px against the front's 139 px (+10.1 %, limit 5 %). Rejected as the recipe says. |
| side_t2 | `side` | no | turned to the other side (the cutting edge towards the viewer); the crystal edge is framed in rose gold with pearls on both sides (made up), the wing is lost, the hand guard covers the grip |
| side_t3 | `side` | no | wing and hand guard both drawn in front of the grip: the guard is on the wrong side and covers the grip |
| side_t4 | `side` | no | same fault as take 3 |
| side_t5 | `side2` | yes | true side view, camera 90 degrees to the right (the rose-gold back and the wing are towards the viewer): crystal tip edge-on, the rose-gold back as one strip with the pearls showing past both its edges, the wing end-on, the heart block, the grip in full with nothing in front of it, lower collar, bow, bottom crystal. The scimitar's curve does not show again. Faults below. |

## Numbers

Weapon length 3533 px (rows 153 to 3685 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| blade tip | end, set by placing | 153 | 152 | -0.03 | - | - | ok |
| top end of the rose-gold back | by eye, good to about 15 px | 678 | 672 | -0.17 | - | - | ok |
| tip of the wing | by eye, good to about 15 px | 2205 | 2205 | +0.00 | - | - | ok |
| lowest pearl, middle | by eye, good to about 15 px | 2376 | 2382 | +0.17 | - | - | ok |
| bottom of the heart frame at the guard | by eye, good to about 15 px | 2705 | 2715 | +0.28 | - | - | ok |
| upper collar (sleeve under the heart) widest | from the outline | 2744 | 2733 | -0.31 | 139 / 144 | +3.6 % | ok |
| grip above the lower collar narrowest | from the outline | 3261 | 3254 | -0.20 | 135 / 138 | +2.2 % | ok |
| top edge of the lower collar | by eye, good to about 15 px | 3280 | 3287 | +0.20 | - | - | ok |
| bottom of the heart crystal | end, set by placing | 3685 | 3690 | +0.14 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **PASS**. Largest offset -0.31 % (upper collar (sleeve under the heart) widest). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - SW127 Prism scimitar side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 31706 px not exactly the ground colour, reaching 6.4 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

All widths MEASURED on the placed pictures (own pixels more than 12 levels off the ground), in px of the 2160x3840 canvas; the weapon is 3535 px long. The depths themselves are STATED by the picture model, not known. The blade's thickness above all is the model's guess.

- Crystal blade: front up to 606 px wide (row 820), 567 at row 1000, 490 at row 1300, 426 at row 1600. Side, above the rose-gold back: 18 px thick at row 200, 46 at row 300, 74 at row 400, 88 at row 500, 91 at row 600, 96 at row 700. Below row 800 the crystal shows only as a thin white line on each side of the rose-gold strip, 91 to 98 px apart. So the model says the crystal is about 96 px thick at its thickest (2.7 % of the weapon's length, about one sixth of the blade's width) and thicker than the metal back that holds it. Believable as a thick cut crystal, but a guess: nothing in the front picture says how thick the blade is.
- Rose-gold back: front, the frame with the pearl channel is about 105 px wide (by eye). Side: one strip about 67 px thick from row 672 to row 2420, on the axis; with the pearls counted in the outline is 112 to 118 px. It does not taper down its length.
- Pearls: 28 in the front (middles rows 794 to 2376). Side: 28 bumps on the right edge and 28 on the left (rows 797 to 2386), each standing 8 to 12 px past the strip. Count and places agree; that they show on both edges is a fault, see below.
- Wing: front reaches 336 px out to the side (cols 1146 to 1482) from row 2205 to about row 2660. Side: end-on on the middle, rows 2205 to 2645, about 95 px thick. Believable for a thick moulded wing; a guess.
- Heart block at the guard: front frame about 307 px wide (by eye). Side: 198 px deep (cols 954 to 1151) from row 2420 to row 2715. Believable, a guess.
- Sleeve under the heart: front 139 px, side 144 px (+3.6 %). Round, agrees.
- Grip: front 135 to 145 px, side 136 to 152 px with the ribbon counted in (rows 2800 to 3270); narrowest above the lower collar front 135 / side 138 px (+2.2 %). Round, agrees.
- Bow: front 466 px wide (row 3340), side 246 px (row 3400). See Faults: the side draws it as a smaller bow, not as a bow seen from its end.
- Bottom heart crystal: front 410 px wide at row 3600, side 104 px thick. A guess.

## Faults

Looked at at full size from row 130 to row 3720, beside the front.

- Pearls on both edges (rows 797 to 2386): the front has one row of 28 pearls in a channel on the front face. The side shows a pearl standing out past each edge of the strip, so it says there is a second row on the back face, or that the pearls are wider than the back. Whether the back face has pearls is UNKNOWN; do not build a second row from this picture. The wording asked for one row; the model did not follow.
- Pink heart gem on both faces (rows about 2500 to 2680, cols 940-955 and 1137-1151): the gem shows past both sides of the heart block. Whether the back has a gem is UNKNOWN.
- Hand guard not shown at all. In the front it is a crescent on the cutting-edge side from row 2560 to row 3310. Seen from the spine side it would lie behind the grip, and it is hidden only if it is thinner than the grip (143 px). Its thickness is UNKNOWN; the side view says nothing about it. The view from the other side was not kept: takes 2, 3 and 4 put the guard in front and each had a worse fault.
- Bow, wrong reading (rows 3310 to 3620): drawn as a small bow facing the viewer, two puffs side by side, 246 px wide, with three thin strips hanging down for the tails. A bow seen from its end would show one loop. The tails' cut ends and their stitching are lost. Take the bow from the front.
- Bottom crystal, changed (rows 3500 to 3690): the side ends in a point. In the front the heart's point is up under the knot and its two round lobes are at the bottom, so the bottom should be round in the side view. The length agrees (3685 / 3690).
- Ribbon on the grip: the front has three crossing bands, stitched on both edges. The side shows two broad bands with curved edges (rows about 2790 to 2950 and 3100 to 3250) and stitching; the slant and the crossing are lost. Take the winding from the front.
- Rose-gold strip, colour uneven: light rose from row 672 to about row 820, then a dull brown down to about row 1500, then lighter again (by eye). The front's rose gold is even and brighter. Take colours from the front.
- Top end of the back (rows 672 to 820): drawn as a square-ended cap. The front shows a pointed end. Its place agrees (678 / 672).
- Crystal: edge-on, with a ridge down the middle and two steps (rows about 420 and 615). A rainbow sheen shows in the tip only (rows about 330 to 650). The many facets, the fine cracks and the bevel on the cutting edge do not show; the cutting edge is on the far side.
- Wing feathers: the front has 4 short and 4 longer feathers; the side shows about 7 overlapping tips end-on. Not a count to build from.
- Flares, haze, sparkles, floating parts: none seen. Ground check of the out picture: 0 px off the ground farther than 8 px from the weapon (MEASURED by `sheet.py`). No second weapon, no doubled main part, no text.
- Writing, runes, emblems: none seen at full size.

## Do not mirror

The back column of the sheet is the approved front flipped by script. It is right for the outline only. Do not take these from it:

- The ribbon on the grip: seen from behind the bands slant the same way as from the front; the flipped picture shows them the wrong way.
- The 28 pearls: the flipped picture puts them on the back face. Whether the back has pearls is UNKNOWN.
- The pink heart gem and its frame: the same; UNKNOWN for the back.
- The facets and the bevel of the crystal: the flipped picture shows the front face's cut on the back face. How the back face is cut is UNKNOWN. The cracks: if they are inside the clear crystal they would show from behind about as flipped, if they are on the front face they would not; UNKNOWN which.
- The order of the six rainbow bands across the blade: flipped.
- The bow's knot, the tails' cut ends and the stitching on ribbon and tails: a flipped seam is on the wrong edge.
- The wing's feathers: the flipped picture shows the wing's front face on the back. Its place (spine side) is right in the flipped outline.
- Right to take from the flipped picture: the outline, and the places of the wing, the hand guard and the bow.

## What the side view cannot tell

- Thickness of flat parts (blades, wings, plates): the picture model's guess, not a measure.
- Depth of gems and of anything set into a face: made up.
- All engraving and marks in the side view: invented; take engraving from the front only.
- The crystal blade's thickness and cross-section: the model's guess (about 96 px, thicker than the metal back). How thin the cutting edge gets is UNKNOWN; it is on the far side in this view.
- The hand guard: hidden behind the grip. Its thickness and whether it lies in the middle of the grip's depth are UNKNOWN. The opposite side was tried in effect (takes 2, 3 and 4 show the guard in front) but none of them was usable.
- Whether pearls, the pink gem and the facets are on the back face as well: UNKNOWN.
- How far the wing and the bow stand out sideways: they point at the viewer here. Take it from the front.
- Facets, cracks and the rainbow: not to be read from this view.

## Verdict

Usable with named cautions, as a build aid for depths only. It gives: a straight column with no second curve, the crystal's guessed thickness, the back's thickness, the wing and the heart block end-on, and a grip and collars that agree with the front. Cautions: the blade thickness is a guess; pearls and the pink gem are drawn on both faces (back UNKNOWN); the hand guard is not shown; the bow and the bottom crystal's end are wrong; the ribbon's winding is lost; the strip's colour is off. Take the first take's failure as a warning too: the generic wording gave a sleeve 10 % too wide.

## Cost

MEASURED: 5 picture calls of 5 allowed, none failed (4 with the generic wording `side`, 1 with the described variant `side2`). Clock, Mountain Time: first command 12:38:52 AM, findings written 12:49 AM, Dec 4, 2026; about 11 minutes.

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (1929 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The crystal blade with its rose-gold back, the heart at the guard, the wing, the curved hand guard, the bow and the heart crystal at the bottom all lie in one flat plane, so from the side the blade is one thin, straight, vertical edge on the long axis and its curve does not show; the wing, the hand guard, the bow and the two hearts are seen edge-on and are thin. The grip and its two collars are round and as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side_left` (1927 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The crystal blade with its rose-gold back, the heart at the guard, the wing, the curved hand guard, the bow and the heart crystal at the bottom all lie in one flat plane, so from the side the blade is one thin, straight, vertical edge on the long axis and its curve does not show; the wing, the hand guard, the bow and the two hearts are seen edge-on and are thin. The grip and its two collars are round and as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side2` (2699 characters):

> Image 1 shows one fantasy weapon from the front: a scimitar with a broad curved crystal blade, a rose-gold back set with a row of pearls, a small white wing and a curved hand guard. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side, straight at the rose-gold back of the blade: a true 90 degree side elevation. The weapon is now a slim, straight, upright column. The blade is a flat plate lying in the plane of image 1, so from here it is one thin, straight, vertical strip on the long axis, thinner than the grip, and its curve does not show: at the top the pointed crystal tip, below it the rose-gold back running straight down to the guard, with the pearls seen as one row of small round bumps along its left edge, at the same heights as in image 1. At the guard the small white wing points at the camera and is seen end-on in the middle, as a narrow stack of feathers; behind it the heart frame is seen edge-on as a narrow rose-gold block. Below the guard the round white grip wound with pink ribbon is seen in full, with nothing in front of it, exactly as wide as in image 1; the narrow rose-gold collar at its top is exactly as wide as the grip. The curved hand guard is on the far side of the grip, exactly behind it, fully covered by the grip and not seen. At the bottom the pink bow is seen from its end, narrow, and under it the heart crystal is seen edge-on, thin. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By bardic_worker, Friday Dec 4, 2026, 1:05 AM Mountain Time.
Looked at: the side view PNG (2160x3840) at 100 % in 6 overlapping pieces, rows 132 to 3710, each beside the same rows of the approved front, also at 100 %; the crystal above the strip (rows 580 to 700) and the strip's edge with pearls (rows 1000 to 1120) at 500 %.

### Marks
- none found. Hearts, a wing, pearls and a bow; no writing, letters, numbers, runes or emblems in the side view or in the front.

### Not named in the notes
- 18 loose slivers off the main piece, all within a few px of the outline (MEASURED). The largest is a line 1 px wide and 27 px long at rows 620 to 647, cols 1099 to 1100, on the crystal's right edge; three more bits of 2 to 4 px lie on the same line at rows 613 to 654. Not seen by eye at 500 %: it reads as the crystal's own white edge.
- Nothing else. No patch of exact ground is shut inside the weapon (MEASURED).

### Notes that are wrong
- none found (checked by eye: pearls past both edges from about row 800 to 2390, the thin white line of the crystal on each side of the strip, the square cap at rows 672 to 820, the dull brown stretch of the strip, the wing end-on, the gem on both sides of the heart block, no hand guard, the bow as two puffs with three strips, the pointed bottom crystal, two broad ribbon bands).

### Do-not-mirror list
- complete

Verdict: notes need the lines above (the slivers only; nothing else to add)

## What the lead did with it

Written by the lead, December 4, 2026, 1:13 AM Mountain Time. 

- Nothing to do. The 18 slivers are pixels of the crystal's own white edge that the 12-level rule counts apart from the main piece; they are not loose parts.

<!-- second look: end -->
