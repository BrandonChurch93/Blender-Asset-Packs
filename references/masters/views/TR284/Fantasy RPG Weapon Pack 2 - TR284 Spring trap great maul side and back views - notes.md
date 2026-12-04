# TR284 Spring trap great maul - side and back views - notes

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 1:21 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - TR284 Spring trap great maul side view - 2160x3840.png` (take `side_t1f`)
- `Fantasy RPG Weapon Pack 2 - TR284 Spring trap great maul front, side and back views - 3670x2076.jpg`
- No back picture: the back column of the sheet is the approved front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/wap2/references/approved/Fantasy RPG Weapon Pack 2 - TR284 Spring trap great maul final picture - 2160x3840.png`
- Takes: `TR284/takes/`. Placed pictures, masks, records: `TR284/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`). 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/TR284.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| side_t1 | TR284_side_t1.png | 1.3965 | 150-3686 | 656-1494 |
| side_t1f | TR284_side_t1.png | 1.3965 | 150-3686 | 656-1494 |
| side_t2 | TR284_side_t2.png | 1.4026 | 150-3687 | 687-1501 |
| side_t3 | TR284_side_t3.png | 1.4026 | 150-3685 | 657-1613 |
| side_t4 | TR284_side_t4.png | 1.3971 | 150-3686 | 655-1611 |
| side_t5 | TR284_side_t5.png | 1.3971 | 150-3686 | 656-1511 |

Hand mends of `side_t1f` (MEASURED; done after placing, the take itself is unchanged):
- fill, box cols 1286-1312, rows 874-948: 1192 px that the cut-out had taken from the weapon put back from the take TR284_side_t1.png itself (same scale and place as the placing step, Lanczos; nothing painted): 235 px that were exact ground and 957 px of cut edge; set to weapon in the mask. 139 px in the box were left as they are because the take shows its own ground there (within 12 levels of RGB 115,110,114). 0 px changed outside the filled pixels. back of the head, between the cream head and the lever: the cut-out had bitten a ragged piece out of the cream head; the take shows the head whole there with a clean edge to the wedge of air (looked at the take at 4x). The wedge of air itself is left.

## Takes

| take | prompt key | kept | why |
|---|---|---|---|
| side_t1 | `side2` | yes, as `side_t1f` (the same take with one bite of the cut-out put back from the take, see Faults), as the best of five; **the gate FAILS on two small parts** | a true side view: face in profile, one spring end-on, lever at the back. The lever's top end and the hat's side button sit too high (see Faults) |
| side_t2 | `side3` (side2 plus the lever's and the button's height in words) | no | lever top still too high (row 414 against 492, MEASURED); the lever redrawn as a plain straight bar with a hinge |
| side_t3 | `side4` (side3 plus "the lever leans, so it looks shorter") | no | two levers |
| side_t4 | `edit_t1` (side_t1 given back as the reference, two corrections asked) | no | lever top row 513 against 492 (MEASURED, +0.59 %, just over the line) and the lever now shows its broad face; on the hat the lower stud grew to a large ball (rows about 635 to 775 by eye) and a chain was added under it down to about row 890 |
| side_t5 | `edit_t1_b` (side_t1 as the reference, the lever only) | no | lever redrawn as a thin curled wire; a chain added from the hat's stud to it |

The cap of 5 calls is used up. No take passes the gate. side_t1 is kept because everything in it but the two parts named passes, and nothing main is added or doubled.

## Numbers

