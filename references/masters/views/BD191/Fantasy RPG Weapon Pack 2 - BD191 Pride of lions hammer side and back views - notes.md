# BD191 Pride of lions hammer - side and back views - notes

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 1:14 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - BD191 Pride of lions hammer side view - 2160x3840.png` (take `side_t1`)
- `Fantasy RPG Weapon Pack 2 - BD191 Pride of lions hammer front, side and back views - 4750x2076.jpg`
- `Fantasy RPG Weapon Pack 2 - BD191 Pride of lions hammer strict front view - 2160x3840.png` (take `front_t2`), the strict front the side view is placed on
- No back picture: the back column of the sheet is the strict front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/mw/views/BD191/work/front_t2.png`
- Takes: `BD191/takes/`. Placed pictures, masks, records: `BD191/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`); for the side call the accepted strict front, `ref_strict_front.jpg`. 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/BD191.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| front_t1 | BD191_front_t1.png | 1.3980 | 150-3688 | 206-1953 |
| front_t2 | BD191_front_t2.png | 1.3860 | 150-3688 | 148-2030 |
| side_t1 | BD191_side_t1.png | 1.3964 | 147-3692 | 542-1625 |

## Strict front

The approved picture is in its close-up's view, not square-on. A strict front (take `front_t2`, prompt `front`) was made first, placed on the approved picture's top and bottom rows, and the side view is placed on that strict front. Out file: `Fantasy RPG Weapon Pack 2 - BD191 Pride of lions hammer strict front view - 2160x3840.png`. MEASURED against the approved picture:

| landmark | found | approved row | strict front row | off, % of length | width approved / strict, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| horn tip (top) | end, set by placing | 150 | 149 | -0.03 | - | - | ok |
| collar under the drum widest | from the outline | 2114 | 2118 | +0.11 | 200 / 199 | -0.5 % | ok |
| pole between the pearl panels narrowest | from the outline | 2383 | 2389 | +0.17 | 112 / 111 | -0.9 % | ok |
| upper glowing collar widest | from the outline | 2834 | 2844 | +0.28 | 177 / 176 | -0.6 % | ok |
| collar under the glow widest | from the outline | 2895 | 2907 | +0.34 | 178 / 174 | -2.2 % | ok |
| lower glowing collar widest | from the outline | 3475 | 3479 | +0.11 | 175 / 172 | -1.7 % | ok |
| neck above the pommel narrowest | from the outline | 3503 | 3508 | +0.14 | 156 / 152 | -2.6 % | ok |
| pommel widest | from the outline | 3608 | 3613 | +0.14 | 215 / 214 | -0.5 % | ok |
| pommel end (bottom) | end, set by placing | 3685 | 3690 | +0.14 | - | - | ok |

Strict front gate: **PASS**. Widths of parts that the approved picture shows turned are not expected to agree; heights are. Ground: 0 px off the ground colour farther than 8 px from the outline; soft edge 73007 px reaching 6.7 px. What the strict front changed against the approved picture is under Faults.

## Takes

| take | prompt key | kept | why |
|---|---|---|---|
| front_t1 | `front` | no | Strict front asked for, but the head came back turned as in the approved picture (left mask showing its face, drum end an oval). Not placed. |
| front_t2 | `front2` | yes, as the strict front | Head square-on: the drum lies across the picture, both hoops are straight upright bars, both masks in profile. Strict gate against the approved picture PASS: largest offset +0.34 % (collar under the glow), largest pole width offset -2.6 % (neck above the pommel). Accepted by eye at full size, with the differences listed under Faults. |
| side_t1 | `side` | yes | Made from the strict front. Head seen end-on: one round disc with the roaring lion's face looking at the camera. Gate against the strict front PASS: largest offset -0.23 % (lion's nose, read by eye), largest round-width offset +2.7 % (pole between the pearl panels, 111 / 114 px). |

## Numbers

