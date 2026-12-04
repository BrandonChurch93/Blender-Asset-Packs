# TR94 Strongman's great mallet - side and back views - notes

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 1:17 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - TR94 Strongman's great mallet side view - 2160x3840.png` (take `side_t2`)
- `Fantasy RPG Weapon Pack 2 - TR94 Strongman's great mallet front, side and back views - 4750x2076.jpg`
- `Fantasy RPG Weapon Pack 2 - TR94 Strongman's great mallet strict front view - 2160x3840.png` (take `front_t1`), the strict front the side view is placed on
- No back picture: the back column of the sheet is the strict front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/mw/views/TR94/work/front_t1.png`
- Takes: `TR94/takes/`. Placed pictures, masks, records: `TR94/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`); for the side call the accepted strict front, `ref_strict_front.jpg`. 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/TR94.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| front_t1 | TR94_front_t1.png | 1.3981 | 152-3685 | 272-1956 |
| side_t1 | TR94_side_t1.png | 1.4006 | 150-3690 | 505-1670 |
| side_t2 | TR94_side_t2.png | 1.4023 | 150-3689 | 487-1678 |

## Strict front

The approved picture is in its close-up's view, not square-on. A strict front (take `front_t1`, prompt `front`) was made first, placed on the approved picture's top and bottom rows, and the side view is placed on that strict front. Out file: `Fantasy RPG Weapon Pack 2 - TR94 Strongman's great mallet strict front view - 2160x3840.png`. MEASURED against the approved picture:

| landmark | found | approved row | strict front row | off, % of length | width approved / strict, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| barrel top | end, set by placing | 152 | 152 | +0.00 | - | - | ok |
| star, top point | by eye, good to about 15 px | 452 | 443 | -0.25 | - | - | ok |
| star, middle | by eye, good to about 15 px | 700 | 697 | -0.08 | - | - | ok |
| barrel underside at the collar | by eye, good to about 15 px | 1284 | 1284 | +0.00 | - | - | ok |
| collar under the head, lowest ring widest | from the outline | 1437 | 1433 | -0.11 | 196 / 197 | +0.5 % | ok |
| collar above the grip widest | from the outline | 2610 | 2610 | +0.00 | 234 / 236 | +0.9 % | ok |
| groove above the collar's lower ring narrowest | from the outline | 2649 | 2650 | +0.03 | 174 / 177 | +1.7 % | ok |
| collar's lower ring above the grip widest | from the outline | 2660 | 2662 | +0.06 | 184 / 185 | +0.5 % | ok |
| grip widest | from the outline | 2944 | 2937 | -0.20 | 224 / 224 | +0.0 % | ok |
| collar under the grip widest | from the outline | 3282 | 3284 | +0.06 | 238 / 237 | -0.4 % | ok |
| neck above the bell narrowest | from the outline | 3325 | 3328 | +0.08 | 177 / 180 | +1.7 % | ok |
| bell widest | from the outline | 3536 | 3539 | +0.08 | 370 / 372 | +0.5 % | ok |
| bell bottom | end, set by placing | 3684 | 3687 | +0.08 | - | - | ok |

Strict front gate: **PASS**. Widths of parts that the approved picture shows turned are not expected to agree; heights are. Ground: 0 px off the ground colour farther than 8 px from the outline; soft edge 41326 px reaching 6.4 px. What the strict front changed against the approved picture is under Faults.

## Takes

| take | prompt key | kept | why |
|---|---|---|---|
| front_t1 | `front` (strict front; reference `ref_front.jpg`, the approved picture) | yes | barrel square-on, both ends edge-on, star in the middle; passes its gate against the approved picture (pole and grip rows and widths) and the look at full size |
| side_t1 | `side2` (references: image 1 `ref_strict_front.jpg`, image 2 `ref_front.jpg`) | no | a true end-on view, but the grip's bulge sits 23 px low: middle of its widest stretch at row 2960 against 2937 (MEASURED), +0.65 % |
| side_t2 | `side2`, the same wording and the same two references | yes | end-on view of the mask end; gate PASS |