Weapon length 3535 px (rows 151 to 3685 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| crown points top | end, set by placing | 151 | 150 | -0.03 | - | - | ok |
| crown points widest | from the outline | 206 | 206 | +0.00 | 503 / 501 | -0.4 % | ok |
| crown band lower edge on the hat | by eye, good to about 15 px | 306 | 307 | +0.03 | - | - | ok |
| hat's side button, middle | by eye, good to about 15 px | 479 | 430 | -1.39 | - | - | FAIL |
| lever top end | by eye, good to about 15 px | 492 | 397 | -2.69 | - | - | FAIL |
| hat's lower stud, middle | by eye, good to about 15 px | 714 | 700 | -0.40 | - | - | ok |
| eye, middle of the spiral | by eye, good to about 15 px | 874 | 882 | +0.23 | - | - | ok |
| spring axis at the jaw hinge | by eye, good to about 15 px | 1332 | 1330 | -0.06 | - | - | ok |
| gold collar above the grip widest | from the outline | 2684 | 2684 | +0.00 | 170 / 167 | -1.8 % | ok |
| ring above the end bell's neck widest | from the outline | 3453 | 3455 | +0.06 | 172 / 170 | -1.2 % | ok |
| neck above the end bell narrowest | from the outline | 3496 | 3500 | +0.11 | 136 / 132 | -2.9 % | ok |
| end bell widest | from the outline | 3576 | 3578 | +0.06 | 226 / 225 | -0.4 % | ok |
| end bell bottom | end, set by placing | 3685 | 3688 | +0.08 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **FAIL**. Largest offset -2.69 % (lever top end). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - TR284 Spring trap great maul side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 49745 px not exactly the ground colour, reaching 6.4 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

MEASURED (px in the 2160x3840 picture), front width / side width, unless marked by eye:

- Crown: band 420 / 419 at row 300; across the points 503 / 501. Round: believable.
- Hat: in the front 630 to 633 px across with its two side buttons (rows 460 to 480); the fur alone about 585 by eye. In the side view the fur is 598 to 606 px deep (rows 460 to 600). STATED: a hat about as deep as it is wide; the depth is the picture model's choice, the front cannot check it.
- Head in the side view, whole outline without the lever, rows 900 to 1200: 623 to 678 px from the nose and fangs to the back. The upper jaw and nose reach to col 696, the open lower jaw to col 671 (axis col 1062). STATED: the model's reading of a nutcracker jaw; how far the jaws stand out is not fixed by the front.
- Pole under the head 138 / 135 (row 1700); pole 118 / 119, 118 / 116, 119 / 120 (rows 2000, 2300, 2600); gold collar above the grip 170 / 167; ring above the end bell's neck 172 / 170; neck 136 / 132; end bell 226 / 225. Round parts: believable, build to the front's widths.
- Grip with its chain, rows 2900, 3100, 3300: 188, 164, 151 / 144, 150, 192. The chain's loops fall at other rows in the side view, so these do not compare; the cloth itself is not measured apart from the chain.
- Lever: seen edge-on, about 75 px across at row 600 where it is cut by that row. Its thickness is the model's guess.

## Faults

- **Lever too tall (gate FAIL).** Top end at row 397 in the side view, row 492 in the front (MEASURED): 95 px, 2.69 % of the length. STATED why: in the front the lever leans over to the side; the picture model stood it upright and kept its full length. Build the lever's height and lean from the front. Words, a leaning hint and two edit calls did not cure it.
- **Hat's side button too high (gate FAIL).** Its middle is at about row 430 in the side view, about row 479 in the front (read by eye on ruled strips): 49 px, 1.39 %. The smaller stud under it is at about 700 against 714 (inside the line) but drawn larger than in the front (about 90 px tall against about 62, by eye).
- Between the button and the stud the side view draws a chain of six links (rows about 477 to 650). The front shows a narrow patterned gold strip there, seen from its edge (rows about 520 to 660). Whether it is a chain or a bar: UNKNOWN. Take it from the front.
- Spring: drawn as a round gold cap (rows about 1255 to 1425 by eye) on a **dark round plate about 237 px tall** (rows about 1228 to 1465 by eye). The front's coil is 157 px tall at col 1600 (rows 1258 to 1414, MEASURED) and has no plate wider than the coil. The dark plate is added; do not build it. The coil's turns cannot be seen end-on; count them in the front.
- Back and underside of the head: drawn as purple cloth with a gold arc on the cream head. Not in the front; the model's guess.
- Two bells hang from a collar point at the back (rows about 1480 to 1560). In the front the bells at that height hang under the springs. Where they hang in depth is not fixed by the front.
- The end bell's slot faces the camera in the side view as it does in the front. Whether the bell has a slot on its side too: UNKNOWN. Take it from the front.
- The grip's chain reads as three separate loops in the side view; in the front it is one chain wound down the grip.
- Mouth glow is weaker than in the front. No flare, haze or sparkle seen at full size.
- Emblems: the jester mask is the front's own mask seen in profile; the front's notes already name it as close to a playing-card joker. Nothing new added. The lever's scroll is seen edge-on; no letter. Real writing or runes: none seen at full size.
- Cut-out: 0 ground px off. **One bite, found by the second look (bardic_worker, 1:00 AM Dec 4), now filled.** At the back of the head, between the cream head and the lever (rows about 880 to 945, cols about 1293 to 1312), the cut-out had bitten a ragged piece out of the cream head beside the wedge of air there. The take, looked at at 4x, shows the head whole with a clean edge to the wedge. `fill.py` put the take's own pixels back in the box cols 1286-1312, rows 874-948: 1,192 px (235 px that were exact ground and 957 px of ragged cut edge); 139 px in the box were left because the take shows its ground there; 0 px changed outside the filled pixels (MEASURED by the tool). Nothing painted. The wedge of air between head and lever is real air in the take and is left: 1,045 px of exact ground at rows 856 to 949, cols 1301 to 1339 after the fill, 1,280 before (MEASURED). The gate table is the same line for line after the fill. Nothing else bitten or shut found at the sizes looked at.

## Do not mirror

The back column of the sheet is the approved front flipped by script. It is right for the outline only. Do not take these from it:

- The lever: it leans to one side. Flipped, it leans to the other side; seen from behind it would lean to that side too, but its back face is not known from any picture: UNKNOWN.
- The bands on the pole and the chain wound round the grip: a spiral keeps its hand when seen from behind; the flipped picture shows it wrong-handed.
- The face, the eyes, the fangs and the glowing mouth: one-sided. The back of the head is not known from any picture; the side view's purple back is a guess.
- The hat chain: whether it runs round the back of the hat as well: UNKNOWN.
- The jester masks: they face the front. A flipped mask on the back is not a finding.
- The crescent moons: a crescent opens one way; flipped, it opens the other way.
- The lever's raised scroll: the front's notes read it as close to an "S"; flipped it is a different mark.
- The end bell's slot: one-sided as far as the pictures show.

## What the side view cannot tell

- Thickness of flat parts (the lever, the moons, the collar points): the picture model's guess, not a measure.
- Depth of anything set into a face: made up.
- All engraving in the side view (crown band, lever): invented; take engraving from the front only.
- The far flank (second spring, mask, bells, moon, collar points) is hidden by the head in this view. STATED: the front shows the two flanks alike, so the opposite side was not tried.
- How deep the hat and the head are, and how far the jaws stand out.
- The height and lean of the lever and the height of the hat's side button: wrong in this view, take them from the front.

## Verdict

Gate FAIL: 2 of 11 landmarks (lever top end 2.69 %, hat's side button 1.39 %); the other nine are within 0.40 % and the five round parts within 2.9 %. Not passed inside the cap of 5 calls. Usable with named cautions for the face in profile, the jaws, the spring's place, the heights of the crown, hat, eye and hinge, and the round parts of the pole, grip and bell. Not for the lever, the hat's side button, the dark plate behind the spring or the back of the head.

## Cost

Picture calls (MEASURED): 5, the cap; 5 pictures; 1 kept. Time: 12:30 to 12:43 AM Mountain Time, Dec 4 (from the clock).

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (1499 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side_left` (1497 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1.  Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side2` (3418 characters):

> Image 1 shows one fantasy weapon from the front: a great maul whose head is a nutcracker's head with a purple fur hat, a gold crown and a wide-open mouth full of gold fangs that glows from inside, with a lever at the back of the head. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera has moved 90 degrees to the right round the vertical long axis and looks exactly at the right-hand flank of the head. The face that looked at the camera in image 1 now looks to the LEFT edge of the picture and is seen in pure profile. What this view shows, from top to bottom: the round gold crown, as wide as in image 1; the purple fur hat seen from its side, a block about as deep as it is wide in image 1, with the gold hat chain running along its side; below it the bone-white face in profile on the left: one spiral eye, the nose pointing left, and the open mouth as a side profile: the upper jaw above and the lower jaw below, open like a nutcracker towards the left, the gold fangs seen from the side, the orange glow inside the mouth. In the middle of the head's flank is the jaw hinge with ONE coil spring that points straight at the camera, so it is seen end-on as a round gold coil with its round end cap in the middle; from it hang, in front of the head's flank, one short gold chain with one small gold bell and one small gold jester mask, and from the jaw one dark chain with one dark crescent moon. Above the spring one point of the chequered black and cream jester collar with its gold bell points at the camera and is seen foreshortened. The lever with its raised gold scroll is at the back of the head, so it is on the RIGHT of the picture, rising up and back behind the hat, seen from its side. The spring, collar point, chain, bell, mask and moon of the far flank are hidden behind the head. There is exactly one head, one face in profile, one crown, one lever. Below the head: the round pole with dark and pale slanted bands, the gold collar, the purple cloth grip with the dark chain wound round it and its two crescent moons, and the round gold bell at the bottom, all round parts as wide as in image 1 and at the same heights. The jester masks keep the plain grinning face of image 1; no playing-card joker, no letters. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side3` (3989 characters):

> Image 1 shows one fantasy weapon from the front: a great maul whose head is a nutcracker's head with a purple fur hat, a gold crown and a wide-open mouth full of gold fangs that glows from inside, with a lever at the back of the head. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera has moved 90 degrees to the right round the vertical long axis and looks exactly at the right-hand flank of the head. The face that looked at the camera in image 1 now looks to the LEFT edge of the picture and is seen in pure profile. What this view shows, from top to bottom: the round gold crown, as wide as in image 1; the purple fur hat seen from its side, a block about as deep as it is wide in image 1, with the gold hat chain running along its side to ONE round gold button on the hat's flank; the middle of that button is one third of the way down the hat, clearly below the crown band, at the height where the hat chain ends at the hat's edge in image 1, and a smaller gold stud sits under it near the hat's lower edge; below it the bone-white face in profile on the left: one spiral eye, the nose pointing left, and the open mouth as a side profile: the upper jaw above and the lower jaw below, open like a nutcracker towards the left, the gold fangs seen from the side, the orange glow inside the mouth. In the middle of the head's flank is the jaw hinge with ONE coil spring that points straight at the camera, so it is seen end-on as a round gold coil with its round end cap in the middle, the whole no taller than the coil is in image 1, with no larger dark disc or plate behind it; from it hang, in front of the head's flank, one short gold chain with one small gold bell and one small gold jester mask, and from the jaw one dark chain with one dark crescent moon. Above the spring one point of the chequered black and cream jester collar with its gold bell points at the camera and is seen foreshortened. The lever with its raised gold scroll is at the back of the head, so it is on the RIGHT of the picture, seen edge-on as one slim gold bar. The lever is short: its top end is only one third of the way down the hat, level with the hat's side button and far below the crown, exactly as high as the lever's top end is in image 1; it does not reach the top of the hat. The spring, collar point, chain, bell, mask and moon of the far flank are hidden behind the head. There is exactly one head, one face in profile, one crown, one lever. Below the head: the round pole with dark and pale slanted bands, the gold collar, the purple cloth grip with the dark chain wound round it and its two crescent moons, and the round gold bell at the bottom, all round parts as wide as in image 1 and at the same heights. The jester masks keep the plain grinning face of image 1; no playing-card joker, no letters. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side4` (4327 characters):

> Image 1 shows one fantasy weapon from the front: a great maul whose head is a nutcracker's head with a purple fur hat, a gold crown and a wide-open mouth full of gold fangs that glows from inside, with a lever at the back of the head. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera has moved 90 degrees to the right round the vertical long axis and looks exactly at the right-hand flank of the head. The face that looked at the camera in image 1 now looks to the LEFT edge of the picture and is seen in pure profile. What this view shows, from top to bottom: the round gold crown, as wide as in image 1; the purple fur hat seen from its side, a block about as deep as it is wide in image 1, with the gold hat chain running along its side to ONE round gold button on the hat's flank; that button is NOT near the top of the hat: between the crown band and the button there is a stretch of bare purple fur a little taller than the whole crown, so the button's middle is at the height where the hat chain ends at the hat's edge in image 1, and a smaller gold stud sits under it near the hat's lower edge; below it the bone-white face in profile on the left: one spiral eye, the nose pointing left, and the open mouth as a side profile: the upper jaw above and the lower jaw below, open like a nutcracker towards the left, the gold fangs seen from the side, the orange glow inside the mouth. In the middle of the head's flank is the jaw hinge with ONE coil spring that points straight at the camera, so it is seen end-on as a round gold coil with its round end cap in the middle, the whole no taller than the coil is in image 1, with no larger dark disc or plate behind it; from it hang, in front of the head's flank, one short gold chain with one small gold bell and one small gold jester mask, and from the jaw one dark chain with one dark crescent moon. Above the spring one point of the chequered black and cream jester collar with its gold bell points at the camera and is seen foreshortened. The lever with its raised gold scroll is at the back of the head, so it is on the RIGHT of the picture, seen edge-on as one slim gold bar with the rolled scroll end at its top. In image 1 the lever leans over sideways; seen from this side it therefore leans towards the camera and is foreshortened, so it looks SHORTER here than in image 1. Its top end is level with the hat's side button, exactly as high in the picture as the lever's top end is in image 1: between the crown band and the lever's top end there is a gap a little taller than the whole crown. The lever does not reach the upper third of the hat. The spring, collar point, chain, bell, mask and moon of the far flank are hidden behind the head. There is exactly one head, one face in profile, one crown, one lever. Below the head: the round pole with dark and pale slanted bands, the gold collar, the purple cloth grip with the dark chain wound round it and its two crescent moons, and the round gold bell at the bottom, all round parts as wide as in image 1 and at the same heights. The jester masks keep the plain grinning face of image 1; no playing-card joker, no letters. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `edit_t1` (2000 characters):

> Image 1 is the orthographic side view of one fantasy weapon, a 3D game model on a plain grey background: a great maul whose head is a nutcracker's head with a purple fur hat and a gold crown, the face in profile looking left, a gold lever standing at the back on the right. Draw image 1 again exactly as it is: the same framing, the same scale, every part in the same place, the same size, the same shape, the same colours and the same light. Make only these two corrections. Correction 1, the lever: the gold lever on the right behind the hat is too tall. Make it shorter from the top. Slide its rolled scroll top end straight down, so that the very top of the lever is now level with the LOWER edge of the large round gold button on the side of the hat (the button the sloping hat chain ends at). The lever's lower end stays where it is; the lever stays one single slim gold bar with its scroll end at the top, in the same place left to right. Where the upper part of the lever was there is now only the plain grey background. Correction 2, the large round gold button on the side of the hat: move it straight down by half its own height, so that its top edge is where its middle is now. The sloping hat chain still ends at the button. The short chain that hangs down from the button becomes shorter by the same amount. The smaller round gold stud below it stays exactly where it is. Nothing else changes: the crown, the hat, the face, the eye, the fangs, the jaws, the chequered collar points, the spring cap, the bells, the jester mask, the chains, the moon, the pole, the grip and the bell at the bottom stay exactly as in image 1, at the same heights and the same widths. There is exactly one lever. No perspective. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. No sparkles, flares, haze, light rays or particles. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `edit_t1_b` (1884 characters):

> Image 1 is the orthographic side view of one fantasy weapon, a 3D game model on a plain grey background: a great maul whose head is a nutcracker's head with a purple fur hat and a gold crown, the face in profile looking left, a gold lever standing at the back on the right. Draw image 1 again exactly as it is: the same framing, the same scale, every part in the same place, the same size, the same shape, the same colours and the same light. Make only this one correction. The correction: the gold lever on the right behind the hat is too tall. Make it shorter from the top. Slide its rolled top end straight down, so that the very top of the lever is now level with the first link of the short chain that hangs straight down from the large round gold button on the side of the hat, just under that button's lower edge. The lever's lower end stays where it is. The lever keeps the look it has in image 1: it is seen edge-on, one single thin upright gold bar with its rolled end at the top, the same thickness, in the same place left to right. Do not turn it, do not lean it over, do not show its broad face. Where the upper part of the lever was there is now only the plain grey background. Nothing else changes: the crown, the hat, the round button and the stud on the hat with their chains, the face, the eye, the fangs, the jaws, the chequered collar points, the spring cap, the bells, the jester mask, the chains, the moon, the pole, the grip and the bell at the bottom stay exactly as in image 1, at the same heights and the same widths. Nothing is added. There is exactly one lever. No perspective. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. No sparkles, flares, haze, light rays or particles. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By bardic_worker, Friday Dec 4, 2026, 1:00 AM Mountain Time.
Looked at: the side view PNG (2160x3840) at 100 % in 6 overlapping pieces, rows 130 to 3708, each beside the same rows of the approved front (front reduced to 43 %); two places again enlarged (the back of the head, rows 840 to 960, at 400 and 500 %; the pole, rows 2150 to 2450, at 200 and 300 %).

### Marks
- none found beyond what the notes name. The crescent moons hang edge-on in the side view and read as dark bars, not as crescents. No writing, letters, numbers or runes.

### Not named in the notes
- Ragged cut edge at the back of the head, between the cream head and the lever: rows about 880 to 945, cols about 1295 to 1315 (by eye at 400 and 500 %). The grey ground runs into the cream in a ragged tongue with a pale fringe beside it. A patch of exact ground of 1,279 px lies there, rows 856 to 949, cols 1301 to 1339 (MEASURED). Part of it is real air between head and lever; the ragged left edge is not. The notes say nothing bitten was found.
- Pole stripes: at rows about 2225 to 2370 one dark band is about twice as wide as the others, with a fine seam line across it; the cream band between two dark bands is missing there (by eye at 200 and 300 %). The front's stripes are even.
- Jester mask and crescent chain (rows about 1510 to 1990): in the side view the chain with the crescent hangs from under the mask's chin, in one line. In the front the mask and the crescent chain hang from two different places (mask under the spring's outer end, chain nearer the head) (by eye).
- 42 loose slivers of 1 to 6 px off the main piece along the outline (MEASURED). Not seen by eye.
- Other patches of exact ground shut inside (MEASURED, 5 of 40 px and up, rows 1323 to 1515, cols 1292 to 1374): gaps between the hanging chain, the bells and the purple back; they look like real air (by eye).

### Notes that are wrong
- "Cut-out: nothing bitten or shut found": see the ragged edge above.

### Do-not-mirror list
- complete

Verdict: notes need the lines above

## What the lead did with it

Written by the lead, December 4, 2026, 1:32 AM Mountain Time.

- The ragged cut edge at the back of the head was a bite of the cut-out, not the picture model's gap: the take shows the cream head whole there with a clean edge. It was put back from the take's own pixels at 1:21 AM (trickster_a_worker, `fill.py`, box cols 1286 to 1312, rows 874 to 948: 1,192 px put back, 139 px left because the take shows ground, 0 px changed outside; nothing painted). The wedge of real air between head and lever stays open. The lead looked at before and after at 5 times size. The gate is the same line for line as before the fill.
- The wide pole band with a seam (rows about 2225 to 2370) and the crescent chain hanging from the mask's chin stay, named: stripes and hanging places come from the front.

<!-- second look: end -->
