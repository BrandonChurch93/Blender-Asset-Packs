# TR287 Carousel charger war axe - side and back views - notes

Stage 1, step 11: side view as a build aid, and the back as the front mirrored by script. Written Friday Dec 4, 2026, 12:29 AM Mountain Time.
A build aid, not a final picture. Nothing published, committed or pushed.

Labels: MEASURED = read from the files by a script or at full size; STATED = my reading or reasoning; UNKNOWN = not found out.

## Files

- `Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe side view - 2160x3840.png` (take `side_t4`)
- `Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe front, side and back views - 3670x2076.jpg`
- No back picture: the back column of the sheet is the approved front flipped left to right by script.
- Front the side view is placed on: `/home/user/workspace/wap2/references/approved/Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe final picture - 2160x3840.png`
- Takes: `TR287/takes/`. Placed pictures, masks, records: `TR287/work/`.

## Method

1. Reference image: the approved front reduced to 1152x2048 JPG (`make_refs.py`). 2. One call per take: nano_banana_pro, aspect 9:16, that one reference, prompt unchanged from `prompts/TR287.json`. 3. `place.py`: cut-out with the pack's matte tool, one scale factor so the take's two ends land on the front's two ends, set on the front's axis, ground 110,110,112. 4. `landmarks.py`: landmark rows from the outline, front against side. 5. `sheet.py`: out PNG, ground check, sheet.

Placed takes (MEASURED):

| placed take | from | scale | weapon rows | across |
|---|---|---|---|---|
| back_t1 | TR287_back_t1.png | 1.3972 | 149-3684 | 153-2007 |
| back_t2 | TR287_back_t2.png | 1.3978 | 149-3684 | 153-2007 |
| back_t3 | TR287_back_t3.png | 1.3978 | 149-3684 | 151-2004 |
| edge_t1 | TR287_edge_t1.png | 1.3978 | 149-3684 | 196-2009 |
| side_t2 | TR287_side_t2.png | 1.3978 | 149-3684 | 756-1565 |
| side_t4 | TR287_side_t4.png | 1.3983 | 149-3684 | 753-1567 |

## Takes

| take | prompt key | kept | why |
|---|---|---|---|
| side_t1 | `side` | no | not a side view: the front view again with a second horse head set into it |
| side_t2 | `side2` | no | a usable side view, but the engraving on the chest reads as a plain fleur-de-lis |
| side_t3 | `side2` | no | two horse heads |
| side_t4 | `side3` | yes | one head seen from its front, slim column; chest engraving reads as a jester face rather than a fleur-de-lis |
| edge_t1 | `edge` | no, extra test | a view from the blade's side to read the blade's thickness: came back as a ghosted mix of the front view and an edge-on view; not usable |
| back_t1, back_t2, back_t3 | `back`, `back`, `back2` | no | pilot back takes, dropped by decision: each is the front drawn again and flipped (overlap with the mirrored front 0.96 to 0.97, MEASURED in the pilot); grip and pole bands wrong-handed. Not out files. |

Back views by the picture model are dropped for the whole pack; the back column of the sheet is the approved front mirrored by script.

Landmarks corrected against the pilot (STATED why, MEASURED rows in Numbers):
- "collar under the ball": the pilot's window (rows 345 to 400) was below the collar, on the top of the twisted pole where a ribbon joins the run; its numbers (296 / 214) were not the collar. The collar is at rows 296 to 328.
- "neck ring 3": the pilot's window ran into the jester collar below, which is wider, so the window's edge was returned, not a ring. In the side view ring 3 has no clear widest row. Replaced by the groove between rings 2 and 3, which is clear in both pictures.
- "neck ring 1" and "grip narrowest" taken out: ring 1 is covered by bells in the side view (665 / 758, not the same thing measured); the grip's waist is flat (within 2 px of its least width from row 2916 to 3062 in the front and 2894 to 3035 in the side view), so it has no row to compare. Its width agrees: 146 / 146.
- Mouth: the pilot's by-eye rows (front 1400, side 1380) were not the same point. Read again at four times size on one fixed point, the lower edge of the upper front teeth: front 1385, side 1380. Eyes read again: 1228 / 1230.

## Numbers

Weapon length 3535 px (rows 150 to 3684 in the front). MEASURED. The take is scaled so that its two ends land on the two ends of the front, so top and bottom are within a few px by placing. Front and take are measured the same way: the pixels of the picture itself more than 12 levels off the ground.