Two things differ from the README's steps, both STATED here so they can be checked:
- The side calls had **two** reference pictures. The strict front does not show the mask (it is in the end that points away), so the approved picture was given as image 2 "only to learn what that end looks like". The side view is still placed on and gated against the strict front.
- A landmark was changed during the strict check. "grip top narrowest" had a window (rows 2650 to 2720) holding two notches, one above the collar's lower ring (row 2649 / 2650) and one under it (row 2672 in the approved picture); the script returned a different notch in each picture. It is replaced by the groove above the ring and the ring itself, each with its own window. The notch under the ring is named under Faults.

## Numbers

Weapon length 3536 px (rows 152 to 3687 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| head top | end, set by placing | 152 | 149 | -0.08 | - | - | ok |
| mask's nose, underside | by eye, good to about 15 px | 808 | 805 | -0.08 | - | - | ok |
| head underside at the collar | by eye, good to about 15 px | 1284 | 1292 | +0.23 | - | - | ok |
| collar under the head, lowest ring widest | from the outline | 1433 | 1431 | -0.06 | 197 / 201 | +2.0 % | ok |
| collar above the grip widest | from the outline | 2610 | 2610 | +0.00 | 236 / 237 | +0.4 % | ok |
| groove above the collar's lower ring narrowest | from the outline | 2650 | 2652 | +0.06 | 177 / 176 | -0.6 % | ok |
| collar's lower ring above the grip widest | from the outline | 2662 | 2663 | +0.03 | 185 / 187 | +1.1 % | ok |
| grip widest | from the outline | 2937 | 2953 | +0.45 | 224 / 224 | +0.0 % | ok |
| collar under the grip widest | from the outline | 3284 | 3286 | +0.06 | 237 / 241 | +1.7 % | ok |
| neck above the bell narrowest | from the outline | 3328 | 3331 | +0.08 | 180 / 181 | +0.6 % | ok |
| bell widest | from the outline | 3539 | 3546 | +0.20 | 372 / 371 | -0.3 % | ok |
| bell bottom | end, set by placing | 3687 | 3691 | +0.11 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **PASS**. Largest offset +0.45 % (grip widest). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - TR94 Strongman's great mallet side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 38020 px not exactly the ground colour, reaching 6.8 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

MEASURED (px in the 2160x3840 picture) unless marked by eye:

- Head seen end-on: one circle. Across the stud tips it is 1197 px wide at row 728 (cols 484 to 1680) and about 1173 px tall (row 149 to about 1322 by eye; the lowest stud lies over the collar). In the strict front the right-hand ring with its studs is 1143 px tall (rows 161 to 1303). **So the side view's head is 4.7 % wider than the front's ring is tall, just inside the 5 % line, and about 2 % wider than it is tall.** This was measured by hand; `landmarks.py` cannot compare a side width with a front height. Build the ring round, to the front's height.
- The barrel's length is not in the side view. In the strict front it is 1631 px (cols 271 to 1901, rows below the nose), 1690 with the nose. In the approved picture the head is 1924 px across, but turned, with the end ring seen as an oval, so the two do not compare. STATED: the barrel's true length is the picture model's choice in the strict front: UNKNOWN from the approved picture alone.
- The mask's nose stands about 53 px past the right-hand ring in the strict front (col 1948 against 1895, rows about 685 to 830). STATED: the model's reading; in the approved picture the nose stands out of the hollow, how far cannot be measured from a turned view.
- Pole, rows 1500, 1800, 2100, 2400: approved 145, 143, 143, 144; strict front 149, 148, 145, 144; side 147, 147, 146, 145.
- Collar under the head 197 / 201; collar above the grip 236 / 237; groove above its lower ring 177 / 176; lower ring 185 / 187; grip at its widest 224 / 224; collar under the grip 237 / 241; neck above the bell 180 / 181; bell 372 / 371 (strict front / side). Round parts: believable, build to the approved picture's widths (in the strict-front table of the notes).

## Faults

Strict front against the approved picture (the approved picture rules wherever they differ):
- The head is square-on in the strict front and turned in the approved picture; that is the point of it. Head widths do not compare (above).
- The star: its top point is at row 443 against 452 in the approved picture, its middle at 697 against 700 (by eye on ruled strips). In the strict front it sits in the middle of the barrel, straight above the pole; in the approved picture it is left of the pole because the head is turned.
- Under the collar's lower ring above the grip the approved picture has a notch 173 px wide at row 2672; the strict front has none there (180 px).
- The pole is 1 to 5 px wider in its upper part (149 against 145 at row 1500).
- Studs: 9 in view on each ring, seen edge-on (by eye at full size). The approved picture has 11 in view on the mask ring and 9 on the far ring. Take the count from the approved picture and the side view.
- The diamonds on the band were not counted row by row; take the pattern from the approved picture.
- The nose tip shows past the right-hand ring (above). No other part of the mask shows; no glow.

Side view (side_t2):
- The grip's widest stretch is 16 px lower than in the strict front (row 2953 against 2937, +0.45 %, inside the line but close to it). The bell's widest row is 7 px low (+0.20 %).
- The ring is 4.7 % wider than the front's ring is tall (above).
- 16 studs all round the ring, evenly spaced (by eye). They stand on a narrow dull band outside the ring's gold face. In a true end-on view that band would be hidden behind the face; it reads as a trace of perspective. Do not build it as a second ring.
- The mask is drawn from straight in front: the picture model's reading of a mask that the approved picture shows only at a slant. The approved picture rules for the face.
- The barrel's bulge does not show behind the ring. In the strict front the barrel's top (row 152) is 9 px above the ring's top stud (row 161), so little would show.
- The bell shows slots towards both sides at the bottom; the front shows one slot facing the camera. A cross slot would give both, but that is not known: UNKNOWN.
- No flare, haze or sparkle seen at full size; the eyes glow on the mask only. Cut-out: 0 ground px off, nothing bitten or shut found.
- Emblems, writing, runes: none seen at full size. The mask is the approved picture's grinning mask; the star is a plain five-point star.
- Blue-green speck in the left bell slot, found by the second look (bardic_worker, 1:03 AM Dec 4): 7 px, rows 3639 to 3641, cols 1012 to 1014 (MEASURED; strongest pixel RGB 46,77,81). It is not on the ground. It sits on the slot's rim inside the bell and is in the take itself at the same place (looked at at 8x): the picture model drew it. `mend.py` rightly refuses it (its box holds 64 px of the weapon), and `fill.py` has nothing to bring back. Left as it is. Do not build it.
- Bottom edge of the bell, rows about 3680 to 3691, found rough by the second look: the dotted look is in the take itself. The take draws the bell's lip as a dark line with a row of pale beads under it and ends within one or two rows below them; the placed picture is the take there to within a few levels (looked at at 5x, colours compared at cols 1060, 1100, 1130, MEASURED). The cut-out did not bite: 23 single px of exact ground along the 220 px wide rim where the take is more than 12 levels off its ground (MEASURED). Not filled: at an outline a fill would bring back the take's soft edge, not weapon. Left as it is. Whether the lip is beaded or plain: take it from the approved picture.

## Do not mirror

The back column of the sheet is the strict front flipped by script. It is right for the outline only. Do not take these from it:

- The red stripes on the pole and the seams on the grip: a spiral keeps its hand when seen from behind; the flipped picture shows it wrong-handed.
- The star: whether the back of the barrel carries a star too: UNKNOWN. The flipped picture shows one; that is not a finding.
- The far striking face (the left-hand end in the front): hidden in every picture. What it carries: UNKNOWN. The approved picture's notes say the same and nothing was made up for it.
- The mask and its nose: on one end only as far as the pictures show.
- The bell's slot and the engraved band round the bell: the slot is one-sided in the front; a flipped engraving is a different engraving.
- The diamonds: whether the pattern runs unbroken round the back is not known.

## What the side view cannot tell

- Thickness of flat parts: none on this weapon but the star, whose height off the barrel is not shown.
- Depth of the hollow behind the mask and how far the mask stands out: made up.
- All engraving in the side view (the bell's band): invented; take engraving from the approved picture only.
- The left-hand end of the barrel. The opposite side (90 degrees left) was not tried: no picture shows that end, so a take could only make it up.
- The barrel's length (the strict front is the only picture that gives it, and it is the model's choice).

## Verdict

Usable with named cautions. Strict front: accepted, gate PASS against the approved picture (largest offset -0.25 %, the star's top point, by eye; pole and grip parts within 0.20 % and +1.7 % of width). Side view: gate PASS against the strict front (largest offset +0.45 %, grip's widest stretch; round parts within +2.0 %); the head's ring is 4.7 % too wide by a hand measure. Build the ring to the front's height, the face from the approved picture, the barrel's length as a design choice.

## Cost

Picture calls (MEASURED): 3 of 8 (1 strict front, 2 side); 3 pictures; 2 kept. Time: 12:43 to 12:54 AM Mountain Time, Dec 4 (from the clock).

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (1499 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side_left` (1497 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `front` (3137 characters):

> Image 1 shows one fantasy weapon: a great mallet whose head is a barrel lying across the top of a long striped pole, with a gold mask set into one end of the barrel. It is a 3D game model on a plain grey background, seen at a slight angle. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its strict orthographic FRONT VIEW for a 3D modeller's turnaround sheet. In this front view the camera looks square-on at the long side of the barrel. The barrel's long axis runs exactly left to right across the picture and is level. Its two round ends, the striking faces, point exactly left and exactly right, so each is seen exactly edge-on: at each end only the gold ring with its cone studs is seen, from its side, as one straight upright gold rim with studs standing out from it; the round opening inside the ring is not seen at all. The gold mask is sunk into the right-hand end and looks to the right, away along the barrel's axis; in this view it is completely hidden: no face, no glowing eyes, no dark hollow, no oval of a ring. The barrel is the same left and right. From left to right: the studded gold ring seen edge-on, black lacquered wood, one wide gold band, the band of black and ivory diamonds with the ONE gold five-point star exactly in the middle of the barrel, straight above the pole, one wide gold band, black lacquered wood, the studded gold ring seen edge-on. The barrel bulges a little in the middle; it is exactly as tall as in image 1 and its top and its underside are at the same heights as in image 1. The pole comes straight down from the middle of the barrel's underside and is exactly as in image 1, every part at the same height and the same width: the gold collar under the head, the black pole with its five slanted red stripes, the gold collar above the grip, the purple velvet grip with its five seams, the gold collar under the grip, and the gold bell with its engraved band and its slot at the bottom. There is exactly one star, no mask in view, and no other emblem. The camera is square-on and level: no perspective, no tilt, no three-quarter angle, nothing turned towards the camera. The long axis is vertical in the middle of the picture and the weapon is centred on it. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side2` (3232 characters):

> Image 1 shows one fantasy weapon from the front: a great mallet whose head is a barrel lying across the top of a long striped pole, with a gold mask set into the right-hand end of the barrel. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. Image 2 shows the same weapon turned a little, so that the right-hand end of the barrel can be seen; use image 2 only to learn what that end looks like: the gold ring with its cone studs, the dark hollow inside it and the gold grinning mask in the hollow. The camera has moved 90 degrees to the right round the vertical long axis and now looks straight along the barrel's long axis at its right-hand end. What this view shows: the barrel is seen exactly end-on, so the head is ONE circle and not a long barrel. Its outline is round, exactly as tall as the barrel is in image 1, exactly as wide as it is tall, with its top and its underside at the same heights as in image 1, centred on the pole. The circle is the right-hand striking face seen square-on: outermost the gold ring as a full round ring, with its cone studs standing out all round its rim like short spikes, evenly spaced; inside the ring the dark round hollow; in the hollow the gold grinning mask, upright, seen from straight in front, looking at the camera: two glowing orange eyes side by side, the nose in the middle pointing at the camera, the wide grin with its teeth below. It is the same mask as in image 2, the same plain grinning face, not restyled. The barrel's long side is behind the ring and is NOT seen: no star, no diamonds, no wide gold bands, no black barrel side in this view. Below the head the pole is exactly as in image 1, every part at the same height and as wide as in image 1: the gold collar under the head, the black pole with its slanted red stripes, the gold collar above the grip, the purple velvet grip with its seams, the gold collar under the grip, and the gold bell with its engraved band at the bottom. There is exactly one head, one ring, one mask, one pole. No playing-card joker, no letters, no other emblem. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By bardic_worker, Friday Dec 4, 2026, 1:03 AM Mountain Time.
Looked at: the strict front PNG and the side view PNG (both 2160x3840), each in 6 overlapping pieces, rows 129 to 3840; side view shown to me at 98 % beside the strict front; strict front shown at 74 % beside the approved front, then its head again at a true 100 % in 3 pieces (rows 130 to 1380); the three bells at 200 to 300 %; ring edges and the left bell slot of the side view at 230 and 700 %.

### Marks
- none found. The star is a plain five-point star, in the approved front too. The band round the bell is scrolls and dots in all three pictures, a different drawing in each; I can read no letter in any of them.

### Not named in the notes
- Side view: at 9 and 3 o'clock a pale pointed fin stands out past the ring's edge behind the studs, rows about 700 to 800, cols about 484 to 500 and 1665 to 1680 (by eye at 230 %). The fronts show no part there to match it.
- Side view: a blue-green speck of about 3 px inside the left bell slot, row about 3640, col about 1014 (by eye at 700 %).
- Side view: the bell's bottom edge is rough, a dotted fringe at rows about 3680 to 3691 (by eye at 700 %); 13 loose slivers of up to 12 px off the main piece (MEASURED).
- Strict front: the sheen on the dark barrel is close to the ground's colour. 37,561 px within 12 levels of the ground lie on the barrel at rows 250 to 460 (MEASURED); the largest joined patch is 9,420 px at rows 296 to 406, cols 889 to 1075. No exact ground is shut inside, so the cut-out is whole; a cut-out by colour would open holes there.

### Notes that are wrong
- none found (16 studs round the ring in the side view, 2 glowing eyes on the mask only, the nose tip past the right-hand ring in the strict front: as the notes say; stripes and grip seams slant the same way in all three pictures).

### Do-not-mirror list
- complete

Verdict: notes need the lines above

## What the lead did with it

Written by the lead, December 4, 2026, 1:32 AM Mountain Time.

- Looked at on the raw take (trickster_a_worker, 1:17 AM); no picture was changed. The speck in the left bell slot (7 px, rows 3639 to 3641, cols 1012 to 1014) is in the take itself and sits on the slot's rim, not on the ground: left, do not build it. The rough fringe at the bell's bottom edge (rows 3680 to 3691) is the take's own drawing, a dark line and then a row of pale beads: left; whether the lip is beaded or plain comes from the approved picture.
- The pale fins at 9 and 3 o'clock stay, named: the fronts show no such part.
- Strict front: the barrel's sheen is within 12 levels of the ground colour over 37,561 px. The cut-out is whole; anyone cutting this picture out by colour would open holes there. Use the masks.

<!-- second look: end -->
