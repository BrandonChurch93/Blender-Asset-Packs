# TR251 Harvest moon sabre - side and back views - notes

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 12:27 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - TR251 Harvest moon sabre side view - 2160x3840.png` (take `side_t5m`)
- `Fantasy RPG Weapon Pack 2 - TR251 Harvest moon sabre front, side and back views - 3670x2076.jpg`
- No back picture: the back column of the sheet is the approved front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/wap2/references/approved/Fantasy RPG Weapon Pack 2 - TR251 Harvest moon sabre final picture - 2160x3840.png`
- Takes: `TR251/takes/`. Placed pictures, masks, records: `TR251/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`). 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/TR251.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| side_t3 | TR251_side_t3.png | 1.3972 | 152-3685 | 725-1786 |
| side_t5 | TR251_side_t5.png | 1.4027 | 152-3685 | 726-1736 |
| side_t5m | TR251_side_t5.png | 1.4027 | 152-3685 | 726-1736 |

Hand mends of `side_t5m` (MEASURED; done after placing, the take itself is unchanged):
- box cols 1475-1743, rows 808-1055 set to ground 110,110,112: 28332 px off the ground colour (27310 of them more than 12 levels off), not joined to the weapon. floating star-shaped glow right of the weapon, the big star drawn a second time out of place

## Takes

MEASURED: 5 picture calls, 5 pictures, none failed. The cap of 5 was reached.

| take | prompt key | kept | why |
|---|---|---|---|
| side_t1 | `side` | no | a thin side column with the face seen head-on, but the three hanging stars are drawn a second time floating in the air right of the weapon |
| side_t2 | `side2` | no | not a side view: the front view again with a second, head-on face set into it |
| side_t3 | `side3` | no | thin side column; the big star floats alone, sharp, right of the weapon (cols 1480-1786, rows about 740-1140 when placed); only two small star shapes on the middle line |
| side_t4 | `side4` | no | thin side column, but all three stars float right of the weapon again, and a fourth star sits on the brow |
| side_t5 | `side5` | yes, as `side_t5m` | thin side column, the big star on the middle line in front of the brow at the front's height; one blurred star-shaped glow floated right of the weapon. Kept because the cap was reached and this is the take that puts the stars where the reading says they are. `side_t5m` is the same take with the floating glow set to ground by hand with `tools/mend.py`, as the lead asked. |

Hand mend (MEASURED, from the record of `tools/mend.py` in `work/side_t5m.json`): the glow was one detached blob of the cut-out, cols 1483-1736, rows 816-1046, 24,144 px, about 190 px of air between it and the weapon. The box cols 1475-1743, rows 808-1055 was set to the ground colour 110,110,112: 28,332 px off the ground colour, 27,310 of them more than 12 levels off. The tool checked that the box holds no pixel of the weapon. No part of the weapon was painted.

All with the reduced front picture as the only reference image. Side taken: camera 90 degrees to the right, looking at the moon's nose. The left side was not tried (no calls left).

## Numbers