| landmark | found | front row | side row | off, % of length | width front / side, px | round part: width off | gate |
|---|---|---|---|---|---|---|---|
| top ball top | end, set by placing | 150 | 147 | -0.08 | - | - | ok |
| top ball widest | from the outline | 224 | 220 | -0.11 | 147 / 147 | +0.0 % | ok |
| neck between ball and collar narrowest | from the outline | 282 | 284 | +0.06 | 98 / 96 | -2.0 % | ok |
| collar under the ball widest | from the outline | 314 | 310 | -0.11 | 125 / 121 | -3.2 % | ok |
| eyes, middle of the glow | by eye, good to about 15 px | 1228 | 1230 | +0.06 | - | - | ok |
| upper front teeth, lower edge | by eye, good to about 15 px | 1385 | 1380 | -0.14 | - | - | ok |
| neck ring 2 widest | from the outline | 2152 | 2150 | -0.06 | 632 / 633 | +0.2 % | ok |
| groove between neck rings 2 and 3 narrowest | from the outline | 2194 | 2194 | +0.00 | 588 / 584 | -0.7 % | ok |
| grip top collar widest | from the outline | 2664 | 2658 | -0.17 | 185 / 184 | -0.5 % | ok |
| neck above the end bell narrowest | from the outline | 3460 | 3462 | +0.06 | 50 / 52 | +4.0 % | ok |
| end bell widest | from the outline | 3570 | 3574 | +0.11 | 234 / 230 | -1.7 % | ok |
| end bell bottom | end, set by placing | 3684 | 3686 | +0.06 | - | - | ok |