Weapon length 3542 px (rows 149 to 3690 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| horn tip (top) | end, set by placing | 149 | 146 | -0.08 | - | - | ok |
| lion's nose, middle | by eye, good to about 15 px | 1548 | 1540 | -0.23 | - | - | ok |
| underside of the drum hoop | by eye, good to about 15 px | 2116 | 2122 | +0.17 | - | - | ok |
| collar under the drum narrowest | from the outline | 2202 | 2196 | -0.17 | 151 / 150 | -0.7 % | ok |
| pole between the pearl panels narrowest | from the outline | 2389 | 2390 | +0.03 | 111 / 114 | +2.7 % | ok |
| upper glowing collar widest | from the outline | 2844 | 2847 | +0.08 | 176 / 176 | +0.0 % | ok |
| lower glowing collar widest | from the outline | 3479 | 3481 | +0.06 | 172 / 173 | +0.6 % | ok |
| pommel widest | from the outline | 3613 | 3618 | +0.14 | 214 / 215 | +0.5 % | ok |
| pommel end (bottom) | end, set by placing | 3690 | 3694 | +0.11 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **PASS**. Largest offset -0.23 % (lion's nose, middle). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - BD191 Pride of lions hammer side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 51215 px not exactly the ground colour, reaching 6.7 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

All MEASURED with profile.py on side_t1 against the strict front (front_t2), rows in the placed pictures.

- Head: 1881 px wide in the strict front at row 1540 (nose tip to nose tip); in the side view the head is 1085 px across at rows 1640 to 1660, and that width includes the red cord round the rim. From the side the head is a round disc; that it is as wide as the drum is high was checked by eye only (hoop underside 2116 in the front, 2122 in the side view). Believable: a drum on its side seen from its end.
- Flames and scrolls on top, rows 640 to 880: 530 to 994 px wide in the strict front, 259 to 279 px in the side view. The picture model drew them as one narrow row of blades; their real depth is its guess.
- Horn at row 300: 93 px in the strict front, 75 px in the side view. It curves to the right in the front and stands straight in the side view, which fits a curve that lies in the front's plane.
- Pole and grip: within 3 px of the strict front at all five gated places (151 / 150, 111 / 114, 176 / 176, 172 / 173, 214 / 215 px).
- Tassel cords: the outline across the two cords is 773 to 777 px wide in the strict front and 774 to 779 px in the side view (rows 2140 to 2380). The side view should show the tassels from the side, closer to the pole; the picture model kept the front's spacing. Do not take the tassels' place from the side view.

## Faults

Strict front (front_t2) against the approved picture. The approved picture rules wherever they differ.

- Tassels: the approved picture has four tassels at four places and four lengths. The strict front shows two pairs, one tassel behind the other, at the left and right hoop, all about one length. Count 4 in both.
- Right mask: in the strict front it roars with an open mouth like the left one. The approved picture shows the right mask from the side only, with snout and two fangs; whether it is the same face as the left is UNKNOWN in the approved picture. The strict front's right mask is the picture model's choice.
- Drum: bulging barrel in the approved picture, nearly straight-sided in the strict front.
- Collar under the drum: two pearl studs seen in the approved picture; the strict front shows one in the middle and a part of one at each edge.
- Horn band: one riveted band in the approved picture, drawn with two tiers in the strict front.
- Head width: 1749 px in the approved picture (turned), 1883 px in the strict front (square-on). Not comparable, as the README says.
- Underside of the drum at the pole: row 2096 in the approved picture, 2104 in the strict front (8 px).
- Same in both, counted at full size: 2 pearl bands round the drum, 1 leaf inlay, laced red and gold cord with knots, 2 long pearl panels and 2 round studs on the pole, 2 glowing bands, 1 horn.

Side view (side_t1) against the strict front.

- Colour: the brass is paler and a little pinker than in the front, and the picture is a little softer. Take colours and materials from the approved picture.
- Pole: the side view repeats the front's two pearl panels and two studs. Whether there are panels all round the pole is the picture model's guess.
- Tassels: one pair each side at the front's spacing (see Thickness). Made up.
- The mane's top tuft and the flames stand as a narrow column; the scrolls of the front are not seen.
- No flare, haze or sparkle seen at full size. No part doubled. The second mask is hidden behind the head, as it should be.
- Marks: none that read as writing. The leaf inlay on the drum (close to a fleur-de-lis, named in the approved picture's notes) is in the strict front, unchanged in kind; it is not seen in the side view.

## Do not mirror

The back column of the sheet is the strict front flipped by script. It is right for the outline only. Do not take these from it:

- The laced cord: its crossings, knots and the way each strand twists. A twisted cord seen from behind twists the same way; the flipped picture shows it the wrong way.
- The grip's wrapped bands: a wrap seen from behind slants the same way as from the front; flipped it slants the wrong way.
- The horn: it curves to one side; from behind it curves to the other side in the picture, which the flip happens to show, but its grain and band rivets are not to be taken from the flip.
- The two masks: the flip swaps left and right. Which mask roars with the full face of the approved picture must be taken from the approved picture, not from the back column.
- The leaf inlay and the small pearl shapes on the hoops, the pearl panels and studs on the pole: whether the back of the drum and pole carries the same inlay is UNKNOWN.
- The tassels: where each hangs.
- The four tassel cords: each is a twisted red and gold cord (strict front, rows about 2100 to 2390, by eye). A twisted cord seen from behind twists the same way; the flipped picture shows the twist the wrong way. (put right after the second look, 1:13 AM MT)

## What the side view cannot tell

- Thickness of flat parts (blades, wings, plates): the picture model's guess, not a measure.
- Depth of gems and of anything set into a face: made up.
- All engraving and marks in the side view: invented; take engraving from the front only.
- How far the lion's face stands out from the drum end (the depth of the mask): seen head-on, so UNKNOWN from this view; take it from the strict front's profile, which is itself the picture model's drawing.
- The second mask and the far drum end are hidden behind the head. The opposite side was not tried.
- How deep the flames and scrolls are front to back, and where the tassels hang seen from the side: the picture model's guess.
- The side view was placed on the strict front, not on the approved picture. Head rows of the side view were compared with the strict front only.

## Verdict

Usable with named cautions: the strict front and the side view agree with each other and with the approved picture's pole and grip inside the gate. The strict front is the picture model's redrawing, so the approved picture rules for the tassels' places and lengths, the right mask's face, the drum's bulge and the collar studs. Do not take colour, tassel places or the pole's inlay from the side view.

## Cost

3 picture calls of 8 (2 for the strict front, 1 for the side view), none failed (MEASURED). 7 minutes from the first command (12:38 AM) to the writing of these notes (12:45 AM Mountain Time, MEASURED from the clock).

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (1983 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The drum-shaped head is now seen end-on: its round end with the roaring lion mask faces the camera and fills the head's outline as a circle, the lion's face looks straight at the camera, and the drum's wooden side with the pearl inlay is not seen. The second mask is hidden behind the head. The horn and the brass flames stand on top in the middle. The pole, the collars, the grip and the pommel are round and as wide as in image 1; the tassels hang at the same heights as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side_left` (1981 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The drum-shaped head is now seen end-on: its round end with the roaring lion mask faces the camera and fills the head's outline as a circle, the lion's face looks straight at the camera, and the drum's wooden side with the pearl inlay is not seen. The second mask is hidden behind the head. The horn and the brass flames stand on top in the middle. The pole, the collars, the grip and the pommel are round and as wide as in image 1; the tassels hang at the same heights as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `front` (2325 characters):

> Image 1 shows one fantasy weapon: a war hammer whose head is a wooden drum lying on its side, with a brass lion mask on each end of the drum, on a short pole. It is a 3D game model on a plain grey background, seen at a slight angle. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its strict orthographic FRONT VIEW for a 3D modeller's turnaround sheet. In this front view the drum's long axis runs exactly left to right across the picture: one lion mask points exactly left, the other exactly right, each seen in pure profile only (one eye, the snout, the open mouth and the fangs from the side). Neither mask is turned towards the camera and neither round end of the drum is seen as a disc: each brass hoop is seen edge-on as a straight upright band. The drum's wooden side with the pearl leaf inlay, the two pearl bands and the laced red and gold cord fills the middle and is left-right symmetrical about the pole. The horn and the brass flames stand on top in the middle; the four tassels hang below the drum, two on each side of the pole. The pole, its brass collars, the two glowing bands, the wrapped grip and the pommel are unchanged and sit at the same heights as in image 1. The camera is square-on and level: no perspective, no tilt, no three-quarter angle, nothing turned towards the camera. The long axis is vertical in the middle of the picture and the weapon is centred on it. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `front2` (3188 characters):

> Image 1 shows one fantasy weapon: a war hammer whose head is a wooden drum lying on its side, with a brass lion mask on each end of the drum, on a short pole. It is a 3D game model on a plain grey background. In image 1 the head is turned about a third towards the camera's left, so the left lion mask shows its whole face and the left end of the drum is seen as an oval. Do not edit image 1 and do not copy its view. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a completely NEW picture of the same weapon: its strict orthographic FRONT VIEW, as if the weapon had been turned about its pole until the drum lies exactly across the picture. In this front view the drum's long axis runs exactly left to right across the picture: one lion mask points exactly left, the other exactly right, each seen in pure profile only (one eye, the snout, the open mouth and the fangs from the side). Neither mask is turned towards the camera and neither round end of the drum is seen as a disc: each brass hoop is seen edge-on as a straight upright band. The drum's wooden side with the pearl leaf inlay, the two pearl bands and the laced red and gold cord fills the middle and is left-right symmetrical about the pole. The horn and the brass flames stand on top in the middle; the four tassels hang below the drum, two on each side of the pole. The pole, its brass collars, the two glowing bands, the wrapped grip and the pommel are unchanged and sit at the same heights as in image 1. In the new picture the drum is seen exactly from its side as a barrel shape: the two brass hoops are two straight upright bars of equal height at its left and right ends, not ovals, and no part of the flat face of either drum end is seen. The left lion mask is a profile silhouette facing left and its nose tip is the leftmost point of the weapon; the right lion mask is a profile silhouette facing right, as large as the left one, and its nose tip is the rightmost point. The head reaches as far to the left of the pole as to the right of it, and the pole meets the drum at the middle of the drum's length. The camera is square-on and level: no perspective, no tilt, no three-quarter angle, nothing turned towards the camera. The long axis is vertical in the middle of the picture and the weapon is centred on it. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By trickster_b_worker, Dec 4, 2026, 12:59 AM Mountain Time.
Looked at: side view in 4 pieces at 100 %; strict front in 6 pieces (4 at 100 %, the two widest shown at 89 % by the viewer); approved front in 2 pieces at 50 %; findings.md.

### Marks
- None found that the notes do not name. Side view: no mark of any kind (by eye).
- Strict front, small pearl shapes on the two hoops (three on each, about rows 1400, 1650, 1890, cols about 660 and 1515, by eye): each reads as a small tulip or lily bud, about 35 px. The approved front has them too. I do not read them as a known emblem; not sure. The notes call them "small pearl shapes" only. The big leaf inlay (close to a fleur-de-lis) is named in the notes.

### Not named in the notes
- Side view, horn band (rows about 590 to 650): one tier with a bead row and rivets. The strict front has two tiers there (the notes name the strict front's two tiers against the approved picture's one, but not that the side view differs from the strict front). By eye.
- Ground: no speck, haze or hole found. MEASURED: no bit apart from the main shape larger than a few px; the outline at the two glow bands (rows 2885 and 3515) is not wider than the pole next to them in the side view, the strict front or the approved front.

### Notes that are wrong
- none found (checked: collar studs, 2 pearl panels and 2 studs on the pole, 2 glow bands, tassels as two pairs, second mask hidden).

### Do-not-mirror list
- Missing: the four tassel cords are twisted cords too; their twist must not be taken from the flipped picture (the list names the laced cord's twist and the tassels' places only). Small.

Verdict: notes need the lines above (two small lines: horn band in the side view, tassel cords' twist). Nothing that misleads the build was found.

## What the lead did with it

Written by the lead, December 4, 2026, 1:13 AM Mountain Time. 

- NAMED, not sure: the three small pearl shapes on each hoop (strict front rows about 1400, 1650, 1890; in the approved front too) read to the second look as a small tulip or lily bud. The lead looked at one at 6x: a pearl inlay cut as a bud or crescent, not an emblem.
- The horn band has one tier in the side view and two in the strict front: stays, named; the approved picture rules. The tassel cords' twist is added to the do-not-mirror list in the notes above.

<!-- second look: end -->