Weapon length 3533 px (rows 152 to 3684 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| blade top | end, set by placing | 152 | 151 | -0.03 | - | - | ok |
| big hanging star, widest points | by eye, good to about 15 px | 935 | 940 | +0.14 | - | - | ok |
| eyes, middle | by eye, good to about 15 px | 1150 | 1155 | +0.14 | - | - | ok |
| nose tip | by eye, good to about 15 px | 1455 | 1450 | -0.14 | - | - | ok |
| line between upper and lower front teeth | by eye, good to about 15 px | 1700 | 1715 | +0.42 | - | - | ok |
| collar under the guard widest | from the outline | 2550 | 2550 | +0.00 | 210 / 211 | +0.5 % | ok |
| lower collar widest | from the outline | 3323 | 3327 | +0.11 | 209 / 208 | -0.5 % | ok |
| pommel ring widest | from the outline | 3363 | 3368 | +0.14 | 250 / 249 | -0.4 % | ok |
| pommel neck narrowest | from the outline | 3388 | 3396 | +0.23 | 224 / 224 | +0.0 % | ok |
| pommel arms and bells widest | from the outline | 3421 | 3430 | +0.25 | 637 / 634 | - | ok |
| pommel bottom | end, set by placing | 3684 | 3686 | +0.06 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **PASS**. Largest offset +0.42 % (line between upper and lower front teeth). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - TR251 Harvest moon sabre side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 36067 px not exactly the ground colour, reaching 6.4 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

All MEASURED on side_t5m with profile.py (as changed at 12:23 AM: both pictures measured on their own pixels); whether they are true is STATED.

- Crescent blade, upper part: 146 px across at row 300, 186 px at row 500, 214 px at row 700. The front cannot check this. STATED: the picture model drew the upper part as a gold slab with a small steel point on top (rows 152 to about 330); the polished steel rim and the dark band with the star holes do not show at all. Treat the blade's thickness as UNKNOWN; a sabre blade this thick is not believable as steel, only as the gold inner edge of the moon.
- Face: 436 px across at row 1200, widest 500 px at row 1316, 393 px at row 1500, 341 px at row 1700. In the front the face reaches about 600 px from brow to nose tip. STATED: the model drew a whole head-on face with two eyes, which means the same half face on both sides of the plate. Believable as a reading, but made up.
- Lower horn: 288 px at row 1900, 246 px at row 2100, 212 px at row 2300 (gold wedge ending about row 2250, then a grey steel stub down to the guard, rows about 2290-2520). Made up.
- Guard: 336 px in the front, 237 px in the side (row 2520). STATED: a flat guard seen from its narrow side would be thinner than 237 px; the model's guess.
- Collar under the guard 210 / 211 px, lower collar 209 / 208 px, pommel ring 250 / 249 px, pommel neck 224 / 224 px (front / side): round, believable.
- Grip: widest rows 182 px in the front, 183 px in the side; the wide and narrow rows are shifted against the front, as they must be for a twist seen a quarter turn round. Believable. (The narrow rows cannot be read by the script: the dark bands come within 12 levels of the ground grey in places.)
- Pommel arms with bells: 637 px across in the front, 634 px in the side. STATED: the side take shows two arms left and right again with a slotted bell in the middle, which reads the pommel as four arms with four bells. The front shows two bells and a middle knob without a slot. Whether there are two, three or four arms is UNKNOWN.

## Faults

- The take had a blurred, star-shaped orange glow floating in the air right of the weapon: cols 1483-1736, rows 816-1046 (MEASURED from the cut-out, 254 x 231 px). It was not a part: the big star of the front drawn again, out of place and out of focus. The prompt wording was changed four times to remove it; it came back in some form in four of five takes. It was cut by hand out of the out picture (28,332 px, see Takes); it is still in the take file `TR251/takes/TR251_side_t5.png` and in `work/side_t5.png`.
- Stars and chains: the front has three chains and three stars (two small, one big). The side view shows one chain, one small double-pointed star shape (rows about 600-790) and the big star (widest at row 940, front 935). STATED: seen from this side the three chains hang one behind the other, so one chain is right, and the double shape may be the two small stars one behind the other; it does not show that clearly.
- The big star lies right against the brow and overlaps it. How far in front of the face the stars hang cannot be read.
- Blade: the steel rim, the dark band and the 15 star holes of the front are not in the side view (they would face away or be seen edge-on). The steel point on top and the steel stub above the guard are the model's own.
- Pommel: the middle knob has two slots in the side view and none in the front; the two outer bells have slots in the front and none in the side view. Take the bells from the front.
- Guard: the two round studs and the leaf ornament of the front are not in the side view.
- The cut-out: no bite and no shut window seen at full size. Ground farther than 8 px from the outline is exact (MEASURED by sheet.py: 0 pixels off).
- Flares, haze, sparkles on the weapon itself: none seen at full size besides the floating glow that was taken out. The eyes, the teeth and the big star glow as in the front.
- Real writing, real runes, real emblems: none seen at full size in the side view. (The leaf ornament on the guard is in the approved front only; the front's own notes do not read it as an emblem.)

## Do not mirror

The back column of the sheet is the approved front flipped by script. It is right for the outline only. Do not take these from it:

- The grip's twist: the dark and gold bands slant the same way seen from the front, the side and behind. The flipped picture shows them slanting the wrong way.
- The scrollwork on the dark band and the leaf ornament and two studs on the guard: flipped marks are different marks. Whether the back carries the same ornament is UNKNOWN; if it does, build it as the front's ornament seen on the back face, not as the flipped picture.
- The stud at the left of the guard with the unclear raised pattern (front notes, point 6): do not copy its flipped pattern.
- The face: the front shows one half face on the front of the plate. Whether the back has the same half face is UNKNOWN (the side take says yes, but that is the model's guess). Brandon has not ruled on it.
- The three chains and stars: their places in the flipped picture are right (they hang under the same horn); the way each chain link is turned is not.
- The pommel bells' slots.
- The 15 star holes go through the blade, so their places in the flipped picture are right.

## What the side view cannot tell

- Thickness of flat parts (blades, wings, plates): the picture model's guess, not a measure.
- Depth of gems and of anything set into a face: made up.
- All engraving and marks in the side view: invented; take engraving from the front only.
- The blade's thickness and the cutting edge's section (how the polished rim thins to the edge): UNKNOWN. The camera looks at the moon's inner, gold edge; the cutting rim is on the far side and is hidden. The opposite side (camera on the left, looking at the cutting rim) was not tried: no calls left.
- How deep the face stands out from the plate, and whether it is on both sides: UNKNOWN.
- Where the stars hang in depth, and how many arms the pommel has: UNKNOWN.

## Verdict

Usable with named cautions. Good for: the heights of the parts (largest offset 0.42 % of the length, read by eye; 0.25 % from the outline), the round parts of the collars and pommel (within 0.5 % of the front's width), and the idea that the whole head is one thin upright column on the grip's axis. Cautions: a floating glow was set to ground by hand (box cols 1475-1743, rows 808-1055); take no thickness of the blade or the face from it; the head-on face, the steel point on top, the steel stub above the guard and the slotted middle bell are made up. If a clean picture is wanted, it needs more calls than the cap allows.

## Cost

MEASURED: 5 picture calls (the cap), none failed. Minutes from the first command (12:12 AM Mountain Time, December 4, 2026) to the first report: about 10 (report sent about 12:22 AM). The re-measure with the changed tools and the hand mend were done after that, about 12:24 to 12:26 AM, with no new call.

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (2227 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The crescent moon blade with its gold face, its dark band of star holes and its scrollwork is one flat plate lying in the plane of image 1, so from the side the whole blade is one thin, straight, vertical edge on the long axis, as high as in image 1; the crescent's curve and the face's profile are not seen, the nose points straight at the camera and the face is only a low relief on the plate's narrow sides. The three chains with their three hanging stars hang straight down in front of the upper part of that edge. The twisted grip, the collars and the pommel's middle knob are round and as wide as in image 1; the pommel's two curled arms with their bells lie in the blade's plane and are seen end-on, one behind the other. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side_left` (2225 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the left around the weapon's vertical long axis and now looks at the weapon exactly from its left-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The crescent moon blade with its gold face, its dark band of star holes and its scrollwork is one flat plate lying in the plane of image 1, so from the side the whole blade is one thin, straight, vertical edge on the long axis, as high as in image 1; the crescent's curve and the face's profile are not seen, the nose points straight at the camera and the face is only a low relief on the plate's narrow sides. The three chains with their three hanging stars hang straight down in front of the upper part of that edge. The twisted grip, the collars and the pommel's middle knob are round and as wide as in image 1; the pommel's two curled arms with their bells lie in the blade's plane and are seen end-on, one behind the other. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side2` (2719 characters):

> Image 1 shows one fantasy weapon from the front: a sabre whose blade is a crescent moon with a grinning gold face. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera stands exactly in front of the moon's nose, 90 degrees round the vertical long axis from where image 1 was taken, and looks straight at the face. What this view shows: the weapon is a slim, upright, left-right symmetrical column. In the middle, from top to bottom: the crescent blade seen exactly edge-on, one thin, straight, vertical plate as high as in image 1, with its two horns pointing straight at the camera; in the middle of its height the gold face seen from the front, narrow, with the nose in the middle, one glowing eye on each side and the lit grin of rounded teeth below; the dark band with the star holes and the polished steel rim lie behind the face, so only their thin edge shows above and below it; then the small guard, the gold collar, the twisted black and gold grip, the lower collar, and the pommel with its curled arms, its bells and its middle knob. The three chains hang from the upper horn, which points at the camera, so the three hanging stars (two small, one big) hang on the middle line in front of the blade's edge above the face, one in front of the other, at the same heights as in image 1. There are exactly three hanging stars, and all three hang on their chains on the middle line; no star and no other part floats in the air beside the weapon. The crescent's curve is not seen from here: do not show the moon's round outline. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side3` (2672 characters):

> Image 1 shows one fantasy weapon from the front: a sabre whose blade is a crescent moon with a grinning gold face. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side, straight at the moon's nose: a true 90 degree side elevation. Parts that are flat in image 1 are now seen edge-on and are thin. The crescent moon blade with its gold face is one flat plate lying in the plane of image 1, so from this side the whole blade is one thin, straight, vertical edge on the long axis, as high as in image 1, and the whole weapon is one slim upright column, nowhere wider than the pommel. The crescent's round outline, its dark band of star holes and the face's profile are NOT seen from here and must not be drawn; the nose points straight at the camera, with one glowing eye on each side of it and the lit grin of rounded teeth below. The three chains hang from the blade's upper tip, which points at the camera, so the three hanging stars (two small, one big) hang on the middle line, in front of the thin edge above the face, one in front of the other. There are exactly three hanging stars, each on its chain, all three on the middle line. To the left and to the right of the slim column there is only empty grey ground: no star, no chain and no other part floats beside the weapon. The twisted grip, the collars and the pommel are as wide as in image 1. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side4` (2860 characters):

> Image 1 shows one fantasy weapon from the front: a sabre whose blade is a crescent moon with a grinning gold face. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side, straight at the moon's nose: a true 90 degree side elevation. Parts that are flat in image 1 are now seen edge-on and are thin. The crescent moon blade with its gold face is one flat plate lying in the plane of image 1, so from this side the whole blade is one thin, straight, vertical edge on the long axis, as high as in image 1, and the whole weapon is one slim upright column, nowhere wider than the pommel. The crescent's round outline, its dark band of star holes and the face's profile are NOT seen from here and must not be drawn; the nose points straight at the camera, with one glowing eye on each side of it and the lit grin of rounded teeth below. The three chains hang from the blade's upper tip. In image 1 they hang to the right of the face; that is the side the camera now stands on, so in this view the three hanging stars (two small, one big) hang on the middle line, in front of the thin edge above the face, one in front of the other, the big star lowest. The upper right of the picture, where the stars are in image 1, is empty grey ground in this view. There are exactly three hanging stars in the whole picture, each on its chain, all three on the middle line. To the left and to the right of the slim column there is only empty grey ground: nothing floats beside the weapon. The twisted grip, the collars and the pommel are as wide as in image 1. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side5` (2552 characters):

> Image 1 shows one fantasy weapon from the front: a sabre whose blade is a crescent moon with a grinning gold face. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side, straight at the moon's nose: a true 90 degree side elevation. Parts that are flat in image 1 are now seen edge-on and are thin. The crescent moon blade with its gold face is one flat plate lying in the plane of image 1, so from this side the whole blade is one thin, straight, vertical edge on the long axis, as high as in image 1. The whole weapon is one single connected object: one slim upright column, nowhere wider than the pommel, with every part touching it. On the middle line, from top to bottom: the blade's pointed upper tip; one short gold chain hanging down from it in front of the thin edge, carrying two small gold stars and, lowest, one big eight-pointed gold star that rests in front of the brow; the gold face seen from the front, narrow, the nose in the middle, one glowing eye on each side of it, the lit grin of rounded teeth below; the thin edge of the blade running down to the guard; the gold collar; the twisted black and gold grip; the lower collar; the pommel with its curled arms, its bells and its middle knob, as wide as in image 1. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By bardic_worker, Friday Dec 4, 2026, 12:58 AM Mountain Time.
Looked at: the side view PNG (2160x3840) in 4 overlapping pieces, rows 131 to 3840, each beside the same rows of the approved front (pieces cut at 100 %, shown to me at 80 to 86 %; front reduced to 46 %); grip (rows 2560 to 3160), guard and small star again, front and side both at a true 100 %.

### Marks
- Side view, small star shape on the chain, rows about 630 to 680, cols about 1040 to 1090 (by eye): a lens shape across the middle of a diamond. It can read as an eye in a diamond; I am not sure. The front's small stars have no such shape.
- Approved front only, guard, rows about 2380 to 2500: a pointed leaf between two curls. It is close to a fleur-de-lis (by eye, not sure). Not in the side view. The notes name it as a leaf ornament and say it is not read as an emblem.
- No writing, letters, numbers or runes found.

### Not named in the notes
- 30 loose slivers of 1 to 16 px lie off the main piece along the outline, the largest 16 px at rows 2622 to 2638, col 953 (MEASURED, pixels more than 12 levels off the ground). Not seen by eye at 100 %.
- No hole, bite or hard cut edge seen. No patch of exact ground shut inside the weapon (MEASURED, 40 px and up: 0).

### Notes that are wrong
- none found (stars, chain, face, steel point, steel stub, slotted middle bell, guard studs are as the notes say; the grip's stitched seams are in the front too).

### Do-not-mirror list
- complete

Verdict: notes need the lines above (the eye-like shape in the small star; the loose slivers)

## What the lead did with it

Written by the lead, December 4, 2026, 1:13 AM Mountain Time. 

- NAMED, side view only, not sure: the small star on the chain (rows about 630 to 680, cols about 1040 to 1090, about 50 px) is drawn as a diamond with a lens shape across its middle. The lead looked at 4x: it can read as an eye in a diamond or triangle. Do not copy it: the front's small stars are plain faceted stars with no such shape.
- NAMED, approved front, not sure: the pointed leaf between two curls on the guard (rows about 2380 to 2500) is close to a fleur-de-lis; the notes above name it as leaf ornament.
- The 30 slivers are faint pixels along the outline that the 12-level rule counts apart from the main piece; not seen by eye; left.

<!-- second look: end -->