Gate (every landmark within 0.5 % of the length, round parts within 5 % of the front's width): **PASS**. Largest offset -0.17 % (grip top collar widest). MEASURED.

Canvas and ground (MEASURED): Fantasy RPG Weapon Pack 2 - TR287 Carousel charger war axe side view - 2160x3840.png, 2160x3840, RGB. Farther than 8 px from the weapon's outline 0 pixels are off 110,110,112 (the ground is exact there). Next to the outline there is a soft blended edge: 60424 px not exactly the ground colour, reaching 7.4 px outside the half-way outline. The take is enlarged by the scale factor above, so the picture is softer than the front.

## Thickness (side view)

MEASURED from `profile.py` (px in the 2160x3840 picture), front width / side width:

- Axe blade: **not shown at all.** STATED: from the right-hand side the blade points away from the camera and sits behind the head and the collar, which are wider than a plate is thick, so a true view hides it too. Blade thickness is UNKNOWN from this view.
- Horse head: in the side view (seen from its front) 445, 459, 521 px wide at rows 1300, 1360, 1450; chest with mane and bells 696 px at row 1780. STATED: believable against the round neck rings just below (632 px); the head's exact width is the model's guess, the front cannot check it.
- Twisted gold pole, rows 480, 520, 560, 600: 88, 86, 89, 87 / 88, 85, 85, 87. At its top, row 332: 91 / 86. The outline of a twist changes with the turn, so it is not gated as a round part.
- Top ball 147 / 147; neck under it 98 / 96; collar under the ball 125 / 121; neck ring 2 632 / 633; groove between rings 2 and 3 588 / 584; pole at row 2560 122 / 119; grip top collar 185 / 184; grip waist 146 / 146; neck above the end bell 50 / 52; end bell 234 / 230. Round parts: believable, build to the front's widths.
- Ribbons: drawn as a left-right pair, 459 to 546 px across at rows 480 to 600 against 582 to 689 in the front. STATED: made up; the front does not fix where the ribbons go in depth.

## Faults

- A small dark spike right of the forelock, about rows 950 to 1000, off the axis. Made up; it is not the blade (the blade lies in the axis plane). Do not build it.
- Engraving on the chest front is invented: a jester face under a three-point cap, with small stars. The cap's shape is close to a **fleur-de-lis**, a real heraldic emblem (in side_t2 it is a plain fleur-de-lis; the wording "no fleur-de-lis" made it less so, not gone). The front's own notes already name a jester face near the neck base as close to a theatre comedy mask. Take engraving from the front only.
- The reins hang as two strings of bells down the chest front; in the front they run along the neck's side. The forelock is drawn as a gold crest. Both are the model's reading.
- The end bell's slot faces the camera in the side view as it does in the front; both cannot be true. Take it from the front.
- The collar under the top ball: its upper ring is rough (beaded) in the front and smoother in the side view (by eye at full size). Take it from the front.
- Cut-out: nothing bitten or shut found at full size in the side view. Soft edge as in Numbers.
- Real writing or runes: none seen at full size.

## Do not mirror

The back column of the sheet is the approved front flipped by script. It is right for the outline only. Do not take these from it:

- The purple and black bands on the grip and the bands on the pole: a spiral keeps its hand when seen from behind; the flipped picture shows it wrong-handed.
- The twisted gold pole: same; the twist keeps its hand.
- The ribbons: where they pass in front of and behind the pole is swapped in a flipped picture.
- All engraving and marks: the jester faces and caps, the stars, and the mark the front's notes read as "Z" or "7". A flipped mark is a different mark. Whether any of them is repeated on the far side: UNKNOWN.
- The horse's head: its far cheek, bridle, rosette, reins and bells are not known from any picture: UNKNOWN, a design choice. Copying the near side is a choice, not a finding.
- The axe blade's far face (its inlay, its bevel): not known from any picture: UNKNOWN.
- The end bell's slot: one-sided. The flipped picture shows it on the back too.
- The order of the mane's locks over the neck.

## What the side view cannot tell

- Thickness of flat parts (blades, wings, plates): the picture model's guess, not a measure. Here the blade is not shown at all.
- Depth of gems and of anything set into a face: made up.
- All engraving and marks in the side view: invented; take engraving from the front only.
- The axe blade is hidden behind the head in this view: its thickness is UNKNOWN. The opposite side (90 degrees left) was not tried. STATED: the head would hide the blade from there in the same way. One take from the blade's side (edge_t1) was tried in the pilot and failed.
- Where the ribbons lie in depth.
- The head's width (the front shows the head from its side only).

## Verdict

Usable with named cautions: for the head seen from its front, the heights of all parts and the round parts (largest offset 0.17 % of the length, largest round-width offset +4.0 %, which is 2 px on the 50 px neck above the end bell). It gives nothing on the blade's thickness; do not build the spike; take no engraving from it.

## Cost

Picture calls (MEASURED): 8 in the pilot (4 side, 3 back, 1 from the blade's side), 8 pictures; 0 new calls for this redo. Redo in the new format: 12:26 to 12:29 AM Mountain Time, Dec 4 (from the clock).

## Prompts on file (sent unchanged; the Takes table says which take used which)

Prompt `side` (2154 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic SIDE VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 90 degrees to the right around the weapon's vertical long axis and now looks at the weapon exactly from its right-hand side. No perspective, no tilt, no three-quarter angle: a true 90 degree side elevation. The long axis stays vertical in the middle of the picture, the top stays up. The whole weapon is in frame at the same scale as image 1: its top end is at the same height in the picture as in image 1, its bottom end is at the same height as in image 1, and every part sits at the same height as in image 1. Parts that are flat in image 1 are now seen edge-on and are thin; parts that are round keep exactly the width they have in image 1. The axe blade is a flat plate, so from this side it is seen edge-on as one thin vertical edge, mostly hidden behind the horse. The carousel horse's head, which looks to the right in image 1, now looks straight at the camera: its muzzle, both nostrils, both eyes and both ears are seen from the front, with the mane falling behind it and the bridle and reins with their small bells on both sides. The twisted gold pole with its ball on top, the gold collar rings, the striped grip and the bell at the bottom are round and as wide as in image 1. The ring of purple jester points with bells goes all the way round. The two ribbons still stream from the pole. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `back` (1778 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic BACK VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 180 degrees around the weapon's vertical long axis and now looks at the weapon exactly from behind. No perspective, no tilt. The outline of the weapon is the exact left-right mirror image of its outline in image 1, at the same scale and the same height in the picture: what is on the left in image 1 is on the right now. The long axis stays vertical, the top stays up, every part sits at the same height as in image 1. The back carries the same design as the front, seen from behind; do not invent new ornament for the back. The axe blade is now on the right and the horse's head looks to the left; the horse's far side has the same bridle, reins, small bells, mane and engraving as its near side. The blade's back face has the same gold inlay of stars as its front face. The twisted pole, the ribbons, the collar rings, the ring of purple jester points with bells, the striped grip and the bell at the bottom are all there. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `back_m` (1645 characters):

> Image 1 is the front view of one fantasy weapon, already flipped left to right: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic BACK VIEW of this weapon for a 3D modeller's turnaround sheet: the weapon seen exactly from behind. Seen from behind, the weapon has exactly the outline, the scale and the place in the picture that it has in image 1: keep that outline edge for edge, and show inside it the weapon's back face instead of its front face. No perspective, no tilt. The back carries the same design as the front, seen from behind; do not invent new ornament for the back. The axe blade is now on the right and the horse's head looks to the left; the horse's far side has the same bridle, reins, small bells, mane and engraving as its near side. The blade's back face has the same gold inlay of stars as its front face. The twisted pole, the ribbons, the collar rings, the ring of purple jester points with bells, the striped grip and the bell at the bottom are all there. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side2` (2552 characters):

> Image 1 shows one fantasy weapon from the front: a war axe whose head is a carousel horse's head. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera stands exactly in front of the horse's nose, 90 degrees round the vertical long axis from where image 1 was taken, and looks straight at the horse's face. What this view shows: the weapon is a slim, upright, left-right symmetrical column. In the middle, from top to bottom: the gold ball, the twisted gold pole, the horse's head seen exactly from the front (the open mouth with teeth and tongue and both nostrils in the middle, the two glowing eyes left and right, the two ears and the forelock on top, the mane falling down behind on both sides, the purple bridle with gold studs on both cheeks, the reins with small gold bells hanging down both sides), then the three gold collar rings, the ring of purple jester points with bells seen all round, the red and black pole, the purple and black striped grip, and the round gold bell at the bottom. The axe blade is a flat plate; from this side it points straight away from the camera, behind the horse, so it is NOT seen as a fan shape: at most its thin dark steel edge shows as a narrow vertical strip straight behind the pole. Do not show the fan-shaped face of the blade with its gold stars. There is exactly one horse head. The two ribbons stream from the pole. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `side3` (2712 characters):

> Image 1 shows one fantasy weapon from the front: a war axe whose head is a carousel horse's head. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera stands exactly in front of the horse's nose, 90 degrees round the vertical long axis from where image 1 was taken, and looks straight at the horse's face. What this view shows: the weapon is a slim, upright, left-right symmetrical column. In the middle, from top to bottom: the gold ball, the twisted gold pole, the horse's head seen exactly from the front (the open mouth with teeth and tongue and both nostrils in the middle, the two glowing eyes left and right, the two ears and the forelock on top, the mane falling down behind on both sides, the purple bridle with gold studs on both cheeks, the reins with small gold bells hanging down both sides), then the three gold collar rings, the ring of purple jester points with bells seen all round, the red and black pole, the purple and black striped grip, and the round gold bell at the bottom. The axe blade is a flat plate; from this side it points straight away from the camera, behind the horse, so it is NOT seen as a fan shape: at most its thin dark steel edge shows as a narrow vertical strip straight behind the pole. Do not show the fan-shaped face of the blade with its gold stars. The engraving on the horse's chest and neck is the same small stars, curls and jester caps as in image 1; no fleur-de-lis, no coat of arms, no heraldic emblem. There is exactly one horse head. The two ribbons stream from the pole. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `back2` (2034 characters):

> Image 1 is the front view of one fantasy weapon: a 3D game model on a plain grey background, drawn without perspective. Make the orthographic BACK VIEW of this same weapon for a 3D modeller's turnaround sheet: the camera has moved 180 degrees around the weapon's vertical long axis and now looks at the weapon exactly from behind. No perspective, no tilt. The outline of the weapon is the exact left-right mirror image of its outline in image 1, at the same scale and the same height in the picture: what is on the left in image 1 is on the right now. The long axis stays vertical, the top stays up, every part sits at the same height as in image 1. The back carries the same design as the front, seen from behind; do not invent new ornament for the back. The axe blade is now on the right and the horse's head looks to the left; the horse's far side has the same bridle, reins, small bells, mane and engraving as its near side. The blade's back face has the same gold inlay of stars as its front face. The twisted pole, the ribbons, the collar rings, the ring of purple jester points with bells, the striped grip and the bell at the bottom are all there. Spiral parts wind the same way as in image 1, because a screw thread looks the same from every side: the purple and black bands on the grip, the red and black bands on the pole and the twist of the gold pole slant the same way as in image 1, not mirrored. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

Prompt `edge` (2485 characters):

> Image 1 shows one fantasy weapon from the front: a war axe whose head is a carousel horse's head. It is a 3D game model on a plain grey background, drawn without perspective. Use image 1 only to learn the weapon's design, materials, colours, sizes and heights. Draw a NEW picture of the same weapon: its orthographic SIDE VIEW for a 3D modeller's turnaround sheet. The camera stands on the blade's side, 90 degrees round the vertical long axis from where image 1 was taken, and looks straight at the cutting edge of the axe blade; the horse faces away from the camera. What this view shows: the weapon is a slim, upright, left-right symmetrical column. The axe blade is a flat plate that points straight at the camera, so it is seen exactly edge-on: one narrow vertical strip of dark steel in the middle of the picture, as tall as the blade is in image 1, a few times thinner than the pole is wide, with its sharp edge as a bright line down the middle and the two gold rims left and right of it. Do not show the fan-shaped face of the blade with its gold stars. Behind the blade, left and right of it, the back of the horse's head and neck: the gold and purple mane and the two ears; the horse's face is not seen. Above: the gold ball and the twisted gold pole with the two ribbons. Below: the three gold collar rings, the ring of purple jester points with bells seen all round, the red and black pole, the purple and black striped grip, and the round gold bell at the bottom. There is exactly one horse head and one blade. No perspective, no tilt, no three-quarter angle. The long axis is vertical in the middle of the picture. The whole weapon is in frame at the same scale as image 1: its top end at the same height in the picture as in image 1, its bottom end at the same height, each part at the same height as in image 1; round parts as wide as in image 1. Same design, same parts, same count of parts, same materials, same colours and the same soft studio light as image 1; nothing added, nothing left out, nothing restyled. A finished 3D game model in a high-end real-time engine render, pin-sharp; not a drawing, no ink outlines. Background: one plain, flat, even mid-grey exactly like image 1, no gradient, no floor, no shadow. Effects are switched off: no sparkles, flares, haze, light rays or particles; only the parts that glow in image 1 glow. No text, letters, numbers, logos, labels, arrows, guide lines or watermarks. One weapon, one view, nothing else in the picture.

<!-- second look: begin. Added by the lead; everything above is the view maker's own notes. -->

## Second look

A worker who did not make this view looked at it at full size beside the approved front, changed nothing, and wrote the file below. It is given word for word. Where it and the notes above disagree, look at the picture.

By bardic_worker, Friday Dec 4, 2026, 12:59 AM Mountain Time.
Looked at: the side view PNG (2160x3840) in 4 overlapping pieces, rows 127 to 3840, each beside the same rows of the approved front (pieces cut at 100 %, shown to me at 86 %; front reduced to 37 %); the head (rows 800 to 1460) and the chest (rows 1420 to 2060) again at a true 100 %.

### Marks
- none found beyond what the notes name (the jester face under the three-point cap that is close to a fleur-de-lis, and the small five-point stars). On the chest there is also a small triangle on the jester's forehead (about row 1795, col 1160) and a five-point star on the tip of the cap's middle point (about row 1640, col 1160); neither reads as a real emblem to me (by eye). No writing, letters, numbers or runes.

### Not named in the notes
- Ears: the front shows one large pointed ear (about rows 1130 to 1220). In the side view the head has only two small pale bumps at its sides at about rows 1185 to 1220 (by eye at 100 %). Take the ears from the front.
- Bridle studs: pointed, diamond-shaped gold studs in the side view (rows about 1330 to 1400); round studs and a round rosette in the front (by eye).
- 11 loose slivers of 1 to 26 px off the main piece, the largest 26 px at rows 2905 to 2931, cols 1239 to 1240, beside the grip (MEASURED). Not seen by eye.
- Patches of exact ground shut inside the weapon (MEASURED, 40 px and up): 6. Three large ones between ribbons and pole (rows 431 to 1184) and one at rows 930 to 970 are air, as they should be. Two small ones, 78 px at rows 1986 to 1998, cols 820 to 830 and 59 px at rows 1989 to 2001, cols 1497 to 1506, sit among the bells at the outer edges; they look like real gaps (by eye, at 86 %).
- No haze, flare, bite or hard cut edge seen.

### Notes that are wrong
- none found

### Do-not-mirror list
- complete

Verdict: notes need the lines above (ears, bridle studs)

## What the lead did with it

Written by the lead, December 4, 2026, 1:13 AM Mountain Time. 

- Ears and bridle studs stay as drawn, named: take the one large pointed ear and the round studs and rosette from the front. The two small shut-in ground patches among the bells read as real gaps; left.

<!-- second look: end -->
